# Thử nghiệm trước phát hành — 19/11/2026

Hai đợt: 200 người (5 nhóm) + 400 người (8 nhóm), mỗi nhóm một agent đọc code đóng vai; kèm bot chơi thật trên bản
trình duyệt (đồng hồ ảo, đi hết 63 tỉnh, ngủ máy 8 h, sửa save tay). Mục đánh dấu **[đã tái hiện]** là bot chạy
thật; **[theo code]** là đọc code; **[chưa chắc]** cần chạy app thật mới biết. Mục tiêu bản thử kín trên itch.io.

## A. Phải sửa trước khi phát hành

### Đợt 1
1. Save hỏng / `v` lạ → coi như người mới, 10 s sau ghi đè file cũ, không có `.bak` (main.js `load-state`/`save-state`, game.js `init`).
2. Save có mã công trình không còn trong game → `frame()` văng, làng đứng hình vĩnh viễn **[đã tái hiện]**.
3. `focusable: true` → bấm làng là cướp bàn phím của Word/Outlook.
4. Không chặn `will-navigate` / `setWindowOpenHandler` → kéo file vào làng là cửa sổ chuyển trang.
5. `arrive()` cắt tiến độ còn `cost() - 1` = 299 → quên bấm "Lên tàu" là mất phím.
6. Lộ khi chia sẻ màn hình / toàn màn hình (nút 48×48 vẫn trên cùng) → `setContentProtection(true)` + tự thu nhỏ khi có cửa sổ toàn màn hình.

### Đợt 2
7. **Gõ tiếng Việt bằng Unikey/EVKey bị đếm gấp ~2 lần** [theo code]: Unikey gửi Backspace + ký tự giả qua SendInput; libuiohook không lọc cờ `LLKHF_INJECTED` (đã grep: không có), main.js đếm mọi keydown. Người dùng bộ gõ Windows chậm gấp đôi người dùng Unikey; số phím khoe trên hộ chiếu là số ảo. Sửa: lọc phím inject trong patch libuiohook (lưu ý RDP cũng là inject), hoặc gộp phím cách nhau < 8 ms; đếm `keyup` thay `keydown` để bỏ lặp phím giữ.
8. **Gõ phím khi chưa chọn quê → đóng dấu tỉnh "null"** **[đã tái hiện]**: hook đếm cả khi bảng chọn quê đang mở; 15.000 phím → 25 nhà chung → `finishProvince` ghi `stamps["null"]`, HUD "2/63", bấm biển tỉnh → `openJourney` văng `TypeError` vĩnh viễn. Khay "Xem thử các tỉnh" còn đóng được bảng chọn quê. Sửa: `keyIn` không xây khi `!J.cur`; `finishProvince` chặn; init xoá `stamps.null`.
9. **Save hợp lệ nhưng sai kiểu → app chết, khay "Xây lại" cũng vô dụng** [theo code]: `api.onKeys` / `onResetRequest` chỉ đăng ký ở cuối `init`; `journey.cur = 'xxx'`, `stamps = null`, `villagers = {}`… làm throw trước đó → cửa sổ trống, không đếm, không reset được. Sửa: bọc init try/catch → `.bak` + `freshState()`; đăng ký reset trước; ép kiểu từng trường.
10. **Số khổng lồ trong save → treo** [theo code]: `chestMeter: 1e12` → vòng `while` 6 tỉ lượt; `openChest` / `askChu` có `while (canBuild() && progress >= cost())` KHÔNG có guard (game.js:515, 1537). `totalKeys` là chuỗi → nối chuỗi, toast mốc mỗi 50 ms, toastQueue không trần. Sửa: clamp khi nạp, thêm guard, trần toastQueue.
11. **Exe giữ nguyên tài nguyên Electron** [theo code]: `signAndEditExecutable: false` → icon Electron, "Company: GitHub", Task Manager › Startup hiện "Electron"; antivirus thấy "Electron không ký + hook bàn phím + chạy từ Downloads" → dễ gắn cờ keylogger. Sửa: bật lại rcedit (bỏ dòng đó), ký số nếu có.
12. **Hook phím rớt thì im lặng mãi** [theo code, chưa chắc tần suất]: `hookOk` chỉ đặt lúc khởi động; không dùng `powerMonitor` (resume / unlock) để gắn lại; Windows tự gỡ hook LL khi callback chậm (sau ngủ, máy tải nặng). Sửa: `powerMonitor.on('resume'|'unlock-screen')` → stop/start; watchdog.
13. **Cửa sổ Admin đang focus → không đếm** [chưa chắc]: UIPI chặn hook của tiến trình thường khi foreground là cửa sổ elevated (Visual Studio, Task Manager, app kế toán "Run as administrator"). Ít nhất nên ghi trong Giới thiệu.

## B. Nên sửa (khó chịu)

### Hệ thống / máy
- Ngủ máy 8 h rồi mở: mưa + khách + lân + tàu tới dồn cùng lúc, 3–5 toast liên tiếp **[đã tái hiện]**. Sửa: trong `frame()` nếu `now - last > 30 s` thì dời các hẹn giờ EV.
- Nhắc "nghỉ tay 45 phút" ngay sau khi ngủ qua đêm (`activeMin` không reset) [theo code].
- Hồ sơ chuyển vùng: `userData` = Roaming → cache Chromium roam theo; 2 máy cùng user ghi đè save chéo. Sửa: `app.setPath('sessionData', LOCALAPPDATA)`, save kèm `savedAt`.
- Controlled Folder Access chặn ghi ảnh → báo "Chưa lưu (bạn đã huỷ)" sai.
- Ổ C đầy: `save()` đặt `dirty = false` dù ghi thất bại → không thử lại, không báo.
- "Khởi động cùng Windows" ghi đường dẫn thư mục giải nén → dời/cập nhật thư mục là mục Run chết; checkbox không phản ánh khi bị tắt ở Task Manager.
- OneDrive đồng bộ thư mục app ~280 MB; AppLocker / S mode chặn exe ngoài Program Files (cần NSIS per-user).
- `shell.openExternal` bị policy chặn → bấm công trình không có gì xảy ra, không báo.
- Đa màn hình: nhảy về màn chính, không lưu vị trí, kéo ra ngoài màn (đợt 1).
- Vẽ 30 fps khi đứng yên / ẩn; AudioContext không suspend; uiohook bắt cả chuột (đợt 1).

### Âm thanh
- Không tắt nhanh được khi có họp: nút nốt nhạc chỉ mở máy hát (2 click), nút loa vòng Tắt→Nhỏ→Vừa phải đi qua Vừa mới tắt; thu nhỏ / ẩn vẫn phát nhạc + tiếng rương; khay không có "Tắt tiếng".
- Tạm dừng không lưu → khởi động cùng Windows là nhạc tự phát sau 3 s, kể cả giữa cuộc họp.
- Hiệu ứng mức Nhỏ bị nhạc mức Vừa nuốt (~20 dB); nhạc Vừa không có limiter, bài trống "boom" dễ méo [chưa chắc, cần nghe].
- Tiếng click (sóng vuông 1 kHz, mọi nút kể cả trong bảng), talk, "cắc" của lân chói khi lặp cả ngày; chưa có lowpass trên master.
- `tick()` nhạc không trần khi `nextT` tụt xa sau `currentTime` → dồn nốt sau khi JS bị đóng băng [chưa chắc]; không lắng `onstatechange` → máy hát "đang phát" nhưng im.
- Đổi đêm/ngày đột ngột giữa bài (bpm nhảy, trống im giữa ô nhịp).

### Giao diện
- Bộ sưu tập mở từ khay khi chợ / ga đang mở → hiện ngầm bên dưới (`#panel` trước `#travel`, không z-index).
- Khay "Xây lại làng" khi đang thu nhỏ → hộp xác nhận hiện trong `#app` đang ẩn, bật lên bất ngờ lần sau (main.js:155 thiếu `setMini(false)`).
- Bong bóng thoại ở mép trái/phải bị cắt (cư dân đứng x=6, khách đi từ ngoài vào), 3 thợ chồng bong bóng.
- Toast đè đúng giữa làng (chỗ công trình biểu tượng), không bỏ qua được, hàng đợi không trần; máy hát (z-index 3) che nửa phải toast.
- Tương phản `--ink-mid` trên `--paper-dk` ≈ 2,7:1 (ô "Chưa có", thẻ chợ hết lượt).
- Tooltip native (`title=`) kiểu Windows lẫn với tooltip pixel của canvas.
- Nút "Nhỏ / Vừa" trên máy hát ghi trạng thái hiện tại trong khi nút khác ghi hành động.
- Hai bảng ảnh async (hộ chiếu / tổng kết) đè nhau khi bấm nhanh [chưa chắc].
- Icon `eye` cạnh `hide` dễ nhầm; `mute/sound1/sound2` khác nhau 1–2 px.

### Giữ chân / lan truyền (sinh viên gõ ~2.000 phím/ngày)
- Ngày 4–8 "đóng băng": ~2 nhà/ngày, không có gì mới trước tỉnh 2 (ngày 8); gõ 1.000 phím/ngày thì 15 ngày mới xong tỉnh đầu. Đề xuất: tỉnh đầu giảm giá, hoặc ×2 cho 500 phím đầu ngày.
- Chưa có gì để khoe ngày 2: hộ chiếu 62/63 ô xám; thẻ ảnh không có link tải / hashtag; không có khổ dọc 9:16; không có "thẻ công trình" bật ngay khi xây xong địa danh.
- Không thành tựu / cấp / so sánh; `DAILY_GOAL` 200 quá dễ.
- README không nói chỉ có Windows x64, không Mac, không S mode.

## C. Nội dung / chữ nghĩa
Chữ nghĩa nhìn chung rất chắc (504 câu NPC, 1.575 tên công trình gần như không sai sự thật). Cần sửa:
- "Tàu Thống Nhất" đi khắp 63 tỉnh: tuyến thật chỉ Hà Nội–Sài Gòn, ~25 tỉnh không có đường sắt → "Tàu xuyên Việt" / "Chuyến tàu Làng Gõ".
- `NORTH` gồm `btb` → Huế, Quảng Trị, Quảng Bình bày đào Tết; thực tế từ Quảng Bình vào chơi mai (game.js:1254).
- NPC binh-dinh/vo-su: "Tượng võ sĩ đứng ngay bên bờ biển Quy Nhơn" — không có tượng này [cần kiểm tra].
- wiki.js:26 bac-giang/vinh-nghiem → "Chùa Vĩnh Nghiêm (Bắc Ninh)": chùa ở Bắc Giang cũ [cần kiểm tra link]; tien-giang/so-ri → "Hồng ngọc mai" [cần kiểm tra].
- Ninh Bình "Làng thổ dân Kong" (đã dỡ 2019); Nam Định "Bánh nhà chung" [cần kiểm tra].
- Ký tự rớt phông Tiny5 trên thẻ khoe và toast: `→ ▲ ▼ ≈ ◀ ▶` → dùng icon pxui / chữ.
- Không nhất quán dấu: "Hòa Bình" (provinces) vs "Hoà / khoẻ / Huỷ" (CHU, index.html); "Khèn Mông" vs "H'Mông"; gạch nối "–" vs "-"; "Chủ nhật" vs "Thứ Hai"; "chánh tòa" vs "chính tòa".
- Hộ chiếu / tuần vẫn in "chuỗi 0 ngày", "≈ 0 trang" → ẩn khi = 0.
- Tết 2030: bảng ghi 02-02, một agent nói 3/2 — hai đợt trái nhau, cần tra lịch âm giờ Việt Nam.

## D. Nhỏ
- Icon toast nâng cấp đọc `lvl` lúc toast hiện (lệch khi lên 2–3 cấp liên tiếp); `S.days` là mảng → tổng kết luôn 0; `visited` > 63 → `done` sớm; `giveHat` với mũ lạ văng; rương đặt trúng gian chợ → bấm gian lại mở rương; `EV.nextLion` không reset khi tạo phiên mới (lân ra ngay); `radioVol` khi đang tạm dừng tự phát lại; ◀ ▶ dùng chữ thay icon; `#provName` 120 px cắt "Bà Rịa – Vũng Tàu"; hàng lọc bộ sưu tập gãy 2 dòng; thumb thanh cuộn 8 px cho 135 món; `#btnTrain` nháy vô hạn; `#hud.flash` trùng màu bevel; 24/504 câu NPC mở đầu "Chào bạn đến…", 1 câu trùng y hệt (yen-bai / dien-bien).

## E. Đã kiểm, KHÔNG phải lỗi
- HUD khi ghé thăm với tên tỉnh dài "Bà Rịa – Vũng Tàu": đo thật `scrollWidth` = 834 = `clientWidth`, nút Thu nhỏ vẫn trong khung; chỉ nhãn tiến độ bị cắt còn 79 px (nhỏ). Báo cáo "tràn" của nhóm giao diện là ước lượng sai **[đã đo]**.
- Múi giờ / DST: chợ phiên và `weekStart` nhất quán với `S.day`.
- Chạy 3 tuần liên tục: không thấy rò bộ nhớ mới (particles trần 300, bubbles dọn, LFO gỡ `onended`).
- Bấm 2 rương nhanh, bấm Lên tàu 2 lần, đổi tên thư mục khi chạy, 2 bản app: an toàn.
- Bot đi hết 63 tỉnh (753.546 phím, 63 ngày ảo): 0 lỗi; save ~10 KB; 0,4 ms/khung.

---

# Sau vòng sửa 1–2 (nhánh fix/truoc-khi-phat-hanh, tới commit 816dd05)

Đã sửa: toàn bộ mục A (13 lỗi phải sửa) và phần lớn B hệ thống / âm thanh / giao diện (xem CLAUDE.md mục
"TRƯỚC KHI PHÁT HÀNH"). Bot đi hết 63 tỉnh trên bản đã sửa: 0 lỗi; app Electron khởi động sạch.

## Vòng 3 phát hiện (CHƯA sửa — làm tiếp từ đây)

### Phải sửa
1. **Đếm phím đo bằng thời điểm JS xử lý** (main.js `startKeyHook`): main thread bận (đang fsync save) thì keydown +
   keyup thật xếp hàng rồi xử lý liền nhau → hiệu ≈ 0 ms → mất phím. Dùng `e.time` của sự kiện uiohook (mili-giây lúc phím
   xảy ra) thay `performance.now()`.
2. **Gõ chồng phím (rollover) mất ~5–10 %**: `lastDown` là một mốc chung; A xuống, B xuống, nhả A < 8 ms sau B-down → A
   không tính. Sửa: hàng đợi mốc keydown, mỗi keyup lấy mốc CŨ NHẤT; xoá hàng đợi khi > 8 mốc (giữ phím lặp).
3. **Hover 200 ms không có hẹn giờ** (game.js mousemove): rê tới công trình / NPC / gian chợ rồi ĐỨNG YÊN > 200 ms và
   bấm → chưa `setInteractive` → click xuyên xuống app dưới; con trỏ không đổi. Sửa: `setTimeout` đặt interactive khi vẫn
   trúng; `rt.hoverSince = 0` ở mouseleave.
4. **Tooltip công trình bên phải lệch tới 190 px**: `Math.min(620, x*2)` là trần của khổ 680 → `W*2 - 60`.
5. **Toast "Đã tắt tiếng" chỉ sai đường**: bấm biểu tượng khay = thu nhỏ / hiện làng; phải CHUỘT PHẢI → "Tắt / bật tiếng".
6. **README lỗi thời** (người thử trên itch đọc đầu tiên): 7 cư dân, 10 công trình, 4 bậc hiếm, emoji; thiếu 63 tỉnh / chợ
   phiên / hộ chiếu; thiếu Windows 10 x64, không Mac, không S mode, SmartScreen tiếng Việt "Thông tin thêm → Vẫn chạy",
   cửa sổ Admin không đếm, "thu nhỏ trước khi chơi game toàn màn hình".
7. `init`: `.bak` đọc được nhưng thiếu `v` → note vẫn 'bak' → toast "khôi phục" trong khi là làng mới; đặt 'corrupt'.

### Nên sửa (nhỏ)
- Tổng kết tuần in "Khoảng 0 trang giấy A4" khi tuần < 1.500 phím → ẩn.
- `TET_DAY` 2030: ghi 02-02, một nguồn nói 03-02 — tra lịch âm giờ Việt Nam rồi chốt.
- `NORTH` bỏ `btb` nhưng chú thích ghi "từ Thanh Hoá trở ra" → chọn một: tách Thanh Hoá / Nghệ An / Hà Tĩnh (đào) khỏi
  Quảng Bình trở vào (mai).
- "Ẩn hẳn" khi đã mini: `setMini(true)` gọi `win.show()` rồi `hide()` → nháy một khung; `if (!mini) setMini(true)`.
- CLAUDE.md mục Sự kiện còn ghi KEY_MILE 10.000 (code 8.000).
- `#provName` 120 px cắt "Bà Rịa – Vũng Tàu"; `#btnTrain` nháy vô hạn; tương phản `ink-mid` / `paper-dk`.
- Toast đè giữa làng (che công trình biểu tượng): dời / rút ngắn.
- Tỉnh ĐẦU rẻ hơn (vd 120 + 10n ≈ 6.000) cho người gõ ít — ngày 4–8 đóng băng là lý do bỏ game số 1.
- Nội dung: NPC binh-dinh/vo-su "tượng võ sĩ bờ biển Quy Nhơn"; wiki Vĩnh Nghiêm "(Bắc Ninh)"; sơ ri "Hồng ngọc mai";
  Ninh Bình "Làng thổ dân Kong"; "Hoà / Hòa".

### Cần chạy app thật để biết
- `dialog.showSaveDialog(win)` / `showMessageBox(win)` với cửa sổ `focusable:false` + always-on-top: hộp thoại có lên
  trước, nhận bàn phím không; "Giới thiệu" khi đã "Ẩn hẳn" (owner đang hide).
- `uIOhook.stop()` → `start()` sau mỗi lần mở khoá có gắn lại được không.
- `signAndEditExecutable: true` → `npm run dist:win` có chạy được trên máy này không (trước đây tắt, chưa rõ vì sao).
- Bật "Ẩn làng khi chia sẻ màn hình": cửa sổ trong suốt có bị đen trên máy Windows 10 cũ không.

### Bỏ qua cho bản thử kín
Khởi động cùng Windows ghi đường dẫn thư mục giải nén / OneDrive / AppLocker / S mode (cần NSIS, ghi README); SFX bị nhạc
nuốt, click chói, đổi ngày-đêm giữa bài (đợi người thật nghe); thẻ công trình, khổ 9:16, hashtag, thành tựu, tooltip
native, nhãn Nhỏ/Vừa, icon eye/hide, câu NPC "Chào bạn đến…"; Admin focus (đã ghi Giới thiệu).

---

# Vòng 4–5

- Vòng 4 (soát cuối): đồng hồ sự kiện phím nhảy ~15,6 ms → đổi quy tắc nhận phím bơm (cùng bước `e.time` VÀ tới JS
  sát nhau < 2 ms), lưu save bất đồng bộ, bản thứ hai `app.exit(0)`. Mô phỏng: `node docs/sim-dem-phim.js`.
- Vòng 5 (soát toàn nhánh + 150 người chơi thử kín): 2 lỗi do vòng 2 sinh ra — chọn quê xong bảng hiện lại (đã tái hiện),
  tạm dừng nhạc không được nhớ khi mở app; cùng các mục: lưu khi thoát có thể bị lần lưu định kỳ chen, toast / máy hát
  nằm trên bảng, tắt tiếng khi đang thu nhỏ, lưu trước khi đọc xong save, rương tràn bị vứt (giờ để dành), chữ nghĩa cho
  người mới ("Xong làng", "Trùng!", "Hành trình", hộp "Xây lại" xoá làng, chữ kỹ thuật trong Xem thử), lần đầu bật
  khởi động cùng Windows. Đã sửa hết; bot đi hết 63 tỉnh sạch.
- Còn để sau bản thử kín: bảng chọn quê có ô tìm / lọc vùng; Xem thử chỉ cho xem tỉnh đã tới; icon Hộ chiếu trùng icon
  Bộ sưu tập; nút "Khoe" trong toast đóng dấu; tuỳ chọn chữ to cho màn 125 %.
