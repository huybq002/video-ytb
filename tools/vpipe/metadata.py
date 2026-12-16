"""YouTube publish kit: titles / description / tags / chapters / pinned comment / SRT, in EN and VI, for the long video and the Short.

Source of truth: `projects/<slug>/metadata.json` (authored by Claude in /make-video, step 7). This module only
*assembles and checks* it -- it never invents content:
  - chapters get their timestamps from the real build durations,
  - sources / image credits are copied from script.json,
  - every number used in a title/description/comment must also appear in script.json or research.md (else the run fails),
  - YouTube limits are enforced (title <= 100 chars, description <= 5000, tags <= 500 chars total, hashtags <= 15).
Output (human uploads manually):  projects/<slug>/publish/<long|short>_<en|vi>.md + .json (+ .srt captions)

metadata.json shape:
{
 "long":  {"en": {"titles": [...], "hook": "...", "body": "...", "tags": [...], "hashtags": ["#..."], "pinned_comment": "..."}, "vi": {...}},
 "short": {"en": {...}, "vi": {...}},                 # short: description may use {LONG_URL}; hashtags should include #Shorts
 "chapters": [{"scene": "s01", "en": "The hook", "vi": "Mở đầu"}, ...]   # >= 3, first scene must be the first scene of the video
}
"""
import json, re, sys
from pathlib import Path

LANGS = ("en", "vi")
LABEL = {
    "en": {"chapters": "CHAPTERS", "sources": "SOURCES", "credits": "IMAGE CREDITS", "none": "- (no third-party images; all visuals are original illustrations/charts)",
           "disc": "Narration is AI-generated (synthetic voice). Visuals are charts and original illustrations, plus real photographs used under their open licences (credited above); no AI-generated people or footage. "
                   "The thesis is our interpretation of the sources above; figures are cited.",
           "long_cta": "Watch the full story with every source: {LONG_URL}"},
    "vi": {"chapters": "CÁC PHẦN", "sources": "NGUỒN", "credits": "NGUỒN HÌNH ẢNH", "none": "- (không dùng ảnh bên thứ ba; mọi hình minh họa/biểu đồ là tự thiết kế)",
           "disc": "Giọng đọc do AI tạo (giọng tổng hợp). Hình ảnh gồm biểu đồ, minh họa tự thiết kế và ảnh thật dùng theo giấy phép mở (ghi nguồn ở trên); không có người hay cảnh quay do AI tạo. "
                   "Luận điểm là cách chúng tôi diễn giải các nguồn ở trên; số liệu đều có dẫn nguồn.",
           "long_cta": "Xem câu chuyện đầy đủ, kèm mọi nguồn: {LONG_URL}"},
}
NUM = re.compile(r"\d[\d.,]*\d|\d")


def _digits(text):
    return {re.sub(r"[.,]", "", m) for m in NUM.findall(text)}


def _corpus(project: Path):
    parts = []
    for f in ("script.json", "short.json", "research.md"):
        if (project / f).exists():
            parts.append((project / f).read_text())
    return _digits("\n".join(parts))


def _ts(sec):
    sec = int(round(sec))
    return f"{sec // 60}:{sec % 60:02d}" if sec < 3600 else f"{sec // 3600}:{sec % 3600 // 60:02d}:{sec % 60:02d}"


def _srt_time(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def _srt(work: Path, scenes, lang):
    """Caption file from the real TTS word timings (upload in Studio -> Subtitles). Scene offsets come from the build."""
    out, n, t0 = [], 1, 0.0
    for sc in scenes:
        meta, tts = work / f"{sc['id']}.json", work / f"{sc['id']}.tts.json"
        if not (meta.exists() and tts.exists()):
            return None
        words = json.loads(tts.read_text())["words"]
        for i in range(0, len(words), 7):
            ch = words[i:i + 7]
            out.append(f"{n}\n{_srt_time(t0 + ch[0][1])} --> {_srt_time(t0 + ch[-1][2])}\n{' '.join(w[0] for w in ch)}\n")
            n += 1
        t0 += json.loads(meta.read_text())["dur"]
    return "\n".join(out)


def _chapters(work: Path, scenes, chapters, lang):
    if not chapters:
        return [], ["no chapters defined in metadata.json"]
    ids = [s["id"] for s in scenes]
    starts, t = {}, 0.0
    for sc in scenes:
        meta = work / f"{sc['id']}.json"
        if not meta.exists():
            return [], [f"not built yet for {lang}: run build first (chapter timestamps come from real durations)"]
        starts[sc["id"]] = t
        t += json.loads(meta.read_text())["dur"]
    errs, lines = [], []
    if chapters[0]["scene"] != ids[0]:
        errs.append("first chapter must start at the first scene (0:00)")
    prev = None
    for c in chapters:
        if c["scene"] not in starts:
            errs.append(f"chapter scene '{c['scene']}' not in script")
            continue
        if prev is not None and starts[c["scene"]] - prev < 10:
            errs.append(f"chapter '{c.get(lang)}' is shorter than 10s after the previous one (YouTube ignores chapters then)")
        prev = starts[c["scene"]]
        lines.append(f"{_ts(starts[c['scene']])} {c[lang]}")
    if len(lines) < 3:
        errs.append("need >= 3 chapters")
    return lines, errs


def _tags_len(tags):
    return sum(len(t) + (2 if " " in t else 0) for t in tags) + max(len(tags) - 1, 0)


def build_kit(project: Path, kind: str, lang: str, md: dict, script: dict, corpus: set, script_stem: str):
    m = md[kind][lang]
    L = LABEL[lang]
    errs, warns = [], []
    titles = m["titles"]
    if not titles:
        errs.append("no titles")
    for t in titles:
        if len(t) > 100:
            errs.append(f"title >100 chars: {t}")
        elif len(t) > (60 if kind == "long" else 70):
            warns.append(f"title long for mobile ({len(t)}): {t}")
    # chapters (long only)
    work = project / "build" / f"{script_stem}_{lang}"
    ch_lines = []
    if kind == "long":
        ch_lines, ch_err = _chapters(work, script["scenes"], md.get("chapters", []), lang)
        (warns if any("not built" in e for e in ch_err) else errs).extend(ch_err)
    # description
    src = "\n".join(f"- {u}" for u in script.get("sources", []))
    vis = [v for sc in script["scenes"] for v in ([sc["visual"]] if "visual" in sc else [b["visual"] for b in sc.get("beats", [])])]
    cred = "\n".join(sorted({f"- {v['credit']}" for v in vis if v.get("credit")})) or L["none"]
    tags_line = " ".join(m.get("hashtags", []))
    body = m["body"]
    parts = [m["hook"].strip(), "", body.strip()]
    if kind == "short":
        parts += ["", L["long_cta"]]
    if ch_lines:
        parts += ["", L["chapters"], *ch_lines]
    parts += ["", L["sources"], src, "", L["credits"], cred, "", L["disc"], "", tags_line]
    desc = "\n".join(parts).strip() + "\n"
    if len(desc) > 5000:
        errs.append(f"description {len(desc)} > 5000 chars")
    if len(m["hook"].split("\n")[0]) > 160:
        warns.append("hook line > 160 chars (only ~2 lines show before 'more')")
    tags = m.get("tags", [])
    if _tags_len(tags) > 500:
        errs.append(f"tags {_tags_len(tags)} > 500 chars")
    if len(m.get("hashtags", [])) > 15:
        errs.append(">15 hashtags (YouTube ignores all hashtags then)")
    if kind == "short" and "#Shorts" not in m.get("hashtags", []) and "#shorts" not in [h.lower() for h in m.get("hashtags", [])]:
        warns.append("Short without #Shorts hashtag")
    # numbers guard: nothing in the authored text may introduce a figure absent from script/research
    authored = "\n".join([*titles, m["hook"], body, m.get("pinned_comment", ""), *m.get("hashtags", [])])
    bad = sorted(d for d in _digits(authored) if d not in corpus)
    if bad:
        errs.append("numbers not found in script.json/research.md (invented or typo?): " + ", ".join(bad))
    return dict(titles=titles, description=desc, tags=tags, hashtags=m.get("hashtags", []), pinned_comment=m.get("pinned_comment", ""),
                chapters=ch_lines, errors=errs, warnings=warns, language=lang, kind=kind)


def publish(project: Path):
    mp = project / "metadata.json"
    if not mp.exists():
        sys.exit(f"{mp} missing: author it first (see tools/vpipe/metadata.py docstring / /make-video step 7)")
    md = json.loads(mp.read_text())
    corpus = _corpus(project)
    out = project / "publish"
    out.mkdir(exist_ok=True)
    bad = 0
    for kind, fname, stem in (("long", "script.json", "script"), ("short", "short.json", "short")):
        if kind not in md or not (project / fname).exists():
            continue
        script = json.loads((project / fname).read_text())
        for lang in LANGS:
            if lang not in md[kind]:
                continue
            kit = build_kit(project, kind, lang, md, script, corpus, stem)
            base = out / f"{kind}_{lang}"
            srt = _srt(project / "build" / f"{stem}_{lang}", script["scenes"], lang)
            if srt:
                (out / f"{kind}_{lang}.srt").write_text(srt)
            (base.with_suffix(".json")).write_text(json.dumps(kit, ensure_ascii=False, indent=2))
            flag = {"en": "English (en-US / en-GB)", "vi": "Tiếng Việt (vi)"}[lang]
            alt = "\n".join(f"{i + 1}. {t}  ({len(t)})" for i, t in enumerate(kit["titles"]))
            pin = kit["pinned_comment"] or "-"
            checks = ("\n".join(f"- ERROR: {e}" for e in kit["errors"]) + "\n" if kit["errors"] else "") + ("\n".join(f"- warn: {w}" for w in kit["warnings"]) + "\n" if kit["warnings"] else "")
            base.with_suffix(".md").write_text(
                f"# {kind.upper()} / {lang.upper()} - publish kit ({flag})\n\n"
                f"Checks: {'FAIL' if kit['errors'] else 'ok'}\n{checks}\n"
                f"## Title (use #1; others for A/B test)\n{alt}\n\n## Description (copy all)\n```\n{kit['description']}```\n\n"
                f"## Tags (comma separated, paste in Studio 'Tags')\n```\n{', '.join(kit['tags'])}\n```\n\n## Pinned comment\n{pin}\n\n"
                f"## Upload checklist (human)\n- Video language: {flag}. Subtitles: upload `{base.name}.srt` (Studio -> Subtitles -> Upload file -> With timing).\n"
                "- Altered/synthetic content question: answer honestly (synthetic voice; no realistic fake footage of real people).\n"
                + ("- Chapters: already in the description (first is 0:00).\n- Add end screen + 'Related video' = matching Short.\n- Publish the long video BEFORE its Short.\n" if kind == "long" else
                   "- Replace `{LONG_URL}` in description and pinned comment with the published long video URL; set Related video = that long video.\n- Publish 24-48h AFTER the long video.\n")
                + "- Thumbnail: see thumb_a.jpg / thumb_b.jpg (A/B test via Studio 'Test & compare' if available).\n")
            print(f"[publish] {kind}/{lang}: {'FAIL' if kit['errors'] else 'ok'}  errors={len(kit['errors'])} warnings={len(kit['warnings'])}")
            bad += bool(kit["errors"])
    (out / "README.md").write_text("# Publish kits\nOne file per video x language. Review, then upload manually.\n\n" + "\n".join(f"- {p.name}" for p in sorted(out.glob("*.md")) if p.name != "README.md") + "\n")
    return bad
