# Bàn giao: vẽ vùng Tây Nguyên (nhánh `art/vung-tay-nguyen`)

Cập nhật 17/11/2026, 1h. Nhánh tách từ `art/vung-bac-trung-bo` (có Bắc Trung Bộ + `codex_image.py`), làm SONG SONG với
phiên Nam Trung Bộ (`art/vung-nam-trung-bo`). Quy trình chung: xem `vung-bac-trung-bo.md` và `CLAUDE.md`.

## Đã xong

- `art-src/content_tn.py`: 5 tỉnh Kon Tum, Gia Lai, Đắk Lắk, Đắk Nông, Lâm Đồng (25 công trình + 9 cảnh xa / tỉnh).
  Món chung của vùng chỉ một tỉnh: cà phê / voi / nhà dài / rượu cần (Đắk Lắk), nhà rông / gùi / gỏi lá (Kon Tum),
  cao su / nhà mồ / cồng chiêng / khèn bầu / dã quỳ (Gia Lai), tiêu / mắc-ca / bô-xít / hang núi lửa / thác (Đắk Nông),
  trà / dâu / nhà kính hoa / thông (Lâm Đồng).
- `art-src/landmarks_tn.py`: 17 địa danh có ảnh Wikimedia đã soát bằng mắt (contact.png từng tỉnh đều đúng).
  Không có ảnh dùng được → mục không mang tên: Chư Đăng Ya, nhà mồ Gia Rai, quảng trường Pleiku, Biển Hồ, Bảo tàng Thế
  giới Cà phê, cầu treo Kon Klor, thác Gia Long, hồ Tà Đùng, nhà máy alumin Nhân Cơ.
- Đã soát tấm và sửa trùng lặp (commit `fix(art): bo mon trung lap…`).
- 16 tấm đã vẽ và commit (đợt 1).

## Còn lại (10 tấm) — hết hạn mức ảnh của gói ChatGPT, mở lại 10:35 sáng 17/11/2026

| Tỉnh | Tấm thiếu |
|---|---|
| Đắk Nông | a (vẽ lại: thủy điện → xưởng hạt điều), c, d, r1 (thác Dray Sáp) |
| Kon Tum | r1 (nhà thờ gỗ, nhà rông Kon Klor, ngục Kon Tum) |
| Gia Lai | c (vẽ lại: khèn bầu, bó mía), r1 (chùa Minh Thành) |
| Đắk Lắk | b (vẽ lại: ca cao, cối xay cà phê), r1 (Khải Đoan, tượng đài BMT, nhà dài Ê Đê, Nhà đày) |
| Lâm Đồng | r2 (Domaine de Marie, Sư phạm, Hằng Nga, Trúc Lâm) |

Bản cũ của 3 tấm vẽ lại để ở scratchpad phiên trước, không cần.

## Làm tiếp

1. Máy khác: ảnh thật `ref/` và `*.refs` KHÔNG vào git → `python -I -X utf8 art-src/fetch_refs.py landmarks_tn` rồi
   `python -I -X utf8 art-src/make_ref_prompts.py landmarks_tn` (chỉ sinh lại r*.txt/.refs + trỏ spec, an toàn).
2. Vẽ từ TAB TERMINAL (không qua công cụ Bash của Claude, xem cảnh báo trong `vung-bac-trung-bo.md`), 2 luồng:
   ```
   & 'C:\Program Files\Git\bin\bash.exe' art-src/run_sheets.sh dak-nong kon-tum gia-lai
   & 'C:\Program Files\Git\bin\bash.exe' art-src/run_sheets.sh dak-lak lam-dong
   ```
   Script bỏ qua tấm đã có. Hạn mức dùng CHUNG với phiên Nam Trung Bộ.
3. Soát gen-r* với `ref/contact.png` → `python -I -X utf8 art-src/build_province.py kon-tum gia-lai dak-lak dak-nong
   lam-dong` → xem `provinces/<tỉnh>/review.png` → `make_credits.py` → xem thử `?xem` → commit `art(tn): …` → push.
4. Gộp với Nam Trung Bộ: `src/renderer/art/index.js`, `art-src/CREDITS-ANH.md`, vòng `EN` trong `make_ref_prompts.py`
   sẽ xung đột nhẹ — giữ cả hai bên.

## Cần để ý khi soát

- Kon Tum a: ô "ruộng lúa rẫy" vẽ kèm đồi nền phía sau (hơi giống khung cảnh) — xem trong review.png, chê thì vẽ lại.
- Gia Lai b: "bến Biển Hồ" và Kon Tum b "bến sông Đắk Bla" có mặt nước + đồi nền.
- Lâm Đồng c: xe jeep có ngôi sao trắng kiểu quân đội Mỹ (xe jeep du lịch Đà Lạt đúng là xe cũ) — đổi nếu người dùng chê.
