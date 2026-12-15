# 3 & 4. Workflow hằng ngày + pipeline dựng video bằng Claude Code

```
            (mỗi sáng)                                   (mỗi video)
 /daily-research ──► ideas/backlog.json ──► /make-video ──► projects/<slug>/final.mp4 ──► /qa-video ──► upload (người duyệt)
   signals.json        (điểm số minh bạch)    outline→script→assets→build→thumb         checklist policy    Studio
```

## A. Research ý tưởng mỗi ngày — `/daily-research`
Claude Code thực hiện (xem `.claude/commands/daily-research.md`):
1. `python tools/research.py` → `ideas/<ngày>/signals.json` (Google Trends US/GB, Reddit, HN, và **YouTube outliers** nếu có `YT_API_KEY`).
2. Bổ sung bằng WebSearch (tin doanh nghiệp 48h qua, ngày kỷ niệm sắp tới) và vidIQ `outliers` / `keyword_research mode=rising` nếu còn credit.
3. Lọc: **chỉ giữ** ý tưởng có (a) bằng chứng cầu — video của kênh nhỏ đạt view lớn hoặc keyword đang lên; (b) nguồn dữ liệu tin cậy để dẫn; (c) không rơi vào danh sách cấm (`channel/channel.json → banned`).
4. Tạo 5–8 ý tưởng, chấm điểm bằng `python tools/ideas.py add ...` (công thức: `3*demand + 2*evergreen + 2*sourceable + visual − 3*risk`).
5. Viết bản tóm tắt `ideas/<ngày>/brief.md` (top 3 + lý do + góc nhìn riêng).

Chạy tự động: tạo scheduled task trên claude.ai/code hoặc `cron` gọi `claude -p "/daily-research"`. Người chỉ cần duyệt top 3 mỗi sáng (~3 phút).

## B. Dựng video từ 1 ý tưởng — `/make-video [slug]`
Các bước (có cổng kiểm tra, dừng khi lỗi):
| Bước | Việc | Cổng |
|---|---|---|
| 1 | `ideas.py pick` lấy ý tưởng điểm cao nhất | – |
| 2 | **Research sâu**: WebSearch/WebFetch, thu ≥5 nguồn, ghi số liệu + URL vào `projects/<slug>/research.md` | Mỗi con số có nguồn |
| 3 | **Outline** hook (0–15s) → 5–7 beat → payoff; chọn góc nhìn riêng (thesis) | Thesis 1 câu, không chung chung |
| 4 | **script.json** (xem schema bên dưới) | `vpipe validate` |
| 5 | Asset: `tools/assets.py` (ảnh CC/PD) và/hoặc HTML infographic do Claude viết (`visual.type=html`) | Mỗi ảnh có `credit` |
| 6 | `python -m tools.vpipe build projects/<slug>` (TTS→visual→Ken Burns→caption→concat) | ffprobe: 1080p, thời lượng đúng |
| 7 | Xem lại khung hình (trích frame bằng ffmpeg) sửa lỗi layout | Không chữ bị cắt |
| 8 | `python -m tools.vpipe package projects/<slug>` → 2 thumbnail A/B + `upload.md` (mô tả, nguồn, credit, tags) | – |
| 9 | `/qa-video` | PASS checklist |
| 9b | `python -m tools.vpipe publish projects/<slug>` → `publish/{long,short}_{en,vi}.md/.json/.srt`: 3–5 title (A/B), mô tả (hook, chapters có timestamp thật, nguồn, credit, khai báo AI), tags, hashtags, pinned comment, phụ đề SRT — từ `metadata.json` (Claude soạn; tool kiểm giới hạn YouTube + chặn số liệu không có trong script/research) | Người duyệt chọn title |
| 10 | **Người** xem, upload bằng Studio, bật khai báo synthetic nếu cần | Người duyệt cuối |

### script.json (rút gọn)
```json
{ "title": "...", "slug": "kebab-case", "description": "...", "tags": [],
  "sources": ["https://..."],
  "thumbnail": {"text_a": "2-4 words", "text_b": "...", "image": "img/x.jpg"},
  "scenes": [
    {"id": "s01", "narration": "≤90 words, ~8-12s",
     "visual": {"type": "title|card|stat|quote|compare|image|html", "...": "xem examples/demo"}} ] }
```
Visual types: `title{text,subtext}` · `stat{value,text,subtext,source_label}` · `card{text,bullets[]}` · `quote{text,subtext}` · `compare{left{title,points},right{...}}` · `image{path,credit,caption}` · `html{path|html}` (1920×1080 trang HTML do Claude viết → Playwright chụp; dùng cho biểu đồ, timeline, bản đồ).

Voice/theme đặt ở `channel/channel.json` (override trong script.json). Cache theo scene: sửa 1 cảnh chỉ render lại cảnh đó.

## B2. Song ngữ EN/VI + Short 9:16 làm "cầu nối" sang video dài
- `script.json` (dài, 16:9) và `short.json` (Short, 9:16) có chung schema. Mỗi scene có `narration` (EN) + `narration_vi`; `visual.vi{}` ghi đè chữ/HTML trên màn hình cho bản VI.
- Build 4 biến thể: `build --lang en|vi` × `--script script.json|short.json` → `out/long_en_16x9.mp4`, `long_vi_16x9.mp4`, `short_en_9x16.mp4`, `short_vi_9x16.mp4`.
  - **EN**: giọng EN + caption EN karaoke + **phụ đề VI** dòng dưới. **VI**: giọng VI + caption VI + visual VI (dùng làm bản lồng tiếng / kênh VI riêng).
- **Funnel Short → dài** (Short KHÔNG cắt từ video dài; kịch bản riêng): 3 số liệu gây tò mò → cảnh cuối `*_cta` dẫn sang video dài. Trong Studio: đặt **Related video** = video dài + pinned comment (xem `upload_short.md`). Đăng Short 24–48h *sau* video dài.
- Schema ép: Short ≤140 từ, có `funnel.long_slug`, scene cuối có id chứa `cta`.
- Lưu ý: `provider: edge` dùng `vi-VN-NamMinhNeural`; Piper chỉ là fallback offline để test.

## B3. Visual: minh họa thay vì chữ (nền kem)
- Visual mặc định là `{"type":"scene","layout":...}` (xem `tools/vpipe/scenes.py`): `title, stat, grid (pictogram: 1 icon = N đơn vị), flow (sơ đồ nút → nút), bars, versus, donut, people, quote, timeline, list`. Icon là SVG tự vẽ (`icons.py`: store, dvd, late, coin, bag, weight, people, tower, monitor, closed...), không dùng logo/thương hiệu/người thật.
- **Beats**: mỗi scene có `beats:[{n: trọng số, visual}]`; hình đổi ở ranh giới câu → không cảnh nào > ~10s trên 1 hình (schema bắt buộc ≥2 beats nếu >32 từ).
- Theme nền kem: `channel/channel.json → theme`. Caption nền tối cho dễ đọc trên nền sáng.
- Ảnh thật (archival) vẫn dùng `type:image` + `credit` (tools/assets.py, cần mạng Wikimedia).

## C. Chạy trên máy bạn
```bash
pip install -r requirements.txt && npx playwright install chromium   # html visual
export YT_API_KEY=...                                                # tuỳ chọn
claude   # rồi gõ /daily-research ; /make-video
```
Voice mặc định `edge` (cần internet bình thường). Offline: `"provider":"piper"` + `PIPER_VOICE=/path/en_US-lessac-medium.onnx`.

## D. Đã kiểm thử / chưa kiểm thử (trung thực)
- ✅ `build` end-to-end bằng giọng Piper: 4 cảnh → MP4 1080p30 H.264/AAC, caption đúng, thumbnail, `upload.md` (xem `examples/demo`).
- ✅ `validate`, cache theo scene, `ideas.py`.
- ✅ visual `html` (Playwright) đã chụp đúng 1920x1080.
- ⚠️ **Chưa chạy thật** trên sandbox (bị chặn mạng/WebSocket): `edge` TTS, `research.py` (Trends/Reddit/HN/YouTube; đã test nhánh lỗi/degrade), `assets.py` (Wikimedia). Chạy thử lần đầu trên máy bạn và báo lỗi.
- ❌ Chưa có: auto-upload, nhạc nền (đặt file vào `script.json.music`), animation Remotion.

## E. Rào chắn chất lượng/policy (tránh "inauthentic")
Mỗi video phải: có thesis riêng · ≥5 nguồn · ≥3 loại visual khác nhau · không lặp cấu trúc 100% video trước · không lời khuyên cá nhân · không giọng/mặt người thật · ảnh có credit. `/qa-video` kiểm các mục này.
