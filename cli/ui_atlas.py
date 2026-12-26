"""r5f ui: measure and stream the UI images in a mod's rpaks.

The game keeps every UI image in two fixed textures cut into 32x32 tiles, shared by the base game
and all mods. A resident image holds all its tiles for as long as its pak is loaded, on screen or
not, and the base game's own icons go blurry when too few are left. A streamed image holds one tile
and takes the rest only while it is drawn. That is how the base game ships its UI.
"""
import hashlib
import io
import json
import mmap
import os
import struct
import sys
from pathlib import Path

# One mod's always-loaded paks together. The base game leaves about 6000 free for everything.
PINNED_LIMIT = 256
TILE = 32
STRIDE = 31
PAGE = 4096
MAX_STREAMS = 4
# imgFlags of a plain resident image -> (block bytes, dxgi format, streamed imgFlags)
RESIDENT = {0xC1: (8, 71, 0xC5), 0xC2: (16, 99, 0xCA)}
STREAMABLE = 2
BORDERED = -2


class PakError(ValueError):
    pass


def grid(px, flags, shift):
    return max(1, (px + ((~(flags >> shift)) & 2) + 29) // STRIDE)


class Pak:
    """Tables of an uncompressed rpak v8, read in place."""

    def __init__(self, b):
        self.b = b
        if len(b) < 128 or b[:4] != b"RPak" or struct.unpack_from("<H", b, 4)[0] != 8:
            raise PakError("not an rpak version 8")
        if struct.unpack_from("<Q", b, 0x18)[0] != struct.unpack_from("<Q", b, 0x30)[0]:
            raise PakError("the pak is compressed; build it uncompressed")
        self.names, opt, hunks, pages, patches = struct.unpack_from("<5H", b, 0x48)
        if patches:
            raise PakError("patch paks are not supported")
        ptrs, assets, uses, deps, ext, ext_size = struct.unpack_from("<6I", b, 0x54)
        blobs = struct.unpack_from("<I", b, 0x74)[0]
        page_tab = 0x80 + self.names + opt + 16 * hunks
        table = page_tab + 12 * pages + 8 * ptrs
        pos = table + 80 * assets + 8 * uses + 4 * deps + 4 * ext + ext_size + blobs
        if pos > len(b):
            raise PakError("the pak is truncated")
        self.streams = [s.decode("latin1") for s in bytes(b[0x80:0x80 + self.names]).split(b"\0") if s]
        self.base, self.size = [], []
        for i in range(pages):
            n = struct.unpack_from("<I", b, page_tab + 12 * i + 8)[0]
            self.base.append(pos)
            self.size.append(n)
            pos += n
        if pos != len(b):
            raise PakError("the pak tables do not match its size")
        self.images = [Image(self, table + 80 * i) for i in range(assets)
                       if b[table + 80 * i + 0x4C:table + 80 * i + 0x50] == b"uiia"]

    def at(self, page, off, need):
        if page >= len(self.base) or off + need > self.size[page]:
            raise PakError("an image points outside its page")
        return self.base[page] + off


class Image:
    def __init__(self, pak, entry):
        b = pak.b
        self.entry = entry
        self.guid = struct.unpack_from("<Q", b, entry)[0]
        self.head = pak.at(*struct.unpack_from("<II", b, entry + 0x10), 64)
        self.data = pak.at(*struct.unpack_from("<II", b, entry + 0x18), 48)
        self.flags = struct.unpack_from("<H", b, self.head + 18)[0]
        self.state = b[self.head + 21]
        self.border = struct.unpack_from("<h", b, self.head + 22)[0]
        self.w, self.h, self.lo_w, self.lo_h = struct.unpack_from("<4H", b, self.data + 32)
        self.pixels = struct.unpack_from("<II", b, self.data + 40)
        self.pinned = grid(self.lo_w, self.flags, 5) * grid(self.lo_h, self.flags, 6)

    @property
    def streamed(self):
        return bool(self.flags & 0xC)

    def __str__(self):
        return "0x%016X %dx%d" % (self.guid, self.w, self.h)


def measure(path):
    """-> {"streams": [names], "images": n, "streamed": n, "pinned": tiles, "largest": [text]}"""
    with open(path, "rb") as fh:
        if os.fstat(fh.fileno()).st_size < 128:
            raise PakError("not an rpak version 8")
        with mmap.mmap(fh.fileno(), 0, access=mmap.ACCESS_READ) as m:
            pak = Pak(m)
            pak.b = None
            top = sorted(pak.images, key=lambda i: -i.pinned)[:3]
            return {"streams": pak.streams, "images": len(pak.images),
                    "streamed": sum(i.streamed for i in pak.images),
                    "pinned": sum(i.pinned for i in pak.images),
                    "largest": ["%s (%d tiles)" % (i, i.pinned) for i in top if i.pinned > 1]}


def preload_names(path):
    """Every pak a preload.rson lists."""
    names = []
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    for line in text.splitlines():
        for tok in line.split("//", 1)[0].replace('"', " ").replace("[", " ").replace("]", " ").replace(",", " ").split():
            if tok.lower().endswith(".rpak") and tok.lower() not in names:
                names.append(tok.lower())
    return names


def check_mod(root):
    """-> (errors [(text, file)], warnings [text], pinned tiles) for a mod folder's client paks."""
    root = Path(root)
    errors, warnings, pinned = [], [], []
    folder = root / "paks" / "Win64"
    if not folder.is_dir():
        return errors, warnings, 0
    here = {p.name.lower(): p for p in folder.iterdir() if p.is_file()}
    listed = preload_names(here["preload.rson"]) if "preload.rson" in here else []
    for name, p in sorted(here.items()):
        if not name.endswith(".rpak"):
            continue
        rel = "paks/Win64/" + p.name
        try:
            m = measure(p)
        except PakError as e:
            if name in listed:
                warnings.append("%s: cannot measure its UI images: %s" % (rel, e))
            continue
        stem = name[:-len(".rpak")]
        for s in m["streams"]:
            s = s.replace("\\", "/").rsplit("/", 1)[-1].lower()
            if s.startswith(stem + ".") and s not in here:
                errors.append(("%s streams from %s, which is missing from paks/Win64" % (rel, s), rel))
        if name in listed and m["pinned"]:
            pinned.append((m["pinned"], rel, m["largest"]))
    total = sum(p[0] for p in pinned)
    if total > PINNED_LIMIT:
        pinned.sort(reverse=True)
        n, rel, largest = pinned[0]
        errors.append(("preloaded paks hold %d UI image tiles, limit %d: this makes the whole game's UI blurry. "
                       "%s holds %d%s. Run: r5f ui stream <mod folder>"
                       % (total, PINNED_LIMIT, rel, n, ", largest " + ", ".join(largest) if largest else ""), rel))
    return errors, warnings, total


# ---------------------------------------------------------------- 32x32 copy

def _morton(x, y):
    m = 0
    for b in range(3):
        m |= ((x >> b) & 1) << (2 * b) | ((y >> b) & 1) << (2 * b + 1)
    return m


SLOT = [[_morton(x, y) for x in range(8)] for y in range(8)]


def _pillow():
    try:
        from PIL import Image as pil
    except ImportError:
        # the CLI runs isolated, which hides a per-user pip install
        import site
        sys.path.append(site.getusersitepackages())
        try:
            from PIL import Image as pil
        except ImportError:
            raise PakError("this command needs Pillow: %s -m pip install pillow" % sys.executable)
    return pil


def _dds(w, h, dxgi, blocks):
    head = bytearray(148)
    head[0:4] = b"DDS "
    struct.pack_into("<7I", head, 4, 124, 0x81007, h, w, len(blocks), 0, 1)
    struct.pack_into("<2I", head, 76, 32, 4)
    head[84:88] = b"DX10"
    struct.pack_into("<I", head, 108, 0x1000)
    struct.pack_into("<5I", head, 128, dxgi, 3, 0, 1, 0)
    return bytes(head) + blocks


def decode(blob, flags, w, h):
    """Tile data -> RGBA Pillow image."""
    pil = _pillow()
    size, dxgi = RESIDENT[flags][:2]
    tw, th = grid(w, flags, 5), grid(h, flags, 6)
    row = tw * 8 * size
    plane = bytearray(row * th * 8)
    for t in range(tw * th):
        tx, ty = t % tw, t // tw
        for y in range(8):
            for x in range(8):
                s = (t * 64 + SLOT[y][x]) * size
                d = (ty * 8 + y) * row + (tx * 8 + x) * size
                plane[d:d + size] = blob[s:s + size]
    sheet = pil.open(io.BytesIO(_dds(tw * TILE, th * TILE, dxgi, bytes(plane)))).convert("RGBA")
    out = pil.new("RGBA", (tw * STRIDE + 1, th * STRIDE + 1))
    for ty in range(th):
        for tx in range(tw):
            x, y = tx * TILE, ty * TILE
            out.paste(sheet.crop((x, y, x + TILE, y + TILE)), (tx * STRIDE, ty * STRIDE))
    return out.crop((0, 0, w, h))


def _line(px, dims):
    """Ends of the line that best follows the colours in `px`."""
    n = len(px)
    mean = [sum(p[c] for p in px) / n for c in range(dims)]
    axis = [max(p[c] for p in px) - min(p[c] for p in px) + 1e-3 for c in range(dims)]
    cov = [[sum((p[a] - mean[a]) * (p[b] - mean[b]) for p in px) for b in range(dims)] for a in range(dims)]
    if sum(cov[a][a] for a in range(dims)) < 1e-6:
        return mean, mean
    # channels that move against the widest one start with the opposite sign
    lead = max(range(dims), key=lambda c: cov[c][c])
    axis = [v if cov[lead][c] >= 0 else -v for c, v in enumerate(axis)]
    for _ in range(8):
        nxt = [sum(cov[a][b] * axis[b] for b in range(dims)) for a in range(dims)]
        top = max(abs(v) for v in nxt)
        if top < 1e-6:
            break
        axis = [v / top for v in nxt]
    norm = sum(v * v for v in axis)
    ts = [sum((p[c] - mean[c]) * axis[c] for c in range(dims)) / norm for p in px]
    ends = []
    for t in (min(ts), max(ts)):
        ends.append([min(255.0, max(0.0, mean[c] + axis[c] * t)) for c in range(dims)])
    return ends


BC7_WEIGHTS = (0, 4, 9, 13, 17, 21, 26, 30, 34, 38, 43, 47, 51, 55, 60, 64)


def _bc7(px):
    """One BC7 mode 6 block: two RGBA ends and 16 steps."""
    seen = sum(p[3] for p in px)
    if not seen:
        px = [(0, 0, 0, 0)] * 16
    elif any(not p[3] for p in px):
        # a clear pixel's colour never shows; its own would pull the line off the visible ones
        mean = tuple(sum(p[c] * p[3] for p in px) // seen for c in range(3))
        px = [p if p[3] else mean + (0,) for p in px]
    line = _line(px, 4)
    best = None
    for _ in range(3):
        block, idx, err = _bc7_fit(px, line)
        if best is None or err < best[0]:
            best = (err, block)
        line = _refit(px, idx) or line
    return best[1]


def _refit(px, idx):
    """Least squares ends for the steps already chosen."""
    w = [BC7_WEIGHTS[i] / 64 for i in idx]
    aa, ab, bb = sum((1 - t) ** 2 for t in w), sum(t * (1 - t) for t in w), sum(t * t for t in w)
    det = aa * bb - ab * ab
    if det < 1e-6:
        return None
    out = ([], [])
    for c in range(4):
        x = sum((1 - t) * p[c] for t, p in zip(w, px))
        y = sum(t * p[c] for t, p in zip(w, px))
        out[0].append(min(255.0, max(0.0, (x * bb - y * ab) / det)))
        out[1].append(min(255.0, max(0.0, (y * aa - x * ab) / det)))
    return out


def _bc7_fit(px, line):
    ends = []
    for e in line:
        best = None
        for p in (0, 1):
            q = [min(127, max(0, int((v - p) / 2 + 0.5))) for v in e]
            err = sum((v - (c << 1 | p)) ** 2 for v, c in zip(e, q))
            if best is None or err < best[0]:
                best = (err, q, p)
        ends.append((best[1], best[2]))

    lo, hi = ([c << 1 | e[1] for c in e[0]] for e in ends)
    steps = [[(lo[c] * (64 - w) + hi[c] * w + 32) >> 6 for c in range(4)] for w in BC7_WEIGHTS]
    idx, err = [], 0
    for p in px:
        d = [sum((s - v) ** 2 for s, v in zip(step, p)) for step in steps]
        err += min(d)
        idx.append(d.index(min(d)))
    chosen = list(idx)
    if idx[0] > 7:
        ends.reverse()
        idx = [15 - i for i in idx]
    bits, pos = 1 << 6, 7
    for c in range(4):
        for e in ends:
            bits |= e[0][c] << pos
            pos += 7
    for e in ends:
        bits |= e[1] << pos
        pos += 1
    for n, i in enumerate(idx):
        bits |= i << pos
        pos += 4 if n else 3
    return bits.to_bytes(16, "little"), chosen, err


def _bc1(px):
    solid = [p[:3] for p in px if p[3] >= 128]
    if not solid:
        return struct.pack("<HHI", 0, 0, 0xFFFFFFFF)

    def pack(e):
        return int(e[0] * 31 / 255 + 0.5) << 11 | int(e[1] * 63 / 255 + 0.5) << 5 | int(e[2] * 31 / 255 + 0.5)

    def unpack(v):
        r, g, b = v >> 11, v >> 5 & 63, v & 31
        return (r << 3 | r >> 2, g << 2 | g >> 4, b << 3 | b >> 2)

    c0, c1 = sorted((pack(e) for e in _line(solid, 3)), reverse=True)
    clear = len(solid) < 16
    if clear:
        c0, c1 = c1, c0
    a, b = unpack(c0), unpack(c1)
    if clear or c0 == c1:
        steps = [a, b, tuple((x + y) // 2 for x, y in zip(a, b))]
    else:
        steps = [a, b, tuple((2 * x + y) // 3 for x, y in zip(a, b)), tuple((x + 2 * y) // 3 for x, y in zip(a, b))]
    bits = 0
    for n, p in enumerate(px):
        i = 3 if p[3] < 128 else min(range(len(steps)), key=lambda k: sum((s - v) ** 2 for s, v in zip(steps[k], p)))
        bits |= i << (2 * n)
    return struct.pack("<HHI", c0, c1, bits)


def small_copy(img, flags):
    """-> (tile data, width, height): `img` in at most 32x32, each axis on its own like the base game."""
    pil = _pillow()
    w, h = min(img.width, TILE), min(img.height, TILE)
    # premultiplied, so the colour under transparent pixels does not bleed into the edges
    lo = img.convert("RGBa").resize((w, h), pil.BOX).convert("RGBA").tobytes()
    px = [[tuple(lo[4 * (min(y, h - 1) * w + min(x, w - 1)):][:4]) for x in range(TILE)] for y in range(TILE)]
    size = RESIDENT[flags][0]
    block = _bc7 if size == 16 else _bc1
    out = bytearray(64 * size)
    for by in range(8):
        for bx in range(8):
            cell = [px[by * 4 + y][bx * 4 + x] for y in range(4) for x in range(4)]
            s = SLOT[by][bx] * size
            out[s:s + size] = block(cell)
    return bytes(out), w, h


# ---------------------------------------------------------------- streaming

def stream_pak(path):
    """Move the full-size tiles of every resident image into a starpak beside the pak.
    -> {"moved": n, "kept": [text], "before": tiles, "after": tiles, "starpak": name or None}"""
    path = Path(path)
    b = bytearray(path.read_bytes())
    pak = Pak(b)
    result = {"moved": 0, "kept": [], "before": sum(i.pinned for i in pak.images), "starpak": None}
    result["after"] = result["before"]
    work, regions = [], {}
    for i in pak.images:
        if i.streamed or max(i.w, i.h) <= TILE:
            continue
        if i.flags not in RESIDENT or i.border == BORDERED or (i.w, i.h) != (i.lo_w, i.lo_h):
            result["kept"].append("%s (image flags 0x%X)" % (i, i.flags))
            continue
        size = grid(i.w, i.flags, 5) * grid(i.h, i.flags, 6) * 64 * RESIDENT[i.flags][0]
        start = pak.at(*i.pixels, size)
        if regions.setdefault(start, (i.w, i.h, i.flags)) != (i.w, i.h, i.flags):
            raise PakError("%s shares its pixels with an image of another size" % i)
        work.append((i, start, size))
    if not work:
        return result
    spans = sorted({(s, s + n) for _, s, n in work})
    if any(a[1] > c[0] for a, c in zip(spans, spans[1:])):
        raise PakError("images overlap in the pak")

    used = {s.replace("\\", "/").rsplit("/", 1)[-1].lower() for s in pak.streams}
    name = path.stem + ".starpak"
    if name.lower() in used:
        name = path.stem + "_ui.starpak"
    star_path = path.with_name(name)
    if name.lower() in used or star_path.exists():
        raise PakError("%s already exists; rebuild the pak, delete that file and run this again" % name)
    index = len(pak.streams)
    if index >= MAX_STREAMS:
        raise PakError("the pak already streams from %d files" % index)

    star = bytearray(b"SRPk" + struct.pack("<I", 1)).ljust(PAGE, b"\xCB")
    entries, seen, small = [], {}, {}
    for i, start, size in work:
        blob = bytes(b[start:start + size])
        key = hashlib.sha256(blob).digest()
        pages = (size + PAGE - 1) // PAGE
        if key not in seen:
            seen[key] = len(star)
            entries.append((len(star), pages * PAGE))
            star += blob.ljust(pages * PAGE, b"\0")
        if start not in small:
            small[start] = small_copy(decode(blob, i.flags, i.w, i.h), i.flags)
        tile, w, h = small[start]
        struct.pack_into("<q", b, i.entry + 0x20, seen[key] | index)
        struct.pack_into("<IHH", b, i.head + 12, 0xFFFFFFFF, pages, RESIDENT[i.flags][2])
        # any other state shows neighbouring images and never asks for the full size
        b[i.head + 21] = STREAMABLE
        struct.pack_into("<2H", b, i.data + 36, w, h)
        result["moved"] += 1
    for start, (tile, _, _) in small.items():
        b[start:start + len(tile)] = tile
    for off, size in entries:
        star += struct.pack("<QQ", off, size)
    star += struct.pack("<Q", len(entries))

    text = ("paks\\Win64\\" + name).encode("latin1") + b"\0"
    b[0x80 + pak.names:0x80 + pak.names] = text
    struct.pack_into("<H", b, 0x48, pak.names + len(text))
    struct.pack_into("<Q", b, 0x18, len(b))
    struct.pack_into("<Q", b, 0x30, len(b))
    result["after"] = sum(i.pinned for i in Pak(b).images)
    result["starpak"] = name

    tmp = path.with_name(path.name + ".tmp")
    star_tmp = path.with_name(name + ".tmp")
    tmp.write_bytes(b)
    star_tmp.write_bytes(star)
    os.replace(star_tmp, star_path)
    os.replace(tmp, path)
    return result


# ---------------------------------------------------------------- commands

def _paks(target):
    """A pak, or the paks a mod folder preloads."""
    target = Path(target)
    if target.is_file():
        return [target]
    folder = target / "paks" / "Win64"
    if not target.is_dir():
        raise PakError("no such file or folder: %s" % target)
    if not (folder / "preload.rson").is_file():
        return []
    return [folder / n for n in preload_names(folder / "preload.rson") if (folder / n).is_file()]


def cmd_check(args):
    rows = []
    for p in _paks(args.target):
        try:
            rows.append(dict(measure(p), pak=p.name))
        except PakError as e:
            rows.append({"pak": p.name, "error": str(e)})
    errors = []
    if Path(args.target).is_dir():
        errors = [e[0] for e in check_mod(args.target)[0]]
    total = sum(r.get("pinned", 0) for r in rows)
    if args.json:
        print(json.dumps({"ok": not errors, "paks": rows, "pinned": total, "limit": PINNED_LIMIT, "errors": errors}))
    else:
        for r in rows:
            if "error" in r:
                print("%s: %s" % (r["pak"], r["error"]))
                continue
            print("%s: %d images, %d streamed, holds %d tiles" % (r["pak"], r["images"], r["streamed"], r["pinned"]))
            for text in r["largest"]:
                print("    " + text)
        print("total %d tiles, limit %d for one mod" % (total, PINNED_LIMIT))
        for e in errors:
            print("FAIL: " + e)
    return 1 if errors else 0


def cmd_stream(args):
    rows = []
    for p in _paks(args.target):
        r = dict(stream_pak(p), pak=p.name)
        rows.append(r)
        if args.json:
            continue
        if r["moved"]:
            print("%s: %d images moved to %s, %d -> %d tiles. Ship both files."
                  % (r["pak"], r["moved"], r["starpak"], r["before"], r["after"]))
        else:
            print("%s: nothing to stream, holds %d tiles" % (r["pak"], r["after"]))
        for k in r["kept"]:
            print("    left as is: " + k)
    if args.json:
        print(json.dumps({"ok": True, "paks": rows}))
    elif not rows:
        print("no preloaded paks")
    return 0


def run(args):
    try:
        return args.ui_func(args)
    except (PakError, OSError) as e:
        if args.json:
            print(json.dumps({"ok": False, "error": str(e)}))
        else:
            print("FAIL: %s" % e, file=sys.stderr)
        return 1


def add_parsers(sub):
    parser = sub.add_parser("ui", help="measure and stream the UI images in rpaks")
    cmds = parser.add_subparsers(dest="action", required=True)
    for name, func, text in (("check", cmd_check, "show how much of the shared UI image space a mod holds"),
                             ("stream", cmd_stream, "move full-size images into a starpak, without quality loss")):
        p = cmds.add_parser(name, help=text)
        p.add_argument("target", help="mod folder (its preloaded paks) or one .rpak")
        p.add_argument("--json", action="store_true", help="one JSON object on stdout")
        p.set_defaults(func=run, ui_func=func)
