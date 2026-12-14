"""script json -> MP4. One call = one (script, language) variant.
Variants: long.en (EN voice + VI subtitles), long.vi (VI voice, VI captions, visual.vi overrides), same for short (9:16)."""
import json, subprocess, sys, shutil
from pathlib import Path
from . import tts, visuals, captions, schema

PAD, FPS = 0.45, 30


def channel():
    return json.loads(Path("channel/channel.json").read_text())


def load(project: Path, script_file: str):
    s = json.loads((project / script_file).read_text())
    errs = schema.validate(s)
    if errs:
        sys.exit(f"{script_file} invalid:\n - " + "\n - ".join(errs))
    return s


def ken_burns(i, dur, size):
    W, H = size
    frames = int(dur * FPS) + 1
    z = ["zoompan=z='min(zoom+0.0002,1.06)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'",
         "zoompan=z='if(eq(on,1),1.06,max(zoom-0.0002,1.0))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"][i % 2]
    return f"scale={W * 2}:-1,{z}:d={frames}:s={W}x{H}:fps={FPS}"


def build(project: Path, script_file="script.json", lang="en", subs=True):
    s = load(project, script_file)
    ch = channel()
    stem = Path(script_file).stem
    size = (1080, 1920) if s.get("format") == "9:16" else (1920, 1080)
    aspect = "9x16" if size[1] > size[0] else "16x9"
    theme = s.get("theme") or ch.get("theme", {})
    voice = (s.get("voices") or ch.get("voices", {})).get(lang) or sys.exit(f"no voice configured for '{lang}'")
    work = project / "build" / f"{stem}_{lang}"
    work.mkdir(parents=True, exist_ok=True)
    clips, total = [], 0.0
    for i, sc in enumerate(s["scenes"]):
        sid = sc["id"]
        text = sc["narration_vi"] if lang == "vi" else sc["narration"]
        vis = dict(sc["visual"])
        ov = vis.pop("vi", {})
        if lang == "vi":
            vis.update(ov)
        sub = sc.get("narration_vi") if (lang == "en" and subs and "vi" in s.get("languages", [])) else None
        key = json.dumps([text, vis, sub, voice, theme, size, lang, (project / vis["path"]).stat().st_mtime if vis.get("path") and (project / vis["path"]).exists() else 0], sort_keys=True)
        meta, out = work / f"{sid}.json", work / f"{sid}.mp4"
        if meta.exists() and out.exists() and json.loads(meta.read_text())["key"] == key:
            total += json.loads(meta.read_text())["dur"]
            clips.append(out)
            print(f"[{stem}.{lang}:{sid}] cached")
            continue
        print(f"[{stem}.{lang}:{sid}] tts+render")
        audio, words = tts.synth(text, work / sid, voice, lang)
        adur = tts.duration(audio)
        dur = adur + PAD
        png = work / f"{sid}.png"
        visuals.render_visual(vis, theme, png, project, size)
        (work / f"{sid}.ass").write_text(captions.build_ass(words, theme.get("accent", "#ffb703"), size, sub, adur))
        vf = f"{ken_burns(i, dur, size)},ass={sid}.ass"
        r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", png.name, "-i", audio.name,
                            "-filter_complex", f"[0:v]{vf},format=yuv420p[v];[1:a]apad=pad_dur={PAD},aresample=48000[a]",
                            "-map", "[v]", "-map", "[a]", "-t", f"{dur:.3f}", "-r", str(FPS), "-c:v", "libx264",
                            "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "192k", out.name],
                           cwd=work, capture_output=True, text=True)
        if r.returncode:
            sys.exit(f"[{sid}] ffmpeg failed:\n{r.stderr[-1500:]}")
        meta.write_text(json.dumps({"key": key, "dur": dur}))
        total += dur
        clips.append(out)
    (work / "concat.txt").write_text("".join(f"file '{c.name}'\n" for c in clips))
    joined = work / "joined.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "joined.mp4"],
                   cwd=work, check=True)
    (project / "out").mkdir(exist_ok=True)
    final = project / "out" / f"{'long' if stem == 'script' else stem}_{lang}_{aspect}.mp4"
    music = s.get("music") or ""
    if music and (project / music).exists():
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(joined), "-stream_loop", "-1", "-i", str(project / music),
                        "-filter_complex", "[1:a]volume=0.10[m];[0:a][m]amix=inputs=2:duration=first:dropout_transition=3[a]",
                        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(final)], check=True)
    else:
        shutil.copy(joined, final)
    print(f"done: {final}  ({total:.1f}s, {s['_words']} words, {len(s['scenes'])} scenes)")
    return final
