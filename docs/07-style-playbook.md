# Style playbook — lessons from Kurzgesagt, Vox (Johnny Harris), Fern

These three are **YouTube channels, not code projects** — no repo to import. We borrow their *methods*, adapt what fits a one-person AI pipeline, and skip what doesn't.
Evidence level: search summaries/secondary articles only (kurzgesagt.org is not reachable from this environment, no transcripts watched). Treat details as indicative.

| Channel | What they do (per sources) | Adopted here |
|---|---|---|
| **Kurzgesagt** — [process summary](https://medium.com/@savytecharticles/animated-video-production-how-kurzgesagt-videos-are-made-and-why-they-are-so-fascinating-f2b8a8abe0a3), [Gigazine](https://www.gigazine.net/gsc_news/en/20200217-science-animation-making/) | Research from books/papers + expert vetting, a *sourcesheet* per video; script is the bottleneck; storyboard visual **metaphors** per idea; voice-over sets animation timing; ~1,200 h/video | Metaphor map in the outline; sourcesheet = `research.md` (already); narration-first timing (already); QA "claim vetting" |
| **Vox / Johnny Harris** — [style note](https://www.documentarytube.com/blog/johnny-harris-vs-vox-how-their-documentary-styles-differ/), [maps](https://aescripts.com/learn/how-johnny-harris-makes-maps) | Maps are central; archival footage + maps synced; motion graphics mixed with real footage; evidence shown on screen | `photo` layout **callout marks** (boxes + labels over a real photo/document); maps layout (already); real-imagery rule |
| **Fern** — [profile](https://cmf-fmc.ca/now-next/articles/meet-the-vancouver-brothers-behind-the-finance-and-economics-channel-2-and-20/) (weak), [review](https://www.pluggedin.com/youtube-reviews/fern/) | Investigative long-form (~21 min avg), animation to visualise events, 3D-style thumbnails, 500–1,000 h/video, influenced by Kurzgesagt/Vox | Story structure: cold open + open loops; target longer runtime; note on thumbnails (not copied) |

## Rules added to the workflow
1. **Metaphor map** (Kurzgesagt): in `outline.md`, give every beat one concrete visual metaphor or real image; no beat is "a slide of text".
2. **Show the evidence** (Vox): when a claim rests on a document/object/place, show the real photo/scan and use `marks` to point at the detail being discussed. Example: `"marks":[{"x":.62,"y":.3,"w":.36,"h":.36,"tone":"teal","label":"Floppy disk, not film"}]` (x,y,w,h = 0-1 of the image).
3. **Open loops** (Fern): cold open states a puzzle; each chapter ends by raising the next question; pay everything off in the verdict. QA: an unresolved question every ~60–90 s.
4. **Claim vetting** (Kurzgesagt): each number gets a row in `research.md` with source + confidence; anything medium/low is hedged in narration ("by one account…").
5. **Length**: current videos are 5–7 min; these channels run longer. Aim 8–10 min only when there is enough verified material — do not pad.

## Not adopted (and why)
- Hundreds of hours of hand animation / expert panels — not feasible; we compensate with real photos, callouts and tight sourcing.
- Copying Fern's thumbnail look or any channel's assets — originality + policy rules.
