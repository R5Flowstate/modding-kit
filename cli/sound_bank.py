"""Season 30 sound bank format: read stock events, write and check mod banks.

A bank is four kinds of file in <mod>/audio/ship/:
  <bank>.mbnk              events, sound records, curves (KNBC version 49)
  <bank>_stream.mstr       the samples (RTSC)
  <bank>_<language>.mstr   one 32-byte stub per game language; a missing one stops the game

  .mbnk layout
  0x00 header   counts and u32 sizes, then u64 file offsets
  0xA0 resident release masks, event table, strings, curves, stream offsets, relocation table
       actions  one block per event: header, Starts, controller list
       sounds   80 bytes per sample
       trailer  "SZ <size> HASH <digest> END"

An event plays its Starts. A Start owns the mix settings (bus, priority, falloff, voice
limit) and plays all its layers at once; a layer picks one of its samples at random.
"""
import mmap
import struct
from pathlib import Path

VERSION = 49
PROJECT_VERSION = 46
HEADER = 0xA0
SOUND = 80
STREAM_HEADER = 32
NONE = 0xFFFFFFFF
FLT_MAX_BITS = 0x7F7FFFFF
FLT_MAX = 3.4028234663852886e38
LAST = 0x10

FIRST_MOD_INDEX = 2
MAX_INDEX = 15
# Live voices are matched by state number across banks, so each bank index owns a window
# past the stock numbers. The game moves the bank to a free index with the relocation table.
STATE_WINDOW = 0x10000
STATE_SLACK = 64
RELOC_TAG = b"FSRL"

CODEC_WAV = 1
CODEC_ADAR = 6
WAV_STREAM_ABOVE = 1024 * 1024
ADAR_STREAM_ABOVE = 64 * 1024
PRELOAD_MS = 150
RATES = (8000, 11025, 16000, 22050, 24000, 32000, 44100, 48000)
ADAR_RATES = {0: 24000, 1: 32000, 2: 44100, 3: 48000}
MAX_BANK_FILE = 64 * 1024 * 1024
MAX_BANK_NAME = 38

SENDS = 33 * 4
LAYERS = 65 * 4
LAYER = 36
STATE = 29 * 4
FALLOFF = (("volume", 0x20), ("lowpass", 0x24), ("spread", 0x28))


class SoundError(ValueError):
    pass


def u16(b, o):
    return struct.unpack_from("<H", b, o)[0]


def u32(b, o):
    return struct.unpack_from("<I", b, o)[0]


def u64(b, o):
    return struct.unpack_from("<Q", b, o)[0]


def f32(b, o):
    return struct.unpack_from("<f", b, o)[0]


def cstr(b, o, cap=1024):
    end = b.find(b"\0", o, o + cap)
    if o < 0 or end < 0:
        raise SoundError("unterminated string at 0x%X" % o)
    return bytes(b[o:end]).decode("utf-8", "replace")


def align(n, a=16):
    return (n + a - 1) & ~(a - 1)


def fnv(data):
    h = 2166136261
    for c in data:
        h = ((h ^ c) * 16777619) & 0xFFFFFFFF
    return h


def event_key(name):
    """The game looks events up without case and reads '.' as '_'."""
    return name.lower().replace(".", "_")


# ---------------------------------------------------------------- event block decompression

def _length(src, ip, base):
    v = src[ip]
    ip += 1
    out = base + v
    if v >= 0xC0:
        shift = 6
        while True:
            n = src[ip]
            ip += 1
            out += n << shift
            shift = 13 if shift == 6 else shift + 7
            if n < 0x80 or shift > 27:
                break
    return out, ip


def decompress(src, size):
    if len(src) == size:
        return bytes(src)
    if len(src) > size:
        raise SoundError("event block is larger packed than unpacked")
    out = bytearray(size + 32)
    ip = op = 0

    def copy(dst, back, n):
        if back <= 0 or back > dst:
            raise SoundError("bad event block")
        for i in range(n):
            out[dst + i] = out[dst + i - back]

    while True:
        ctrl = src[ip]
        ip += 1
        lit, match = ctrl & 0xF, ctrl >> 4
        out[op:op + 4] = src[ip:ip + 4]
        if lit >= 0xF:
            lit, ip = _length(src, ip, lit)
            if op + lit >= size:
                out[op:size] = src[ip:ip + size - op]
                return bytes(out[:size])
            out[op:op + lit] = src[ip:ip + lit]
        elif lit > 8:
            if op + lit >= size:
                if lit == 9:
                    lit = size - op
                out[op:op + lit] = src[ip:ip + lit]
                return bytes(out[:size])
            out[op + 4:op + 16] = src[ip + 4:ip + 16]
        elif lit > 4:
            out[op + 4:op + 8] = src[ip + 4:ip + 8]
        ip += lit
        op += lit
        n = match + 4
        back = int.from_bytes(src[ip:ip + 2], "little")
        if match < 0xF:
            ip += 2
            copy(op, back, n)
        else:
            ip += 1
            low = back & 0x7F
            if back & 0x80:
                n = (low >> 3) + 4
                if low >> 3 == 15:
                    n, ip = _length(src, ip, n)
                back &= 7
            else:
                back = int.from_bytes(src[ip:ip + 2], "little")
                ip += 2
                n += low
                if low == 127:
                    n, ip = _length(src, ip, n)
            copy(op, back, n)
        op += n
        if op >= size:
            return bytes(out[:size])


def curve_size(b, o):
    n = b[o]
    if n:
        return 8 + 24 * n
    return 16 if u32(b, o + 4) == NONE else 8


# ---------------------------------------------------------------- the user's own game files

class Project:
    """audio.mprj: the buses, priority classes, controllers and languages a bank refers to."""

    def __init__(self, path):
        d = Path(path).read_bytes()
        if d[:4] != b"JRPC" or u32(d, 4) != PROJECT_VERSION:
            raise SoundError("%s is not a Season 30 sound project" % path)
        self.build_tag = u32(d, 0x118)
        self.bus_count = u32(d, 0xF8)
        strings = u64(d, 0x18)
        table = u64(d, 0x98)
        self.languages = [cstr(d, strings + u32(d, table + 4 * i)) for i in range(u32(d, 0xE8))]
        classes = u64(d, 0x80)
        self.priority_classes = {d[classes + 56 * i + 0x0B] for i in range(d[0x103])}
        self.controllers = set()
        table = u64(d, 0x10)
        for i in range(4096):
            try:
                name = cstr(d, strings + u32(d, table + 48 * i), 128)
            except (SoundError, struct.error):
                break
            if not name or not all(32 < ord(c) < 127 for c in name):
                break
            self.controllers.add(name)


class Bank:
    """Reads one bank. Only the events that are asked for are unpacked."""

    def __init__(self, path):
        self.path = Path(path)
        with open(path, "rb") as f:
            self.raw = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
        r = self.raw
        if r[:4] != b"KNBC" or u32(r, 4) != VERSION:
            raise SoundError("%s is not a Season 30 (version %d) sound bank" % (path, VERSION))
        self.index = r[0x18]
        self.state_dwords = u32(r, 0x28) // 4
        self.actions = u32(r, 0x2C)
        self.sounds = u32(r, 0x34)
        self.sound_count = u32(r, 0x38)
        self.voice_count = u32(r, 0x3C)
        self.strings = u64(r, 0x70)
        self.curves = u64(r, 0x78)
        self.curve_bytes = u32(r, 0x24)
        table = u64(r, 0x68)
        self.events = {}
        for i in range(u32(r, 0x1C)):
            name, off = struct.unpack_from("<II", r, table + 8 * i)
            name = cstr(r, self.strings + name)
            if name != EMPTY_EVENT:
                self.events[event_key(name)] = (name, off)

    def close(self):
        self.raw.close()

    def find(self, event):
        hit = self.events.get(event_key(event.rsplit("/", 1)[-1]))
        if not hit:
            raise SoundError("no event '%s' in %s" % (event, self.path.name))
        return hit

    def parts(self, event):
        """[(kind, block)]: kind 13 header, 0 Start, 8 runs other events, 11 controllers."""
        _name, off = self.find(event)
        o = self.actions + off
        size, packed = struct.unpack_from("<HH", self.raw, o)
        data = decompress(self.raw[o + 4:o + 4 + packed], size)
        out, o = [], 0
        while o + 4 <= len(data):
            n = u16(data, o + 2) * 4
            if not n:
                break
            out.append((data[o] & 0xF, data[o:o + n]))
            if data[o] & LAST:
                break
            o += n
        return out

    def starts(self, event):
        return [b for kind, b in self.parts(event) if kind == 0]

    def runs(self, event):
        out = []
        for kind, b in self.parts(event):
            if kind == 8:
                out += [cstr(self.raw, self.strings + u32(b, 12 + 4 * i)) for i in range(b[4])]
        return out

    def radius(self, event):
        for kind, b in self.parts(event):
            if kind == 13 and len(b) >= 20:
                r = f32(b, 16)
                return None if r >= 3.4e38 else r
        return None

    def controllers(self, event):
        out = []
        for kind, b in self.parts(event):
            if kind == 11:
                out += [cstr(self.raw, self.strings + u32(b, 4 + 4 * i)) for i in range(b[1])]
        return out

    def curve(self, off):
        """(bytes, name of the variable it reads or None)."""
        if off >= self.curve_bytes:
            raise SoundError("curve 0x%X is outside the bank" % off)
        o = self.curves + off
        blob = self.raw[o:o + curve_size(self.raw, o)]
        name = u32(blob, 4)
        return bytes(blob), None if name == NONE else cstr(self.raw, self.strings + name)

    def condition(self, start):
        """None, or what decides whether this Start plays."""
        if u32(start, 0x6C) != NONE:
            return self.curve(u32(start, 0x6C))[1] or "random"
        return None if start[5] == 0xFF else "engine condition %d" % start[5]

    def layers(self, start):
        """[{volume, samples: [sound index]}]; volume None = follows a curve."""
        state = u16(start, 0x76) * 4
        first = u16(start, 0x78) * 4
        root = u16(start, 0x7A) * 4
        out = []
        for i in range(max(0, state - first) // LAYER):
            o = first + LAYER * i
            curve = u16(start, o + 6) & 1
            found, seen = [], set()
            base = root + 4 * u32(start, o)

            def walk(node):
                if node in seen or node < 0 or base + node + 8 > len(start):
                    return
                seen.add(node)
                at = base + node
                kind = start[at] & 7
                if kind == 0:
                    found.append(u32(start, at + 4))
                elif kind < 6:
                    table = at + 12 + (4 if start[at] & 0x80 else 0)
                    for k in range(u16(start, at + 2)):
                        if table + 2 * k + 2 <= len(start):
                            walk(u16(start, table + 2 * k) * 4)

            walk(0)
            out.append({"volume": None if curve else f32(start, o + 12), "samples": found,
                        "curve": self.curve(u32(start, o + 12)) if curve else None})
        return out

    def sound(self, index):
        """{name, seconds, rate, voice}. Voice lines have one record per language."""
        voice = bool(index & 0x80000000)
        index &= 0x7FFFFFFF
        if index >= (self.voice_count if voice else self.sound_count):
            return None
        o = self.sounds + SOUND * (index + (self.sound_count if voice else 0))
        rate, frames = u16(self.raw, o + 16), u32(self.raw, o + 40)
        return {"name": cstr(self.raw, self.strings + u64(self.raw, o)), "rate": rate,
                "seconds": frames / rate if rate else 0.0, "voice": voice}

    def settings(self, event, index, keep_condition=False):
        """Every mix setting of one Start, ready to be reused by write_bank."""
        starts = self.starts(event)
        if not 0 <= index < len(starts):
            raise SoundError("%s has %d Starts, wanted number %d" % (event, len(starts), index))
        b = starts[index]
        if b[5] != 0xFF:
            raise SoundError("%s Start %d plays on an engine condition that cannot be copied" % (event, index))
        mask, so = u32(b, 0x80), u16(b, 0x76) * 4
        state_mask = u16(b, so + 0x12)
        out = {
            "bus": u32(b, u16(b, 0x72) * 4 + 4), "level": f32(b, 0x10), "pitch": f32(b, 0x14),
            "distance_scale": f32(b, 0x18), "cooldown_ms": f32(b, 0x2C), "max_voices": u16(b, 0x36),
            "priority_subclass": b[0x38], "fold_distance": f32(b, 0x48),
            "trim": 0.0 if mask & 1 else f32(b, 0x40),
            "falloff": {k: self.curve(u32(b, o)) for k, o in FALLOFF if u32(b, o) != NONE},
            "volume_curve": self.curve(u32(b, 0x40)) if mask & 1 else None,
            "envelope": self.curve(u32(b, 0x1C)) if u32(b, 0x1C) != NONE else None,
            "condition": self.curve(u32(b, 0x6C)) if keep_condition and u32(b, 0x6C) != NONE else None,
            "loops": 1 if state_mask & 0x10 else u32(b, so + 0x40),
            "fade_in_ms": 0.0 if state_mask & 2 else f32(b, so + 0x34), "fade_out_ms": 250.0,
        }
        if mask & 0x400:
            table = u16(b, 0x7C) * 4
            out["priority"] = (self.curve(u32(b, 0x50)), [u16(b, table + 2 * i) for i in range(b[0x35])])
        else:
            out["priority"] = u32(b, 0x50)
        if b[so + 8] and not b[so + 80 + 0x18] & 0x20:
            out["fade_out_ms"] = f32(b, so + 80 + 0x20)
        return out

    def variables(self):
        """Names the stock curves read: the only ones the game can evaluate."""
        names, o = set(), 0
        while o < self.curve_bytes:
            name = u32(self.raw, self.curves + o + 4)
            if name != NONE:
                try:
                    names.add(cstr(self.raw, self.strings + name, 128))
                except SoundError:
                    pass
            o += curve_size(self.raw, self.curves + o)
        return names


# ---------------------------------------------------------------- samples

def load_adar(data, path):
    if len(data) < 0x28 or data[8] > 1 or not 0 < data[9] <= 32 or data[15] not in ADAR_RATES:
        raise SoundError("%s: not an ADAR sample the game accepts" % path)
    return {"data": data, "rate": ADAR_RATES[data[15]], "channels": data[9], "frames": u64(data, 16),
            "codec": CODEC_ADAR}


def wav_sample(pcm, rate, channels):
    head = b"RIFF" + struct.pack("<I", 36 + len(pcm)) + b"WAVEfmt " + struct.pack(
        "<IHHIIHH", 16, 1, channels, rate, rate * channels * 2, channels * 2, 16) + b"data" + struct.pack("<I", len(pcm))
    return {"data": head + pcm, "rate": rate, "channels": channels, "frames": len(pcm) // (2 * channels),
            "codec": CODEC_WAV}


# ---------------------------------------------------------------- writer

# The game reads event 0 of a bank as "no event" and stops when it has sounds, so every
# bank starts with an empty one. "!" sorts before every name an event can have.
EMPTY_EVENT = "!none"


def _event_header(starts, radius=None, last=False):
    return bytearray(struct.pack("<BBHIII", 13 | (LAST if last else 0), starts, 6, 0x00080200, NONE, NONE)
                     + (struct.pack("<f", radius) if radius else struct.pack("<I", FLT_MAX_BITS))
                     + struct.pack("<I", NONE))


class _Strings:
    def __init__(self):
        self.buf, self.map = bytearray(), {}

    def add(self, s):
        if s not in self.map:
            self.map[s] = len(self.buf)
            self.buf += s.encode("utf-8") + b"\0"
        return self.map[s]


def _selector(samples, state):
    if len(samples) == 1:
        return struct.pack("<BBHI", 0, 100, 0, samples[0]), []
    n = len(samples)
    first = 3 + (n * 2 + 3) // 4
    buf = bytearray(4 * (first + 2 * n))
    buf[0] = 2  # weighted random that avoids the last pick
    struct.pack_into("<H", buf, 2, n)
    struct.pack_into("<I", buf, 8, state)
    for i, s in enumerate(samples):
        struct.pack_into("<H", buf, 12 + 2 * i, first + 2 * i)
        struct.pack_into("<BBHI", buf, 4 * (first + 2 * i), 0, 100, 0, s)
    return bytes(buf), [8]


def _start(st, number, layers, state, state_name, curve):
    """(block, offsets of its state numbers). layers: [(samples, trim, curve offset, state)]."""
    trees = [_selector(s, sel_state) for s, _t, _c, sel_state in layers]
    states = LAYERS + LAYER * len(layers)
    tracks = states + STATE
    trees_at = tracks + 4
    pri_at = trees_at + sum(len(t) for t, _f in trees)
    prio = st["priority"]
    table = prio[1] if isinstance(prio, (tuple, list)) else []
    size = align(pri_at + 2 * len(table), 4)
    b = bytearray(size)
    fixes = [0x68]
    b[1] = 1
    struct.pack_into("<H", b, 2, size // 4)
    b[5] = 0xFF
    b[6] = number << 4  # low half: index of the last send, 0 = one send
    struct.pack_into("<fffff", b, 8, 0.0, 0.0, st["level"], st["pitch"], st["distance_scale"])
    struct.pack_into("<I", b, 0x1C, curve(st.get("envelope")))
    for kind, off in FALLOFF:
        struct.pack_into("<I", b, off, curve(st["falloff"].get(kind)))
    struct.pack_into("<fI", b, 0x2C, st["cooldown_ms"], NONE)
    b[0x35] = len(table)
    struct.pack_into("<HB", b, 0x36, st["max_voices"], st["priority_subclass"])
    if st.get("volume_curve"):
        struct.pack_into("<I", b, 0x40, curve(st["volume_curve"]))
    else:
        struct.pack_into("<f", b, 0x40, st["trim"])
    struct.pack_into("<Iff", b, 0x44, 0x3F490FD0, st["fold_distance"], 1.0)
    struct.pack_into("<I", b, 0x50, curve(prio[0]) if table else prio)
    struct.pack_into("<IIIBBH", b, 0x58, NONE, 0, 4, 0, 1, size // 4)
    struct.pack_into("<IIH", b, 0x68, state, curve(st.get("condition")), 0xFFFF)
    struct.pack_into("<HHHHHHH", b, 0x72, SENDS // 4, LAYERS // 4, states // 4, LAYERS // 4, trees_at // 4,
                     pri_at // 4, tracks // 4)
    struct.pack_into("<I", b, 0x80, (0x400 if table else 0) | (1 if st.get("volume_curve") else 0))
    for i, v in enumerate(table):
        struct.pack_into("<H", b, pri_at + 2 * i, v)
    struct.pack_into("<IIfI", b, SENDS, 0x20000002, st["bus"], 1.0, 0)
    at = 0
    for i, ((_s, trim, layer_curve, _st), (tree, tree_fixes)) in enumerate(zip(layers, trees)):
        o = LAYERS + LAYER * i
        struct.pack_into("<IHHHH", b, o, at // 4, len(tree) // 4, 0 if layer_curve == NONE else 1, 0, 0)
        if layer_curve == NONE:
            struct.pack_into("<f", b, o + 12, trim)
        else:
            struct.pack_into("<I", b, o + 12, layer_curve)
        struct.pack_into("<II", b, o + 28, NONE, FLT_MAX_BITS)
        b[trees_at + at:trees_at + at + len(tree)] = tree
        fixes += [trees_at + at + f for f in tree_fixes]
        at += len(tree)
    struct.pack_into("<I", b, states, state_name)
    b[states + 4], b[states + 8] = len(layers), 1
    struct.pack_into("<I", b, states + 0x2C, NONE)
    struct.pack_into("<f", b, states + 0x34, st["fade_in_ms"])
    struct.pack_into("<II", b, states + 0x40, st["loops"], 1)
    struct.pack_into("<IIIIIII", b, states + 0x50, NONE, NONE, NONE, NONE, NONE, 0xFFFF, 0xFF04)
    struct.pack_into("<f", b, states + 0x70, st["fade_out_ms"])
    return b, fixes


def _stream_header(preload, language, build_tag, digest, size):
    return struct.pack("<4sHHIHHIIQ", b"RTSC", 2, language, preload, 0, 0, build_tag, digest, size)


def bank_index(name):
    """Starting index. The game moves the bank when it is taken; older clients cannot."""
    return FIRST_MOD_INDEX + fnv(name.encode()) % (MAX_INDEX - FIRST_MOD_INDEX + 1)


def write_bank(out_dir, name, events, project, stock_states, index=None):
    """events: [{event, radius, controllers, starts: [settings + layers: [{samples, trim, curve}]]}],
    samples: [(sound name, sample dict)]. Returns a report."""
    if not 0 < len(name) <= MAX_BANK_NAME:
        raise SoundError("bank name '%s' is longer than %d characters" % (name, MAX_BANK_NAME))
    index = bank_index(name) if index is None else index
    strings, curves, curve_at = _Strings(), bytearray(), {}
    name_off, state_name = strings.add(name), strings.add("State 1")
    base = next_state = stock_states + index * STATE_WINDOW
    sounds, sound_at = [], {}

    def curve(c):
        if not c:
            return NONE
        blob, var = bytearray(c[0]), c[1]
        if curve_size(blob, 0) != len(blob):
            raise SoundError("malformed curve")
        key = (bytes(blob[:4]) + bytes(blob[8:]), var)
        if key not in curve_at:
            if var is not None:
                struct.pack_into("<I", blob, 4, strings.add(var))
            curve_at[key] = len(curves)
            curves.extend(blob)
        return curve_at[key]

    def add_sound(sound_name, sample):
        key = (sound_name, id(sample))
        if key not in sound_at:
            sound_at[key] = len(sounds)
            sounds.append((strings.add(sound_name), sample))
        return sound_at[key]

    events = sorted(events, key=lambda e: e["event"].lower())
    empty = _event_header(0, last=True)
    blocks, fixes = bytearray(struct.pack("<HH", len(empty), len(empty)) + empty), []
    table = bytearray(struct.pack("<II", strings.add(EMPTY_EVENT), 0))
    for ev in events:
        starts = ev["starts"]
        if not 0 < len(starts) <= 15:
            raise SoundError("%s: an event needs 1 to 15 Starts" % ev["event"])
        block = _event_header(len(starts), ev.get("radius"))
        last, local = 0, []
        for i, st in enumerate(starts):
            layers = []
            for lay in st["layers"]:
                idx = [add_sound(n, s) for n, s in lay["samples"]]
                layers.append((idx, lay.get("trim", 0.0), curve(lay.get("curve")), next_state))
                next_state += 3 + (len(idx) + 31) // 32
            if not 0 < len(layers) <= 255:
                raise SoundError("%s: a Start needs 1 to 255 layers" % ev["event"])
            data, own = _start(st, i, layers, next_state, state_name, curve)
            next_state += 4
            last = len(block)
            local += [last + f for f in own]
            block += data
        ctl = list(dict.fromkeys(ev.get("controllers") or []))
        if ctl:
            last = len(block)
            block += struct.pack("<BBH", 11, len(ctl), 1 + len(ctl)) + b"".join(
                struct.pack("<I", strings.add(c)) for c in ctl)
        block[last] |= LAST
        if len(block) > 0xFFFF:
            raise SoundError("%s is too large (%d bytes of 65535); use fewer Starts or files" % (ev["event"], len(block)))
        table += struct.pack("<II", strings.add(ev["event"]), len(blocks))
        fixes += [len(blocks) + 4 + f for f in local]
        blocks += struct.pack("<HH", len(block), len(block)) + block
    if next_state - base > STATE_WINDOW:
        raise SoundError("too many Starts for one bank; split it into two banks")

    # samples: every sample's first part, then the rest of the streamed ones
    records, heads, tails = bytearray(), [], []
    head_at, tail_at = STREAM_HEADER, 0
    for sname, s in sounds:
        data, total = s["data"], len(s["data"])
        adar = s["codec"] == CODEC_ADAR
        ms = s["frames"] * 1000.0 / s["rate"]
        streamed = total > (ADAR_STREAM_ABOVE if adar else WAV_STREAM_ABOVE)
        pre = min(total, max(align(int(total * PRELOAD_MS / ms)), 16 if adar else 4096)) if streamed else total
        records += struct.pack("<QHHIHBBBBBBfBBHHHIIIQQIIII", sname, 0xFFFF, 0, total, s["rate"], 0, 4, 61, 0,
                               s["codec"] << 2 | int(streamed), index, 1.0, 0, 0, 100, PRELOAD_MS,
                               min(0xFFFF, max(1, int(ms / total * 1024 + 0.5))), pre, s["frames"], 0, head_at,
                               tail_at if streamed else 0, NONE, NONE, 0, s["frames"])
        heads.append(data[:pre])
        head_at += align(pre)
        if streamed:
            tails.append(data[pre:])
            tail_at += align(total - pre)
    stream_size = head_at + tail_at
    stream_digest = fnv(("%s:%d" % (name, stream_size)).encode()) or 1

    langs = project.languages
    offsets = struct.pack("<II", head_at, stream_digest) + struct.pack("<II", STREAM_HEADER, 0) * len(langs)
    release = HEADER
    events_at = release + 8
    strings_at = align(events_at + len(table), 8)
    curves_at = align(strings_at + len(strings.buf), 8)
    empty = align(curves_at + len(curves), 8)  # no effect chains, no pages
    reloc_at = empty + len(offsets)
    actions_at = align(reloc_at + 4 * len(fixes) + 16, 8)
    sounds_at = align(actions_at + len(blocks), 8)
    size = sounds_at + len(records)
    b = bytearray(size)
    struct.pack_into("<4sIII4s", b, 0, b"KNBC", VERSION, size, 0, b"\0" * 4)
    b[12:16] = b"KNAB"
    struct.pack_into("<IIBBBB", b, 0x10, project.build_tag, 0, index, 0, 1, len(langs))
    struct.pack_into("<12I", b, 0x1C, len(events) + 1, len(strings.buf), len(curves),
                     4 * (next_state + STATE_SLACK), actions_at, len(blocks), sounds_at, len(sounds), 0, actions_at, 0, 0)
    struct.pack_into("<11Q", b, 0x48, strings_at + name_off, release, release, release, events_at, strings_at,
                     curves_at, empty, empty, empty, 0)
    for at, data in ((events_at, table), (strings_at, strings.buf), (curves_at, curves), (empty, offsets),
                     (actions_at, blocks), (sounds_at, records)):
        b[at:at + len(data)] = data
    struct.pack_into("<%dI" % len(fixes), b, reloc_at, *[actions_at + f for f in fixes])
    struct.pack_into("<III4s", b, actions_at - 16, reloc_at, len(fixes), base, RELOC_TAG)
    if size > MAX_BANK_FILE:
        raise SoundError("bank is larger than %d MB" % (MAX_BANK_FILE >> 20))
    digest = fnv(name.encode() + bytes(b[0x18:])[::max(1, size // 65536)] + stream_digest.to_bytes(4, "little")) or 1
    struct.pack_into("<I", b, 0x14, digest)

    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / (name + ".mbnk")).write_bytes(bytes(b) + b"SZ %u HASH %08x END" % (size, digest))
    with open(out / (name + "_stream.mstr"), "wb") as f:
        f.write(_stream_header(head_at, 0xFFFF, project.build_tag, stream_digest, stream_size))
        for part in heads + tails:
            f.write(part)
            f.write(bytes(align(len(part)) - len(part)))
    for i, lang in enumerate(langs):
        (out / ("%s_%s.mstr" % (name, lang))).write_bytes(_stream_header(0, i, project.build_tag, 0, STREAM_HEADER))
    return {"bank": name, "index": index, "events": len(events), "samples": len(sounds),
            "bank_bytes": size, "stream_bytes": stream_size}


def relocate(data, index):
    """What the game does to a bank whose index is taken (used by the tests)."""
    b = bytearray(data)
    end, old = u32(b, 0x2C), b[0x18]
    at, count, base, tag = struct.unpack_from("<III4s", b, end - 16)
    if tag != RELOC_TAG:
        raise SoundError("bank has no relocation table")
    delta = (index - old) * STATE_WINDOW
    for i in range(count):
        o = u32(b, at + 4 * i)
        if not base <= u32(b, o) < base + STATE_WINDOW:
            raise SoundError("relocation entry %d does not point at a state number" % i)
        struct.pack_into("<I", b, o, u32(b, o) + delta)
    for i in range(u32(b, 0x38)):
        b[u32(b, 0x34) + SOUND * i + 0x17] = index
    struct.pack_into("<I", b, 0x28, u32(b, 0x28) + 4 * delta)
    struct.pack_into("<I", b, end - 8, base + delta)
    b[0x18] = index
    return bytes(b)


# ---------------------------------------------------------------- checker

def check_bank(path, project, stock, prefix=None):
    """Reads a bank the way the game does. Returns a list of problems."""
    path = Path(path)
    bad = []

    def need(ok, msg):
        if not ok:
            bad.append(msg)
        return ok

    raw = path.read_bytes()
    if len(raw) < HEADER or raw[:4] != b"KNBC" or u32(raw, 4) != VERSION:
        return ["not a Season 30 bank (version %d)" % VERSION]
    size, digest, index = u32(raw, 8), u32(raw, 0x14), raw[0x18]
    need(raw[size:] == b"SZ %u HASH %08x END" % (size, digest) and digest, "damaged file (size or trailer)")
    need(u32(raw, 0x10) == project.build_tag, "built for another game version; build it again")
    need(FIRST_MOD_INDEX <= index <= MAX_INDEX, "bank index %d is outside %d..%d" % (index, FIRST_MOD_INDEX, MAX_INDEX))
    need(raw[0x19] == 0 and raw[0x1A] == 1 and raw[0x1B] == len(project.languages), "stream or language counts")
    n_ev, n_str, n_curve, state_bytes, resident, n_act, snd, n_snd, n_loc = struct.unpack_from("<9I", raw, 0x1C)
    name_at, _a, _b, release, events, strings, curves, fx, pages, offs, runtime = struct.unpack_from("<11Q", raw, 0x48)
    if not need(HEADER <= release <= events <= strings <= curves <= fx <= pages == offs <= resident <= size
                and n_loc == 0 and runtime == 0 and events + 8 * n_ev <= strings and strings + n_str <= curves
                and curves + n_curve <= fx and offs + 8 * (len(project.languages) + 1) <= resident
                and resident + n_act <= snd and snd + SOUND * n_snd == size, "sections do not fit the file"):
        return bad
    need(cstr(raw, name_at) == path.stem, "bank name inside the file differs from the file name")
    if prefix:
        need(path.stem.lower().startswith(prefix), "bank name must start with '%s'" % prefix)
    low = stock.state_dwords + index * STATE_WINDOW
    need(low * 4 < state_bytes <= (low + STATE_WINDOW + STATE_SLACK) * 4, "state table size")

    stream_path = path.with_name(path.stem + "_stream.mstr")
    if not need(stream_path.is_file(), "missing " + stream_path.name):
        return bad
    stream = stream_path.read_bytes()
    head = u32(raw, offs)
    need(stream[:32] == _stream_header(head, 0xFFFF, project.build_tag, u32(raw, offs + 4), len(stream)),
         stream_path.name + " does not belong to this bank")
    for i, lang in enumerate(project.languages):
        stub = path.with_name("%s_%s.mstr" % (path.stem, lang))
        need(stub.is_file() and stub.read_bytes() == _stream_header(0, i, project.build_tag, 0, 32),
             "%s missing or wrong; the game stops without it" % stub.name)

    for i in range(n_snd):
        o = snd + SOUND * i
        total, rate, flags, owner = u32(raw, o + 12), u16(raw, o + 16), raw[o + 0x16], raw[o + 0x17]
        pre, frames, at, tail = u32(raw, o + 36), u32(raw, o + 40), u64(raw, o + 48), u64(raw, o + 56)
        where = "sample %d" % i
        if not need(u64(raw, o) < n_str, where + ": name"):
            continue
        where = "sample " + cstr(raw, strings + u64(raw, o))
        codec, streamed = flags >> 2, flags & 3
        need(codec in (CODEC_WAV, CODEC_ADAR) and streamed < 2 and rate in RATES and owner == index, where + ": record")
        need(0 < pre <= total and at >= 32 and at + pre <= head and (streamed or pre == total)
             and (not streamed or head + tail + total - pre <= len(stream)), where + ": outside the stream file")
        magic = stream[at:at + 4]
        if codec == CODEC_WAV and need(magic == b"RIFF", where + ": not WAV data"):
            fmt, ch, wrate, _r, _al, bits = struct.unpack_from("<HHIIHH", stream, at + 20)
            need((fmt, bits, wrate) == (1, 16, rate) and 0 < ch <= 8 and 44 + frames * ch * 2 == total, where + ": WAV header")
        elif codec == CODEC_ADAR:
            need(magic == b"ADAR", where + ": not ADAR data")

    known = project.controllers | stock.variables()
    states = []

    def curve(off, where):
        if off == NONE:
            return
        if need(off < n_curve and off + curve_size(raw, curves + off) <= n_curve, where + ": curve outside the bank"):
            var = u32(raw, curves + off + 4)
            if var != NONE and need(var < n_str, where + ": curve name"):
                var = cstr(raw, strings + var)
                need(var in known, "%s: the game has no variable '%s' (it would crash)" % (where, var))

    keys = []
    for i in range(n_ev):
        name, off = struct.unpack_from("<II", raw, events + 8 * i)
        ev = cstr(raw, strings + name)
        keys.append(ev)
        need(event_key(ev) not in stock.events, "%s is a stock event name; use your own" % ev)
        if prefix and i:
            need(ev.lower().startswith(prefix), "event '%s' must start with '%s'" % (ev, prefix))
        n, packed = struct.unpack_from("<HH", raw, resident + off)
        if not need(off + 4 + packed <= n_act, ev + ": outside the bank"):
            continue
        data = decompress(raw[resident + off + 4:resident + off + 4 + packed], n)
        if i == 0:
            need(ev == EMPTY_EVENT and bytes(data) == bytes(_event_header(0, last=True)),
                 "made with an old version of this tool: the first sound would crash the game; build it again")
            continue
        o, starts, ended = 0, 0, False
        while o + 4 <= len(data) and not ended:
            kind, length = data[o] & 15, 4 * u16(data, o + 2)
            if not need(length and o + length <= len(data), ev + ": broken action"):
                break
            b, ended = data[o:o + length], bool(data[o] & LAST)
            if kind == 0:
                where = "%s Start %d" % (ev, starts)
                starts += 1
                mask = u32(b, 0x80)
                need(not mask & ~0x401 and b[6] & 15 == 0 and b[5] == 0xFF, where + ": flags")
                need(u32(b, SENDS + 4) < project.bus_count, where + ": bus")
                for at in (0x1C, 0x20, 0x24, 0x28, 0x6C) + ((0x40,) if mask & 1 else ()) + ((0x50,) if mask & 0x400 else ()):
                    curve(u32(b, at), where)
                table = u16(b, 0x7C) * 4
                classes = [u16(b, table + 2 * k) >> 8 for k in range(b[0x35])] if mask & 0x400 else [u32(b, 0x50)]
                need(set(classes) <= project.priority_classes, where + ": priority class")
                states.append((u32(b, 0x68), 4))
                st, root = u16(b, 0x76) * 4, u16(b, 0x7A) * 4
                for k in range(b[st + 4]):
                    lay = LAYERS + LAYER * k
                    if u16(b, lay + 6) & 1:
                        curve(u32(b, lay + 12), where)
                    at = root + 4 * u32(b, lay)
                    count = u16(b, at + 2) if b[at] & 7 == 2 else 0
                    leaves = [at + 4 * u16(b, at + 12 + 2 * c) for c in range(count)] or [at]
                    if count:
                        states.append((u32(b, at + 8), 3 + (count + 31) // 32))
                    need(all(b[c] & 7 == 0 and u32(b, c + 4) < n_snd for c in leaves), where + ": sample index")
            elif kind == 11:
                for k in range(b[1]):
                    need(cstr(raw, strings + u32(b, 4 + 4 * k)) in project.controllers, ev + ": controller")
            elif kind == 13:
                need(o == 0 and length == 24, ev + ": header")
            else:
                bad.append("%s: action kind %d" % (ev, kind))
            o += length
        need(ended and o == len(data) and data[1] == starts, ev + ": action list")
    need(keys == sorted(keys, key=str.lower) and len({event_key(k) for k in keys}) == len(keys), "event table order")
    at = low
    for first, count in sorted(states):
        need(first >= at and (first + count) * 4 <= state_bytes, "state numbers overlap or leave their window")
        at = first + count
    need(state_bytes == 4 * (at + STATE_SLACK), "state table size")
    if raw[resident - 4:resident] == RELOC_TAG:
        entries = u32(raw, resident - 12)
        single = sum(1 for _f, c in states)
        need(u32(raw, resident - 8) == low and entries == single, "relocation table")
    else:
        bad.append("no relocation table: the game cannot move this bank to a free slot; build it again")
    return bad
