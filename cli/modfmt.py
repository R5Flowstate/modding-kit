"""Shared mod format helpers: namespace, VDF parsing, script auto-discovery."""
import difflib
import ipaddress
import json
import math
import re
from pathlib import Path

MOD_ID_RE = re.compile(r"^[A-Za-z][A-Za-z0-9._]{3,31}$")
SEPARATOR = "__"
KNOWN_BUILDS = ("s21", "s30")
HOST_RE = re.compile(r"^[a-z0-9.-]{1,64}$")
SCRIPT_VMS = (("SERVER", "server"), ("CLIENT", "client"), ("UI", "ui"))
SCRIPT_EXT = (".nut", ".gnut")
_VDF_TOKEN_RE = re.compile(r'//[^\n]*|"([^"]*)"|([{}])')
CONST_NAME_RE = re.compile(r"^[A-Z][A-Z0-9_]{2,63}$")
CONST_TARGET_RE = re.compile(r"^[A-Za-z0-9._-]{1,128}$")
CONST_PLUGIN_RE = re.compile(r"^plugin:[A-Za-z0-9._-]{1,121}$", re.I)
CONST_RESERVED = {
    "SERVER", "CLIENT", "UI", "SP", "MP", "DEV", "DEVELOPER", "LISTEN_SERVER", "FLOWSTATE_MOD_ID",
}
MAX_CONSTANTS = 32
MAX_SETTINGS = 128
SETTING_LABEL_MAX = 64
SETTING_CATEGORY_MAX = 32
SETTING_OPTIONS_MAX = 32
SETTING_OPTION_LEN_MAX = 48
SETTING_VALUE_MAX = 512
SETTING_TYPES = ("toggle", "enum", "slider", "int", "float", "text", "color")


def namespace_of(mod_id):
    return mod_id.replace(".", "_").lower()


def host_error(host):
    if not isinstance(host, str) or not HOST_RE.match(host) or host.startswith(".") or host.endswith(".") or ".." in host:
        return "host '%s' must be a lowercase hostname [a-z0-9.-]{1,64}, no scheme, port, path or dot boundary" % host
    if host == "localhost" or host.endswith(".localhost"):
        return "host '%s' is a loopback name; localhost and *.localhost are not allowed" % host
    if host == "local" or host.endswith(".local"):
        return "host '%s' is a local-only name; *.local is not allowed" % host
    try:
        ipaddress.ip_address(host)
        return "host '%s' is an IP literal; use a hostname" % host
    except ValueError:
        pass
    if all(re.match(r"^(?:0x[0-9a-f]+|[0-9]+)$", part) for part in host.split(".")):
        return "host '%s' is a numeric address; use a hostname" % host
    return None


def vdf_value(text, key):
    m = re.search(r'"' + re.escape(key) + r'"\s+"([^"]*)"', text)
    return m.group(1) if m else None


def _parse_pairs(tokens, i, in_block):
    items = []
    while i < len(tokens):
        kind, val = tokens[i]
        if kind == "}":
            if not in_block:
                raise ValueError("unexpected '}'")
            return items, i + 1
        if kind != "s":
            raise ValueError("expected a quoted key")
        if i + 1 >= len(tokens):
            raise ValueError("key '%s' has no value" % val)
        nk, nv = tokens[i + 1]
        if nk == "{":
            block, i = _parse_pairs(tokens, i + 2, True)
            items.append((val, block))
        elif nk == "s":
            items.append((val, nv))
            i += 2
        else:
            raise ValueError("key '%s' has an unexpected '}'" % val)
    if in_block:
        raise ValueError("unterminated block")
    return items, i


def parse_vdf(text):
    """Quoted-key VDF into [(key, value)] where value is str or a nested list."""
    tokens = []
    pos = 0
    for m in _VDF_TOKEN_RE.finditer(text):
        gap = text[pos:m.start()]
        if gap.strip():
            raise ValueError("unexpected text near '%s'" % gap.strip()[:24])
        pos = m.end()
        if m.group(1) is not None:
            tokens.append(("s", m.group(1)))
        elif m.group(2) is not None:
            tokens.append((m.group(2), m.group(2)))
    tail = text[pos:]
    if tail.strip():
        raise ValueError("unexpected text near '%s'" % tail.strip()[:24])
    items, _ = _parse_pairs(tokens, 0, False)
    return items


def script_blocks(root, namespace):
    base = Path(root) / "scripts" / "vscripts" / namespace
    blocks = []
    for vm, dirname in SCRIPT_VMS:
        d = base / dirname
        if not d.is_dir():
            continue
        rels = []
        for p in d.rglob("*"):
            if p.is_file() and p.suffix.lower() in SCRIPT_EXT:
                rels.append(p.relative_to(d).as_posix())
        if not rels:
            continue
        rels.sort()
        blocks.append((vm, ["%s/%s/%s" % (namespace, dirname, r) for r in rels]))
    return blocks


def render_rson(blocks):
    parts = []
    for vm, lines in blocks:
        text = 'When: "%s"\nScripts:\n[\n' % vm
        for line in lines:
            text += "\t%s\n" % line
        text += "]\n"
        parts.append(text)
    return "\n".join(parts)


def rson_path(root):
    return Path(root) / "scripts" / "vscripts" / "scripts.rson"


def expected_rson(root, namespace):
    blocks = script_blocks(root, namespace)
    if not blocks:
        return None
    return render_rson(blocks)


def constant_name_error(name):
    if not isinstance(name, str) or not CONST_NAME_RE.match(name):
        return "name must match [A-Z][A-Z0-9_]{2,63}: %r" % name
    if name in CONST_RESERVED or name.endswith("_PROG") or name.startswith("MAP_") or name.startswith("GAMEMODE_"):
        return "name '%s' is reserved" % name
    return None


def constant_target_error(target):
    if not isinstance(target, str) or not (1 <= len(target) <= 128):
        return "target must be 1 to 128 characters"
    for ch in target:
        code = ord(ch)
        if code < 0x21 or code > 0x7E or ch in "\"'\\/":
            return "target '%s' has a forbidden character" % target
    if target.lower().startswith("plugin:"):
        if not CONST_PLUGIN_RE.match(target):
            return "plugin target '%s' must be plugin:<id> with letters, digits, '.', '_' or '-'" % target
        return None
    if not CONST_TARGET_RE.match(target):
        return "target '%s' must be a mod id (letters, digits, '.', '_' or '-')" % target
    return None


def validate_constants_body(body):
    """Returns (items, errors) from the Constants block body."""
    errors = []
    items = []
    try:
        parsed = parse_vdf(body) if body.strip() else []
    except ValueError as exc:
        return [], ["Constants block: %s" % exc]
    if len(parsed) > MAX_CONSTANTS:
        errors.append("Constants has %d entries; the limit is %d" % (len(parsed), MAX_CONSTANTS))
    seen = set()
    for name, value in parsed[:MAX_CONSTANTS]:
        if not isinstance(value, str):
            errors.append("Constants entry '%s' must map to a mod id or plugin:<id>" % name)
            continue
        err = constant_name_error(name)
        if err:
            errors.append("Constants: %s" % err)
        if name.upper() in seen:
            errors.append("Constants lists '%s' twice" % name)
        seen.add(name.upper())
        err = constant_target_error(value)
        if err:
            errors.append("Constants '%s': %s" % (name, err))
        else:
            items.append((name, value))
    return items, errors


def _parse_float_full(text):
    if not isinstance(text, str):
        return None
    value = text.strip()
    if not value:
        return None
    try:
        number = float(value)
    except ValueError:
        return None
    if not math.isfinite(number) or not (-3.0e38 < number < 3.0e38):
        return None
    return number


def _parse_int_full(text):
    if not isinstance(text, str):
        return None
    value = text.strip()
    if not re.match(r"^[+-]?[0-9]+$", value):
        return None
    try:
        number = int(value, 10)
    except ValueError:
        return None
    if number < -2147483648 or number > 2147483647:
        return None
    return number


def _has_control(text):
    return any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text)


def _option_list(options):
    if not isinstance(options, str) or not options:
        return None, "enum needs options"
    parts = []
    for raw in options.split("|"):
        part = raw.strip()
        if not part:
            return None, "enum has an empty option"
        if len(part) > SETTING_OPTION_LEN_MAX:
            return None, "enum option over 48 bytes"
        if _has_control(part):
            return None, "enum option has a control byte"
        parts.append(part)
        if len(parts) > SETTING_OPTIONS_MAX:
            return None, "enum has more than 32 options"
    if not parts:
        return None, "enum needs options"
    return parts, None


def validate_setting(convar_block, convar_name):
    """Validate one ConVars entry Setting like mod_settings.h.

    Returns (kind, reason): kind is "none" (no row), "ok" or "bad".
    """
    flags_text = ""
    help_text = ""
    default_value = "0"
    has_min = has_max = False
    min_raw = max_raw = None
    block = None
    setting = None
    for key, value in convar_block:
        if key == "flags" and isinstance(value, str):
            flags_text = value.upper()
        elif key == "helpText" and isinstance(value, str):
            help_text = value
        elif key == "Values" and isinstance(value, list):
            for vk, vv in value:
                if vk == "default" and isinstance(vv, str):
                    default_value = vv
                elif vk == "min" and isinstance(vv, str):
                    has_min = True
                    min_raw = vv
                elif vk == "max" and isinstance(vv, str):
                    has_max = True
                    max_raw = vv
        elif key == "Setting":
            setting = value
        block = convar_block
    has_archive = ("ARCHIVE" in flags_text.split()) or ("ARCHIVE_PLAYERPROFILE" in flags_text.split())
    if setting is not None:
        if isinstance(setting, str):
            if setting != "0":
                return "bad", "Setting must be a block or 0"
            return "none", ""
        if not isinstance(setting, list):
            return "bad", "Setting must be a block or 0"
        if not setting:
            return "bad", "Setting must be a block or 0"
        raw = {"label": "", "category": "", "type": "", "step": "", "options": "", "order": ""}
        for k, v in setting:
            if isinstance(v, str) and k in raw:
                raw[k] = v
        if raw["type"] not in SETTING_TYPES:
            return "bad", "unknown type"
        label = raw["label"]
        if not label:
            return "bad", "label is empty"
        if len(label.encode("utf-8", "replace")) > SETTING_LABEL_MAX:
            return "bad", "label over 64 bytes"
        if _has_control(label):
            return "bad", "label has a control byte"
        category = raw["category"]
        if len(category.encode("utf-8", "replace")) > SETTING_CATEGORY_MAX:
            return "bad", "category over 32 bytes"
        if _has_control(category):
            return "bad", "category has a control byte"
        if raw["order"] and _parse_int_full(raw["order"]) is None:
            return "bad", "order is not an integer"
        fmin = fmax = None
        if has_min:
            fmin = _parse_float_full(min_raw)
            if fmin is None:
                return "bad", "min is not finite"
        if has_max:
            fmax = _parse_float_full(max_raw)
            if fmax is None:
                return "bad", "max is not finite"
        step = None
        if raw["step"]:
            step = _parse_float_full(raw["step"])
            if step is None or not (step > 0):
                return "bad", "step must be finite and over 0"
        kind = raw["type"]
        if kind == "enum":
            _, err = _option_list(raw["options"])
            if err:
                return "bad", err
        elif kind == "slider":
            if fmin is None or fmax is None or not (fmin < fmax):
                return "bad", "slider needs finite min < max"
            if step is None:
                return "bad", "slider needs step > 0"
        elif kind in ("int", "float"):
            if has_min and has_max and not (fmin < fmax):
                return "bad", "%s needs min < max" % kind
        return "ok", ""
    if not help_text or not has_archive:
        return "none", ""
    if not convar_name or len(convar_name.encode("utf-8", "replace")) > SETTING_LABEL_MAX or _has_control(convar_name):
        return "none", ""
    return "ok", ""


def api_names():
    """Names from the committed script API reference (tools/r5f/api.json)."""
    path = Path(__file__).with_name("api.json")
    if not path.is_file():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(data, dict) or not isinstance(data.get("entries"), list):
        return None
    names = set()
    for entry in data["entries"]:
        if isinstance(entry, dict) and isinstance(entry.get("name"), str):
            names.add(entry["name"])
    return names


def nearest_name(name, names):
    if not names:
        return ""
    hits = difflib.get_close_matches(name, sorted(names), n=1, cutoff=0.2)
    return hits[0] if hits else ""

