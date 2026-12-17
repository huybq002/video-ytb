"""Infographic layouts -> self-contained HTML (screenshotted by Playwright). Sizes use vmin so one template serves 16:9 and 9:16.
spec = {"layout": ..., ...}; text fields may contain <b>..</b>. Tones: blue teal red gold ink."""
import html as H
from .icons import svg
from . import illus, maps

TONE = {"blue": "var(--blue)", "teal": "var(--teal)", "red": "var(--red)", "gold": "var(--gold)", "ink": "var(--ink)"}
CSS = """
:root{--ink:#1D2B53;--muted:#5A6A8F;--red:#FF4D6D;--gold:#F5A300;--blue:#2E7CF6;--teal:#12C4A5;--violet:#7C5CFF;--paper:#FFFFFF;--sand:#DDE8FF;--bg:#F4FAFF;--bg2:#DDEFFF}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:100vw;height:100vh;overflow:hidden}
body{background:radial-gradient(70vmax 55vmax at 8% 4%,rgba(255,226,120,.55),rgba(255,226,120,0) 62%),radial-gradient(80vmax 60vmax at 100% 100%,rgba(255,140,190,.42),rgba(255,140,190,0) 62%),radial-gradient(70vmax 60vmax at 100% 0%,rgba(110,230,205,.40),rgba(110,230,205,0) 60%),radial-gradient(60vmax 50vmax at 0% 100%,rgba(150,130,255,.30),rgba(150,130,255,0) 60%),linear-gradient(165deg,var(--bg),var(--bg2));font-family:'DejaVu Sans','Liberation Sans',sans-serif;color:var(--ink);position:relative}
body:before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(29,43,83,.07) 1.5px,transparent 1.6px);background-size:3.2vmin 3.2vmin}
svg.art{width:min(68vmin,92vw);height:auto;filter:drop-shadow(.6vmin .8vmin 0 rgba(29,43,83,.16))}@media (orientation:portrait){svg.art{width:84vmin}}
.cv{font-size:6.6vmin;font-weight:900;line-height:1.08;text-transform:uppercase;letter-spacing:.2vmin;max-width:92%}.cv b{color:var(--red)}svg.cvart{width:min(50vmin,60vw)!important}.cv.top{margin-bottom:-.5vmin}svg.map{width:min(86vmin,92vw);height:auto;filter:drop-shadow(.6vmin .8vmin 0 rgba(29,43,83,.16))}svg.chart{width:min(84vmin,94vw);height:auto;filter:drop-shadow(.6vmin .8vmin 0 rgba(29,43,83,.16))}@media (orientation:portrait){svg.map,svg.chart{width:88vmin}.cv{font-size:9vmin}svg.cvart{width:72vmin!important}}
.deco{position:absolute;inset:0;overflow:hidden;pointer-events:none}.blob{position:absolute;border-radius:50%}.frame{position:absolute;inset:2.2vmin;border:.4vmin dashed rgba(29,43,83,.14);border-radius:3.4vmin}.dc{position:absolute;opacity:.34}.sp{position:absolute;width:1.1vmin;height:1.1vmin;border-radius:50%;opacity:.35}
.wrap{position:absolute;left:7vmin;right:7vmin;top:8vmin;bottom:25vmin;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:3.2vmin;text-align:center}
@media (orientation:portrait){.wrap{left:5vmin;right:5vmin;top:14vmin;bottom:62vmin}}
.src{z-index:2;position:absolute;left:4vmin;top:2.2vmin;font-size:2.1vmin;color:var(--muted)}
.kick{font-size:3vmin;letter-spacing:.35vmin;text-transform:uppercase;color:var(--muted);font-weight:700}
.h{font-size:7.4vmin;font-weight:800;line-height:1.08}.h2{font-size:5vmin;font-weight:800;line-height:1.12}
.big{font-size:19vmin;font-weight:900;line-height:1;color:var(--c,var(--ink));letter-spacing:-.3vmin}
.cap{font-size:4.2vmin;font-weight:700;line-height:1.2;max-width:92%}.sub{font-size:3.1vmin;color:var(--muted);line-height:1.3;max-width:90%}
.row{display:flex;align-items:center;justify-content:center;gap:4vmin;width:100%}
@media (orientation:portrait){.row.stk{flex-direction:column;gap:2vmin}.ic{width:var(--s,13vmin);height:var(--s,13vmin)}.node .v{font-size:4.6vmin}.node .l{font-size:2.7vmin}.big{font-size:15vmin}.h{font-size:6.6vmin}.card{padding:1.8vmin 2.4vmin}}
.card{background:var(--paper);border:.5vmin solid var(--ink);border-radius:2.4vmin;box-shadow:.9vmin .9vmin 0 rgba(27,42,65,.9);padding:2.4vmin 3vmin}
.ic{width:var(--s,20vmin);height:var(--s,20vmin);flex:none}
.node{display:flex;flex-direction:column;align-items:center;gap:1.2vmin;max-width:30vmin}.node .v{font-size:5.2vmin;font-weight:900;color:var(--c,var(--ink))}.node .l{font-size:2.9vmin;font-weight:700;line-height:1.2}
.arrow{width:10vmin;flex:none;color:var(--ink)}@media (orientation:portrait){.row.many{gap:1vmin}.row.many .card{display:flex;flex-direction:row;align-items:center;gap:2.4vmin;padding:1.2vmin 2.4vmin;width:100%}.row.many .node{flex-direction:row;max-width:none;gap:2.4vmin;text-align:left;flex-wrap:wrap}.row.many .ic{width:10vmin;height:10vmin}.row.many .arrow{width:5vmin}.row.many .node .l{font-size:3.4vmin}.row.many .node .v{font-size:5.8vmin}.row.many .h2{font-size:5vmin}}@media (orientation:portrait){.arrow{transform:rotate(90deg);width:8vmin}}
.pill{display:inline-block;background:var(--c,var(--ink));color:#fff;border-radius:5vmin;padding:.8vmin 2.4vmin;font-size:2.8vmin;font-weight:800}
.grid{display:grid;gap:1vmin;justify-content:center}.grid svg{width:100%;height:100%}.dim{opacity:.16;filter:grayscale(1)}
.bar{height:9vmin;border:.5vmin solid var(--ink);border-radius:1.6vmin;display:flex;align-items:center;padding:0 2vmin;font-size:4.4vmin;font-weight:900;color:#fff;background:var(--c);white-space:nowrap}
.brow{display:flex;align-items:center;gap:2.4vmin;width:100%}.brow .lab{width:21vmin;font-size:3vmin;font-weight:800;text-align:left;flex:none;line-height:1.15}.brow .ic{--s:9vmin}
.li{display:flex;align-items:center;gap:3vmin;text-align:left;width:100%;font-size:4vmin;font-weight:700;line-height:1.2}.li .ic{--s:11vmin}
.tl{display:flex;width:100%;justify-content:space-between;position:relative;padding-top:2vmin}.tl:before{content:"";position:absolute;left:3%;right:3%;top:13vmin;height:.9vmin;background:var(--ink);border-radius:1vmin}
.ev{display:flex;flex-direction:column;align-items:center;gap:1.1vmin;width:14%}.ev .d{font-size:2.8vmin;font-weight:900}.ev .t{font-size:2.3vmin;line-height:1.2;color:var(--muted);font-weight:600}.ev .dot{width:3vmin;height:3vmin;border-radius:50%;background:var(--c,var(--gold));border:.6vmin solid var(--ink);margin:1.2vmin 0}
@media (orientation:portrait){.tl{flex-direction:column;gap:1.4vmin;align-items:flex-start;padding-left:3vmin}.tl:before{left:21.2vmin;right:auto;top:2%;bottom:2%;width:.9vmin;height:auto}.ev{flex-direction:row;width:100%;gap:2.4vmin;text-align:left}.ev .d{width:15vmin;text-align:right}.ev .ic{--s:7vmin}.ev .dot{margin:0}.ev .t{font-size:2.9vmin}}
/* richer object shading: tone fills become gradients (defs injected in render_html) */
[fill="var(--blue)"]{fill:url(#gBlue)}[fill="var(--teal)"]{fill:url(#gTeal)}[fill="var(--red)"]{fill:url(#gRed)}[fill="var(--gold)"]{fill:url(#gGold)}[fill="var(--paper)"]{fill:url(#gPaper)}[fill="var(--sand)"]{fill:url(#gSand)}
svg[style*="--a:var(--blue)"] [fill="var(--a)"]{fill:url(#gBlue)}svg[style*="--a:var(--teal)"] [fill="var(--a)"]{fill:url(#gTeal)}svg[style*="--a:var(--red)"] [fill="var(--a)"]{fill:url(#gRed)}svg[style*="--a:var(--gold)"] [fill="var(--a)"]{fill:url(#gGold)}
svg.art,svg.cvart{background:radial-gradient(closest-side,rgba(255,255,255,.95),rgba(190,225,255,.55) 52%,rgba(190,225,255,0) 78%);padding:3vmin;overflow:visible}
.ic{filter:drop-shadow(.5vmin .7vmin 0 rgba(29,43,83,.14))}.ic svg,svg.art>g{filter:url(#shine)}
.big{text-shadow:.45vmin .6vmin 0 rgba(29,43,83,.14)}
.card{background:linear-gradient(180deg,#FFFFFF,#E9F3FF);border-width:.5vmin;box-shadow:0 1.1vmin 0 rgba(29,43,83,.16),0 2.6vmin 4.5vmin rgba(46,124,246,.22)}
.rays{position:absolute;left:50%;top:44%;width:190vmax;height:190vmax;margin:-95vmax 0 0 -95vmax;background:repeating-conic-gradient(from 0deg,rgba(255,255,255,.65) 0 7deg,rgba(255,255,255,0) 7deg 18deg);border-radius:50%;-webkit-mask-image:radial-gradient(circle,transparent 0,transparent 5%,#000 30%);mask-image:radial-gradient(circle,transparent 0,transparent 5%,#000 30%)}
.fc{position:absolute;width:5.6vmin;height:5.6vmin;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFF0A8,#FFC53D 55%,#F29D0B);border:.45vmin solid var(--ink);display:flex;align-items:center;justify-content:center;font-weight:900;font-size:3.2vmin;color:var(--ink);opacity:.85}
.fb{position:absolute;width:9vmin;height:5vmin;border-radius:.8vmin;background:linear-gradient(135deg,#B8F5DE,#2FD3A6);border:.45vmin solid var(--ink);display:flex;align-items:center;justify-content:center;font-weight:900;font-size:3vmin;color:var(--ink);opacity:.8}
.band{position:absolute;left:0;right:0;bottom:0;height:9vmin;opacity:.42}

.pw{position:relative;line-height:0;display:flex}.mk{position:absolute;border:.7vmin solid var(--c);border-radius:1.2vmin;box-shadow:0 0 0 .3vmin #fff,0 0 2.4vmin rgba(0,0,0,.35)}.mk span{position:absolute;left:0;top:100%;margin-top:.8vmin;background:var(--c);color:#fff;font-size:2.8vmin;font-weight:800;line-height:1.2;padding:.4vmin 1.2vmin;border-radius:1vmin;white-space:nowrap}
.photo{padding:1.2vmin;background:#fff;line-height:0;display:flex}.photo img{display:block;max-width:86vw;max-height:62vmin;object-fit:contain;border-radius:1vmin}
.q{font-size:5.6vmin;font-weight:800;line-height:1.2;max-width:85%}.bubble{position:relative}
"""


def t(x):
    return x if isinstance(x, str) else ""


def ic(name, tone="blue", s=None):
    st = f"--s:{s}vmin;" if s else ""
    return f'<div class="ic" style="{st}">{svg(name, TONE.get(tone, tone))}</div>'


def node(n):
    c = TONE.get(n.get("tone", "ink"))
    return (f'<div class="node" style="--c:{c}">{ic(n["icon"], n.get("tone", "blue"), n.get("s"))}'
            f'{"<div class=v>" + n["value"] + "</div>" if n.get("value") else ""}<div class="l">{n["label"]}</div></div>')


ARROW = '<div class="arrow"><svg viewBox="0 0 100 60"><path d="M4 30 H84 M62 8 L90 30 L62 52" fill="none" stroke="currentColor" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg></div>'


def body(s):
    L = s["layout"]
    out = []
    if L == "title":
        out += [f'<div class="kick">{s.get("kicker", "")}</div>' if s.get("kicker") else "", ic(s.get("icon", "store"), s.get("tone", "blue"), 26),
                f'<div class="h">{s["title"]}</div>', f'<div class="sub">{s["sub"]}</div>' if s.get("sub") else ""]
    elif L == "grid":
        total, lit, cols = s["total"], s.get("lit", s["total"]), s.get("cols", 13)
        rows = -(-total // cols)
        cells = "".join(f'<div class="{"" if i < lit else "dim"}">{svg(s["icon"], TONE.get(s.get("tone", "blue")))}</div>' for i in range(total))
        out += [f'<div class="grid" style="grid-template-columns:repeat({cols},{s.get("cell", 5.4)}vmin);grid-auto-rows:{s.get("cell", 5.4)}vmin">{cells}</div>',
                f'<div class="big" style="--c:{TONE.get(s.get("tone_big", "red"))};font-size:{s.get("bigsize", 14)}vmin">{s["big"]}</div>', f'<div class="cap">{s["caption"]}</div>',
                f'<div class="sub">{s["unit"]}</div>' if s.get("unit") else ""]
    elif L == "stat":
        out += [ic(s["icon"], s.get("tone", "blue"), s.get("s", 22)), f'<div class="big" style="--c:{TONE.get(s.get("tone_big", "ink"))};font-size:{s.get("bigsize", 17)}vmin">{s["big"]}</div>',
                f'<div class="cap">{s["caption"]}</div>', f'<div class="sub">{s["sub"]}</div>' if s.get("sub") else ""]
    elif L == "illus":
        big = f'<div class="big" style="--c:{TONE.get(s.get("tone_big", "red"))};font-size:{min(s.get("bigsize", 9), 9)}vmin">{s["big"]}</div>' if s.get("big") else ""
        out += [f'<div class="kick">{s["kicker"]}</div>' if s.get("kicker") else "", illus.art(s["art"], s.get("variant"), s.get("label")), big,
                f'<div class="cap">{s["caption"]}</div>' if s.get("caption") else "", f'<div class="sub">{s["sub"]}</div>' if s.get("sub") else ""]
    elif L == "cover":  # "text sandwich": headline above and below a central object (art or icon)
        mid = illus.art(s["art"], s.get("variant"), s.get("label")).replace('class="art"', 'class="art cvart"') if s.get("art") else ic(s.get("icon", "store"), s.get("tone", "blue"), s.get("s", 30))
        out += [f'<div class="cv top">{s["top"]}</div>', mid, f'<div class="cv bot">{s["bottom"]}</div>']
    elif L == "map":
        out += [f'<div class="kick">{s["kicker"]}</div>' if s.get("kicker") else "", maps.map_svg(s.get("map", "us"), s.get("pins", []), tuple(s.get("highlight", ["USA"]))),
                f'<div class="cap">{s["caption"]}</div>' if s.get("caption") else "", f'<div class="sub">{s["sub"]}</div>' if s.get("sub") else ""]
    elif L == "line":
        out += [f'<div class="h2">{s["title"]}</div>' if s.get("title") else "", maps.line_svg(s["pts"], s["ymax"], s.get("unit", "M")),
                f'<div class="sub">{s["note"]}</div>' if s.get("note") else ""]
    elif L == "flow":
        parts = []
        for i, n in enumerate(s["nodes"]):
            n.setdefault("s", 27 if len(s["nodes"]) <= 2 else 20)
            if i and s.get("arrows", True):
                sep = (s.get("seps") or ["→"] * 9)[i - 1]
                parts.append(ARROW if sep == "→" else f'<div class="h2" style="color:var(--muted)">{sep}</div>')
            parts.append(f'<div class="card">{node(n)}</div>' if s.get("cards", True) else node(n))
        out += [f'<div class="kick">{s["kicker"]}</div>' if s.get("kicker") else "", f'<div class="row stk{" many" if len(s["nodes"]) >= 3 else ""}">{"".join(parts)}</div>',
                f'<div class="cap">{s["caption"]}</div>' if s.get("caption") else "", f'<div class="sub">{s["sub"]}</div>' if s.get("sub") else ""]
    elif L == "bars":
        mx = max(r["value"] for r in s["rows"])
        rows = "".join(f'<div class="brow">{ic(r["icon"], r.get("tone", "blue")) if r.get("icon") else ""}<div class="lab">{r["label"]}</div>'
                       f'<div style="flex:1;display:flex;align-items:center;gap:2vmin"><div class="bar" style="width:{max(r["value"] / mx * 100, 6):.0f}%;--c:{TONE[r.get("tone", "blue")]}">{r["text"] if r["value"] / mx >= .2 else ""}</div>{"" if r["value"] / mx >= .2 else f'<b style="font-size:4.4vmin;color:var(--ink);white-space:nowrap">{r["text"]}</b>'}</div></div>' for r in s["rows"])
        out += [f'<div class="h2">{s["title"]}</div>', f'<div class="card" style="width:100%;display:flex;flex-direction:column;gap:3vmin">{rows}</div>',
                f'<div class="sub">{s["note"]}</div>' if s.get("note") else ""]
    elif L == "versus":
        cols = []
        for c in (s["left"], s["right"]):
            pts = "".join(f"<div class=sub style='color:var(--ink)'>• {p}</div>" for p in c.get("points", []))
            cols.append(f'<div class="card" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:1.4vmin">{ic(c["icon"], c.get("tone", "blue"), 16)}<div class="h2" style="color:{TONE[c.get("tone", "blue")]}">{c["title"]}</div>'
                        + (f'<div class="big" style="font-size:11vmin;--c:{TONE[c.get("tone", "blue")]}">{c["big"]}</div>' if c.get("big") else "") + pts + "</div>")
        out += [f'<div class="row stk" style="align-items:stretch">{cols[0]}<div class="h2" style="align-self:center">{s.get("vs", "vs")}</div>{cols[1]}</div>', f'<div class="sub">{s["note"]}</div>' if s.get("note") else ""]
    elif L == "donut":
        p = s["pct"]
        r = 40
        circ = 2 * 3.14159 * r
        out += [f'<div style="position:relative;width:46vmin;height:46vmin"><svg viewBox="0 0 100 100" style="transform:rotate(-90deg)"><circle cx="50" cy="50" r="{r}" fill="none" stroke="var(--sand)" stroke-width="16"/>'
                f'<circle cx="50" cy="50" r="{r}" fill="none" stroke="var(--red)" stroke-width="16" stroke-dasharray="{circ * p / 100:.1f} {circ:.1f}"/></svg>'
                f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center"><div class="big" style="font-size:12vmin;--c:var(--red)">{s["label"]}</div></div></div>',
                f'<div class="cap">{s["caption"]}</div>', f'<div class="sub">{s["sub"]}</div>' if s.get("sub") else ""]
    elif L == "people":
        n = s["count"]
        persons = "".join(f'<div class="ic" style="--s:{s.get("s", 17)}vmin">{svg("person", TONE.get(s.get("tones", ["red"] * n)[i] if s.get("tones") else "red"))}</div>' for i in range(n))
        out += [f'<div class="kick">{s["kicker"]}</div>' if s.get("kicker") else "", f'<div class="row" style="gap:2vmin">{persons}</div>',
                '<div style="width:80%;height:5vmin;background:var(--sand);border:.5vmin solid var(--ink);border-radius:50%/60%;margin-top:-4vmin"></div>',
                f'<div class="cap">{s["caption"]}</div>', f'<div class="sub">{s["sub"]}</div>' if s.get("sub") else ""]
    elif L == "quote":
        out += [ic(s.get("icon", "person"), s.get("tone", "blue"), 20), f'<div class="card bubble" style="max-width:92%"><div class="q">{s["text"]}</div></div>', f'<div class="sub">{s["who"]}</div>']
    elif L == "timeline":
        evs = "".join(f'<div class="ev" style="--c:{TONE[e.get("tone", "gold")]}"><div class="d">{e["date"]}</div><div class="dot"></div>{ic(e["icon"], e.get("tone", "blue"), 8) if e.get("icon") else ""}<div class="t">{e["text"]}</div></div>' for e in s["events"])
        out += [f'<div class="h2">{s["title"]}</div>', f'<div class="tl">{evs}</div>']
    elif L == "list":
        items = "".join(f'<div class="li card" style="padding:1.6vmin 2.4vmin">{ic(i["icon"], i.get("tone", "blue"))}<div>{i["text"]}</div></div>' for i in s["items"])
        out += [f'<div class="h2">{s["title"]}</div>' if s.get("title") else "", f'<div style="display:flex;flex-direction:column;gap:2.2vmin;width:100%">{items}</div>', f'<div class="sub">{s["note"]}</div>' if s.get("note") else ""]
    elif L == "photo":  # real, licensed photograph (path relative to repo root); credit is mandatory
        if not s.get("src"):
            raise ValueError("photo layout needs src=<credit line: author, licence, source>")
        out += [f'<div class="kick">{s["kicker"]}</div>' if s.get("kicker") else "",
                f'<div class="card photo"><div class="pw"><img src="{_img_uri(s["path"])}" alt="">{_marks(s.get("marks", []))}</div></div>',
                f'<div class="cap">{s["caption"]}</div>' if s.get("caption") else "", f'<div class="sub">{s["sub"]}</div>' if s.get("sub") else ""]
    else:
        raise ValueError(f"unknown layout {L}")
    return "".join(out)


def _marks(marks):
    """Vox-style callouts drawn over a real photo. Each mark: {x,y,w,h} in 0-1 of the image, optional label, tone."""
    out = []
    for m in marks:
        c = TONE.get(m.get("tone", "red"))
        out.append(f'<div class="mk" style="left:{m["x"]*100:.1f}%;top:{m["y"]*100:.1f}%;width:{m["w"]*100:.1f}%;height:{m["h"]*100:.1f}%;--c:{c}">'
                   + (f'<span>{m["label"]}</span>' if m.get("label") else "") + "</div>")
    return "".join(out)


def _img_uri(path, maxw=1500):
    import base64, io
    from pathlib import Path
    from PIL import Image
    im = Image.open(Path(path)).convert("RGB")
    im.thumbnail((maxw, maxw))
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=88)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()



# ---- decorative background (original finance motifs; seeded per scene so frames differ) ----
_DECO = {   # finance motifs (the channel's topic): coin, banknote, bar chart, trend line, bank, card, percent, coin stack
 "coin": '<circle cx="50" cy="50" r="44" fill="none" stroke="currentColor" stroke-width="5"/><circle cx="50" cy="50" r="33" fill="none" stroke="currentColor" stroke-width="3" stroke-dasharray="4 5"/><path d="M60 37c-3-5-17-6-19 1-2 8 19 6 18 15-1 8-16 7-20 1M50 29v8M50 63v8" fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round"/>',
 "bill": '<rect x="8" y="26" width="84" height="48" rx="6" fill="none" stroke="currentColor" stroke-width="5"/><circle cx="50" cy="50" r="13" fill="none" stroke="currentColor" stroke-width="5"/><circle cx="22" cy="50" r="4" fill="currentColor"/><circle cx="78" cy="50" r="4" fill="currentColor"/><path d="M50 43v14" stroke="currentColor" stroke-width="5" stroke-linecap="round"/>',
 "bars": '<path d="M10 90H92M10 90V10" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/><rect x="22" y="62" width="14" height="28" fill="none" stroke="currentColor" stroke-width="5"/><rect x="44" y="44" width="14" height="46" fill="none" stroke="currentColor" stroke-width="5"/><rect x="66" y="24" width="14" height="66" fill="none" stroke="currentColor" stroke-width="5"/>',
 "trend": '<path d="M8 76l24-26 16 14 34-40" fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><path d="M60 24h22v22" fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><path d="M8 92H92" stroke="currentColor" stroke-width="4" stroke-dasharray="6 6"/>',
 "bank": '<path d="M8 38L50 12l42 26z" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><path d="M18 46v30M38 46v30M62 46v30M82 46v30M10 84H90M14 76H86" fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round"/>',
 "card": '<rect x="8" y="22" width="84" height="56" rx="8" fill="none" stroke="currentColor" stroke-width="5"/><path d="M8 40H92" stroke="currentColor" stroke-width="10"/><path d="M20 62h22M60 62h20" stroke="currentColor" stroke-width="5" stroke-linecap="round"/>',
 "pct": '<circle cx="28" cy="30" r="14" fill="none" stroke="currentColor" stroke-width="6"/><circle cx="72" cy="70" r="14" fill="none" stroke="currentColor" stroke-width="6"/><path d="M80 18L20 82" stroke="currentColor" stroke-width="6" stroke-linecap="round"/>',
 "stack": '<ellipse cx="50" cy="26" rx="32" ry="10" fill="none" stroke="currentColor" stroke-width="5"/><path d="M18 26v16c0 6 14 10 32 10s32-4 32-10V26M18 42v16c0 6 14 10 32 10s32-4 32-10V42M18 58v16c0 6 14 10 32 10s32-4 32-10V58" fill="none" stroke="currentColor" stroke-width="5"/>',
}
_POS = [  # (icon, left, top, size vmin, rotate, color)  -- clipped by overflow
 [("coin", -6, -8, 34, -12, "--gold"), ("bars", 84, 62, 30, 8, "--teal"), ("pct", 88, 4, 18, 10, "--red"), ("bill", 2, 70, 24, -8, "--blue")],
 [("bank", 86, -4, 28, 8, "--blue"), ("trend", -5, 66, 30, -6, "--teal"), ("coin", 90, 66, 20, 10, "--gold"), ("card", 4, -2, 20, -10, "--red")],
 [("stack", 85, 2, 24, 9, "--gold"), ("bill", -6, -6, 28, -10, "--teal"), ("bars", 78, 70, 26, -6, "--blue"), ("pct", 6, 72, 18, 12, "--red")],
 [("card", -6, 2, 26, -12, "--blue"), ("trend", 84, -6, 30, 6, "--red"), ("stack", 3, 68, 22, 8, "--gold"), ("coin", 88, 70, 22, -8, "--teal")],
]
GRAD = ("<svg width='0' height='0' style='position:absolute'><defs>"
        + "".join(f"<linearGradient id='g{n}' x1='0' y1='0' x2='0.35' y2='1'><stop offset='0' stop-color='{a}'/><stop offset='1' stop-color='{b}'/></linearGradient>"
                  for n, a, b in (("Blue", "#7DBBFF", "#2468E8"), ("Teal", "#6DF2D4", "#0BAE92"), ("Red", "#FF9DB0", "#F0335A"), ("Gold", "#FFEB8A", "#FFAE1A"),
                                  ("Paper", "#FFFFFF", "#E8F2FF"), ("Sand", "#F4F8FF", "#C9D8F7")))
        + "<filter id='shine' x='-6%' y='-6%' width='112%' height='112%'><feGaussianBlur in='SourceAlpha' stdDeviation='2.2' result='bl'/><feSpecularLighting in='bl' surfaceScale='5' specularConstant='.85' specularExponent='24' lighting-color='#ffffff' result='sp'><feDistantLight azimuth='235' elevation='58'/></feSpecularLighting><feComposite in='sp' in2='SourceAlpha' operator='in' result='sp2'/><feComposite in='SourceGraphic' in2='sp2' operator='arithmetic' k1='0' k2='1' k3='.5' k4='0'/></filter></defs></svg>")


def deco(s):
    import hashlib, json
    h = int(hashlib.md5(json.dumps(s, sort_keys=True, default=str).encode()).hexdigest(), 16)
    k = h % len(_POS)
    out = ['<div class="deco"><div class="rays"></div>',
      '<div class="blob" style="left:-12vmin;top:-14vmin;width:60vmin;height:60vmin;background:radial-gradient(circle,rgba(255,205,70,.55),transparent 68%)"></div>',
      '<div class="blob" style="right:-14vmin;bottom:8vmin;width:70vmin;height:70vmin;background:radial-gradient(circle,rgba(255,120,170,.42),transparent 68%)"></div>',
      '<div class="blob" style="right:12%;top:-10vmin;width:40vmin;height:40vmin;background:radial-gradient(circle,rgba(124,92,255,.30),transparent 68%)"></div>',
      '<div class="frame"></div>']
    for ic, l, tp, sz, rot, col in _POS[k]:
        out.append(f'<svg class="dc" viewBox="0 0 100 100" style="left:{l}%;top:{tp}%;width:{sz}vmin;height:{sz}vmin;transform:rotate({rot}deg);color:var({col})">{_DECO[ic]}</svg>')
    # sprinkles
    for i in range(9):
        x, y = (h >> (i * 5)) % 96, (h >> (i * 7 + 3)) % 80
        c = ("--gold", "--red", "--blue", "--teal")[(h >> i) % 4]
        out.append(f'<i class="sp" style="left:{x}%;top:{y}%;background:var({c})"></i>')
    for i in range(7):   # floating coins / banknotes
        x, y = ((h >> (i * 4 + 1)) % 6 + 1) if i % 2 == 0 else ((h >> (i * 4 + 1)) % 5 + 89), 6 + (h >> (i * 6 + 5)) % 74
        if i % 3 == 2:
            out.append(f'<i class="fb" style="left:{x}%;top:{y}%;transform:rotate({(h >> i) % 40 - 20}deg)">$</i>')
        else:
            out.append(f'<i class="fc" style="left:{x}%;top:{y}%">$</i>')
    bars = "".join(f'<rect x="{i*40+6}" y="{60-(((h >> i) % 7)+2)*6}" width="28" height="80" rx="4" fill="{("#2E7CF6","#12C4A5","#FFC53D","#FF4D6D")[(h >> (i+3)) % 4]}"/>' for i in range(48))
    out.append(f'<svg class="band" viewBox="0 0 1920 60" preserveAspectRatio="none">{bars}</svg>')
    out.append('</div>')
    return "".join(out)


def render_html(s):
    src = f'<div class="src">{s["src"]}</div>' if s.get("src") else ""
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{GRAD}{deco(s)}{src}<div class="wrap">{body(s)}</div></body></html>'
