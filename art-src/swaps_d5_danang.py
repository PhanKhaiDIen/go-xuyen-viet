# -*- coding: utf-8 -*-
"""Dot 5: nang da-nang len >= 10 dia danh that ve theo anh.

Thay 7 o chung chung (toa thap kinh, cau day vang chung, vong quay ve chung,
lang Phap ve chung, bun cha ca, che xoa xoa, banh trang cuon) bang 7 dia danh
that co anh bao / trang du lich da soat bang mat (ref/<id>.jpg co san,
credits.json ghi "khong ro giay phep, chi lam anh tham khao"). Giu nguyen 5 o
r*/s* cu (cau Rong, cau Vang, Ngu Hanh Son, tuong Phat Ba Son Tra, nha tho
Con Ga) -> tong 12.
Phong canh: Ngu Hanh Son + bai tam My Khe (cu) = 2, khong them.
Tam linh: Linh Ung + nha tho Con Ga (cu) = 2, khong them.
Cau: cau Tran Thi Ly thay dung o cau day vang chung (so cau khong doi, dang
cot buom nghieng khac han cau Rong vom thep va cau Vang ban tay da).

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_danang da-nang
"""

VIGNETTE = (
    " Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: let rocks, "
    "banks, trees or grass form the silhouette and taper off at both sides — NO rectangular crop, no straight "
    "cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside the shape."
)

SWAP = {
    "da-nang": [
        ("thap-kinh", "trung-tam-hanh-chinh", "Trung tâm Hành chính Đà Nẵng", 46, 18,
         "https://danangfantasticity.com/en/category/cong-trinh-hien-dai?id=12913",
         "Da Nang Administrative Center, a slender 34-storey glass skyscraper shaped like a corn cob: an "
         "elongated tapered oval tower clad in blue-grey glass with fine vertical silver mullions, a few "
         "spiral seam lines wrapping around it, the top narrowing into a pointed crown, standing on a wide "
         "low pale-grey podium with a curved glass roof and green lawns (no text)."),
        ("cau-day-vang", "cau-tran-thi-ly", "Cầu Trần Thị Lý", 30, 30,
         "https://mia.vn/cam-nang-du-lich/cau-tran-thi-ly-da-nang-14983",
         "Tran Thi Ly bridge as a flat side-view elevation: a long flat grey concrete deck on slim piers over "
         "the river, one single tall white pylon leaning backwards like a sail mast at one end, a fan of many "
         "thin straight cables in rainbow colors (red, orange, yellow, blue) fanning down from the mast top "
         "to the deck, light street lamps along the white railings (no text)." + VIGNETTE),
        ("vong-quay", "sun-wheel", "Vòng quay Sun Wheel", 44, 30,
         "https://www.vietnambooking.com/du-lich/blog-du-lich/vong-quay-mat-troi-sun-wheel-da-nang.html",
         "Sun Wheel giant ferris wheel of Asia Park: a huge white steel lattice ring with thin white spokes "
         "around a small hub, many round red gondola cabins hanging all around the rim, held by two white "
         "A-frame legs; at its foot a small Asian-style gate pavilion with stacked dark red curved roofs and "
         "a white clock tower in front (no text)."),
        ("ba-na", "lang-phap-ba-na", "Làng Pháp Bà Nà", 32, 30,
         "https://mia.vn/cam-nang-du-lich/den-mercure-danang-french-village-bana-hills-trai-nghiem-lau-dai-disney-ngoai-doi-thuc-6475",
         "French village on top of Ba Na Hills: a cluster of cream stone castle buildings, round towers with "
         "tall pointed dark slate cone roofs, a central four-storey grey-roofed manor with dormer windows and "
         "walls covered in green ivy, a pale stone rampart with arched windows and a small arched gate at the "
         "front, green trees at both sides (no text)."),
        ("bun-cha-ca", "bao-tang-cham", "Bảo tàng Điêu khắc Chăm", 22, 30,
         "https://mia.vn/cam-nang-du-lich/bao-tang-dieu-khac-cham-da-nang-noi-luu-giu-di-san-cham-pa-1754",
         "Museum of Cham Sculpture as a flat side-view elevation: a long low one-to-two-storey French colonial "
         "building painted mustard yellow, flat red-tiled roofs edged by parapets studded with small pointed "
         "Cham-style tower finials at every corner and along the edge, tall narrow windows with white trim, "
         "a pale yellow fence with white pillars and big green trees in the garden (no text)."),
        ("che-xoa-xoa", "thanh-dien-hai", "Thành Điện Hải", 20, 26,
         "https://mia.vn/cam-nang-du-lich/thuong-lam-thanh-dien-hai-13792",
         "Dien Hai citadel gate: an old square gate block of weathered red brick with grey plastered pillars "
         "and a flat grey cornice, a round-arched opening closed by a dark red wooden double door, a low "
         "mossy brick rampart wall stretching to one side with green shrubs on top, a grey stone balustrade "
         "bridge over a green moat in front; draw only the gate and wall, no tower behind (no text)."),
        ("banh-trang-cuon", "cho-han", "Chợ Hàn", 24, 28,
         "https://mia.vn/cam-nang-du-lich/luu-ngay-kinh-nghiem-di-cho-han-da-nang-an-no-ne-lai-mua-qua-tha-ga-1930",
         "Han Market front entrance: a boxy two-storey concrete market hall faced with dark grey granite, a "
         "wide white sign panel with a thick blue band (no letters) above a wide dark entrance with a flat canopy, "
         "two red flags on a pole on top, strings of colorful triangle bunting flags hanging across the "
         "facade, small souvenir stalls with hats and bags at both sides of the entrance (no text)."),
    ],
}
