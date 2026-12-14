# Giọng VieNeu (preset) — nghe thử & chọn

Cùng một câu mẫu cho cả 25 giọng, file nghe thử ở `docs/voice-samples/vi/<tên>.mp3`. Chỉ dùng giọng preset, không clone giọng người thật. Kiểm tra license model trên Hugging Face trước khi dùng thương mại.

| # | Giọng (giá trị `voice`) | Giới tính | Vùng | Phong cách | File nghe thử |
|---|---|---|---|---|---|
| 1 | Adam bựa | Nam | Bắc | tự nhiên | `adam_bua.mp3` |
| 2 | Trúc Ly | Nữ | Bắc | tự nhiên | `truc_ly.mp3` |
| 3 | Thiện Minh | Nam | Bắc | kể chuyện | `thien_minh.mp3` |
| 4 | Mai Anh | Nữ | Bắc | tin tức | `mai_anh.mp3` |
| 5 | Hải Đăng | Nam | Bắc | tự nhiên | `hai_ang.mp3` |
| 6 | Thùy Dung | Nữ | Nam | tin tức | `thuy_dung.mp3` |
| 7 | Thiền Tâm Đức | Nam | Bắc | kể chuyện | `thien_tam_uc.mp3` |
| 8 | Ngọc Huyền | Nữ | Bắc | tự nhiên | `ngoc_huyen.mp3` |
| 9 | Quang Sơn | Nam | Trung | tự nhiên | `quang_son.mp3` |
| 10 | Ngọc Trân | Nữ | Trung | tự nhiên | `ngoc_tran.mp3` |
| 11 | Minh Đức | Nam | Bắc | tin tức | `minh_uc.mp3` |
| 12 | Phạm Tuyên | Nam | Bắc | tự nhiên | `pham_tuyen.mp3` |
| 13 | Thái Sơn | Nam | Nam | kể chuyện | `thai_son.mp3` |
| 14 | Xuân Vĩnh | Nam | Bắc | tự nhiên | `xuan_vinh.mp3` |
| 15 | Thanh Bình | Nam | Bắc | kể chuyện | `thanh_binh.mp3` |
| 16 | Ngọc Linh | Nữ | Bắc | kể chuyện | `ngoc_linh.mp3` |
| 17 | Đoan Trang | Nữ | Bắc | tự nhiên | `oan_trang.mp3` |
| 18 | Thục Đoan | Nữ | Nam | kể chuyện | `thuc_oan.mp3` |
| 19 | Minh Triết | Nam | Nam | tin tức | `minh_triet.mp3` |
| 20 | Mỹ Duyên | Nữ | Nam | đọc truyện | `my_duyen.mp3` |
| 21 | Quỳnh Anh | Nữ | Bắc | đọc truyện | `quynh_anh.mp3` |
| 22 | Đức Trí | Nam | Nam | đọc truyện | `uc_tri.mp3` |
| 23 | Kim Thanh | Nữ | Nam | đọc truyện | `kim_thanh.mp3` |
| 24 | Adam | Nam | Nam | tự nhiên | `adam.mp3` |
| 25 | Quốc Tuấn | Nam | Bắc | tự nhiên | `quoc_tuan.mp3` |

## Cách chọn giọng cho từng video

Mặc định kênh: `channel/channel.json` → `voices.vi.voice`. Ghi đè cho một video: thêm vào đầu `script.json` / `short.json`:

```json
"voices": {"en": {"provider":"edge","voice":"en-US-AndrewMultilingualNeural"}, "vi": {"provider":"vieneu","voice":"Thiện Minh"}}
```

Gợi ý để tránh "ngẫu nhiên": chọn 1 giọng cho video dài và 1 giọng khác cho Short (hoặc cùng một giọng nếu muốn nhận diện kênh nhất quán), rồi ghi cố định trong `channel.json`. Phong cách *kể chuyện* hợp video phân tích; *tin tức* hợp video số liệu; *đọc truyện* hợp video lịch sử/kể chuyện dài.
