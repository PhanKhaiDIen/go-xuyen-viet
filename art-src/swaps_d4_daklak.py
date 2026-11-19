# -*- coding: utf-8 -*-
"""Dot 4: nang dak-lak len >= 10 dia danh that ve theo anh.

Thay 8 o chung chung (qua nhieu mon ca phe lap lai: xuong rang, quan ca phe
vuon, nha may ca phe, ghe dau ca phe, qua ca cao; cung vuon bo, quay ruou
can, vong) bang 8 dia danh that co anh bao / trang du lich da soat bang mat
(ref/<id>.jpg co san, credits.json ghi "khong ro giay phep, chi lam anh tham
khao"). Giu nguyen 4 o r1 cu (tuong dai Chien thang, chua Khai Doan, nha day
Buon Ma Thuot, nha dai E De) -> tong 12.
Phong canh: thac Dray Nur (hang back) = 1 (o 'Ben ho Lak' chung giu nguyen).
Tam linh sau swap: chua Khai Doan + thap Yang Prong + nha tho chinh toa
+ mo vua voi = 4 (<= 4).
Bo: nha san co vua san voi Ban Don (khong tim duoc anh toan canh ro rang).

python -I -X utf8 art-src/swap_landmarks.py swaps_d4_daklak dak-lak
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: "
            "let rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular "
            "crop, no straight cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside "
            "the shape.")

SWAP = {
    "dak-lak": [
        ("xuong-rang", "bao-tang-ca-phe", "Bảo tàng Thế giới Cà phê", 26, 30,
         "https://mia.vn/cam-nang-du-lich/bao-tang-the-gioi-ca-phe-voi-khong-gian-doc-dao-noi-tay-nguyen-gio-long-5620",
         "World Coffee Museum of Buon Ma Thuot as a flat side-view elevation: a cluster of five tall sharply "
         "pointed A-frame roofs that curve down to the ground like stylized Ede longhouse roofs, clad in "
         "rough beige-grey stone tiles, with dark arched glass openings at their bases, standing on a green "
         "lawn with small trees (no text)."),
        ("vuon-bo", "thap-yang-prong", "Tháp Chăm Yang Prong", 34, 22,
         "https://mia.vn/cam-nang-du-lich/kham-pha-thap-cham-yang-prong-vo-cung-co-kinh-o-buon-ma-thuot-5602",
         "Yang Prong Cham tower: a single square orange-red brick tower with a bulging beehive-shaped upper "
         "body made of many stacked horizontal brick tiers, a small dark doorway with a pointed brick frame on "
         "a projecting porch, weathered brick base, framed by tall forest trees (no text)."),
        ("quan-ca-phe", "nha-tho-bmt", "Nhà thờ Chính tòa Buôn Ma Thuột", 44, 26,
         "https://mia.vn/cam-nang-du-lich/nha-tho-thanh-tam-voi-kien-truc-nha-go-dai-truyen-thong-day-thu-vi-5622",
         "Sacred Heart Cathedral of Buon Ma Thuot: a pale blue-grey church facade with one tall slim square "
         "bell tower, an arched open belfry near the top under a small pointed cap and a white cross, steep "
         "gabled nave with red-tiled side roofs, and in front a white statue of Jesus with open arms on a red "
         "brick flower bed with green shrubs (no text)."),
        ("nha-may-che-bien", "bao-tang-dak-lak", "Bảo tàng Đắk Lắk", 30, 30,
         "https://mia.vn/cam-nang-du-lich/bao-tang-dak-lak-diem-tham-quan-lich-su-vua-dep-vua-y-nghia-5678",
         "Dak Lak Museum: a modern building whose huge steep A-shaped roof sweeps down like an Ede longhouse "
         "roof, the roof made of vertical cream-beige concrete fins, a dark glass front under the peak, long "
         "low wings with the same vertical fins, wide grey stone steps in front and trees beside (no text)."),
        ("quay-ruou-can", "thac-dray-nur", "Thác Dray Nur", 30, 30,
         "https://mia.vn/cam-nang-du-lich/thac-dray-nur-12822",
         "Dray Nur waterfall as a flat side-view elevation: a long curved cliff of dark brown-grey basalt "
         "rock columns with two or three white curtains of water falling into a deep emerald-green pool, green "
         "bushes and trees on the rocky top and banks." + VIGNETTE),
        ("vong", "cau-treo-buon-don", "Cầu treo Buôn Đôn", 18, 30,
         "https://mia.vn/cam-nang-du-lich/buon-don-buon-me-thuot-18855",
         "Buon Don wooden suspension footbridge: a long narrow walkway of brown wooden planks with railings "
         "of thin wooden poles, held up by X-braced wooden stilt legs standing in a shallow clear green "
         "stream with white rapids over rocks, leafy green trees and banks at both ends." + VIGNETTE),
        ("ghe-quan-ca-phe", "biet-dien-bao-dai", "Biệt điện Bảo Đại", 22, 30,
         "https://plo.vn/doc-dao-biet-dien-bao-dai-o-tp-buon-ma-thuot-post732122.html",
         "Bao Dai's palace in Buon Ma Thuot as a flat side-view elevation: a long single-storey French "
         "colonial villa with pale ochre-yellow walls, steep dark brown tiled roofs, a tall central triangular "
         "gable with dark timber trim and small windows, a low stone-faced terrace wall and clipped bonsai "
         "shrubs in big pots in front, big shade trees around (no text)."),
        ("ca-cao", "mo-vua-voi", "Mộ Vua voi Bản Đôn", 26, 22,
         "https://mia.vn/cam-nang-du-lich/mo-vua-voi-buon-ma-thuot-14100",
         "Tomb of the Elephant King at Ban Don: a tall slender Lao-style stupa of weathered grey-beige "
         "plaster with a stepped square base, a small dark doorway and a needle-like pointed spire, beside a "
         "low old square tomb house with mossy walls, low grey stone fences, green grass and trees (no "
         "text)."),
    ],
}
