"""script.json validation. Keep strict: fail early, with messages Claude Code can act on."""
import re

VISUALS = {"title", "card", "stat", "quote", "image", "html", "compare"}


def validate(s: dict) -> list[str]:
    err = []
    for k in ("title", "slug", "scenes"):
        if k not in s:
            err.append(f"missing top-level '{k}'")
    if err:
        return err
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{2,60}", s["slug"]):
        err.append("slug must be lowercase-kebab, 3-61 chars")
    if not isinstance(s["scenes"], list) or len(s["scenes"]) < 3:
        err.append("need at least 3 scenes")
        return err
    ids = set()
    words = 0
    for i, sc in enumerate(s["scenes"]):
        p = f"scene[{i}]"
        sid = sc.get("id")
        if not sid or sid in ids:
            err.append(f"{p}: missing or duplicate id")
        ids.add(sid)
        n = sc.get("narration", "").strip()
        if not n:
            err.append(f"{p}: empty narration")
        words += len(n.split())
        if len(n.split()) > 90:
            err.append(f"{p}: narration >90 words; split it (visuals must change every ~8-12s)")
        if "vi" in s.get("languages", []) and not sc.get("narration_vi", "").strip():
            err.append(f"{p}: languages includes 'vi' but narration_vi is empty")
        v = sc.get("visual", {})
        t = v.get("type")
        if t not in VISUALS:
            err.append(f"{p}: visual.type must be one of {sorted(VISUALS)}")
        if t == "image" and not v.get("path"):
            err.append(f"{p}: image visual needs 'path'")
        if t == "html" and not (v.get("path") or v.get("html")):
            err.append(f"{p}: html visual needs 'path' or 'html'")
        if t == "image" and not v.get("credit"):
            err.append(f"{p}: image visual needs 'credit' (license/attribution) - no unlicensed images")
    s["_words"] = words
    if s.get("format") == "9:16":
        total = sum(len(sc.get("narration", "").split()) for sc in s["scenes"])
        if total > 140:
            err.append(f"short narration is {total} words; keep <=140 (~55s)")
        if not s.get("funnel", {}).get("long_slug"):
            err.append("short needs funnel.long_slug (the long video it feeds)")
        if "cta" not in s["scenes"][-1].get("id", ""):
            err.append("last scene of a short must have id containing 'cta' (funnel to the long video)")
    if not s.get("sources"):
        err.append("'sources' missing: every factual claim must be traceable (list URLs)")
    return err
