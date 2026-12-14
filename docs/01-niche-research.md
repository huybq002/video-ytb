# 1. Chọn ngách: ổn định view + kiếm tiền + dễ lên trend (US/UK, English, AI-made)

> Ngày research: 2026-12-14. Số CPM bên dưới lấy từ blog của các hãng công cụ (Fliki, vidIQ, Opus...) — **không phải số chính thức của YouTube**, các nguồn còn mâu thuẫn nhau. Dùng để *xếp hạng tương đối*, không dùng để lập kế hoạch tài chính.

## 1.1 Ràng buộc quan trọng nhất: chính sách monetization (đọc trước khi chọn ngách)

Kênh AI hiện **không bị cấm**, nhưng bị loại khỏi kiếm tiền nếu rơi vào "inauthentic content". Theo báo chí tóm tắt bản làm rõ tháng 7/2026 (TechCrunch, Tubefilter), có 3 nhóm không được monetize:

1. **Generic / repetitive** – hàng loạt video na ná nhau, slideshow cùng một kiểu thuyết minh, AI voice đọc không có góc nhìn/bình luận riêng.
2. **Unsatisfying / off-putting** – nội dung chất lượng thấp, gây khó chịu.
3. **AI persona ở chủ đề nhạy cảm** – nhân vật AI đưa lời khuyên tài chính / y tế / pháp lý.

Review theo **cả kênh**, không theo từng video. Dùng AI để brainstorm, viết kịch bản, làm thumbnail, dựng đều được; cái bị phạt là "đẻ hàng loạt, ít đóng góp gốc".
⚠️ Chưa đọc được trang chính thức của YouTube (chỉ qua báo) → trước khi đầu tư lớn, đọc https://support.google.com/youtube/answer/1311392 .

**Hệ quả thiết kế (đã đưa vào tool):**
- Mỗi video phải có **góc phân tích riêng + dẫn nguồn** (schema bắt buộc `sources`).
- **Không** làm "AI host khuyên đầu tư/sức khỏe". Làm *phân tích/case study/lịch sử*, không khuyên cá nhân hoá.
- Đa dạng format & visual giữa các video (không lặp 1 template y hệt) — mục `/qa-video` kiểm tra điều này.
- Bật khai báo "altered/synthetic content" khi dùng cảnh/giọng thực tế do AI tạo.

## 1.2 Điều kiện kiếm tiền — "nhanh" thực tế là gì
- YPP cần ngưỡng sub + giờ xem (mức hiện hành: kiểm tra trên YouTube Studio; từng có tầng 500 sub cho tính năng fan-funding, 1.000 sub + 4.000 giờ cho quảng cáo). **Không có đường "nhanh" cho AdSense**, thường 2–6 tháng nếu đăng đều và có hit.
- Nhanh hơn: **affiliate / sponsor** gắn trong video (đặc biệt AI tools, SaaS) — dữ liệu vidIQ cho thấy kênh nhỏ ngách AI-tools có video affiliate 200K+ view.
- Vì vậy chiến lược: **ngách chính (evergreen, CPM cao) + 1 ngách phụ bắt trend (view nhanh, kiếm affiliate)**.

## 1.3 Dữ liệu thực từ vidIQ (3 tháng gần nhất, EN, kênh ≤50K sub, ≥200K view)
Mỗi ngách chỉ chạy được 2/4 truy vấn (hết credit vidIQ) → bằng chứng một phần.

| Ngách | Quan sát |
|---|---|
| **History/documentary "untold story"** | 8/8 video breakout từ kênh 5K–37K sub: 200K–830K view, nhiều video 12–60 phút. 2 video "Entire history of X in 12–14 min" là *AI-labeled* và vẫn đạt 236K–504K view → format ngắn gọn "history in N minutes" hoạt động với AI. Engagement thấp (0.3–0.8%) → khán giả thụ động, tốt cho watch-time. |
| **AI tools / tech explained** | Kênh 14K–43K sub đạt 200K–4.4M view; nhiều video có **affiliate deal** (Higgsfield, BytePlus, Google Gemini). Nhưng bão hoà và nhiều kênh từ IN/PK/NG → CPM audience hỗn hợp; cần lọc US/UK bằng đề tài + ngôn ngữ. |
| Personal finance, Business case study | Truy vấn **không chạy được** (hết credit). Cần chạy lại — lệnh có sẵn trong `/daily-research`. |

## 1.4 Xếp hạng ngách cho mục tiêu của bạn

Tiêu chí: ổn định view (evergreen) · CPM/khả năng kiếm tiền · dễ lên trend · hợp AI-dựng (không cần mặt/quay thật) · rủi ro policy.

| # | Ngách | View ổn định | Tiền | Trend | Hợp AI | Rủi ro policy | Ghi chú |
|---|---|---|---|---|---|---|---|
| 1 | **Business / economic-history case study** (rise & fall của công ty, "how X really makes money") | ★★★★★ evergreen, search dài hạn | ★★★★ (CPM nhóm finance/business thuộc nhóm cao theo các blog) | ★★★ bám tin tức doanh nghiệp | ★★★★ (biểu đồ, số liệu, ảnh tư liệu) | Thấp–TB (tránh khuyên đầu tư) | **Đề xuất làm chính** |
| 2 | **History / mysteries "untold story"** | ★★★★★ | ★★★ | ★★★ | ★★★★ (ảnh tư liệu public-domain, bản đồ) | Thấp (chú ý bản quyền ảnh/footage) | Bằng chứng vidIQ mạnh nhất; CPM thấp hơn #1 |
| 3 | **AI tools / tech explainers** | ★★ (hết hạn nhanh) | ★★★★ qua affiliate | ★★★★★ | ★★★★★ (màn hình, UI) | Thấp | **Ngách phụ** để bắt trend + affiliate |
| 4 | Personal finance "lời khuyên" | ★★★★ | ★★★★★ | ★★★ | ★★★ | **Cao** (AI persona + tài chính = nhóm 3 bị cấm monetize) | Tránh dạng khuyên cá nhân |
| 5 | Meditation / sleep / relaxing | ★★★★ | ★★ | ★ | ★★★★★ | **Cao** (repetitive) | Không khuyến nghị |
| 6 | Reddit stories / "true crime" kể chuyện | ★★★ | ★★ | ★★★ | ★★★★ | Cao (repetitive + off-putting) | Không khuyến nghị |

### Khuyến nghị
- **Kênh chính: Business & economic-history case studies** (8–12 phút), 2 video/tuần.
- **Ngách phụ: 1 video/tuần "AI tools"** hoặc Shorts bắt trend để nuôi tăng trưởng + affiliate.
- Lý do #1 thay vì #2: cùng độ evergreen + hợp dữ liệu/biểu đồ (khó bị coi là slideshow chung chung), CPM kỳ vọng cao hơn, và là phân tích chứ không phải lời khuyên.
- **Thử nghiệm 4 tuần trước khi cam kết:** 8 video → xem retention (>40% ở video 8–10 phút là tốt), CTR thumbnail (>5%), rồi chọn ngách thắng. Đừng tin riêng bảng này.

## 1.5 Nguồn
- [Fliki – most profitable niches](https://fliki.ai/blog/most-profitable-youtube-niches) · [vidIQ – profitable AI niches 2026](https://vidiq.com/blog/post/profitable-ai-niches-youtube/) · [Opus – 23 faceless niches](https://www.opus.pro/blog/faceless-youtube-niches-2026)  *(CPM chỉ mang tính tham khảo)*
- Policy: [TechCrunch 2026-07-20](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/) · [Tubefilter](https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/) · [Metricool](https://metricool.com/youtube-ai-content-rules-monetization/) · [YouTube help](https://support.google.com/youtube/answer/1311392)
- Dữ liệu outlier: vidIQ MCP (`vidiq_outliers`), truy vấn ngày 2026-12-14.
