"""Generate weapon_fields.json: top-level numeric keys of each stock weapon file.

    py tools/r5f/gen_weapon_fields.py --weapons-dir <s30-platform>/scripts/weapons

Reads every mp_weapon_*.txt, keeps direct numeric children of the WeaponData
block, and writes a sorted compact JSON object keyed by weapon class.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True

_TOKEN = re.compile(r'//[^\n]*|"((?:[^"\\]|\\.)*)"|([{}])|([^\s{}"]+)')
_NUM = re.compile(r"^[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?$")


def top_numeric_fields(text):
    toks = []
    for m in _TOKEN.finditer(text):
        if m.group(1) is not None:
            toks.append(("s", m.group(1)))
        elif m.group(2) is not None:
            toks.append((m.group(2), m.group(2)))
        elif m.group(3) is not None:
            toks.append(("bare", m.group(3)))
    names = set()
    i = 0
    while i < len(toks):
        if toks[i] == ("s", "WeaponData"):
            i += 1
            break
        i += 1
    while i < len(toks) and toks[i][0] != "{":
        i += 1
    if i >= len(toks):
        return []
    i += 1
    depth = 1
    while i < len(toks):
        kind, val = toks[i]
        if kind == "s":
            if i + 1 >= len(toks):
                break
            nkind, nval = toks[i + 1]
            if nkind == "{":
                depth += 1
                i += 2
                continue
            if nkind == "}":
                depth -= 1
                i += 2
                continue
            if depth == 1 and nkind == "s" and _NUM.match(nval):
                names.add(val)
            i += 2
            continue
        if kind == "}":
            depth -= 1
            i += 1
            if depth == 0:
                break
            continue
        if kind == "{":
            depth += 1
        i += 1
    return sorted(names)


def generate(weapons_dir):
    weapons_dir = Path(weapons_dir)
    if not weapons_dir.is_dir():
        raise SystemExit("weapons dir not found: %s" % weapons_dir)
    data = {}
    for path in sorted(weapons_dir.glob("mp_weapon_*.txt")):
        if not path.is_file():
            continue
        text = path.read_bytes().decode("utf-8", errors="replace")
        fields = top_numeric_fields(text)
        if fields:
            data[path.stem] = fields
    return data


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--weapons-dir", default=None)
    ap.add_argument("--out", default=None)
    args = ap.parse_args(argv)
    weapons_dir = args.weapons_dir
    if not weapons_dir:
        base = os.environ.get("R5F_S30_PLATFORM")
        if base:
            weapons_dir = Path(base) / "scripts" / "weapons"
        else:
            ap.error("pass --weapons-dir or set R5F_S30_PLATFORM")
    data = generate(weapons_dir)
    out = Path(args.out) if args.out else Path(__file__).resolve().with_name("weapon_fields.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=True) + "\n",
                   encoding="ascii", newline="\n")
    print("wrote %s (%d weapons)" % (out, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
