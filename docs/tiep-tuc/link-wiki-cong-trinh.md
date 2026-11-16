# Bàn giao: bấm công trình mở Wikipedia, chưa có thì Google (nhánh `feat/link-wiki-cong-trinh`)

Cập nhật 17/11/2026. Đọc file này trước, rồi `CLAUDE.md` (mục "BẤM CÔNG TRÌNH ĐÃ XÂY").

## Người dùng muốn gì

- "Click vào kiến trúc nào đã xây thì sẽ mở ra link wiki của kiến trúc đó, nếu là đồ ăn thì mở ra wiki của đồ ăn đó."
- Khi xung đột với nhánh tìm ảnh Google, người dùng chọn (16/11): "Wiki, không có thì Google".
- Như mọi phần khác của dự án: KHÔNG đoán link. Chỉ gắn bài CÓ THẬT trên vi.wikipedia.org và đúng nghĩa.

## Đã xong

- Đã gộp `feat/tim-anh-cong-trinh` vào nhánh này (nhánh kia KHÔNG merge riêng, đóng / xoá sau khi PR này vào `main`).
  - `main.js`: IPC `open-wiki` (nhận tên bài) và `search-images` (nhận chuỗi tìm); main tự dựng URL rồi
    `shell.openExternal`, renderer không mở được địa chỉ tuỳ ý. `preload.js`: `openWiki`, `searchImages`.
  - `game.js`: công trình riêng của tỉnh có bài trong `WIKI` → Wikipedia; chưa có → Google Hình ảnh
    "<tên> <tỉnh>"; nhà chung (tỉnh chưa có hình) không mở gì. Tooltip "· bấm xem Wikipedia" / "· bấm xem ảnh".
- Đã merge `main` (có Đông Bắc + Tây Bắc) và chạy lại `make_wiki.py`: 172/625 công trình có link (25 tỉnh).
  - `TITLE` 83 mục chọn tay (tên trong game khác tên bài: Nhà thờ Lớn, Tháp Rùa, Phở, Bún chả, Tràng An, Đền Hùng,
    Fansipan…); mỗi mục đã tra API và đọc phần mở đầu bài cho đúng nghĩa.
  - `SKIP`: xe cộ, thuyền, nhạc cụ, cây, thú nuôi, máy móc; sai nghĩa: Gà đen → Gà ác, Mỏ than → Than mỏ.
  - Script thử lại khi mạng chập chờn.
- Đã soát trên trình duyệt (`?xem`, xem thử đủ 25 công trình, chặn `window.open` để ghi URL): Hà Nội (17 Wikipedia,
  8 Google), Sơn La (8 / 17), Huế (nhà chung: không con trỏ bàn tay, không mở gì), NPC vẫn nói khi bấm; console sạch.

## Chưa kiểm chứng

- Chưa chạy app thật (`npm start`) để xem `shell.openExternal` có mở trình duyệt mặc định không.

## Làm tiếp

1. Mở PR từ nhánh này vào `main`; sau khi merge thì đóng / xoá `feat/tim-anh-cong-trinh`.
2. Khi các nhánh vẽ vùng khác (Bắc Trung Bộ…) vào `main`: merge `main` vào đây (hoặc làm trên nhánh mới từ `main`),
   chạy `python -I -X utf8 art-src/make_wiki.py`, soát `art-src/wiki-review.txt`:
   - dòng `=` sai nghĩa hoặc là xe / máy / cây / thú → thêm vào `SKIP`;
   - dòng `?` là địa danh / món nổi tiếng → tra tên bài thật (API `action=query&titles=...&redirects=1`), đọc mở đầu bài,
     đúng thì thêm vào `TITLE`. `--search` cho gợi ý nhưng CHẬM (10+ phút).
3. Máy này: mạng trong sandbox của Claude bị chặn, phải chạy script ngoài sandbox.

## Cảnh báo

- `wiki.js` sinh tự động: đừng sửa tay, sửa `TITLE` / `SKIP` trong `make_wiki.py` rồi chạy lại.
- Sau sáp nhập 7/2025 một số bài đổi tên theo tỉnh mới (vd chùa Vĩnh Nghiêm Bắc Giang → "Chùa Vĩnh Nghiêm (Bắc Ninh)").
- Script gửi request tới vi.wikipedia.org với User-Agent chung `LangGoArtTool/0.1`, chỉ gửi tên công trình.
