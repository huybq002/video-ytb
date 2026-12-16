"""Narration synthesis -> (audio path, [(word,start,end)]).
 edge  : Microsoft neural voices via edge-tts (exact word timings; needs normal internet / WebSocket)
 piper : offline. Model path from env PIPER_VOICE_<LANG> (e.g. PIPER_VOICE_EN, PIPER_VOICE_VI).
Env VPIPE_TTS=piper forces piper for every voice (used for offline tests / sandbox).
"""
import asyncio, os, subprocess, wave, re
from pathlib import Path


def duration(path: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def estimate_words(text, dur):
    toks = text.split()
    w = [max(len(re.sub(r"\W", "", t)), 1) + 2 for t in toks]
    tot, t0, res = sum(w), 0.0, []
    for tok, wt in zip(toks, w):
        d = dur * wt / tot
        res.append((tok, t0, t0 + d))
        t0 += d
    return res


async def _edge(text, voice, rate, out):
    ca = os.environ.get("SSL_CERT_FILE")      # behind a TLS-inspecting proxy edge-tts must trust its CA bundle (certifi ignores SSL_CERT_FILE); patch before import
    if ca and os.path.exists(ca):
        import certifi
        certifi.where = lambda: ca
    import edge_tts
    words = []
    with open(out, "wb") as f:
        async for ch in edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary").stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                s = ch["offset"] / 1e7
                words.append((ch["text"], s, s + ch["duration"] / 1e7))
    return words


_PIPER = {}


def synth(text, out_base: Path, cfg: dict, lang="en"):
    force = os.environ.get(f"VPIPE_TTS_{lang.upper()}") or os.environ.get("VPIPE_TTS")   # e.g. VPIPE_TTS_EN=piper in offline sandboxes
    provider = "piper" if force == "piper" else cfg.get("provider", "edge")
    if provider == "vieneu":
        return synth_vieneu(text, out_base, cfg)
    if provider == "edge":
        out = out_base.with_suffix(".mp3")
        import time
        for attempt in range(5):             # the service sometimes drops a connection (rate limiting) -> retry with backoff
            try:
                words = asyncio.run(_edge(text, cfg["voice"], cfg.get("rate", "+0%"), out))
                break
            except Exception:
                if attempt == 4:
                    raise
                time.sleep(3 * (attempt + 1))
        return out, words or estimate_words(text, duration(out))
    if provider == "piper":
        from piper import PiperVoice
        model = os.environ.get(f"PIPER_VOICE_{lang.upper()}") or os.environ.get("PIPER_VOICE")
        if not model or not Path(model).exists():
            raise SystemExit(f"piper: set PIPER_VOICE_{lang.upper()}=/path/to/voice.onnx")
        v = _PIPER.get(model) or _PIPER.setdefault(model, PiperVoice.load(model))
        out = out_base.with_suffix(".wav")
        with wave.open(str(out), "wb") as wf:
            v.synthesize_wav(text, wf)
        return out, estimate_words(text, duration(out))
    raise SystemExit(f"unknown tts provider {provider}")


# ---- VieNeu (Vietnamese, local ONNX/CPU or CUDA). pip install vieneu ; first run downloads the model from Hugging Face.
_VN = {}


def synth_vieneu(text, out_base: Path, cfg: dict):
    from vieneu import Vieneu
    eng = _VN.get("e") or _VN.setdefault("e", Vieneu())
    voice = cfg.get("voice", "Thiện Minh")
    bad = set(cfg.get("blacklist", []))
    ok = cfg.get("allowed")
    if voice in bad or (ok and voice not in ok):
        raise SystemExit(f"VieNeu voice '{voice}' is blacklisted / not in allowed list: {ok}")
    audio = eng.infer(text, voice=voice)
    out = out_base.with_suffix(".wav")
    eng.save(audio, str(out))
    return out, estimate_words(text, duration(out))
