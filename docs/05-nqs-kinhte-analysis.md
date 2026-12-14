# Phân tích kênh TikTok @nqs.kinhte ("Người Quan Sát")

Dữ liệu lấy ngày 2026-12-14 từ trang công khai của kênh (143 video gần nhất, số liệu theo `yt-dlp --flat-playlist`) và ảnh bìa (khung hình đầu) của 12 video. Chỉ là dữ liệu công khai; không tải video, không có retention/analytics nội bộ. Số liệu "views" là tại thời điểm lấy, video mới còn đang tăng nên các tháng gần đây bị thấp hơn thực tế.

## Hồ sơ
- Tên: Người Quan Sát, đã xác minh, link bio nguoiquansat.vn (kênh của một tòa soạn/tổ chức), danh mục TikTok "Finance & Investing".
- ~1,17 triệu follower, 17,2 triệu like, 644 video, tạo tài khoản 02/2023, ngôn ngữ vi.
- 143 video gần nhất trải 18/04–14/12/2026, **~0,6 video/ngày** (khoảng 4 video/tuần).

## Con số chính (143 video)
| Chỉ số | Giá trị |
|---|---|
| Views trung vị | **206.500** (trung bình 287K, p90 507K, cao nhất 3,4 triệu) |
| Độ dài trung vị | **241 giây (~4 phút)**, khoảng 2:19–5:26 |
| Like/view (trung vị) | 4,4% |
| Save/view | 0,23% |
| Share/view | 0,27% |
| Comment/view | 0,03% |

Độ dài ít ảnh hưởng views: <180 s trung vị 254K (11 video), 180–220 s 151K, 220–260 s 202K, ≥260 s 223K. Kết luận: **video dài 3–5 phút vẫn đạt tốt trên TikTok** nếu chủ đề đúng, tức là một Short/TikTok kể trọn câu chuyện (~2:45 như bản của chúng ta) là hợp lý.

## Chủ đề thắng / thua (trung vị views)
Top: "Bạn có đang rơi vào tình trạng này?" 3,4M, "Takashimaya là gì?" 2,1M, "Tiki – chuyện gì đã xảy ra với thương hiệu này?" 1,6M, "Cách 'thay tên đổi họ' kim cương bạc tỷ" 1,4M, "Trà sữa 7k, tin được không?" 1,2M, "Nếu 1 USD = 30.000 VNĐ: chuyện gì sẽ xảy ra?" 1,1M, "Chi phí cơ hội" 1,1M, "Bẫy sở hữu kỳ nghỉ" 736K.

- **Thắng:** câu chuyện thương hiệu/doanh nghiệp quen thuộc và đời thường (Tiki, Takashimaya, trà sữa, lạm phát lối sống, bẫy sản phẩm), tình huống giả định ("Nếu 1 USD = 30.000đ"), khái niệm kinh tế giải thích bằng ví dụ ("chi phí cơ hội").
- **Thua:** địa chính trị/vĩ mô quốc tế (Mỹ–Trung–Nga, Iran/Bahrain: trung vị chỉ ~54K so với ~214K còn lại), tin tức nóng phụ thuộc thời sự (Warren Buffett qua đời, dự báo của The Economist), và chuỗi nhiều phần (phần 1/2/3 ~34K).
- Tiêu đề có dấu `?` hơi thấp hơn (164K so với 218K); tiêu đề có chữ số thấp hơn (153K so với 208K). "Chuyện gì…" ổn nhưng không vượt trội (183K). Tức là **không có công thức tiêu đề thần kỳ**; chủ đề và độ gần gũi quyết định nhiều hơn.
- Cẩn thận khi kết luận: mẫu nhỏ, và nhiều yếu tố khác (thuật toán, thời điểm đăng, thumbnail) chưa đo được.

## Phong cách hình ảnh (từ ảnh bìa = khung hình đầu)
Mẫu: 12 ảnh bìa (8 video top + 4 video mới nhất). Không lưu ảnh của kênh vào repo vì thuộc bản quyền của họ.
1. **Khung nền tối, xám/đen có họa tiết**, chữ trắng đậm + **một từ khóa tô màu** (vàng/cam/đỏ) ở trên và dưới một **vật thể/hình trung tâm**: "text sandwich".
2. **Hình trung tâm là vật thể cụ thể và dễ nhận ra:** logo thương hiệu (Tiki, Takashimaya), ly trà sữa, kim cương, ngôi nhà, cuốn sách, tờ bìa tạp chí, đống tiền đặt trên bản đồ Việt Nam. Rất ít slide chữ trơn.
3. **Bản đồ và infographic dữ liệu** (bản đồ Việt Nam kèm "hơn 1 triệu tỷ đồng", biểu đồ bong bóng OpenAI/NVIDIA/AWS với số tiền).
4. **Mở bằng câu hỏi-tò mò ngay khung đầu**: "Vậy chuyện gì đã xảy ra với Tiki?", "Làm thế nào một ly trà sữa lại có thể bán với giá chỉ 7.000 đồng?", "Nếu 1 USD = 30.000 VNĐ?". Chữ chiếm gần cả khung, đọc được trong 1–2 giây.
5. Bố cục dọc 9:16 đầy khung; người thật xuất hiện ở một số video (ví dụ chi phí cơ hội) nhưng phần lớn là hình minh họa/tư liệu.

## So với video của chúng ta (Blockbuster)
| | @nqs.kinhte | Video của ta | Việc cần làm |
|---|---|---|---|
| Khung đầu | Câu hỏi + vật thể trung tâm, chữ to | Lưới 91 icon + số 9.100 | Đổi sang câu hỏi lớn + hình vật thể (cửa hàng đóng cửa) ngay frame đầu |
| Hình ảnh | Ảnh thật, logo, bản đồ, infographic | Icon phẳng + vài illustration mới | Thêm minh họa cỡ lớn (đã có 6 cảnh), thêm bản đồ/đồ thị; ảnh thật có credit khi có mạng đầy đủ |
| Nền | Tối, tương phản cao | Kem sáng (do bạn chọn) | Giữ kem; học cách đặt **một từ khóa tô màu** và tương phản mạnh |
| Chữ | Tiêu đề lớn trên/dưới vật thể | Caption nhỏ dưới hình | Tăng cỡ chữ headline ở khung hook |
| Độ dài | 3–5 phút | Short 2:45, dài 5:50 | Phù hợp |
| Chủ đề | Thương hiệu quen thuộc, tình huống giả định | Case study Blockbuster | Blockbuster nằm đúng nhóm "thương hiệu từng quen thuộc" (giống Tiki) nên có tiềm năng |
| Nhịp đăng | ~4 video/tuần | 1 bộ video | Cần lịch đăng đều nếu muốn so sánh |

## Áp dụng vào pipeline (đã làm / sẽ làm)
Đã làm trong lượt này: cảnh hook mới (4 câu, 4 hình, phóng to nhanh + tiếng "hit"), 6 loại minh họa dựng sẵn (`tools/vpipe/illus.py`: cửa hàng mở/đóng, tiền ra khỏi công ty, phòng họp, phí trả muộn, streaming, máy thuê tự động) thay cho các slide chữ.
Nên làm tiếp: (1) khung đầu kiểu "text sandwich" (tiêu đề trên, vật thể giữa, từ khóa tô đỏ); (2) layout bản đồ/đồ thị và vật thể lớn; (3) tiêu đề dạng "Chuyện gì đã xảy ra với X?" cho series thương hiệu; (4) A/B giữa tiêu đề tò mò và tiêu đề số liệu; (5) tránh series nhiều phần và địa chính trị xa Việt Nam/Mỹ-Anh nếu mục tiêu là khán giả US/UK.

## Giới hạn
Không có retention, nguồn traffic, doanh thu hay nhân khẩu học. Không xem được nội dung bên trong video (chỉ metadata và bìa). Ảnh bìa thuộc về kênh gốc, chỉ xem để nghiên cứu, không lưu vào repo và không đưa vào video.

## Cập nhật: đã làm tiếp (khung đầu + bản đồ + biểu đồ)
- **Layout `cover` ("text sandwich")**: tiêu đề trên, vật thể/minh họa lớn ở giữa, câu hỏi dưới với từ khóa tô đỏ. Hook mới: "9.100 cửa hàng năm 2004 / Chuyện gì đã xảy ra với **Blockbuster**?" (`tools/vpipe/scenes.py`).
- **Layout `map`** (`tools/vpipe/maps.py`, dữ liệu Natural Earth 110m, phạm vi công cộng, lưu ở `assets/geo/`): bản đồ Mỹ ghim Dallas 1985 (History.com) và bản đồ thế giới với "7.400+ cửa hàng tại Mỹ và 20 quốc gia khác" (Form 10-K, 1/2009). Bản đồ thế giới chỉ tô Mỹ, không đánh dấu quốc gia nào khác vì nguồn không nêu tên.
- **Layout `line`**: biểu đồ đường Netflix 6M+ (3/2007, NPR) → 12,3M (cuối 2009) → 20,0M (cuối 2010), đều có nguồn; trục thời gian tỉ lệ.
- Sửa lệch số câu/số beat ở cảnh streaming 1/2007.
- Còn lại: ảnh thật có credit, thêm biểu đồ khi có thêm số liệu có nguồn, A/B tiêu đề.
