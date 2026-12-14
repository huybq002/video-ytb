#!/usr/bin/env python3
"""Daily signal collector (stdlib only). Writes ideas/<date>/signals.json for Claude Code to turn into ideas.
Sources (each optional; failures are recorded, never fatal):
  - Google Trends daily RSS (US, GB)
  - Reddit RSS (subreddits from channel/sources.json)
  - Hacker News top stories
  - YouTube Data API v3 (needs env YT_API_KEY): 'outlier' search = recent videos in niche keywords whose
    views >> channel subscribers  -> proven demand from SMALL channels (the key signal for an AI channel)
Usage: python tools/research.py [--date YYYY-MM-DD]
"""
import json, os, sys, datetime, urllib.request, urllib.parse, xml.etree.ElementTree as ET
from pathlib import Path

UA = {"User-Agent": "Mozilla/5.0 (research-bot)"}


def get(url, timeout=20):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def rss(url, limit=25):
    root = ET.fromstring(get(url))
    out = []
    for it in list(root.iter("item"))[:limit] or list(root.iter("{http://www.w3.org/2005/Atom}entry"))[:limit]:
        t = it.findtext("title") or it.findtext("{http://www.w3.org/2005/Atom}title")
        out.append({"title": (t or "").strip()})
    return out


def trends(geo):
    return rss(f"https://trends.google.com/trending/rss?geo={geo}")


def reddit(sub):
    return rss(f"https://www.reddit.com/r/{sub}/top/.rss?t=day", 15)


def hn():
    ids = json.loads(get("https://hacker-news.firebaseio.com/v0/topstories.json"))[:20]
    return [{"title": json.loads(get(f"https://hacker-news.firebaseio.com/v0/item/{i}.json")).get("title", "")} for i in ids]


def yt(path, **p):
    p["key"] = os.environ["YT_API_KEY"]
    return json.loads(get(f"https://www.googleapis.com/youtube/v3/{path}?" + urllib.parse.urlencode(p)))


def yt_outliers(keyword, days=60, max_subs=100_000, min_views=100_000):
    after = (datetime.datetime.utcnow() - datetime.timedelta(days=days)).strftime("%Y-%m-%dT00:00:00Z")
    s = yt("search", part="snippet", q=keyword, type="video", order="viewCount", publishedAfter=after,
           regionCode="US", relevanceLanguage="en", videoDuration="medium", maxResults=25)
    ids = [i["id"]["videoId"] for i in s.get("items", [])]
    if not ids:
        return []
    vids = yt("videos", part="statistics,snippet", id=",".join(ids))["items"]
    ch = {c["id"]: c for c in yt("channels", part="statistics", id=",".join({v["snippet"]["channelId"] for v in vids}))["items"]}
    res = []
    for v in vids:
        views = int(v["statistics"].get("viewCount", 0))
        subs = int(ch[v["snippet"]["channelId"]]["statistics"].get("subscriberCount", 0) or 1)
        if views >= min_views and subs <= max_subs:
            res.append({"title": v["snippet"]["title"], "channel": v["snippet"]["channelTitle"], "views": views,
                        "subs": subs, "ratio": round(views / subs, 1), "url": "https://youtu.be/" + v["id"],
                        "published": v["snippet"]["publishedAt"][:10]})
    return sorted(res, key=lambda r: -r["ratio"])


def main():
    date = sys.argv[sys.argv.index("--date") + 1] if "--date" in sys.argv else datetime.date.today().isoformat()
    cfg = json.loads(Path("channel/sources.json").read_text())
    out, errors = {"date": date, "trends": {}, "reddit": {}, "hn": [], "yt_outliers": {}}, []

    def run(label, fn, store, key=None):
        try:
            r = fn()
            (store.__setitem__(key, r) if key else store.extend(r))
        except Exception as e:
            errors.append(f"{label}: {type(e).__name__}: {e}")

    for g in cfg["trends_geo"]:
        run(f"trends/{g}", lambda g=g: trends(g), out["trends"], g)
    for sub in cfg["subreddits"]:
        run(f"reddit/{sub}", lambda s=sub: reddit(s), out["reddit"], sub)
    run("hn", hn, out["hn"])
    if os.environ.get("YT_API_KEY"):
        for kw in cfg["yt_keywords"]:
            run(f"yt/{kw}", lambda k=kw: yt_outliers(k, **cfg.get("yt_filter", {})), out["yt_outliers"], kw)
    else:
        errors.append("yt: YT_API_KEY not set -> skipped outlier search (use WebSearch/vidIQ instead)")
    out["errors"] = errors
    d = Path("ideas") / date
    d.mkdir(parents=True, exist_ok=True)
    (d / "signals.json").write_text(json.dumps(out, indent=1))
    print(f"wrote {d/'signals.json'}  | ok: trends={len(out['trends'])} reddit={len(out['reddit'])} hn={len(out['hn'])} yt={len(out['yt_outliers'])}")
    for e in errors:
        print("  !", e)


if __name__ == "__main__":
    main()
