---
description: Daily idea research for the channel -> scored backlog + brief
---
Run the daily idea research for this channel. Today's date: use `date +%F`.

1. Read `channel/channel.json` (niche, pillars, banned) and `ideas/backlog.json` if present (avoid duplicates).
2. Run `python tools/research.py`. Read `ideas/<today>/signals.json`; note which sources errored.
3. Supplement with WebSearch (mode standard): last 48h business/economic news (US + UK angle), upcoming anniversaries (company founding/bankruptcy/IPO dates in the next 30 days), and what small channels are getting traction on. If vidIQ tools work (check credits via `vidiq_balance` first), use `vidiq_outliers` (maxSubscribers 50000, minViews 200000, publishedWithin threeMonths, language en) and `vidiq_keyword_research mode=rising` for the niche. Don't call vidIQ if credits < 10; say so.
4. Generate 5–8 candidate ideas. For each: working title, the *angle/thesis* (what we argue that others don't), proof of demand (URL or number), source availability, visual feasibility, policy risk. Drop anything on the banned list or already in the backlog.
5. Add each with `python tools/ideas.py add --title ... --angle ... --proof ... --demand N --evergreen N --sourceable N --visual N --risk N` (1–5 scale; be strict: demand 5 requires hard evidence).
6. Write `ideas/<today>/brief.md`: top 3 ideas (title, thesis, why now, evidence links, risks), plus data-quality notes (what failed/was unavailable). Max 1 page.
7. Reply with the top 3 and ask which to produce. Do not start production.
