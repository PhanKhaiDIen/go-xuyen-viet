# -*- coding: utf-8 -*-
"""Dot 5: nang dong-nai len >= 10 dia danh that ve theo anh.

Thay 3 o chung chung (nha ga san bay chung, lang da Buu Long, vuon buoi)
bang 3 dia danh that co anh bao da soat bang mat (ref/<id>.jpg,
credits.json ghi "khong ro giay phep, chi lam anh tham khao").
Giu nguyen 8 o r* cu (Khue Van Cac + Dai Thanh dien Van Mieu Tran Bien,
da Buu Long, da Ba Chong, dinh Tan Lan, nha tho Xuan Loc, thac Giang Dien,
thuy dien Tri An) -> tong 11.
Phong canh: da co SAN 3 o (da Buu Long, da Ba Chong, thac Giang Dien),
khong them o phong canh nao.
Tam linh 4 o: Khue Van Cac, Dai Thanh dien, dinh Tan Lan, nha tho Xuan Loc
-> khong them chua / den.
Bo: nha co Tran Ngoc Du (khong tim duoc anh dung ngoi nha), Bao tang Dong
Nai (khong co anh mat tien), cu lao Pho / chua Dai Giac (tam linh, da du 4),
Vuon quoc gia Cat Tien / ho Tri An (phong canh, da qua 2).
Luu y: canh xa da co "cau-ghenh" nho; o cong trinh la cau Ghenh vom thep
(xay lai 2016) ve to, ro. Nha ga Long Thanh chi co anh chup tu tren cao
-> mo ta ve dang mat dung.

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_dongnai dong-nai
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: "
            "let rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular "
            "crop, no straight cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside "
            "the shape.")

SWAP = {
    "dong-nai": [
        ("nha-ga-san-bay", "san-bay-long-thanh", "Nhà ga sân bay Long Thành", 24, 30,
         "https://baophapluat.vn/tu-rung-cao-su-den-sieu-san-bay-long-thanh-hanh-trinh-gan-2-000-ngay-vuot-nang-thang-mua.html",
         "Long Thanh airport lotus terminal, as a flat side-view elevation: a long low glass-walled terminal "
         "with two straight concourse wings, and in the centre a big swelling roof of five overlapping pearl-"
         "white curved metal petals like a blooming lotus, with a long pointed teardrop skylight of pale blue "
         "glass running along the middle petal; light grey roof edges, rows of blue-tinted glass panels below, "
         "a strip of pale concrete apron and a little green grass at the base."),
        ("lang-da", "thanh-bien-hoa", "Thành Biên Hòa (Thành Kèn)", 28, 30,
         "https://vietnamnet.vn/canh-kho-tin-ben-trong-di-tich-200-tuoi-o-dong-nai-595022.html",
         "Old French colonial barracks of the Bien Hoa citadel: a long two-storey building with ochre-yellow "
         "plastered walls, a row of tall round-arched windows with brown wooden louvred shutters on each floor, "
         "a slightly taller square end pavilion with a stepped parapet, a steep hipped roof of faded red-brown "
         "clay tiles with four small square chimneys, white cornice lines, a low green lawn and one small palm "
         "shrub at the base."),
        ("vuon-buoi", "cau-ghenh-vom", "Cầu Ghềnh", 24, 30,
         "https://vtcnews.vn/anh-tau-hoa-lan-banh-tren-cau-ghenh-truoc-ngay-khanh-thanh-ar264525.html",
         "Ghenh railway bridge over the brown Dong Nai river, as a flat side-view elevation: three equal long "
         "silver-grey steel bowstring truss arches in a row, each arch a curved top chord with dense diagonal "
         "lattice bracing down to a straight deck, standing on squat pale concrete "
         "piers in the muddy brown water, low green tree-lined banks at both ends." + VIGNETTE),
    ],
}
