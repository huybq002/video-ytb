---
description: Policy + quality gate before a human uploads
argument-hint: <slug>
---
QA `projects/$ARGUMENTS`. Be adversarial; output a PASS/FAIL table with evidence for each:
1. Facts: every number in narration appears in `research.md` with a source; flag any that doesn't.
2. Originality: is there a stated thesis not just a summary of one article? Compare structure/visual mix with other folders in `projects/` — fail if the same template/sequence repeats with only the topic swapped.
3. Policy: no personalised advice/predictions; no real-person voice/likeness; no sensitive-topic AI persona; synthetic-content disclosure noted in `upload.md` if realistic AI media is used.
4. Rights: every image has credit with a permitted license; music license noted; no copied transcripts. Real-imagery rule: every named product/person has a real photo unless the search is logged in research.md and the illustration is labelled; photo matches the model/year narrated.
5. Technical: `ffprobe` 1920x1080, 30fps, audio present, no silent gaps > 1.5s; check frames at 10 evenly spaced timestamps for clipped/overlapping text.
6. Retention: hook in first 15s; no scene > 12s without a visual change; ends with payoff, not "like and subscribe" padding.
7. Publish kit: `projects/$ARGUMENTS/publish/*.md` exist for long+short x en+vi with `Checks: ok`; titles not misleading vs the video; VI reads natural; Short kit links to the long video via `{LONG_URL}` placeholder; SRT present; no invented numbers.
Verdict: PASS only if all pass. List concrete fixes otherwise.
8. Craft (docs/07-style-playbook.md): outline has a metaphor map; an open loop/question roughly every 60-90 s that is paid off by the end; medium/low-confidence numbers are hedged in narration.
