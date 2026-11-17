# Bàn giao: làng khổ rộng 850 px (nhánh `feat/lang-rong-850`)

Cập nhật 17/11/2026, tối (máy nhà). Nhánh tách từ `art/dia-danh-nhan-dien` (PR đó chưa merge) vì phải dựng lại ảnh
mọi tỉnh. Merge PR `art/dia-danh-nhan-dien` TRƯỚC, rồi mới mở PR này → `main`.

## Người dùng muốn gì

- "Các tòa kiến trúc hiện tại hơi nhỏ" → chọn "dài hơn 1 xíu và giữ chiều cao", khổ 850 trước (có thể lên 1020 sau).

## Đã làm

- Cửa sổ 680 → 850 px, cao giữ 164. Logic W 340 → 425, mọi toạ độ cũ nhân `WIDE` = 425/340 (ô xây, cỏ, mặt đất).
- `build_province.py`: giãn chiều rộng sprite + vị trí cảnh xa theo `WIDE`; hàng sau cao thêm cùng tỉ lệ (tối đa 46),
  hàng trước giữ trần cũ. spec.json vẫn ghi theo khung 340. Dựng lại 44 tỉnh, không cần Codex (ảnh gốc ~500 px / ô).
- Kết quả: chiều cao trung bình công trình 16,2 → 19,2 px logic; 681/1100 công trình to hơn > 10%.
- Đổi `pos` trong spec.json của 20 tỉnh để 175 địa danh vẽ theo ảnh thật (có trong credits.json) ở hàng sau lộ ra
  khỏi hàng trước: số địa danh lộ < 12 px 69 → 23. Leo đồi: điểm = tổng min(phần lộ, 14); nước đi = đổi 2 món hàng
  trước, hoặc đổi ô hàng sau của địa danh với ô thường (không đụng ô giữa pos 6); tối đa 5 nước / tỉnh.
  Phần lộ = cao sprite + 5 (`BACK_DY`) − cao món hàng trước chồng lên theo chiều ngang.
- Đã xem `?xem` trên trình duyệt: Hà Nội, Huế, Ninh Bình, Lạng Sơn, Đà Nẵng, Lâm Đồng, một tỉnh nhà chung; HUD trải đủ
  850 px; console sạch.

## Chưa làm / chưa kiểm chứng

- Chưa chạy app Electron thật (`npm start`): cần xem cửa sổ 850 px ở góc phải dưới có tràn màn hình nhỏ không.
- 23 địa danh còn lộ < 12 px, phần lớn là CẦU DẸT (Phú Lương, Hiền Lương, Cầu Rồng, Cầu Vàng, Trường Tiền, Mường
  Thanh, Pá Uôn…): cầu dài thu vào ô chỉ cao 5–9 px, đổi chỗ không cứu được. Muốn rõ phải vẽ lại (một nhịp cầu, góc
  nghiêng) hoặc bỏ khỏi hàng sau.
- 19 tỉnh phía Nam chưa có hình riêng vẫn dùng nhà chung (sprite atlas cũ, không giãn) → trông thưa hơn.
- Người dùng có thể muốn thử 1020 px: đổi `W`, `WIDE`, `WIN_W`, 850px trong CSS / HTML (xem `CLAUDE.md`), dựng lại.
