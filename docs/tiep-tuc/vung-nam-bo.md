# Bàn giao: 19 tỉnh phía Nam (nhánh `art/vung-dong-nam-bo`)

Cập nhật 18/11/2026, 11h30 (máy nhà). Nhánh xếp chồng: `main` ← `art/dia-danh-nhan-dien` ← `feat/lang-rong-850` ←
nhánh này. Merge theo đúng thứ tự đó. Đọc thêm mục "QUY TRÌNH MỚI" trong `CLAUDE.md`.

## Người dùng muốn gì

- "Vẫn đang dùng nhà chung à, tôi muốn có sự khác biệt giữa các tỉnh, hãy tìm 25 địa danh cho các tỉnh rồi vẽ."
- Xem bản viền dày → "nhìn không được thật lắm" → chọn "vẽ sát ảnh hơn" (art bible mới).
- "Vẽ trong 1 tấm nhiều kiến trúc lên là tiết kiệm" → `pack_prompts.py` (tấm 4x4).
- Ảnh: "cả 2" = Wikimedia khi được, bị chặn thì ảnh báo / trang du lịch (ghi nguồn thật, không ghi Wikipedia).

## Đã xong (đã push): 62/63 tỉnh có hình riêng

- 19 tỉnh phía Nam, trừ Đồng Nai: TP.HCM (13 địa danh thật), Tây Ninh, Bình Dương, Bình Phước, Bà Rịa – Vũng Tàu,
  13 tỉnh ĐBSCL. Mỗi tỉnh 4-13 địa danh vẽ theo ảnh, còn lại là nghề / món ăn / đời sống riêng; món chung của vùng
  chỉ một tỉnh (xem docstring `content_tnb.py`).
- Đã soát: ảnh xem trước từng làng (`render_village.py`), trình duyệt nạp đủ 62 tỉnh, console sạch. CHƯA chạy app thật.

## Còn lại

1. **Đồng Nai**: tấm p/r đã vẽ; chờ ảnh Commons của đình Tân Lân, nhà thờ Xuân Lộc (File đã có trong
   `noidung/dong-nai.py`). Commons mở → `fetch_refs.py landmarks_dnb dong-nai` → `make_ref_prompts.py landmarks_dnb
   dong-nai` → Codex `run_sheets.sh dong-nai` → build → `lo_dia_danh.py dong-nai --apply` → build.
   Không có ảnh → `pack_prompts.py content_dnb dong-nai --with-real` (vẽ theo mô tả).
2. **Tây Ninh**: cột biểu tượng Mộc Bài, chợ Long Hoa đang dùng hình vẽ theo MÔ TẢ (tấm a). Có ảnh Commons → vẽ lại.
3. **Credits chưa đủ**: ảnh Commons tải trước khi bị chặn (Bà Rịa – Vũng Tàu cả 8, Tây Ninh / Đồng Nai / Bình Phước
   / Bạc Liêu vài ảnh) chưa có tác giả + giấy phép → chạy lại `fetch_refs.py` khi Commons mở (backup credits.json,
   giữ các mục ảnh báo).
4. Chưa soát kỹ: Cần Thơ (chợ nổi ở giữa thấp, nhìn nhỏ), Bình Phước (Đức Mẹ Thác Mơ nhỏ), Bình Dương (tháp đôi
   vẽ thấp). 23 địa danh cũ (cầu dẹt) vẫn lộ < 12 px.
5. Chạy `make_wiki.py` cho các tỉnh mới (xem `link-wiki-cong-trinh.md`), mở PR, chạy app thật.

## Cảnh báo

- Commons chặn IP (429) cả ngày 18/11 khi tải nhiều; chỉ MỘT tiến trình, nghỉ giữa các lượt.
- Hạn mức ảnh Codex (gói ChatGPT) thực tế ~50+ tấm trước khi chạm ngưỡng; reset theo giờ người dùng báo.
- `ref/`, `*.refs` không vào git; ảnh báo tải lại tay từ `credits.json` (trường page / file).
