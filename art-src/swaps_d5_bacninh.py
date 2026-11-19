# -*- coding: utf-8 -*-
"""Dot 5: nang bac-ninh len >= 10 dia danh that ve theo anh.

Thay 4 o chung chung (khu cong nghiep dien tu, cay du hoi Lim, giay do Phong
Khe, nha co lang Diem ve chung) bang 4 dia danh that co anh bao / trang du
lich da soat bang mat (ref/<id>.jpg, credits.json ghi "khong ro giay phep,
chi lam anh tham khao"). Giu nguyen 6 o r*/s* cu (chua But Thap, thap Hoa
Phong chua Dau, dinh Dinh Bang, den Do, trung tam van hoa Kinh Bac, cong
thanh co Bac Ninh) -> tong 10.
Phong canh 0 o. Tam linh 4 o (But Thap, Hoa Phong, dinh Dinh Bang, den Do)
-> da cham tran, khong them chua / den nao.
Bo: den Cung - gieng Ngoc (tam linh, vuot tran), Van Mieu Bac Ninh (tam
linh), tuong dai Ly Thai To / Vinpearl Hotel Bac Ninh / lang tranh Dong Ho /
lo gom Phu Lang (khong tim duoc anh ngoai canh ro, chi co anh le / noi that /
anh chung chung).

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_bacninh bac-ninh
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: "
            "let rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular "
            "crop, no straight cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside "
            "the shape.")

SWAP = {
    "bac-ninh": [
        ("nha-may", "samsung-yen-phong", "Nhà máy Samsung Yên Phong", 24, 30,
         "https://theinvestor.vn/q1-profit-of-samsungs-4-major-vietnam-plants-drops-39-to-lowest-in-decade-d15692.html",
         "Huge modern electronics factory block as a flat side-view elevation: a tall boxy hall clad in "
         "royal-blue and white horizontal metal panels with thin white stripes and a big white logo panel "
         "high on the blue corner (no text), a long lower pale grey corrugated warehouse wing to the left, "
         "flat roof with small rooftop units, a row of small square windows and a blue-grey metal fence "
         "with young trees along the front (no text)."),
        ("du-hoi-lim", "nha-hat-quan-ho", "Nhà hát Dân ca Quan họ Bắc Ninh", 28, 30,
         "https://danviet.vn/nha-hat-quan-ho-hoanh-trang-nhat-tinh-bac-ninh-xay-tren-dat-mot-lang-co-noi-tieng-nay-dang-xuong-cap-can-cai-tao-ngay-d1421992.html",
         "Modern quan ho theatre shaped like a giant communal-house roof: a huge pale grey sweeping roof with "
         "long upturned curved eaves at both ends floating over a tall box wrapped in a terracotta-brown "
         "lattice screen of small diamond patterns, a second lower curved grey roof eave across the middle, "
         "and a ground floor of slim dark brown columns and glass doors behind a light stone forecourt (no text)."),
        ("giay-do", "cau-kinh-duong-vuong", "Cầu Kinh Dương Vương", 30, 30,
         "https://tuoitre.vn/thong-xe-cau-kinh-duong-vuong-vom-thep-cao-nhat-viet-nam-20231011065458374.htm",
         "Steel arch bridge over the brown Duong river, as a flat side-view elevation: a straight pale concrete "
         "deck carried by a row of five tall white tubular steel arches of different heights, the tallest in "
         "the middle, with thin white hanger cables dropping from each arch to the deck, short approach spans "
         "on slim grey piers and leafy green river banks at both ends." + VIGNETTE),
        ("nha-co-diem", "cong-lang-diem", "Cổng làng Diềm", 26, 24,
         "https://vinwonders.com/vi/wonderpedia/news/lang-diem-bac-ninh/",
         "Centuries-old village gate of Diem (Viem Xa), the cradle of quan ho: a weathered grey-brown "
         "plastered masonry gate with one tall arched passage in the middle under a small stepped roof crest, "
         "four square pillars topped with lantern-shaped caps, a pale horizontal inscription panel above the "
         "arch (no text), and lower side wings with recessed panels of exposed old red brick, patches of moss "
         "and stains on the walls (no text)."),
    ],
}
