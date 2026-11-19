# -*- coding: utf-8 -*-
"""Dot 4: nang ha-nam len >= 10 dia danh that ve theo anh.

Thay 6 o chung chung (cot kinh da, ben thuyen Tam Chuc, mo da voi, may tre
Ngoc Dong, nha Ba Kien ve bia, leu Chi Pheo) bang 6 dia danh that co anh bao /
trang du lich da soat bang mat (ref/<id>.jpg, credits.json ghi "khong ro giay
phep, chi lam anh tham khao"). Giu nguyen 4 o s1 cu (lo voi, ben do song Day,
khu do thi Phu Ly, den Tran Thuong) -> tong 10.
Phong canh: Kem Trong (hang back) + ben do song Day cu = 2.
Tam linh sau swap: den Tran Thuong, dien Tam The (Tam Chuc), chua Long Doi Son,
nha tho So Kien = 4.

python -I -X utf8 art-src/swap_landmarks.py swaps_d4_hanam ha-nam
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: let "
            "rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular crop, "
            "no straight cut edges, no postcard frame, no sky inside the shape.")

SWAP = {
    "ha-nam": [
        ("cot-kinh", "nha-tho-so-kien", "Vương cung thánh đường Sở Kiện", 44, 28,
         "https://mia.vn/cam-nang-du-lich/vuong-cung-thanh-duong-so-kien-16342",
         "Gothic basilica front of So Kien: two tall square bell towers of weathered dark red brick with pointed "
         "lancet windows and pinnacles flanking a pale grey stone gable full of ornate tracery, a round rose "
         "window and a small cross on top, three pointed-arch brown wooden doors below (no text)."),
        ("ben-tam-chuc", "dien-tam-the", "Điện Tam Thế chùa Tam Chúc", 32, 30,
         "https://mia.vn/cam-nang-du-lich/quan-the-chua-tam-chuc-co-kinh-uon-luon-quanh-song-xanh-12150",
         "Huge Tam The hall of Tam Chuc pagoda built of grey stone and dark timber: three stacked tiers of wide "
         "dark grey tiled roofs with sharply upturned corners, a long colonnade of brown columns, standing on a "
         "white stone balustraded platform right at the edge of a green lake (no text)."),
        ("mo-da", "chua-doi-son", "Cổng chùa Long Đọi Sơn", 30, 26,
         "https://www.sggp.org.vn/ve-dep-co-kinh-cua-ngoi-chua-gan-1000-nam-tuoi-tai-ha-nam-post759350.html",
         "Old gate of Long Doi Son pagoda: four tall weathered ochre-yellow masonry pillars topped with small "
         "carved lotus and mythical-beast finials, a long grey stone staircase climbing straight up between "
         "them into a green wooded hillside, a red signboard strung between the middle pillars (no text)."),
        ("may-tre", "kem-trong-song-day", "Kẽm Trống trên sông Đáy", 28, 30,
         "https://mia.vn/cam-nang-du-lich/kem-trong-ha-nam-review-21291",
         "Kem Trong gorge seen from above: the wide ochre-brown Day river curving between steep grey limestone "
         "cliffs covered with green shrubs on the right and a bushy green bank on the left, a long red-hulled "
         "cargo barge on the water, small karst hills in the distance." + VIGNETTE),
        ("nha-ba-kien", "nha-ba-kien-that", "Nhà Bá Kiến (Vũ Đại)", 24, 30,
         "https://mia.vn/cam-nang-du-lich/tham-quan-nha-ba-kien-16855",
         "Old five-bay northern Vietnamese wooden house of Ba Kien: a long low roof of dark weathered brown "
         "tiles, grey-brown timber walls with rows of wooden lattice doors and vertical bar windows, short "
         "brick end walls, a brick-paved yard in front and a banana tree beside it (no text)."),
        ("leu-chi-pheo", "luu-niem-nam-cao", "Nhà lưu niệm Nam Cao", 22, 30,
         "https://daidoanket.vn/ha-nam-mo-khu-luu-niem-tac-gia-chi-pheo-duoc-xep-hang-di-tich-cap-quoc-gia-10265252.html",
         "Nam Cao memorial house: a single-storey building painted bright mustard yellow with a hipped red-brown "
         "tiled roof and a small raised central gable, a deep veranda of round yellow columns with white bands, "
         "surrounded by a low carved grey stone balustrade fence (no text)."),
    ],
}
