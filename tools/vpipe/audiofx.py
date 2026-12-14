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


def sfx_track(events, total, out):
    """events: [(time_s, kind)] kind in beat|scene. Returns wav path."""
    n = int((total + 2) * SR)
    x = np.zeros(n)
    wb, ws, pp, pd, bm = whoosh(0.32, 1), whoosh(0.55, 2), pop(1046), pop(660), boom()
    for t, kind in events:
        i = max(int((t - (0.0 if kind == "hit" else 0.12 if kind == "beat" else 0.2)) * SR), 0)
        for s, g in ((bm, 1.0), (wb, 0.5)) if kind == "hit" else ((wb, 0.55), (pp, 0.35)) if kind == "beat" else ((ws, 0.9), (pd, 0.45)):
            m = min(len(s), n - i)
            if m > 0:
                x[i:i + m] += s[:m] * g
    _write(out, x * 0.8)
    return out


def mix_final(joined, bed, sfx, final, music_db=-14, sfx_db=-15):
    fc = (f"[0:a]asplit=2[v1][v2];[1:a]volume={music_db}dB[m];"
          "[m][v2]sidechaincompress=threshold=0.015:ratio=10:attack=15:release=450[md];"
          f"[2:a]volume={sfx_db}dB[sf];[v1][md][sf]amix=inputs=3:duration=first:normalize=0:dropout_transition=0,"
          "alimiter=limit=0.95[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(joined), "-stream_loop", "-1", "-i", str(bed), "-i", str(sfx),
                    "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(final)], check=True)
