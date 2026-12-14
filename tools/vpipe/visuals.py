"""Scene visual -> PNG at the target size (1920x1080 or 1080x1920). Pure Pillow; 'html' uses Playwright (node)."""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

FONTS = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
         "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
         "/System/Library/Fonts/Helvetica.ttc", "C:/Windows/Fonts/arialbd.ttf"]
FONTS_REG = [f.replace("-Bold", "") for f in FONTS]


def font(size, bold=True):
    for p in (FONTS if bold else FONTS_REG):
        if Path(p).exists():
            return ImageFont.truetype(p, int(size))
    return ImageFont.load_default()


def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def bg(theme, W, H):
    c1, c2 = hex2rgb(theme.get("bg1", "#0b1020")), hex2rgb(theme.get("bg2", "#1b2a4a"))
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(c1[i] * (1 - t) + c2[i] * t) for i in range(3)))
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


def centered(d, W, text, f, y, fill, maxw, gap=14):
    for ln in wrap(d, text, f, maxw):
        d.text(((W - d.textlength(ln, font=f)) / 2, y), ln, font=f, fill=fill)
        y += f.size + gap
    return y


def prepare(v: dict, theme: dict, out: Path, base: Path, size=(1920, 1080)):
    """Returns HTML text if this visual must be screenshotted by Playwright (caller batches), else renders PNG now and returns None."""
    if v["type"] == "scene":
        from .scenes import render_html
        return render_html(v)
    if v["type"] == "html":
        return v.get("html") or (base / v["path"]).read_text()
    render_visual(v, theme, out, base, size)
    return None


def render_visual(v: dict, theme: dict, out: Path, base: Path, size=(1920, 1080)):
    W, H = size
    V = H > W                      # vertical (Shorts)
    acc = hex2rgb(theme.get("accent", "#ffb703"))
    white, soft = hex2rgb(theme.get("ink", "#FFFFFF")), hex2rgb(theme.get("muted", "#BEC8DC"))
    maxw = int(W * (0.84 if V else 0.81))
    t = v["type"]
    if t == "image":
        src = Path(v["path"]) if Path(v["path"]).is_absolute() else base / v["path"]
        im = Image.open(src).convert("RGB")
        r = max(W / im.width, H / im.height)
        im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
        l, tp = (im.width - W) // 2, (im.height - H) // 2
        im = im.crop((l, tp, l + W, tp + H))
        if v.get("caption"):
            d = ImageDraw.Draw(im, "RGBA")
            d.rectangle([0, int(H * .62), W, int(H * .62) + 150], fill=(0, 0, 0, 150))
            centered(d, W, v["caption"], font(46 if not V else 48), int(H * .62) + 25, white, maxw, 8)
        im.save(out)
        return
    if t == "html":
        html = v.get("html") or (base / v["path"]).read_text()
        tmp = out.with_suffix(".html")
        tmp.write_text(html)
        subprocess.run(["node", str(Path(__file__).with_name("html2png.js")), str(tmp), str(out), str(W), str(H)], check=True)
        return
    img = bg(theme, W, H)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 18, H] if not V else [0, 0, W, 14], fill=acc)
    if t == "title":
        y = centered(d, W, v["text"], font(112 if not V else 104), int(H * (.30 if not V else .32)), white, maxw)
        if v.get("subtext"):
            centered(d, W, v["subtext"], font(52 if not V else 56, False), y + 30, acc, maxw)
    elif t == "card":
        x0, y = (140, 150) if not V else (90, 330)
        hf = font(84 if not V else 72)
        for ln in wrap(d, v["text"], hf, W - 2 * x0):
            d.text((x0, y), ln, font=hf, fill=white)
            y += hf.size + 10
        y += 20
        d.rectangle([x0, y, x0 + 300, y + 8], fill=acc)
        y += 60
        bf = font(58 if not V else 54, False)
        for b in v.get("bullets", []):
            for i, ln in enumerate(wrap(d, b, bf, W - 2 * x0 - 80)):
                d.text((x0 + 40, y), ("• " if i == 0 else "  ") + ln, font=bf, fill=soft)
                y += bf.size + 18
            y += 24
    elif t == "stat":
        f = font(260 if not V else 230)
        while d.textlength(v["value"], font=f) > W - 340:
            f = font(f.size - 20)
        d.text(((W - d.textlength(v["value"], font=f)) / 2, int(H * (.25 if not V else .24))), v["value"], font=f, fill=acc)
        y = centered(d, W, v["text"], font(64 if not V else 62), int(H * (.59 if not V else .43)), white, maxw)
        if v.get("subtext"):
            centered(d, W, v["subtext"], font(40, False), y + 30, soft, maxw)
    elif t == "quote":
        d.text((200 if not V else 80, 150 if not V else 300), "\u201C", font=font(300), fill=acc)
        y = centered(d, W, v["text"], font(74 if not V else 66), int(H * (.33 if not V else .30)), white, int(W * .75))
        if v.get("subtext"):
            centered(d, W, "— " + v["subtext"], font(48, False), y + 30, acc, maxw)
    elif t == "compare":
        for i, c in enumerate([v["left"], v["right"]]):
            box = [140 + i * 880, 180, 140 + i * 880 + 780, 700] if not V else [70, 230 + i * 780, W - 70, 230 + i * 780 + 720]
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(ov).rounded_rectangle(box, 28, fill=(255, 255, 255, 22), outline=acc + (255,), width=4)
            img = Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
            d = ImageDraw.Draw(img)
            d.text((box[0] + 50, box[1] + 40), c["title"], font=font(66 if not V else 60), fill=acc)
            y = box[1] + 150
            pf = font(46 if not V else 44, False)
            for b in c.get("points", []):
                for ln in wrap(d, b, pf, box[2] - box[0] - 100):
                    d.text((box[0] + 50, y), ln, font=pf, fill=white)
                    y += pf.size + 14
                y += 16
    if v.get("source_label"):
        sf = font(30 if not V else 28, False)
        d.text((70, 42), v.get("source_prefix", "Source: ") + v["source_label"], font=sf, fill=(130, 145, 175))
    img.save(out)
