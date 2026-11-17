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

## Chưa làm / chưa kiểm chứng

1. **Người dùng mở PR** `art/dia-danh-nhan-dien` → `main` trên web.
2. **Chưa xem trong game**: mở `?xem` (xem thử các tỉnh) hoặc `npm start`, đi qua 24 tỉnh, xem địa danh mới có bị
   hàng trước che / quá nhỏ không.
3. Hai chỗ chưa khớp hẳn (chấp nhận được, vẽ lại nếu người dùng chê):
   - Chùa Đồng Yên Tử (`quang-ninh/s1` ô 2) ra màu nâu xám, không ánh đồng.
   - Chính điện Lam Kinh (`thanh-hoa/s1` ô 2) chỉ 1 tầng mái (mô tả: 2 tầng).
   Vẽ lại: xoá `art-src/provinces/<tỉnh>/gen-s1/` rồi chạy lại lệnh Codex bên dưới cho tỉnh đó → build_province.
4. Bỏ đập thủy điện Sơn La: không có ảnh đúng (báo chỉ có ảnh Hòa Bình / ảnh lễ). Sơn La giữ hình cũ.
5. `art-src/CREDITS-ANH.md`: phần đầu vẫn nói "mọi ảnh giấy phép tự do", mâu thuẫn với 26 dòng ảnh ngoài → sửa câu
   mở đầu (sinh bằng `make_credits.py`, sửa trong script).
6. **Việc tiếp theo lớn**: 24 tỉnh phía Nam (Tây Nguyên, Đông Nam Bộ, Tây Nam Bộ) chưa có hình riêng. Đã có nhánh
   `origin/art/vung-tay-nguyen` — xem `docs/tiep-tuc/vung-tay-nguyen.md` trên nhánh đó trước. Khi làm thì áp luôn
   quy tắc "nhìn là biết tỉnh nào" (địa danh thật có ảnh ngay từ đầu).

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
