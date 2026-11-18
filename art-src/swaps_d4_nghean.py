"""DOT 4 — Nghệ An lên ≥ 10 địa danh thật (đợt "mỗi tỉnh ít nhất 10 địa danh", 18/11/2026).

Tỉnh đang có 3 ô thật (thành cổ Vinh s1, quảng trường Hồ Chí Minh s1, Kim Liên r1); thay 8 ô chung
chung (guốc mộc, bếp rơm, gánh nước, ao sen, kẹo cu đơ trùng Hà Tĩnh, sân ví giặm, hải đăng / đồi chè
generic) bằng thắng cảnh thật vẽ theo ảnh. Ảnh = bài báo / trang du lịch (Commons bị chặn 429), đã
soát bằng mắt, chép sẵn vào provinces/nghe-an/ref/, credits.json ghi nguồn thật + "chỉ làm ảnh tham khảo".
Tâm linh sau swap: đền ông Hoàng Mười, chùa Đại Tuệ, đền Cuông = 3 ≤ 4, ba dáng khác hẳn nhau
(trụ biểu + nhà thấp / quần thể tháp 9 tầng trên đỉnh núi / cổng tam quan đá cổ rêu phong).
Bỏ (không có ảnh sạch): biển Cửa Lò + hòn Ngư (ảnh đông người / trùng cảnh Lan Châu), đền Cờn (đủ 3 ô đền).
"""

# tỉnh: [(id cũ, id mới, tên, cao, rộng, URL bài gốc, mô tả tiếng Anh)]
SWAP = {
    "nghe-an": [
        ("ao-sen", "thac-khe-kem", "Thác Khe Kèm", 40, 26,
         "https://dulichdiaphuong.com/du-lich/du-lich-suoi-nuoc-moc-1702.html",
         "Khe Kem waterfall in Pu Mat national park: a tall narrow white waterfall sliding down a dark"
         " rocky cliff into a small turquoise pool, dense green jungle pressing in on both sides."
         " Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta:"
         " let rocks, banks, trees or grass form the silhouette and taper off at both sides — NO"
         " rectangular crop, no straight cut edges, no postcard frame, no sky inside the shape."),
        ("san-khau-vi-giam", "chua-dai-tue", "Chùa Đại Tuệ", 40, 28,
         "https://gody.vn/chau-a/viet-nam/nghe-an/chua-dai-tue",
         "Dai Tue pagoda complex on a green conical mountain top: a slim nine-tier red-brown tower"
         " standing high on the bare peak, below it a terraced courtyard of red-tiled halls with curved"
         " upturned roofs and gate pavilions descending the slope on a pale stone axis (no text)"),
        ("doi-che-thanh-chuong", "dao-che-thanh-chuong", "Đảo chè Thanh Chương", 24, 30,
         "https://topmap.vn/diem-danh-14-diem-du-lich-nghe-an-dang-hot-nam-2025/",
         "the tea islands of Thanh Chuong seen from above: round green islets covered in concentric"
         " combed rows of tea bushes rising from calm dark-green water, a few small wooden tour boats"
         " with blue and green roofs between them. Draw it as a free-standing vignette with an IRREGULAR"
         " ORGANIC OUTLINE against the magenta: let rocks, banks, trees or grass form the silhouette and"
         " taper off at both sides — NO rectangular crop, no straight cut edges, no postcard frame,"
         " no sky inside the shape."),
        ("cot-co-cua-lo", "dao-lan-chau", "Đảo Lan Châu (Cửa Lò)", 26, 30,
         "https://topngheanaz.com/hinh-anh-bai-bien-cua-lo-nghe-an/",
         "Lan Chau island at Cua Lo: a low rocky islet with green shrubs and a few small buildings,"
         " joined to the shore by a pale sandy causeway with a paved walkway, deep blue sea around it"
         " and round coracle fishing boats near the beach. Draw it as a free-standing vignette with an"
         " IRREGULAR ORGANIC OUTLINE against the magenta: let rocks, banks, trees or grass form the"
         " silhouette and taper off at both sides — NO rectangular crop, no straight cut edges,"
         " no postcard frame, no sky inside the shape."),
        ("me-xung", "den-ong-hoang-muoi", "Đền ông Hoàng Mười", 22, 28,
         "https://vinpearl.com/vi/den-ong-hoang-muoi-nghe-an-diem-du-lich-tam-linh-noi-tieng-gan-xa",
         "Ong Hoang Muoi temple in Hung Nguyen: four tall weathered white-grey masonry pillars with"
         " square lantern tops framing a carved screen wall with a yellow tiger relief, low dark-red"
         " timber temple halls with grey tiled roofs behind, old trees over the brick yard (no text)"),
        ("ganh-nuoc", "den-cuong", "Đền Cuông", 26, 24,
         "https://utotech.vn/du-lich-dien-chau-nghe-an-6-dia-diem-du-lich-duoc-ua-chuong/",
         "the ancient gate of Cuong temple on Mo Da mountain: a mossy grey stone three-door gate, the"
         " middle bay rising as a two-storey tower with a small curved roof, flanked by two square"
         " pillars, a wide fan of worn stone steps climbing up to it under big old trees (no text)"),
        ("guot-moc", "ga-vinh", "Ga Vinh", 20, 28,
         "https://vetauduongsat.com/nha-ga/",
         "Vinh railway station: a boxy two-storey station building with grey marble cladding, a round"
         " clock over the entrance, a long red banner band on the flat roof topped by a red flag,"
         " yellow side wings with lattice screens, potted plants by the doors (no text)"),
        ("bep-rom", "cau-ben-thuy", "Cầu Bến Thủy", 16, 30,
         "https://www.vietnam.vn/toan-canh-cau-ben-thuy-1-bac-qua-song-lam-vua-duoc-kham-suc-khoe",
         "Ben Thuy bridge over the Lam river: a long low pale-grey steel truss bridge on concrete"
         " piers crossing wide silty brown water, small cars on its deck, green wooded hills and the"
         " edge of Vinh city on the far bank"),
    ],
}
