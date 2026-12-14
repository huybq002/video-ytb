"""Thumbnail 1280x720: big 2-4 word hook + optional image. Always make 2 variants for A/B."""
import json
from pathlib import Path
from PIL import Image, ImageDraw
from .visuals import font, hex2rgb, wrap


def make(project: Path, theme: dict, text: str, image: str | None, out: Path, variant="a", label=None, sub=None):
    W, H = 1280, 720
    c1, c2 = hex2rgb(theme.get("bg1", "#0b1020")), hex2rgb(theme.get("bg2", "#1b2a4a"))
    img = Image.new("RGB", (W, H), c1)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(c1[i] * (1 - t) + c2[i] * t) for i in range(3)))
    if image and (project / image).exists():
        im = Image.open(project / image).convert("RGB")
        r = max(W / im.width, H / im.height)
        im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1))
        im = im.crop((0, 0, W, H))
        img = Image.blend(im, img, 0.45 if variant == "a" else 0.3)
        d = ImageDraw.Draw(img)
    f = font(200 if len(text) < 14 else 150)
    acc = hex2rgb(theme.get("accent", "#ffb703"))
    lines = wrap(d, text.upper(), f, 1100)
    total = len(lines) * (f.size + 10)
    y = (H - total) // 2 - 10
    for ln in lines:
        for dx, dy in [(-6, 0), (6, 0), (0, -6), (0, 6), (7, 7)]:
            d.text((90 + dx, y + dy), ln, font=f, fill=(0, 0, 0))
        d.text((90, y), ln, font=f, fill=acc if variant == "a" else (255, 255, 255))
        y += f.size + 10
    if label:   # top pill, e.g. the subject name
        lf = font(54)
        w = d.textlength(label.upper(), font=lf)
        d.rounded_rectangle([90, 50, 90 + w + 60, 50 + 90], 18, fill=(220, 38, 38))
        d.text((120, 50 + 14), label.upper(), font=lf, fill=(255, 255, 255))
    if sub:     # bottom strip
        d.rectangle([0, H - 120, W, H], fill=(0, 0, 0))
        d.text((90, H - 100), sub, font=font(62, False), fill=(255, 255, 255))
    img.save(out, quality=92)
