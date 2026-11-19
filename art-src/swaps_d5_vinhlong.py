# -*- coding: utf-8 -*-
"""Dot 5: nang vinh-long len >= 10 dia danh that ve theo anh.

Thay 6 o chung chung (lo gach gom ve chung, vuon buoi, ruong khoai lang,
vuon chom chom, ghe cho gom, xe cho gach) bang 6 dia danh that co anh trang
du lich mia.vn da soat bang mat (ref/<id>.jpg, credits.json ghi "khong ro
giay phep, chi lam anh tham khao"). Giu nguyen 5 o r* cu (chua Tien Chau,
nha tho chanh toa, Van Thanh Mieu, Bao tang, nha co Cai Cuong) -> tong 11.
Phong canh 1 o: cu lao An Binh (hang back).
Tam linh 4 o: chua Tien Chau, nha tho chanh toa, Van Thanh Mieu, That Phu Mieu.
Bo: khu luu niem Pham Hung (goi la "den tho" -> thanh o tam linh thu 5),
khu luu niem Vo Van Kiet (khong chac anh nao dung nha tuong niem), dinh Long
Thanh (anh chi co cong / ben trong), cho Vinh Long (khong tim duoc anh),
cho noi Tra On (them mot o phong canh).
Luu y: canh xa da co "cau-my-thuan" nho; o cong trinh cau My Thuan ve to, ro.

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_vinhlong vinh-long
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: "
            "let rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular "
            "crop, no straight cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside "
            "the shape.")

SWAP = {
    "vinh-long": [
        ("lo-gach-mang-thit", "lo-gom-mang-thit", "Lò gạch gốm Mang Thít", 30, 30,
         "https://mia.vn/cam-nang-du-lich/check-in-lo-gach-mang-thit-vinh-long-vuong-quoc-do-nam-canh-dong-song-co-chien-9684",
         "Cluster of three tall beehive-shaped brick kilns of the Mang Thit 'red kingdom': rounded domes like "
         "giant upturned bells, built of orange-red bricks in horizontal rings, the lower half weathered grey "
         "with lime plaster and moss, a narrow vertical brick flue rib up the front with a small arched stoke "
         "hole at the base, a thin wisp of white smoke from one top, rows of drying grey clay bricks under low "
         "rusty tin sheds and banana trees at the foot (no text)."),
        ("vuon-buoi", "that-phu-mieu", "Thất Phủ Miếu (chùa Ông)", 26, 30,
         "https://mia.vn/cam-nang-du-lich/chua-ong-that-phu-mieu-vinh-long-cong-trinh-kien-truc-doc-dao-cua-nguoi-hoa-9397",
         "Chinese assembly-hall temple seen from the front: a low wide hall with a double-eaved roof of dark "
         "red-brown glazed tiles whose ridge curves up at both ends, crowded with small green-glazed dragons "
         "and ornaments, a carved gilded and green frieze under the eaves, red lacquered columns and a red "
         "wooden gate fence across the open front, flanked by mustard-yellow side wings with red doors, round "
         "red lanterns hanging under the eaves, potted plants on the patterned brick forecourt (no text)."),
        ("ruong-khoai-lang", "tuong-dai-mau-than", "Tượng đài Chiến thắng Mậu Thân", 46, 24,
         "https://mia.vn/cam-nang-du-lich/tuong-dai-chien-thang-mau-than-di-tich-lich-su-hao-hung-o-vinh-long-9459",
         "Victory monument on a park plaza: a wide low white half-dome base on a short flight of red-brown "
         "brick steps, ringed by a dark band, on top a grey stone sculpture group of three standing soldiers "
         "and civilians under a waving flag, behind them a very tall slender white twin-blade pylon rising "
         "far above; low trimmed green hedges and a few palm trees at both sides (no text)."),
        ("vuon-chom-chom", "cu-lao-an-binh", "Cù lao An Bình", 24, 30,
         "https://mia.vn/cam-nang-du-lich/kham-pha-cu-lao-an-binh-voi-khong-gian-miet-vuon-dam-chat-mien-tay-9714",
         "Mekong river islet orchard village: a brown-water canal bank lined with dense coconut palms and "
         "fruit trees, a few low thatched-roof homestay huts and one ochre tiled roof among the greenery, a "
         "small wooden jetty with steps down to the water and a long red-hulled wooden tour boat with a "
         "white canopy moored beside it, a short pale concrete footbridge with red-white striped piers at "
         "one side." + VIGNETTE),
        ("ghe-cho-gom", "cau-my-thuan-vl", "Cầu Mỹ Thuận", 30, 30,
         "https://mia.vn/cam-nang-du-lich/kham-pha-cau-my-thuan-cau-day-vang-dau-tien-tai-viet-nam-5309",
         "Cable-stayed bridge over the wide Tien river, as a flat side-view elevation: two tall pale grey "
         "concrete H-shaped pylons with a crossbeam under the deck and one high up, fans of thin silver-grey "
         "stay cables spreading down both sides to a gently arched slim grey concrete deck with a light "
         "railing, short approach spans on square piers, low green river banks at both ends." + VIGNETTE),
        ("xe-cho-gach", "cua-huu-thanh-long-ho", "Cửa Hữu thành Long Hồ", 24, 22,
         "https://mia.vn/cam-nang-du-lich/dia-diem-chup-anh-ngoai-canh-vinh-long-cho-cac-tin-do-song-ao-9654",
         "Old citadel gate relic: a cream-yellow plaster gatehouse with one large round arch, square side "
         "pillars with recessed panels capped by small red tiled roofs, a wrought dark grille balcony above "
         "the arch, a small curved red-edged tiled roof with green ridge ornaments on top, a dark sign board "
         "over the arch (no text), stretches of rough grey fieldstone wall at both sides and a red-brick "
         "pavement in front (no text)."),
    ],
}
