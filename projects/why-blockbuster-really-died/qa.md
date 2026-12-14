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
