"""r5f sound: build Season 30 sound banks from WAV files."""
import fnmatch
import json
import math
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
from array import array
from pathlib import Path

import modfmt
import sound_bank as sb
from sound_bank import SoundError

AUDIO_EXT = (".wav", ".adar", ".flac", ".ogg", ".mp3", ".m4a", ".aiff", ".aif", ".opus")
NAME_RE = re.compile(r"^[a-z0-9_]{1,64}$")
MAX_REPLACES = 64
MAX_SOURCE_FILE = 256 * 1024 * 1024
MAX_MATCH_DB = 24
SOUND_KEYS = {"files", "layers", "starts", "like", "like_start", "keep_condition", "replaces", "volume", "pitch", "loop",
              "cooldown_ms", "max_voices", "fade_in_ms", "fade_out_ms", "radius", "match", "note"}
START_KEYS = SOUND_KEYS - {"starts", "replaces", "radius", "note"}
LAYER_KEYS = {"files", "volume"}


# ---------------------------------------------------------------- game files

def _saved_game():
    root = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
    return Path(root) / "r5f" / "game.txt"


def game_dir(arg):
    """--game, R5F_GAME, or the folder that worked last time."""
    saved = _saved_game()
    text = arg or os.environ.get("R5F_GAME") or (saved.read_text(encoding="utf-8").strip() if saved.is_file() else "")
    if not text:
        raise SoundError("where is the game? pass --game <Season 30 install folder> once; it is remembered")
    root = Path(text).resolve()
    for name in ("general.mbnk", "audio.mprj"):
        if not (root / "audio" / "ship" / name).is_file():
            raise SoundError("no audio/ship/%s in %s; --game must be the folder with the game's exe" % (name, root))
    if arg:
        saved.parent.mkdir(parents=True, exist_ok=True)
        saved.write_text(str(root), encoding="utf-8")
    return root


class Game:
    def __init__(self, arg):
        self.root = game_dir(arg)
        ship = self.root / "audio" / "ship"
        self.project = sb.Project(ship / "audio.mprj")
        self.stock = sb.Bank(ship / "general.mbnk")
        path = Path(__file__).resolve().with_name("sound_levels.json")
        self.levels = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}

    def level(self, event, start):
        """[loudest 100 ms, peak] of a stock Start in dB, its own volume left out; None if unknown."""
        row = self.levels.get(sb.event_key(event)) or []
        return row[start] if start < len(row) else None


def suggest(stock, name, n=6):
    """Stock names that share the most words with a wrong one."""
    words = [w for w in re.split(r"[^a-z0-9]+", name.lower()) if len(w) > 1]
    scored = []
    for key, (real, _off) in stock.events.items():
        hits = sum(w in key for w in words)
        if hits:
            scored.append((-hits, abs(len(key) - len(name)), real))
    return [r for _h, _d, r in sorted(scored)[:n]]


def stock_event(stock, name):
    if not isinstance(name, str) or sb.event_key(name) not in stock.events:
        near = suggest(stock, str(name))
        raise SoundError("the game has no event '%s'%s" % (name, "; close: " + ", ".join(near) if near else ""))
    return stock.find(name)[0]


# ---------------------------------------------------------------- samples

def _to_pcm16(data, tag, bits, path):
    if tag == 1 and bits == 16:
        return data
    if tag == 1 and bits == 8:
        out = bytearray(2 * len(data))
        out[1::2] = bytes(c ^ 0x80 for c in data)
        return bytes(out)
    if tag == 1 and bits in (24, 32):
        step = bits // 8
        data = data[:len(data) // step * step]
        out = bytearray(len(data) // step * 2)
        out[0::2], out[1::2] = data[step - 2::step], data[step - 1::step]
        return bytes(out)
    if tag == 3 and bits in (32, 64):
        src = array("f" if bits == 32 else "d")
        src.frombytes(data[:len(data) // src.itemsize * src.itemsize])
        if any(not math.isfinite(x) for x in src):
            raise SoundError("%s: contains invalid (non-finite) samples" % path.name)
        return array("h", [max(-32768, min(32767, round(x * 32767))) for x in src]).tobytes()
    raise SoundError("%s: unsupported WAV encoding (format %d, %d bit)" % (path.name, tag, bits))


def read_wav(path):
    d = path.read_bytes()
    if len(d) < 12 or d[:4] != b"RIFF" or d[8:12] != b"WAVE":
        raise SoundError("%s: not a WAV file" % path.name)
    o, fmt, pcm = 12, None, None
    while o + 8 <= len(d) and pcm is None:
        tag, size = d[o:o + 4], sb.u32(d, o + 4)
        body = d[o + 8:o + 8 + size]
        if tag == b"fmt " and len(body) >= 16:
            kind, ch, rate, _bps, _al, bits = struct.unpack_from("<HHIIHH", body)
            if kind == 0xFFFE and len(body) >= 26:
                kind = sb.u16(body, 24)
            fmt = kind, ch, rate, bits
        elif tag == b"data":
            pcm = body
        o += 8 + size + (size & 1)
    if not fmt or pcm is None:
        raise SoundError("%s: WAV file has no audio" % path.name)
    kind, ch, rate, bits = fmt
    if not 1 <= ch <= 2:
        raise SoundError("%s: %d channels; use mono or stereo" % (path.name, ch))
    pcm = _to_pcm16(pcm, kind, bits, path)
    return pcm[:len(pcm) // (2 * ch) * 2 * ch], rate, ch


def load_sample(path, warn):
    if not path.is_file():
        raise SoundError("no file %s" % path)
    if path.stat().st_size > MAX_SOURCE_FILE:
        raise SoundError("%s is larger than %d MB" % (path.name, MAX_SOURCE_FILE >> 20))
    with open(path, "rb") as f:
        magic = f.read(4)
    if magic == b"ADAR":
        return sb.load_adar(path.read_bytes(), path.name)
    if magic == b"RIFF":
        pcm, rate, ch = read_wav(path)
    else:
        pcm = None
    if pcm is None or rate not in sb.RATES:
        ffmpeg = shutil.which("ffmpeg")
        if not ffmpeg:
            raise SoundError("%s: %s; convert it to a 48000 Hz 16-bit WAV, or install ffmpeg and it is done for you"
                             % (path.name, "not a WAV file" if pcm is None else "%d Hz is not a rate the game plays" % rate))
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out.wav"
            r = subprocess.run([ffmpeg, "-v", "error", "-nostdin", "-i", str(path), "-vn", "-ar", "48000", "-c:a", "pcm_s16le",
                                str(out)], capture_output=True, text=True, errors="replace")
            if r.returncode or not out.is_file():
                raise SoundError("%s: ffmpeg could not read it: %s" % (path.name, r.stderr.strip()[-200:]))
            pcm, rate, ch = read_wav(out)
    if not pcm:
        raise SoundError("%s: no audio in it" % path.name)
    s = sb.wav_sample(pcm, rate, ch)
    s.update(measure(pcm, rate, ch))
    if s["peak"] == float("-inf"):
        warn("%s is silent" % path.name)
    elif s["peak"] >= -0.01:
        warn("%s touches full scale; it may be clipped" % path.name)
    if s["lead_ms"] > 40:
        warn("%s starts with %d ms of silence; it will feel late" % (path.name, s["lead_ms"]))
    return s


def measure(pcm, rate, ch):
    """Peak, loudest 100 ms and leading silence."""
    a = array("h")
    a.frombytes(pcm)
    if sys.byteorder == "big":
        a.byteswap()
    peak = max(max(a), -min(a))
    if not peak:
        return {"peak": float("-inf"), "loud": float("-inf"), "lead_ms": 0}
    win, best = max(1, rate // 10 * ch), 0.0
    for i in range(0, len(a), win):
        part = a[i:i + win:4 if win > 64 else 1]
        best = max(best, sum(x * x for x in part) / len(part))
    floor = max(1, peak // 100)
    lead = next(i for i, x in enumerate(a) if abs(x) >= floor)
    return {"peak": 20 * math.log10(peak / 32768), "loud": 10 * math.log10(max(best, 1e-9) / 32768 ** 2),
            "lead_ms": int(lead / ch / rate * 1000)}


# ---------------------------------------------------------------- the mod

class Mod:
    def __init__(self, path):
        self.root = Path(path).resolve()
        vdf = self.root / "mod.vdf"
        if not vdf.is_file():
            raise SoundError("no mod.vdf in %s; to make a sounds-only mod: r5f sound new <folder> --id Author.Name" % self.root)
        text = vdf.read_text(encoding="utf-8-sig", errors="replace")
        self.id = modfmt.vdf_value(text, "id")
        if not self.id or not modfmt.MOD_ID_RE.match(self.id):
            raise SoundError("mod.vdf has no valid \"id\"")
        self.ns = modfmt.namespace_of(self.id)
        self.prefix = self.ns + modfmt.SEPARATOR
        self.source = self.root / "s30" / (self.prefix + "sounds")
        self.ship = self.root / "audio" / "ship"
        self.vdf_text = text
        self.realm = (modfmt.vdf_value(text, "realm") or "both").lower()

    def overrides(self):
        try:
            tree = modfmt.parse_vdf(self.vdf_text)
        except ValueError as e:
            raise SoundError("mod.vdf: %s" % e)
        out = {}

        def block(items, name):
            return [x for k, v in items if k.lower() == name and isinstance(v, list) for x in v]

        top = [x for _k, v in tree if isinstance(v, list) for x in v]
        for key, value in block(block(top, "overrides"), "sounds"):
            if isinstance(value, str):
                out[sb.event_key(key)] = value.lower()
        return out


def number(spec, key, low, high, where):
    v = spec.get(key)
    if v is None:
        return None
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or not low <= v <= high:
        raise SoundError("%s: \"%s\" must be a number from %g to %g" % (where, key, low, high))
    return v


def only(spec, allowed, where):
    if not isinstance(spec, dict):
        raise SoundError("%s: expected { ... }" % where)
    extra = sorted(set(spec) - allowed)
    if extra:
        raise SoundError("%s: unknown \"%s\"; known: %s" % (where, extra[0], ", ".join(sorted(allowed))))


def template(stock, event, start, keep, where):
    """(event, index, settings) of the stock Start to copy."""
    event = stock_event(stock, event)
    for _hop in range(8):
        starts = stock.starts(event)
        if starts:
            break
        runs = [r for r in stock.runs(event) if sb.event_key(r.rsplit("/", 1)[-1]) in stock.events]
        if not runs:
            raise SoundError("%s: '%s' plays nothing by itself; pick another \"like\"" % (where, event))
        event = stock.find(runs[0])[0]
    else:
        raise SoundError("%s: '%s' only leads to other events" % (where, event))
    conditions = [stock.condition(b) for b in starts]
    if start is None:
        free = [i for i, c in enumerate(conditions) if c is None]
        if not free:
            raise SoundError("%s: every Start of '%s' has a condition (%s); set \"like_start\" and \"keep_condition\""
                             % (where, event, ", ".join(sorted(set(conditions)))))
        start = free[0]
    if isinstance(start, bool) or not isinstance(start, int) or not 0 <= start < len(starts):
        raise SoundError("%s: \"like_start\" must be 0 to %d for '%s'" % (where, len(starts) - 1, event))
    if conditions[start] and keep is None:
        raise SoundError("%s: Start %d of '%s' only plays on '%s'; set \"keep_condition\" to true (same rule) or false "
                         "(always play)" % (where, start, event, conditions[start]))
    st = stock.settings(event, start, bool(keep))
    trims = [(lay["volume"], lay["curve"]) for lay in stock.layers(starts[start])]
    fixed = [t for t, _c in trims if t is not None]
    st["layer_trim"] = max(fixed) if fixed else 0.0
    st["layer_curve"] = trims[0][1] if trims and not fixed else None
    return event, start, st


def load_plan(mod):
    path = mod.source / "sounds.json"
    if not path.is_file():
        raise SoundError("no %s; start with: r5f sound new %s" % (path, mod.root.name))
    try:
        plan = json.loads(path.read_text(encoding="utf-8-sig"))
    except ValueError as e:
        raise SoundError("sounds.json: %s" % e)
    only(plan, {"version", "bank", "sounds", "note"}, "sounds.json")
    if plan.get("version") != 1:
        raise SoundError("sounds.json: \"version\" must be 1")
    bank = plan.get("bank", "sounds")
    if not isinstance(bank, str) or not NAME_RE.match(bank) or len(mod.prefix + bank) > sb.MAX_BANK_NAME:
        raise SoundError("sounds.json: \"bank\" must be a-z, 0-9, _ and at most %d characters"
                         % max(0, sb.MAX_BANK_NAME - len(mod.prefix)))
    if not isinstance(plan.get("sounds"), dict) or not plan["sounds"]:
        raise SoundError("sounds.json: \"sounds\" is empty")
    return mod.prefix + bank, plan["sounds"]


def power(values):
    return 10 * math.log10(sum(10 ** (v / 10) for v in values))


def match_gain(layers, target):
    """(dB that makes these layers together as loud as the stock Start, held back by its peak)."""
    mine, peak = [], -120.0
    for lay in layers:
        got = [s for _n, s in lay["samples"] if s.get("loud", float("-inf")) > -90]
        if not got:
            return None, False
        mine.append(sum(s["loud"] for s in got) / len(got) + lay["trim"])
        peak = max(peak, max(s["peak"] for s in got) + lay["trim"])
    want, room = target[0] - power(mine), max(target[1], 0.0) - peak
    return min(want, room), want > room + 3


def compile_plan(mod, game, sounds, warn):
    """sounds.json -> events for the bank writer, and {stock event: mod event}."""
    stock, cache, events, replaces, patterns = game.stock, {}, [], {}, []

    def samples(files, where):
        if isinstance(files, str):
            files = [files]
        if not isinstance(files, list) or not files or not all(isinstance(f, str) for f in files):
            raise SoundError("%s: \"files\" must list at least one file" % where)
        if len(files) > 64:
            raise SoundError("%s: at most 64 files in one layer" % where)
        out = []
        for f in files:
            p = (mod.source / f).resolve()
            if mod.source not in p.parents:
                raise SoundError("%s: '%s' is outside %s" % (where, f, mod.source.name))
            if p not in cache:
                stem = re.sub(r"[^a-z0-9_]+", "_", p.relative_to(mod.source).with_suffix("").as_posix().lower())
                cache[p] = mod.prefix + stem, load_sample(p, warn)
            out.append(cache[p])
        return out

    for name, spec in sounds.items():
        event, where = mod.prefix + name, "sound '%s'" % name
        if not NAME_RE.match(name):
            raise SoundError("%s: names use a-z, 0-9 and _ only, at most 64" % where)
        only(spec, SOUND_KEYS, where)
        starts, first = [], None
        parts = spec.get("starts", [spec])
        if not isinstance(parts, list) or not parts or len(parts) > 15:
            raise SoundError("%s: \"starts\" must list 1 to 15 Starts" % where)
        if "starts" in spec and ("files" in spec or "layers" in spec):
            raise SoundError("%s: put files inside \"starts\", not next to it" % where)
        for i, part in enumerate(parts):
            at = where if part is spec else "%s Start %d" % (where, i)
            if part is not spec:
                only(part, START_KEYS, at)
                part = dict({k: v for k, v in spec.items() if k in START_KEYS}, **part)
            if "like" not in part:
                raise SoundError("%s: needs \"like\": a stock event to copy the mix from (r5f sound list <word>)" % at)
            source, index, st = template(stock, part["like"], part.get("like_start"), part.get("keep_condition"), at)
            first = first or source
            if ("files" in part) == ("layers" in part):
                raise SoundError("%s: give either \"files\" or \"layers\"" % at)
            layers = part.get("layers", [{"files": part.get("files")}])
            if not isinstance(layers, list) or not 1 <= len(layers) <= 16:
                raise SoundError("%s: \"layers\" must list 1 to 16 layers" % at)
            volume = number(part, "volume", -60, 20, at) or 0
            st["level"] = st["level"] * 10 ** (volume / 20)
            st["pitch"] *= number(part, "pitch", 0.25, 4, at) or 1
            for key, low, high in (("cooldown_ms", 0, 60000), ("fade_in_ms", 0, 60000), ("fade_out_ms", 0, 60000)):
                v = number(part, key, low, high, at)
                st[key] = st[key] if v is None else float(v)
            voices = number(part, "max_voices", 0, 64, at)
            st["max_voices"] = st["max_voices"] if voices is None else int(voices)
            if "loop" in part:
                if not isinstance(part["loop"], bool):
                    raise SoundError("%s: \"loop\" must be true or false" % at)
                st["loops"] = 0 if part["loop"] else 1
            elif st["loops"] == 0:
                warn("%s loops because '%s' does; set \"loop\" to say so" % (at, source))
            trim, curve = st.pop("layer_trim"), st.pop("layer_curve")
            st["layers"] = []
            for j, lay in enumerate(layers):
                only(lay, LAYER_KEYS, "%s layer %d" % (at, j))
                extra = number(lay, "volume", -60, 20, at) or 0
                got = samples(lay.get("files"), "%s layer %d" % (at, j) if len(layers) > 1 else at)
                if st["falloff"] and any(s["channels"] > 1 for _n, s in got):
                    warn("%s fades with distance; mono files place better in the world than stereo" % at)
                st["layers"].append({"samples": got, "trim": trim + extra, "curve": None if extra else curve})
            match = part.get("match", True)
            if not isinstance(match, bool):
                raise SoundError("%s: \"match\" must be true or false" % at)
            st["matched"] = None
            if match:
                bare = [{"samples": lay["samples"], "trim": number(own, "volume", -60, 20, at) or 0}
                        for lay, own in zip(st["layers"], layers)]
                target = game.level(source, index)
                gain, held = (None, False) if target is None else match_gain(bare, target)
                if gain is None:
                    warn("%s: loudness of %s is unknown; check the volume in game" % (
                        at, "'%s'" % source if target is None else "its files"))
                else:
                    if abs(gain) > MAX_MATCH_DB:
                        warn("%s: needs %+.0f dB to match '%s'; limited to %d, fix the file's volume"
                             % (at, gain, source, MAX_MATCH_DB))
                        gain = max(-MAX_MATCH_DB, min(MAX_MATCH_DB, gain))
                    elif held:
                        warn("%s: stays quieter than '%s' because its peaks are as high already; use a denser or "
                             "longer sound, or set \"volume\"" % (at, source))
                    st["matched"] = round(gain, 1)
                    for lay, own in zip(st["layers"], bare):
                        lay["trim"], lay["curve"] = own["trim"] + gain, None
            starts.append(st)
        radius = number(spec, "radius", 1, 1000000, where)
        events.append({"event": event, "starts": starts, "radius": radius or stock.radius(first),
                       "controllers": [c for c in stock.controllers(first) if c in game.project.controllers]})
        targets = spec.get("replaces", [])
        targets = [targets] if isinstance(targets, str) else targets
        if not isinstance(targets, list):
            raise SoundError("%s: \"replaces\" must list stock events" % where)
        for t in targets:
            if isinstance(t, str) and "*" in t:
                patterns.append((t, event, where))
                continue
            key = stock_event(stock, t).lower()
            if key in replaces:
                raise SoundError("%s: '%s' is already replaced by %s" % (where, t, replaces[key]))
            replaces[key] = event
    # Names win over patterns, and an earlier pattern over a later one.
    for text, event, where in patterns:
        test = re.compile(fnmatch.translate(sb.event_key(text)))
        found = [real.lower() for key, (real, _o) in stock.events.items() if test.match(key)]
        if not found:
            raise SoundError("%s: no stock event matches '%s'" % (where, text))
        if len(found) > 4 * MAX_REPLACES:
            raise SoundError("%s: '%s' matches %d events; make it narrower" % (where, text, len(found)))
        for key in sorted(found):
            replaces.setdefault(key, event)
    if len(replaces) > MAX_REPLACES:
        raise SoundError("%d stock events replaced; a mod can replace %d" % (len(replaces), MAX_REPLACES))
    return events, replaces


def vdf_problems(mod, replaces):
    have = mod.overrides()
    return [(k, v) for k, v in replaces.items() if have.get(sb.event_key(k)) != v.lower()]


def apply_vdf(mod, replaces):
    """Writes the sound replacements into mod.vdf; only its "sounds" block is touched."""
    text = mod.vdf_text
    token = re.compile(r'//[^\n]*|"[^"]*"|[{}]')

    def block(name, start, end):
        """(after the opening brace, at the closing brace) of a direct child block, or None."""
        depth, last, opened = 0, "", None
        for m in token.finditer(text, start, end):
            v = m.group()
            if v.startswith("//"):
                continue
            if v == "{":
                depth += 1
                if depth == 1 and last.lower() == name:
                    opened = m.end()
            elif v == "}":
                depth -= 1
                if depth == 0 and opened is not None:
                    return opened, m.start()
            elif depth == 0:
                last = v[1:-1]
        return None

    root = block("mod", 0, len(text))
    if not root:
        raise SoundError("mod.vdf has no \"mod\" block")
    keep = {k: v for k, v in mod.overrides().items() if not v.startswith(mod.prefix) or k not in {
        sb.event_key(x) for x in replaces}}
    names = {v for v in replaces.values()}
    keep = {k: v for k, v in keep.items() if v not in names}
    rows = sorted(list(keep.items()) + list(replaces.items()))
    body = "".join('\n\t\t\t"%s"\t"%s"' % r for r in rows) + "\n\t\t"
    over = block("overrides", *root)
    sounds = block("sounds", *over) if over else None
    if sounds:
        text = text[:sounds[0]] + body + text[sounds[1]:]
    elif over:
        text = text[:over[0]] + '\n\t\t"sounds"\n\t\t{' + body + "}" + text[over[0]:]
    else:
        at = root[1]
        text = text[:at].rstrip() + '\n\n\t"Overrides"\n\t{\n\t\t"sounds"\n\t\t{' + body + "}\n\t}\n" + text[at:]
    old, mod.vdf_text = mod.vdf_text, text
    if vdf_problems(mod, replaces):
        mod.vdf_text = old
        raise SoundError("could not edit mod.vdf; add the lines by hand:\n" + vdf_block(sorted(replaces.items())))
    (mod.root / "mod.vdf").write_text(text, encoding="utf-8", newline="\n")


def vdf_block(pairs):
    return "\t\"Overrides\"\n\t{\n\t\t\"sounds\"\n\t\t{\n%s\t\t}\n\t}" % "".join(
        '\t\t\t"%s"\t"%s"\n' % p for p in pairs)


# ---------------------------------------------------------------- commands

def describe(game, name):
    stock = game.stock
    real = stock_event(stock, name)
    out = {"event": real, "radius": stock.radius(real), "plays_also": stock.runs(real), "starts": []}
    for i, b in enumerate(stock.starts(real)):
        try:
            st = stock.settings(real, i)
        except SoundError:
            st = None
        layers = []
        for lay in stock.layers(b):
            found = [stock.sound(s) for s in lay["samples"]]
            layers.append({"volume": lay["volume"], "files": [
                {"name": s["name"], "seconds": round(s["seconds"], 3), "voice": s["voice"]} for s in found if s]})
        out["starts"].append({
            "start": i, "condition": stock.condition(b), "copyable": st is not None,
            "bus": sb.u32(b, sb.u16(b, 0x72) * 4 + 4), "volume_db": round(20 * math.log10(max(sb.f32(b, 0x10), 1e-6)), 1),
            "loudness_db": (game.level(real, i) or [None])[0], "falloff": bool(st and st["falloff"]), "loop": bool(st and st["loops"] == 0),
            "cooldown_ms": round(sb.f32(b, 0x2C), 1), "max_voices": sb.u16(b, 0x36), "layers": layers})
    return out


def weapon_events(game, weapon):
    path = game.root / "platform" / "scripts" / "weapons" / (weapon + ".txt")
    if not re.match(r"^[a-z0-9_]+$", weapon) or not path.is_file():
        raise SoundError("no platform/scripts/weapons/%s.txt in the game folder" % weapon)
    out = {}
    for key, value in re.findall(r'^\s*"([^"]+)"\s+"([^"]+)"', path.read_text(encoding="utf-8", errors="replace"), re.M):
        if sb.event_key(value) in game.stock.events and key.lower() not in ("printname", "shortprintname"):
            out.setdefault(game.stock.find(value)[0], []).append(key)
    return out


def cmd_list(args, game):
    if args.weapon:
        rows = weapon_events(game, args.weapon.lower())
        if args.json:
            return {"weapon": args.weapon, "events": rows}
        for ev, keys in sorted(rows.items(), key=lambda r: r[1][0]):
            print("%-60s %s" % (ev, ", ".join(dict.fromkeys(keys))))
        print("%d events" % len(rows))
        return None
    words = [w.lower() for w in args.words]
    if not words:
        raise SoundError("give a word to search, for example: r5f sound list flesh headshot")
    rows = sorted((real for key, (real, _o) in game.stock.events.items()
                   if all(w in key for w in words) and not any(x.lower() in key for x in args.without)), key=str.lower)
    if args.json:
        return {"count": len(rows), "events": rows[:args.limit]}
    print("\n".join(rows[:args.limit]))
    print("%d events%s" % (len(rows), "" if len(rows) <= args.limit else "; first %d shown, add words or --limit" % args.limit))
    return None


def cmd_info(args, game):
    out = [describe(game, e) for e in args.events]
    if args.json:
        return {"events": out}
    for ev in out:
        print("%s   heard up to %s" % (ev["event"], "%d units" % ev["radius"] if ev["radius"] else "any distance"))
        for r in ev["plays_also"]:
            print("  also plays %s" % r)
        for s in ev["starts"]:
            notes = [n for n, on in (("loops", s["loop"]), ("fades with distance", s["falloff"]),
                                     ("cannot be copied", not s["copyable"])) if on]
            if s["condition"]:
                notes.append("only when: " + s["condition"])
            print("  Start %d  bus 0x%X  %+.1f dB  loudness %s  voices %d%s" % (
                s["start"], s["bus"], s["volume_db"], "?" if s["loudness_db"] is None else "%.1f" % s["loudness_db"], s["max_voices"],
                                                               "  " + ", ".join(notes) if notes else ""))
            for i, lay in enumerate(s["layers"]):
                vol = "curve" if lay["volume"] is None else "%+.1f dB" % lay["volume"]
                print("    layer %d (%s): %s" % (i, vol, ", ".join("%s %.2fs" % (f["name"], f["seconds"])
                                                                for f in lay["files"][:6])
                                                 + (" and %d more" % (len(lay["files"]) - 6) if len(lay["files"]) > 6 else "")))
    return None


def new_sound_mod(folder, mod_id):
    """A mod with no scripts whose sounds work on every server."""
    import cli
    if folder.exists():
        raise SoundError("%s already exists; leave out --id to add sounds to it" % folder)
    name = mod_id.split(".")[-1]
    if folder.name != name:
        raise SoundError("the folder must be named '%s' for the id '%s'" % (name, mod_id))
    folder.parent.mkdir(parents=True, exist_ok=True)
    cli.main(["mod", "new", mod_id, "--dir", str(folder.parent)])
    shutil.rmtree(folder / "scripts")
    text = (folder / "mod.vdf").read_text(encoding="utf-8")
    keep = "\n".join('\t"%s"\t"%s"' % (k, "client" if k == "realm" else modfmt.vdf_value(text, k))
                     for k in ("author", "name", "id", "description", "version", "realm"))
    (folder / "mod.vdf").write_text('"mod"\n{\n%s\n\n\t"GameBuilds"\n\t{\n\t\t"s30"\t"1"\n\t}\n}\n' % keep,
                                    encoding="utf-8", newline="\n")


def cmd_new(args, game):
    if args.id:
        new_sound_mod(Path(args.mod).resolve(), args.id)
    mod = Mod(args.mod)
    path = mod.source / "sounds.json"
    if path.exists():
        raise SoundError("%s already exists" % path)
    like = stock_event(game.stock, args.like)
    sounds = {}
    if args.source:
        src = Path(args.source).resolve()
        files = sorted((p for p in src.iterdir() if p.is_file() and p.suffix.lower() in AUDIO_EXT), key=lambda p: p.name.lower())
        if not files:
            raise SoundError("no sound files in %s" % src)
        mod.source.mkdir(parents=True, exist_ok=True)
        for p in files:
            stem = re.sub(r"[^a-z0-9]+", "_", p.stem.lower()).strip("_") or "sound"
            name = re.sub(r"_?\d+$", "", stem)[:64] or stem[:64]
            if src != mod.source:
                shutil.copyfile(p, mod.source / p.name)
            sounds.setdefault(name, {"files": [], "like": like, "volume": 0, "replaces": []})["files"].append(p.name)
    else:
        sounds["hit"] = {"files": ["hit_1.wav", "hit_2.wav"], "like": like, "volume": 0, "replaces": [like]}
    mod.source.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"version": 1, "bank": "sounds", "sounds": sounds}, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("wrote %s (%d sounds)\nnext: edit it, then r5f sound build %s" % (path, len(sounds), args.mod))
    return None


def cmd_build(args, game):
    mod, warnings = Mod(args.mod), []
    bank, sounds = load_plan(mod)
    events, replaces = compile_plan(mod, game, sounds, warnings.append)
    # Check in a side folder first: a failed build never leaves half a bank set behind.
    mod.ship.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".sound_build_", dir=mod.root) as tmp:
        report = sb.write_bank(tmp, bank, events, game.project, game.stock.state_dwords)
        bad = sb.check_bank(Path(tmp) / (bank + ".mbnk"), game.project, game.stock, mod.prefix)
        if bad:
            raise SoundError("the bank did not pass its own check, nothing was written:\n  " + "\n  ".join(bad[:20]))
        for p in sorted(Path(tmp).iterdir()):
            os.replace(p, mod.ship / p.name)
    if args.apply and replaces:
        apply_vdf(mod, replaces)
    missing = vdf_problems(mod, replaces)
    if replaces and mod.realm == "both":
        warnings.append("mod.vdf realm is \"both\": the replacements are off on servers without this mod; "
                        "use \"client\" if the mod is sounds only")
    others = sorted(p.stem for p in mod.ship.glob("*.mbnk") if p.stem != bank)
    if others:
        warnings.append("other banks in audio/ship: %s; delete them if you renamed \"bank\"" % ", ".join(others))
    report.update(event_names=[e["event"] for e in events], warnings=warnings,
                  matched_db={e["event"]: [s["matched"] for s in e["starts"]] for e in events},
                  mod_vdf_missing=[list(p) for p in missing])
    if args.json:
        return report
    print("built %s: %d events, %d samples, %.1f MB" % (bank, report["events"], report["samples"],
                                                     (report["bank_bytes"] + report["stream_bytes"]) / 1048576))
    for e, gains in report["matched_db"].items():
        print("  %s   %s" % (e, ", ".join("not matched" if g is None else "matched %+.1f dB" % g for g in gains)))
    for w in warnings:
        print("warning: " + w)
    if missing:
        print("\nmod.vdf does not replace these yet; build with --apply to write them, or add them:\n" + vdf_block(missing))
    return None


def cmd_check(args, game):
    mod = Mod(args.mod)
    banks = sorted(mod.ship.glob("*.mbnk")) if mod.ship.is_dir() else []
    if not banks:
        raise SoundError("no banks in audio/ship; run: r5f sound build %s" % args.mod)
    problems, names = [], set()
    for p in banks:
        found = sb.check_bank(p, game.project, game.stock, mod.prefix)
        problems += ["%s: %s" % (p.name, m) for m in found]
        if not found:
            b = sb.Bank(p)
            names |= set(b.events)
            b.close()
    for key, value in mod.overrides().items():
        if key not in game.stock.events:
            problems.append("mod.vdf replaces '%s', which the game does not have" % key)
        if sb.event_key(value) not in names:
            problems.append("mod.vdf uses '%s', which is in none of the mod's banks" % value)
    if (mod.source / "sounds.json").is_file():
        _bank, sounds = load_plan(mod)
        _events, replaces = compile_plan(mod, game, sounds, lambda _m: None)
        missing = vdf_problems(mod, replaces)
        if missing:
            problems.append("mod.vdf lacks %d sound replacements (%s ...); run: r5f sound build %s --apply"
                            % (len(missing), missing[0][0], args.mod))
        problems += ["'%s' is in sounds.json but not in the bank; build again" % e["event"] for e in _events
                     if sb.event_key(e["event"]) not in names]
    if args.json:
        return {"ok": not problems, "problems": problems, "events": sorted(names)}
    print("\n".join(problems) if problems else "OK: %d banks, %d events" % (len(banks), len(names)))
    if problems:
        raise SystemExit(1)
    return None


def add_parsers(sub):
    parser = sub.add_parser("sound", help="build Season 30 sound banks from WAV files")
    cmds = parser.add_subparsers(dest="action", required=True)

    def add(name, func, text):
        p = cmds.add_parser(name, help=text)
        p.add_argument("--game", help="Season 30 install folder; remembered after the first use")
        p.add_argument("--json", action="store_true", help="one JSON object on stdout")
        p.set_defaults(func=run, sound_func=func)
        return p

    p = add("list", cmd_list, "search the game's sound events")
    p.add_argument("words", nargs="*", help="every word must be in the name")
    p.add_argument("--without", action="append", default=[], help="leave out names with this word")
    p.add_argument("--weapon", help="events used by a weapon file, for example mp_weapon_r97")
    p.add_argument("--limit", type=int, default=60)
    p = add("info", cmd_info, "show what stock events play")
    p.add_argument("events", nargs="+")
    p = add("new", cmd_new, "start a sounds.json in a mod")
    p.add_argument("mod")
    p.add_argument("--id", help="also create the mod, sounds only, with this id: Author.Name")
    p.add_argument("--from", dest="source", help="folder of sound files; name_1, name_2 become one sound")
    p.add_argument("--like", default="flesh_bulletimpact_1p_vs_3p", help="stock event to copy the mix from")
    p = add("build", cmd_build, "build the mod's bank")
    p.add_argument("mod")
    p.add_argument("--apply", action="store_true", help="write the replacements into mod.vdf")
    p = add("check", cmd_check, "check the mod's banks and mod.vdf")
    p.add_argument("mod")


def run(args):
    try:
        result = args.sound_func(args, Game(args.game))
    except (SoundError, OSError, struct.error, IndexError) as e:
        text = str(e) if isinstance(e, (SoundError, OSError)) else "damaged sound file (%s)" % e
        if args.json:
            print(json.dumps({"ok": False, "error": text}))
        else:
            print("error: " + text, file=sys.stderr)
        raise SystemExit(1)
    if result is not None:
        result.setdefault("ok", True)
        print(json.dumps(result, indent=1))
        if not result["ok"]:
            raise SystemExit(1)
