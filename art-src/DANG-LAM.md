# Đang làm dở (bàn giao 16/11/2026 18:00)

Vẽ 63 tỉnh theo vùng, mỗi vùng một nhánh nối tiếp. Đã xong: ĐBSH, Đông Bắc, Tây Bắc (đã merge vào main),
Bắc Trung Bộ (nhánh `art/vung-bac-trung-bo`, đã soát ảnh thật + review, CHƯA xem thử trên trình duyệt, chưa mở PR).

## Còn lại
Nam Trung Bộ (8), Tây Nguyên (5), Đông Nam Bộ (6), ĐBSCL (13) — mỗi vùng một nhánh `art/vung-<ten>` từ nhánh
vùng trước (hoặc từ main sau khi merge). Quy trình "ảnh trước" (CLAUDE.md, mục VẼ ĐỊA DANH THEO ẢNH THẬT):
1. `preview_refs.py <ảnh.png> "tỉnh/id=từ khoá" ...` → soát bằng mắt (Commons hay ra ảnh sai).
2. Viết `landmarks_<vùng>.py` (chỉ địa danh có ảnh đúng, ghi đích danh "File:...") và `content_<vùng>.py`
   (mẫu: content_btb.py; index 6 hàng sau = công trình xây cuối; mục có ảnh đánh dấu "real").
3. Thêm `content_<vùng>` vào vòng EN trong make_ref_prompts.py.
4. `make_prompts.py content_<vùng>` → `fetch_refs.py landmarks_<vùng>` → `make_ref_prompts.py landmarks_<vùng>`.
5. HỎI người dùng trước khi chạy Codex → `bash art-src/run_sheets.sh <tỉnh…>` (3 luồng song song).
   `run_sheets.sh` / `run_ref_sheets.sh` có đường dẫn route_media.py của máy văn phòng (biến `S`) — sửa nếu máy khác.
6. Soát `gen-r*` so với ảnh (lệch → sửa mô tả, `make_ref_prompts.py landmarks_<vùng> <tỉnh>`, xoá gen-r1, chạy lại),
   `build_province.py`, xem review.png, `make_credits.py`, xem thử trình duyệt, commit `art(<vùng>): ...`, push.

Ứng viên ảnh Nam Trung Bộ đã tìm (chưa soát): Cầu Rồng, Cầu Vàng, Nhà thờ Con Gà, Chùa Cầu Hội An, Mỹ Sơn,
Tháp Đôi, Bánh Ít, Gành Đá Đĩa, Nhà thờ Mằng Lăng, Tháp Bà Ponagar, Nhà thờ Núi, Po Klong Garai, Po Sah Inư,
Hải đăng Kê Gà, Tháp nước Phan Thiết.

### Danh sách ảnh ứng viên Nam Trung Bộ (preview_refs, CHƯA soát bằng mắt — chạy lại preview_refs với "File:a|File:b" để xem)
```
da-nang/cau-rong#0: File:Dragon Bridge, Da Nang, 2026 04 30 Reunification Day anniversary.jpg
da-nang/cau-rong#1: File:Da Nang Dragon Bridge.jpg
da-nang/cau-rong#2: File:Da Nang - Dragon Bridge.jpg
da-nang/cau-rong#3: File:Da Nang Dragon Bridge 2020 IMG 3909.jpg
da-nang/cau-vang#0: File:Golden Bridge at Ba Na Hills 20250718.jpg
da-nang/cau-vang#1: File:Da Nang Golden Bridge, Sun World Ba Na Hills.jpg
da-nang/cau-vang#2: File:Golden Bridge Ba Na Hills aerial sunset Da Nang Vietnam.jpg
da-nang/cau-vang#3: File:Aerial view of the Golden Bridge, Ba Na Hills, Da Nang, Vietnam.jpg
da-nang/linh-ung#0: File:Son-Tra-Peninsula Da-Nang Vietnam Statue-of-the-Bodhisattva-of-Mercy-01.jpg
da-nang/linh-ung#1: File:Son-Tra-Peninsula Da-Nang Vietnam Linh-Ung-Pagoda-08.jpg
da-nang/linh-ung#2: File:Son-Tra-Peninsula Da-Nang Vietnam Linh-Ung-Pagoda-02.jpg
da-nang/linh-ung#3: File:Linh Ung Pagoda 6.jpg
quang-nam/chua-cau#0: File:Hội An, Chùa Cầu, 2020-01 CN-02.jpg
quang-nam/chua-cau#1: File:Hội An, Chùa Cầu, 2020-01 CN-01.jpg
quang-nam/chua-cau#2: File:Hội An, Chùa Cầu, 2020-01 CN-03.jpg
quang-nam/chua-cau#3: File:Hội An, Chùa Cầu, 2020-01 CN-04.jpg
quang-nam/my-son#0: File:Phe tich tai My Son.JPG
quang-nam/hoi-an#0: File:Tiệm153+xeĐạp&cây.jpg
quang-nam/hoi-an#1: File:Cropped (232739877).jpeg
quang-ngai/ly-son#0: File:Wikivoyage banner Lý sơn.jpg
quang-ngai/ly-son#1: File:Ly Son3.jpg
quang-ngai/ly-son#2: File:Ve-dep-dao-ly-son-nhin-tu-tren-cao-1.jpg
quang-ngai/ly-son#3: File:Ly Son Island 01 - panoramio.jpg
quang-ngai/thien-an#0: File:Ảo mờ Thiên Ấn .jpg
quang-ngai/thien-an#1: File:Chùa Thiên Ấn.jpg
quang-ngai/thien-an#2: File:Thiên Ấn .jpg
quang-ngai/thien-an#3: File:Cổng chùa Thiên Ấn.jpg
binh-dinh/thap-doi#0: File:0040323 Thap Doi Cham Hindu complex, Quy Nhon, Binh Dinh Vietnam 281.jpg
binh-dinh/thap-doi#1: File:0040323 Thap Doi Cham Hindu complex, Quy Nhon, Binh Dinh Vietnam 168.jpg
binh-dinh/thap-doi#2: File:0040323 Thap Doi Cham Hindu complex, Quy Nhon, Binh Dinh Vietnam 316.jpg
binh-dinh/thap-doi#3: File:0040323 Thap Doi Cham Hindu complex, Quy Nhon, Binh Dinh Vietnam 072.jpg
binh-dinh/banh-it#0: File:0040323 Thap Banh It complex, Nhon Hoa, Binh Dinh Vietnam 001.jpg
binh-dinh/banh-it#1: File:Thap Banh It, Nhon Hoa 02.jpg
binh-dinh/banh-it#2: File:Thap Banh It, Nhon Hoa 01.jpg
binh-dinh/banh-it#3: File:0040323 Thap Banh It complex, Nhon Hoa, Binh Dinh Vietnam 109.jpg
binh-dinh/eo-gio#0: File:Eo Gió - Nhơn Lý.jpg
phu-yen/ganh-da-dia#0: File:Gành Đá Đĩa - Phú Yên.jpg
phu-yen/ganh-da-dia#1: File:Ganh Da Dia (5383346663).jpg
phu-yen/ganh-da-dia#2: File:Ganh Da Dia in 2010.jpg
phu-yen/ganh-da-dia#3: File:Ganh Da Dia in 2008.jpg
phu-yen/mang-lang#0: File:Nhà thờ Mằng Lăng - Phú Yên.jpg
phu-yen/mang-lang#1: File:Mằng Lăng Church, side view.jpg
phu-yen/mang-lang#2: File:Mằng Lăng Church, front view.jpg
phu-yen/mang-lang#3: File:Nhà Thờ Măng Lăng -4.jpg
phu-yen/mui-dien#0: File:Mũi Điện- Đắk Lắk 02.jpg
phu-yen/mui-dien#1: File:Mũi Điện- Đắk Lắk 01.jpg
khanh-hoa/ponagar#0: File:Po Nagar tower temple east face, Mahisasuramardini Durga goddess on buffalo.jpg
khanh-hoa/ponagar#1: File:Nha Trang, Po Nagar Cham, North Tower (6223880651).jpg
khanh-hoa/ponagar#2: File:View of Nha Trang city.jpg
khanh-hoa/ponagar#3: File:Po Nagar restoration 01.jpg
khanh-hoa/nha-tho-nui#0: File:Nha Trang, Vietnam - 53120927853.jpg
khanh-hoa/nha-tho-nui#1: File:Christ the King Cathedral Nha Trang.JPG
khanh-hoa/nha-tho-nui#2: File:Ave Maria Square, Nha Trang.jpg
khanh-hoa/nha-tho-nui#3: File:Nha Trang Cathedral.jpg
khanh-hoa/hon-chong#0: File:2001-06-03 Hon-Chong Nha-Trang.jpg
khanh-hoa/hon-chong#1: File:Hon Chong from Co Tien beach.JPG
khanh-hoa/hon-chong#2: File:Hon Chong seen from the hill.JPG
khanh-hoa/hon-chong#3: File:Hon Chong rocks 2011.jpg
ninh-thuan/po-klong#0: File:Po Klong Garai 00.jpg
ninh-thuan/po-klong#1: File:Po Klong Garai Temple.jpg
ninh-thuan/po-klong#2: File:Po Klong Garai Temple 2.jpg
ninh-thuan/po-klong#3: File:Po Klong Garai Temple in Panduranga (Phan Rang).jpg
binh-thuan/mui-ne#0: File:Vietnam, Mui Ne sand dune.jpg
binh-thuan/mui-ne#1: File:Vietnam, Mui Ne sand dunes, trees on the sand.jpg
binh-thuan/mui-ne#2: File:Vietnam, Mui Ne sand dunes, blue sky and trees on the sand.jpg
binh-thuan/mui-ne#3: File:Vietnam, Mui Ne sand dunes.jpg
binh-thuan/po-sah-inu#0: File:Thap Po Sah Inu temples complex, Phu Hai, Vietnam 03.jpg
binh-thuan/po-sah-inu#1: File:Thap Po Sah Inu temples complex, Phu Hai, Vietnam (38690812995).jpg
binh-thuan/po-sah-inu#2: File:Thap Po Sah Inu temple Vietnam, entrance with a Cham pilgrim (25716485038).jpg
binh-thuan/po-sah-inu#3: File:Thap Po Sah Inu temples complex, Phu Hai, Vietnam 01.jpg
binh-thuan/ke-ga#0: File:Kê Gà Leuchtturm Phan Thiet - Mui Ne - Vietnam.jpg
binh-thuan/ke-ga#1: File:Ke Ga lighthouse (28763603501).jpg
binh-thuan/ke-ga#2: File:Ke Ga lighthouse (28222336734).jpg
binh-thuan/ke-ga#3: File:Ke Ga lighthouse (28734911362).jpg
binh-thuan/thap-nuoc#0: File:Tháp nước Phan Thiết.jpg
binh-thuan/thap-nuoc#1: File:Phan Thiết Water Tower - Bình Thuận Jan 1970 & Mar 1971 - Photo by Robert C Dash (9941844523).jpg
binh-thuan/thap-nuoc#2: File:Phan Thiết Aerial - Bình Thuận 1969 - Photo by Ken Thompson (9941754174).jpg
binh-thuan/thap-nuoc#3: File:Cà Ty River - Phan Thiết, Bình Thuận 1967 - Photo by Bob Kelly (9941754976).jpg
```
