"""python -m tools.vpipe <cmd> projects/<slug>
 cmds: validate | build | thumb | package | publish   (publish = YouTube title/description/tags/chapters/SRT in EN+VI, needs metadata.json)"""
import argparse, json, sys
from pathlib import Path
from . import schema, render, thumbnail


def main():
    ap = argparse.ArgumentParser(prog="vpipe")
    ap.add_argument("cmd", choices=["validate", "build", "thumb", "package", "publish"])
    ap.add_argument("project")
    ap.add_argument("--script", default="script.json")
    ap.add_argument("--lang", default="en")
    ap.add_argument("--no-subs", action="store_true")
    a = ap.parse_args()
    p = Path(a.project)
    if a.cmd == "publish":
        from . import metadata
        sys.exit(1 if metadata.publish(p) else 0)
    s = json.loads((p / a.script).read_text())
    if a.cmd == "validate":
        errs = schema.validate(s)
        print("OK" if not errs else "\n".join(errs))
        sys.exit(1 if errs else 0)
    if a.cmd == "build":
        render.build(p, a.script, a.lang, not a.no_subs)
    theme = s.get("theme") or json.loads(Path("channel/channel.json").read_text()).get("theme", {})
    short = s.get("format") == "9:16"
    if a.cmd in ("thumb", "package") and not short:
        t = s.get("thumbnail", {})
        for v in ("a", "b"):
            thumbnail.make(p, theme, t.get(f"text_{v}", t.get("text", s["title"])), t.get("image"), p / f"thumb_{v}.jpg", v, t.get("label"), t.get(f"sub_{v}"), t.get(f"icon_{v}"), badge_icon=t.get(f"badge_{v}"))
        print("thumbs written")
    if a.cmd == "package":
        src = "\n".join(f"- {u}" for u in s.get("sources", []))
        vis = [v for sc in s["scenes"] for v in ([sc["visual"]] if "visual" in sc else [b["visual"] for b in sc.get("beats", [])])]
        cred = "\n".join(sorted({f"- {v['credit']}" for v in vis if v.get("credit")})) or "- (none: no third-party images used)"
        funnel = ""
        if short:
            funnel = (f"\n## Funnel (do this in Studio)\n- Upload the Short, then set **Related video** = the long video `{s['funnel']['long_slug']}` (Shorts -> long link).\n"
                      f"- Pinned comment: {s['funnel'].get('pinned_comment', 'Full story with sources: <long video URL>')}\n"
                      "- Publish the Short 24-48h AFTER the long video (so the link target exists and has data).\n")
        (p / f"upload_{Path(a.script).stem}.md").write_text(
            f"# {s['title']}\n(VI) {s.get('title_vi', '')}\n\n## Description (EN)\n{s.get('description', '')}\n\n## Description (VI)\n{s.get('description_vi', '')}\n\n"
            f"Sources:\n{src}\n\nImage credits:\n{cred}\n\n## Tags\n{', '.join(s.get('tags', []))}\n{funnel}\n"
            "## Disclosure\nVoice is synthetic (AI TTS). In Studio, answer the 'altered or synthetic content' question honestly: realistic-looking AI footage of real events/people = YES. This video uses only graphics/charts + licensed archive images.\n"
            "## Opinion flag\nThesis/analysis is the channel's interpretation; facts are sourced in research.md.\n")
        print("upload md written")
        if (p / "metadata.json").exists():
            from . import metadata
            metadata.publish(p)


if __name__ == "__main__":
    main()
