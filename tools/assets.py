#!/usr/bin/env python3
"""Find + download licensed images from Wikimedia Commons (no key). Records license/credit for script.json.
  python tools/assets.py "Blockbuster Video store" projects/<slug>/img --n 4
Prints JSON lines: {"path","credit"} -> paste into scene visual {type:image,path,credit}.
Only accepts public-domain / CC0 / CC-BY / CC-BY-SA (credit REQUIRED in description). Reject everything else.
"""
import sys, json, re, argparse, urllib.parse, urllib.request
from pathlib import Path

OK = re.compile(r"public domain|pd|cc0|cc[- ]by(-sa)?", re.I)
UA = {"User-Agent": "video-ytb-assets/0.1 (educational channel tooling)"}


def api(**p):
    p.update(format="json", action="query")
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p)
    return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query"); ap.add_argument("outdir"); ap.add_argument("--n", type=int, default=4)
    a = ap.parse_args()
    out = Path(a.outdir); out.mkdir(parents=True, exist_ok=True)
    r = api(generator="search", gsrsearch=a.query + " filetype:bitmap", gsrnamespace=6, gsrlimit=20,
            prop="imageinfo", iiprop="url|extmetadata|size", iiurlwidth=1920)
    got = 0
    for pg in sorted(r.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 99)):
        ii = (pg.get("imageinfo") or [{}])[0]
        md = ii.get("extmetadata", {})
        lic = md.get("LicenseShortName", {}).get("value", "")
        if not OK.search(lic) or ii.get("width", 0) < 1200:
            continue
        artist = re.sub("<[^>]+>", "", md.get("Artist", {}).get("value", "unknown"))
        name = re.sub(r"[^A-Za-z0-9]+", "_", pg["title"].split(":", 1)[-1])[:60] + ".jpg"
        dest = out / name
        dest.write_bytes(urllib.request.urlopen(urllib.request.Request(ii["thumburl"], headers=UA), timeout=60).read())
        print(json.dumps({"path": str(dest), "credit": f"{artist}, {lic}, Wikimedia Commons ({ii['descriptionurl']})"}))
        got += 1
        if got >= a.n:
            break
    if not got:
        sys.exit("no licensed images found; try another query or supply your own")


if __name__ == "__main__":
    main()
