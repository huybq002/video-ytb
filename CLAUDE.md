# video-ytb — English YouTube channel (US/UK), AI-assisted

Niche, rules and voice live in `channel/channel.json`. Read `docs/` for research and workflow.

## Commands
- `/daily-research` — collect signals, score ideas into `ideas/backlog.json`
- `/make-video [slug]` — idea → researched script → rendered MP4 + thumbnails
- `/qa-video <slug>` — policy/quality gate before upload
- `python -m tools.vpipe validate|build|thumb|package projects/<slug> [--script short.json] [--lang en|vi]` (repo root, `PYTHONPATH=.`)
- `python -m tools.vpipe publish projects/<slug>` — YouTube kit EN+VI (titles/description/tags/chapters/SRT) from `metadata.json`; required after every video
- `python tools/ideas.py list|pick|add|done`

## Hard rules
- Never invent facts or numbers. Every figure must trace to a URL in `script.json.sources`; if unverified, say so in narration or cut it.
- No personalised financial/medical/legal advice, no stock picks, no real-person likeness/voice cloning.
- Every image needs a `credit` (PD/CC0/CC-BY/own work). No random web images.
- **Real imagery first.** The content is factual, so every product, device, place or person named in the narration must be shown with a *real, correctly identified photograph or document scan* (Wikimedia Commons/Wikipedia/Flickr-CC/Library of Congress/NASA etc.) whenever one exists under a permitted licence (PD, CC0, CC-BY, CC-BY-SA with attribution). Inventors/key people: use a real portrait with credit. Only when no real, accurate image can be found may you fall back to an illustration, and then record the search attempt in `research.md` ("images" section) and label the art as an illustration. A real photo must match what the narration says (right model, right year); never use a lookalike. Verify licence via the Commons `extmetadata` API; put author + licence + URL in the image `credit` and the publish kit's IMAGE CREDITS. Real photos of real people appear only in factual context, never generated or altered (no AI likeness).
- Each video needs its own thesis/angle; vary visual types and structure — mass-produced sameness loses monetization.
- Do not upload or publish anything; a human does the final review/upload.
- Keep narration scenes ≤90 words; hook in the first 15 seconds; no filler intros.

## Voices & look
- EN narration: edge-tts. VI narration: VieNeu (preset voices only; never clone a real person). Offline test: `VPIPE_TTS_EN=piper PIPER_VOICE_EN=...`.
- Visuals are illustrated scenes on a cream background (see `tools/vpipe/scenes.py`); prefer diagrams/pictograms over text slides; use `beats` so the picture changes every sentence or two.
