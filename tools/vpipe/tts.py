"""Narration synthesis. Returns (wav/mp3 path, [(word, start, end), ...]).
Providers:
  edge   - Microsoft neural voices via edge-tts (exact word timings). Needs normal internet.
  piper  - offline; needs voice .onnx (env PIPER_VOICE). Word times are estimated.
"""
import asyncio, os, subprocess, wave, re
from pathlib import Path


def duration(path: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def estimate_words(text: str, dur: float):
    toks = text.split()
    w = [max(len(re.sub(r"\W", "", t)), 1) + 2 for t in toks]
    tot, t0, res = sum(w), 0.0, []
    for tok, wt in zip(toks, w):
        d = dur * wt / tot
        res.append((tok, t0, t0 + d))
        t0 += d
    return res


async def _edge(text, voice, rate, out: Path):
    import edge_tts
    com = edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary")
    words = []
    with open(out, "wb") as f:
        async for ch in com.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                s = ch["offset"] / 1e7
                words.append((ch["text"], s, s + ch["duration"] / 1e7))
    return words


def synth(text: str, out_base: Path, cfg: dict):
    provider = cfg.get("provider", "edge")
    if provider == "edge":
        out = out_base.with_suffix(".mp3")
        words = asyncio.run(_edge(text, cfg.get("voice", "en-US-AndrewMultilingualNeural"), cfg.get("rate", "+0%"), out))
        if not words:
            words = estimate_words(text, duration(out))
        return out, words
    if provider == "piper":
        from piper import PiperVoice
        model = os.environ.get("PIPER_VOICE") or cfg.get("voice")
        if not model or not Path(model).exists():
            raise SystemExit("piper: set PIPER_VOICE=/path/to/voice.onnx")
        out = out_base.with_suffix(".wav")
        v = PiperVoice.load(model)
        with wave.open(str(out), "wb") as wf:
            v.synthesize_wav(text, wf)
        return out, estimate_words(text, duration(out))
    raise SystemExit(f"unknown tts provider {provider}")
