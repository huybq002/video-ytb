// Remotion-driven animation layer. Takes the static infographic DOM produced by tools/vpipe/scenes.py and animates it
// deterministically as a pure function of the current frame (springs, staggers, draw-on, count-up, parallax, camera).
import {spring, interpolate, Easing} from 'remotion';

const NS = 'http://www.w3.org/2000/svg';
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const eo = (x) => 1 - Math.pow(1 - clamp(x), 3);          // ease-out cubic
const eio = (x) => Easing.inOut(Easing.cubic)(clamp(x));

const SPR = {
  smooth: {damping: 18, stiffness: 140, mass: 0.9},
  bouncy: {damping: 9, stiffness: 170, mass: 0.8},
  boing: {damping: 6.5, stiffness: 130, mass: 0.9},
  slam: {damping: 11, stiffness: 240, mass: 0.9},
};
const sp = (frame, fps, delaySec, cfg = 'smooth') => {
  const f = frame - delaySec * fps;
  return f <= 0 ? 0 : spring({frame: f, fps, config: SPR[cfg]});
};

// ---- entrance presets: p = spring progress (0..1, may overshoot), i = index. Returns {o,tx,ty,s,r,clip} (vmin / deg / 0..1)
const ENTER = {
  pop:   {cfg: 'bouncy', f: (p, i) => ({s: 0.25 + 0.75 * p, o: clamp(p * 4)})},
  rise:  {cfg: 'smooth', f: (p) => ({ty: (1 - p) * 8, o: clamp(p * 2.5)})},
  slide: {cfg: 'smooth', f: (p, i) => ({tx: (i % 2 ? 1 : -1) * (1 - p) * 16, o: clamp(p * 3)})},
  drop:  {cfg: 'boing',  f: (p, i) => ({ty: -(1 - p) * 18, r: (1 - p) * (i % 2 ? 5 : -5), o: clamp(p * 6)})},
  wipe:  {cfg: 'smooth', f: (p) => ({clip: 1 - clamp(p * 1.04), o: 1})},
  tilt:  {cfg: 'bouncy', f: (p) => ({r: (1 - p) * -14, s: 0.55 + 0.45 * p, ty: (1 - p) * 5, o: clamp(p * 3)})},
  flip:  {cfg: 'smooth', f: (p) => ({sx: Math.max(0.02, p), o: clamp(p * 4), ty: (1 - p) * 3})},
};
const TEXT_OK = new Set(['rise', 'wipe', 'slide']);

const fmtNum = (el) => {
  const txt = el.textContent;
  const m = txt.match(/(\d[\d,]*(?:\.\d+)?)/);
  if (!m || el.children.length) return null;
  const raw = m[1], num = parseFloat(raw.replace(/,/g, '')), dec = (raw.split('.')[1] || '').length, comma = raw.includes(',');
  if (!comma && !dec && num >= 1900 && num <= 2100) return null;   // a year, not a quantity
  if (num <= 1) return null;
  return {pre: txt.slice(0, m.index), post: txt.slice(m.index + raw.length), num, dec, comma};
};
const showNum = (n, e) => {
  const v = n.num * e;
  let s = n.dec ? v.toFixed(n.dec) : String(Math.round(v));
  if (n.comma) { const [a, b] = s.split('.'); s = a.replace(/\B(?=(\d{3})+(?!\d))/g, ',') + (b ? '.' + b : ''); }
  return n.pre + s + n.post;
};

export class Stage {
  constructor(root) {
    this.root = root;
    this.wrap = root.querySelector('.wrap');
    this.T = [];          // entrance targets
    this.extra = {bars: [], hl: [], deco: [], donut: null, chart: null, map: null, art: null};
    this.build();
  }

  base(el) { const o = parseFloat(getComputedStyle(el).opacity); return isNaN(o) ? 1 : o; }
  add(el, kind, extra = {}) { if (el) this.T.push({el, kind, o0: this.base(el), ...extra}); }

  wrapKids(svg, filter) {
    const out = [];
    for (const k of [...svg.children]) {
      if (['defs', 'style', 'clipPath'].includes(k.tagName) || (filter && !filter(k))) continue;
      const g = document.createElementNS(NS, 'g');
      g.style.transformBox = 'fill-box'; g.style.transformOrigin = 'center';
      svg.insertBefore(g, k); g.appendChild(k); out.push(g);
    }
    return out;
  }

  build() {
    const wrap = this.wrap;
    for (const c of [...wrap.children]) {
      const cl = c.classList;
      if (c.tagName.toLowerCase() === 'svg') {
        if (cl.contains('art') || cl.contains('cvart')) { this.add(c, 'art', {pieces: this.wrapKids(c), idle: true}); }
        else if (cl.contains('map')) this.buildMap(c);
        else if (cl.contains('chart')) this.buildChart(c);
        else this.add(c, 'item');
      } else if (cl.contains('row')) { [...c.children].forEach((k) => this.add(k, 'item')); }
      else if (cl.contains('grid')) { this.add(c, 'grid', {cells: [...c.children]}); }
      else if (cl.contains('tl')) { [...c.children].forEach((k) => this.add(k, 'item')); }
      else if (cl.contains('big')) { this.add(c, 'big', {num: fmtNum(c)}); }
      else if (cl.contains('cv')) { this.add(c, 'head', {dir: cl.contains('top') ? -1 : 1}); }
      else if (['kick', 'cap', 'sub', 'h', 'h2'].some((x) => cl.contains(x))) { this.add(c, 'text'); }
      else if (c.querySelector(':scope > .li')) { [...c.children].forEach((k) => this.add(k, 'item')); }
      else if (c.querySelector('.brow')) {
        this.add(c, 'item');
        c.querySelectorAll('.bar').forEach((b) => { const nx = b.nextElementSibling; this.extra.bars.push({b, lab: nx && nx.tagName === 'B' ? nx : null}); });
      } else if (c.querySelector('svg circle[stroke-dasharray]')) {
        const ring = c.querySelector('svg circle[stroke-dasharray]');
        const [a, tot] = ring.getAttribute('stroke-dasharray').split(/\s+/).map(parseFloat);
        this.extra.donut = {ring, a, tot};
        const big = c.querySelector('.big');
        this.add(c, 'item', {num: big && fmtNum(big), numEl: big});
      } else if (cl.contains('ic')) { this.add(c, 'item', {idle: true}); }
      else this.add(c, 'item');
    }
    // number count-up inside nodes/cards
    this.counts = [];
    wrap.querySelectorAll('.node .v').forEach((el) => { const n = fmtNum(el); if (n) this.counts.push({el, n}); });
    // highlighter underline on <b> keywords
    wrap.querySelectorAll('b').forEach((b, i) => {
      b.style.backgroundImage = 'linear-gradient(transparent 62%, rgba(237,174,73,.55) 62%)';
      b.style.backgroundRepeat = 'no-repeat';
      b.style.backgroundSize = '0% 100%';
      b.style.boxDecorationBreak = 'clone';
      this.extra.hl.push(b);
    });
    // background layers
    const deco = this.root.querySelector('.deco');
    if (deco) {
      this.extra.deco = [...deco.querySelectorAll('.blob')].map((el) => ({el, k: 'blob'}))
        .concat([...deco.querySelectorAll('.dc')].map((el) => ({el, k: 'dc'})))
        .concat([...deco.querySelectorAll('.sp')].map((el) => ({el, k: 'sp', o0: this.base(el)})))
        .concat([...deco.querySelectorAll('.fc,.fb')].map((el) => ({el, k: 'fc', r0: parseFloat((el.style.transform.match(/-?[\d.]+/) || [0])[0])})))
        .concat([...deco.querySelectorAll('.rays')].map((el) => ({el, k: 'rays'})));
    }
    // punch flash overlay (hook)
    this.flash = document.createElement('div');
    this.flash.style.cssText = 'position:absolute;inset:0;background:#FFFDF6;opacity:0;pointer-events:none;z-index:50';
    this.root.appendChild(this.flash);
    this.curtain = document.createElement('div');
    this.curtain.style.cssText = 'position:absolute;inset:0;pointer-events:none;z-index:60;overflow:hidden';
    this.root.appendChild(this.curtain);
    this.cKind = null;
  }

  // ---- scene transition "curtains": brand-coloured panels sweep over the cut. q: 0 = clear, 1 = fully covered. rev = uncovering (anchor flips)
  curtainSetup(kind) {
    this.curtain.innerHTML = '';
    this.cKind = kind;
    const COL = ['#E5384F', '#F6B41E', '#17A58F', '#2F6FD0', '#1B2A41'];
    const mk = (css, i) => { const d = document.createElement('div'); d.style.cssText = css + `;position:absolute;background:${COL[i % 5]};border:0.6vmin solid #1B2A41;box-sizing:border-box`; this.curtain.appendChild(d); return d; };
    if (kind === 'stripes') this.cp = [0, 1, 2, 3, 4].map((i) => mk(`left:${i * 20 - 0.3}%;width:20.6%;top:-1%;height:102%`, i));
    else if (kind === 'iris') this.cp = [mk('left:50%;top:50%;width:260vmax;height:260vmax;margin:-130vmax 0 0 -130vmax;border-radius:50%', 4), mk('left:50%;top:50%;width:260vmax;height:260vmax;margin:-130vmax 0 0 -130vmax;border-radius:50%', 1), mk('left:50%;top:50%;width:260vmax;height:260vmax;margin:-130vmax 0 0 -130vmax;border-radius:50%', 0)];
    else if (kind === 'slash') this.cp = [mk('left:-60%;top:-60%;width:220%;height:220%', 0), mk('left:-60%;top:-60%;width:220%;height:220%', 1), mk('left:-60%;top:-60%;width:220%;height:220%', 3)];
    else if (kind === 'tiles') { this.cp = []; for (let r = 0; r < 6; r++) for (let c = 0; c < 8; c++) { const d = mk(`left:${c * 12.5 - 0.2}%;top:${r * 16.67 - 0.2}%;width:12.9%;height:17.1%`, r + c); d.dataset.r = r; d.dataset.c = c; this.cp.push(d); } }
    else if (kind === 'coins') { this.cp = []; for (let i = 0; i < 7; i++) { const d = mk(`left:${i * 14.3 - 4}%;top:50%;width:26vmin;height:26vmin;margin-top:-13vmin;border-radius:50%`, 1); d.dataset.i = i; this.cp.push(d); } }
  }

  curtainUpdate(kind, q, rev) {
    if (!kind) { this.curtain.style.display = 'none'; return; }
    if (this.cKind !== kind) this.curtainSetup(kind);
    this.curtain.style.display = q <= 0.001 ? 'none' : 'block';
    const cp = this.cp, c = (x) => clamp(x);
    if (kind === 'stripes') cp.forEach((d, i) => { const v = c(q * 1.7 - i * 0.16); d.style.transformOrigin = rev ? 'bottom' : 'top'; d.style.scale = `1 ${v}`; });
    else if (kind === 'iris') cp.forEach((d, i) => { const v = c(q * 1.5 - i * 0.2); d.style.scale = String(Math.max(v, 0.0001)); });
    else if (kind === 'slash') cp.forEach((d, i) => { const v = c(q * 1.5 - i * 0.18); d.style.rotate = '-16deg'; d.style.translate = rev ? `${(1 - v) * 110}% 0` : `${-(1 - v) * 110}% 0`; });
    else if (kind === 'tiles') cp.forEach((d) => { const v = c(q * 1.9 - (+d.dataset.r + +d.dataset.c) * 0.09); d.style.scale = String(v); d.style.rotate = `${(1 - v) * 90}deg`; });
    else if (kind === 'coins') cp.forEach((d) => { const v = c(q * 1.7 - (+d.dataset.i) * 0.1); d.style.scale = `${v * 2.6} ${v * 2.6}`; d.style.rotate = `${(1 - v) * 180}deg`; });
  }

  buildMap(svg) {
    const gs = svg.querySelectorAll(':scope > g > g');       // [base, highlight, pin, pin, ...]
    const hi = gs[1];
    const pins = [...gs].slice(2);
    [hi, ...pins].forEach((g) => { if (g) { g.style.transformBox = 'fill-box'; g.style.transformOrigin = 'center'; } });
    this.extra.map = {hi, pins};
    this.add(svg, 'item');
  }

  buildChart(svg) {
    const line = svg.querySelector('path[stroke-width="9"]');
    const area = svg.querySelector('path[opacity=".16"]');
    if (line) { line.setAttribute('pathLength', '1'); line.style.strokeDasharray = '1'; }
    const pts = [];
    const kids = [...svg.children];
    for (let i = 0; i < kids.length; i++) {
      if (kids[i].tagName === 'circle' && kids[i].getAttribute('r') === '13') {
        const g = document.createElementNS(NS, 'g');
        g.style.transformBox = 'fill-box'; g.style.transformOrigin = 'center';
        svg.insertBefore(g, kids[i]);
        [kids[i], kids[i + 1], kids[i + 2]].forEach((k) => k && g.appendChild(k));
        pts.push({g, cx: parseFloat(kids[i].getAttribute('cx'))});
      }
    }
    this.extra.chart = {line, area, pts};
    this.add(svg, 'item');
  }

  update(c) {
    const {frame, fps, durationInFrames: D, hook, exit} = c;
    const preset = ENTER[c.preset] ? c.preset : 'pop';
    const E = ENTER[preset];
    const t = frame / fps, dur = D / fps, u = clamp(t / dur);
    const d0 = c.delay ?? 0.1;
    const n = Math.max(this.T.length, 1);
    const st = clamp(0.95 / n, 0.05, 0.17);
    const seed = c.seed || 0;

    // ---------- entrances ----------
    this.T.forEach((T, i) => {
      const t0 = d0 + i * st;
      let a = {o: 1, tx: 0, ty: 0, s: 1, r: 0, sx: 1, clip: 0};
      let done = true;
      if (T.kind === 'big') {
        const p = sp(frame, fps, t0, 'slam');
        Object.assign(a, {s: 1.9 - 0.9 * p, o: clamp(p * 6), ty: (1 - p) * -2});
        if (T.num) T.el.textContent = showNum(T.num, eo((t - t0) / 0.95));
      } else if (T.kind === 'head') {
        const p = sp(frame, fps, t0, 'bouncy');
        Object.assign(a, {ty: T.dir * (1 - p) * 14, o: clamp(p * 4), s: 0.9 + 0.1 * p});
      } else if (T.kind === 'art') {
        a.o = clamp((t - t0) / 0.12);
        T.pieces.forEach((g, k) => {
          const pp = sp(frame, fps, t0 + k * Math.min(0.07, 0.8 / T.pieces.length), seed % 2 ? 'bouncy' : 'boing');
          g.style.scale = String(0.05 + 0.95 * pp);
          g.style.rotate = `${(1 - pp) * ((k + seed) % 2 ? 14 : -14)}deg`;
          g.style.translate = `0 ${(1 - pp) * (((k + seed) % 3) - 1) * 4}vmin`;
          g.style.opacity = String(clamp(pp * 5));
        });
      } else if (T.kind === 'grid') {
        T.cells.forEach((cell, k) => {
          const pp = sp(frame, fps, t0 + 0.05 + Math.min(k * 0.012, 0.9), 'bouncy');
          cell.style.scale = String(0.1 + 0.9 * pp);
          cell.style.translate = `0 ${(1 - pp) * 3}vmin`;
          cell.dataset.o = '';
          cell.style.opacity = String(clamp(pp * 4) * (cell.classList.contains('dim') ? 0.16 : 1));
        });
        a.o = 1;
      } else {
        let name = preset;
        if (T.kind === 'text' && !TEXT_OK.has(name)) name = 'rise';
        if (T.kind === 'item' && T.el.matches('.arrow,.h2') && (name === 'wipe' || name === 'tilt')) name = 'pop';
        const E2 = ENTER[name];
        const p = sp(frame, fps, t0, E2.cfg);
        Object.assign(a, E2.f(p, i));
        if (T.num && T.numEl) T.numEl.textContent = showNum(T.num, eo((t - t0 - 0.1) / 0.95));
      }
      const e = T.el;
      const idle = T.idle ? Math.sin((t * 2 * Math.PI) / 3.2 + seed) * 0.7 : 0;
      const tr = T.kind === 'art' || T.kind === 'grid' ? [0, 0] : [a.tx || 0, (a.ty || 0)];
      e.style.opacity = String((a.o ?? 1) * T.o0);
      e.style.translate = `${tr[0]}vmin ${tr[1] + (T.kind === 'art' ? 0 : idle) + (T.kind === 'art' ? idle : 0)}vmin`;
      e.style.scale = T.kind === 'art' || T.kind === 'grid' ? '1' : `${(a.s ?? 1) * (a.sx ?? 1)} ${a.s ?? 1}`;
      e.style.rotate = `${(T.kind === 'art' ? Math.sin((t * 2 * Math.PI) / 4 + seed) * 0.8 : 0) + (a.r || 0)}deg`;
      e.style.clipPath = a.clip ? `inset(-6vmin ${a.clip * 100}% -6vmin -6vmin)` : 'none';
    });

    // ---------- count-up in nodes ----------
    this.counts.forEach(({el, n}, k) => { el.textContent = showNum(n, eo((t - d0 - 0.25 - k * 0.1) / 0.9)); });

    // ---------- bars grow ----------
    this.extra.bars.forEach(({b, lab}, k) => {
      const p = clamp(sp(frame, fps, d0 + 0.3 + k * 0.14, 'smooth'));
      b.style.clipPath = `inset(-1vmin ${(1 - p) * 100}% -1vmin -1vmin)`;
      if (lab) lab.style.opacity = String(clamp((p - 0.6) * 3));
    });

    // ---------- donut sweep ----------
    if (this.extra.donut) {
      const {ring, a, tot} = this.extra.donut;
      ring.setAttribute('stroke-dasharray', `${a * clamp(sp(frame, fps, d0 + 0.2, 'smooth'))} ${tot}`);
    }

    // ---------- line chart draw-on ----------
    if (this.extra.chart) {
      const {line, area, pts} = this.extra.chart;
      const p = eio((t - d0 - 0.25) / 1.7);
      if (line) line.style.strokeDashoffset = String(1 - p);
      if (area) area.style.clipPath = `inset(0 ${(1 - p) * 100}% 0 0)`;
      const xs = pts.map((q) => q.cx), lo = Math.min(...xs), hi = Math.max(...xs) || 1;
      pts.forEach((q, k) => {
        const th = (hi === lo ? 0 : (q.cx - lo) / (hi - lo)) * 0.92;
        const pp = p >= th ? sp(frame, fps, d0 + 0.25 + 1.7 * invEio(th), 'bouncy') : 0;
        q.g.style.scale = String(0.05 + 0.95 * pp); q.g.style.opacity = String(clamp(pp * 5));
      });
    }

    // ---------- map: highlight flash + pins ----------
    if (this.extra.map) {
      const {hi, pins} = this.extra.map;
      if (hi) { const p = sp(frame, fps, d0 + 0.35, 'bouncy'); hi.style.opacity = String(clamp(p * 3)); hi.style.scale = String(0.92 + 0.08 * p); }
      pins.forEach((g, k) => {
        const p = sp(frame, fps, d0 + 0.9 + k * 0.3, 'boing');
        g.style.scale = String(0.01 + 0.99 * p); g.style.opacity = String(clamp(p * 5));
        const ring = g.querySelector('circle');
        if (ring) { const q = ((t * 0.9 + k * 0.3) % 1); ring.style.transformBox = 'fill-box'; ring.style.transformOrigin = 'center'; ring.style.scale = String(1 + q * 0.9); ring.style.opacity = String(0.4 * (1 - q)); }
      });
    }

    // ---------- highlighter ----------
    this.extra.hl.forEach((b, k) => {
      const p = clamp(sp(frame, fps, d0 + n * st + 0.2 + k * 0.18, 'smooth'));
      b.style.backgroundSize = `${p * 100}% 100%`;
    });

    // ---------- camera (applied to the content layer) ----------
    const cam = c.camera || 'push';
    let cs = 1, ctx = 0, cty = 0, cr = 0;
    const e = eio(u);
    if (cam === 'push') cs = 1 + 0.05 * e;
    else if (cam === 'pull') cs = 1.05 - 0.05 * e;
    else if (cam === 'panL') { cs = 1.04; ctx = (0.5 - e) * 2.6; }
    else if (cam === 'panR') { cs = 1.04; ctx = (e - 0.5) * 2.6; }
    else if (cam === 'rise') { cs = 1.035; cty = (0.5 - e) * 2.2; }
    else if (cam === 'rock') { cs = 1.025; cr = Math.sin(u * Math.PI * 2) * 0.5; }
    let flash = 0;
    if (hook) {                                     // punch-in + shake + flash for the opening beats
      const p = sp(frame, fps, 0, 'slam');
      cs *= 1 + (1 - p) * 0.22;
      const k = Math.exp(-t * 7);
      ctx += Math.sin(frame * 2.9) * 1.1 * k; cty += Math.cos(frame * 3.7) * 0.9 * k;
      flash = clamp(1 - frame / 5) * 0.8;
    }
    // scene transition curtains (cover at the end of a scene, uncover at the start of the next)
    let kind = null, cq = 0, rev = false;
    if (c.tout) { const q = eio((t - (dur - 0.34)) / 0.3); if (q > 0) { kind = c.tout; cq = q; rev = false; } }
    if (c.tin && t < 0.4) { const q = 1 - eio(t / 0.36); kind = c.tin; cq = q; rev = true; }
    this.curtainUpdate(kind, cq, rev);
    let eo_ = 1, es = 1;
    if (exit && !c.tout) { const q = eio((t - (dur - 0.28)) / 0.28); eo_ = 1 - q; es = 1 - 0.05 * q; cty += q * 1.2; }
    const W = this.wrap;
    W.style.scale = String(cs * es); W.style.translate = `${ctx}vmin ${cty}vmin`; W.style.rotate = `${cr}deg`; W.style.opacity = String(eo_);
    this.flash.style.opacity = String(flash);

    // ---------- background parallax ----------
    this.extra.deco.forEach(({el, k, o0}, i) => {
      const ph = i * 1.7 + seed;
      if (k === 'blob') { el.style.translate = `${Math.sin(t * 0.55 + ph) * 3}vmin ${Math.cos(t * 0.42 + ph) * 2.4}vmin`; el.style.scale = String(1 + Math.sin(t * 0.5 + ph) * 0.07); }
      else if (k === 'dc') { const q = sp(frame, fps, 0.05 + i * 0.07, 'bouncy'); el.style.rotate = `${Math.sin(t * 0.7 + ph) * 7}deg`; el.style.translate = `${Math.sin(t * 0.5 + ph) * 1.2 - (1 - q) * 6}vmin ${Math.cos(t * 0.6 + ph) * 1.6}vmin`; el.style.scale = String(0.6 + 0.4 * q); }
      else if (k === 'fc') { el.style.translate = `${Math.sin(t * 0.6 + ph) * 2.5}vmin ${Math.sin(t * 0.9 + ph * 1.3) * 3.5}vmin`; el.style.rotate = `${Math.sin(t * 0.8 + ph) * 25}deg`; el.style.scale = String(0.9 + 0.12 * Math.sin(t * 1.4 + ph)); }
      else if (k === 'rays') el.style.rotate = `${t * 2.2}deg`;
      else el.style.opacity = String((o0 ?? 0.35) * (0.45 + 0.55 * Math.sin(t * 1.8 + ph * 2) ** 2));
    });
  }
}

// inverse of eio (numeric) so dots pop exactly when the line reaches them
function invEio(y) { let lo = 0, hi = 1; for (let i = 0; i < 24; i++) { const m = (lo + hi) / 2; if (eio(m) < y) lo = m; else hi = m; } return lo; }
