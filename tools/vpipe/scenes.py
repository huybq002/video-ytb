"""Infographic layouts -> self-contained HTML (screenshotted by Playwright). Sizes use vmin so one template serves 16:9 and 9:16.
spec = {"layout": ..., ...}; text fields may contain <b>..</b>. Tones: blue teal red gold ink."""
import html as H
from .icons import svg

TONE = {"blue": "var(--blue)", "teal": "var(--teal)", "red": "var(--red)", "gold": "var(--gold)", "ink": "var(--ink)"}
CSS = """
:root{--ink:#1B2A41;--muted:#5C6B80;--red:#D1495B;--gold:#EDAE49;--blue:#3D6FB6;--teal:#2A9D8F;--paper:#FFFDF6;--sand:#E8D9B5;--bg:#FBF4E4;--bg2:#F0E2BF}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:100vw;height:100vh;overflow:hidden}
body{background:radial-gradient(120vmax 90vmax at 20% 10%,var(--bg) 40%,var(--bg2));font-family:'DejaVu Sans','Liberation Sans',sans-serif;color:var(--ink);position:relative}
body:before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(27,42,65,.07) 1.5px,transparent 1.6px);background-size:3.2vmin 3.2vmin}
.wrap{position:absolute;left:7vmin;right:7vmin;top:8vmin;bottom:25vmin;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:3.2vmin;text-align:center}
@media (orientation:portrait){.wrap{left:5vmin;right:5vmin;top:14vmin;bottom:62vmin}}
.src{position:absolute;left:4vmin;top:2.2vmin;font-size:2.1vmin;color:var(--muted)}
.kick{font-size:3vmin;letter-spacing:.35vmin;text-transform:uppercase;color:var(--muted);font-weight:700}
.h{font-size:7.4vmin;font-weight:800;line-height:1.08}.h2{font-size:5vmin;font-weight:800;line-height:1.12}
.big{font-size:19vmin;font-weight:900;line-height:1;color:var(--c,var(--ink));letter-spacing:-.3vmin}
.cap{font-size:4.2vmin;font-weight:700;line-height:1.2;max-width:92%}.sub{font-size:3.1vmin;color:var(--muted);line-height:1.3;max-width:90%}
.row{display:flex;align-items:center;justify-content:center;gap:4vmin;width:100%}
@media (orientation:portrait){.row.stk{flex-direction:column;gap:2vmin}.ic{width:var(--s,13vmin);height:var(--s,13vmin)}.node .v{font-size:4.6vmin}.node .l{font-size:2.7vmin}.big{font-size:15vmin}.h{font-size:6.6vmin}.card{padding:1.8vmin 2.4vmin}}
.card{background:var(--paper);border:.5vmin solid var(--ink);border-radius:2.4vmin;box-shadow:.9vmin .9vmin 0 rgba(27,42,65,.9);padding:2.4vmin 3vmin}
.ic{width:var(--s,20vmin);height:var(--s,20vmin);flex:none}
.node{display:flex;flex-direction:column;align-items:center;gap:1.2vmin;max-width:30vmin}.node .v{font-size:5.2vmin;font-weight:900;color:var(--c,var(--ink))}.node .l{font-size:2.9vmin;font-weight:700;line-height:1.2}
.arrow{width:10vmin;flex:none;color:var(--ink)}@media (orientation:portrait){.arrow{transform:rotate(90deg);width:8vmin}}
.pill{display:inline-block;background:var(--c,var(--ink));color:#fff;border-radius:5vmin;padding:.8vmin 2.4vmin;font-size:2.8vmin;font-weight:800}
.grid{display:grid;gap:1vmin;justify-content:center}.grid svg{width:100%;height:100%}.dim{opacity:.16;filter:grayscale(1)}
.bar{height:9vmin;border:.5vmin solid var(--ink);border-radius:1.6vmin;display:flex;align-items:center;padding:0 2vmin;font-size:4.4vmin;font-weight:900;color:#fff;background:var(--c);white-space:nowrap}
.brow{display:flex;align-items:center;gap:2.4vmin;width:100%}.brow .lab{width:21vmin;font-size:3vmin;font-weight:800;text-align:left;flex:none;line-height:1.15}.brow .ic{--s:9vmin}
.li{display:flex;align-items:center;gap:3vmin;text-align:left;width:100%;font-size:4vmin;font-weight:700;line-height:1.2}.li .ic{--s:11vmin}
.tl{display:flex;width:100%;justify-content:space-between;position:relative;padding-top:2vmin}.tl:before{content:"";position:absolute;left:3%;right:3%;top:13vmin;height:.9vmin;background:var(--ink);border-radius:1vmin}
.ev{display:flex;flex-direction:column;align-items:center;gap:1.1vmin;width:14%}.ev .d{font-size:2.8vmin;font-weight:900}.ev .t{font-size:2.3vmin;line-height:1.2;color:var(--muted);font-weight:600}.ev .dot{width:3vmin;height:3vmin;border-radius:50%;background:var(--c,var(--gold));border:.6vmin solid var(--ink);margin:1.2vmin 0}
@media (orientation:portrait){.tl{flex-direction:column;gap:1.4vmin;align-items:flex-start;padding-left:3vmin}.tl:before{left:21.2vmin;right:auto;top:2%;bottom:2%;width:.9vmin;height:auto}.ev{flex-direction:row;width:100%;gap:2.4vmin;text-align:left}.ev .d{width:15vmin;text-align:right}.ev .ic{--s:7vmin}.ev .dot{margin:0}.ev .t{font-size:2.9vmin}}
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
    elif L == "flow":
        parts = []
        for i, n in enumerate(s["nodes"]):
            n.setdefault("s", 27 if len(s["nodes"]) <= 2 else 20)
            if i and s.get("arrows", True):
                sep = (s.get("seps") or ["→"] * 9)[i - 1]
                parts.append(ARROW if sep == "→" else f'<div class="h2" style="color:var(--muted)">{sep}</div>')
            parts.append(f'<div class="card">{node(n)}</div>' if s.get("cards", True) else node(n))
        out += [f'<div class="kick">{s["kicker"]}</div>' if s.get("kicker") else "", f'<div class="row stk">{"".join(parts)}</div>',
                f'<div class="cap">{s["caption"]}</div>' if s.get("caption") else "", f'<div class="sub">{s["sub"]}</div>' if s.get("sub") else ""]
    elif L == "bars":
        mx = max(r["value"] for r in s["rows"])
        rows = "".join(f'<div class="brow">{ic(r["icon"], r.get("tone", "blue")) if r.get("icon") else ""}<div class="lab">{r["label"]}</div>'
                       f'<div style="flex:1"><div class="bar" style="width:{max(r["value"] / mx * 100, 14):.0f}%;--c:{TONE[r.get("tone", "blue")]}">{r["text"]}</div></div></div>' for r in s["rows"])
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
    else:
        raise ValueError(f"unknown layout {L}")
    return "".join(out)


def render_html(s):
    src = f'<div class="src">{s["src"]}</div>' if s.get("src") else ""
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{src}<div class="wrap">{body(s)}</div></body></html>'
