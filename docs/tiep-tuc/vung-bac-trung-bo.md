# Bàn giao: vẽ 63 tỉnh theo vùng (nhánh `art/vung-bac-trung-bo` → `art/vung-nam-trung-bo`)

Cập nhật 17/11/2026, 11h (máy văn phòng). Đọc file này trước, rồi mục "Nam Trung Bộ" ngay dưới.

## Nam Trung Bộ — XONG 8/8 tỉnh (nhánh `art/vung-nam-trung-bo`, tách từ `art/vung-bac-trung-bo`, đã push)

- `content_ntb.py` (8 tỉnh), `landmarks_ntb.py` (21 địa danh, ảnh đã soát), 39/39 tấm Codex, 8 tỉnh đã build
  (`src/renderer/art/<tỉnh>.png` + `index.js`); nền mới `beach` (game.js: Khánh Hòa, Bình Thuận); CREDITS 123 ảnh.
- Đã so 5 tấm r1 mới với ảnh gốc, xem `review.png` và xem thử `?xem` đủ 25/25 cả 6 tỉnh, console sạch.
  Chưa chạy app Electron thật.
- Đà Nẵng: đổi công trình xây cuối giữa làng từ Cầu Rồng sang tượng Quan Âm Linh Ứng (chỉ sửa `spec.json`, KHÔNG sửa
  content): cầu dài thu vào ô 32 px chỉ cao ~4 px, bị hàng trước che. Cầu Vàng cũng dẹt như vậy. Cầu Rồng vẫn có
  trong cảnh xa.
- Nhà thờ Mằng Lăng (Phú Yên) vẽ màu kem, ngoài đời xám đen — vẽ lại tấm `phu-yen/r1` nếu người dùng chê.
- Hạn mức ảnh Codex (ChatGPT Plus) tính RIÊNG với hạn mức token trong trang "Giới hạn gói": còn token vẫn có thể
  báo "image tool's usage limit was reached" / "does not offer its native image tool". Máy văn phòng chạy Codex qua
  công cụ Bash của Claude được (route_media của skill).
- Làm tiếp: người dùng mở PR `art/vung-nam-trung-bo` → `main` (gồm cả Bắc Trung Bộ nếu PR đó chưa merge), rồi trên
  `main` chạy `make_wiki.py` gắn link wiki cho Bắc + Nam Trung Bộ; vùng kế: Tây Nguyên (đã có nhánh
  `origin/art/vung-tay-nguyen` — xem `docs/tiep-tuc/vung-tay-nguyen.md` trên nhánh đó trước khi làm).
- Đã soát: lò gốm Bàu Trúc (Ninh Thuận) vẽ thành lò nung mái vòm thay vì đốt lộ thiên — chấp nhận được.
- Không có ảnh dùng được → đổi: Mỹ Sơn → Hội quán Phúc Kiến; Quảng Ngãi không có địa danh thật (xây cuối = guồng xe
  nước sông Trà, không mang tên công trình); Mũi Điện → cánh đồng Tuy Hòa.

---

Phần dưới: bàn giao cũ (16/11/2026, 18h). Đọc file này trước, rồi các mục "Làng 25 công trình", "QUY TẮC ĐA DẠNG", "VẼ ĐỊA DANH THEO
ẢNH THẬT" trong `CLAUDE.md`.

## Người dùng muốn gì + đã chọn

- Hành trình 63 tỉnh CŨ; MỖI tỉnh 25 công trình riêng (2 hàng: 13 sau + 12 trước) + 9 cảnh xa, mỗi tỉnh một vibe.
- Địa danh nổi tiếng PHẢI giống ngoài đời, "không muốn bịa ra hình": chỉ địa danh có ảnh Wikimedia (giấy phép tự do)
  đã soát bằng mắt mới mang tên thật và được vẽ lại theo ảnh; còn lại là nghề, món ăn, thiên nhiên, đời sống
  KHÔNG mang tên công trình cụ thể. Chê bản cũ "các hình vẽ rất giống nhau" → quy tắc đa dạng (tối đa 4 công trình tâm
  linh / tỉnh, món chung chỉ 1 tỉnh / vùng, mỗi tỉnh 1 palette).
- Làm TỪNG VÙNG MỘT, mỗi vùng một nhánh + PR; người dùng tự mở PR trên web (không dùng `gh`).
- Người dùng đã đồng ý chạy Codex cho các vùng (lần gần nhất: "xay tiep cac vung khac"). Vẫn nên báo trước mỗi vùng.

## Đã xong (đã push)

- `main`: ĐBSH (10 tỉnh), Đông Bắc (11), Tây Bắc (4).
- Nhánh này (chưa merge, ghép thử với `feat/npc-63-tinh` + `feat/link-wiki-cong-trinh` không xung đột):
  Bắc Trung Bộ 6 tỉnh (Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Trị, Huế): `content_btb.py`, `landmarks_btb.py`
  (13 địa danh), 30 tấm Codex, `src/renderer/art/<tỉnh>.png` + `index.js`, `CREDITS-ANH.md` 102 ảnh.
  Đã so từng tấm ảnh thật với ảnh gốc, xem review.png.

## Tiến độ

| Vùng | Tỉnh | Trạng thái |
|---|---|---|
| ĐBSH, Đông Bắc, Tây Bắc | 25 | xong, đã merge |
| Bắc Trung Bộ | 6 | xong, nhánh này |
| Nam Trung Bộ | 8 | xong, nhánh `art/vung-nam-trung-bo` |
| Tây Nguyên | 5 | chưa làm |
| Đông Nam Bộ | 6 | chưa làm |
| ĐBSCL | 13 | chưa làm |

Không có tấm nào đã xếp mà chưa vẽ (mọi `.refs` của Bắc Trung Bộ đã vẽ xong).

## Chưa kiểm chứng

- Bắc Trung Bộ CHƯA xem thử trong trình duyệt riêng (chỉ thấy Huế hiện đúng trong bản ghép thử 3 nhánh) và chưa chạy
  app Electron thật.
- Ngọ Môn: 3 cửa vòm vẽ thành lỗ trong suốt (nhìn xuyên qua) — chấp nhận được, vẽ lại nếu người dùng chê.
- Biển Thiên Cầm (Hà Tĩnh) vẽ thấp, dẹt so với ô 30×32 — có thể trông nhỏ.

## Làm tiếp

1. Lấy nhánh (máy khác cần tải lại ảnh thật vì `ref/` và `*.refs` không vào git):
   ```
   git fetch origin && git checkout art/vung-bac-trung-bo
   npm install && node node_modules/electron/install.js
   ```
2. Vùng mới: tạo nhánh `art/vung-nam-trung-bo` từ nhánh này (hoặc từ main sau khi merge).
3. Quy trình "ảnh trước" cho mỗi vùng:
   1. `python -I -X utf8 art-src/preview_refs.py <ảnh.png> "tỉnh/id=từ khoá" ...` → xem ảnh, loại ảnh sai
      (Commons hay trả ảnh sai: nhà thờ Ba Lan thay Sa Pa, cổng Hữu Nghị phía Trung Quốc...).
   2. Viết `art-src/landmarks_<vùng>.py` (ghi đích danh `"File:..."`) và `art-src/content_<vùng>.py`
      (mẫu `content_btb.py`; index 6 hàng sau = công trình xây cuối; mục có ảnh thêm trường `"real"`).
   3. Thêm `content_<vùng>` vào vòng `EN` trong `art-src/make_ref_prompts.py`.
   4. `python -I -X utf8 art-src/make_prompts.py content_<vùng>` → `fetch_refs.py landmarks_<vùng>` →
      `make_ref_prompts.py landmarks_<vùng>`. Commit nội dung.
   5. Codex (3 luồng song song): `bash art-src/run_sheets.sh <tỉnh> <tỉnh>` — bỏ qua tấm đã có.
   6. Soát `gen-r*` với ảnh gốc (lệch → sửa mô tả trong landmarks, `make_ref_prompts.py landmarks_<vùng> <tỉnh>`,
      xoá `gen-r1`, chạy lại) → `build_province.py <tỉnh…>` → xem `provinces/<tỉnh>/review.png` →
      `make_credits.py` → xem thử `?xem` trên trình duyệt → commit `art(<vùng>): ...` → push.

## Điểm yếu / cảnh báo

- `run_*.sh` dùng `route_media.py` của skill `generate2dmedia` nếu có (máy văn phòng, hoặc biến `ROUTE_MEDIA`), không
  thì tự lùi về `art-src/codex_image.py` (gọi thẳng `codex exec`, đã vẽ thử đúng tấm `hue/a` ngày 17/11/2026).
- MÁY NHÀ (không có skill): Codex CLI 0.169 cài ở `C:\Users\phank\.codex-cli\codex.cmd` (chép ra ngoài AppData: app
  Claude dạng MSIX chuyển hướng `AppData\Roaming`, nên `npm i -g` từ trong app thì terminal thường không thấy).
  ⚠️ Chạy Codex từ TERMINAL THƯỜNG (tab Terminal của app, file `.cmd`, Git Bash `"C:\Program Files\Git\bin\bash.exe"`),
  KHÔNG qua công cụ Bash/PowerShell của Claude: trong app, code-mode host của Codex lỗi "cannot find the path
  specified" → không vẽ được. PowerShell chặn file `.ps1` (execution policy) → dùng `.cmd`.
  Hết hạn đăng nhập ("refresh token was already used") → `codex.cmd logout` rồi `codex.cmd login`.
- ⚠️ KHÔNG chạy lại `make_prompts.py` cho tỉnh đã có tấm r*/s*: ghi đè spec.json, mất phần trỏ sang tấm vẽ theo ảnh.
- Codex vẽ ảnh phong cảnh thành khung chữ nhật có nền (Hồ Ba Bể lần đầu) → mô tả phải ghi "free-standing object,
  NO background, NO rectangular frame".
- Wikimedia hay trả 429 khi tìm nhiều: `preview_refs.py` chậm (có thể > 10 phút) — chạy nền.
- Nhánh `art/ve-cac-vung` ở thư mục chính văn phòng (3 commit chưa push: 2ef4e15, b9a7f10, merge 0b06d20) là bản cũ
  của Đông Bắc, đã thay bằng `art/vung-dong-bac` (đã merge). ĐÃ BỎ — không push, không merge.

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
