"""Pack an R5Flowstate mod folder into a Thunderstore upload zip.

    py build.py <ModFolder> --team <ThunderstoreTeam>

Checks the same rules the launcher enforces at install, so a package that
builds here installs there.
"""
import argparse
import difflib
import hashlib
import json
import os
import re
import struct
import sys
import zipfile
from pathlib import Path

sys.dont_write_bytecode = True

_HERE = Path(__file__).resolve().parent
_TOOLS_R5F = _HERE
if str(_TOOLS_R5F) not in sys.path:
    sys.path.insert(0, str(_TOOLS_R5F))
import modfmt
import ui_atlas

ALLOWED_EXT = {
    "", ".nut", ".gnut", ".rson", ".txt", ".vdf", ".cfg", ".json", ".md", ".csv", ".res", ".menu",
    ".png", ".jpg", ".jpeg", ".webp", ".dds", ".bik",
    ".rpak", ".starpak", ".mbnk", ".mstr", ".mprj", ".raw_hdr",
    ".bsp", ".bsp_lump", ".ent", ".kv", ".vpk", ".nm", ".ain",
    ".ttf", ".otf",
}
PLUGIN_SOURCE_EXT = {".c", ".cpp", ".h", ".hpp", ".inc"}
PLUGIN_ID = re.compile(r"^[a-z0-9_]{3,32}$")
MOD_ID = re.compile(r"^[A-Za-z][A-Za-z0-9._]{3,31}$")
TS_NAME = re.compile(r"^[A-Za-z0-9_]+$")
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
MAP_CHARS = re.compile(r"^[a-z0-9_]+$")
SEPARATOR = "__"
FIXED_FILES = {
    "mod.vdf", "manifest.json", "icon.png", "readme.md", "changelog.md",
    "license", "license.md", "license.txt",
    "scripts/vscripts/scripts.rson", "paks/win64/preload.rson", "paks/win64_server/preload.rson",
    "playlists_r5_patch.txt",
}
MAX_DEPTH = 8
DEV_ONLY_DIR = "s30"  # <mod>/s30/ holds the S30 build scripts; never packaged or checked
MAX_COMPRESSION_RATIO = 100  # launcher ModInstaller.MaxCompressionRatio
MAX_UNPACKED = 2 * 1024 * 1024 * 1024  # launcher ModInstaller.MaxUncompressedBytes
MAX_FILES = 5000  # launcher ModInstaller.MaxZipEntries
MAX_OVERRIDES = 64
DATATABLE_NAME = re.compile(r"^[a-z0-9_]{1,64}(/[a-z0-9_]{1,64})?$")
LOC_TOKEN = re.compile(r"^[A-Za-z0-9_]{1,96}$")
PROTECTED_LOC = ("SDK_", "BRIDGE_", "EULA")
PROTECTED_LOC_TOKENS = ("YES", "NO", "OK", "CANCEL")
SCRIPT_IDENT = re.compile(r"^[A-Za-z_][A-Za-z0-9_]{0,62}$")
FEATURE_NAME = re.compile(r"^[A-Za-z][A-Za-z0-9_]{0,63}$")
MAX_FEATURES = 64
PROTECTED_WRAP = ("modsystem", "sdk", "bridge", "agent", "launcher", "scriptconvar", "eula",
                  "modjson", "modfile", "modhttp")
WRAP_VMS = {"SERVER", "CLIENT", "UI"}
MAX_WRAPS = 64
MAX_PLAYLIST_ID = 31

MAX_MANIFEST = 256 * 1024
MAX_MOD_VDF = 1024 * 1024
MAX_LOC_FILE = 4 * 1024 * 1024
MAX_SCRIPT_SOURCE = 8 * 1024 * 1024
MAX_PLAYLIST_PATCH = 4 * 1024 * 1024
MAX_RSON = 1024 * 1024
MAX_OVERRIDE_KEY = 128
MAX_OVERRIDES_PER_SECTION = 64
MAX_OVERRIDES_TOTAL = 128
OVERRIDE_SECTIONS = ("models", "sounds", "settings")
MAX_WEAPON_PATCH_FILES = 16
MAX_WEAPON_PATCH_BYTES = 1024 * 1024
MAX_PATCH_WEAPONS = 32
MAX_PATCH_FIELDS = 64
WEAPON_CLASS_RE = re.compile(r"^mp_weapon_[a-z0-9_]{1,53}$")
MOD_WEAPON_RE = re.compile(r"^[a-z0-9_]{1,63}__[a-z0-9_]{1,63}$")
PATCH_FIELD_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]{0,63}$")
MAX_HTTP_HOSTS = 8
KNOWN_BUILDS = ("s21", "s30")
PATCH_NUM_RE = re.compile(r"^-?[0-9]+(\.[0-9]+)?$")
PATCH_OPS = ("set", "add", "mul")
PLUGIN_JSON_MAX = 4096
PLUGIN_WASM_MAX = 8 * 1024 * 1024
PLUGIN_WASM_MAGIC = b"\x00asm"
PLUGIN_CAPS = (
    "log", "convars", "script", "events", "usercmd", "entities", "net", "storage",
    "files", "timers", "http",
)
PLUGIN_V2_CAPS = ("files", "timers", "http")
PLUGIN_VER_RE = re.compile(r"^[0-9]{1,6}\.[0-9]{1,6}\.[0-9]{1,6}$")
BINARY_SUFFIXES = (".wasm", ".dll", ".exe", ".so", ".dylib")

_JSON = False
_COMMUNITY = False
_ENGINE = False
_ENGINE_DLLS = set()
ENGINE_ID = re.compile(r"^[a-z0-9_]{3,32}$")
ENGINE_VER = re.compile(r"^[0-9]{1,6}\.[0-9]{1,6}\.[0-9]{1,6}$")
ENGINE_SHA = re.compile(r"^[0-9a-f]{64}$")
ENGINE_DLL = re.compile(r"^[A-Za-z0-9_.-]{1,64}\.dll$")
ENGINE_SRC_EXT = PLUGIN_SOURCE_EXT | {".cmake", ".txt", ".md", ".def", ".json"}
ENGINE_MAX = 64 * 1024 * 1024
_ERRORS = []
_WARNINGS = []
_WEAPON_FIELDS = None


class StopCheck(Exception):
    pass


def record(code, msg, file):
    _ERRORS.append({"code": code, "message": msg, "file": file or ""})


def warn(msg):
    if _JSON:
        _WARNINGS.append(msg)
    else:
        print("WARN: " + msg)


def fail(msg, code="VDF_KEY", file=None):
    """Stop here: FAIL line in text mode, record then stop in JSON mode."""
    if _JSON:
        record(code, msg, file)
        raise StopCheck()
    print("FAIL: " + msg)
    sys.exit(1)


def add(msg, code="VDF_KEY", file=None):
    """Cheap check: FAIL line in text mode, record and continue in JSON mode."""
    if _JSON:
        record(code, msg, file)
        return
    print("FAIL: " + msg)
    sys.exit(1)


def read_bytes_capped(path, limit, code, rel):
    try:
        size = path.stat().st_size
    except OSError:
        fail("cannot read " + rel, code, rel)
    if size > limit:
        fail("%s exceeds %d bytes" % (rel, limit), code, rel)
    data = path.read_bytes()
    if len(data) > limit:
        fail("%s exceeds %d bytes" % (rel, limit), code, rel)
    return data


def vdf_value(text, key):
    m = re.search(r'"' + re.escape(key) + r'"\s+"([^"]*)"', text)
    return m.group(1) if m else None


def vdf_block_keys(text, block):
    m = re.search(r'"' + re.escape(block) + r'"\s*\{([^{}]*)\}', text, re.IGNORECASE)
    return re.findall(r'"([^"]+)"\s+"[^"]*"', m.group(1)) if m else []


def leads_with(comp, token):
    return comp.startswith(token) and (len(comp) == len(token) or comp[len(token)] in "_.")


def embeds_map(comp, m):
    if leads_with(comp, m):
        return True
    return any(comp[i - 1] == "_" and comp[i:i + len(m)] == m and i + len(m) < len(comp)
               and comp[i + len(m)] in "_." for i in range(1, len(comp)))


def owns(namespace, maps, tables, rel, install=None, appends=()):
    """Same rule as the engine: fixed files, "<namespace>__*" names, a folder named
    exactly <namespace> where the game has none, declared maps and stock tables
    (replaced in datatable/, appended to in datatable_append/)."""
    rel = rel.lower()
    if rel in FIXED_FILES or any(rel == "datatable/%s.csv" % t for t in tables):
        return True
    if any(rel == "datatable_append/%s.csv" % t for t in appends):
        return True
    parts = rel.split("/")
    for i, comp in enumerate(parts):
        if comp.startswith(namespace + SEPARATOR) and len(comp) > len(namespace) + len(SEPARATOR):
            return True
        if i < len(parts) - 1 and comp == namespace:
            prefix = Path(*parts[:i + 1])
            if install is None or not ((install / prefix).is_dir() or (install / "platform" / prefix).is_dir()):
                return True
        if any(embeds_map(comp, m) for m in maps):
            return True
    return False


def check_localization(root, vdf, namespace, loc_overrides):
    """Keys a mod may define: its own <NAMESPACE>__* tokens and the declared overrides."""
    allowed = {t.lower() for t in loc_overrides}
    for rel in vdf_block_keys(vdf, "LocalizationFiles"):
        path = root / rel
        if not path.is_file():
            fail("LocalizationFiles lists a missing file: " + rel, "MISSING_FILE", rel)
        raw = read_bytes_capped(path, MAX_LOC_FILE, "VDF_KEY", rel)
        try:
            text = raw.decode("utf-8-sig")
        except UnicodeDecodeError:
            fail("%s is not valid UTF-8" % rel, "VDF_KEY", rel)
        for key in re.findall(r'^\s*"([^"]+)"\s+"', text, re.MULTILINE):
            name = key[1:] if key.startswith("#") else key
            low = name.lower()
            if low == "language":
                continue
            if low.startswith(namespace + SEPARATOR) or low in allowed:
                continue
            fail("%s defines '%s'; mods may only define %s%s* keys and declared LocalizationOverrides"
                 % (rel, key, namespace.upper(), SEPARATOR), "VDF_KEY", rel)


def vdf_nested_block(text, block):
    m = re.search(r'"' + re.escape(block) + r'"\s*\{', text, re.IGNORECASE)
    if not m:
        return ""
    depth, i = 1, m.end()
    while i < len(text) and depth:
        depth += {"{": 1, "}": -1}.get(text[i], 0)
        i += 1
    return text[m.end():i - 1]


def check_script_wraps(root, vdf, namespace):
    """Same rules as the engine: "<namespace>__*" wrapper defined in the mod's scripts,
    unprotected target, known VMs, one wrap per target per VM."""
    body = vdf_nested_block(vdf, "ScriptWraps")
    wraps = re.findall(r'"([^"]+)"\s*\{([^{}]*)\}', body)
    if len(wraps) > MAX_WRAPS:
        fail("more than %d script wraps" % MAX_WRAPS, "VDF_KEY", "mod.vdf")
    vscripts = root / "scripts" / "vscripts"
    chunks = []
    if vscripts.is_dir():
        for p in sorted(vscripts.rglob("*")):
            if p.is_file() and p.suffix.lower() in (".nut", ".gnut"):
                rel = p.relative_to(root).as_posix()
                raw = read_bytes_capped(p, MAX_SCRIPT_SOURCE, "VDF_KEY", rel)
                chunks.append(raw.decode("utf-8-sig", errors="replace"))
    sources = "\n".join(chunks)
    seen = set()
    for target, inner in wraps:
        fn = vdf_value(inner, "Function") or ""
        vms = (vdf_value(inner, "VM") or "SERVER").replace(",", " ").replace("|", " ").split()
        if not SCRIPT_IDENT.match(target) or SEPARATOR in target or target.lower().startswith(PROTECTED_WRAP):
            fail("script wrap target '%s' is not a wrappable base function" % target, "VDF_KEY", "mod.vdf")
        if not (SCRIPT_IDENT.match(fn) and fn.lower().startswith(namespace + SEPARATOR) and len(fn) > len(namespace) + 2):
            fail("script wrap '%s' function '%s' must be named %s%s*" % (target, fn, namespace, SEPARATOR), "VDF_KEY", "mod.vdf")
        if not vms or any(v.upper() not in WRAP_VMS for v in vms):
            fail("script wrap '%s' VM must be SERVER, CLIENT and/or UI" % target, "VDF_KEY", "mod.vdf")
        for v in vms:
            if (target, v.upper()) in seen:
                fail("script wrap '%s' is declared twice for %s" % (target, v.upper()), "VDF_KEY", "mod.vdf")
            seen.add((target, v.upper()))
        if not re.search(r"function[ \t]+" + re.escape(fn) + r"[ \t]*\(", sources):
            fail("script wrap '%s' names '%s', which none of the mod's scripts define" % (target, fn), "VDF_KEY", "mod.vdf")


def check_requires_features(vdf):
    """Shape only: feature names are engine-defined, so membership is judged at
    load, not at pack time. A mod that names a feature this build lacks is
    refused with [MOD-POLICY], not here."""
    body = vdf_nested_block(vdf, "RequiresFeatures")
    feats = re.findall(r'"([^"]+)"\s+"([^"]*)"', body)
    if len(feats) > MAX_FEATURES:
        fail("more than %d required features" % MAX_FEATURES, "VDF_KEY", "mod.vdf")
    for name, value in feats:
        if not FEATURE_NAME.match(name):
            fail("required feature '%s' is not a plain feature name" % name, "VDF_KEY", "mod.vdf")
        if value not in ("0", "1"):
            fail("required feature '%s' must be \"0\" or \"1\"" % name, "VDF_KEY", "mod.vdf")


def check_playlist_ids(root):
    """The engine keeps playlist names in 32-byte buffers and skips longer ids."""
    path = root / "playlists_r5_patch.txt"
    if not path.is_file():
        return
    raw = read_bytes_capped(path, MAX_PLAYLIST_PATCH, "VDF_KEY", "playlists_r5_patch.txt")
    text = re.sub(r"//[^\n]*", "", raw.decode("utf-8", errors="replace"))
    tokens = re.findall(r'"[^"]*"|[{}]|[^\s{}"]+', text)
    depth = 0
    for i, tok in enumerate(tokens):
        if tok == "{":
            depth += 1
        elif tok == "}":
            depth -= 1
        elif depth == 2 and i + 1 < len(tokens) and tokens[i + 1] == "{":
            name = tok.strip('"')
            if len(name) > MAX_PLAYLIST_ID:
                fail("playlist id '%s' is %d chars; the engine skips ids over %d"
                     % (name, len(name), MAX_PLAYLIST_ID), "VDF_KEY", "playlists_r5_patch.txt")


def png_size(path):
    with open(path, "rb") as fh:
        head = fh.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        fail("icon.png is not a PNG", "ICON_SIZE", "icon.png")
    return struct.unpack(">II", head[16:24])


def is_plugin_source(rel):
    parts = rel.split("/")
    return (len(parts) >= 4 and parts[0] == "plugins" and parts[2] == "src"
            and Path(rel).suffix.lower() in PLUGIN_SOURCE_EXT)


def is_plugin_wasm(rel):
    parts = rel.split("/")
    return len(parts) == 3 and parts[0] == "plugins" and parts[2] == "plugin.wasm"


def valid_plugin_manifest(obj):
    if not isinstance(obj, dict):
        return "must be a JSON object"
    required = ("id", "version", "tier", "realm", "api", "caps")
    allowed = set(required) | {"hosts"}
    if not all(k in obj for k in required) or set(obj.keys()) - allowed:
        return "keys must be id, version, tier, realm, api, caps and optional hosts"
    version = obj["version"]
    if not isinstance(version, str) or not PLUGIN_VER_RE.match(version):
        return "version must be MAJOR.MINOR.PATCH"
    if obj["tier"] not in ("wasm", "native"):
        return "tier must be wasm or native"
    if obj["realm"] not in ("client", "server", "both"):
        return "realm must be client, server or both"
    api = obj["api"]
    if not isinstance(api, int) or isinstance(api, bool) or api not in (1, 2):
        return "api must be 1 or 2"
    caps = obj["caps"]
    if not isinstance(caps, list) or len(caps) > 12:
        return "caps must be a list of at most 12 names"
    seen = set()
    for cap in caps:
        if not isinstance(cap, str) or cap not in PLUGIN_CAPS:
            return "unknown cap '%s'" % cap
        if cap in seen:
            return "duplicate cap '%s'" % cap
        seen.add(cap)
    hosts = obj.get("hosts")
    if "hosts" in obj:
        if not isinstance(hosts, list) or len(hosts) > MAX_HTTP_HOSTS:
            return "hosts must be a list of at most %d hostnames" % MAX_HTTP_HOSTS
        for h in hosts:
            bad_host = modfmt.host_error(h)
            if bad_host and not isinstance(h, str):
                return "hosts must be lowercase hostnames"
            if bad_host:
                return bad_host
    if "http" in seen:
        if not hosts:
            return "the http cap requires non-empty hosts"
    elif hosts:
        return "hosts is only allowed when 'http' is in caps"
    if ("hosts" in obj or any(c in PLUGIN_V2_CAPS for c in seen)) and api != 2:
        return "api 2 is required with files, timers, http or hosts"
    return None


def check_constants(vdf):
    if not re.search(r'"Constants"\s*\{', vdf, re.IGNORECASE):
        return
    body = vdf_nested_block(vdf, "Constants")
    _, errors = modfmt.validate_constants_body(body)
    for err in errors:
        fail(err, "CONSTANTS", "mod.vdf")


def check_settings(vdf):
    if not re.search(r'"ConVars"\s*\{', vdf, re.IGNORECASE):
        return
    body = vdf_nested_block(vdf, "ConVars")
    try:
        entries = modfmt.parse_vdf(body) if body.strip() else []
    except ValueError as exc:
        fail("ConVars block: %s" % exc, "VDF_KEY", "mod.vdf")
    count = 0
    for name, value in entries:
        if not isinstance(value, list):
            continue
        kind, reason = modfmt.validate_setting(value, name)
        if kind == "bad":
            fail("convar '%s' has an invalid Setting: %s" % (name, reason), "SETTING", "mod.vdf")
        if kind == "ok":
            count += 1
            if count > modfmt.MAX_SETTINGS:
                fail("mod declares more than %d settings" % modfmt.MAX_SETTINGS, "SETTING", "mod.vdf")


def _script_without_literals(text):
    out = []
    i = 0
    n = len(text)
    while i < n:
        c = text[i]
        if c == "/" and i + 1 < n and text[i + 1] == "/":
            j = text.find("\n", i)
            i = n if j < 0 else j
            continue
        if c == "/" and i + 1 < n and text[i + 1] == "*":
            j = text.find("*/", i + 2)
            i = n if j < 0 else j + 2
            continue
        if c in "\"'@":
            if c == "@" and i + 1 < n and text[i + 1] == '"':
                i += 2
                while i < n:
                    if text[i] == '"':
                        if i + 1 < n and text[i + 1] == '"':
                            i += 2
                            continue
                        i += 1
                        break
                    i += 1
                continue
            q = c
            i += 1
            while i < n:
                if text[i] == "\\":
                    i += 2
                    continue
                if text[i] == q:
                    i += 1
                    break
                i += 1
            out.append(" ")
            continue
        out.append(c)
        i += 1
    return "".join(out)


def check_flowstate_names(root):
    names = modfmt.api_names()
    if names is None:
        warn("tools/r5f/api.json is missing or unreadable; Flowstate_ function names not checked")
        return
    vscripts = root / "scripts" / "vscripts"
    if not vscripts.is_dir():
        return
    flow_names = {n for n in names if n.startswith("Flowstate_")}
    seen = set()
    for p in sorted(vscripts.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in (".nut", ".gnut"):
            continue
        rel = p.relative_to(root).as_posix()
        raw = read_bytes_capped(p, MAX_SCRIPT_SOURCE, "FILE_TYPE", rel)
        text = _script_without_literals(raw.decode("utf-8-sig", errors="replace"))
        for m in re.finditer(r"\b(Flowstate_[A-Za-z0-9_]+)\b", text):
            name = m.group(1)
            if name in names or (rel, name) in seen:
                continue
            seen.add((rel, name))
            near = modfmt.nearest_name(name, flow_names)
            if near:
                warn("%s uses %s, which api.json does not know (nearest: %s)" % (rel, name, near))
            else:
                warn("%s uses %s, which api.json does not know" % (rel, name))


def check_http_hosts(vdf):
    if not re.search(r'"HttpHosts"\s*\{', vdf, re.IGNORECASE):
        return
    body = vdf_nested_block(vdf, "HttpHosts")
    try:
        items = modfmt.parse_vdf(body) if body.strip() else []
    except ValueError as e:
        fail("HttpHosts block: %s" % e, "HOSTS", "mod.vdf")
    if len(items) > MAX_HTTP_HOSTS:
        fail("mod.vdf HttpHosts lists %d hosts; the limit is %d" % (len(items), MAX_HTTP_HOSTS), "HOSTS", "mod.vdf")
    seen = set()
    for host, value in items:
        if isinstance(value, list):
            fail("HttpHosts entry '%s' must map to \"1\"" % host, "HOSTS", "mod.vdf")
        bad_host = modfmt.host_error(host)
        if bad_host:
            fail("HttpHosts: %s" % bad_host, "HOSTS", "mod.vdf")
        if host in seen:
            fail("HttpHosts lists '%s' twice" % host, "HOSTS", "mod.vdf")
        seen.add(host)


def game_builds_of(vdf):
    if not re.search(r'"GameBuilds"\s*\{', vdf, re.IGNORECASE):
        return None
    body = vdf_nested_block(vdf, "GameBuilds")
    builds = []
    for key, value in re.findall(r'"([^"]+)"\s+"([^"]*)"', body):
        build = key.lower()
        if build not in KNOWN_BUILDS:
            fail("mod.vdf GameBuilds names unknown build '%s'; known builds are %s"
                 % (key, ", ".join(KNOWN_BUILDS)), "GAME_BUILDS", "mod.vdf")
        if value == "1" and build not in builds:
            builds.append(build)
    return builds


def check_manifest_build_tags(desc, builds, checking):
    if "s30" not in builds:
        return
    required = ["[S21]", "[S30]"] if "s21" in builds else ["[S30]"]
    low = desc.lower()
    missing = [tag for tag in required if tag.lower() not in low]
    if not missing:
        return
    fix = "".join(required)
    msg = ("manifest description must contain %s because mod.vdf GameBuilds includes s30; add %s to the description"
           % (" and ".join(required), fix))
    if checking:
        warn(msg)
    else:
        fail(msg, "MANIFEST_TAG", "manifest.json")


def check_plugins(root, namespace):
    """plugins/<namespace>__<name>/ holds plugin.json and src/ only; the curators build and sign it."""
    base = root / "plugins"
    if not base.exists():
        return
    for d in sorted(base.iterdir()):
        name = d.name
        if not d.is_dir():
            fail("plugins/ holds plugin folders only: plugins/" + name, "PLUGIN_MANIFEST", "plugins/" + name)
        if not (PLUGIN_ID.match(name) and name.startswith(namespace + SEPARATOR) and len(name) > len(namespace) + len(SEPARATOR)):
            fail("plugin folder 'plugins/%s' must be named %s<name> (a-z, 0-9, '_', at most 32)" % (name, namespace + SEPARATOR),
                 "PLUGIN_MANIFEST", "plugins/" + name)
        manifest = d / "plugin.json"
        manifest_rel = "plugins/%s/plugin.json" % name
        if not manifest.is_file() or not (d / "src").is_dir():
            fail("plugins/%s needs plugin.json and src/" % name, "PLUGIN_MANIFEST", "plugins/" + name)
        raw = read_bytes_capped(manifest, PLUGIN_JSON_MAX, "PLUGIN_MANIFEST", manifest_rel)
        try:
            obj = json.loads(raw.decode("utf-8"))
        except (ValueError, UnicodeDecodeError) as e:
            fail("plugins/%s/plugin.json: %s" % (name, e), "PLUGIN_MANIFEST", manifest_rel)
        if not isinstance(obj, dict):
            fail("plugins/%s/plugin.json: must be a JSON object" % name, "PLUGIN_MANIFEST", manifest_rel)
        pid = obj.get("id")
        if pid != name:
            fail("plugins/%s/plugin.json id is '%s'; it must match the folder" % (name, pid), "PLUGIN_MANIFEST", manifest_rel)
        bad = valid_plugin_manifest(obj)
        if bad:
            fail("plugins/%s/plugin.json: %s" % (name, bad), "PLUGIN_MANIFEST", manifest_rel)
        for ent in sorted(d.iterdir(), key=lambda p: p.name):
            ent_rel = "plugins/%s/%s" % (name, ent.name)
            if ent.name == "plugin.json":
                if not ent.is_file():
                    fail("plugins/%s/plugin.json must be a file" % name, "PLUGIN_MANIFEST", manifest_rel)
                continue
            if ent.name == "src":
                if not ent.is_dir():
                    fail("plugins/%s/src must be a directory" % name, "PLUGIN_MANIFEST", "plugins/%s/src" % name)
                continue
            if ent.name == "plugin.wasm":
                if not _COMMUNITY:
                    fail("plugins/%s/plugin.wasm: binaries are refused without --community (curated submissions ship source only)" % name,
                         "PLUGIN_BINARY", ent_rel)
                if not ent.is_file():
                    fail("plugins/%s/plugin.wasm must be a file" % name, "PLUGIN_BINARY", ent_rel)
                size = ent.stat().st_size
                if size > PLUGIN_WASM_MAX:
                    fail("plugins/%s/plugin.wasm is %d bytes; the cap is 8 MiB" % (name, size), "PLUGIN_BINARY", ent_rel)
                with open(ent, "rb") as fh:
                    head = fh.read(4)
                if head != PLUGIN_WASM_MAGIC:
                    fail("plugins/%s/plugin.wasm is not a wasm module" % name, "PLUGIN_BINARY", ent_rel)
                continue
            code = "PLUGIN_BINARY" if ent.suffix.lower() in BINARY_SUFFIXES else "PLUGIN_MANIFEST"
            allowed_text = "plugin.json, src/ and plugin.wasm" if _COMMUNITY else "plugin.json and src/"
            fail("plugins/%s may hold only %s: %s" % (name, allowed_text, ent.name), code, ent_rel)


def _engine_pkg_error(rel, msg):
    fail("engine/%s: %s" % (rel, msg), "PLUGIN_MANIFEST", "engine/" + rel)


def check_engine(root, namespace):
    """engine/<ns>__<name>/ needs engine.json, src/ and the hashed DLLs; only with --engine."""
    global _ENGINE_DLLS
    _ENGINE_DLLS = set()
    base = root / "engine"
    if not base.exists():
        return
    if not base.is_dir():
        fail("engine must be a folder", "PLUGIN_MANIFEST", "engine")
        return
    if not _ENGINE:
        fail("engine/ is only accepted with --engine", "PLUGIN_BINARY", "engine")
        return
    seen = 0
    for d in sorted(base.iterdir()):
        if not d.is_dir():
            _engine_pkg_error(d.name, "engine/ holds package folders only")
            continue
        if seen >= 64:
            fail("more than 64 engine packages", "PLUGIN_MANIFEST", "engine")
            break
        seen += 1
        name = d.name
        if not name.startswith(namespace + SEPARATOR):
            _engine_pkg_error(name, "package folder must be named %s<name>" % (namespace + SEPARATOR))
        man_path = d / "engine.json"
        if not man_path.is_file():
            _engine_pkg_error(name, "missing engine.json")
            continue
        if man_path.stat().st_size > 8192:
            _engine_pkg_error(name, "engine.json exceeds 8192 bytes")
            continue
        try:
            man = json.loads(man_path.read_bytes().decode("utf-8"))
        except (ValueError, UnicodeDecodeError) as e:
            _engine_pkg_error(name, "engine.json is not valid JSON: %s" % e)
            continue
        if not isinstance(man, dict) or set(man.keys()) - {"id", "version", "api", "products", "extra"}:
            _engine_pkg_error(name, "engine.json keys")
            continue
        if man.get("id") != name or not ENGINE_ID.match(str(man.get("id", ""))):
            _engine_pkg_error(name, "id must match the folder and [a-z0-9_]{3,32}")
        if not ENGINE_VER.match(str(man.get("version", ""))):
            _engine_pkg_error(name, "version must be MAJOR.MINOR.PATCH")
        if man.get("api") != 1 or isinstance(man.get("api"), bool):
            _engine_pkg_error(name, "api must be 1")
        products = man.get("products")
        if not isinstance(products, dict) or not products or set(products.keys()) - {"client", "server"}:
            _engine_pkg_error(name, "products must list client and/or server")
            products = {}
        listed = {}
        for pname, p in products.items():
            if not isinstance(p, dict) or set(p.keys()) != {"file", "sha256", "size", "builds"}:
                _engine_pkg_error(name, "%s must have file, sha256, size, builds" % pname)
                continue
            f = p.get("file")
            if not isinstance(f, str) or not ENGINE_DLL.match(f):
                _engine_pkg_error(name, "%s.file must be a .dll name in the package folder" % pname)
                continue
            if not isinstance(p.get("sha256"), str) or not ENGINE_SHA.match(p["sha256"]):
                _engine_pkg_error(name, "%s.sha256 must be 64 lowercase hex" % pname)
            if not isinstance(p.get("size"), int) or isinstance(p.get("size"), bool) or not (1 <= p["size"] <= ENGINE_MAX):
                _engine_pkg_error(name, "%s.size is invalid" % pname)
            builds = p.get("builds")
            if not isinstance(builds, list) or not (1 <= len(builds) <= 16) or any(
                    not isinstance(b, int) or isinstance(b, bool) or not (0 <= b <= 0xFFFFFFFF) for b in builds):
                _engine_pkg_error(name, "%s.builds is invalid" % pname)
            if f.lower() in listed:
                _engine_pkg_error(name, "duplicate DLL " + f)
            listed[f.lower()] = p
            _ENGINE_DLLS.add(("engine/%s/%s" % (name, f)).lower())
        extras = man.get("extra", [])
        if not isinstance(extras, list) or len(extras) > 16:
            _engine_pkg_error(name, "extra must be a list of at most 16 DLLs")
            extras = []
        for x in extras:
            if not isinstance(x, dict) or set(x.keys()) != {"file", "sha256", "size"}:
                _engine_pkg_error(name, "extra entries need file, sha256, size")
                continue
            f = x.get("file")
            if not isinstance(f, str) or not ENGINE_DLL.match(f):
                _engine_pkg_error(name, "extra file is invalid")
                continue
            if f.lower() in listed:
                _engine_pkg_error(name, "duplicate DLL " + f)
                continue
            listed[f.lower()] = x
            _ENGINE_DLLS.add(("engine/%s/%s" % (name, f)).lower())
            if not isinstance(x.get("sha256"), str) or not ENGINE_SHA.match(x["sha256"]):
                _engine_pkg_error(name, "extra sha256 is invalid")
            if not isinstance(x.get("size"), int) or isinstance(x.get("size"), bool) or not (1 <= x["size"] <= ENGINE_MAX):
                _engine_pkg_error(name, "extra size is invalid")
        if not (d / "src").is_dir():
            _engine_pkg_error(name, "src/ is required")
        for fname, item in listed.items():
            path = d / fname
            if not path.is_file():
                _engine_pkg_error(name, "missing DLL " + fname)
                continue
            data = path.read_bytes()
            if len(data) != item.get("size"):
                _engine_pkg_error(name, "%s size does not match engine.json" % fname)
            if hashlib.sha256(data).hexdigest() != item.get("sha256"):
                _engine_pkg_error(name, "%s sha256 does not match engine.json" % fname)
            if len(data) > ENGINE_MAX:
                _engine_pkg_error(name, "%s exceeds 64 MiB" % fname)


def is_engine_path(rel):
    return rel.lower().startswith("engine/")


def check_scripts_rson(root, namespace):
    expected = modfmt.expected_rson(root, namespace)
    if expected is None:
        return
    rel = "scripts/vscripts/scripts.rson"
    path = modfmt.rson_path(root)
    data = None
    if path.is_file():
        data = read_bytes_capped(path, MAX_RSON, "SCRIPTS_RSON", rel)
    if data is None:
        fail("%s is missing; run `r5f mod sync` to generate it" % rel, "SCRIPTS_RSON", rel)
    if data != expected.encode("utf-8"):
        warn("scripts.rson differs from the convention dirs; run r5f mod sync (or keep your hand-written list)")


def check_ui_images(root):
    errors, warnings, _ = ui_atlas.check_mod(root)
    for w in warnings:
        warn(w)
    for msg, rel in errors:
        add(msg, "UI_ATLAS", rel)


def valid_override_key(key):
    return (1 <= len(key) <= MAX_OVERRIDE_KEY and key == key.lower()
            and "\\" not in key and ".." not in key and not key.startswith("/"))


def check_overrides(root, vdf, namespace):
    body = vdf_nested_block(vdf, "Overrides")
    if not body.strip():
        return
    try:
        items = modfmt.parse_vdf(body)
    except ValueError as e:
        fail("Overrides block: %s" % e, "OVERRIDE", "mod.vdf")
    realm = (vdf_value(vdf, "realm") or "both").lower()
    seen_sections = set()
    total = 0
    for section, block in items:
        if section not in OVERRIDE_SECTIONS:
            fail("Overrides section '%s' is not one of models, sounds, settings" % section, "OVERRIDE", "mod.vdf")
        if section in seen_sections:
            fail("Overrides section '%s' is declared twice" % section, "OVERRIDE", "mod.vdf")
        seen_sections.add(section)
        if not isinstance(block, list):
            fail("Overrides section '%s' must be a block" % section, "OVERRIDE", "mod.vdf")
        if len(block) > MAX_OVERRIDES_PER_SECTION:
            fail("Overrides section '%s' has more than %d entries" % (section, MAX_OVERRIDES_PER_SECTION),
                 "OVERRIDE", "mod.vdf")
        if section == "settings" and realm != "both":
            fail("Overrides settings requires mod.vdf realm \"both\" (got \"%s\"); client and server must agree" % realm,
                 "OVERRIDE", "mod.vdf")
        for key, value in block:
            total += 1
            if total > MAX_OVERRIDES_TOTAL:
                fail("Overrides has more than %d entries" % MAX_OVERRIDES_TOTAL, "OVERRIDE", "mod.vdf")
            if not isinstance(value, str):
                fail("Overrides %s '%s' must map to a quoted path or name" % (section, key), "OVERRIDE", "mod.vdf")
            if not valid_override_key(key):
                fail("Overrides %s key '%s' must be 1..128 chars, lowercase, use '/', and have no '..' or leading '/'"
                     % (section, key), "OVERRIDE", "mod.vdf")
            if not ((namespace + "/") in value or value.startswith(namespace + SEPARATOR)):
                fail("Overrides %s '%s' value '%s' is not owned by namespace '%s'" % (section, key, value, namespace),
                     "OVERRIDE", "mod.vdf")
            if section in ("models", "settings"):
                rel = value
                if (not rel or rel.startswith("/") or "\\" in rel or ".." in rel.split("/") or len(rel) > 256):
                    fail("Overrides %s '%s' value '%s' is not a safe relative path" % (section, key, value),
                         "OVERRIDE", "mod.vdf")
                if section == "settings":
                    if rel.endswith(".json"):
                        src = rel
                    elif rel.endswith(".rpak"):
                        src = rel[:-5] + ".json"
                    else:
                        fail("Overrides settings '%s' value '%s' must name a .json source (or .rpak with the same-named .json source)"
                             % (key, value), "OVERRIDE", "mod.vdf")
                    if not (root / src).is_file():
                        fail("Overrides settings '%s' is missing its .json source file: %s" % (key, src),
                             "OVERRIDE", src)
                    if not (key.startswith("settings/") and key.endswith(".rpak") and len(key) > 14):
                        fail("Overrides settings key '%s' must be settings/<stock>.rpak" % key, "OVERRIDE", "mod.vdf")
                else:
                    for side in (key, rel):
                        if not (side.startswith("mdl/") and side.endswith(".rmdl") and len(side) > 9) \
                                or side.lower() == "mdl/error.rmdl":
                            fail("Overrides models '%s' -> '%s': both sides must be mdl/<path>.rmdl, and never mdl/error.rmdl"
                                 % (key, value), "OVERRIDE", "mod.vdf")
                    # The model is an asset inside a pak, so its path is not a file here.
                    if not any(p.suffix.lower() == ".rpak" for p in root.rglob("*")):
                        fail("Overrides models '%s' needs an .rpak in the mod that holds '%s'" % (key, value),
                             "OVERRIDE", "mod.vdf")


def valid_patch_value(value):
    if not isinstance(value, str) or not value:
        return False
    if ":" in value:
        op, _, num = value.partition(":")
        if op not in PATCH_OPS:
            return False
    else:
        num = value
    return 1 <= len(num) <= 12 and PATCH_NUM_RE.match(num) is not None


def weapon_fields():
    global _WEAPON_FIELDS
    if _WEAPON_FIELDS is None:
        path = Path(modfmt.__file__).resolve().with_name("weapon_fields.json")
        if not path.is_file():
            fail("weapon_fields.json is missing next to modfmt.py", "WEAPON_PATCH")
        try:
            obj = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            fail("weapon_fields.json could not be read: %s" % e, "WEAPON_PATCH")
        if not isinstance(obj, dict):
            fail("weapon_fields.json must be a JSON object", "WEAPON_PATCH")
        _WEAPON_FIELDS = obj
    return _WEAPON_FIELDS


def closest_key(name, keys):
    keys = list(keys)
    if not keys:
        return None
    matches = difflib.get_close_matches(name, keys, n=1, cutoff=0.2)
    return matches[0] if matches else sorted(keys)[0]


def check_weapon_patches(root, namespace):
    wp = root / "weapon_patches"
    if not wp.exists():
        return
    if not wp.is_dir():
        fail("weapon_patches must be a directory", "WEAPON_PATCH", "weapon_patches")
    patch_files = []
    for p in sorted(wp.rglob("*")):
        rel = p.relative_to(root).as_posix()
        if p.is_dir():
            fail("weapon_patches holds only %s<name>.vdf files: %s" % (namespace + SEPARATOR, rel), "WEAPON_PATCH", rel)
        if p.parent != wp:
            fail("weapon_patches files must sit directly in weapon_patches/: %s" % rel, "WEAPON_PATCH", rel)
        fname = p.name
        if not (fname.startswith(namespace + SEPARATOR) and fname.endswith(".vdf")
                and len(fname) > len(namespace) + len(SEPARATOR) + 4):
            fail("weapon patch '%s' must be named %s<name>.vdf" % (rel, namespace + SEPARATOR), "WEAPON_PATCH", rel)
        patch_files.append(p)
    if len(patch_files) > MAX_WEAPON_PATCH_FILES:
        fail("more than %d weapon patch files" % MAX_WEAPON_PATCH_FILES, "WEAPON_PATCH", "weapon_patches")
    stock = weapon_fields()
    weapons_total = 0
    for p in patch_files:
        rel = p.relative_to(root).as_posix()
        raw = read_bytes_capped(p, MAX_WEAPON_PATCH_BYTES, "WEAPON_PATCH", rel)
        try:
            items = modfmt.parse_vdf(raw.decode("utf-8-sig"))
        except (UnicodeDecodeError, ValueError) as e:
            fail("%s: %s" % (rel, e), "WEAPON_PATCH", rel)
        if len(items) != 1 or items[0][0] != "Weapons" or not isinstance(items[0][1], list):
            fail("%s: top block must be Weapons" % rel, "WEAPON_PATCH", rel)
        for weapon, fields in items[0][1]:
            is_stock = weapon in stock
            if not is_stock:
                if MOD_WEAPON_RE.match(weapon) and len(weapon) <= 63:
                    warn("%s: weapon '%s' is not a stock weapon; fields are not checked against the stock list"
                         % (rel, weapon))
                elif WEAPON_CLASS_RE.match(weapon):
                    close = closest_key(weapon, stock.keys())
                    fail("%s: unknown stock weapon '%s'%s"
                         % (rel, weapon, ("; closest weapon: " + close) if close else ""), "WEAPON_PATCH", rel)
                else:
                    fail("%s: weapon '%s' must be a stock mp_weapon_[a-z0-9_]{1,53} class or a mod weapon id <namespace>__<name>"
                         % (rel, weapon), "WEAPON_PATCH", rel)
            if not isinstance(fields, list):
                fail("%s: weapon '%s' must be a block of fields" % (rel, weapon), "WEAPON_PATCH", rel)
            weapons_total += 1
            if weapons_total > MAX_PATCH_WEAPONS:
                fail("more than %d patched weapons" % MAX_PATCH_WEAPONS, "WEAPON_PATCH", rel)
            if len(fields) > MAX_PATCH_FIELDS:
                fail("%s: weapon '%s' has more than %d fields" % (rel, weapon, MAX_PATCH_FIELDS), "WEAPON_PATCH", rel)
            field_set = set(stock[weapon]) if is_stock else None
            for field, value in fields:
                if not PATCH_FIELD_RE.match(field):
                    fail("%s: field name '%s' is not a stock weapon key" % (rel, field), "WEAPON_PATCH", rel)
                if not valid_patch_value(value):
                    fail("%s: '%s.%s' value '%s' must be set:<n>, add:<n>, mul:<n> or a number"
                         % (rel, weapon, field, value), "WEAPON_PATCH", rel)
                if field_set is not None and field not in field_set:
                    if field == "damage" and "damage_near_value" in field_set:
                        close = "damage_near_value"
                    else:
                        close = closest_key(field, field_set)
                    fail("%s: %s has no numeric field '%s'%s"
                         % (rel, weapon, field, ("; closest key: " + close) if close else ""),
                         "WEAPON_PATCH", rel)


def run(args):
    root = Path(args.folder).resolve()
    missing = [rel for rel in ("manifest.json", "icon.png", "README.md", "mod.vdf") if not (root / rel).is_file()]
    if missing:
        for rel in missing:
            add("missing " + rel, "MISSING_FILE", rel)
        if _JSON:
            raise StopCheck()

    raw = read_bytes_capped(root / "manifest.json", MAX_MANIFEST, "VDF_KEY", "manifest.json")
    try:
        man = json.loads(raw.decode("utf-8"))
    except (ValueError, UnicodeDecodeError) as e:
        fail("manifest.json: %s" % e, "VDF_KEY", "manifest.json")
    if not isinstance(man, dict):
        fail("manifest.json must be a JSON object", "VDF_KEY", "manifest.json")
    name = man.get("name", "")
    version = man.get("version_number", "")
    if not isinstance(name, str) or not TS_NAME.match(name):
        fail("manifest name must be letters, digits and '_' only: " + str(name), "VDF_KEY", "manifest.json")
    if not isinstance(version, str) or not SEMVER.match(version):
        fail("manifest version_number must be Major.Minor.Patch: " + str(version), "VDF_KEY", "manifest.json")
    desc = man.get("description", "")
    if not isinstance(desc, str) or len(desc) > 250:
        fail("manifest description exceeds 250 characters", "VDF_KEY", "manifest.json")
    if not isinstance(man.get("dependencies"), list) or "website_url" not in man:
        fail("manifest needs dependencies (list) and website_url", "VDF_KEY", "manifest.json")

    if png_size(root / "icon.png") != (256, 256):
        fail("icon.png must be 256x256", "ICON_SIZE", "icon.png")

    vdf_raw = read_bytes_capped(root / "mod.vdf", MAX_MOD_VDF, "VDF_KEY", "mod.vdf")
    try:
        vdf = vdf_raw.decode("utf-8")
    except UnicodeDecodeError:
        fail("mod.vdf is not valid UTF-8", "VDF_KEY", "mod.vdf")
    mod_id = vdf_value(vdf, "id") or ""
    team = args.team
    if team is None:
        if "." not in mod_id:
            fail("mod.vdf id '%s' has no team prefix" % mod_id, "VDF_KEY", "mod.vdf")
        team = mod_id.split(".", 1)[0]
    expected = team + "." + name
    if mod_id != expected:
        fail("mod.vdf id is '%s'; the launcher requires '%s'" % (mod_id, expected), "VDF_KEY", "mod.vdf")
    if not MOD_ID.match(mod_id):
        fail("mod id '%s' must be 4-32 letters, digits, '.' or '_'" % mod_id, "VDF_KEY", "mod.vdf")
    if vdf_value(vdf, "version") != version:
        fail("mod.vdf version must match manifest version_number", "VDF_KEY", "mod.vdf")

    namespace = mod_id.replace(".", "_").lower()
    if SEPARATOR in namespace:
        fail("mod id '%s' reads as '%s' in file names; pick another id" % (mod_id, SEPARATOR), "VDF_KEY", "mod.vdf")

    builds = game_builds_of(vdf)
    if builds is None:
        warn("mod.vdf has no GameBuilds block; the launcher treats it as S21 only (add \"GameBuilds\" { \"s30\" \"1\" } for Season 30)")
        builds = []
    elif not builds:
        warn("mod.vdf GameBuilds declares no active build; the launcher treats it as S21 only")
    check_manifest_build_tags(desc, builds, args.check)
    check_http_hosts(vdf)
    check_constants(vdf)
    check_settings(vdf)

    map_prefix = "mp_" + namespace + SEPARATOR
    maps = [m.lower() for m in vdf_block_keys(vdf, "Maps")]
    for m in maps:
        if not (m.startswith(map_prefix) and len(map_prefix) < len(m) <= 63 and MAP_CHARS.match(m)):
            fail("map '%s' must be named %s<name> (letters, digits, '_', at most 63)" % (m, map_prefix), "VDF_KEY", "mod.vdf")

    weapons = [w.lower() for w in vdf_block_keys(vdf, "Weapons")]
    for w in weapons:
        if not (w.startswith("mp_weapon_") and len("mp_weapon_") < len(w) <= 63 and MAP_CHARS.match(w)):
            fail("weapon '%s' must be named mp_weapon_<name> (letters, digits, '_', at most 63)" % w, "VDF_KEY", "mod.vdf")
    weapon_files = {"scripts/weapons/%s.txt" % w for w in weapons}

    tables = [t.lower() for t in vdf_block_keys(vdf, "DatatableOverrides")]
    for t in tables:
        if not DATATABLE_NAME.match(t) or len(tables) > MAX_OVERRIDES:
            fail("invalid or excess datatable override '%s'" % t, "VDF_KEY", "mod.vdf")

    appends = [t.lower() for t in vdf_block_keys(vdf, "DatatableAppends")]
    for t in appends:
        if not DATATABLE_NAME.match(t) or len(appends) > MAX_OVERRIDES:
            fail("invalid or excess datatable append '%s'" % t, "VDF_KEY", "mod.vdf")
        if t in tables:
            fail("datatable '%s' is both replaced and appended" % t, "VDF_KEY", "mod.vdf")
        if not (root / "datatable_append" / (t + ".csv")).is_file():
            fail("declared datatable append '%s' has no datatable_append/%s.csv" % (t, t), "VDF_KEY", "mod.vdf")
    if appends and (vdf_value(vdf, "realm") or "both").lower() != "both":
        fail("a mod that appends datatable rows must be realm \"both\" so client and server tables match", "VDF_KEY", "mod.vdf")

    loc_overrides = [t.lstrip("#") for t in vdf_block_keys(vdf, "LocalizationOverrides")]
    for t in loc_overrides:
        protected = t.upper() in PROTECTED_LOC_TOKENS or any(t.upper().startswith(p) for p in PROTECTED_LOC)
        if not LOC_TOKEN.match(t) or protected or len(loc_overrides) > MAX_OVERRIDES:
            fail("mods may not override localization token '%s'" % t, "VDF_KEY", "mod.vdf")
    check_localization(root, vdf, namespace, loc_overrides)
    check_script_wraps(root, vdf, namespace)
    check_requires_features(vdf)
    check_playlist_ids(root)
    check_scripts_rson(root, namespace)
    check_overrides(root, vdf, namespace)
    check_weapon_patches(root, namespace)
    check_plugins(root, namespace)
    check_engine(root, namespace)
    check_flowstate_names(root)
    check_ui_images(root)

    files = sorted(p for p in root.rglob("*")
                   if p.is_file() and p.relative_to(root).parts[0] != DEV_ONLY_DIR)
    unpacked = sum(p.stat().st_size for p in files)
    if unpacked > MAX_UNPACKED:
        add("the mod unpacks to %d MB; the launcher refuses anything over %d MB" % (unpacked >> 20, MAX_UNPACKED >> 20), "SIZE")
    if len(files) > MAX_FILES:
        add("the mod has %d files; the launcher refuses more than %d" % (len(files), MAX_FILES), "SIZE")
    is_junction = getattr(os.path, "isjunction", None)
    for p in files:
        rel = p.relative_to(root).as_posix()
        if p.is_symlink() or (is_junction is not None and is_junction(p)):
            add("links are not allowed: " + rel, "LINK", rel)
            continue
        if rel.count("/") > MAX_DEPTH:
            add("folders nest deeper than %d: %s" % (MAX_DEPTH, rel), "DEPTH", rel)
        engine_rel = is_engine_path(rel)
        if engine_rel:
            parts = rel.split("/")
            if not _ENGINE:
                continue
            if len(parts) < 3:
                add("engine/ holds only packages with engine.json and src/: " + rel, "PLUGIN_MANIFEST", rel)
                continue
            if rel.lower() in _ENGINE_DLLS or rel.lower().endswith(".pdb") or parts[2].lower() == "src":
                if p.suffix.lower() in ENGINE_SRC_EXT or p.suffix.lower() in (".dll", ".pdb"):
                    pass
                else:
                    add("file type not allowed in an engine package: " + rel, "FILE_TYPE", rel)
            elif parts[2].lower() == "engine.json":
                pass
            else:
                add("unexpected file in engine package: " + rel, "PLUGIN_MANIFEST", rel)
            continue
        if rel.lower() not in weapon_files and not owns(namespace, maps, tables, rel, appends=appends):
            add("'%s' is outside the namespace '%s', the declared maps and datatable overrides/appends" % (rel, namespace),
                "OWNERSHIP", rel)
        if p.suffix.lower() not in ALLOWED_EXT and not is_plugin_source(rel) and not is_plugin_wasm(rel):
            add("file type not allowed in a mod: " + rel, "FILE_TYPE", rel)
        with open(p, "rb") as fh:
            head = fh.read(4)
        if head[:2] == b"MZ" or head == b"\x7fELF":
            add("executable image: " + rel, "FILE_TYPE", rel)
    if _ERRORS:
        raise StopCheck()

    if args.check:
        if not _JSON:
            print("OK  %s  (%d files, id %s)" % (root, len(files), mod_id))
        return

    out = Path(args.out)
    if not out.is_absolute():
        out = Path(__file__).parent / out
    out.mkdir(parents=True, exist_ok=True)
    zpath = out / ("%s-%s-%s.zip" % (args.team, name, version))
    # The launcher refuses an entry that deflates past MAX_COMPRESSION_RATIO (its
    # zip-bomb guard), so an entry that would is stored instead.
    stored = set()
    while True:
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
            for p in files:
                rel = p.relative_to(root).as_posix()
                z.write(p, rel, zipfile.ZIP_STORED if rel in stored else zipfile.ZIP_DEFLATED)
        with zipfile.ZipFile(zpath) as z:
            over = {i.filename for i in z.infolist()
                    if i.compress_size > 0 and i.file_size > i.compress_size * MAX_COMPRESSION_RATIO}
        if not over:
            break
        if over <= stored:
            fail("entries still exceed the compression ratio cap: " + ", ".join(sorted(over)), "FILE_TYPE")
        stored |= over
    if not _JSON:
        for rel in sorted(stored):
            print("stored (compresses past %dx): %s" % (MAX_COMPRESSION_RATIO, rel))
        print("OK  %s  (%d files, id %s)" % (zpath, len(files), mod_id))


def main(argv=None):
    global _JSON, _COMMUNITY, _ENGINE
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--team", default=None, help="Thunderstore team the package is uploaded under")
    ap.add_argument("--out", default="dist")
    ap.add_argument("--check", action="store_true", help="validate only, do not write a zip")
    ap.add_argument("--json", action="store_true", help="print the result as one JSON object on stdout")
    ap.add_argument("--community", action="store_true", help="allow plugins/<id>/plugin.wasm")
    ap.add_argument("--engine", action="store_true", help="allow engine/<id>/ native engine mod packages")
    args = ap.parse_args(argv)
    _JSON = args.json
    _COMMUNITY = args.community
    _ENGINE = args.engine
    if not args.team and not args.check:
        ap.error("the following arguments are required: --team")
    try:
        run(args)
    except StopCheck:
        if _JSON:
            print(json.dumps({"ok": False, "errors": _ERRORS, "warnings": _WARNINGS}, ensure_ascii=True))
        return 1
    if _JSON:
        print(json.dumps({"ok": True, "errors": [], "warnings": _WARNINGS}, ensure_ascii=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
