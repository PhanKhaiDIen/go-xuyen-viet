# Làng Gõ (bản thử 0.1)

Một ngôi làng pixel nhỏ nằm ngay trên thanh taskbar. Mỗi phím bạn gõ, dân làng lại gõ búa xây nhà.

## Chạy thử trên Windows

1. Giải nén `Lang Go-0.1.0-win.zip`.
2. Mở thư mục vừa giải nén, chạy `Lang Go.exe`.
3. Nếu Windows SmartScreen cảnh báo (vì ứng dụng chưa được ký số): bấm **More info → Run anyway**.
4. Làng hiện ở góc phải dưới màn hình, ngay trên taskbar. Biểu tượng ngôi nhà nhỏ ở khay hệ thống (cạnh đồng hồ) có menu: ẩn/hiện, bộ sưu tập, khởi động cùng Windows, xây lại, thoát.

## Cách chơi

- **Gõ phím ở bất kỳ đâu** (Word, Outlook, Excel...) thì công trình mới mọc dần lên. Xây xong được thưởng 1 rương.
- **Rương** cũng rơi ngẫu nhiên khi bạn gõ. Bấm vào rương để mở: đồ trang trí, thú nuôi, mũ cho dân làng, hoặc bản vẽ công trình hiếm. Có 4 độ hiếm: Thường, Hiếm, Sử thi, Huyền thoại. Rương tím là rương quý, tỉ lệ ra đồ hiếm cao hơn.
- **Cư dân mới** chuyển đến khi làng có thêm nhà (tối đa 7 người).
- Đủ 10 công trình thì chuyển sang **nâng cấp** lên cấp 2, cấp 3.
- **Chuỗi ngày 🔥**: gõ đủ 200 phím mỗi ngày để giữ chuỗi.
- Dừng gõ khoảng 45 giây thì dân làng ngủ gật. Gõ đều 45 phút liền thì dân làng nhắc bạn nghỉ tay.
- Buổi tối (18h–6h) làng chuyển sang ánh đèn đêm.
- Bấm vào dân làng để trò chuyện. Rê chuột vào nhà để xem tên và cấp. Kéo tay cầm `⋮⋮` để di chuyển làng.

## Quyền riêng tư

Ứng dụng **chỉ đếm số lần nhấn phím**. Nó không đọc phím nào được bấm, không lưu nội dung bạn gõ, và không gửi dữ liệu ra mạng. Tiến độ được lưu trong máy, tại `%APPDATA%\Lang Go\lang-go-save.json`.

## Dành cho lập trình viên

```bash
npm install
npm start           # chạy thử
npm run dist:win    # đóng gói bản Windows (zip)
```

- `src/main.js`: cửa sổ trong suốt luôn nằm trên cùng, bộ đếm phím toàn hệ thống (`uiohook-napi`), khay hệ thống, lưu dữ liệu.
- `src/renderer/art.js`: vẽ làng từ sprite trong `sprites.png` (nhà, cư dân, thú, đồ trang trí); thiếu ảnh thì tự vẽ bằng code.
- `art-src/`: ảnh gốc do Codex vẽ, prompt và `build_atlas.py` để dựng lại `sprites.png` / `sprites.js`.
- `src/renderer/game.js`: logic game (xây dựng, rương, độ hiếm, chuỗi ngày, cư dân).
- Có thể mở thẳng `src/renderer/index.html?demo=200` trong trình duyệt để xem thử. Trang sẽ giả lập 200 phím mỗi giây.

Các thông số cân bằng game (giá xây, tỉ lệ rơi rương, độ hiếm) nằm ở đầu file `game.js`.

## Bản quyền

© 2026 PhanKhaiDIen. Bảo lưu mọi quyền. Làng Gõ được tải và dùng miễn phí cho mục đích cá nhân; không được sao chép, sửa đổi hay phát hành lại khi chưa có sự đồng ý của tác giả. Xem [LICENSE](LICENSE).

Phông chữ Tiny5 dùng giấy phép SIL Open Font License (`src/renderer/fonts/OFL-Tiny5.txt`).
