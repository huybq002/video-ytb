#!/usr/bin/env python3
"""Thin wrapper around petergpt/cpp-3d-styles (MIT): find a 3D style, extract its C++ scene, render a clip for a `clip` beat.
  python tools/c3d.py find "white seamless packshot"      # list matching styles
  python tools/c3d.py extract 506 projects/<slug>/c3d/506  # editable scene copy (adapt the C++ to your metaphor)
  python tools/c3d.py render projects/<slug>/c3d/506 projects/<slug>/clips/teapot.mp4 [--frames N]   # needs clang++ C++20, ffmpeg
Repo location: $C3D_REPO or /home/user/petergpt/cpp-3d-styles (git clone --depth 1 https://github.com/petergpt/cpp-3d-styles).
Rules: 3D renders are ILLUSTRATIONS (metaphors/B-roll). Never depict a real named product/person with an invented 3D lookalike (CLAUDE.md real-imagery rule).
Credit text for script.json: "3D render adapted from cpp-3d-styles #<id> (MIT, petergpt)"."""
import os, subprocess, sys, shutil
from pathlib import Path

REPO = Path(os.environ.get("C3D_REPO", "/home/user/petergpt/cpp-3d-styles"))
SK = REPO / "skills/code-to-video-cpp"


def sh(*a, **k):
    return subprocess.run(list(map(str, a)), check=True, **k)


def main():
    if not SK.exists():
        sys.exit(f"clone first: git clone --depth 1 https://github.com/petergpt/cpp-3d-styles {REPO}")
    cmd, args = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
    if cmd == "find":
        sh("python3", SK / "scripts/styles.py", "find", *args)
    elif cmd == "show":
        sh("python3", SK / "scripts/styles.py", "show", *args)
    elif cmd == "extract":
        sh("python3", SK / "scripts/styles.py", "extract", *args)
    elif cmd == "render":
        d, out = Path(args[0]).resolve(), Path(args[1]).resolve()
        extra = args[2:]
        out.parent.mkdir(parents=True, exist_ok=True)
        sh("./run.sh", "--output", str(out), *extra, cwd=d)
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
