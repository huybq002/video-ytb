# Giọng VieNeu (preset) — danh sách được phép & blacklist

Chốt ngày 2026-12-14. Cấu hình ở `channel/channel.json` → `voices.vi.allowed` / `voices.vi.blacklist`; `tools/vpipe/tts.py` sẽ **dừng build** nếu dùng giọng ngoài danh sách. Chỉ dùng giọng preset, không clone giọng người thật.

## Giọng được giữ (9)

| # | Giọng | Giới tính | Vùng | Phong cách | File nghe thử |
|---|---|---|---|---|---|
| 1 | Adam bựa | Nam | Bắc | tự nhiên | `adam_bua.mp3` |
| 2 | Trúc Ly | Nữ | Bắc | tự nhiên | `truc_ly.mp3` |
| 3 | Thiện Minh | Nam | Bắc | kể chuyện | `thien_minh.mp3` |
| 5 | Hải Đăng | Nam | Bắc | tự nhiên | `hai_ang.mp3` |
| 8 | Ngọc Huyền | Nữ | Bắc | tự nhiên | `ngoc_huyen.mp3` |
| 14 | Xuân Vĩnh | Nam | Bắc | tự nhiên | `xuan_vinh.mp3` |
| 15 | Thanh Bình | Nam | Bắc | kể chuyện | `thanh_binh.mp3` |
| 20 | Mỹ Duyên | Nữ | Nam | đọc truyện | `my_duyen.mp3` |
| 25 | Quốc Tuấn | Nam | Bắc | tự nhiên | `quoc_tuan.mp3` |

File nghe thử: `docs/voice-samples/vi/<tên>.mp3`.

## Blacklist (16)

Mai Anh, Thùy Dung, Thiền Tâm Đức, Quang Sơn, Ngọc Trân, Minh Đức, Phạm Tuyên, Thái Sơn, Ngọc Linh, Đoan Trang, Thục Đoan, Minh Triết, Quỳnh Anh, Đức Trí, Kim Thanh, Adam

## Chọn giọng cho từng video

Mặc định: `voices.vi.voice` trong `channel/channel.json` (hiện `Thiện Minh`). Ghi đè một video: thêm `"voices": {"vi": {"provider":"vieneu","voice":"Hải Đăng"}}` vào đầu `script.json` (`allowed`/`blacklist` của kênh luôn được áp dụng, không thể ghi đè từ script).
