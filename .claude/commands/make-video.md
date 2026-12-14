---
description: Turn one idea into a rendered video (script -> assets -> build -> thumbnails -> package)
argument-hint: [idea-slug] (default: top new idea)
---
Produce a video for idea: $ARGUMENTS (if empty run `python tools/ideas.py pick`; else read the idea from `ideas/backlog.json`).
Follow `docs/03-workflow.md` section B. Obey CLAUDE.md hard rules. Stop and report if a gate fails.

1. mkdir `projects/<slug>/`. **Research**: WebSearch + WebFetch for ≥5 reliable sources (company filings, major outlets, academic/official data). Write `projects/<slug>/research.md`: fact | number | source URL | confidence. Resolve conflicts between sources explicitly.
2. **Thesis + outline**: one-sentence thesis; hook (first 15s: concrete surprising fact + promise), 5–7 beats, payoff. Target 8–10 min (≈1,200–1,500 words) for long-form unless told otherwise. Write it to `outline.md`.
3. **script.json**: scenes ≤90 words each, spoken English (contractions, short sentences, numbers written as spoken words in narration, e.g. "sixteen percent"). Choose visual types deliberately — mix stat/compare/card/image/html; use `html` for charts/timelines (write a self-contained 1920x1080 HTML file in `projects/<slug>/html/`). Add `sources`, `description`, `tags`, `thumbnail`. Run `PYTHONPATH=. python -m tools.vpipe validate projects/<slug>` and fix errors.
4. **Assets**: `python tools/assets.py "<query>" projects/<slug>/img --n 3` for historical/real-world images; copy credits into scenes. If none found, use a non-image visual rather than an unlicensed image.
5. **Build**: `PYTHONPATH=. python -m tools.vpipe build projects/<slug>`. Then extract 5+ frames spread over the video with ffmpeg and view them; fix clipped text/overlaps and rebuild (cache re-renders only changed scenes).
6. **Package**: `PYTHONPATH=. python -m tools.vpipe package projects/<slug>`; view `thumb_a.jpg`/`thumb_b.jpg`; improve text/contrast if weak. Title ≤60 chars, curiosity + specificity, no clickbait the video can't pay off.
6b. If bilingual/Short requested (languages ["en","vi"], format 9:16): write `short.json` as a SEPARATE teaser (hook stat -> 2 more teasers -> `*_cta` scene pointing to the long video; <=140 words), build all variants: `--lang en|vi` x `--script script.json|short.json`. Never just cut the long video into a Short. Use `VPIPE_TTS=piper` + `PIPER_VOICE_EN/VI` only when edge-tts is unreachable (tests).
7. Run `/qa-video <slug>`. Then report: duration, scene count, sources count, QA result, what needs human attention. Do not upload.
