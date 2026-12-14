"""Composed vector illustrations (original, generic; no real brands). art(name, variant, label) -> <svg>. Colours from CSS vars."""
S = 'stroke="var(--ink)" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'


def _person(x, y, body="var(--blue)", k=1.0, arm=False):
    a = f'<path d="M{x+16*k} {y-14*k} l{22*k} {-14*k}" fill="none" {S}/>' if arm else ""
    return (f'<g><path d="M{x-20*k} {y} q0 {-30*k} {20*k} {-30*k} q{20*k} 0 {20*k} {30*k}z" fill="{body}" {S}/>'
            f'<circle cx="{x}" cy="{y-42*k}" r="{13*k}" fill="#EBD7B0" {S}/>{a}</g>')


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


ART = {"storefront": storefront, "cash_out": cash_out, "boardroom": boardroom, "late_fee": late_fee, "streaming": streaming, "kiosk": kiosk}


def art(name, variant=None, label=None):
    fn = ART[name]
    inner = fn(*(x for x in (variant, label) if x)) if name == "storefront" else fn()
    return f'<svg class="art" viewBox="0 0 400 290" xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Sans,Liberation Sans,sans-serif">{inner}</svg>'
