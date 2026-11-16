# Đang làm dở (bàn giao 16/11/2026 18:00)

Vẽ 63 tỉnh theo vùng, mỗi vùng một nhánh nối tiếp. Đã xong: ĐBSH, Đông Bắc, Tây Bắc (đã merge vào main),
Bắc Trung Bộ (nhánh `art/vung-bac-trung-bo`, đã soát ảnh thật + review, CHƯA xem thử trên trình duyệt, chưa mở PR).

## Còn lại
Nam Trung Bộ (8), Tây Nguyên (5), Đông Nam Bộ (6), ĐBSCL (13) — mỗi vùng một nhánh `art/vung-<ten>` từ nhánh
vùng trước (hoặc từ main sau khi merge). Quy trình "ảnh trước" (CLAUDE.md, mục VẼ ĐỊA DANH THEO ẢNH THẬT):
1. `preview_refs.py <ảnh.png> "tỉnh/id=từ khoá" ...` → soát bằng mắt (Commons hay ra ảnh sai).
2. Viết `landmarks_<vùng>.py` (chỉ địa danh có ảnh đúng, ghi đích danh "File:...") và `content_<vùng>.py`
   (mẫu: content_btb.py; index 6 hàng sau = công trình xây cuối; mục có ảnh đánh dấu "real").
3. Thêm `content_<vùng>` vào vòng EN trong make_ref_prompts.py.
4. `make_prompts.py content_<vùng>` → `fetch_refs.py landmarks_<vùng>` → `make_ref_prompts.py landmarks_<vùng>`.
5. HỎI người dùng trước khi chạy Codex → `bash art-src/run_sheets.sh <tỉnh…>` (3 luồng song song).
   `run_sheets.sh` / `run_ref_sheets.sh` có đường dẫn route_media.py của máy văn phòng (biến `S`) — sửa nếu máy khác.
6. Soát `gen-r*` so với ảnh (lệch → sửa mô tả, `make_ref_prompts.py landmarks_<vùng> <tỉnh>`, xoá gen-r1, chạy lại),
   `build_province.py`, xem review.png, `make_credits.py`, xem thử trình duyệt, commit `art(<vùng>): ...`, push.

Ứng viên ảnh Nam Trung Bộ đã tìm (chưa soát): Cầu Rồng, Cầu Vàng, Nhà thờ Con Gà, Chùa Cầu Hội An, Mỹ Sơn,
Tháp Đôi, Bánh Ít, Gành Đá Đĩa, Nhà thờ Mằng Lăng, Tháp Bà Ponagar, Nhà thờ Núi, Po Klong Garai, Po Sah Inư,
Hải đăng Kê Gà, Tháp nước Phan Thiết.
