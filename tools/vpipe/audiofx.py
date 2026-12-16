"""Original (own-work, CC0) procedural music beds + SFX, and the final mix with voice ducking.
No third-party audio is used, so nothing needs a credit. Beds are generated once into assets/audio/."""
import subprocess
from pathlib import Path
import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt

SR = 48000
ROOT = Path(__file__).resolve().parents[2] / "assets" / "audio"


def _n(m):  # midi -> Hz
    return 440.0 * 2 ** ((m - 69) / 12)


def _env(n, a=0.02, r=0.3):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] = np.linspace(1, 0, nr)
    return e


def _reverb(x, secs=1.8, mix=0.28, seed=1):
    rng = np.random.default_rng(seed)
    ir = rng.standard_normal(int(secs * SR)) * np.exp(-np.linspace(0, 6, int(secs * SR)))
    wet = fftconvolve(x, ir)[: len(x)]
    wet /= (np.abs(wet).max() + 1e-9) / (np.abs(x).max() + 1e-9)
    return x * (1 - mix) + wet * mix


def _lp(x, hz):
    return sosfilt(butter(2, hz, "lp", fs=SR, output="sos"), x)


def gen_bed(style="story", out=None, loops=3):
    prog = {"story": ([57, 53, 60, 55], 4.0, 82, "minor"), "upbeat": ([60, 55, 57, 53], 3.5, 104, "major")}[style]
    roots, clen, bpm, mode = prog
    third = 3 if mode == "minor" else 4
    total = clen * len(roots) * loops
    n = int(total * SR)
    t = np.arange(n) / SR
    mix = np.zeros(n)
    beat = 60 / bpm
    for ci in range(len(roots) * loops):
        r = roots[ci % len(roots)]
        s0 = int(ci * clen * SR)
        m = int(clen * SR) + int(0.8 * SR)
        m = min(m, n - s0)
        tt = np.arange(m) / SR
        notes = [r - 12, r, r + third + (0 if r != 53 else 1), r + 7]
        pad = sum(np.sin(2 * np.pi * _n(x) * tt) + 0.5 * np.sin(2 * np.pi * _n(x) * 1.004 * tt + 1) for x in notes[1:])
        pad += 1.4 * np.sin(2 * np.pi * _n(notes[0]) * tt)
        mix[s0:s0 + m] += pad * _env(m, 0.9, 0.9) * 0.10
        # plucks: arpeggio on every beat (story: every 2nd)
        step = beat if style == "upbeat" else beat * 1.5
        k, tp = 0, 0.0
        while tp < clen:
            note = notes[1 + k % 3] + 12
            L = int(1.2 * SR)
            i0 = s0 + int(tp * SR)
            if i0 + L < n:
                tl = np.arange(L) / SR
                pl = (np.sin(2 * np.pi * _n(note) * tl) + 0.3 * np.sin(4 * np.pi * _n(note) * tl)) * np.exp(-tl * 4.5)
                mix[i0:i0 + L] += pl * 0.11
            tp += step
            k += 1
        if style == "upbeat":  # soft hat ticks
            rng = np.random.default_rng(ci)
            for h in range(int(clen / (beat / 2))):
                i0 = s0 + int(h * beat / 2 * SR)
                L = int(0.05 * SR)
                if i0 + L < n:
                    mix[i0:i0 + L] += rng.standard_normal(L) * np.exp(-np.linspace(0, 8, L)) * 0.012
    mix = _lp(mix, 4200)
    mix = _reverb(mix)
    seg = int(clen * len(roots) * SR)  # make it loop: fold the tail back onto the start
    one = mix[:seg].copy()
    tail = mix[seg:seg + int(1.5 * SR)]
    one[: len(tail)] += tail
    f = int(0.05 * SR)
    one[:f] *= np.linspace(0, 1, f)
    one[-f:] *= np.linspace(1, 0, f)
    one /= np.abs(one).max() + 1e-9
    out = Path(out or ROOT / f"bed_{style}.wav")
    out.parent.mkdir(parents=True, exist_ok=True)
    _write(out, one * 0.9)
    return out


def _write(path, mono):
    st = np.stack([mono, mono], 1)
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    import wave
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())


def whoosh(secs=0.45, seed=0, up=True):
    n = int(secs * SR)
    rng = np.random.default_rng(seed)
    x = rng.standard_normal(n)
    out = np.zeros(n)
    for lo, hi, w in ((300, 900, 1.0), (900, 3000, 0.7)):
        out += sosfilt(butter(2, [lo, hi], "bp", fs=SR, output="sos"), x) * w
    sweep = np.sin(np.linspace(0, np.pi, n)) ** 2
    if not up:
        sweep = sweep[::-1] * sweep
    return out * sweep / (np.abs(out).max() + 1e-9) * 0.6


def pop(freq=880):
    n = int(0.16 * SR)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * freq * t) + 0.4 * np.sin(2 * np.pi * freq * 2 * t)) * np.exp(-t * 28) * 0.5


def boom():
    n = int(0.5 * SR); t = np.arange(n) / SR
    f = 120 * np.exp(-t * 7) + 38
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)
    click = np.random.default_rng(3).standard_normal(n) * np.exp(-t * 90) * 0.5
    return (body + click) * 0.9


def coin():
    """bright two-hit 'cha-ching' (inharmonic metallic partials)"""
    n = int(0.7 * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for t0, base, g in ((0.0, 1.0, 1.0), (0.085, 1.335, 0.9)):
        m = t >= t0
        tt = (t - t0)[m]
        x[m] += sum(np.sin(2 * np.pi * f * base * tt + i) * w for i, (f, w) in enumerate(((2093, 1), (3136, .7), (4699, .5), (6271, .3)))) * np.exp(-tt * 9) * g * 0.22
    return x


def tick(freq=1800):
    n = int(0.035 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * freq * t) + 0.5 * np.random.default_rng(int(freq)).standard_normal(n) * 0.3) * np.exp(-t * 120) * 0.5


def thump(f0=68, secs=0.3):
    n = int(secs * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(f0 * np.exp(-t * 5) + 30) / SR) * np.exp(-t * 11) * 0.9


def sweep(f1, f2, secs=0.35, decay=5.0, harm=0.35):
    n = int(secs * SR); t = np.arange(n) / SR
    f = f1 * (f2 / f1) ** (t / secs)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) + harm * np.sin(2 * ph)) * np.exp(-t * decay) * np.minimum(1, t * 200) * 0.5


def riser(secs=0.34, seed=5):
    n = int(secs * SR); rng = np.random.default_rng(seed)
    x = rng.standard_normal(n); out = np.zeros(n)
    for lo, hi in ((500, 1200), (1200, 3500), (3500, 7000)):
        out += sosfilt(butter(2, [lo, hi], "bp", fs=SR, output="sos"), x)
    env = np.linspace(0, 1, n) ** 2.2
    return out * env / (np.abs(out).max() + 1e-9) * 0.55


def sparkle(seed=2):
    rng = np.random.default_rng(seed); n = int(0.5 * SR); x = np.zeros(n)
    for k in range(5):
        i0 = int(k * 0.05 * SR); f = 2500 + 700 * k
        L = int(0.12 * SR); t = np.arange(L) / SR
        x[i0:i0 + L] += np.sin(2 * np.pi * f * t) * np.exp(-t * 30) * 0.3
    return x


_PENT = [523.25, 587.33, 659.25, 783.99, 880.0, 1046.5, 1174.7, 1318.5]   # C major pentatonic: pops sound musical, not identical


def sfx_track(events, total, out):
    """events: [(time_s, kind[, arg])]. Legacy kinds (offset built in): hit | beat | scene.
    Absolute-time kinds: coin, tick (arg=freq), down, up, pop (arg=index -> pentatonic note), pin, swell, whoosh(arg=0/1 direction), scenecut."""
    n = int((total + 2) * SR)
    x = np.zeros(n)
    cache = {}

    def get(name, arg=None):
        k = (name, arg)
        if k not in cache:
            cache[k] = {
                "wb": lambda: whoosh(0.32, 1), "ws": lambda: whoosh(0.55, 2), "bm": boom, "coin": coin, "thump": thump,
                "tick": lambda: tick(arg or 1800), "down": lambda: sweep(700, 110, 0.4, 6), "up": lambda: (lambda a, b: np.pad(a, (0, len(b) - len(a))) + b)(sweep(380, 1500, 0.32, 5), sparkle()),
                "pop": lambda: pop(_PENT[(arg or 0) % len(_PENT)]), "pin": lambda: pop(1568) + 0.4 * np.concatenate([np.zeros(int(0.09 * SR)), pop(1568)])[:int(0.16 * SR)],
                "riser": lambda: riser(0.34), "swell": lambda: riser(0.7, 9) * 0.6,
                "whd": lambda: whoosh(0.42, 7, up=False), "whu": lambda: whoosh(0.42, 8, up=True),
            }[name]()
        return cache[k]

    def put(name, t, g=1.0, arg=None):
        s_ = get(name, arg); i = max(int(t * SR), 0); m = min(len(s_), n - i)
        if m > 0:
            x[i:i + m] += s_[:m] * g

    for ev in events:
        t, kind = ev[0], ev[1]
        arg = ev[2] if len(ev) > 2 else None
        if kind == "hit":
            put("bm", t, 1.0); put("wb", t, 0.5)
        elif kind == "beat":
            put("wb", t - 0.12, 0.5); put("pop", t - 0.12, 0.33, arg)
        elif kind == "scene":
            put("ws", t - 0.2, 0.9); put("pop", t - 0.2, 0.4, 2)
        elif kind == "scenecut":   # curtain covers the cut: riser in, thump on the cut, whoosh as it uncovers
            put("riser", t - 0.34, 0.8); put("thump", t, 0.75); put("whd" if int(arg or 0) % 2 else "whu", t + 0.02, 0.55)
        elif kind == "coin":
            put("coin", t, 0.8)
        elif kind == "tick":
            put("tick", t, 0.5, arg)
        elif kind in ("down", "up", "pin", "swell"):
            put(kind, t, 0.7)
        elif kind == "pop":
            put("pop", t, 0.38, arg)
        elif kind == "whoosh":
            put("whd" if arg else "whu", t, 0.5)
    _write(out, np.tanh(x * 0.8))
    return out


def mix_final(joined, bed, sfx, final, music_db=-14, sfx_db=-15):
    fc = (f"[0:a]asplit=2[v1][v2];[1:a]volume={music_db}dB[m];"
          "[m][v2]sidechaincompress=threshold=0.015:ratio=10:attack=15:release=450[md];"
          f"[2:a]volume={sfx_db}dB[sf];[v1][md][sf]amix=inputs=3:duration=first:normalize=0:dropout_transition=0,"
          "loudnorm=I=-16:TP=-1.5:LRA=11,alimiter=limit=0.89:level=disabled[a]")   # loudnorm: edge/VieNeu voices differ in level; target -16 LUFS
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(joined), "-stream_loop", "-1", "-i", str(bed), "-i", str(sfx),
                    "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(final)], check=True)
