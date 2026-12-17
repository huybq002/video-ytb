# cpp-3d-styles evaluation (petergpt/cpp-3d-styles, MIT)

**What it is**: 630 numbered 3D animation "styles" + 15 longer films, each with a recipe and working C++ (software renderer, no assets/network). An agent picks a style, adapts the C++ to a new scene, renders frames, encodes MP4. ([repo](https://github.com/petergpt/cpp-3d-styles), [README](https://github.com/petergpt/cpp-3d-styles/blob/main/README.md))

**Tested here (2026-12-17)**: cloned (134 MB shallow), `styles.py find/show/extract` work; style #506 (porcelain teapot) built with clang++ and rendered: one 1024x576 frame ≈ 4 s, 72 frames ≈ 39 s on 4 cores (≈80 s for a 6-s, 144-frame clip). Looks clean and photoreal. The clip played correctly inside our pipeline with captions.

## Fit for this channel
| Use | Verdict |
|---|---|
| Metaphor B-roll / transitions (razor-and-blades, scales, profit machine, tower of film) | **Good** — Kurzgesagt-style metaphors, original footage, no licensing worries |
| Depicting a *named real* product/person (Kodak camera, Sasson) | **No** — an invented 3D lookalike breaks the real-imagery rule; use real photos |
| 3D-style thumbnails (Fern look) | Possible later: render a still of a metaphor object; not done yet |
| Replacing the current beat visuals wholesale | **No** — adapting C++ per scene is token- and time-expensive; clips are silent, 24 fps, 1024x576 (upscaled), white backgrounds |

## Integration added
- `tools/c3d.py find|show|extract|render` — wrapper around the clone (`$C3D_REPO`, default `/home/user/petergpt/cpp-3d-styles`).
- New visual type `clip` in `script.json` (`{"type":"clip","path":"clips/x.mp4","credit":"3D render adapted from cpp-3d-styles #506 (MIT, petergpt)","start":0}`): loops/trims to the beat length, fits over a blurred copy of itself, 30 fps. Validation requires `path` + `credit`. Credit flows into the publish kit like photos.
- Label 3D clips as illustrations (caption/src), keep the MIT notice in credits.

## Limits / honest notes
- Each clip needs Claude to edit C++ for the specific metaphor; budget ~1 clip per video (≈5–10 min compute incl. review), not 20.
- Clip audio is none; the pipeline mixes music/SFX as usual.
- No video yet uses a 3D clip; existing Kodak videos unchanged.
