"""script json -> MP4. One call = one (script, language) variant.
A scene = one narration clip + 1..n visual *beats* (each beat covers whole sentences, so the picture changes at sentence boundaries).
  scene: {"id","narration","narration_vi","beats":[{"n": sentences, "visual": {...}}]}   (or legacy "visual")
Visual `vi:{}` overrides apply to the VI variant. Playwright is launched once per variant (batched)."""
import json, re, subprocess, sys, shutil, hashlib
from pathlib import Path
from . import tts, visuals, captions, schema

PAD, FPS = 0.45, 30
REMO = Path(__file__).resolve().parents[1] / "remotion"
ANIM_SRC = b"".join(f.read_bytes() for f in sorted((REMO / "src").glob("*"))) if (REMO / "src").exists() else b""
CODE_V = hashlib.md5(b"".join((Path(__file__).parent / f).read_bytes() for f in ("scenes.py", "icons.py", "visuals.py", "captions.py")) + b"xfade2" + ANIM_SRC).hexdigest()[:8]
XF = 0.3  # beat-to-beat transition seconds
# landscape / portrait pools of ffmpeg xfade styles (cycled with variety so no two neighbours look alike)
XF_KINDS = ["fade", "smoothleft", "circleopen", "slideleft", "smoothup", "radial", "wipeleft", "rectcrop", "slideup", "fade", "vertopen", "diagtl"]
XF_KINDS_V = ["fade", "smoothup", "circleopen", "slideup", "smoothleft", "radial", "wipeup", "rectcrop", "slidedown", "fade", "horzopen", "diagtl"]
SCENE_TX = ["stripes", "iris", "slash", "tiles", "coins"]   # brand-coloured curtains over scene cuts (tools/remotion/src/anim.js)
PRESETS = ["pop", "slide", "rise", "drop", "tilt", "wipe", "flip"]   # entrance styles (see tools/remotion/src/anim.js)
CAMERAS = ["push", "panL", "pull", "panR", "rise", "rock"]
USE_REMOTION = (REMO / "node_modules" / "remotion").exists() and __import__("os").environ.get("VPIPE_ANIM", "remotion") != "kb"


def channel():
    return json.loads(Path("channel/channel.json").read_text())


def load(project: Path, script_file: str):
    s = json.loads((project / script_file).read_text())
    errs = schema.validate(s)
    if errs:
        sys.exit(f"{script_file} invalid:\n - " + "\n - ".join(errs))
    return s


def sentences(text):
    return [p for p in re.split(r"(?<=[.!?…])\s+", text.strip()) if p]


def beat_times(text, words, dur, weights):
    """Beat durations. `weights` = relative share of the narration per beat; each boundary snaps to the nearest sentence end,
    so the picture changes at natural pauses (works for EN and VI even if sentence counts differ)."""
    k = len(weights)
    sents = sentences(text)
    tot_w = sum(weights)
    if k == 1:
        return [dur]
    if len(sents) < k:
        return [dur * w / tot_w for w in weights]
    sw = [len(x.split()) for x in sents]
    wc, tw = sum(sw), len(words)
    if tot_w == len(sents):                    # exact mode: weights are sentence counts per beat
        j, ends = 0, []
        for w in weights[:-1]:
            j += w
            idx = min(max(round(sum(sw[:j]) / wc * tw) - 1, 0), tw - 1)
            ends.append(max(words[idx][2] + 0.12, (ends[-1] if ends else 0) + 1.2))
        ends.append(dur)
        starts = [0.0] + ends[:-1]
        return [max(e - s_, 0.8) for s_, e in zip(starts, ends)]
    cumw = [sum(sw[:j + 1]) for j in range(len(sw))]
    tgt, last, ends = 0.0, 0, []
    for i in range(k - 1):
        tgt += weights[i] / tot_w
        cand = range(last, len(sents) - (k - 1 - i))            # index of the last sentence of beat i
        j = min(cand, key=lambda j: abs(cumw[j] / wc - tgt))
        last = j + 1
        idx = min(max(round(cumw[j] / wc * tw) - 1, 0), tw - 1)
        ends.append(max(words[idx][2] + 0.12, (ends[-1] if ends else 0) + 1.2))
    ends.append(dur)
    starts = [0.0] + ends[:-1]
    return [max(e - s_, 0.8) for s_, e in zip(starts, ends)]


def kb(i, frames, size, hook=False):
    W, H = size
    if hook:  # punch-in: fast zoom so the first seconds feel kinetic
        z = ["zoompan=z='min(zoom+0.0016,1.14)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"] * 2
    else:
        z = ["zoompan=z='min(zoom+0.00012,1.035)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'",
         "zoompan=z='if(eq(on,1),1.035,max(zoom-0.00012,1.0))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"]
    z = z[i % 2]
    return f"scale={W * 2}:-1,{z}:d={frames}:s={W}x{H}:fps={FPS},setsar=1"


DOWN_ART = {"debt_big", "door_out", "down_chart", "bonus_cut", "exit", "threat", "late_fee", "bank_loan", "caution"}
UP_ART = {"trophy", "shield", "deal", "bag_big", "streaming"}


def sfx_for_beat(v, ts, gi):
    """Sound design that follows what the beat animation does (see tools/remotion/src/anim.js): count-up ticks, coin hits, pins, stagger pops..."""
    ev, lay, art, big = [], v.get("layout"), v.get("art"), str(v.get("big", ""))
    has_num = any(ch.isdigit() for ch in big)
    if has_num and lay in ("illus", "stat", "grid"):
        if "$" in big:
            ev.append((ts + 0.08, "coin"))
        ev += [(ts + 0.05 + i * 0.085, "tick", 1500 + 70 * i) for i in range(11)]
    if art in DOWN_ART:
        ev.append((ts + 0.12, "down"))
    elif art in UP_ART or (art == "coinstack" and v.get("variant") == "up"):
        ev.append((ts + 0.12, "up"))
    if lay == "map":
        ev += [(ts + 0.9 + 0.3 * j, "pin") for j in range(len(v.get("pins", [])))]
    if lay == "line":
        ev += [(ts + 0.3 + i * 0.19, "tick", 900 + 170 * i) for i in range(9)]
    if lay == "bars":
        ev.append((ts + 0.1, "swell"))
    n = {"flow": len(v.get("nodes", [])) * 2 - 1, "list": len(v.get("items", [])), "timeline": len(v.get("events", [])), "versus": 3}.get(lay, 0)
    if n > 1:
        st = min(max(0.95 / n, 0.05), 0.17)
        ev += [(ts + i * st, "pop", gi + i) for i in range(n)]
    return ev



def _conform_clip(v, project, out, size, dur):
    """Loop/trim the source to `dur`, fit it inside the frame over a blurred copy of itself, 30 fps, no audio. Cached by content hash."""
    src = Path(v["path"]) if Path(v["path"]).is_absolute() else project / v["path"]
    key = hashlib.md5((str(src.stat().st_mtime_ns) + f"{src.stat().st_size}{size}{dur:.3f}{v.get('start', 0)}{v.get('label', '')}top").encode()).hexdigest()
    kf = out.with_suffix(".ck")
    if out.exists() and kf.exists() and kf.read_text() == key:
        return out
    W, H = size
    extra, lab = [], ""
    if v.get("label"):   # caption pill (Pillow) overlaid near the bottom
        from PIL import Image, ImageDraw
        from .visuals import font
        f = font(int(H * 0.06), True)
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        tw = d.textlength(v["label"], font=f); x0, y0 = (W - tw) / 2 - 40, int(H * (0.08 if H > W else 0.06))
        d.rounded_rectangle((x0, y0, x0 + tw + 80, y0 + f.size + 36), 28, fill=(255, 255, 255, 235), outline=(29, 43, 83, 255), width=5)
        d.text((x0 + 40, y0 + 14), v["label"], font=f, fill=(29, 43, 83, 255))
        png = out.with_suffix(".lab.png"); im.save(png)
        extra, lab = ["-i", str(png)], ";[v0][1:v]overlay=0:0[v]"
    fc = (f"[0:v]split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=24:4,eq=brightness=0.05[bg];"
          f"[b]scale={W}:{H}:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,fps={FPS},format=yuv420p,setsar=1[v{'0' if lab else ''}]" + lab)
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", "-1", "-ss", str(v.get("start", 0)), "-i", str(src), *extra, "-filter_complex", fc,
                        "-map", "[v]", "-t", f"{dur:.3f}", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", str(out)], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"clip conform failed:\n{r.stderr[-1200:]}")
    kf.write_text(key)
    return out

def build(project: Path, script_file="script.json", lang="en", subs=True):
    s = load(project, script_file)
    ch = channel()
    stem = Path(script_file).stem
    size = (1080, 1920) if s.get("format") == "9:16" else (1920, 1080)
    aspect = "9x16" if size[1] > size[0] else "16x9"
    theme = s.get("theme") or ch.get("theme", {})
    voice = (s.get("voices") or ch.get("voices", {})).get(lang) or sys.exit(f"no voice configured for '{lang}'")
    if lang == "vi" and not (s.get("voices") or {}).get("vi"):  # auto-pick by content style: prefers Thanh Binh (story) / Hai Dang (casual)
        st = s.get("voice_style") or ("casual" if s.get("format") == "9:16" else "story")
        by = ch.get("voices", {}).get("vi", {}).get("by_style", {})
        if st in by: voice = {**voice, "voice": by[st]}
        print(f"[voice] vi style={st} -> {voice.get('voice')}")
    voice = {**voice, **{k: ch.get("voices", {}).get(lang, {})[k] for k in ("allowed", "blacklist") if k in ch.get("voices", {}).get(lang, {})}}  # channel allow/blacklist always applies
    work = project / "build" / f"{stem}_{lang}"
    work.mkdir(parents=True, exist_ok=True)

    plans, html_jobs, remo_jobs = [], [], []
    for sc in s["scenes"]:
        sid = sc["id"]
        text = sc["narration_vi"] if lang == "vi" else sc["narration"]
        beats = []
        for b in (sc.get("beats") or [{"visual": sc["visual"]}]):
            vis = dict(b["visual"])
            ov = vis.pop("vi", {})
            if lang == "vi":
                vis.update(ov)
            beats.append({"n": b.get("n"), "v": vis})
        sub = sc.get("narration_vi") if (lang == "en" and subs and s.get("bilingual_subs", False) and "vi" in s.get("languages", [])) else None
        key = hashlib.md5(json.dumps([CODE_V, text, beats, sub, voice, theme, size, lang, bool(sc.get("hook"))], sort_keys=True, ensure_ascii=False).encode()).hexdigest()
        plans.append(dict(sid=sid, text=text, beats=beats, sub=sub, key=key, hook=bool(sc.get("hook"))))

    # 1) TTS + beat timing (cached per scene)
    for p in plans:
        meta = work / f"{p['sid']}.json"
        out = work / f"{p['sid']}.mp4"
        if meta.exists() and out.exists() and json.loads(meta.read_text()).get("key") == p["key"]:
            p["cached"] = True
            m_ = json.loads(meta.read_text())
            p["dur"], p["bdur"] = m_["dur"], m_.get("beats") or [m_["dur"]]
            continue
        tkey = hashlib.md5(json.dumps([p["text"], voice, lang, bool(__import__("os").environ.get(f"VPIPE_TTS_{lang.upper()}") or __import__("os").environ.get("VPIPE_TTS"))], ensure_ascii=False).encode()).hexdigest()
        tmeta = work / f"{p['sid']}.tts.json"
        cached_a = next((a for a in (work / f"{p['sid']}.wav", work / f"{p['sid']}.mp3") if a.exists()), None)
        if cached_a and tmeta.exists() and json.loads(tmeta.read_text())["key"] == tkey:
            print(f"[{stem}.{lang}:{p['sid']}] tts cached")
            audio, words = cached_a, [tuple(w) for w in json.loads(tmeta.read_text())["words"]]
        else:
            print(f"[{stem}.{lang}:{p['sid']}] tts")
            audio, words = tts.synth(p["text"], work / p["sid"], voice, lang)
            tmeta.write_text(json.dumps({"key": tkey, "words": words}))
        p["audio"], p["words"], p["adur"] = audio, words, tts.duration(audio)
        p["dur"] = p["adur"] + PAD
        ws = [b["n"] or 1 for b in p["beats"]]
        p["bdur"] = beat_times(p["text"], words, p["dur"], ws)

    # 2) visuals (Pillow now; HTML collected -> Remotion animated clips, or one Playwright launch for stills)
    gcount = [0]
    for si, p in enumerate(plans):
        if p.get("cached"):
            gcount[0] += len(p["beats"])
            continue
        p["pngs"] = []
        for k, b in enumerate(p["beats"]):
            g = gcount[0]; gcount[0] += 1
            png = work / f"{p['sid']}_b{k}.png"
            if b["v"].get("type") == "clip":   # pre-rendered video (e.g. tools/c3d.py 3D style) conformed to the frame
                p["pngs"].append(_conform_clip(b["v"], project, work / f"{p['sid']}_b{k}.mp4", size,
                                               p["bdur"][k] + ((0.12 if p["hook"] else XF) if k < len(p["beats"]) - 1 else 0)))
                continue
            h = visuals.prepare(b["v"], theme, png, project, size)
            if h is not None and USE_REMOTION:
                hp = work / f"{p['sid']}_b{k}.html"
                old_h = hp.read_text() if hp.exists() else ""
                hp.write_text(h)
                nb_ = len(p["beats"])
                frames = max(int(round((p["bdur"][k] + ((0.12 if p['hook'] else XF) if k < nb_ - 1 else 0)) * FPS)), 2)
                job = dict(html=str(hp.resolve()), out=str((work / f"{p['sid']}_b{k}.mp4").resolve()), frames=frames, width=size[0], height=size[1], fps=FPS,
                           preset=(["pop", "drop", "tilt"][g % 3] if p["hook"] else PRESETS[g % len(PRESETS)]), camera=CAMERAS[(g + g // 6) % len(CAMERAS)],
                           seed=g, hook=p["hook"], exit=(k == nb_ - 1), delay=(0.0 if p["hook"] else (0.24 if si > 0 else 0.05) if k == 0 else 0.12),
                           tin=(SCENE_TX[(si - 1) * 3 % len(SCENE_TX)] if (k == 0 and si > 0) else ""),
                           tout=(SCENE_TX[si * 3 % len(SCENE_TX)] if (k == nb_ - 1 and si < len(plans) - 1) else ""))
                p.setdefault("delays", {})[k] = job["delay"]
                jk = hashlib.md5((h + json.dumps({a: b for a, b in job.items() if a not in ("html", "out")}, sort_keys=True) + CODE_V).encode()).hexdigest()
                kf = work / f"{p['sid']}_b{k}.rk"
                strip = lambda x: re.sub(r"<style>.*?</style>", "", x, flags=re.S)
                adopt = bool(__import__("os").environ.get("VPIPE_ADOPT")) and kf.exists() and Path(job["out"]).exists() and old_h and strip(old_h) == strip(h) and 'class="cv ' not in h
                if adopt:
                    kf.write_text(jk)   # CSS-only change that does not touch this beat: keep the rendered clip
                if not (kf.exists() and kf.read_text() == jk and Path(job["out"]).exists()):
                    remo_jobs.append((job, kf, jk))
                p["pngs"].append(Path(job["out"]))
                continue
            if h is not None:
                (work / f"{p['sid']}_b{k}.html").write_text(h)
                html_jobs.append({"in": str(work / f"{p['sid']}_b{k}.html"), "out": str(png)})
            p["pngs"].append(png)
    if remo_jobs:
        man = work / "remotion_jobs.json"
        man.write_text(json.dumps([j for j, _, _ in remo_jobs]))
        print(f"[remotion] rendering {len(remo_jobs)} animated beat clips ({sum(j['frames'] for j, _, _ in remo_jobs)} frames)")
        subprocess.run(["node", str(REMO / "render.mjs"), str(man.resolve())], cwd=REMO, check=True)
        for j, kf, jk in remo_jobs:
            kf.write_text(jk)
    if html_jobs:
        man = work / "html_jobs.json"
        man.write_text(json.dumps(html_jobs))
        subprocess.run(["node", str(Path(__file__).with_name("html2png.js")), str(man), str(size[0]), str(size[1])], check=True)

    # 3) one ffmpeg per scene: beats (Ken Burns) -> concat -> captions, + padded audio
    clips, total = [], 0.0
    for p in plans:
        out = work / f"{p['sid']}.mp4"
        total += p["dur"]
        clips.append(out)
        if p.get("cached"):
            print(f"[{stem}.{lang}:{p['sid']}] cached")
            continue
        (work / f"{p['sid']}.ass").write_text(captions.build_ass(p["words"], theme.get("accent", "#D1495B"), size, p["sub"], p["adur"], ink=theme.get("ink", "#1B2A41"), halo=theme.get("bg1", "#FBF4E4"), sub_color=theme.get("muted", "#5C6B80")))
        inputs, chains = [], []
        n = len(p["pngs"])
        for k, (png, d) in enumerate(zip(p["pngs"], p["bdur"])):
            inputs += ["-i", png.name]
            xf = 0.12 if p["hook"] else XF
            dd = d + (xf if k < n - 1 else 0)  # extend by the overlap so total length is unchanged
            if png.suffix == ".mp4":   # Remotion-animated clip (already includes the xfade overlap)
                chains.append(f"[{k}:v]fps={FPS},format=yuv420p,setsar=1[v{k}]")
            else:
                chains.append(f"[{k}:v]{kb(k, max(int(round(dd * FPS)), 2), size, p["hook"])},format=yuv420p,setsar=1[v{k}]")
        if n == 1:
            vc = "[v0]null[vx]"
        else:
            parts, cur, acc = [], "v0", 0.0
            for k in range(1, n):
                acc += p["bdur"][k - 1]
                pool = XF_KINDS_V if size[1] > size[0] else XF_KINDS
                kind = "slideleft" if p["hook"] else pool[(k * 5 + int(p["sid"][1:3] or 0) * 7 + len(p["sid"])) % len(pool)]
                parts.append(f"[{cur}][v{k}]xfade=transition={kind}:duration={0.12 if p["hook"] else XF}:offset={acc - 0.0:.3f}[x{k}]")
                cur = f"x{k}"
            vc = ";".join(parts) + f";[{cur}]null[vx]"
        fc = ";".join(chains) + ";" + vc + f";[vx]ass={p['sid']}.ass,format=yuv420p[v];[{n}:a]apad=pad_dur={PAD},aresample=48000[a]"
        r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-i", p["audio"].name, "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
                            "-t", f"{p['dur']:.3f}", "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "192k", out.name],
                           cwd=work, capture_output=True, text=True)
        if r.returncode:
            sys.exit(f"[{p['sid']}] ffmpeg failed:\n{r.stderr[-1800:]}")
        (work / f"{p['sid']}.json").write_text(json.dumps({"key": p["key"], "dur": p["dur"], "beats": [round(x, 2) for x in p["bdur"]]}))
    (work / "concat.txt").write_text("".join(f"file '{c.name}'\n" for c in clips))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "joined.mp4"], cwd=work, check=True)
    (project / "out").mkdir(exist_ok=True)
    final = project / "out" / f"{'long' if stem == 'script' else stem}_{lang}_{aspect}.mp4"
    music = s.get("music") or ""
    if music in ("auto", "story", "upbeat") or (not music and s.get("audio", True)):
        from . import audiofx
        style = music if music in ("story", "upbeat") else ("upbeat" if s.get("voice_style") == "casual" else "story")
        bed = audiofx.ROOT / f"bed_{style}.wav"
        if not bed.exists():
            audiofx.gen_bed(style)
        ev, tcur, gi = [], 0.0, 0
        for si, p in enumerate(plans):
            ev.append((tcur, "hit") if p["hook"] else (tcur, "scenecut", si) if si else (tcur, "scene"))
            acc = 0.0
            for k, (b, d) in enumerate(zip(p["beats"], p["bdur"])):
                t0 = tcur + acc
                if k > 0:
                    ev.append((t0, "hit") if p["hook"] else (t0, "beat", gi))
                ev += sfx_for_beat(b["v"], t0 + (0.0 if p["hook"] else (0.24 if si > 0 else 0.05) if k == 0 else 0.12), gi)
                acc += d
                gi += 1
            tcur += p["dur"]
        sfx = audiofx.sfx_track(ev, total, work / "sfx.wav")
        audiofx.mix_final(work / "joined.mp4", bed, sfx, final)
        print(f"[audio] bed={style} sfx_events={len(ev)}")
    elif music and (project / music).exists():
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(work / "joined.mp4"), "-stream_loop", "-1", "-i", str(project / music),
                        "-filter_complex", "[1:a]volume=0.10[m];[0:a][m]amix=inputs=2:duration=first:dropout_transition=3[a]",
                        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(final)], check=True)
    else:
        shutil.copy(work / "joined.mp4", final)
    nb = sum(len(p["beats"]) for p in plans)
    longest = max(max(json.loads((work / f"{p['sid']}.json").read_text()).get("beats", [p["dur"]])) for p in plans)
    print(f"done: {final}  ({total:.1f}s, {s['_words']} words, {len(plans)} scenes, {nb} beats, longest beat {longest:.1f}s)")
    return final
