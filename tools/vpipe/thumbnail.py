"""Thumbnail 1280x720 (light/cream, illustrated). Rendered via HTML+Playwright. Make 2 variants for A/B."""
import json, subprocess
from pathlib import Path
from .icons import svg
from .scenes import CSS, TONE, GRAD


def make(project: Path, theme: dict, text: str, image, out: Path, variant="a", label=None, sub=None, icon=None, tone="red", badge_icon=None):
    words = text.upper().split()
    hl = " ".join(words[-1:])
    head = " ".join(words[:-1])
    pic = svg(icon or ("store" if variant == "a" else "bag"), TONE["blue" if variant == "a" else "gold"])
    bi = badge_icon or ("closed" if variant == "a" else "down")   # per-video override via thumbnail.badge_a / badge_b ("none" hides it)
    badge = "" if bi == "none" else svg(bi, TONE["red"] if bi not in ("check", "up") else TONE["teal"])
    html = f"""<!doctype html><html><head><meta charset=utf-8><style>{CSS}
.t{{position:absolute;left:5vmin;top:20vmin;font-size:15vmin;font-weight:900;line-height:1.02;max-width:100vmin}} .t span{{color:var(--red)}}
.pill{{position:absolute;left:5vmin;top:4vmin;background:var(--ink);color:#fff;font-size:5vmin;font-weight:800;padding:1vmin 3vmin;border-radius:3vmin}}
.sub{{position:absolute;left:0;right:0;bottom:0;background:var(--ink);color:#fff;font-size:5.4vmin;padding:2vmin 5vmin;text-align:left;max-width:none}}
.pic{{position:absolute;right:3vmin;top:12vmin;width:68vmin;height:68vmin}} .badge{{position:absolute;right:2vmin;top:6vmin;width:30vmin;height:30vmin;transform:rotate(8deg)}}</style></head><body>{GRAD}
{f'<div class=pill>{label.upper()}</div>' if label else ''}<div class=t>{head} <span>{hl}</span></div><div class=pic>{pic}</div><div class=badge>{badge}</div>
{f'<div class=sub>{sub}</div>' if sub else ''}</body></html>"""
    h = out.with_suffix(".html")
    h.write_text(html)
    subprocess.run(["node", str(Path(__file__).with_name("html2png.js")), str(h), str(out.with_suffix(".png")), "1280", "720"], check=True)
    from PIL import Image
    Image.open(out.with_suffix(".png")).convert("RGB").save(out, quality=92)
    out.with_suffix(".png").unlink()
    h.unlink()
