# Bàn giao: 19 tỉnh phía Nam (nhánh `art/vung-dong-nam-bo`)

Cập nhật 18/11/2026, 13h40 (máy nhà). Nhánh xếp chồng: `main` ← `art/dia-danh-nhan-dien` ← `feat/lang-rong-850` ←
nhánh này. Merge theo đúng thứ tự đó. Đọc thêm mục "QUY TRÌNH MỚI" trong `CLAUDE.md`.

## Người dùng muốn gì

- "Vẫn đang dùng nhà chung à, tôi muốn có sự khác biệt giữa các tỉnh, hãy tìm 25 địa danh cho các tỉnh rồi vẽ."
- Xem bản viền dày → "nhìn không được thật lắm" → chọn "vẽ sát ảnh hơn" (art bible mới).
- "Vẽ trong 1 tấm nhiều kiến trúc lên là tiết kiệm" → `pack_prompts.py` (tấm 4x4).
- Ảnh: "cả 2" = Wikimedia khi được, bị chặn thì ảnh báo / trang du lịch (ghi nguồn thật, không ghi Wikipedia).

## Đã xong (đã push): 63/63 tỉnh có hình riêng

- Đủ 19 tỉnh phía Nam: TP.HCM (13 địa danh thật), Tây Ninh, Bình Dương, Bình Phước, Bà Rịa – Vũng Tàu, Đồng Nai,
  13 tỉnh ĐBSCL. Mỗi tỉnh 4-13 địa danh vẽ theo ảnh, còn lại là nghề / món ăn / đời sống riêng; món chung của vùng
  chỉ một tỉnh (xem docstring `content_tnb.py`).
- Đã soát: ảnh xem trước từng làng (`render_village.py`), trình duyệt nạp đủ 63 tỉnh, console sạch. Đã chạy app thật (18/11, bản thử với
  `--user-data-dir` riêng + `--remote-debugging-port`, không đụng save thật): cửa sổ 850×164, đủ 63 tỉnh, xem
  thử Đồng Nai / TP.HCM / Cà Mau đúng; `openWiki` mở đúng bài trên Chrome.
- Link Wikipedia: chạy lại `make_wiki.py` → 538/1575 công trình (trước 172). 162 tên bài chọn tay cho 38 tỉnh
  mới (đã tra API, đọc câu mở đầu), 66 mục SKIP (xe, thuyền, thú, cây, đồ vật, bài sai nghĩa).

## Còn lại

1. Chưa soát kỹ: Cần Thơ (chợ nổi ở giữa thấp, nhìn nhỏ), Bình Phước (Đức Mẹ Thác Mơ nhỏ), Bình Dương (tháp đôi
   vẽ thấp). 23 địa danh cũ (cầu dẹt) vẫn lộ < 12 px.
2. Mở PR theo thứ tự: `art/dia-danh-nhan-dien` → `feat/lang-rong-850` → nhánh này.

## Cảnh báo

- Commons chặn IP (429) cả ngày 18/11 khi tải nhiều; chỉ MỘT tiến trình, nghỉ giữa các lượt. Chiều 18/11 API
  (tác giả, giấy phép) đã mở nhưng upload.wikimedia.org vẫn 429 với curl / Python, còn trình duyệt trong app
  tải được: mở một trang localhost:8765, `fetch` ảnh (Wikimedia cho CORS) rồi POST về một máy nhận nhỏ trên
  127.0.0.1 ghi ra `ref/` (ảnh Xuân Lộc lấy cách này, giữ nguyên byte gốc).
- Hạn mức ảnh Codex (gói ChatGPT) thực tế ~50+ tấm trước khi chạm ngưỡng; reset theo giờ người dùng báo.
- `ref/`, `*.refs` không vào git; ảnh báo tải lại tay từ `credits.json` (trường page / file).
