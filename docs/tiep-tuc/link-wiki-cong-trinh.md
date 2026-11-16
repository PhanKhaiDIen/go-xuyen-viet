# Bàn giao: bấm công trình mở Wikipedia (nhánh `feat/link-wiki-cong-trinh`)

Cập nhật 16/11/2026, 18h. Đọc file này trước, rồi `CLAUDE.md`.

## Người dùng muốn gì

- "Click vào kiến trúc nào đã xây thì sẽ mở ra link wiki của kiến trúc đó, nếu là đồ ăn thì mở ra wiki của đồ ăn đó."
- Hiểu là: chỉ công trình KIẾN TRÚC và MÓN ĂN; xe cộ, máy móc, cây cối thì không gắn link.
- Như mọi phần khác của dự án: KHÔNG đoán link. Chỉ gắn bài CÓ THẬT trên vi.wikipedia.org.

## Đã xong (đã push, chưa có PR, chưa merge)

- `art-src/make_wiki.py`: lấy tên mọi công trình trong `art-src/provinces/*/spec.json` rồi tra API vi.wikipedia.
  - Tra đúng tên (theo redirect), bỏ trang định hướng.
  - `TITLE` = tên bài chọn tay; `SKIP` = mục khớp tên nhưng sai nghĩa hoặc không phải kiến trúc / món ăn.
  - Sinh `src/renderer/wiki.js` (`window.WIKI = {"tỉnh/id": "Tên bài"}`) và `art-src/wiki-review.txt` để soát
    (`=` có link, `?` chưa có, `x` bị SKIP).
- Kết quả: 39/250 công trình có link. Đây chỉ là Hà Nội + 9 tỉnh ĐBSH, vì lúc làm `main` mới có hình các tỉnh này.
  Đã soát tay cả 48 kết quả khớp, bỏ 9 vào SKIP.
- `src/main.js`: IPC `open-wiki` nhận TÊN BÀI, tự dựng URL `https://vi.wikipedia.org/wiki/...` rồi `shell.openExternal`.
  Không mở URL tuỳ ý từ renderer.
- `src/preload.js`: `openWiki(title)`. `index.html` nạp `wiki.js`.
- `game.js`: `wikiOf(b)`; rê chuột lên công trình có link thì con trỏ bàn tay và tooltip thêm "bấm xem Wikipedia";
  bấm thì mở. Bản chạy trong trình duyệt (không Electron) mở tab mới.
- `node --check` qua. Đã thử ghép (merge-tree) với `main` + `feat/npc-63-tinh` + `art/vung-bac-trung-bo`:
  không xung đột.

## Chưa kiểm chứng

- CHƯA bấm thử thật (hết giờ). Cần thử cả trình duyệt (`?xem`, chọn Hà Nội, bấm Chùa Một Cột)
  và app thật (`npm start`: phải mở trình duyệt mặc định của máy).
- Chưa thử trên tỉnh dùng nhà chung (`GENERIC_PLAN`): các công trình đó không có trong `WIKI` nên phải giữ như cũ.

## Làm tiếp

1. Thử bấm: mở `http://localhost:8765/index.html?xem` (cấu hình "renderer" trong `.claude/launch.json`), chọn Hà Nội,
   rê lên Chùa Một Cột thấy "bấm xem Wikipedia", bấm mở đúng bài. Rồi `npm start` thử bản thật.
2. Sau khi các nhánh vẽ vùng (Đông Bắc, Tây Bắc, Bắc Trung Bộ…) đã vào `main`, merge `main` vào nhánh này rồi chạy lại:

   ```bash
   python -I -X utf8 art-src/make_wiki.py
   ```

   Soát `art-src/wiki-review.txt` (dòng `=`): mục nào sai nghĩa hoặc không phải kiến trúc / món ăn thì thêm vào `SKIP`, chạy lại.
3. Món ăn đặc sản thường không có bài trùng tên (vd "Bánh cuốn chả Phủ Lý"). Muốn gắn thì chạy
   `python -I -X utf8 art-src/make_wiki.py --search` (CHẬM: mỗi mục thiếu một lượt tìm, cỡ 10+ phút) để có gợi ý,
   soát rồi chép tay vào `TITLE` (vd `"ha-nam/banh-cuon-cha": "Bánh cuốn"`). Chỉ chép khi bài đúng là món đó.
4. Mở PR từ nhánh này. Commit theo quy tắc trong `CLAUDE.md`.

## Cảnh báo

- GỘP VỚI `feat/tim-anh-cong-trinh` — NGƯỜI DÙNG ĐÃ CHỌN (16/11, nguyên văn): "Wiki, không có thì Google".
  Công trình có bài trong `WIKI` → mở Wikipedia; chưa có → mở Google Hình ảnh với "<tên công trình> <tỉnh>".
  Gộp TRÊN NHÁNH NÀY; nhánh `feat/tim-anh-cong-trinh` sẽ KHÔNG merge riêng (đóng / xoá sau khi gộp). Chưa gộp code.
  Các bước:
  1. `git fetch origin && git merge origin/feat/tim-anh-cong-trinh` → xung đột ở `src/main.js`, `src/preload.js`,
     `src/renderer/game.js`. Giữ CẢ HAI: IPC `open-wiki` và `search-images` (main.js, `shell` chỉ import một lần);
     preload có cả `openWiki` và `searchImages`; mock `api` trong game.js có cả hai hàm.
  2. game.js: giữ `wikiOf(b)` và `searchQuery(hit)` (từ nhánh kia: bỏ qua nhà chung không có "/" trong key, ghép tên tỉnh
     nếu tên chưa có). Con trỏ bàn tay khi `searchQuery(hit)` khác null. Tooltip: có wiki → "bấm xem Wikipedia",
     không có → "bấm xem ảnh". Bấm: `wikiOf(hit.b) ? api.openWiki(wikiOf(hit.b)) : api.searchImages(searchQuery(hit))`.
  3. `node --check` 3 file; thử trình duyệt: Chùa Một Cột (Hà Nội) mở Wikipedia, một món không có bài (vd "Bánh cuốn
     chả Phủ Lý", Hà Nam) mở Google Hình ảnh; rồi `npm start` thử bản thật.
  4. Commit gộp + sửa file này + mục liên quan trong `CLAUDE.md` nếu có, push, mở PR.
- `wiki.js` sinh tự động: đừng sửa tay, sửa `TITLE` / `SKIP` trong `make_wiki.py` rồi chạy lại.
- Script gửi request tới vi.wikipedia.org với User-Agent chung `LangGoArtTool/0.1`, chỉ gửi tên công trình.
