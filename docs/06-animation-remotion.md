# Animation layer (Remotion)

Before: every beat was one still PNG with a slow Ken-Burns zoom + an ffmpeg xfade. Only one motion style.

Now: each beat's illustrated HTML (`tools/vpipe/scenes.py`) is rendered by **Remotion** (React) as a short animated clip
(`tools/remotion/`). The animation is a pure function of the frame number (springs, staggers), like a normal Remotion comp.

## Pieces
- `tools/remotion/src/Beat.jsx` – the single composition `Beat`; injects the beat HTML and calls `Stage.update()` every frame.
- `tools/remotion/src/anim.js` – the motion library:
  - **Entrance presets** (rotated per beat): `pop`, `slide`, `rise`, `drop`, `tilt`, `wipe`, `flip` (spring configs smooth / bouncy / boing / slam).
  - **Per-layout motion**: illustrations *assemble* piece by piece (each SVG part springs in); icon grids pop in a wave; big numbers *slam* in and
    **count up**; bars wipe open; donut sweeps; line chart **draws on** with data points popping as the line reaches them; maps flash the
    highlighted country and drop pulsing pins; timelines/flows/lists stagger.
  - `<b>` keywords get a highlighter underline that draws on.
  - **Camera** (rotated): push, pull, pan left/right, rise, rock. **Hook** beats get a punch-in zoom, shake and a flash frame.
  - **Background**: blobs drift, finance icons float/rotate, sprinkles twinkle (parallax).
  - **Exit**: last beat of a scene fades/shrinks out so the next scene builds from clean cream.
- `tools/remotion/render.mjs` – bundles once, one browser, renders all beat clips of a build (`VPIPE_REMOTION_CONC` = parallel tabs, default 4).
- `tools/vpipe/render.py` – scene beats go through Remotion; image/Pillow beats keep the old Ken-Burns path. Between beats ffmpeg `xfade`
  now cycles 12 transition styles (circleopen, radial, slides, rectcrop, … vertical variants for 9:16).

## Use
```bash
cd tools/remotion && npm install      # once (remotion 4.0.250, uses the preinstalled Chromium)
python -m tools.vpipe build projects/<slug> [--script short.json] [--lang en|vi]
VPIPE_ANIM=kb python -m tools.vpipe build ...    # old still+zoom path (fast preview)
```
Beat clips are cached by (HTML + animation params + animation source hash); editing `tools/remotion/src/*` re-renders them.
Cost: ~9 frames/s on 4 cores (a 6-minute video ≈ 20 min). Use `VPIPE_ANIM=kb` for quick checks.

## To add a motion
Add an entry to `ENTER` (entrance), `CAMERAS` in `render.py`, or a new layout branch in `Stage.build()`/`update()`.

## Scene transitions + sound design
- Scene cuts are covered by brand-coloured **curtains** rendered in Remotion (`tin`/`tout` props): stripes, iris, slash, tiles, coins – cycled per scene boundary.
- `render.py: sfx_for_beat()` builds sound events that follow the animation: count-up ticks + coin "cha-ching" on money numbers, down/up sweeps for bad/good art, map pins, line-chart ticks, bar swell, pentatonic pops on staggered items; scene cuts get riser → thump → whoosh.
- Mix: music −14 dB sidechain-ducked, SFX −15 dB, limiter −1 dBFS (`level=disabled`). Measured −17/−20 LUFS, true peak ≤ −0.9 dBFS.
