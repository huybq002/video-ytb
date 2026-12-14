"""Vector maps from Natural Earth 110m (public domain, https://www.naturalearthdata.com). map_svg(kind, pins, highlight) -> <svg>."""
import json, math
from pathlib import Path

_G = None


def _geo():
    global _G
    if _G is None:
        _G = json.loads((Path(__file__).resolve().parents[2] / "assets" / "geo" / "ne_110m_countries.json").read_text())
    return _G


def _path(rings, proj, bbox):
    d = []
    for ring in rings:
        pts = [proj(x, y) for x, y in ring]
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        if max(xs) < bbox[0] or min(xs) > bbox[2] or max(ys) < bbox[1] or min(ys) > bbox[3]:
            continue
        d.append("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z")
    return "".join(d)


def map_svg(kind="us", pins=(), highlight=("USA",)):
    if kind == "us":   # contiguous US window
        lon0, lon1, lat0, lat1, W = -127, -65, 23, 50.5, 800
        k = math.cos(math.radians(38))
        sx = W / ((lon1 - lon0) * k)
        proj = lambda lo, la: ((lo - lon0) * k * sx, (lat1 - la) * sx)
        H = (lat1 - lat0) * sx
    else:              # world, equirectangular, trimmed poles
        lon0, lon1, lat0, lat1, W = -170, 190, -56, 80, 800
        sx = W / (lon1 - lon0)
        proj = lambda lo, la: ((lo - lon0) * sx, (lat1 - la) * sx)
        H = (lat1 - lat0) * sx
    bbox = (-5, -5, W + 5, H + 5)
    base, hi = [], []
    for c in _geo():
        d = _path(c["rings"], proj, bbox)
        if not d:
            continue
        (hi if c["iso"] in highlight else base).append(f'<path d="{d}"/>')
    pin_svg = ""
    for p in pins:
        x, y = proj(p["lon"], p["lat"])
        lab = p.get("label", "")
        pin_svg += (f'<g><circle cx="{x:.1f}" cy="{y:.1f}" r="22" fill="var(--red)" opacity=".25"/><circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="var(--red)" stroke="var(--ink)" stroke-width="4"/>'
                    f'<text x="{x+20:.1f}" y="{y-16:.1f}" font-size="34" font-weight="900" fill="var(--ink)" stroke="var(--paper)" stroke-width="7" paint-order="stroke">{lab}</text></g>')
    return (f'<svg class="map" viewBox="0 0 {W} {H:.0f}" xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Sans,Liberation Sans,sans-serif">'
            f'<rect x="0" y="0" width="{W}" height="{H:.0f}" rx="22" fill="#DCE7E4" stroke="var(--ink)" stroke-width="5"/>'
            f'<clipPath id="c"><rect x="0" y="0" width="{W}" height="{H:.0f}" rx="22"/></clipPath><g clip-path="url(#c)">'
            f'<g fill="var(--paper)" stroke="var(--ink)" stroke-width="2" stroke-linejoin="round" opacity=".95">{"".join(base)}</g>'
            f'<g fill="var(--gold)" stroke="var(--ink)" stroke-width="3" stroke-linejoin="round">{"".join(hi)}</g>{pin_svg}</g></svg>')


def line_svg(pts, ymax, unit="M", title=""):
    """pts: [{x: 0..1 position on time axis, y: value, label: x-axis label, text: value label, tone}]"""
    W, H, L, B, T = 800, 440, 70, 70, 40
    iw, ih = W - L - 40, H - B - T
    P = [(L + 40 + p["x"] * (iw - 110), T + ih - p["y"] / ymax * ih) for p in pts]
    grid = "".join(f'<path d="M{L} {T+ih*i/4:.0f}H{W-30}" stroke="var(--sand)" stroke-width="3" stroke-dasharray="6 8"/>'
                   f'<text x="{L-12}" y="{T+ih*i/4+8:.0f}" text-anchor="end" font-size="24" fill="var(--muted)" font-weight="700">{ymax*(4-i)/4:g}{unit}</text>' for i in range(5))
    area = f'<path d="M{P[0][0]:.0f} {T+ih}L' + "L".join(f"{x:.0f} {y:.0f}" for x, y in P) + f'L{P[-1][0]:.0f} {T+ih}Z" fill="var(--teal)" opacity=".16"/>'
    line = '<path d="M' + "L".join(f"{x:.0f} {y:.0f}" for x, y in P) + '" fill="none" stroke="var(--teal)" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
    dots = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="13" fill="var(--paper)" stroke="var(--ink)" stroke-width="5"/>'
                   f'<text x="{x:.0f}" y="{y-26:.0f}" text-anchor="middle" font-size="34" font-weight="900" fill="var(--ink)" stroke="var(--paper)" stroke-width="8" paint-order="stroke">{p.get("text","")}</text>'
                   f'<text x="{x:.0f}" y="{H-B+38}" text-anchor="middle" font-size="25" font-weight="800" fill="var(--muted)">{p.get("label","")}</text>' for p, (x, y) in zip(pts, P))
    return (f'<svg class="chart" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Sans,Liberation Sans,sans-serif">'
            f'<rect x="4" y="4" width="{W-8}" height="{H-8}" rx="22" fill="var(--paper)" stroke="var(--ink)" stroke-width="5"/>{grid}{area}{line}{dots}</svg>')
