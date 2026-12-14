"""Thumbnail 1280x720: big 2-4 word hook + optional image. Always make 2 variants for A/B."""
import json
from pathlib import Path
from PIL import Image, ImageDraw
from .visuals import font, hex2rgb, wrap


def make(project: Path, theme: dict, text: str, image: str | None, out: Path, variant="a"):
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
    f = font(190 if len(text) < 14 else 140)
    acc = hex2rgb(theme.get("accent", "#ffb703"))
    y = 120
    for ln in wrap(d, text.upper(), f, 1100):
        for dx, dy in [(-5, 0), (5, 0), (0, -5), (0, 5), (6, 6)]:
            d.text((90 + dx, y + dy), ln, font=f, fill=(0, 0, 0))
        d.text((90, y), ln, font=f, fill=acc if variant == "a" else (255, 255, 255))
        y += f.size + 10
    img.save(out, quality=92)
