"""Scene visual -> 1920x1080 PNG. Pure Pillow so it runs anywhere; 'html' uses Playwright (node) for rich motion-graphic frames."""
import subprocess, textwrap, shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1920, 1080
FONTS = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
         "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
         "/System/Library/Fonts/Helvetica.ttc", "C:/Windows/Fonts/arialbd.ttf"]
FONTS_REG = [f.replace("-Bold", "").replace("Sans-Bold", "Sans") for f in FONTS]


def font(size, bold=True):
    for p in (FONTS if bold else FONTS_REG):
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def bg(theme):
    c1, c2 = hex2rgb(theme.get("bg1", "#0b1020")), hex2rgb(theme.get("bg2", "#1b2a4a"))
    img = Image.new("RGB", (W, H))
    px = img.load()
    for y in range(H):
        t = y / H
        row = tuple(int(c1[i] * (1 - t) + c2[i] * t) for i in range(3))
        for x in range(0, W):
            px[x, y] = row
    return img


def wrap(draw, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def centered(draw, text, f, y, fill, maxw=1560, gap=14):
    for ln in wrap(draw, text, f, maxw):
        w = draw.textlength(ln, font=f)
        draw.text(((W - w) / 2, y), ln, font=f, fill=fill)
        y += f.size + gap
    return y


def accent_bar(d, acc):
    d.rectangle([0, 0, 18, H], fill=acc)


def render_visual(v: dict, theme: dict, out: Path, base: Path):
    acc = hex2rgb(theme.get("accent", "#ffb703"))
    t = v["type"]
    if t == "image":
        src = (base / v["path"]) if not Path(v["path"]).is_absolute() else Path(v["path"])
        im = Image.open(src).convert("RGB")
        r = max(W / im.width, H / im.height)
        im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
        l, tp = (im.width - W) // 2, (im.height - H) // 2
        im = im.crop((l, tp, l + W, tp + H))
        if v.get("caption"):
            d = ImageDraw.Draw(im, "RGBA")
            d.rectangle([0, H - 150, W, H], fill=(0, 0, 0, 150))
            centered(d, v["caption"], font(46), H - 125, (255, 255, 255), gap=8)
        im.save(out)
        return
    if t == "html":
        html = v.get("html")
        if not html:
            html = (base / v["path"]).read_text()
        tmp = out.with_suffix(".html")
        tmp.write_text(html)
        js = Path(__file__).with_name("html2png.js")
        subprocess.run(["node", str(js), str(tmp), str(out)], check=True)
        return
    img = bg(theme)
    d = ImageDraw.Draw(img)
    accent_bar(d, acc)
    white, soft = (255, 255, 255), (190, 200, 220)
    if t == "title":
        y = centered(d, v["text"], font(112), 330, white)
        if v.get("subtext"):
            centered(d, v["subtext"], font(52, False), y + 30, acc)
    elif t == "card":
        y = 150
        d.text((140, y), v["text"], font=font(84), fill=white)
        y += 150
        d.rectangle([140, y, 440, y + 8], fill=acc)
        y += 60
        for b in v.get("bullets", []):
            for i, ln in enumerate(wrap(d, b, font(58, False), 1500)):
                d.text((200 if i == 0 else 200, y), ("• " if i == 0 else "  ") + ln, font=font(58, False), fill=soft)
                y += 76
            y += 22
    elif t == "stat":
        f = font(260)
        w = d.textlength(v["value"], font=f)
        d.text(((W - w) / 2, 270), v["value"], font=f, fill=acc)
        centered(d, v["text"], font(64), 640, white, maxw=1400)
        if v.get("subtext"):
            centered(d, v["subtext"], font(40, False), 860, soft)
    elif t == "quote":
        d.text((200, 150), "\u201C", font=font(300), fill=acc)
        y = centered(d, v["text"], font(74), 360, white, maxw=1450)
        if v.get("subtext"):
            centered(d, "— " + v["subtext"], font(48, False), y + 30, acc)
    elif t == "compare":
        cols = [v["left"], v["right"]]
        for i, c in enumerate(cols):
            x0 = 140 + i * 880
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(ov).rounded_rectangle([x0, 180, x0 + 780, 900], 28, fill=(255, 255, 255, 22), outline=acc + (255,), width=4)
            img = Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
            d = ImageDraw.Draw(img)
            d.text((x0 + 50, 220), c["title"], font=font(66), fill=acc)
            y = 340
            for b in c.get("points", []):
                for ln in wrap(d, b, font(46, False), 680):
                    d.text((x0 + 50, y), ln, font=font(46, False), fill=white)
                    y += 62
                y += 20
    if v.get("source_label"):
        d.text((120, H - 210), "Source: " + v["source_label"], font=font(30, False), fill=(130, 145, 175))
    img.save(out)
