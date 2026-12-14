"""Orchestrates: tts -> visuals -> per-scene clip (Ken Burns + captions) -> concat -> mix music -> final.mp4"""
import json, subprocess, sys, shutil
from pathlib import Path
from . import tts, visuals, captions, schema

PAD = 0.45   # seconds of air after each scene's narration
FPS = 30


def sh(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"ffmpeg failed:\n{' '.join(map(str, cmd))}\n{r.stderr[-1500:]}")


def load(project: Path):
    s = json.loads((project / "script.json").read_text())
    errs = schema.validate(s)
    if errs:
        sys.exit("script.json invalid:\n - " + "\n - ".join(errs))
    return s


def ken_burns(i, dur):
    frames = int(dur * FPS) + 1
    z = ["zoompan=z='min(zoom+0.0004,1.12)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'",
         "zoompan=z='if(eq(on,1),1.12,max(zoom-0.0004,1.0))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"][i % 2]
    return f"scale=3840:-1,{z}:d={frames}:s=1920x1080:fps={FPS}"


def build(project: Path, only_scene=None, no_tts=False):
    s = load(project)
    work = project / "build"
    work.mkdir(exist_ok=True)
    theme = s.get("theme") or json.loads(Path("channel/channel.json").read_text()).get("theme", {})
    voice = s.get("voice") or json.loads(Path("channel/channel.json").read_text()).get("voice", {})
    clips = []
    for i, sc in enumerate(s["scenes"]):
        sid = sc["id"]
        meta = work / f"{sid}.json"
        key = json.dumps([sc, voice, theme], sort_keys=True)
        if meta.exists() and json.loads(meta.read_text()).get("key") == key and (work / f"{sid}.mp4").exists():
            clips.append(work / f"{sid}.mp4")
            print(f"[{sid}] cached")
            continue
        print(f"[{sid}] tts+render")
        audio, words = tts.synth(sc["narration"], work / sid, voice)
        dur = tts.duration(audio) + PAD
        png = work / f"{sid}.png"
        visuals.render_visual(sc["visual"], theme, png, project)
        ass = work / f"{sid}.ass"
        ass.write_text(captions.build_ass(words, 0.0, theme.get("accent", "#ffb703")))
        vf = f"{ken_burns(i, dur)},ass={ass.name}" if not s.get("no_captions") else ken_burns(i, dur)
        out = work / f"{sid}.mp4"
        # run with cwd=work so ass filter paths stay simple
        r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", png.name, "-i", audio.name,
                            "-filter_complex", f"[0:v]{vf},format=yuv420p[v];[1:a]apad=pad_dur={PAD},aresample=48000[a]",
                            "-map", "[v]", "-map", "[a]", "-t", f"{dur:.3f}", "-r", str(FPS), "-c:v", "libx264",
                            "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "192k", out.name],
                           cwd=work, capture_output=True, text=True)
        if r.returncode:
            sys.exit(f"[{sid}] ffmpeg failed:\n{r.stderr[-1500:]}")
        meta.write_text(json.dumps({"key": key, "dur": dur, "words": words}))
        clips.append(out)
    lst = work / "concat.txt"
    lst.write_text("".join(f"file '{c.name}'\n" for c in clips))
    joined = work / "joined.mp4"
    sh(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(joined)])
    final = project / "final.mp4"
    music = s.get("music") or ""
    if music and (project / music).exists():
        sh(["ffmpeg", "-y", "-loglevel", "error", "-i", str(joined), "-stream_loop", "-1", "-i", str(project / music),
            "-filter_complex", "[1:a]volume=0.10[m];[0:a][m]amix=inputs=2:duration=first:dropout_transition=3[a]",
            "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(final)])
    else:
        shutil.copy(joined, final)
    # chapters + description with sources
    total = sum(json.loads((work / f"{sc['id']}.json").read_text())["dur"] for sc in s["scenes"])
    print(f"done: {final}  ({total:.1f}s, {s['_words']} words)")
    return final
