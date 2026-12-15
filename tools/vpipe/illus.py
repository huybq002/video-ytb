"""Composed vector illustrations (original, generic; no real brands). art(name, variant, label) -> <svg>. Colours from CSS vars."""
S = 'stroke="var(--ink)" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'


def _person(x, y, body="var(--blue)", k=1.0, arm=False):
    a = f'<path d="M{x+16*k} {y-14*k} l{22*k} {-14*k}" fill="none" {S}/>' if arm else ""
    hx, hy, r = x, y - 42 * k, 13 * k
    face = (f'<circle cx="{hx}" cy="{hy}" r="{r}" fill="#FFD9B5" {S}/>'
            f'<path d="M{hx-r} {hy-r*.05} A{r} {r} 0 0 1 {hx+r} {hy-r*.05} Q{hx} {hy-r*.62} {hx-r} {hy-r*.05}Z" fill="#4A2F5E" stroke="var(--ink)" stroke-width="{2.4*k:.1f}" stroke-linejoin="round"/>'
            f'<circle cx="{hx-r*.38}" cy="{hy+r*.12}" r="{1.7*k:.1f}" fill="var(--ink)"/><circle cx="{hx+r*.38}" cy="{hy+r*.12}" r="{1.7*k:.1f}" fill="var(--ink)"/>'
            f'<path d="M{hx-r*.34} {hy+r*.46} q{r*.34} {r*.34} {r*.68} 0" fill="none" stroke="var(--ink)" stroke-width="{2*k:.1f}" stroke-linecap="round"/>'
            f'<circle cx="{hx-r*.66}" cy="{hy+r*.42}" r="{2.3*k:.1f}" fill="#FF8FA8" opacity=".65"/><circle cx="{hx+r*.66}" cy="{hy+r*.42}" r="{2.3*k:.1f}" fill="#FF8FA8" opacity=".65"/>')
    collar = f'<path d="M{x-7*k} {y-29*k} L{x} {y-17*k} L{x+7*k} {y-29*k}Z" fill="#fff" stroke="var(--ink)" stroke-width="{2.2*k:.1f}" stroke-linejoin="round"/><circle cx="{x}" cy="{y-9*k}" r="{1.8*k:.1f}" fill="#fff"/>'
    return (f'<g><path d="M{x-20*k} {y} q0 {-30*k} {20*k} {-30*k} q{20*k} 0 {20*k} {30*k}z" fill="{body}" {S}/>{collar}{face}{a}</g>')


def _bag(x, y, r=14):
    return (f'<g><path d="M{x-r*.5} {y-r} q{r*.5} -{r*.5} {r} 0 l{r*.4} {r*.5}h-{r*1.8}z" fill="var(--sand)" {S}/>'
            f'<circle cx="{x}" cy="{y+r*.2}" r="{r}" fill="var(--gold)" {S}/><text x="{x}" y="{y+r*.2+r*.45}" text-anchor="middle" font-size="{r*1.2}" font-weight="900" fill="var(--ink)">$</text></g>')


def storefront(variant="open", label="VIDEO"):
    sc = "".join(f'<path d="M{30+i*42.5} 110 q21.25 26 42.5 0" fill="{"var(--blue)" if i % 2 == 0 else "var(--paper)"}" {S}/>' for i in range(8))
    glass = "var(--gold)" if variant == "open" else "var(--sand)"
    body = (f'<rect x="40" y="110" width="320" height="152" fill="var(--paper)" {S}/>'
            f'<path d="M30 110 L50 62 H350 L370 110Z" fill="var(--blue)" {S}/>{sc}'
            f'<rect x="120" y="20" width="160" height="36" rx="7" fill="var(--ink)"/><text x="200" y="46" text-anchor="middle" font-size="21" font-weight="800" fill="var(--paper)" letter-spacing="3">{label}</text>'
            f'<rect x="58" y="150" width="96" height="76" fill="{glass}" {S}/><rect x="246" y="150" width="96" height="76" fill="{glass}" {S}/>'
            f'<rect x="170" y="150" width="60" height="112" fill="var(--blue)" {S}/><circle cx="220" cy="208" r="4" fill="var(--paper)"/>')
    if variant == "open":
        body += (f'<rect x="72" y="164" width="22" height="32" fill="var(--red)" {S}/><rect x="102" y="164" width="22" height="32" fill="var(--teal)" {S}/>'
                 f'<rect x="262" y="164" width="22" height="32" fill="var(--teal)" {S}/><rect x="292" y="164" width="22" height="32" fill="var(--red)" {S}/>'
                 + _person(110, 262, "var(--red)", .8) + _person(300, 262, "var(--teal)", .8)
                 + f'<rect x="168" y="118" width="64" height="24" rx="5" fill="var(--teal)" {S}/><text x="200" y="136" text-anchor="middle" font-size="15" font-weight="800" fill="#fff">OPEN</text>')
    else:
        sh = "".join(f'<rect x="52" y="{146+i*12}" width="296" height="10" fill="#9AA5B1" stroke="var(--ink)" stroke-width="2.5"/>' for i in range(10))
        body += (sh + f'<path d="M200 150v18" stroke="var(--ink)" stroke-width="4"/><rect x="160" y="168" width="80" height="34" rx="6" fill="var(--red)" {S}/>'
                 f'<text x="200" y="191" text-anchor="middle" font-size="17" font-weight="900" fill="#fff">CLOSED</text>'
                 f'<path d="M62 262l10-14 8 14M300 262l8-10 8 10" fill="none" stroke="var(--muted)" stroke-width="3"/>')
    return body + f'<path d="M10 264H390" {S}/>'


def cash_out():
    store = (f'<rect x="24" y="130" width="110" height="100" fill="var(--paper)" {S}/><path d="M16 130L30 96H128L142 130Z" fill="var(--blue)" {S}/>'
             f'<rect x="64" y="166" width="30" height="64" fill="var(--blue)" {S}/><path d="M10 232H150" {S}/>'
             f'<g transform="translate(79 46)"><path d="M-26 50L-16 0H16L26 50Z" fill="var(--red)" {S}/><text x="0" y="36" text-anchor="middle" font-size="15" font-weight="900" fill="#fff">DEBT</text><path d="M0 0V-14" {S}/></g>')
    arrow = f'<path d="M150 150 C 200 90, 250 90, 288 140" fill="none" stroke="var(--ink)" stroke-width="5" stroke-dasharray="2 10"/><path d="M270 118 L292 144 L260 148" fill="none" {S}/>'
    people = _person(310, 232, "var(--teal)", .85) + _person(352, 232, "var(--blue)", .85) + _person(332, 192, "var(--red)", .75) + '<path d="M286 234H378" ' + S + '/>'
    return store + arrow + _bag(188, 98, 15) + _bag(228, 84, 15) + _bag(268, 100, 15) + people


def boardroom():
    wall = f'<rect x="20" y="20" width="360" height="150" rx="10" fill="var(--sand)" opacity=".55"/><rect x="150" y="34" width="100" height="70" fill="var(--paper)" {S}/><path d="M200 34V104M150 69H250" {S}/>'
    ppl = _person(90, 170, "var(--blue)", .95) + _person(150, 156, "var(--teal)", .95) + _person(250, 156, "var(--blue)", .95) + _person(310, 170, "var(--teal)", .95)
    table = f'<ellipse cx="200" cy="205" rx="165" ry="46" fill="var(--paper)" {S}/><ellipse cx="200" cy="205" rx="120" ry="28" fill="none" stroke="var(--sand)" stroke-width="4"/>'
    boss = _person(200, 262, "var(--red)", 1.15, arm=True)
    bub1 = f'<g><ellipse cx="62" cy="76" rx="24" ry="19" fill="var(--paper)" {S}/><path d="M72 92l8 12 2-16" fill="var(--paper)" {S}/><text x="62" y="84" text-anchor="middle" font-size="24" font-weight="900" fill="var(--red)">!</text></g>'
    bub2 = f'<g><ellipse cx="338" cy="76" rx="24" ry="19" fill="var(--paper)" {S}/><path d="M328 92l-8 12-2-16" fill="var(--paper)" {S}/><text x="338" y="85" text-anchor="middle" font-size="22" font-weight="900" fill="var(--gold)">$</text></g>'
    return wall + ppl + table + boss + bub1 + bub2


def late_fee():
    dvd = (f'<rect x="36" y="46" width="130" height="176" rx="8" fill="var(--blue)" {S}/><circle cx="101" cy="112" r="38" fill="var(--paper)" {S}/><circle cx="101" cy="112" r="10" fill="var(--blue)" {S}/>'
           f'<rect x="56" y="170" width="90" height="10" rx="3" fill="var(--paper)"/><rect x="56" y="188" width="60" height="10" rx="3" fill="var(--paper)"/>')
    clock = f'<circle cx="168" cy="214" r="42" fill="var(--paper)" {S}/><path d="M168 214V188M168 214l20 12" fill="none" stroke="var(--red)" stroke-width="6" stroke-linecap="round"/><circle cx="168" cy="214" r="4" fill="var(--ink)"/>'
    rc = (f'<path d="M232 30H352V250l-12-10-12 10-12-10-12 10-12-10-12 10-12-10-12 10-12-10-12 10z" fill="var(--paper)" {S}/>'
          + "".join(f'<rect x="250" y="{58+i*22}" width="{70 if i%2==0 else 50}" height="8" rx="3" fill="var(--sand)"/>' for i in range(5))
          + f'<g transform="rotate(-14 292 190)"><rect x="248" y="170" width="92" height="38" rx="6" fill="none" stroke="var(--red)" stroke-width="5"/><text x="294" y="198" text-anchor="middle" font-size="24" font-weight="900" fill="var(--red)" letter-spacing="2">LATE</text></g>')
    return dvd + rc + clock + _bag(206, 262, 11)


def streaming():
    mon = (f'<rect x="120" y="40" width="240" height="150" rx="14" fill="var(--ink)" {S}/><rect x="132" y="52" width="216" height="126" rx="6" fill="var(--teal)"/>'
           f'<path d="M216 84L282 115L216 146Z" fill="var(--paper)" {S}/><path d="M240 190V222M200 224H280" {S}/>')
    wifi = "".join(f'<path d="M{300-r} {30-0} a{r} {r} 0 0 1 {2*r} 0" fill="none" stroke="var(--teal)" stroke-width="5" stroke-linecap="round" transform="translate(40 0) rotate(0)" opacity="{1.0-0.2*i}"/>' for i, r in enumerate((10, 20, 30)))
    dv = "".join(f'<g opacity="{.9-.2*i}"><rect x="{24+i*6}" y="{150-i*26}" width="70" height="20" rx="4" fill="#9AA5B1" {S}/></g>' for i in range(4))
    arr = f'<path d="M104 196 H150" stroke="var(--ink)" stroke-width="5" stroke-dasharray="2 9"/><path d="M134 182l18 14-18 14" fill="none" {S}/>'
    return mon + wifi + dv + arr + '<path d="M10 258H390" ' + S + '/>'


def kiosk():
    return (f'<rect x="130" y="26" width="140" height="232" rx="12" fill="var(--red)" {S}/><rect x="146" y="40" width="108" height="30" rx="6" fill="var(--paper)" {S}/>'
            f'<text x="200" y="62" text-anchor="middle" font-size="19" font-weight="900" fill="var(--ink)" letter-spacing="2">DVD</text>'
            f'<rect x="146" y="84" width="108" height="66" rx="6" fill="var(--teal)" {S}/><path d="M184 102l30 15-30 15z" fill="var(--paper)"/>'
            f'<rect x="146" y="164" width="108" height="18" rx="5" fill="var(--ink)"/><circle cx="200" cy="206" r="16" fill="var(--paper)" {S}/><circle cx="200" cy="206" r="4" fill="var(--ink)"/>'
            f'<rect x="146" y="232" width="108" height="14" rx="4" fill="var(--ink)" opacity=".85"/><path d="M110 260H290" {S}/>'
            + _person(78, 260, "var(--blue)", .95) + _person(322, 260, "var(--gold)", .95))



# ---------- batch 2: replaces the remaining text slides ----------
def _store(x, y, w=110, awn="var(--blue)"):
    h = w * .8
    win = "".join(f'<rect x="{x+w*fx}" y="{y+h*.52}" width="{w*.24}" height="{h*.26}" rx="2" fill="#BFE8FF" {S}/><path d="M{x+w*fx+w*.04} {y+h*.74}L{x+w*fx+w*.12} {y+h*.56}" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".85"/>' for fx in (.08, .68))
    stripes = "".join(f'<path d="M{x+w*f-3} {y}L{x+w*f-6+ (f-.5)*6} {y+h*.32}" stroke="#fff" stroke-width="{w*.07:.1f}" opacity=".7"/>' for f in (.25, .5, .75))
    return (f'<g><rect x="{x}" y="{y+h*.32}" width="{w}" height="{h*.68}" fill="var(--paper)" {S}/><path d="M{x-8} {y+h*.32}L{x+6} {y}H{x+w-6}L{x+w+8} {y+h*.32}Z" fill="{awn}" {S}/>{stripes}'
            f'<path d="M{x-8} {y+h*.32}q{w*.07} {h*.1} {w*.14} 0t{w*.14} 0t{w*.14} 0t{w*.14} 0t{w*.14} 0t{w*.14} 0t{w*.14} 0" fill="none" stroke="var(--ink)" stroke-width="2.6"/>'
            f'{win}<rect x="{x+w*.38}" y="{y+h*.55}" width="{w*.24}" height="{h*.45}" rx="2" fill="{awn}" {S}/><circle cx="{x+w*.57}" cy="{y+h*.78}" r="2.2" fill="#fff"/></g>')


def _monitor(x, y, w=150, h=100, col="var(--red)"):
    return (f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="var(--ink)" {S}/><rect x="{x+8}" y="{y+8}" width="{w-16}" height="{h-16}" rx="4" fill="{col}"/>'
            f'<path d="M{x+8} {y+8}H{x+w*.55}L{x+8} {y+h*.62}Z" fill="#fff" opacity=".22"/><circle cx="{x+w-14}" cy="{y+h-5}" r="2.4" fill="#5CF2C2"/>'
            f'<path d="M{x+w*.42} {y+h*.28}L{x+w*.64} {y+h*.5}L{x+w*.42} {y+h*.72}Z" fill="var(--paper)" {S}/><path d="M{x+w*.5} {y+h}v14" {S}/><rect x="{x+w*.28}" y="{y+h+12}" width="{w*.44}" height="7" rx="3.5" fill="var(--sand)" {S}/></g>')


def _weight(x, y, k=1.0, txt="DEBT"):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-44 90L-26 6H26L44 90Z" fill="var(--red)" {S}/><path d="M0 6V-24" {S}/><circle cx="0" cy="-28" r="7" fill="none" {S}/>'
            f'<path d="M-34 78L-22 18" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".4"/><circle cx="-30" cy="80" r="2.6" fill="#fff" opacity=".8"/><circle cx="30" cy="80" r="2.6" fill="#fff" opacity=".8"/>'
            f'<text x="0" y="66" text-anchor="middle" font-size="24" font-weight="900" fill="#fff">{txt}</text></g>')


def _clock(x, y, r=26):
    ticks = "".join(f'<path d="M{x+r*.82*__import__("math").sin(a*1.5708):.1f} {y-r*.82*__import__("math").cos(a*1.5708):.1f}l{-r*.1*__import__("math").sin(a*1.5708):.1f} {r*.1*__import__("math").cos(a*1.5708):.1f}" stroke="var(--ink)" stroke-width="2.4" stroke-linecap="round"/>' for a in range(4))
    return f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="var(--paper)" {S}/>{ticks}<circle cx="{x}" cy="{y}" r="2.6" fill="var(--ink)"/><path d="M{x} {y}V{y-r*.6}M{x} {y}l{r*.5} {r*.3}" fill="none" stroke="var(--red)" stroke-width="5" stroke-linecap="round"/></g>'


def _arrow(x1, y1, x2, y2, col="var(--ink)", dash=False):
    import math
    a = math.atan2(y2 - y1, x2 - x1); L = 16
    h = f'M{x2-L*math.cos(a-.5):.1f} {y2-L*math.sin(a-.5):.1f}L{x2} {y2}L{x2-L*math.cos(a+.5):.1f} {y2-L*math.sin(a+.5):.1f}'
    return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{col}" stroke-width="6" stroke-linecap="round" {"stroke-dasharray=\"2 11\"" if dash else ""} fill="none"/><path d="{h}" fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'


def _coin(x, y, r=20):
    return (f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="var(--gold)" {S}/><circle cx="{x}" cy="{y}" r="{r*.76}" fill="none" stroke="var(--ink)" stroke-width="1.6" opacity=".35" stroke-dasharray="2 3"/>'
            f'<text x="{x}" y="{y+r*.38}" text-anchor="middle" font-size="{r*1.1}" font-weight="900" fill="var(--ink)">$</text>'
            f'<path d="M{x-r*.62} {y-r*.15} A{r*.66} {r*.66} 0 0 1 {x-r*.12} {y-r*.66}" fill="none" stroke="#fff" stroke-width="{max(r*.12,2):.1f}" stroke-linecap="round" opacity=".9"/></g>')


def half():
    return (_monitor(24, 70, 170, 120) + '<text x="109" y="232" text-anchor="middle" font-size="26" font-weight="900" fill="var(--ink)">NETFLIX</text>'
            + '<text x="228" y="150" text-anchor="middle" font-size="46" font-weight="900" fill="var(--ink)">+</text>'
            + "".join(f'<circle cx="320" cy="{y}" r="38" fill="var(--paper)" {S}/>' for y in (52, 140, 228)) + _bag(320, 52, 17) + _clock(320, 140, 24)
            + _person(310, 244, "var(--blue)", .5) + _person(332, 244, "var(--teal)", .5))


def threat():
    return (_store(26, 130, 110) + _monitor(190, 30, 190, 130) + _arrow(200, 190, 150, 205, "var(--red)")
            + '<path d="M70 118l10-24-14 6 10-22" fill="none" stroke="var(--gold)" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>' + '<path d="M10 262H390" ' + S + '/>')


def dominoes():
    d = ""
    for i, (rot, ic) in enumerate(((0, "bag"), (14, "late"), (34, "ppl"))):
        x = 70 + i * 100
        inner = (_coin(x, 130, 16) if ic == "bag" else _clock(x, 130, 18) if ic == "late" else _person(x, 150, "var(--blue)", .4))
        d += f'<g transform="rotate({rot} {x} 240)"><rect x="{x-32}" y="70" width="64" height="170" rx="8" fill="var(--paper)" {S}/>{inner}</g>'
    d += f'<rect x="330" y="150" width="50" height="90" rx="8" fill="none" stroke="var(--red)" stroke-width="5" stroke-dasharray="8 8"/><text x="355" y="208" text-anchor="middle" font-size="40" font-weight="900" fill="var(--red)">?</text>'
    return d + '<path d="M10 242H390" ' + S + '/>'


def coinstack(variant="down"):
    st = "".join(f'<g><ellipse cx="200" cy="{240-i*24}" rx="64" ry="16" fill="var(--gold)" {S}/><rect x="136" y="{240-i*24}" width="128" height="14" fill="var(--gold)" stroke="none"/><path d="M136 {240-i*24}v14a64 16 0 0 0 128 0v-14" fill="var(--gold)" {S}/></g>' for i in range(7))
    st = "".join(f'<path d="M136 {236-i*24}v14a64 16 0 0 0 128 0v-14z" fill="var(--gold)" {S}/><ellipse cx="200" cy="{236-i*24}" rx="64" ry="16" fill="#F6C766" {S}/>' for i in range(7))
    ar = _arrow(320, 70, 320, 190, "var(--red)") if variant == "down" else _arrow(320, 190, 320, 70, "var(--teal)")
    return st + ar + _clock(78, 90, 30)


def hq():
    wins = "".join(f'<rect x="{158+c*34}" y="{54+r*34}" width="20" height="22" fill="var(--sand)" {S}/>' for r in range(5) for c in range(3))
    return (f'<rect x="140" y="30" width="130" height="222" fill="var(--paper)" {S}/>{wins}<path d="M10 254H390" {S}/>' + _arrow(284, 150, 316, 200) + _store(300, 190, 84))


def talk(variant="laugh"):
    txt, col = ("HA HA", "var(--gold)") if variant == "laugh" else ("NO.", "var(--red)")
    return (_person(110, 262, "var(--blue)", 2.2) + f'<g><ellipse cx="270" cy="96" rx="104" ry="58" fill="var(--paper)" {S}/><path d="M200 130l-24 40 50-26" fill="var(--paper)" {S}/>'
            f'<text x="270" y="110" text-anchor="middle" font-size="46" font-weight="900" fill="{col}" stroke="var(--ink)" stroke-width="2">{txt}</text></g>')


def deal():
    return (_monitor(14, 120, 110, 80) + _store(280, 110, 100) + f'<rect x="150" y="60" width="100" height="130" rx="8" fill="var(--paper)" {S}/>'
            + '<text x="200" y="116" text-anchor="middle" font-size="28" font-weight="900" fill="var(--ink)">$50M</text>' + "".join(f'<rect x="166" y="{132+i*16}" width="{68-i*10}" height="7" rx="3" fill="var(--sand)"/>' for i in range(3))
            + '<g transform="rotate(-16 200 90)"><rect x="160" y="40" width="80" height="34" rx="6" fill="none" stroke="var(--red)" stroke-width="5"/><text x="200" y="66" text-anchor="middle" font-size="24" font-weight="900" fill="var(--red)">NO</text></g>'
            + _arrow(130, 170, 150, 170) + _arrow(250, 170, 276, 170) + '<path d="M10 262H390" ' + S + '/>')


def bag_big():
    return _bag(200, 110, 62) + _person(80, 270, "var(--teal)", .9) + _person(200, 270, "var(--blue)", .9) + _person(320, 270, "var(--red)", .9) + _arrow(150, 170, 96, 214, "var(--ink)", True) + _arrow(200, 176, 200, 212, "var(--ink)", True) + _arrow(250, 170, 304, 214, "var(--ink)", True)


def door_out():
    fr = f'<rect x="60" y="40" width="120" height="212" fill="var(--blue)" {S}/><path d="M60 40L130 56V236L60 252Z" fill="var(--paper)" {S}/><rect x="60" y="30" width="120" height="14" fill="var(--ink)"/><path d="M10 254H390" {S}/>'
    mo = _bag(240, 90, 20) + _bag(300, 130, 20) + _bag(260, 190, 20) + _bag(350, 90, 16)
    ln = "".join(f'<path d="M{190+i*5} {y}h40" stroke="var(--muted)" stroke-width="4" stroke-linecap="round"/>' for i, y in enumerate((100, 150, 200)))
    return fr + ln + mo


def bank_loan():
    cols = "".join(f'<rect x="{50+i*36}" y="100" width="20" height="100" fill="var(--sand)" {S}/>' for i in range(4))
    return (f'<path d="M30 100L110 44L190 100Z" fill="var(--blue)" {S}/>{cols}<rect x="30" y="200" width="160" height="22" fill="var(--paper)" {S}/><rect x="20" y="222" width="180" height="16" fill="var(--ink)"/>'
            + _arrow(205, 150, 262, 150, "var(--ink)", True) + _coin(222, 126, 14) + _coin(246, 118, 14) + _store(270, 150, 100))


def debt_big():
    return _weight(200, 50, 1.45) + _store(120, 196, 160, "var(--blue)").replace('height="', 'height="') + '<path d="M10 276H390" ' + S + '/>'


def mail():
    return (_store(20, 150, 100) + _arrow(130, 190, 180, 190, "var(--ink)", True)
            + f'<g><rect x="190" y="170" width="70" height="50" rx="8" fill="var(--blue)" {S}/><path d="M190 176L225 200L260 176" fill="none" {S}/><path d="M225 220V262M205 262h40" {S}/><rect x="238" y="154" width="8" height="30" fill="var(--red)" {S}/></g>'
            + _arrow(270, 190, 310, 190, "var(--ink)", True) + f'<path d="M300 200L345 160L390 200Z" fill="var(--red)" {S}/><rect x="312" y="200" width="66" height="54" fill="var(--paper)" {S}/><rect x="336" y="222" width="18" height="32" fill="var(--blue)" {S}/>'
            + f'<g transform="rotate(-10 150 120)"><rect x="110" y="86" width="80" height="54" rx="6" fill="var(--paper)" {S}/><circle cx="150" cy="113" r="18" fill="var(--blue)" {S}/><circle cx="150" cy="113" r="5" fill="var(--paper)"/></g>' + '<path d="M10 262H390" ' + S + '/>')


def pricewar():
    def tag(x, y, rot, txt):
        return (f'<g transform="rotate({rot} {x} {y})"><path d="M{x-60} {y-34}H{x+30}L{x+66} {y}L{x+30} {y+34}H{x-60}Z" fill="var(--paper)" {S}/><circle cx="{x+36}" cy="{y}" r="6" fill="var(--sand)" {S}/>'
                f'<text x="{x-14}" y="{y+10}" text-anchor="middle" font-size="30" font-weight="900" fill="var(--red)">{txt}</text></g>')
    return tag(130, 100, -8, "−$") + tag(260, 190, 8, "−$") + _arrow(60, 160, 60, 240, "var(--red)") + _arrow(340, 60, 340, 130, "var(--red)")


def thumbs():
    return (f'<circle cx="150" cy="130" r="70" fill="#EBD7B0" {S}/><circle cx="126" cy="116" r="7" fill="var(--ink)"/><circle cx="174" cy="116" r="7" fill="var(--ink)"/><path d="M118 150Q150 184 182 150" fill="none" stroke="var(--ink)" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M100 270q0-70 50-70t50 70z" fill="var(--blue)" {S}/>'
            f'<g transform="translate(250 150)"><rect x="0" y="40" width="30" height="64" rx="6" fill="var(--teal)" {S}/><path d="M40 44L64 0Q84 0 80 24L74 44H110V104H40Z" fill="#EBD7B0" {S}/></g>' + _coin(340, 70, 22) + '<path d="M312 70h56" stroke="var(--red)" stroke-width="6"/>')


def seats():
    def chair(x, c):
        return (f'<g><rect x="{x-34}" y="110" width="68" height="70" rx="10" fill="var(--sand)" {S}/><rect x="{x-40}" y="170" width="80" height="22" rx="6" fill="var(--ink)"/><path d="M{x-30} 192v50M{x+30} 192v50" {S}/></g>'
                + _person(x, 175, c, .95))
    return chair(80, "var(--red)") + chair(200, "var(--blue)") + chair(320, "var(--blue)") + '<rect x="130" y="24" width="140" height="40" rx="8" fill="var(--ink)"/><text x="200" y="53" text-anchor="middle" font-size="24" font-weight="900" fill="var(--paper)" letter-spacing="3">BOARD</text><path d="M10 244H390" ' + S + '/>'


def critic():
    mega = f'<path d="M130 150L206 108V192Z" fill="var(--gold)" {S}/><rect x="112" y="136" width="28" height="28" rx="6" fill="var(--ink)"/>'
    waves = "".join(f'<path d="M{226+i*16} {150-18-i*8}Q{240+i*16} 150 {226+i*16} {150+18+i*8}" fill="none" stroke="var(--red)" stroke-width="5" stroke-linecap="round"/>' for i in range(3))
    return (_person(70, 262, "var(--red)", 1.3) + mega + waves + f'<rect x="300" y="60" width="80" height="70" rx="8" fill="var(--paper)" {S}/><text x="340" y="104" text-anchor="middle" font-size="28" font-weight="900" fill="var(--ink)">AD</text>'
            + _clock(340, 190, 30) + '<path d="M10 264H390" ' + S + '/>')


def bonus_cut():
    return (_bag(150, 140, 70) + '<path d="M150 70V210" stroke="var(--paper)" stroke-width="10"/>'
            + f'<g transform="translate(262 120)"><circle cx="0" cy="40" r="16" fill="none" {S}/><circle cx="0" cy="-8" r="16" fill="none" {S}/><path d="M12 32L90 -30M12 0L90 62" fill="none" {S}/></g>'
            + '<path d="M150 60V230" stroke="var(--red)" stroke-width="5" stroke-dasharray="8 9"/>')


def exitp():
    return (f'<rect x="250" y="50" width="110" height="200" fill="var(--paper)" {S}/><rect x="262" y="62" width="86" height="176" fill="var(--blue)" {S}/><rect x="262" y="20" width="86" height="26" rx="5" fill="var(--teal)" {S}/>'
            '<text x="305" y="40" text-anchor="middle" font-size="18" font-weight="900" fill="#fff">EXIT</text>'
            + _person(120, 262, "var(--blue)", 1.4) + f'<rect x="150" y="196" width="56" height="42" rx="4" fill="#C9A66B" {S}/>' + _arrow(190, 150, 240, 150) + '<path d="M10 254H390" ' + S + '/>')


def new_boss():
    return (_store(210, 70, 170) + _person(110, 262, "var(--red)", 1.7) + f'<g transform="translate(60 128)"><circle cx="0" cy="0" r="14" fill="none" stroke="var(--gold)" stroke-width="6"/><path d="M12 0H52M40 0v14M28 0v10" stroke="var(--gold)" stroke-width="6" stroke-linecap="round" fill="none"/></g>'
            + f'<rect x="250" y="246" width="90" height="12" rx="3" fill="var(--teal)" {S}/>' + '<path d="M10 262H390" ' + S + '/>')


def inherit():
    return _weight(70, 120, 1.1) + _person(200, 262, "var(--red)", 1.2) + _monitor(270, 60, 120, 85) + '<path d="M10 264H390" ' + S + '/>'


def down_chart():
    bars = "".join(f'<rect x="{50+i*80}" y="{250-h}" width="56" height="{h}" rx="6" fill="{c}" {S}/>' for i, (h, c) in enumerate(((190, "var(--sand)"), (150, "var(--gold)"), (100, "var(--red)"), (56, "var(--red)"))))
    return bars + _arrow(40, 40, 340, 150, "var(--red)") + '<path d="M30 252H380" ' + S + '/>'


def kiosk_row():
    def k(x, y, s=1.0):
        return (f'<g transform="translate({x} {y}) scale({s})"><rect x="0" y="0" width="52" height="96" rx="6" fill="var(--red)" {S}/><rect x="8" y="10" width="36" height="28" rx="3" fill="var(--teal)" {S}/><rect x="8" y="48" width="36" height="8" rx="2" fill="var(--ink)"/><circle cx="26" cy="74" r="8" fill="var(--paper)" {S}/></g>')
    return "".join(k(20 + i * 74, 40 + (i % 2) * 30, 1.0) for i in range(5)) + '<path d="M10 200H390" ' + S + '/>' + "".join(k(50 + i * 100, 168 - 0, .01) for i in range(0)) + _coin(200, 240, 18)


def scale():
    left = _store(46, 112, 70) + f'<path d="M50 118L40 100H122L112 118" fill="none" {S}/>'
    right = f'<g transform="translate(298 40) scale(.5)"><rect x="0" y="0" width="52" height="96" rx="6" fill="var(--red)" {S}/><rect x="8" y="10" width="36" height="28" rx="3" fill="var(--teal)" {S}/><rect x="8" y="48" width="36" height="8" rx="2" fill="var(--ink)"/></g>'
    return (f'<path d="M200 70V250M130 252H270" {S}/><g transform="rotate(-9 200 70)"><path d="M70 70H330" {S}/>'
            f'<path d="M70 70L40 150H100Z M330 70L300 150H360Z" fill="var(--paper)" {S}/></g>'
            f'<g transform="translate(0 38)">{left}</g>' + _coin(54, 214, 16) + _coin(92, 220, 16) + right + f'<circle cx="200" cy="64" r="12" fill="var(--gold)" {S}/>')


def auction():
    return (f'<rect x="60" y="210" width="140" height="28" rx="6" fill="var(--sand)" {S}/><g transform="rotate(-28 130 120)"><rect x="60" y="100" width="130" height="40" rx="8" fill="var(--gold)" {S}/><rect x="110" y="140" width="22" height="90" rx="6" fill="#C9A66B" {S}/></g>'
            + _store(250, 100, 120) + '<g transform="rotate(-10 310 74)"><rect x="262" y="42" width="96" height="40" rx="6" fill="var(--red)" stroke="var(--ink)" stroke-width="4"/><text x="310" y="72" text-anchor="middle" font-size="26" font-weight="900" fill="#fff">SOLD</text></g>' + '<path d="M10 270H390" ' + S + '/>')


def trophy():
    return (f'<path d="M130 50H270V120Q270 190 200 196Q130 190 130 120Z" fill="var(--gold)" {S}/><path d="M130 70H90Q90 130 134 140M270 70H310Q310 130 266 140" fill="none" {S}/><path d="M200 196V230M150 240H250" {S}/><rect x="140" y="230" width="120" height="22" rx="5" fill="var(--ink)"/>'
            f'<rect x="160" y="76" width="80" height="54" rx="6" fill="var(--red)" {S}/><path d="M190 90L218 103L190 116Z" fill="var(--paper)"/>')


def shield():
    return (f'<path d="M200 30L330 70V160Q330 230 200 268Q70 230 70 160V70Z" fill="var(--teal)" {S}/><path d="M200 50L312 84V160Q312 218 200 250Q88 218 88 160V84Z" fill="var(--paper)"/>'
            + _coin(140, 130, 22) + f'<rect x="178" y="106" width="44" height="54" rx="5" fill="var(--sand)" {S}/>' + _person(262, 170, "var(--blue)", .7) + _person(284, 170, "var(--red)", .7))


def magnify():
    return (f'<rect x="60" y="40" width="170" height="220" rx="10" fill="var(--paper)" {S}/>' + "".join(f'<rect x="80" y="{66+i*28}" width="{130 if i%2==0 else 100}" height="9" rx="4" fill="var(--sand)"/>' for i in range(7))
            + f'<circle cx="250" cy="140" r="64" fill="rgba(255,255,255,.55)" stroke="var(--ink)" stroke-width="8"/><path d="M296 186L350 244" stroke="var(--ink)" stroke-width="16" stroke-linecap="round"/>' + _coin(250, 140, 24))


def fork():
    return (f'<rect x="188" y="60" width="24" height="200" rx="6" fill="#C9A66B" {S}/><path d="M40 90H180L204 112L180 134H40Z" fill="var(--teal)" {S}/><path d="M360 160H220L196 182L220 204H360Z" fill="var(--red)" {S}/>'
            '<text x="110" y="122" text-anchor="middle" font-size="30" font-weight="900" fill="#fff">ADAPT</text><text x="290" y="192" text-anchor="middle" font-size="30" font-weight="900" fill="#fff">…?</text><path d="M10 262H390" ' + S + '/>')


def caution():
    return (f'<path d="M200 30L350 250H50Z" fill="var(--gold)" {S}/><text x="200" y="210" text-anchor="middle" font-size="120" font-weight="900" fill="var(--ink)">!</text>'
            + _weight(76, 150, .55) + _clock(326, 196, 26))

ART = {"storefront": storefront, "cash_out": cash_out, "boardroom": boardroom, "late_fee": late_fee, "streaming": streaming, "kiosk": kiosk,
       "half": half, "threat": threat, "dominoes": dominoes, "coinstack": coinstack, "hq": hq, "talk": talk, "deal": deal, "bag_big": bag_big, "door_out": door_out,
       "bank_loan": bank_loan, "debt_big": debt_big, "mail": mail, "pricewar": pricewar, "thumbs": thumbs, "seats": seats, "critic": critic, "bonus_cut": bonus_cut,
       "exit": exitp, "new_boss": new_boss, "inherit": inherit, "down_chart": down_chart, "kiosk_row": kiosk_row, "scale": scale, "auction": auction, "trophy": trophy,
       "shield": shield, "magnify": magnify, "fork": fork, "caution": caution}


def art(name, variant=None, label=None):
    fn = ART[name]
    if name == "storefront":
        inner = fn(*(x for x in (variant, label) if x))
    elif name in ("coinstack", "talk"):
        inner = fn(variant) if variant else fn()
    else:
        inner = fn()
    return f'<svg class="art" viewBox="0 0 400 290" xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Sans,Liberation Sans,sans-serif">{inner}</svg>'
