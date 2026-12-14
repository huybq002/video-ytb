# Phân tích video đã dựng & hướng nâng cấp

Phân tích dựa trên khung hình thật của `why-blockbuster-really-died` (long EN/VI, Short EN/VI) sau lần mở rộng lên 21 cảnh / 68 beat.

## Đã thấy tốt
- Nền kem + icon phẳng dễ đọc, nhất quán; phụ đề không khung, chữ mực đậm có viền kem, từ đang đọc tô đỏ.
- Hình đổi mỗi 1–2 câu (beat dài nhất ~9 s) → không còn slide đứng yên lâu.
- Mọi con số đều có dòng nguồn ngay trên khung hình.

## Điểm yếu (xếp theo tác động tới retention)
1. **Không có âm thanh nền / SFX.** Chỉ có giọng đọc → cảm giác "slideshow". Ưu tiên cao nhất.
2. **Chuyển cảnh là cắt cứng.** Beat đổi hình đột ngột; chưa có chuyển động vào/ra của từng phần tử (icon trượt vào, số đếm tăng dần).
3. **Quá nhiều slide `stat` (chữ to + icon).** Dù có icon, loại này lặp lại nhiều, dễ thấy "mass-produced" (rủi ro monetization theo CLAUDE.md).
4. **Chưa có ảnh/tư liệu thật.** Sandbox chặn Wikimedia nên toàn bộ là minh họa. Bản chạy trên máy bạn nên thêm ảnh PD/CC có `credit` (báo cũ, logo không dùng, cảnh phố...) xen kẽ minh họa.
5. **Độ dài 5,9 phút** (<8 phút để chèn mid-roll). Mở rộng tiếp cần thêm sự kiện có nguồn, không nên độn.
6. **Phụ đề phụ (dòng VI) nhỏ, màu xám** → khó đọc trên mobile.
7. **Hook 15 s đầu** vẫn là slide số liệu tĩnh; nên mở bằng một câu hỏi/mâu thuẫn mạnh + hình đổi nhanh (mỗi 2–3 s).
8. **Kênh nhận diện:** chưa có intro/outro ngắn, chưa có thanh chương (chapter) hay tiến độ.

## Đề xuất nâng cấp (từ rẻ đến tốn công)
| # | Việc | Công | Ghi chú |
|---|---|---|---|
| A | Bed nhạc nền nhẹ -20 dB + ducking theo giọng | Thấp | Dùng nhạc CC0/PD có credit; ffmpeg `sidechaincompress` |
| B | SFX nhỏ (whoosh khi đổi beat, "ding" khi hiện số) | Thấp | Thư viện SFX CC0, chèn theo `beat_times()` |
| C | Crossfade 0,2–0,3 s giữa beat (xfade) | Thấp-TB | Cần chỉnh lại thời lượng trong `render.py` |
| D | Hoạt ảnh trong từng beat: icon slide/pop, số đếm tăng, thanh chạy (CSS animation → quay nhiều frame bằng Playwright) | TB | Tốn thời gian render; chỉ áp cho beat quan trọng |
| E | Thêm loại visual mới: bản đồ, biểu đồ đường theo thời gian, "mock" tiêu đề báo (tự vẽ, không dùng báo thật), cảnh cửa hàng đóng cửa | TB | Giảm lặp `stat` |
| F | Chèn ảnh PD/CC thật + `credit` (chạy `tools/assets.py` trên máy có internet đầy đủ) | TB | Tuân thủ luật "mọi ảnh phải có credit" |
| G | Mở hook: câu hỏi + 3 beat nhanh trong 15 s đầu | Thấp | Chỉnh `script.json` cảnh 1 |
| H | Chapter marker trong mô tả + thanh tiến độ mảnh dưới đáy | Thấp | `package` tự sinh timestamp từ beat |
| I | Ghi chú nội dung: mỗi video đổi cấu trúc (so sánh, đếm ngược, hỏi–đáp) | – | Tránh "mass-produced" |

---
## Cập nhật lần 2 (nền trang trí + Short đầy đủ)
- **Nền trang trí:** thêm lớp `deco` trong `tools/vpipe/scenes.py`: các vệt màu mềm (vàng/hồng), khung nét đứt, chấm nhỏ, và biểu tượng điện ảnh/thuê phim (cuộn phim, vé, bắp rang, clapper, đĩa) mờ ~17%, tất cả vẽ SVG gốc, không dùng logo thật. Vị trí được chọn theo hash của từng cảnh nên các khung không giống hệt nhau.
- **Short đầy đủ:** `short.json` giờ là bản **~2 phút 45 giây (498 từ, 31 beat)**, kể trọn câu chuyện: hook → phí trả muộn là trụ cột → 905,6 triệu USD bằng nợ vay → bỏ phí trả muộn → cuộc chiến phòng họp → Netflix vượt lên → phá sản → kết luận → CTA sang video dài. Bản ngắn cũ (36 s) giữ lại ở `short_teaser.json` để thử A/B.
- Giới hạn schema Short nâng từ 140 lên 560 từ (≈3 phút, mức tối đa của YouTube Shorts); `shorts_seconds` trong `channel.json` là 35–180.
- Sửa bố cục: sơ đồ 3 nút ở khung dọc nay xếp thành 3 thẻ ngang thay vì cột cao tràn khung; thanh biểu đồ quá ngắn đưa nhãn ra ngoài thanh.

## Rủi ro cần theo dõi với Short dài
1. **Cannibalization:** nếu Short đã kể trọn câu chuyện, người xem có thể không cần xem video dài. Cách giảm: Short giữ kết luận và con số chính nhưng bỏ chi tiết (Total Access, Redbox, streaming 2007, các nguồn phụ) để video dài vẫn có giá trị riêng. Theo dõi tỉ lệ bấm "Related video" và retention của Short trong 7 ngày đầu; nếu CTR sang video dài thấp, quay lại `short_teaser.json`.
2. Short >60 s thường giữ chân thấp hơn; cần xem biểu đồ retention ở Studio để cắt bớt cảnh ít người xem.
