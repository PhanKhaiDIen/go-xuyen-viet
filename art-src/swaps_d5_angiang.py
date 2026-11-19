# -*- coding: utf-8 -*-
"""Dot 5: nang an-giang len >= 10 dia danh that ve theo anh.

Thay 4 o chung chung (nha may ca tra, nha san Cham chung, bong dien dien,
banh xeo rau rung) bang 4 dia danh that co anh bao / trang du lich da soat
bang mat (ref/<id>.jpg co san, credits.json ghi "khong ro giay phep, chi lam
anh tham khao"). Giu nguyen 9 o r* cu (lang Thoai Ngoc Hau, Phat Di Lac nui
Cam, tuong ca basa, rung tram Tra Su, nha Bac Ton, cho Long Xuyen, thanh
duong Jamiul Azhar, nha tho Long Xuyen, mieu Ba Chua Xu) -> tong 13.
Phong canh 2 o, deu hang back: rung tram Tra Su (cu) + ho da Ta Pa.
Tam linh: 5 o cu (da vuot tran 4 tu truoc), dot nay KHONG them o tam linh nao.

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_angiang an-giang
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: "
            "let rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular "
            "crop, no straight cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside "
            "the shape.")

SWAP = {
    "an-giang": [
        ("nha-may-ca-tra", "ho-da-ta-pa", "Hồ đá Tà Pạ", 26, 30,
         "https://mia.vn/cam-nang-du-lich/kham-pha-ho-da-doi-ta-pa-tuyet-tinh-coc-giua-long-an-giang-8587",
         "Old flooded stone quarry lake of Ta Pa: still emerald-turquoise water enclosed by sheer pale grey and "
         "ochre granite cliffs with flat tops, one big square rock block standing in the water at the right, "
         "small green trees and shrubs growing on the cliff tops, rough grey boulders in the foreground."
         + VIGNETTE),
        ("nha-san-cham", "cap-treo-nui-cam", "Cáp treo núi Cấm", 40, 28,
         "https://mytour.vn/vi/blog/bai-viet/kham-pha-diem-den-moi-toanh-kdl-cap-treo-nui-cam-dep-me-hon.html",
         "Nui Cam cable car climbing a densely forested green mountain slope: a tall white steel lattice pylon "
         "with a T-shaped cross arm carrying two thin black cables, small boxy gondola cabins in bright green, "
         "yellow and red with dark windows hanging from the cables at different heights, lush round tree "
         "canopies covering the slope below." + VIGNETTE),
        ("bong-dien-dien", "cho-tinh-bien", "Chợ Tịnh Biên", 22, 30,
         "https://vinwonders.com/vi/wonderpedia/news/cho-tinh-bien-an-giang/",
         "Tinh Bien border market as a flat side-view elevation: a long two-storey cream concrete market hall "
         "with a flat roof, a row of upper windows, and a wide projecting entrance canopy on slim white columns, "
         "in front a row of stalls under blue tarps and white-and-orange striped umbrellas with stacked goods, "
         "baskets and colorful shop signboards (no text)."),
        ("banh-xeo-rau-rung", "bao-tang-an-giang", "Bảo tàng An Giang", 24, 28,
         "https://sunparadiseland.com/SunParadiseLandPhuQuoc/tin-tuc/tat-tan-tat-kinh-nghiem-di-chuyen-va-kham-pha-bao-tang-an-giang-22115",
         "An Giang Museum facade: a symmetrical three-storey pale cream building with a flat roof and dark "
         "terracotta-red wings and roof edge, a projecting central block clad in orange-terracotta tiles with a "
         "tall dark glass entrance doorway, wide grey stone steps, a small bronze bust on a red pedestal in "
         "front, round clipped green shrubs and white lamp posts on both sides (no text)."),
    ],
}
