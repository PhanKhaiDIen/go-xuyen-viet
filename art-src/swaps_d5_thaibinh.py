# -*- coding: utf-8 -*-
"""Dot 5: nang thai-binh len >= 10 dia danh that ve theo anh.

Thay 6 o chung chung (nha may dien ve chung, cho que, lau vuon Bach Thuan ve
chung, truong lang, kho thoc HTX, tram bom) bang 6 dia danh that co anh bao /
trang du lich da soat bang mat (ref/<id>.jpg co san, credits.json ghi "khong ro
giay phep, chi lam anh tham khao"). Giu nguyen 5 o r*/s* cu (chua Keo, Bao tang
Thai Binh, den Mau, Nha van hoa Lao dong, nha tho chinh toa) -> tong 11 o r*/s*.
Phong canh: choi canh ngao bien Dong Chau = 1 (<= 2).
Tam linh sau swap: chua Keo, den Mau, nha tho chinh toa + den Tran = 4 (<= 4).
Bo: cau Tan De / cau Trieu Duong (khong tim duoc anh), canh Diem Dien (chi co
anh tu tren cao, dong nguoi), nha tho Bac Trach / den Dong Bang (vuot tran tam
linh), con Vanh / con Den (them phong canh, giong Dong Chau).
Anh tuong dai Bac Ho voi nong dan chup ban dem le khanh thanh -> da cat bo phan
nguoi dung phia duoi, mo ta mau ban ngay.

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_thaibinh thai-binh
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: let "
            "rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular crop, "
            "no straight cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside the shape.")

SWAP = {
    "thai-binh": [
        ("nha-may-dien", "nhiet-dien-tb", "Nhà máy Nhiệt điện Thái Bình", 42, 26,
         "https://cafeland.vn/tin-tuc/khanh-thanh-nha-may-nhiet-dien-41000-ti-dong-tai-thai-binh-119271.html",
         "Coal power plant as a flat side-view elevation: one very tall slender chimney painted in alternating "
         "red and white bands on the left, beside a tall boxy boiler house clad in grey-blue steel panels with "
         "light blue flat roofs and exposed steel framing, a lower pale-grey turbine hall in front and a few "
         "round cream storage tanks at its foot (no text)."),
        ("cho-que", "cho-bo", "Chợ Bo", 26, 30,
         "https://mytour.vn/en/blog/bai-viet/thai-binh-cho-bo-the-quiet-shopping-hub-amidst-the-bustling-city.html",
         "Old city market hall front: a tall cream-white stuccoed facade with a steep triangular gable outlined "
         "by a salmon-pink trim band with a small dentil frieze, one huge round-arched entrance framed in pink "
         "under a blank pink sign panel, square pink-and-cream pillars on both sides, lower cream wings with "
         "small windows stepping down left and right, and stacks of terracotta flower pots by the entrance "
         "(no text)."),
        ("lau-bach-thuan", "cong-bach-thuan", "Cổng làng vườn Bách Thuận", 26, 28,
         "https://thuonghieucongluan.com.vn/kham-pha-lang-vuon-du-lich-sinh-thai-cong-dong-xa-bach-thuan-a223529.html",
         "Village gate: a red-brick gate with one wide round arch outlined in white stone, two square white "
         "pillars with tall blank blue-grey inscription panels, a white beam with a blank blue name plaque, "
         "topped by a two-tier orange-tiled roof with upturned corners and a small dragon ridge ornament, and "
         "two lower side wings with small white arched doors and white finials (no text)."),
        ("truong-lang", "den-tran", "Đền Trần Thái Bình", 26, 30,
         "https://mia.vn/cam-nang-du-lich/den-tran-thai-binh-quan-the-di-tich-ve-trieu-dai-vang-son-12166",
         "Grand gate of the Tran temple: a wide dark red-brick gatehouse with three arched openings (a big "
         "central arch with dark iron gate and two round-fan windows on the sides), a white stone balustrade "
         "along its top, and above it a central pavilion with a double dark-brown tiled roof whose corners curl "
         "up sharply, crowned by a carved ridge ornament; small red flags on poles at both ends (no text)."),
        ("kho-thoc", "choi-dong-chau", "Chòi canh ngao biển Đồng Châu", 26, 30,
         "https://mia.vn/cam-nang-du-lich/bien-dong-chau-thai-binh-19617",
         "Clam-farm watch hut of Dong Chau beach in daytime colours: a small hut with a dark grey rounded "
         "tarpaulin roof on a wide wooden platform raised high on thin crooked wooden stilts with a slanted "
         "ladder, standing in shallow grey-blue tidal water among rows of thin bamboo stakes and low nets, a "
         "smaller second hut further back." + VIGNETTE),
        ("tram-bom", "tuong-dai-bac-ho", "Tượng đài Bác Hồ với nông dân Việt Nam", 28, 30,
         "https://baovanhoa.vn/doi-song-van-hoa/khanh-thanh-tuong-dai-bac-ho-voi-nong-dan-viet-nam-80885.html",
         "Large monument carved in pale grey-green bluestone, shown in daylight: a wide high-relief stone wall "
         "with a taller stepped middle; in the centre a standing figure in a simple tunic with one hand raised, "
         "surrounded by carved farmers in conical hats carrying baskets and sheaves of rice, with rice fields, "
         "trees and village roofs in low relief behind, all on a long plain stone plinth (no text)."),
    ],
}
