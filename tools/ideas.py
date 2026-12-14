#!/usr/bin/env python3
"""Idea backlog with a transparent score. ideas/backlog.json is the single source of truth.
  python tools/ideas.py add --title "..." --angle "..." --demand 1-5 --evergreen 1-5 --sourceable 1-5 --visual 1-5 --risk 1-5 [--proof URL]
  python tools/ideas.py list           # ranked
  python tools/ideas.py pick           # prints the top 'new' idea and marks it 'in_progress'
  python tools/ideas.py done SLUG
score = 3*demand + 2*evergreen + 2*sourceable + 1*visual - 3*risk   (max 35, risk = policy/legal/ copyright risk)
"""
import json, argparse, re, datetime
from pathlib import Path

F = Path("ideas/backlog.json")


def load():
    return json.loads(F.read_text()) if F.exists() else []


def save(x):
    F.parent.mkdir(exist_ok=True)
    F.write_text(json.dumps(x, indent=1))


def slug(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")[:48]


def score(i):
    return 3 * i["demand"] + 2 * i["evergreen"] + 2 * i["sourceable"] + i["visual"] - 3 * i["risk"]


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="c", required=True)
    a = sp.add_parser("add")
    a.add_argument("--title", required=True)
    a.add_argument("--angle", default="")
    a.add_argument("--proof", default="")
    for k in ("demand", "evergreen", "sourceable", "visual", "risk"):
        a.add_argument(f"--{k}", type=int, required=True, choices=range(1, 6))
    sp.add_parser("list")
    sp.add_parser("pick")
    d = sp.add_parser("done")
    d.add_argument("slug")
    n = ap.parse_args()
    b = load()
    if n.c == "add":
        s = slug(n.title)
        if any(i["slug"] == s for i in b):
            raise SystemExit(f"duplicate: {s}")
        i = {k: getattr(n, k) for k in ("title", "angle", "proof", "demand", "evergreen", "sourceable", "visual", "risk")}
        i.update(slug=s, status="new", added=datetime.date.today().isoformat())
        i["score"] = score(i)
        b.append(i)
        save(b)
        print(f"added {s} score={i['score']}")
    elif n.c == "list":
        for i in sorted(b, key=lambda i: -i["score"]):
            print(f"{i['score']:>3} [{i['status']:<11}] {i['slug']}  - {i['title']}")
    elif n.c == "pick":
        c = sorted([i for i in b if i["status"] == "new"], key=lambda i: -i["score"])
        if not c:
            raise SystemExit("no new ideas; run /daily-research")
        c[0]["status"] = "in_progress"
        save(b)
        print(json.dumps(c[0], indent=1))
    elif n.c == "done":
        for i in b:
            if i["slug"] == n.slug:
                i["status"] = "published"
        save(b)


if __name__ == "__main__":
    main()
