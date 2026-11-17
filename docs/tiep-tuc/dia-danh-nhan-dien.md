# Bàn giao: địa danh "nhìn là biết tỉnh nào" (nhánh `art/dia-danh-nhan-dien`)

Cập nhật 17/11/2026, chiều (máy văn phòng). Đọc thêm mục "NHÌN LÀ BIẾT TỈNH NÀO" trong `CLAUDE.md`.

## Người dùng muốn gì

- "Các địa danh nổi tiếng và không khí vibe ở đó chính xác tới mức nhìn là biết ở tỉnh nào" (khởi đầu từ việc thiếu
  Cầu Vàng Đà Nẵng). → Thay công trình chung chung (món ăn, nhà chung, dịch vụ) bằng địa danh THẬT vẽ theo ảnh.
- Wikimedia chặn IP (429) → người dùng đồng ý dùng ẢNH NGOÀI (báo, trang du lịch). Người dùng từng muốn ghi nguồn là
  Wikipedia cho các ảnh này → KHÔNG làm: credits ghi nguồn thật + "không rõ giấy phép, chỉ làm ảnh tham khảo".

## Đã xong (đã push, nhánh `art/dia-danh-nhan-dien`)

| commit | nội dung |
|---|---|
| d30865f | `art-src/swap_landmarks.py` (công cụ thay công trình → tấm s<n>) |
| 5462103 | `swaps_nhan_dien.py`: 37 địa danh / 24 tỉnh, spec.json + prompt s*.txt + credits |
| a0ade23 | CLAUDE.md ghi quy trình + quy tắc ảnh ngoài |
| fd77aef | Codex vẽ 25 tấm (s1, thêm hue/s2, nam-dinh/s2), build lại 24 tỉnh + `art/index.js` |

- 24 tỉnh: ha-noi quang-ninh nam-dinh thai-nguyen phu-tho cao-bang ha-giang lang-son lao-cai yen-bai son-la hoa-binh
  thanh-hoa nghe-an ha-tinh quang-tri hue da-nang quang-nam quang-ngai binh-dinh phu-yen ninh-thuan binh-thuan.
- Đã soát từng tấm vẽ so với ảnh thật: cả 37 nhận ra được. Đã xem `hue/review.png`: vị trí, cỡ ổn.

## Cập nhật 17/11/2026, tối (máy nhà)

- Đã gộp `main` (Tây Nguyên) vào nhánh: chỉ `art/index.js` xung đột → sinh lại bằng `build_province.py` (không tham số
  = chỉ gộp meta), đã so: 39 tỉnh giống nhánh này, 5 tỉnh Tây Nguyên giống `main`.
- `make_credits.py`: câu mở đầu tách 2 loại nguồn (Commons tự do / ảnh báo chỉ tham khảo). CREDITS 177 ảnh.
- Đã xem trong game (`?xem`, cắt cận cảnh 37 địa danh): 13 địa danh hàng sau bị món hàng trước che (Cửa khẩu Hữu
  Nghị chỉ lộ 4 px, Hòn Trống Mái 6 px, cầu kính Bạch Long, Tượng Phật nằm Tà Cú…) → đổi `pos` trong `spec.json` của
  12 tỉnh: món hàng trước cao đổi với món thấp hơn; Lạng Sơn, Hòa Bình, Thanh Hóa, Huế đổi luôn ô hàng sau của địa
  danh (không đụng ô giữa pos 6). Xem lại: cả 37 đều thấy rõ. Ảnh không đổi.
  Cách đo: phần lộ ra = cao sprite + 5 (`BACK_DY`) − cao món hàng trước chồng lên; nên ≥ 12 px. Ba địa danh vốn thấp
  (sprite cao 15: Núi đôi, Hữu Nghị, Hòn Trống Mái) lộ 10–11 px — chấp nhận. Áp cách đo này cho các vùng sau.
- Mẹo soát khi pane trình duyệt bị ẩn: trang ngừng `requestAnimationFrame` → canvas trống. CSP chặn script nội tuyến,
  phải đặt tạm file `src/renderer/__dbg.js` thay rAF bằng `setTimeout` (XOÁ sau khi soát).

## Chưa làm / chưa kiểm chứng

1. **Người dùng mở PR** `art/dia-danh-nhan-dien` → `main` trên web.
2. Chưa chạy app Electron thật (`npm start`).
3. Hai chỗ chưa khớp hẳn (chấp nhận được, vẽ lại nếu người dùng chê):
   - Chùa Đồng Yên Tử (`quang-ninh/s1` ô 2) ra màu nâu xám, không ánh đồng.
   - Chính điện Lam Kinh (`thanh-hoa/s1` ô 2) chỉ 1 tầng mái (mô tả: 2 tầng).
   Vẽ lại: xoá `art-src/provinces/<tỉnh>/gen-s1/` rồi chạy lại lệnh Codex bên dưới cho tỉnh đó → build_province.
4. Bỏ đập thủy điện Sơn La: không có ảnh đúng (báo chỉ có ảnh Hòa Bình / ảnh lễ). Sơn La giữ hình cũ.
5. Sau khi merge: trên `main` chạy `make_wiki.py` gắn link wiki cho Bắc Trung Bộ, Nam Trung Bộ, Tây Nguyên (và tên
   địa danh mới của nhánh này) — xem `docs/tiep-tuc/link-wiki-cong-trinh.md`.
6. **Việc tiếp theo lớn**: 19 tỉnh phía Nam (Đông Nam Bộ 6, Tây Nam Bộ 13) chưa có hình riêng (Tây Nguyên đã xong,
   PR #14). Tách nhánh mới từ `main` sau khi merge nhánh này. Áp luôn quy tắc "nhìn là biết tỉnh nào" (địa danh thật
   có ảnh ngay từ đầu) và đo phần lộ ra như trên.

## Lưu ý khi làm ở máy nhà

- Ảnh tham khảo `provinces/<tỉnh>/ref/` và `*.refs` KHÔNG vào git. Tấm đã vẽ xong nên không cần ảnh nữa; chỉ cần nếu
  vẽ lại. Tải lại tay: URL bài gốc nằm ở trường thứ 6 trong `art-src/swaps_nhan_dien.py` (hoặc `credits.json`),
  lưu thành `ref/<id>.jpg`, rồi chạy `python -I -X utf8 art-src/swap_landmarks.py swaps_nhan_dien <tỉnh>` để sinh lại
  `.refs` (bỏ qua ô đã đổi — nếu cần sinh lại tấm thì phải xoá tấm đó khỏi spec trước).
- Chạy Codex: Claude gõ được vào tab Terminal của app (công cụ run_in_terminal). Trên Windows lệnh `bash` thiếu
  `dirname` → cần PATH có `Git\usr\bin`. Mẫu (sửa đường dẫn Git cho máy nhà):
  ```
  $env:PATH = '<Git>\usr\bin;<Git>\mingw64\bin;' + $env:PATH
  & '<Git>\usr\bin\bash.exe' art-src/run_ref_sheets.sh <tỉnh…>
  ```
  Đặt vào file .ps1 rồi `powershell -ExecutionPolicy Bypass -File <file>` (run_in_terminal không nhận `$env:` đọc
  biến). CHỈ chạy MỘT tiến trình (lần này lỡ chạy 2 cái trùng nhau). 25 tấm hết ~45 phút, không đụng hạn mức.
- Commons vẫn có thể chặn 429: một tiến trình tìm ảnh, nghỉ ≥ 3 s. Công cụ lấy ảnh từ trang báo (`webimg.py`, đọc
  og:image) nằm ở thư mục tạm của phiên cũ, đã mất — cần thì viết lại (~80 dòng).
