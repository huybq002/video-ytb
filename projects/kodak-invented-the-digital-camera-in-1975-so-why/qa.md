# QA — Kodak (2026-12-16)  Verdict: PASS (with human-attention items)

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Facts | PASS | Every narrated figure maps to research.md rows 1-25; 70+ firms/250+ models re-checked against the opened Wharton draft ("over 70 firms ... over 250 models"). Cut as unverified: "$60 loss per camera", "1981 study". Medium-confidence (search-snippet) figures: 54%, 145k/17k staff, $5.1B/$6.75B, -31% film Q2 2005. |
| 2 | Originality | PASS | Thesis stated (profit machine could not be switched off, not "Kodak ignored digital"). Layout-sequence similarity to Blockbuster 0.13; 14 of 23 art types new; adds versus/title/quote/donut; "myth rebuttal + three theories judged" structure. |
| 3 | Policy | PASS | No advice/predictions; no real-person voice/likeness (preset TTS voices, illustrations only); synthetic-voice disclosure in upload_script.md and publish kits. |
| 4 | Rights | PASS (real photos added) | All visuals original SVG illustrations (credited in kits); music is a procedural original bed; Polaroid CEO quote is a short attributed quotation; no copied transcripts. |
| 5 | Technical | PASS | long EN 1920x1080 30fps 391.7 s; long VI 334.3 s; Shorts 1080x1920 30fps (EN 104.1 s, VI 84.0 s); AAC audio; 0 silent gaps >1.5 s; -16.4/-16.5 LUFS; 10 evenly spaced frames on long EN show no clipping/overlap. |
| 6 | Retention | PASS (fixed) | EN hook now 14.7 s (was 16.5); longest beat 11.6 s EN / 9.9 s VI (was 13.3 s); ends on lesson/payoff. |
| 7 | Publish kit | PASS | 4 kits `Checks: ok`, errors=0 warnings=0; SRT x4; `{LONG_URL}` in both Short kits; titles match content. |

## Needs human attention
- No audio auditioned by ear; motion not judged in real time.
- VI text not reviewed by a native speaker.
- Most sources are search snippets, not opened pages (see research.md confidence column).
- Long video is 6:34 EN / 5:35 VI, below the 8-10 min target.
- Some illustrations keep English words inside the VI video (e.g. SHELVED, CHAPTER 11).
- Gender-shift claim is one researcher's interpretation, labelled "argued".
- Human does final review/upload; nothing was uploaded.

## Update: real-photo rule
- New rule in CLAUDE.md: named products/people must be shown with real licensed photos; illustration only when none exists (search logged in research.md).
- Real photos now used: Steven Sasson portrait, Sony Mavica 1981 prototype, George Eastman, Kodacolor II film, Kodak EasyShare (credits on screen + in publish kits).
- **Gap:** no openly licensed photo of the 1975 prototype exists on Commons; it is shown as a labelled illustration. A human should obtain a licensed photo (e.g. Smithsonian/Kodak) if wanted.
- Thumbnails still use icon art (no real photo yet).
