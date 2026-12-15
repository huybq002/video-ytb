# QA — why-blockbuster-really-died (2026-12-14) — VERDICT: **FAIL (1 gate), ship only after fix**
| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Facts traceable | PASS* | Every figure in narration appears in research.md with URL. Removed unverified "in-store swaps"/"years of head start" claims in QA. *Medium-confidence rows (16% late fees, Icahn role, Antioco bonus, peak stores) are attributed/hedged in narration; open the primary links before publishing. |
| 2 | Originality / sameness | PASS (weak evidence) | Own thesis, 5 visual types, hedged "our reading". Only one video exists, so cross-video template repetition can't be tested yet. |
| 3 | Policy | PASS | No advice/predictions, no real-person voice/likeness, no AI persona. Disclosure note in upload_*.md. TTS here is Piper (test voice) — final must use edge-tts/ElevenLabs and disclose synthetic voice. |
| 4 | Rights | PASS | No images, no music. One short attributed quote ("That didn't happen."). |
| 5 | Technical | PASS | 1920x1080/30fps (long), 1080x1920 (short), H.264+AAC, 0 silences >1.5s; frames reviewed (EN+VI sheets, short frames). |
| 6 | Retention | **FAIL** | Hook OK; ending OK. But **16/16 long scenes run 17–26 s on a single static visual** (rule: ≤12 s). Short passes (max 9.6/10.9 s). |

## Fix required (not done in this run)
Split each long scene into 2–3 beats of ≤10 s with a changing visual (progressive bullet reveal, stat -> comparison, chart build-up). Needs a `beats` feature in the renderer (visual list timed by sentence) — next task.

## Other human attention
- VI narration/subtitles are my translation: needs native review (numbers/terms).
- Long is ~4.6 min with Piper; with edge-tts expect ~5.5–6 min. Below the 8–10 min target because only verified facts were used; extending needs more researched beats, not padding.
- Piper voices are robotic; re-render with `provider: edge` on your machine.
- Thumbnail uses a text label "BLOCKBUSTER" (no logo). Add a licensed/own image later for CTR.

---
## Re-check after turn 3 (illustrated cream theme, beats, VieNeu)
- Retention: **PASS (measured)** — longest single visual 9.2 s (long EN), 9.0 s (long VI), 8.1 s (Short EN), 7.8 s (Short VI). Long = 50 beats, Short = 7 beats.
- Caveat: EN audio in the sandbox builds was Piper (edge-tts is unreachable here). Real edge voice is slower, so beats may reach ~10 s. Re-render on your machine and re-measure.
- VI audio = VieNeu preset "Thiện Minh". Not listened to by a human yet — listen before upload.
- VI translation is machine-written: needs a native read.
- Visuals are original SVG illustrations/pictograms (Wikimedia blocked in sandbox), so no third-party image credits are needed.
- Medium-confidence facts (see research.md): ~16% late-fee figure, Icahn's role, peak store count, $1.0–1.47B debt range.
- Length 4.7 min (below the 8–10 min mid-roll target) because only verified facts were used.
- Not uploaded or published; human review required.

---
## Re-check after turn 4 (expanded long video, caption box removed)
- Long video expanded 16 -> 21 scenes, 50 -> 68 beats, 831 -> 1,045 words (~5.9 min). New facts #16-#21 in research.md; #20 and #21 are Medium confidence (excerpts only) — open the 8-K/10-K and Redbox source before publishing.
- Longest beat: 8.9 s (EN, Piper) / 9.1 s (VI VieNeu). Re-measure with real edge-tts.
- Captions: no background box; ink text + cream halo, current word in accent red.
- Still under the 8-minute mid-roll mark. Minor: a small label can touch the caption on one Short frame (around "offered to sell itself").

---
## Re-check after turn 5 (decorated background, full-length Short)
- Short is now the full 3-minute recap (498 words, 31 beats, ~165 s; under the 180 s Shorts cap). Old 36 s cut kept as `short_teaser.json`.
- Narration reuses long-video scenes already sourced; no new facts. Short has the CTA scene and funnel instructions in `upload_short.md`.
- Risk: the Short may cannibalise the long video (see docs/04-video-analysis.md). Watch Studio retention/CTR.
- Short EN audio = Piper (edge-tts unavailable here); VI = Thanh Binh (VieNeu), unreviewed by ear.

---
## Re-check after turn 6 (audio + transitions)
- Music beds and SFX are original procedural audio (own work, no credit needed). Not auditioned by ear in the sandbox; only loudness/peaks measured.
- Beat crossfades 0.3 s; the new image lands up to ~0.3 s after the narration boundary (offset = boundary). Minor.
- If any third-party music is added later, it needs a credit in the upload description.

---
## Re-check after turn 7 (hook + illustrations)
- New 4-beat hook ("Nine thousand stores. Six years later, bankrupt. Everyone blames Netflix. But Blockbuster paid its shareholders almost a billion dollars."): sourced ($905.6M, 10-Q) and consistent with long-video scenes. Fast punch-in zoom, 0.12 s zoom transitions, bass hit SFX per beat.
- Six composed illustrations (tools/vpipe/illus.py) replace several text slides; all original, no real logos.
- Competitor study of @nqs.kinhte in docs/05-nqs-kinhte-analysis.md (public metadata and cover frames only).
- Still Piper EN / unreviewed VI voices; no real photos.

## Re-check: text slides replaced by illustrations (batch 2)
- ~35 remaining stat/list/quote slides now use composed original SVG art (`tools/vpipe/illus.py`, own work, no third-party images). No figures changed; every number still traces to `script.json.sources`.
- Rebuilt 4 variants; validate OK; frames reviewed on contact sheets. Not auditioned by ear. EN voice still Piper placeholder (edge-tts blocked in sandbox).
- By design still data slides: timeline, bars, flows, grids, donut, line chart, maps.

## Re-check: Remotion animation layer + finance background
- Beats now render via Remotion (`tools/remotion`, docs/06-animation-remotion.md): 7 entrance styles, 6 camera moves, assemble/count-up/draw-on, 12 transitions. Durations unchanged; no content/figure changes.
- Background decorations switched to finance motifs (coin, banknote, bars, trend, bank, card, %, coin stack). Own work.
- Frames reviewed on contact sheets only; motion smoothness and audio not judged by ear/eye in real time.

## Re-check: scene transitions + SFX
- Curtain transitions on scene cuts; animation-synced SFX (all original/procedural, no third-party audio). Loudness −17.0 (EN) / −19.9 (VI) LUFS, peak ≤ −0.9 dBFS. Not auditioned by ear.

## Re-check: bright palette + more detailed illustrations
- Palette moved from cream/sepia to a bright clean look (sky/white base with yellow/mint/pink/violet glows; vivid blue/mint/coral/gold). Objects have gradient fills + specular shine; people got faces/hair/collars; stores got windows/awning stripes; monitors/coins/clocks got glare/ticks. All own work.
- 4 variants rebuilt; frames reviewed on contact sheets only.

## Fix: hook layout + EN subtitles
- 16:9 hook (cover) no longer overflows the frame / overlaps captions (smaller art + headline in landscape); hook beat transition changed from zoomin to a quick slide.
- EN videos now carry English captions only (VI sub-line is opt-in via `"bilingual_subs": true`).
