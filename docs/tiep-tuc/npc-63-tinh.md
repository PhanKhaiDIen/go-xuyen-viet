# Bàn giao: NPC bản địa cho 63 tỉnh (nhánh `feat/npc-63-tinh`)

Cập nhật 16/11/2026, 18h. Đọc file này trước, rồi mục "NPC BẢN ĐỊA" và "4 NPC + 3 THỢ XÂY" trong `CLAUDE.md`.

## Người dùng muốn gì

- Mỗi tỉnh có NPC bản địa mặc trang phục hoặc làm nghề đặc trưng của tỉnh, vẽ THEO ẢNH THẬT (không bịa).
- "Thay vì 2 NPC và 7 thợ xây thì làm 4 NPC, 3 thợ xây": mỗi tỉnh 4 NPC, cư dân (thợ xây) tối đa 3.
- Người dùng giao phiên này "xây toàn bộ NPC cho 63 tỉnh", tức đã đồng ý chạy Codex cho các tấm NPC.
  Việc khác ngoài NPC vẫn phải hỏi trước khi chạy Codex.

## Đã xong (đã push)

- PR #8 (đã merge vào `main`): 20 NPC đầu cho 10 tỉnh ĐBSH, code NPC trong game, công cụ `make_npc.py`,
  `run_npc_sheets.sh`, `build_npc.py`.
- Trên nhánh này:
  - `game.js`: `MAX_VILL = 3`, save cũ cắt còn 3 cư dân (ưu tiên người có mũ); 4 NPC dàn đều 10%–90% chiều ngang.
  - `make_npc.py` chạy theo vùng, chỉ xếp tấm cho NPC chưa có trong `art-src/npc/sheets.json`, tấm mới tên `<vùng>-<k>`.
  - Nội dung đủ 63 tỉnh: `art-src/npc_dbsh.py`, `npc_dbsh2.py`, `npc_db.py`, `npc_tb.py`, `npc_btb.py`, `npc_ntb.py`,
    `npc_tn.py`, `npc_dnb.py`, `npc_tnb.py`. Ảnh Commons do agent tìm và soát bằng mắt; `None` = đồ thường ngày.
  - Atlas `src/renderer/npc.png` + `npc.js`: 52 NPC đã vẽ, 18 tỉnh.

## Tiến độ vẽ

| File nội dung | Vùng | Đã vẽ / tổng |
|---|---|---|
| npc_dbsh | ĐBSH (2 NPC đầu mỗi tỉnh) | 20 / 20 |
| npc_dbsh2 | ĐBSH (2 NPC thêm mỗi tỉnh) | 0 / 20 |
| npc_tb | Tây Bắc | 16 / 16 |
| npc_btb | Bắc Trung Bộ | 16 / 24 (thiếu Quảng Trị, Huế) |
| npc_db | Đông Bắc | 0 / 42 |
| npc_ntb | Nam Trung Bộ | 0 / 32 |
| npc_tn | Tây Nguyên | 0 / 20 |
| npc_dnb | Đông Nam Bộ | 0 / 24 |
| npc_tnb | Đồng bằng sông Cửu Long | 0 / 52 |

Còn lại 198 NPC (thêm 2 khi bổ sung Tuyên Quang, Yên Bái), khoảng 50 tấm Codex.

## Chưa kiểm chứng

- Chưa mở trong trình duyệt để xem 4 NPC dàn đều và giới hạn 3 thợ xây (mới `node --check`).
- 32 NPC Tây Bắc + Bắc Trung Bộ mới soát trên ảnh Codex, chưa xem trong game.

## Làm tiếp (theo thứ tự)

1. Bổ sung NPC thứ 4 cho `tuyen-quang` và `yen-bai` trong `art-src/npc_db.py` (agent bị dừng lúc 18h nên mỗi tỉnh mới 3).
   Tìm ảnh bằng `python -I -X utf8 art-src/preview_refs.py <ảnh.png> "khoá=từ khoá"` rồi MỞ ảnh ra soát.
2. Tải ảnh mẫu và xếp tấm (MỘT lệnh, không chạy song song vì cùng ghi `sheets.json`; Commons hay trả 429, chờ lâu là bình thường):
   ```bash
   python -I -X utf8 art-src/make_npc.py npc_btb npc_db npc_ntb npc_tn npc_dnb npc_tnb npc_dbsh2
   ```
   (`npc_btb` để xếp nốt Quảng Trị, Huế.)
3. Vẽ bằng Codex, 3 luồng, chia danh sách tấm chưa có `gen-<tấm>/generated.png`:
   ```bash
   bash art-src/run_npc_sheets.sh <tấm1> <tấm2> ...
   ```
4. Soát từng tấm `art-src/npc/gen-*/generated.png`: đúng trang phục, không bị lẫn người thật.
5. Dựng atlas:
   ```bash
   python -I -X utf8 art-src/build_npc.py npc_dbsh npc_dbsh2 npc_db npc_tb npc_btb npc_ntb npc_tn npc_dnb npc_tnb
   ```
6. Xem thử trong trình duyệt (`.claude/launch.json` → "renderer", nút ống nhòm "Xem thử"), mỗi vùng vài tỉnh.
7. Commit (tiếng Việt không dấu, không attribution), push, người dùng tự mở PR trên web.

Lưu ý: file `.refs` và ảnh mẫu `art-src/npc/ref/` không vào git. Tấm đã xếp mà chưa vẽ thì xoá khỏi `sheets.json`
(và xoá `.txt`) trước khi chuyển máy, để máy mới chạy lại `make_npc.py`.

## Điểm yếu cần biết (từ báo cáo của các agent)

- **Nghệ An, người hát ví giặm:** trang phục (áo tứ thân nâu, khăn đen) chưa có ảnh kiểm chứng.
- **Hà Tĩnh, ca trù:** ảnh ca trù chung, không chụp ở Hà Tĩnh.
- **Quảng Bình, Phú Yên:** mỗi tỉnh chỉ 1 NPC có ảnh.
- **Đắk Nông:** 2 ảnh M'Nông chụp ở Buôn Đôn (Đắk Lắk). Đúng dân tộc, khác tỉnh.
- **Đồng bằng sông Cửu Long:** 8 tỉnh chỉ 1 NPC có ảnh, vì Commons thiếu ảnh hái sen, ruộng muối, múa Khmer ở Việt Nam.
- **Ảnh chỉ có đồ vật:** nhiều NPC chỉ có ảnh đồ vật (trái cây, gốm, gùi, đàn), còn quần áo vẽ theo mô tả.
- **Lời thoại:** agent tự kiểm, chưa đối chiếu nguồn. Câu nào không chắc thì đổi thành lời chào.

## Cảnh báo

- Đừng để 2 phiên dùng chung một thư mục hoặc một nhánh: mỗi phiên một worktree.
- Index của worktree này từng bị hỏng (`index file corrupt`). Đã sửa bằng cách bỏ index cũ rồi `git reset`.
