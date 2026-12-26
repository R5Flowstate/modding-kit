"""r5f: mod and plugin authoring CLI for R5Flowstate."""
import argparse
import json
import os
import re
import struct
import subprocess
import sys
import zlib
from pathlib import Path

sys.dont_write_bytecode = True

_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))
import modfmt
import sound
import ui_atlas

ROOT = _HERE
KIT_TOOLS = _HERE.parent / "tools"
MAX_FILE = 1024 * 1024
MOD_ID_RE = modfmt.MOD_ID_RE
TS_NAME = re.compile(r"^[A-Za-z0-9_]+$")
PLUGIN_ID_RE = re.compile(r"^[a-z0-9_]{3,32}$")
PLUGIN_CAPS = (
    "log", "convars", "script", "events", "usercmd", "entities", "net", "storage",
    "files", "timers", "http",
)
PLUGIN_V2_CAPS = ("files", "timers", "http")

MAIN_C = """#include "cafe_plugin.h"

int32_t cafe_plugin_init(void)
{
\treturn CAFE_OK;
}

/* wasm links every callback, so define the ones you do not use. */
int32_t cafe_plugin_shutdown(void) { return CAFE_OK; }
int32_t cafe_on_level_init(void) { return CAFE_OK; }
int32_t cafe_on_level_shutdown(void) { return CAFE_OK; }
int32_t cafe_on_frame(void) { return CAFE_OK; }
int32_t cafe_on_client_connect(int32_t slot) { return 1; }
int32_t cafe_on_client_disconnect(int32_t slot) { return CAFE_OK; }
int32_t cafe_on_chat(int32_t slot, int32_t teamOnly) { return 1; }
int32_t cafe_on_usercmd(int32_t slot) { return CAFE_OK; }
int32_t cafe_on_net(int32_t slot) { return CAFE_OK; }
int32_t cafe_on_native(int32_t vm, int32_t fnId) { return CAFE_OK; }
int32_t cafe_on_command(int32_t cmdId) { return CAFE_OK; }
int32_t cafe_on_timer(int32_t id) { return CAFE_OK; }
int32_t cafe_on_http(int32_t id, int32_t status, int32_t bodyLen) { return CAFE_OK; }

CAFE_NATIVE_ENTRY()
"""


def die(msg):
    print("error: " + msg, file=sys.stderr)
    raise SystemExit(1)


def write_bytes(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def write_ascii(path, text):
    write_bytes(path, text.encode("ascii"))


def read_json(path, limit, what):
    if not path.is_file():
        die("%s not found: %s" % (what, path))
    if path.stat().st_size > limit:
        die("%s exceeds %d bytes" % (what, limit))
    try:
        return json.loads(path.read_bytes().decode("utf-8"))
    except (ValueError, UnicodeDecodeError) as e:
        die("%s is not valid JSON: %s" % (what, e))


def read_vdf_text(root):
    path = root / "mod.vdf"
    if not path.is_file():
        return None
    if path.stat().st_size > MAX_FILE:
        die("mod.vdf exceeds %d bytes" % MAX_FILE)
    try:
        return path.read_bytes().decode("utf-8")
    except UnicodeDecodeError:
        die("mod.vdf is not valid UTF-8")


def mod_namespace(root):
    text = read_vdf_text(root)
    if text is None:
        die("missing mod.vdf in %s" % root)
    mod_id = modfmt.vdf_value(text, "id") or ""
    if not mod_id:
        die("mod.vdf has no id")
    return mod_id, modfmt.namespace_of(mod_id)


def parse_new_id(mod_id):
    if "__" in mod_id.replace(".", "_"):
        die("mod id '%s' reads as '%s' in file names; pick another id" % (mod_id, mod_id.replace(".", "_")))
    if not MOD_ID_RE.match(mod_id):
        die("mod id must match [A-Za-z][A-Za-z0-9._]{3,31}: " + mod_id)
    team, sep, name = mod_id.partition(".")
    if not sep or not team or not name or "." in name:
        die("mod id must be <Team>.<Name>: " + mod_id)
    if not TS_NAME.match(team) or not TS_NAME.match(name):
        die("Team and Name must be letters, digits and '_' only: " + mod_id)
    return team, name


def solid_png(width, height, rgb):
    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff))
    row = b"\x00" + bytes(rgb) * width
    raw = row * height
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def builds_tag(builds):
    if "s30" in builds and "s21" in builds:
        return "[S21][S30] "
    if "s30" in builds:
        return "[S30] "
    return ""


def parse_builds(value):
    items = split_list(value) if value is not None else ["s30"]
    if not items:
        die("--builds must name at least one build: s21 or s30")
    builds = []
    for item in items:
        build = item.lower()
        if build not in modfmt.KNOWN_BUILDS:
            die("unknown build '%s'; choose from %s" % (item, ", ".join(modfmt.KNOWN_BUILDS)))
        if build not in builds:
            builds.append(build)
    return builds


def render_mod_vdf(team, name, mod_id, description, version, realm, maps=(), builds=("s30",), template_blocks=""):
    lines = [
        '"mod"',
        "{",
        '\t"author"\t\t"%s"' % team,
        '\t"name"\t\t\t"%s"' % name,
        '\t"id"\t\t\t"%s"' % mod_id,
        '\t"description"\t"%s"' % description,
        '\t"version"\t\t"%s"' % version,
        '\t"realm"\t\t\t"%s"' % realm,
    ]
    if builds:
        lines.append("")
        lines.append('\t"GameBuilds"')
        lines.append("\t{")
        for b in builds:
            lines.append('\t\t"%s"\t"1"' % b)
        lines.append("\t}")
    if maps:
        lines.append("")
        lines.append('\t"Maps"')
        lines.append("\t{")
        for m in maps:
            lines.append('\t\t"%s"\t"1"' % m)
        lines.append("\t}")
    if template_blocks:
        lines.append(template_blocks.rstrip("\n"))
    lines.append("}")
    return "\n".join(lines) + "\n"


def template_extras(namespace, mod_id):
    convar = (namespace + "_enabled")[:63]
    vdf = (
        '\n\t"Constants"\n\t{\n'
        '\t\t"HAS_SELF"\t"%s"\n'
        '\t}\n\n'
        '\t"ConVars"\n\t{\n'
        '\t\t"%s"\n\t\t{\n'
        '\t\t\t"flags"\t\t"ARCHIVE RELEASE"\n'
        '\t\t\t"helpText"\t"Example toggle setting for the template mod."\n'
        '\t\t\t"Values"\n\t\t\t{\n'
        '\t\t\t\t"default"\t"1"\n'
        '\t\t\t\t"min"\t\t"0"\n'
        '\t\t\t\t"max"\t\t"1"\n'
        '\t\t\t}\n'
        '\t\t\t"Setting"\n\t\t\t{\n'
        '\t\t\t\t"label"\t\t"Enabled"\n'
        '\t\t\t\t"category"\t"Template"\n'
        '\t\t\t\t"type"\t\t"toggle"\n'
        '\t\t\t}\n'
        '\t\t}\n'
        '\t}\n'
    ) % (mod_id, convar)
    chat_cmd = (namespace[:26] + "_hello")
    con_cmd = (namespace[:22] + "_ping")
    if len(chat_cmd) > 32:
        chat_cmd = chat_cmd[:32]
    if len(con_cmd) > 63:
        con_cmd = con_cmd[:63]
    return vdf, con_cmd, chat_cmd


def template_script(dotted, mod_id, con_cmd, chat_cmd):
    return (
        "global function CodeCallback_%s_ModInit\n\n"
        "const string SAMPLE_FILE = \"state.json\"\n\n"
        "void function OnPing( array<string> args )\n"
        "{\n"
        "\ttable state = Flowstate_LoadJSONFile( FLOWSTATE_MOD_ID, SAMPLE_FILE )\n"
        "\tint count = 0\n"
        "\tif ( \"count\" in state )\n"
        "\t\tcount = expect int( state[\"count\"] )\n"
        "\tcount++\n"
        "\ttable nextState = {}\n"
        "\tnextState[\"count\"] <- count\n"
        "\tFlowstate_SaveJSONFile( FLOWSTATE_MOD_ID, SAMPLE_FILE, nextState )\n"
        "\tprintt( \"[%s] pong #\" + string( count ) )\n"
        "}\n\n"
        "void function OnHello( entity player, array<string> args )\n"
        "{\n"
        "\tFlowstate_ChatPrint( player, \"Hello from %s\" )\n"
        "}\n\n"
        "void function CodeCallback_%s_ModInit()\n"
        "{\n"
        "\tFlowstate_AddConCommand( \"%s\", OnPing, \"Increment the JSON counter and print pong\" )\n"
        "\tFlowstate_AddChatCommand( \"%s\", OnHello, \"Say hello from this mod\" )\n"
        "#if HAS_SELF\n"
        "\tprintt( \"[%s] loaded with constants\" )\n"
        "#else\n"
        "\tprintt( \"[%s] loaded\" )\n"
        "#endif\n"
        "}\n"
        % (dotted, mod_id, mod_id, dotted, con_cmd, chat_cmd, mod_id, mod_id)
    )


def scaffold(mod_id, dir_arg, map_mod, builds):
    team, name = parse_new_id(mod_id)
    namespace = modfmt.namespace_of(mod_id)
    dotted = mod_id.replace(".", "_")
    base = Path(dir_arg if dir_arg else ".")
    folder = base / name
    if folder.exists():
        die("already exists: %s" % folder)
    map_name = None
    if map_mod:
        map_name = "mp_%s__%s" % (namespace, name.lower())
        if len(map_name) > 63:
            die("map name '%s' is %d chars; the limit is 63" % (map_name, len(map_name)))
    folder.mkdir(parents=True)
    desc = builds_tag(builds) + name + " mod"
    man = {
        "name": name,
        "version_number": "0.1.0",
        "website_url": "",
        "description": desc,
        "dependencies": [],
    }
    write_ascii(folder / "manifest.json", json.dumps(man, indent=2) + "\n")
    write_bytes(folder / "icon.png", solid_png(256, 256, (0x2b, 0x2f, 0x3a)))
    blocks = ""
    if not map_mod:
        blocks, con_cmd, chat_cmd = template_extras(namespace, mod_id)
    vdf = render_mod_vdf(team, name, mod_id, desc, "0.1.0", "both",
                         (map_name,) if map_name else (), builds, blocks)
    write_ascii(folder / "mod.vdf", vdf)
    readme = "# %s\n\n%s mod for R5Flowstate.\n" % (name, name)
    if map_name:
        readme += ("\nMap: %s (placeholder). Put the map files in maps/ once the map is built.\n" % map_name)
    else:
        readme += ("\nEntry points: console command `%s` and chat command `!%s`.\n"
                   "The ping command saves a small JSON file under the mod data folder.\n" % (con_cmd, chat_cmd))
    write_ascii(folder / "README.md", readme)
    nut_dir = folder / "scripts" / "vscripts" / namespace / "server"
    if map_mod:
        nut = ("global function CodeCallback_%s_ModInit\n\n"
               "void function CodeCallback_%s_ModInit()\n{\n\tprintt( \"[%s] loaded\" )\n}\n"
               % (dotted, dotted, mod_id))
    else:
        nut = template_script(dotted, mod_id, con_cmd, chat_cmd)
    write_ascii(nut_dir / "main.nut", nut)
    expected = modfmt.expected_rson(folder, namespace)
    if expected is None:
        die("internal: scaffold produced no scripts.rson")
    write_ascii(modfmt.rson_path(folder), expected)
    print("created %s (%s)" % (folder, mod_id))
    return 0


def cmd_mod_new(args):
    return scaffold(args.id, args.dir, False, parse_builds(args.builds))


def cmd_map_new(args):
    return scaffold(args.id, args.dir, True, parse_builds(args.builds))


def sync_folder(root, namespace, check):
    expected = modfmt.expected_rson(root, namespace)
    if expected is None:
        return 0
    want = expected.encode("utf-8")
    target = modfmt.rson_path(root)
    have = None
    if target.is_file():
        if target.stat().st_size > MAX_FILE:
            have = b"<oversize>"
        else:
            have = target.read_bytes()
    if have == want:
        return 0
    if check:
        state = "missing" if have is None else "out of date"
        print("scripts/vscripts/scripts.rson is %s; run `r5f mod sync`" % state, file=sys.stderr)
        return 1
    write_bytes(target, want)
    print("wrote scripts/vscripts/scripts.rson")
    return 0


def cmd_mod_sync(args):
    root = Path(args.folder).resolve()
    if not root.is_dir():
        die("not a folder: " + str(root))
    _, namespace = mod_namespace(root)
    return sync_folder(root, namespace, args.check)


def _package_flags(args):
    return [f for f, on in (("--community", args.community), ("--engine", args.engine)) if on]


def cmd_mod_check(args):
    cmd = [sys.executable, "-I", str(ROOT / "build.py"), args.folder, "--check"]
    if args.json:
        cmd.append("--json")
    if args.team:
        cmd += ["--team", args.team]
    return subprocess.run(cmd + _package_flags(args)).returncode


def cmd_mod_publish(args):
    cmd = [sys.executable, "-I", str(ROOT / "build.py"), args.folder, "--team", args.team]
    if args.out:
        cmd += ["--out", args.out]
    return subprocess.run(cmd + _package_flags(args)).returncode


def ensure_mod_vdf(root, builds):
    vdf_path = root / "mod.vdf"
    if vdf_path.is_file():
        return
    man_path = root / "manifest.json"
    if not man_path.is_file():
        die("missing manifest.json and mod.vdf in %s" % root)
    man = read_json(man_path, 256 * 1024, "manifest.json")
    if not isinstance(man, dict):
        die("manifest.json must be a JSON object")
    name = man.get("name") or root.name
    if not isinstance(name, str) or not TS_NAME.match(name):
        die("manifest name must be letters, digits and '_' only")
    team = root.name.split(".", 1)[0] if "." in root.name else root.name
    if not TS_NAME.match(team):
        die("cannot derive a team name from folder '%s'; write mod.vdf by hand" % root.name)
    mod_id = team + "." + name
    version = man.get("version_number")
    if not isinstance(version, str):
        version = "0.1.0"
    desc = man.get("description")
    if not isinstance(desc, str) or not desc:
        desc = builds_tag(builds) + name + " mod"
    desc = desc.replace('"', "'").replace("\r", " ").replace("\n", " ")
    write_ascii(vdf_path, render_mod_vdf(team, name, mod_id, desc, version, "both", builds=builds))
    print("wrote mod.vdf (%s)" % mod_id)


def is_junction(path):
    fn = getattr(os.path, "isjunction", None)
    return bool(fn(path)) if fn is not None else False


def create_junction(link_path, target):
    link_path.parent.mkdir(parents=True, exist_ok=True)
    if os.path.lexists(link_path):
        if not is_junction(link_path):
            die("refusing to replace existing path (not a junction): %s" % link_path)
        if os.path.normcase(os.path.realpath(link_path)) != os.path.normcase(os.path.realpath(target)):
            die("existing junction points elsewhere: %s" % link_path)
        return
    cmd = ["cmd", "/c", "mklink", "/J", str(link_path), str(target)]
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if proc.returncode != 0:
        die("could not create junction %s -> %s: %s" % (link_path, target, proc.stdout.strip()))


def cmd_mod_dev(args):
    root = Path(args.folder).resolve()
    if not root.is_dir():
        die("not a folder: " + str(root))
    ensure_mod_vdf(root, parse_builds(args.builds))
    mod_id, namespace = mod_namespace(root)
    sync_folder(root, namespace, False)
    profile = Path(args.link).resolve() if args.link else None
    link_path = profile / "mods" / mod_id if profile is not None else None
    if profile is not None and not args.print_only:
        create_junction(link_path, root)
    if link_path is not None:
        path_text = "%s -> %s" % (link_path, root)
    else:
        path_text = "<PROFILE_DIR>\\mods\\%s (pass --link <PROFILE_DIR> to create the junction)" % mod_id
    print("mod: %s" % mod_id)
    print("profile mods path: %s" % path_text)
    print("dev profile: start the game with the launcher's Dev profile.")
    print("the game is started by the user; r5f does not launch the game or dedicated server.")
    return 0


def split_list(value):
    if value is None:
        return None
    return [item.strip() for item in value.split(",") if item.strip()]


def valid_host(h):
    return modfmt.host_error(h) is None


def validate_plugin_id(pid):
    if len(pid) > 32:
        die("plugin id '%s' is %d characters; the limit is 32 ([a-z0-9_]{3,32})" % (pid, len(pid)))
    if not PLUGIN_ID_RE.match(pid):
        die("plugin id must match [a-z0-9_]{3,32} (3 to 32 lowercase letters, digits, '_'): " + pid)


def cmd_plugin_new(args):
    pid = args.id
    mod_dir = None
    if args.mod:
        mod_dir = Path(args.mod).resolve()
        if not mod_dir.is_dir():
            die("not a folder: " + str(mod_dir))
        if args.dir:
            die("use --mod or --dir, not both")
        mod_id, namespace = mod_namespace(mod_dir)
        if "__" not in pid:
            pid = namespace + "__" + pid
        elif not pid.startswith(namespace + "__"):
            die("plugin id '%s' must start with '%s__' for mod %s" % (pid, namespace, mod_id))
    validate_plugin_id(pid)
    caps_arg = split_list(args.caps)
    if args.caps is None:
        caps = ["log"]
    else:
        if not caps_arg:
            die("--caps must name at least one cap")
        caps = caps_arg
    if len(caps) > 12:
        die("caps allows at most 12 names")
    seen = set()
    for cap in caps:
        if cap not in PLUGIN_CAPS:
            die("unknown cap '%s' (choose from: %s)" % (cap, " ".join(PLUGIN_CAPS)))
        if cap in seen:
            die("duplicate cap '%s'" % cap)
        seen.add(cap)
    hosts = split_list(args.hosts) or []
    if len(hosts) > 8:
        die("--hosts allows at most 8 hostnames")
    for h in hosts:
        bad_host = modfmt.host_error(h)
        if bad_host:
            die(bad_host)
    if hosts and "http" not in seen:
        die("hosts requires the http cap")
    if "http" in seen and not hosts:
        die("the http cap requires --hosts")
    api = 2 if ("hosts" in seen or any(c in PLUGIN_V2_CAPS for c in seen)) else 1
    if mod_dir is not None:
        folder = mod_dir / "plugins" / pid
    else:
        folder = Path(args.dir if args.dir else ".") / pid
    if folder.exists():
        die("already exists: %s" % folder)
    (folder / "src").mkdir(parents=True)
    meta = {
        "id": pid,
        "version": "1.0.0",
        "tier": "wasm",
        "realm": args.realm,
        "api": api,
        "caps": caps,
    }
    if hosts:
        meta["hosts"] = hosts
    write_ascii(folder / "plugin.json", json.dumps(meta, indent=2) + "\n")
    write_ascii(folder / "src" / "main.c", MAIN_C)
    print("created %s (%s)" % (folder, pid))
    return 0


def _sdk_tool(args, bundled, rel):
    """--sdk, then R5F_S30_SDK, then the copy that ships with the modding kit."""
    sdk_arg = getattr(args, "sdk", None) or os.environ.get("R5F_S30_SDK")
    if not sdk_arg:
        if bundled.is_file():
            return bundled
        die("R5F_S30_SDK is not set; set it to the s30-sdk folder or pass --sdk")
    tool = Path(sdk_arg) / "tools" / rel
    if not tool.is_file():
        die("tools/%s not found under SDK: %s" % (rel, sdk_arg))
    return tool


def cmd_plugin_build(args):
    build_plugin = _sdk_tool(args, KIT_TOOLS / "build_plugin.py", "plugin/build_plugin.py")
    tc_arg = args.toolchain or os.environ.get("CAFE_WASI_SDK")
    if not tc_arg:
        die("CAFE_WASI_SDK is not set; set it to the wasi-sdk folder or pass --toolchain")
    toolchain = Path(tc_arg)
    folder = Path(args.folder).resolve()
    if not folder.is_dir():
        die("not a folder: %s" % folder)
    out = Path(args.out).resolve() if args.out else (Path.cwd() / "build" / "plugins" / folder.name).resolve()
    cmd = [sys.executable, "-I", str(build_plugin), str(folder), "--toolchain", str(toolchain),
           "--out", str(out), "--tier", args.tier]
    return subprocess.run(cmd).returncode


def _engine_tool(args, name):
    return _sdk_tool(args, KIT_TOOLS / "engine_mod" / name, "engine_mod/" + name)


def cmd_engine_new(args):
    eid = args.id
    mod_dir = None
    if args.mod:
        mod_dir = Path(args.mod).resolve()
        if not mod_dir.is_dir():
            die("not a folder: " + str(mod_dir))
        if args.dir:
            die("use --mod or --dir, not both")
        mod_id, namespace = mod_namespace(mod_dir)
        if "__" not in eid:
            eid = namespace + "__" + eid
        elif not eid.startswith(namespace + "__"):
            die("engine mod id '%s' must start with '%s__' for mod %s" % (eid, namespace, mod_id))
    elif "__" not in eid:
        die("engine mod id must be <namespace>__<name>: " + eid)
    if not re.match(r"^[a-z0-9_]{3,32}$", eid):
        die("engine mod id must match [a-z0-9_]{3,32}")
    if args.product not in ("client", "server", "both"):
        die("--product must be client, server or both")
    base = mod_dir / "engine" if mod_dir is not None else (Path(args.dir) if args.dir else Path("."))
    folder = base / eid
    if folder.exists():
        die("already exists: %s" % folder)
    (folder / "src").mkdir(parents=True)
    products = {}
    for prod in (("client", "server") if args.product == "both" else (args.product,)):
        products[prod] = {
            "file": prod + ".dll",
            "sha256": "0" * 64,
            "size": 1,
            "builds": [args.build if args.build is not None else 0],
        }
    man = {"id": eid, "version": "1.0.0", "api": 1, "products": products}
    write_ascii(folder / "engine.json", json.dumps(man, indent=2) + "\n")
    src = ('#include "flowstate_engine.hpp"\n\n'
           'extern "C" __declspec(dllexport) bool FlowstateEngine_Init(const FlowstateEngineApi* api, FlowstateEngineMod* self)\n'
           '{\n'
           '\tif (!api || !self || api->version < 1 || self->size < sizeof(FlowstateEngineMod))\n'
           '\t\treturn false;\n'
           '\t(void)api;\n'
           '\t(void)self;\n'
           '\treturn true;\n'
           '}\n')
    write_ascii(folder / "src" / "main.cpp", src)
    print("created %s (%s)" % (folder, eid))
    return 0


def cmd_engine_build(args):
    folder = Path(args.folder).resolve()
    if not folder.is_dir():
        die("not a folder: %s" % folder)
    cmd = [sys.executable, "-I", str(_engine_tool(args, "build.py")), str(folder)]
    if args.product:
        cmd += ["--product", args.product]
    if args.builds:
        cmd += ["--builds", args.builds]
    if args.out:
        cmd += ["--out", str(Path(args.out).resolve())]
    return subprocess.run(cmd).returncode


def cmd_engine_check(args):
    folder = Path(args.folder).resolve()
    cmd = [sys.executable, "-I", str(_engine_tool(args, "check.py")), str(folder)]
    if args.json:
        cmd.append("--json")
    return subprocess.run(cmd).returncode


def build_parser():
    ap = argparse.ArgumentParser(prog="r5f", description="R5Flowstate mod and plugin CLI")
    sub = ap.add_subparsers(dest="group", required=True)

    mod = sub.add_parser("mod")
    mod_sub = mod.add_subparsers(dest="action", required=True)
    p = mod_sub.add_parser("new")
    p.add_argument("id")
    p.add_argument("--dir", default=None)
    p.add_argument("--builds", default=None, help="comma list of game builds: s30 (default), s21, or s21,s30")
    p.set_defaults(func=cmd_mod_new)
    p = mod_sub.add_parser("sync")
    p.add_argument("folder")
    p.add_argument("--check", action="store_true")
    p.set_defaults(func=cmd_mod_sync)
    p = mod_sub.add_parser("check")
    p.add_argument("--community", action="store_true", help="allow plugins/<id>/plugin.wasm")
    p.add_argument("--engine", action="store_true", help="allow engine/<id>/ native engine mod packages")
    p.add_argument("folder")
    p.add_argument("--team", default=None)
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_mod_check)
    p = mod_sub.add_parser("dev")
    p.add_argument("folder")
    p.add_argument("--link", default=None)
    p.add_argument("--builds", default=None, help="comma list of game builds for a generated mod.vdf: s30 (default), s21, or s21,s30")
    p.add_argument("--print", dest="print_only", action="store_true")
    p.set_defaults(func=cmd_mod_dev)
    p = mod_sub.add_parser("publish")
    p.add_argument("--community", action="store_true", help="allow plugins/<id>/plugin.wasm")
    p.add_argument("--engine", action="store_true", help="allow engine/<id>/ native engine mod packages")
    p.add_argument("folder")
    p.add_argument("--team", required=True)
    p.add_argument("--out", default=None)
    p.set_defaults(func=cmd_mod_publish)

    plugin = sub.add_parser("plugin")
    plugin_sub = plugin.add_subparsers(dest="action", required=True)
    p = plugin_sub.add_parser("new")
    p.add_argument("id")
    p.add_argument("--realm", choices=("server", "client", "both"), required=True)
    p.add_argument("--caps", default=None)
    p.add_argument("--hosts", default=None)
    p.add_argument("--dir", default=None)
    p.add_argument("--mod", default=None, help="mod folder; prefix the id with its namespace and write into <folder>/plugins/")
    p.set_defaults(func=cmd_plugin_new)
    p = plugin_sub.add_parser("build")
    p.add_argument("folder")
    p.add_argument("--tier", choices=("wasm", "native"), required=True)
    p.add_argument("--out", default=None)
    p.add_argument("--sdk", default=None)
    p.add_argument("--toolchain", default=None)
    p.set_defaults(func=cmd_plugin_build)

    engine = sub.add_parser("engine")
    engine_sub = engine.add_subparsers(dest="action", required=True)
    p = engine_sub.add_parser("new")
    p.add_argument("id")
    p.add_argument("--mod", default=None, help="mod folder; write into <folder>/engine/")
    p.add_argument("--dir", default=None)
    p.add_argument("--product", choices=("client", "server", "both"), default="both")
    p.add_argument("--build", type=lambda s: int(s, 0), default=None)
    p.set_defaults(func=cmd_engine_new)
    p = engine_sub.add_parser("build")
    p.add_argument("folder")
    p.add_argument("--product", choices=("client", "server", "both"), default=None)
    p.add_argument("--builds", default=None)
    p.add_argument("--out", default=None)
    p.add_argument("--sdk", default=None)
    p.set_defaults(func=cmd_engine_build)
    p = engine_sub.add_parser("check")
    p.add_argument("folder")
    p.add_argument("--json", action="store_true")
    p.add_argument("--sdk", default=None)
    p.set_defaults(func=cmd_engine_check)

    sound.add_parsers(sub)
    ui_atlas.add_parsers(sub)

    map_parser = sub.add_parser("map")
    map_sub = map_parser.add_subparsers(dest="action", required=True)
    p = map_sub.add_parser("new")
    p.add_argument("id")
    p.add_argument("--dir", default=None)
    p.add_argument("--builds", default=None, help="comma list of game builds: s30 (default), s21, or s21,s30")
    p.set_defaults(func=cmd_map_new)
    return ap


def main(argv=None):
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
