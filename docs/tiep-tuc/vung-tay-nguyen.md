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

## Đã vẽ xong (17/11/2026)

10 tấm còn lại đã vẽ trên máy văn phòng (route_media của skill, chạy được qua công cụ Bash của Claude), soát với
`ref/contact.png` đều khớp, `build_province.py` 5 tỉnh, xem thử `?xem` đủ 25 công trình + 4 NPC mỗi tỉnh.
Nhánh đã gộp `main` (Bắc + Nam Trung Bộ, NPC 63 tỉnh). Việc tiếp: mở PR `art/vung-tay-nguyen` → `main`, rồi trên
`main` chạy `make_wiki.py` gắn link wiki cho Bắc Trung Bộ, Nam Trung Bộ, Tây Nguyên; vùng kế: Đông Nam Bộ, Tây Nam Bộ.

## Cần để ý khi soát

- Kon Tum a: ô "ruộng lúa rẫy" vẽ kèm đồi nền phía sau (hơi giống khung cảnh) — xem trong review.png, chê thì vẽ lại.
- Gia Lai b: "bến Biển Hồ" và Kon Tum b "bến sông Đắk Bla" có mặt nước + đồi nền.
- Lâm Đồng c: xe jeep có ngôi sao trắng kiểu quân đội Mỹ (xe jeep du lịch Đà Lạt đúng là xe cũ) — đổi nếu người dùng chê.
