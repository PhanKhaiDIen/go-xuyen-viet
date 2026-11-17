# Bàn giao: NPC bản địa cho 63 tỉnh (nhánh `feat/npc-63-tinh`)

Cập nhật 17/11/2026. Đọc file này trước, rồi mục "NPC BẢN ĐỊA", "4 NPC + 3 THỢ XÂY" và "CODEX TRÊN MÁY KHÔNG CÓ SKILL"
trong `CLAUDE.md`.

## Người dùng muốn gì

- Mỗi tỉnh có NPC bản địa mặc trang phục hoặc làm nghề đặc trưng của tỉnh, vẽ THEO ẢNH THẬT (không bịa).
- "Thay vì 2 NPC và 7 thợ xây thì làm 4 NPC, 3 thợ xây": mỗi tỉnh 4 NPC, cư dân (thợ xây) tối đa 3.
- Người dùng đã đồng ý chạy Codex cho các tấm NPC. Việc khác ngoài NPC vẫn phải hỏi trước khi chạy Codex.

## Trạng thái: ĐÃ VẼ XONG 63 tỉnh

- Nội dung: `art-src/npc_dbsh.py`, `npc_dbsh2.py`, `npc_db.py`, `npc_tb.py`, `npc_btb.py`, `npc_ntb.py`, `npc_tn.py`,
  `npc_dnb.py`, `npc_tnb.py` — mỗi tỉnh 4 NPC (252 NPC).
- 63 tấm Codex trong `art-src/npc/gen-*/generated.png`, đã soát bằng mắt từng tấm. Tấm `tn-3` vẽ lại vì mô tả cũ
  bắt cô gái Ê Đê "nắm tay bé gái" nên Codex vẽ 2 người; đã sửa mô tả thành một người cầm gùi.
- Atlas `src/renderer/npc.png` + `npc.js` dựng từ cả 9 file.
- Đã xem trong trình duyệt: 4 NPC dàn đều 10%–90% chiều ngang, tối đa 3 thợ xây.
- Đã gộp `main` (vẽ Đông Bắc, Tây Bắc) vào nhánh, không xung đột.

## Còn lại

- Người dùng tự mở PR `feat/npc-63-tinh` → `main` trên web.
- Chưa làm: hộ chiếu (trang dấu + xuất ảnh chia sẻ).

## Điểm yếu cần biết (từ báo cáo của các agent tìm ảnh)

- **Nghệ An, người hát ví giặm:** trang phục (áo tứ thân nâu, khăn đen) chưa có ảnh kiểm chứng.
- **Hà Tĩnh, ca trù:** ảnh ca trù chung, không chụp ở Hà Tĩnh.
- **Quảng Bình, Phú Yên:** mỗi tỉnh chỉ 1 NPC có ảnh.
- **Đắk Nông:** 2 ảnh M'Nông chụp ở Buôn Đôn (Đắk Lắk). Đúng dân tộc, khác tỉnh.
- **Đồng bằng sông Cửu Long:** 8 tỉnh chỉ 1 NPC có ảnh, vì Commons thiếu ảnh hái sen, ruộng muối, múa Khmer ở Việt Nam.
- **Ảnh chỉ có đồ vật:** nhiều NPC chỉ có ảnh đồ vật (trái cây, gốm, gùi, đàn), còn quần áo vẽ theo mô tả.
- **Lời thoại:** agent tự kiểm, chưa đối chiếu nguồn. Câu nào không chắc thì đổi thành lời chào.

## Cảnh báo

- Đừng để 2 phiên dùng chung một thư mục hoặc một nhánh: mỗi phiên một worktree.
- File `.refs` và ảnh mẫu `art-src/npc/ref/` không vào git.
