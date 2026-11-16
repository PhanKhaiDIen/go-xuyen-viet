# Bàn giao: bấm công trình → tìm ảnh Google (nhánh `feat/tim-anh-cong-trinh`)

Cập nhật 16/11/2026, 18h.

## Người dùng muốn gì

- "Khi click vào các địa danh hoặc các đặc sản (các kiến trúc đã xây xong) thì sẽ dẫn đến mục tìm kiếm và bên tab
  hình ảnh của Google."

## Đã xong (đã push, CHƯA merge)

- Bấm công trình RIÊNG của tỉnh (key `<tỉnh>/<id>`) → mở trình duyệt mặc định ở tab Hình ảnh Google với
  "<tên công trình> <tỉnh>". Nhà chung (tỉnh chưa có hình riêng) không mở gì.
- Rê chuột: con trỏ bàn tay, tooltip thêm "· bấm xem ảnh".
- An toàn: renderer chỉ gửi chuỗi tên qua IPC `search-images`; `main.js` tự dựng URL Google rồi
  `shell.openExternal` — renderer không mở được địa chỉ tuỳ ý. Chạy trên trình duyệt thì dùng `window.open`.
- Đã soát trên trình duyệt (`?xem`, Hà Nội đủ 25 công trình): 13 công trình hàng sau ra đúng từ khoá, nhà chung
  không mở, không lỗi console. Ghi chú trong CLAUDE.md (mục Hành trình).

## Chưa kiểm chứng

- Chưa chạy trong app Electron thật (`npm start`) để xem trình duyệt mặc định có mở không.

## ⚠️ Xung đột với `feat/link-wiki-cong-trinh`

Nhánh wiki (phiên khác) cũng đổi hành vi bấm công trình (mở wiki) và sửa cùng `main.js`, `preload.js`, `game.js`.
Ghép thử: 3 nhánh `feat/npc-63-tinh` + `feat/link-wiki-cong-trinh` + `art/vung-bac-trung-bo` vào main không xung đột,
thêm nhánh này thì XUNG ĐỘT ở 3 file trên.

**Người dùng đã chọn (16/11/2026): "Wiki, không có thì Google"** — công trình có bài Wikipedia thì mở Wikipedia,
chưa có thì mở Google Hình ảnh.

→ Nhánh này KHÔNG merge riêng nữa, chỉ dùng làm NGUỒN để gộp vào `feat/link-wiki-cong-trinh`: lấy phần IPC
`search-images` (`main.js` dựng URL Google + `shell.openExternal`, `preload.js` `searchImages`, fallback
`window.open` trong `game.js`) làm đường lùi khi công trình chưa có bài wiki. Việc gộp làm trên nhánh link-wiki.
Gộp xong thì đóng / xoá nhánh này.

## Làm tiếp (trên nhánh `feat/link-wiki-cong-trinh`)

```
git fetch origin && git checkout feat/link-wiki-cong-trinh
git diff origin/main...origin/feat/tim-anh-cong-trinh -- src/main.js src/preload.js src/renderer/game.js   # phần cần lấy
node --check src/main.js src/preload.js src/renderer/game.js
npm start                      # thử: công trình có wiki → Wikipedia; không có → Google Hình ảnh
```
