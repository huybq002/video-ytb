"""python -m tools.vpipe <cmd> projects/<slug>
 cmds: validate | build | thumb | package"""
import argparse, json, sys
from pathlib import Path
from . import schema, render, thumbnail


def main():
    ap = argparse.ArgumentParser(prog="vpipe")
    ap.add_argument("cmd", choices=["validate", "build", "thumb", "package"])
    ap.add_argument("project")
    a = ap.parse_args()
    p = Path(a.project)
    s = json.loads((p / "script.json").read_text())
    if a.cmd == "validate":
        errs = schema.validate(s)
        print("OK" if not errs else "\n".join(errs))
        sys.exit(1 if errs else 0)
    if a.cmd == "build":
        render.build(p)
    theme = s.get("theme") or json.loads(Path("channel/channel.json").read_text()).get("theme", {})
    if a.cmd in ("thumb", "package"):
        t = s.get("thumbnail", {})
        for v in ("a", "b"):
            thumbnail.make(p, theme, t.get(f"text_{v}", t.get("text", s["title"])), t.get("image"), p / f"thumb_{v}.jpg", v)
        print("thumbs written")
    if a.cmd == "package":
        src = "\n".join(f"- {u}" for u in s.get("sources", []))
        cred = "\n".join(f"- {sc['visual']['credit']}" for sc in s["scenes"] if sc["visual"].get("credit"))
        (p / "upload.md").write_text(
            f"# {s['title']}\n\n## Description\n{s.get('description', '')}\n\nSources:\n{src}\n\nImage credits:\n{cred}\n\n"
            f"## Tags\n{', '.join(s.get('tags', []))}\n\n## Disclosure\nAltered/synthetic content: set YES in YouTube Studio if realistic AI visuals/voice are used.\n")
        print("upload.md written")


if __name__ == "__main__":
    main()
