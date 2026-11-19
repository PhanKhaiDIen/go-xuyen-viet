# Làng Gõ — ứng dụng Electron (Windows)

Ngôi làng pixel nằm trên taskbar, lớn lên theo số phím người dùng gõ. Chỉ ĐẾM phím, không đọc mã phím,
không gửi dữ liệu đi đâu. Lưu tại `%APPDATA%\Lang Go\lang-go-save.json`.

## ⚠️ Quy tắc bắt buộc

- **KHÔNG thêm attribution vào commit/PR**: không `Co-Authored-By: Claude`, không "Generated with Claude Code".
  Repo chỉ có một contributor là người dùng.
- **Mỗi tính năng một nhánh mới từ `main` rồi mở PR**, không commit thẳng vào `main`.
  Tên nhánh: `<loai>/<mo-ta-ngan>` (vd `feat/den-cua-so-ban-dem`, `fix/hitbox-ruong`).
- **Commit chuyên nghiệp** — tiếng Việt KHÔNG dấu, theo Conventional Commits:
  - Tiêu đề `<loai>(<pham-vi>): <mo ta>` — loai: feat · fix · docs · refactor · style · perf · test · chore · art;
    phạm vi: hud · village · art · sprites · game · main · tray · tools · docs… Mệnh lệnh, viết thường,
    ≤ 72 ký tự, không chấm cuối. Vd `feat(village): them den cua so sang vao ban dem`.
  - Dòng trống → thân: 1-2 câu VÌ SAO (vấn đề / yêu cầu) rồi gạch đầu dòng THAY ĐỔI GÌ, xuống dòng ~72 ký tự.
    Chân nếu cần: `BREAKING CHANGE: …` (đổi định dạng file lưu không tương thích).
  - Mỗi commit MỘT thay đổi logic (tách code / tài liệu / art khi độc lập); `git add` đúng từng file.
  - Trước khi commit: `node --check` các file JS đã sửa + `git diff --stat`.
  - Message nhiều dòng: ghi ra file tạm rồi `git commit -F <file>` (tránh lỗi quote/encoding trên Windows).
  - Mô tả PR cũng tiếng Việt không dấu: vì sao, thay đổi gì, đã soát thế nào.
- **Hạn chế dùng Codex**: việc Claude tự làm được thì tự làm; HỎI TRƯỚC khi chạy Codex sinh ảnh.
- Không có bundler/test framework: luôn `node --check` file JS đã sửa và soát bằng trình duyệt.

## Kiến trúc

```
src/main.js              Electron: cửa sổ trong suốt 850×164 luôn trên cùng, góc phải dưới; đếm phím toàn hệ
                         thống (uiohook-napi, gửi lô 50ms); khay hệ thống; lưu/đọc file save; kéo cửa sổ
src/preload.js           cầu nối window.langgo (onKeys, loadState/saveState, setMouse, dragBy…)
src/renderer/index.html  HUD (#hud) + canvas làng (#village) + toast + bảng Bộ sưu tập + hộp xác nhận
src/renderer/style.css   giao diện HUD 28px, toast, bảng sưu tập
src/renderer/game.js     logic: hằng số cân bằng ở đầu file (W=425 H=66 GY=56 logic), xây dựng,
                         rương, độ hiếm, chuỗi ngày, cư dân, render 30fps, hitTest, lưu 10s/lần
src/renderer/art.js      vẽ: ưu tiên sprite trong atlas (spr()), thiếu ảnh thì lùi về hình vẽ bằng code
src/renderer/sprites.png atlas 2x (SINH TỪ art-src — đừng sửa tay)
src/renderer/sprites.js  window.SPRITES {img, frames {key: [x,y,w,h,(neo x)]}, vil {stand, sleep, hats}}
art-src/                 ảnh gốc Codex (gen-*/generated.png + prompt) và build_atlas.py
```

- Canvas thật 850×132, `ctx.setTransform(2,…)` → mọi toạ độ vẫn là logic 425×66; sprite lưu ở 2x.
- KHỔ RỘNG 850 (người dùng 11/2026: công trình "hơi nhỏ" → "dài hơn 1 xíu và giữ chiều cao"): bố cục gốc thiết kế
  cho 340, giờ nhân `WIDE` = 425/340. spec.json VẪN ghi w / h / x theo khung 340; `build_province.py` giãn chiều rộng
  (+ x cảnh xa) theo `WIDE`, hàng sau cao thêm cùng tỉ lệ tối đa 46, hàng trước giữ trần cũ. Đổi khổ thì sửa đồng
  bộ `W` (game.js), `WIDE` (build_province.py), `WIN_W` (main.js), 850px (style.css, index.html) rồi dựng lại mọi tỉnh.
  60% công trình bị giới hạn bởi chiều RỘNG ô nên khổ rộng làm chúng to ra; tháp / tượng (giới hạn chiều cao) thì không.
- Biểu tượng (toast, bộ sưu tập) dùng `prepIcon()` cũng 2x.
- `?demo=200` giả lập 200 phím/giây; `window.__langgo` (keyIn, openChest, openCollection, state, rt, spawnChest) để thử.
  `keyIn(n)` kẹp n ≤ 60 mỗi lô (một lô 50 ms của main không thể có hơn 60 phím người thật) — thử với số lớn thì gọi nhiều lần.
- TRƯỚC KHI PHÁT HÀNH (19/11/2026, hai đợt thử 600 người chơi giả + bot, báo cáo `docs/thu-nghiem-11-2026.md`, nhánh
  `fix/truoc-khi-phat-hanh`):
  - ĐẾM PHÍM: main.js đếm lúc NHẢ phím (giữ phím lặp chỉ 1). Phím bơm của Unikey / EVKey (Backspace + ký tự giả, lồng
    trong lúc phím thật đang giữ) = cặp nhấn→nhả MỚI NHẤT cùng / kề bước `e.time` (đồng hồ sự kiện nhảy ~15,6 ms) VÀ tới JS
    sát nhau < 2 ms (`performance.now` lúc nhận) → bỏ; còn lại ghép với lần nhấn CŨ NHẤT (gõ chồng phím đủ). Mô phỏng
    `node docs/sim-dem-phim.js`. Ghi save bất đồng bộ (`fs.promises`, nối tiếp) để main không bận làm dồn sự kiện phím.
    Phím do phần mềm gửi (SendKeys, AutoHotkey) cũng bị coi là phím bơm, không tính. Vì thế số đếm ít hơn keydown ~30 % với người gõ tiếng Việt → `cost` =
    230 + 20n (≈ 11.500 / tỉnh; tỉnh ĐẦU 120 + 9n ≈ 5.700 cho người gõ ít), sau 63 tỉnh 1.200; `MAX_CARRY` 1.200 giữ tiến độ khi chờ tàu / sang tỉnh mới;
    `KEY_MILE` 8.000; `ORDER_NEED` [600, 1200, 2000, 3200]. Hook gắn lại ở `powerMonitor` resume / unlock-screen.
  - SAVE: ghi tạm + fsync, giữ `.bak.json`; file hỏng → đổi tên `.hong-<ts>.json` rồi đọc `.bak`; `load-state` trả
    `{state, note}` (note: null | 'bak' | 'corrupt' | 'missing'); save JSON hợp lệ nhưng sai kiểu → renderer gọi
    `quarantine-save` rồi làng mới. `sanitize(S)` trong game.js ép kiểu / kẹp số / bỏ id lạ MỌI trường; init đăng ký
    nút Xây lại + bộ đếm TRƯỚC khi đọc save; `frame()` có try/catch. Thoát: main chờ renderer `flush` ≤ 800 ms.
  - CỬA SỔ: `focusable: false` (bấm làng không cướp bàn phím), chặn `will-navigate` + cửa sổ mới, `spellcheck: false`,
    vị trí lưu `settings.json` (userData) và kẹp vào màn hình gần nhất (`clampBounds`); cache Chromium ở LocalAppData;
    `setContentProtection` theo tuỳ chọn khay "Ẩn làng khi chia sẻ / chụp màn hình" (MẶC ĐỊNH TẮT — bật thì Snipping
    Tool / OBS cũng không chụp được làng). Công trình / NPC / gian chợ chỉ bắt chuột sau khi rê ≥ 200 ms (bấm nhanh vào
    Excel phía sau không bị nuốt); rương / cư dân bắt ngay.
  - CHƯA CHỌN QUÊ: `keyIn` chỉ đếm, không xây (bản cũ đóng dấu tỉnh "null"); mọi lối đóng bảng đều quay về chọn quê.
  - NGỦ MÁY: `afterSleep(gap)` khi đồng hồ tường nhảy > 30 s dời hẹn giờ EV / tàu / trò chuyện, không dồn sự kiện.
  - TIẾNG: nút loa bấm = bật / tắt (chuột phải đổi mức), nút nốt nhạc bấm = phát / tạm dừng (chuột phải mở máy hát);
    khay "Tắt / bật tiếng" (`toggleMute`, `S.muteWas`); thu nhỏ / ẩn hẳn thì `MUSIC.pause()` tạm, mở lại phát tiếp;
    `S.musicPaused` giữ qua lần mở sau. SFX có lowpass 4,2 kHz; nhạc có compressor.
  - Toast: trần 8, gộp trùng, bấm để bỏ qua (`#toast.hit`); bảng (`#panel/#travel/#confirm`) z-index 3 nằm trên toast
    và máy hát. Rương đầy: `spawnChest` trả `'bank'` và để dành vào `S.chestBank` (tối đa `CHEST_BANK` 30), mở một rương
    là rơi tiếp một rương để dành. Lân: Tết gọi "lì xì", ngày thường gọi "quà".
  - LẦN ĐẦU CHẠY (chưa có file lưu): main bật "Khởi động cùng Windows" (bản zip không có lối tắt, tắt máy là quên game),
    `settings.startupSet` để chỉ làm một lần; renderer hỏi `first-run` sau khi chọn quê để báo bằng toast.
  - Chọn quê / chọn tỉnh xem thử: gọi startJourney / startPreview TRƯỚC `closeTravel()` (closeTravel mở lại bảng chọn
    quê khi chưa có quê). Thoát app: chỉ lần lưu xếp hàng sau khi gửi `flush` mới báo xong; bấm Thoát lần hai khi đang
    chờ thì bỏ qua. `save()` không chạy trước khi init đọc xong save (`stateReady`).
  - Chợ: `S.market.maxDay` chặn họp lại phiên cũ khi đổi giờ máy lùi. Lân không đi / không bấm được khi ghé thăm.

## Hành trình 63 tỉnh

- `src/renderer/provinces.js`: `PROVINCES` = 63 tỉnh CŨ (người dùng chọn, trước sáp nhập 7/2025) — id, tên, vùng
  (`REGIONS` 8 vùng), toạ độ tỉnh lỵ gần đúng, địa danh nổi bật; `distKm`, `nextStations(cur, visited, 3)` = 3 ga gần
  nhất chưa đi (người chơi tự chọn ga).
- Save v2: `S.journey {home, cur, visited, stamps {id: {day, keys}}, keysHere, pending, done}`; save v1 tự nâng cấp,
  chưa có `cur` thì hiện bảng chọn quê (bắt buộc). Làng cũ thành làng quê.
- Xây đủ 10 công trình = xong tỉnh → `finishProvince` đóng dấu, `pending` → nút "Lên tàu" → `openStations` →
  `boardTrain` (7 giây, `drawTrain` vẽ bằng code) → giữa chuyến `arrive` xoá nhà, giữ cư dân/thú/đồ/rương.
  Khi chờ tàu không xây (`canBuild`), phím vẫn dồn tiến độ tối đa 1 công trình. Đi hết 63 tỉnh → `done`, quay lại
  nâng cấp + lễ hội như cũ.
- Thử: `__langgo.startJourney('hue')`, `openStations()`, `boardTrain(id)`, `openHomePick()`, `openJourney()`.
- GHÉ THĂM tỉnh cũ (người dùng: "đi tàu qua tỉnh khác thì không về tỉnh cũ được"): bấm biển tên tỉnh → `openJourney`
  liệt kê tỉnh đã đóng dấu → `boardTrain(id, 'visit')`; `rt.visit` (chỉ runtime, không lưu) → `viewProv()` /
  `viewBuildings()` dựng lại đủ 25 công trình theo kế hoạch tỉnh (không lưu nhà của tỉnh cũ). Khi ghé thăm: không vẽ
  công trường, cư dân không đi làm, phím vẫn xây tỉnh `cur`; nút "Về <tỉnh>" = `boardTrain(cur, 'return')`.
- HỘ CHIẾU (người dùng 18/11/2026: cần thứ để người chơi khoe → game lan truyền): nút "Hộ chiếu" trong bảng Hành trình
  → `openPassport` → `drawPassport()` vẽ canvas ẩn 1080×1080 (khung gỗ + giấy, số liệu, ảnh làng đang hiện chép từ
  `#village`, 63 ô dấu 7×9 theo thứ tự `PV.LIST`: đỏ = đã đóng dấu + ngày, vàng = đang xây). "Lưu ảnh" → IPC
  `save-passport` (hộp thoại lưu, mặc định thư mục Ảnh), "Chép ảnh" → `copy-passport`. main.js chỉ nhận data URL PNG,
  giải mã lại bằng nativeImage. Ảnh KHÔNG gửi đi đâu (giữ cam kết riêng tư). Electron 45 không còn
  `clipboard.writeImage` → dùng `clipboard.write([new ClipboardItem({'image/png': Blob})])`.
  Thử: `__langgo.openPassport()`, `__langgo.drawPassport()`.
- TỔNG KẾT TUẦN (người dùng 19/11/2026, trong danh sách tính năng lan truyền): save có `S.days {ngày: {k phím, b công
  trình, c rương, n món mới, p tỉnh đóng dấu}}` (chỉ SỐ ĐẾM, giữ 35 ngày — `pruneDays`) và `S.weekSeen` (thứ Hai đã báo).
  `bumpDay(f)` gọi ở keyIn / completeBuild / openChest / finishProvince. Sang tuần mới (`checkWeek` lúc khởi động và khi
  đổi ngày) mà tuần trước có gõ → toast một lần. Nút "Tổng kết tuần" trong bảng Hành trình → `openWeekly(mon)` (mặc định
  tuần trước nếu có số liệu, nút đổi Tuần này / Tuần trước) → `drawWeekly` vẽ thẻ 1080×1080: 4 ô số (phím + % so với
  tuần trước, công trình, tỉnh, rương), biểu đồ cột 7 ngày (ngày cao nhất màu vàng), ngày chăm nhất, quy ra trang A4, ảnh
  làng. Khung thẻ dùng chung `paperCard()` với hộ chiếu, bảng nút dùng chung `picPanel()`; lưu ảnh qua `save-passport`
  với `kind = 'week'` (tên file `tong-ket-tuan-lang-go-<ngày>.png`). Thử: `__langgo.openWeekly()`, `weekStats(thứ Hai)`.
- BẤM CÔNG TRÌNH ĐÃ XÂY (người dùng chọn "Wiki, không có thì Google"): chỉ công trình riêng của tỉnh (key `<tỉnh>/<id>`).
  Có bài trong `window.WIKI` (`src/renderer/wiki.js`, SINH bởi `art-src/make_wiki.py` — chỉ kiến trúc / món ăn, bài
  CÓ THẬT trên vi.wikipedia; sửa `TITLE` / `SKIP` trong script rồi chạy lại, soát `art-src/wiki-review.txt`) →
  `api.openWiki(tên bài)` → IPC `open-wiki`; chưa có → `searchQuery` = "<tên> <tỉnh>" → `api.searchImages` → IPC
  `search-images` (tab Hình ảnh Google). main.js chỉ nhận chuỗi tên rồi tự dựng URL + `shell.openExternal`; trình duyệt:
  `window.open`. Tooltip "· bấm xem Wikipedia" / "· bấm xem ảnh"; nhà chung không mở gì.
- XEM THỬ CÁC TỈNH (người dùng muốn "test xem toàn bộ các tỉnh"): nút ống nhòm `#btnPreview` trên HUD, nút trong bảng Hành trình,
  menu khay "Xem thử các tỉnh" (IPC `open-preview`)
  hoặc `?xem` trên trình duyệt → `openPreviewList` (63 tỉnh, xanh = đã có hình riêng) → `startPreview(id)`.
  `rt.preview {id, step, auto}` (runtime) đè `viewProv()` / `viewBuildings()` = `fullVillage(id).slice(0, step)`;
  HUD thêm lớp `.preview` (ẩn tiến độ, hiện `#pvBar`: ◀ ▶, "Xây từng bước" 0,35 s/công trình, Danh sách, Thoát).
  Không đổi save, không lên tàu được khi đang xem thử; phím vẫn xây tỉnh thật.
- THU NHỎ LÀNG (người dùng 18/11/2026: người không rành máy ẩn xong "không biết bật lại"): nút `#btnHide` KHÔNG ẩn hẳn
  mà IPC `hide-window` → `setMini(true)` trong main.js co cửa sổ còn 48×48 (`MINI`) ở góc phải dưới, gửi `mini` cho
  renderer (`body.mini`: ẩn `#app`, hiện nút ngôi nhà `#mini` có vạch tiến độ, ngừng vẽ canvas). Bấm nút → `show-window`
  → mở lại đúng chỗ cũ (`fullPos`). Khay: bấm biểu tượng / "Hiện / Thu nhỏ làng" đổi qua lại, "Ẩn hẳn" mới ẩn cửa sổ;
  mở lại app từ Start menu (second-instance) cũng hiện làng.

- ÂM THANH (người dùng 19/11/2026 chọn trong danh sách gameplay): `src/renderer/sound.js` = `window.SFX`, tổng hợp bằng
  WebAudio (sóng vuông / tam giác + tiếng ồn lọc, thang ngũ cung), KHÔNG có file âm thanh. Nút loa `#btnSound` trên HUD đổi
  Tắt → Nhỏ → Vừa, lưu `S.sound` (0/1/2, MẶC ĐỊNH TẮT vì app chạy cả ngày). Âm: `click` (mọi nút), `build`, `chest(bậc)`,
  `stamp`, `train` / `arrive`, `firework(far)` (pháo mùa lễ nhỏ hơn), `guest`, `talk` (bấm cư dân / NPC), `rainbow`,
  `chime`; mưa = `SFX.setRain` gọi mỗi khung trong `updateEvents`. KHÔNG phát tiếng theo từng phím gõ (gõ cả ngày sẽ phiền).
  Thử: `SFX.play('chest', 5)`, `__langgo.sfx`.
- NHẠC NỀN LO-FI TỰ SINH (người dùng 19/11/2026: "nhạc nền chill kiểu indie", chọn tự code thay vì tải nhạc vì nhẹ):
  `src/renderer/music.js` = `window.MUSIC`, máy tự soạn khi chạy (không file nhạc, không lặp y hệt): 6 vòng hợp âm jazz
  Đô trưởng đổi mỗi 8 ô nhịp, piano điện + nền êm + bass + trống swing nhỏ + giai điệu ngũ cung theo mô-típ 2 ô nhịp,
  tiếng vang (convolver), rung băng cát-xét (LFO vào detune), đĩa than rè. Xếp lịch trước 1,2 s (hẹn giờ 200 ms).
  Nút nốt nhạc `#btnMusic` đổi Tắt / Nhỏ / Vừa, lưu `S.music` (mặc định tắt), độc lập với `S.sound`. `updateEvents` gọi
  `MUSIC.setMood({night: 20-6 giờ, rain})`: đêm 62 bpm, bỏ trống, mờ hơn; mưa lọc thấp + vang hơn.
  Nghe thử không cần app: `await MUSIC.renderWav(giây, {song, night, rain, songSec, clean})` (`clean` = bỏ tiếng đĩa than
  lách tách + tiếng xì, dùng khi làm video vì qua loa ngoài nghe như rè) → Blob WAV (OfflineAudioContext;
  xuất dài > 60 s rất chậm, muốn nghe chỗ chuyển bài thì rút `songSec`).
- 10 BÀI LUÂN PHIÊN + MÁY HÁT (người dùng 19/11/2026: "làm thêm 7 bản, chạy luân phiên, có nút skip, pause, tắt"):
  bảng `SONGS` trong music.js — mỗi bài một bộ {giọng `key`, `bpm` [ngày, đêm], `swing`, đàn đệm `keys` ep / pluck (đàn
  tranh) / bell / organ, kiểu đệm `comp` block / arp / bossa / hold, giai điệu `lead` flute / whistle / bau (đàn bầu, luyến
  + rung) / bell, `drums` swing / boom / half / bossa / brush / shuffle / none, `bass` root / long / bossa / walk, thang
  `scale`, vòng hợp âm `progs`}. Bài ~3 phút (`SONG_SEC`), 2 ô nhịp cuối nhỏ dần, nghỉ 1,6 s rồi sang bài kế. Mỗi bài có
  cặp nút âm lượng riêng (`newFade`) nên bỏ qua bài thì chỉ bài cũ nhỏ đi. Thêm bài = thêm một dòng vào `SONGS`.
  Nút nốt nhạc mở máy hát `#radio` (đang tắt thì bật luôn mức Nhỏ): ⏮ / ⏸▶ / ⏭ / Nhỏ–Vừa / Tắt, tự cất sau 5 s không rê
  chuột hoặc khi bấm ra ngoài. Tạm dừng chỉ trong lúc chạy; `S.musicSong` lưu bài đang nghe để mở app phát tiếp.
  API: `MUSIC.next() / prev() / setSong(i) / pause() / resume() / toggle() / info() / onChange(fn)`.

## Làng 25 công trình, 2 hàng + hình riêng từng tỉnh (11/2026)

- Người dùng chọn: MỖI tỉnh 25 công trình RIÊNG (Codex), 2 hàng, ~11.500 phím/tỉnh (`cost` = 230 + 20 × số nhà, hạ từ 300 + 25n khi đổi sang đếm keyup 11/2026),
  thử Hà Nội trước rồi mới chạy loạt. Save v3 (`migrateRows` xếp save v2 vào 2 hàng).
- Ô 0-11 hàng TRƯỚC (`x = (17 + 28i) × WIDE`, đáy GY, nhà thấp ≤ 26), ô 12-24 hàng SAU (`x = (14 + 26j) × WIDE`, đáy GY − `BACK_DY` 5,
  công trình cao ≤ 46). Vẽ: cảnh xa → hàng sau → hàng trước; hitTest hàng trước trước.
- Mỗi tỉnh: `art-src/provinces/<id>/` gồm 4 prompt (a, b, c = công trình; d = cảnh xa), `gen-*/generated.png`
  (Codex, 3×3 ô, ảnh tham chiếu style = `art-src/gen-buildings/generated.png`) và `spec.json`:
  `buildings[]` theo THỨ TỰ XÂY {id, name, sheet, cell, row, pos (vị trí trong hàng tính từ trái), h, w} — công trình
  biểu tượng nhất xây CUỐI và đặt GIỮA; `backdrop[]` {id, sheet, cell, h, w, x}; `ground` {type: grass|pavement…}; `haze`.
- Dựng: `python -I -X utf8 art-src/build_province.py <id>` → `src/renderer/art/<id>.png` (nạp lười) + `meta.json`,
  rồi gộp mọi meta vào `src/renderer/art/index.js` (`PROVINCE_ART`). Xem `art-src/provinces/<id>/review.png`.
- art.js đăng ký công trình tỉnh vào `BUILDINGS["<id>/<công trình>"]`; `ART.drawBackdrop`; tỉnh chưa có hình
  dùng `GENERIC_PLAN` (nhà chung xen kẽ 2 hàng). Nền đất theo `ground.type` (`drawPavement` cho phố).
- LÀM THEO VÙNG (từ ĐBSH): viết `art-src/content_<vùng>.py` (mỗi tỉnh: `back` 13 công trình TRÁI→PHẢI, phần tử
  index 6 = biểu tượng xây cuối ở giữa; `front` 12; `backdrop` 9; `ground`) → `python -I -X utf8 art-src/make_prompts.py
  content_<vùng>` sinh a/b/c/d.txt + spec.json → chạy Codex (3 luồng song song, mỗi tỉnh 4 lượt, bỏ qua sheet đã có)
  → `build_province.py <tỉnh…>`. Nền: `pavement` (phố/cảng, đổi màu bằng plaza/brick/road), `village` (đường gạch
  nghiêng: path/pathDk/grass), `paddy` (đê + ruộng lúa), `river` (kè đá + sông gợn sóng: water/ripple), `beach` (bãi cát + mép sóng: sand/sandLt/sandDk/water/foam), mặc định cỏ.
- MÁY NHÀ không có skill generate2dmedia: `run_*.sh` tự dùng `art-src/codex_image.py` (Codex CLI ở
  `C:\Users\<user>\.codex-cli`). PHẢI chạy từ tab Terminal thường, không qua công cụ Bash/PowerShell của Claude (trong app
  Codex không vẽ được). Gói ChatGPT Plus có hạn mức ảnh / 24 giờ (~30-40 tấm) → báo "HET HAN MUC" thì chờ.
- QUY TẮC ĐA DẠNG (người dùng chê bản ĐBSH đầu "các hình vẽ rất giống nhau": 5-10/25 công trình là đền/chùa/đình
  mái ngói cam, cây đa / giếng / cổng làng lặp nhiều tỉnh, chung tông màu → vẽ lại cả 9 tỉnh):
  - TỐI ĐA 4 công trình tâm linh mỗi tỉnh, chỉ chọn cái có HÌNH DÁNG RIÊNG (tháp gạch, gác chuông, nhà thờ, vách đá…).
    Codex không biết di tích ít nổi tiếng → vẽ ra cùng khuôn "đền mái ngói cam".
  - Món chung (cây đa, giếng, cổng làng, lũy tre, ao sen, xe đạp/xe máy chở hàng, thuyền nan…) chỉ MỘT tỉnh trong vùng.
  - Lấp chỗ bằng nghề truyền thống, món ăn, thiên nhiên, công nghiệp / hiện đại, giao thông, đời sống riêng.
  - Mỗi tỉnh một `palette` (màu chủ đạo) → make_prompts ghi "Color direction" vào prompt.
  - ĐỊA DANH NỔI TIẾNG PHẢI GIỐNG NGOÀI ĐỜI (người dùng 16/11/2026: "để không bị trùng lặp"): trong content đánh dấu
    trường thứ 6 `"real"` → prompt thêm `REAL_NOTE` (vẽ đúng kiến trúc thật). Mô tả phải CỤ THỂ (vật liệu, số tầng /
    số mái, dáng mái / tháp, màu, chi tiết nhận diện), không chỉ ghi tên. Chỉ chọn địa danh đủ nổi tiếng để Codex
    biết; di tích ít người biết thì bỏ. Soát review.png: địa danh nào lệch so với thật → vẽ lại sheet đó.
- VẼ ĐỊA DANH THEO ẢNH THẬT (người dùng 16/11/2026: "không muốn bịa ra hình, phải thật sát với thực tế"):
  `art-src/landmarks_<vùng>.py` liệt kê địa danh (id, từ khoá, mô tả) → `fetch_refs.py` tải ảnh Wikimedia Commons
  GIẤY PHÉP TỰ DO (CC BY / BY-SA / CC0 / PD) về `provinces/<tỉnh>/ref/` (KHÔNG vào git) + `credits.json` + `ref/contact.png`.
  PHẢI soát contact.png bằng mắt: tìm kiếm Commons hay ra ảnh sai hẳn (ca sĩ, chùa Campuchia, logo...). Ứng viên khác:
  `preview_refs.py` (4 ảnh nhỏ / địa danh) → `fetch_refs.py --file tỉnh/id="File:..."`. Không có ảnh đúng → chuyển vào
  `NO_PHOTO` (giữ bản vẽ cũ, báo người dùng là CHƯA kiểm chứng; người dùng có thể tự bỏ ảnh vào ref/).
  `make_ref_prompts.py` → tấm r1, r2… lưới 2×2: CODEX CHỈ NHẬN TỐI ĐA 5 ẢNH (1 style + 4 ảnh thật), sửa spec.json trỏ
  công trình sang tấm r* → `bash art-src/run_ref_sheets.sh <tỉnh…>` → build_province. Ảnh có vật khác che (vd Tháp Rùa
  trước Bưu điện) → ghi rõ trong mô tả vẽ cái nào. Ghi công: `art-src/CREDITS-ANH.md` (sinh từ credits.json).
  Địa danh KHÔNG có ảnh → THAY bằng địa danh khác có ảnh, hoặc cảnh đời thường tiêu biểu không mang tên công trình cụ thể
  (`swap_dbsh.py`, tấm `s1`). ⚠️ KHÔNG chạy lại make_prompts.py cho tỉnh đã có tấm r*/s*: nó ghi đè spec.json và mất
  phần trỏ sang tấm vẽ theo ảnh.
- Ô PHONG CẢNH (hồ, vịnh, suối, đồng muối, thung lũng, quảng trường) KHÔNG để Codex vẽ thành miếng chữ nhật kiểu
  bưu thiếp (người dùng 18/11/2026 chê "cắt khúc ô vuông, lạc quẻ"): mô tả phải thêm chỉ dẫn vignette — viền ngoài là
  đá / bờ cây / mép cỏ loang tự nhiên, cấm cạnh cắt thẳng, cấm vẽ trời trong hình (magenta lộ phía trên). Câu mẫu
  VIGNETTE ở scratchpad dd/sua_vuong.py; 18 ô của 8 tỉnh đợt 18/11 đã vẽ lại theo cách này.
- NHÌN LÀ BIẾT TỈNH NÀO (người dùng 17/11/2026: "các địa danh nổi tiếng và không khí ở đó chính xác tới mức nhìn là biết
  ở tỉnh nào"): `art-src/swaps_nhan_dien.py` (SWAP: tỉnh → [(id cũ, id mới, tên, cao, rộng, "File:...", mô tả)]) thay
  món chung chung (đồ ăn, nhà chung, dịch vụ) bằng địa danh thật có ảnh đã soát, cùng hàng / vị trí / thứ tự xây →
  `python -I -X utf8 art-src/swap_landmarks.py swaps_nhan_dien [tỉnh…]` (tải ảnh, ghi tấm s<n> kế tiếp chưa dùng, sửa
  spec.json, chạy lại an toàn) → `bash art-src/run_ref_sheets.sh <tỉnh…>` → build_province. Docstring của
  swaps_nhan_dien liệt kê địa danh KHÔNG có ảnh dùng được. ⚠️ Commons chặn IP (429 cả upload.wikimedia.org) nếu tải
  nhiều ảnh thu nhỏ cỡ lạ hoặc chạy nhiều agent song song: chỉ chạy MỘT tiến trình tìm ảnh, nghỉ ≥ 3 s giữa các lượt.
  Bị chặn thì người dùng cho phép dùng ẢNH NGOÀI (báo, trang du lịch): soát bằng mắt, chép vào `ref/<id>.jpg`, trường
  ảnh trong SWAP = URL bài gốc, credits.json ghi nguồn THẬT + "không rõ giấy phép, chỉ làm ảnh tham khảo" (KHÔNG ghi
  Wikipedia cho ảnh không lấy từ đó). 18 tỉnh từ Hà Giang tới Bình Thuận đang dùng ảnh ngoài.
- NPC BẢN ĐỊA (người dùng 16/11/2026: "mỗi tỉnh có npc mặc đồ theo vibe tỉnh đó" → chọn người bản địa, vẽ theo
  ảnh thật, thử ĐBSH trước): mỗi tỉnh 2 người mặc trang phục / làm nghề đặc trưng (liền anh liền chị quan họ, ông đồ,
  cô lái đò Tam Cốc…), cư dân của người chơi giữ nguyên. `art-src/npc_<vùng>.py` (id, tên, ảnh Wikimedia đã soát hoặc
  None cho đồ thường ngày, mô tả, cao, rộng, câu nói = sự thật về tỉnh) → `make_npc.py npc_<vùng>` (ảnh vào
  `art-src/npc/ref/`, không vào git; tấm n1… lưới 2×2, style = gen-villager) → `bash art-src/run_npc_sheets.sh` (hỏi
  trước) → `build_npc.py npc_dbsh [npc_<vùng>…]` → `src/renderer/npc.png` + `npc.js` (`NPC_ART`), soát
  `art-src/npc/review.png`. Game: `syncNpcs()` dựng `rt.npcs` theo `viewProv()` (cả ghé thăm / xem thử; trên tàu thì
  không), chỉ runtime; NPC cao ≥ 15 (`walk`) đi dạo ±18 px quanh chỗ đứng, NPC ngồi chỉ nhấp nhô / quay mặt;
  bấm vào → nói lần lượt từng câu.
- 4 NPC + 3 THỢ XÂY (người dùng 16/11/2026: "thay vì 2 npc và 7 thợ xây thì làm 4 npc 3 thợ xây"): `MAX_VILL = 3`
  (save cũ cắt còn 3, ưu tiên người có mũ); mỗi tỉnh 4 NPC = `npc_dbsh` (2) + `npc_dbsh2` (2) cho ĐBSH, các vùng khác
  `npc_db` (Đông Bắc), `npc_tb`, `npc_btb`, `npc_ntb`, `npc_tn`, `npc_dnb`, `npc_tnb` — mỗi file 4/tỉnh, nội dung do
  agent tìm ảnh Commons và soát bằng mắt (ô ảnh "None" = đồ thường ngày). `make_npc.py` chỉ xếp tấm cho NPC CHƯA có
  trong `art-src/npc/sheets.json` (tấm mới `<vùng>-<k>`), nên chạy lại an toàn; `.refs` không vào git → tấm chưa vẽ
  thì xoá khỏi sheets.json rồi chạy lại make_npc trên máy mới. ĐÃ VẼ ĐỦ 252 NPC / 63 tỉnh (63 tấm, 17/11/2026).
  Dựng atlas: `python -I -X utf8 art-src/build_npc.py npc_dbsh npc_dbsh2 npc_db npc_tb npc_btb npc_ntb npc_tn npc_dnb
  npc_tnb`. Không chạy make_npc song song (cùng ghi sheets.json). Mô tả đừng nhắc người thứ hai (vd "nắm tay bé gái")
  — Codex sẽ vẽ thêm người vào ô.
- CODEX TRÊN MÁY KHÔNG CÓ SKILL generate2dmedia: `run_npc_sheets.sh` tự dùng `art-src/codex_imagegen.py` (`codex exec`
  chỉ đọc + image_gen, chép ảnh từ `~/.codex/generated_images/<thread>`). Codex cài bằng npm trong terminal của app
  Claude (MSIX) nằm ở vùng ảo hoá `E:\WpSystem\…` → lỗi "failed to spawn code-mode host … cannot find the path": chép
  `…/@openai/codex-win32-x64/vendor/x86_64-pc-windows-msvc/{bin,codex-path,codex-resources/*.exe}` ra thư mục thường
  rồi đặt `CODEX_BIN=<đó>/bin/codex.exe`. Lỗi "refresh token was already used" → người dùng tự `codex logout` + `codex login`.
- Cảnh xa chỉ là hình nhỏ sau hàng nhà, trời vẫn TRONG SUỐT và không bắt chuột (người dùng lo che cửa sổ khác).
- QUY TRÌNH MỚI (19 tỉnh phía Nam, 18/11/2026) — tiết kiệm hạn mức ảnh và vẽ sát thật:
  - `art-src/art_bible.py`: chuẩn mỹ thuật chung cho MỌI prompt (người dùng chọn "vẽ sát ảnh hơn": tỉ lệ / màu thật,
    viền vừa, 4-5 tông; tấm theo ảnh thêm `PHOTO_FIDELITY`). `build_province.polish()` làm nét sprite công trình.
  - Nội dung mỗi tỉnh một file `art-src/noidung/<tỉnh>.py` (PROVINCE + LANDMARKS + NOTES); `content_dnb.py` /
    `content_tnb.py` / `landmarks_*.py` đọc từ đó.
  - Thứ tự: `make_prompts.py content_<vùng> <tỉnh>` → ảnh (`fetch_refs.py`, Commons; bị 429 thì ảnh báo, ghi credits
    "không rõ giấy phép") → `make_ref_prompts.py` (giữ tấm r* đã vẽ, tấm mới đánh số tiếp) → `pack_prompts.py`
    (người dùng: "vẽ nhiều kiến trúc trong 1 tấm" — gom món thường + cảnh xa còn phải vẽ vào tấm 4x4 p1, p2…;
    `--with-real` gom cả địa danh không có ảnh) → Codex `run_sheets.sh` (vẽ a-d, p1-p3 rồi r*) → `build_province.py`
    → `lo_dia_danh.py <tỉnh> --apply` (đổi chỗ cho địa danh lộ ≥ 12 px) → build lại → `render_village.py` xem trước.
  - Sửa noidung SAU khi đã vẽ một số tấm: `merge_spec.py content_<vùng> <tỉnh>` (giữ ô đã vẽ) rồi make_ref_prompts +
    pack_prompts. ⚠️ Đừng chạy make_prompts trơn cho tỉnh đã có tấm p*/r* (mất phần trỏ sang ô đã vẽ).
  - Mỗi tấm Codex ~2 phút; 3 tab Terminal song song (file .ps1 không tham số — lệnh dài có tham số bị terminal huỷ).

## Art (sprite do Codex vẽ)

- 3 sheet nền magenta: `gen-buildings` (11 công trình, 4×3), `gen-props` (9 trang trí + 4 thú + 2 rương, 4×4),
  `gen-villager` (7 tư thế + 4 mũ, 4×3). Prompt ở `art-src/*.txt`.
- Dựng lại atlas: `python -I -X utf8 art-src/build_atlas.py art-src/gen-buildings/generated.png
  art-src/gen-props/generated.png art-src/gen-villager/generated.png` → xem `art-src/review.png`.
- Kích thước logic từng sprite: bảng `BUILDINGS` / `PROPS` / `VIL_H` trong build_atlas.py. Chiều cao công trình
  trong game (`def.h`) đọc từ atlas.
- Cư dân: áo vẽ XANH LÁ đánh dấu → build_atlas nhuộm sẵn 9 màu `SHIRTS` (PHẢI khớp `SHIRTS` trong game.js),
  key `vil_<tư thế>_<màu>`; mũ `hat_<id>` đặt theo `SPRITES.vil` (đỉnh đầu + độ lún mũ).
- Sinh ảnh: skill `generate2dsprite` / `generate2dmedia` (`route_media.py --route codex-cli`). Hỏi trước khi chạy.
- Còn vẽ bằng code: cờ cấp, giàn giáo, mặt đất, hạt hiệu ứng. Ban đêm cửa sổ chưa sáng (chỉ phủ lớp tối).
- KHÓI / BỤI KHI XÂY (người dùng: "animation khi xây nhà kiểu bốc khói"): hạt `smoke` / `dust` / `debris` / `twinkle`
  trong `rt.particles` (game.js). Đang xây: `siteSmoke` phun theo tốc độ gõ (trần 9 cụm/giây) — bụi ở chân, khói ở mép
  đang mọc. Xây xong: `buildPoof` = vành bụi + khói trùm thân (số cụm theo chiều cao) + mảnh vụn + lấp lánh. Tính theo
  `cx` / đáy / `def.h` / `def.w` (công trình tỉnh có `w` từ atlas), không theo ô hay `W`. Cụm vuông cắt góc, màu + độ
  đục giảm theo 4 bậc. Không phát khi ghé thăm / xem thử.
- TRANG TRÍ THEO MÙA (người dùng 18/11/2026: làng ngày nào cũng giống nhau, cần lý do quay lại và khoe): `seasonOf(date)`
  trong game.js → `tet` (10 ngày trước → 7 ngày sau mùng 1: chậu đào miền Bắc / mai miền Nam, đèn lồng đỏ, cánh hoa
  rơi), `trungthu` (7 ngày trước → 1 ngày sau rằm tháng 8: đèn ông sao, đèn lồng màu, trăng ban đêm), `le` (30/4, 1/5,
  1-3/9: cờ đỏ sao vàng). Pháo hoa ban đêm từ giao thừa tới mùng 3, đêm 30/4 và 2/9. Ngày âm TRA BẢNG `TET_DAY` /
  `RAM_T8` (tới 2035, hết thì thêm năm). `drawSeason` vẽ bằng code sau công trình, trước cư dân; `updateSeason` phát hạt
  `petal` / `fw`, báo toast một lần mỗi mùa (`S.seasonSeen`); cư dân nói câu theo mùa. Không vẽ khi trên tàu / thu nhỏ.
  Thử: `?mua=tet|trungthu|le`, `__langgo.setSeason('tet')`, `setSeason()` = về lịch thật.
- SỰ KIỆN BẤT NGỜ (người dùng 18/11/2026: cần khoảnh khắc đáng quay / chụp): khối `EV` trong game.js, CHỈ runtime,
  hẹn giờ bằng performance.now(). MƯA 25-60 phút một trận, kéo 1,5-3 phút (hạt `rain`), tạnh lúc 6-18 giờ thì có CẦU
  VỒNG 75 giây vẽ sau hàng nhà (`drawRainbow`) + toast gợi ý chụp hộ chiếu. PHÁO HOA mừng: `celebrate(n)` khi xong tỉnh
  (8 quả) và mỗi `KEY_MILE` = 8.000 phím (4 quả), dùng chung `firework()` với mùa lễ. KHÁCH PHƯƠNG XA 15-40 phút một
  người: NPC biết đi của tỉnh KHÁC (`ART.npcList`) đi ngang làng trái → phải, có dấu "!" vàng; bấm lần đầu tặng rương
  (`spawnChest(true)`), bấm tiếp thì nói câu của NPC đó; hitTest trả về như NPC (`n.guest`). Không chạy khi thu nhỏ;
  trên tàu thì tạm dừng. Thử: `__langgo.event('rain' | 'rainbow' | 'guest' | 'fw')`.
- CHỢ PHIÊN + ĐOÀN LÂN (người dùng 19/11/2026 chọn trong danh sách gameplay): khối "CHỢ PHIÊN" trong game.js.
  Chợ họp 5 ngày một lần (`isMarketDay`: số ngày kể từ 1/1/2026 chia hết cho 5), cả ngày, chỉ ở tỉnh đang xây (không khi
  ghé thăm / xem thử / trên tàu). 3 gian vẽ bằng code ở độ phân giải 2x (`px()` = 1 điểm ảnh thật) ở MÉP ĐƯỜNG, vẽ SAU cư
  dân / rương (gần mắt nhất); `moveChests` / `spawnChest` tránh chỗ đặt gian. Bấm gian → `openMarket` (thẻ kiểu vé, lớp
  `.market`): ĐỔI ĐỒ CŨ 3 món trùng → 1 rương quý (3 lượt / phiên), ÔNG ĐỒ CHO CHỮ (`CHU`, +100 tiến độ, 1 lần / phiên),
  ĐẶC SẢN = đặt một kỷ vật chưa có (tỉnh này → cùng vùng → bất kỳ, CHỈ tới bậc Huyền thoại), gõ `ORDER_NEED[bậc]` phím
  là hàng về (`S.order`, giữ qua ngày). Save: `S.market {day, trades, ordered, chu, lion, offer}`, `S.order`.
  ĐOÀN LÂN (sprite thú `lan`): mỗi phiên một lượt 3-15 phút sau khi mở chợ, mùa Tết thêm 20-40 phút một lượt; đi ngang,
  dừng múa, trống `SFX.play('drum')`; bấm lần đầu được rương quý (lì xì). Thử: `__langgo.event('market' | 'lion')`,
  `openMarket()`, `__langgo.ev`, `__langgo.render()`.
  HÌNH GIAN CHỢ do Codex vẽ (người dùng 19/11/2026): `art-src/cho/c1.txt` (2×2: đổi đồ, ông đồ, đặc sản, hàng hoa;
  style gen-buildings) → `python -I -X utf8 art-src/build_cho.py` → `src/renderer/cho.png` + `cho.js` (`CHO_ART`, sprite
  21×17 logic). `stallSprite()` vẽ sprite nếu có, thiếu ảnh thì lùi về hình vẽ bằng code; gian `hoa` (`deco`) chỉ trang
  trí, không bấm được, chỉ hiện khi có hình.
- KỶ VẬT + 6 BẬC HIẾM (người dùng 18/11/2026: "thêm tầm 100 bộ sưu tập, càng hiếm hiệu ứng càng đẹp" → chọn đặc sản /
  kỷ vật vẽ bằng Codex, 6 bậc, chỉ hiện trong bảng Bộ sưu tập): `art-src/kyvat.py` = 112 món (id, tên, tỉnh, bậc, mô
  tả), mỗi tỉnh ít nhất một món; THỨ TỰ danh sách = thứ tự ô trên tấm, chỉ thêm vào CUỐI. `make_kyvat.py` → 7 prompt
  4×4 `art-src/kyvat/k*.txt` (style = gen-props) → `bash art-src/run_kyvat.sh` (hỏi trước, chạy từ tab Terminal) →
  `build_kyvat.py` → `src/renderer/kyvat.png` + `kyvat.js` (`window.KYVAT`: frames 2x ô 20×20 logic, list), soát
  `art-src/kyvat/review.png`. Game nạp vào `ITEMS` với id `kv_<id>`, kind `kyvat` (không bày ra làng); món chưa có hình
  vẽ hộp quà. `RARITY` 6 bậc: Thường, Hiếm, Sử thi, Huyền thoại, Thần thoại, Độc nhất (hai bậc cuối chỉ có kỷ vật);
  tỉ lệ `ODDS_NORMAL` / `ODDS_RARE`; trùng món được `DUPE_BONUS × (1 + bậc)`. HIỆU ỨNG theo bậc: mở rương `chestFx`
  (tia lấp lánh → vòng sáng → cột sáng + confetti → pháo hoa → cầu vồng toàn làng; `rt.fx` = ring / beam), toast và ô
  sưu tập mang lớp `rz2`…`rz5` (chấm nhấp nháy, vệt sáng quét, viền đổi màu / cầu vồng — đều `steps()`, không
  gradient). Bảng sưu tập có hàng lọc theo bậc (`rt.colFilter`), món đã có xếp trước.
  Thử: `__langgo.chestFx(x, bậc, màu)`, `__langgo.toast({title, rarity})`.

## Giao diện: bảng hiệu gỗ + giấy kem pixel (11/2026)

- Người dùng chê UI "kiểu AI" (bo tròn, gradient, blur, emoji). Hướng đã chọn, giống dự án dong-nghiep-ao-pixel:
  khung GỖ nổi khối (`--bevel-wood`) + GIẤY KEM (`--bevel-paper`), viền đen 1 gạch `--out`, góc vuông,
  hoạt ảnh `steps()`. KHÔNG gradient / blur / emoji / bo góc.
- Phông Tiny5 (OFL, `src/renderer/fonts/`) có dấu tiếng Việt; cỡ chữ PHẢI dùng `var(--f1)` / `var(--f2)` do `pxui.js`
  tính theo devicePixelRatio (không vượt 16px CSS để HUD 26px vẫn vừa) — không đặt px cứng cho chữ.
- Icon: `<i data-ic="house">` hoặc `pxIcon('house')`; thêm icon = 8 chuỗi 8 ký tự trong `ICONS` (pxui.js).
- Khối: `.key` (phím gỗ), `.key.gold`, `.key.danger`, `.sign` (biển giấy), `.stat`; toast / ô sưu tập / vé chọn ga
  là thẻ giấy có dải màu trái (`--tc`, `--rc`).

## Soát giao diện

- ĐÓNG GÓI (`npm run dist:win`, ~10 phút vì nén tối đa): ra `dist/Lang-Go-<ver>-cai-dat.exe` (NSIS oneClick, cài theo
  tài khoản, không cần quản trị, lối tắt Start menu + màn hình nền, giữ save khi gỡ) và `dist/Lang-Go-<ver>-win.zip`.
  `electronLanguages` chỉ vi + en-US (bớt ~47 MB), loại prebuild uiohook của macOS / Linux. Phần lớn dung lượng là
  Electron (exe 239 MB); bản thân game ~9 MB. Trang itch + ảnh: `docs/itch/`.
- ICON / LOGO (người dùng 19/11/2026 chọn kiểu logo game Việt: chữ "LÀNG GÕ" vàng nổi khối + lũy tre + nón lá, không theo
  Tết): Codex vẽ ở `art-src/icon/i4.txt` → `gen-i4` (ô 1 = logo đủ chữ, ô 4 = nón lá "GÕ"; i1-i3 là các phương án bỏ).
  `assets/icon.ico` 7 cỡ: 16/24/32 dùng bản cắt bớt tre cho to chữ + làm nét, 48-256 bản đầy đủ; `assets/icon.png` 256,
  `icon-512.png`, `tray.png` 32 (khay). Logo đủ chữ: `docs/itch/logo.png`, ảnh bìa `docs/itch/cover.png`. Soát dấu À / Õ
  mỗi lần Codex vẽ lại chữ.
- `.claude/launch.json` cấu hình "renderer" (python http.server cổng 8765, thư mục src/renderer) → mở
  `http://localhost:8765/index.html` trong trình duyệt của app; chạy thật: `npm start`.
