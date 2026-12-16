"""Flat illustration icons (SVG, viewBox 0 0 100 100). Original artwork, generic (no real brands/logos/people).
Colours come from CSS vars set by the layout: --ink --paper --sand --a (accent, per element) --blue --teal --gold --red."""

S = 'stroke="var(--ink)" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'
I = {}
I["store"] = f'''<rect x="14" y="42" width="72" height="44" fill="var(--paper)" {S}/>
<path d="M8 42 L16 18 H84 L92 42 Z" fill="var(--a)" {S}/>
<path d="M30 18 L26 42 M50 18 V42 M70 18 L74 42" {S} fill="none"/>
<rect x="42" y="58" width="16" height="28" fill="var(--blue)" {S}/>
<rect x="20" y="52" width="16" height="16" fill="var(--sand)" {S}/><rect x="64" y="52" width="16" height="16" fill="var(--sand)" {S}/>'''
I["dvd"] = f'''<rect x="22" y="10" width="56" height="80" rx="4" fill="var(--a)" {S}/>
<rect x="28" y="18" width="44" height="38" fill="var(--paper)" {S}/>
<circle cx="50" cy="37" r="13" fill="var(--sand)" {S}/><circle cx="50" cy="37" r="4" fill="var(--paper)" {S}/>
<path d="M32 68 H68 M32 77 H58" {S}/>'''
I["clock"] = f'''<circle cx="50" cy="50" r="38" fill="var(--paper)" {S}/><path d="M50 26 V50 L68 60" fill="none" {S}/>
<circle cx="50" cy="50" r="3" fill="var(--ink)"/><path d="M50 12 V18 M50 82 V88 M12 50 H18 M82 50 H88" {S}/>'''
I["late"] = f'''<g transform="translate(-6 4) scale(.78)">{I["dvd"]}</g><g transform="translate(40 40) scale(.55)">{I["clock"]}</g>
<circle cx="76" cy="30" r="14" fill="var(--red)" {S}/><path d="M76 22 V32 M76 36 V37" stroke="#fff" stroke-width="4" stroke-linecap="round"/>'''
I["coin"] = f'''<circle cx="50" cy="50" r="38" fill="var(--gold)" {S}/><circle cx="50" cy="50" r="28" fill="none" {S}/>
<text x="50" y="64" font-size="40" font-weight="700" text-anchor="middle" fill="var(--ink)" font-family="DejaVu Sans,sans-serif">$</text>'''
I["bag"] = f'''<path d="M36 24 Q50 4 64 24 Z" fill="var(--sand)" {S}/><path d="M40 24 H60" {S}/>
<path d="M38 26 C10 48 10 86 50 88 C90 86 90 48 62 26 Z" fill="var(--gold)" {S}/>
<text x="50" y="72" font-size="38" font-weight="700" text-anchor="middle" fill="var(--ink)" font-family="DejaVu Sans,sans-serif">$</text>'''
I["stack"] = "".join(f'<ellipse cx="50" cy="{78 - i * 14}" rx="32" ry="10" fill="var(--gold)" {S}/><rect x="18" y="{66 - i * 14}" width="64" height="12" fill="var(--gold)" stroke="none"/><path d="M18 {66 - i * 14} V{78 - i * 14} M82 {66 - i * 14} V{78 - i * 14}" {S}/><ellipse cx="50" cy="{66 - i * 14}" rx="32" ry="10" fill="var(--gold)" {S}/>' for i in range(4))
I["weight"] = f'''<path d="M42 14 H58 L62 28 H38 Z" fill="var(--sand)" {S}/><path d="M30 28 H70 L84 86 H16 Z" fill="var(--a)" {S}/>
<text x="50" y="68" font-size="22" font-weight="700" text-anchor="middle" fill="#fff" font-family="DejaVu Sans,sans-serif">DEBT</text>'''
I["person"] = f'''<circle cx="50" cy="32" r="18" fill="var(--sand)" {S}/><path d="M16 90 C16 62 34 54 50 54 C66 54 84 62 84 90 Z" fill="var(--a)" {S}/>'''
I["people"] = f'''<g transform="translate(0 6) scale(.72)">{I["person"]}</g><g transform="translate(40 6) scale(.72)">{I["person"]}</g><g transform="translate(20 22) scale(.72)">{I["person"]}</g>'''
I["tower"] = f'''<rect x="26" y="10" width="48" height="80" fill="var(--paper)" {S}/>''' + "".join(f'<rect x="{34 + c * 16}" y="{20 + r * 14}" width="8" height="8" fill="var(--a)" {S}/>' for r in range(5) for c in range(3)) + f'<rect x="43" y="76" width="14" height="14" fill="var(--blue)" {S}/>'
I["monitor"] = f'''<rect x="10" y="14" width="80" height="56" rx="5" fill="var(--paper)" {S}/><rect x="16" y="20" width="68" height="44" fill="var(--a)" {S}/>
<path d="M44 30 L62 42 L44 54 Z" fill="#fff" {S}/><path d="M36 86 H64 M50 70 V86" {S}/>'''
I["doc"] = f'''<path d="M22 8 H62 L80 26 V92 H22 Z" fill="var(--paper)" {S}/><path d="M62 8 V26 H80" fill="none" {S}/><path d="M32 42 H70 M32 54 H70 M32 66 H58" {S}/><circle cx="64" cy="76" r="9" fill="var(--a)" {S}/>'''
I["closed"] = f'''<path d="M50 4 V20" {S}/><rect x="12" y="20" width="76" height="52" rx="6" fill="var(--red)" {S}/>
<text x="50" y="52" font-size="19" font-weight="700" text-anchor="middle" fill="#fff" font-family="DejaVu Sans,sans-serif">CLOSED</text><path d="M20 62 H80" stroke="#fff" stroke-width="2"/>'''
I["down"] = f'''<path d="M10 24 L36 50 L52 34 L88 72" fill="none" stroke="var(--red)" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M88 46 V74 H60" fill="none" stroke="var(--red)" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'''
I["up"] = f'''<path d="M10 76 L36 50 L52 66 L88 28" fill="none" stroke="var(--teal)" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M88 54 V26 H60" fill="none" stroke="var(--teal)" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'''
I["x"] = '<circle cx="50" cy="50" r="38" fill="var(--red)"/><path d="M34 34 L66 66 M66 34 L34 66" stroke="#fff" stroke-width="9" stroke-linecap="round"/>'
I["check"] = '<circle cx="50" cy="50" r="38" fill="var(--teal)"/><path d="M32 52 L45 65 L70 36" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
I["bank"] = f'''<path d="M10 36 L50 12 L90 36 Z" fill="var(--a)" {S}/><path d="M22 44 V76 M42 44 V76 M62 44 V76 M82 44 V76" {S} stroke-width="7"/><rect x="10" y="80" width="80" height="10" fill="var(--sand)" {S}/>'''
I["gavel"] = f'''<rect x="18" y="20" width="44" height="22" rx="4" transform="rotate(-30 40 31)" fill="var(--a)" {S}/><path d="M50 44 L84 82" {S} stroke-width="8"/><rect x="12" y="84" width="46" height="8" rx="2" fill="var(--sand)" {S}/>'''
I["arrowfrom"] = f'''<path d="M18 50 H70 M52 30 L74 50 L52 70" fill="none" {S} stroke-width="6"/>'''

I["camera"] = f'''<rect x="8" y="30" width="84" height="56" rx="8" fill="var(--a)" {S}/><path d="M30 30 L36 18 H58 L64 30" fill="var(--a)" {S}/>
<circle cx="50" cy="58" r="19" fill="var(--paper)" {S}/><circle cx="50" cy="58" r="11" fill="var(--ink)"/><circle cx="46" cy="54" r="3.5" fill="#fff"/><circle cx="80" cy="42" r="4" fill="var(--paper)"/>'''
I["film"] = f'''<rect x="22" y="14" width="56" height="74" rx="6" fill="var(--gold)" {S}/><rect x="30" y="24" width="40" height="28" rx="3" fill="var(--paper)" {S}/>
<circle cx="50" cy="38" r="7" fill="var(--red)"/><path d="M32 66 H68 M32 77 H56" {S}/>'''
I["phone"] = f'''<rect x="28" y="6" width="44" height="88" rx="8" fill="var(--a)" {S}/><rect x="33" y="16" width="34" height="64" rx="3" fill="var(--paper)" {S}/>
<circle cx="50" cy="11" r="2.4" fill="var(--paper)"/><path d="M38 70 l8 -12 7 8 5 -5 6 9" fill="none" {S}/>'''
I["printer"] = f'''<rect x="26" y="10" width="48" height="30" fill="var(--paper)" {S}/><rect x="10" y="36" width="80" height="38" rx="8" fill="var(--a)" {S}/>
<rect x="24" y="62" width="52" height="28" fill="var(--paper)" {S}/><path d="M32 72 H68 M32 80 H58" {S}/><circle cx="78" cy="48" r="3" fill="var(--paper)"/>'''
I["pill"] = f'''<g transform="rotate(-40 50 50)"><rect x="12" y="32" width="76" height="36" rx="18" fill="var(--paper)" {S}/><path d="M50 32 H70 a18 18 0 0 1 0 36 H50Z" fill="var(--a)" {S}/></g>'''
I["tape"] = f'''<rect x="8" y="22" width="84" height="56" rx="6" fill="var(--a)" {S}/><rect x="18" y="32" width="64" height="26" rx="4" fill="var(--paper)" {S}/>
<circle cx="34" cy="45" r="7" fill="var(--sand)" {S}/><circle cx="66" cy="45" r="7" fill="var(--sand)" {S}/><path d="M24 70 H76" {S}/>'''
I["pixel"] = "".join(f'<rect x="{12+c*19}" y="{12+r*19}" width="19" height="19" fill="{"var(--a)" if (r+c)%2==0 else "var(--paper)"}" stroke="var(--ink)" stroke-width="2"/>' for r in range(4) for c in range(4))
I["cal"] = f'''<rect x="12" y="18" width="76" height="72" rx="8" fill="var(--paper)" {S}/><rect x="12" y="18" width="76" height="22" rx="8" fill="var(--a)" {S}/><path d="M30 10 V26 M70 10 V26" {S}/>
<text x="50" y="76" font-size="26" font-weight="700" text-anchor="middle" fill="var(--ink)" font-family="DejaVu Sans,sans-serif">?</text>'''


def svg(name, accent="var(--blue)", size="100%", extra=""):
    inner = I[name]
    return f'<svg viewBox="0 0 100 100" width="{size}" height="{size}" style="--a:{accent};{extra}" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'
