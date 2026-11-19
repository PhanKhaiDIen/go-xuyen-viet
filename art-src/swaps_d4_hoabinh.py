# -*- coding: utf-8 -*-
"""Dot 4: nang hoa-binh len >= 10 dia danh that ve theo anh.

Thay 7 o chung chung (nha may duong trung 4 tinh, bo mia tim trung Hau Giang,
ben thuyen chung chung, deo da trang ban ve chung, ruong mia, xuong tho cam,
vuon cam) bang 7 dia danh that co anh bao / trang du lich da soat bang mat
(ref/<id>.jpg co san, credits.json ghi "khong ro giay phep, chi lam anh tham
khao"). Giu nguyen 4 o r*/s* cu (tuong Bac Ho, nha san ban Lac, thuy dien
Hoa Binh, dong Thac Bo) -> tong 11.
Phong canh dung 2 o, deu hang back: long ho Thung Nai + deo Thung Khe.
Tam linh sau swap: den Chua Thac Bo (+ dong Thac Bo cu) = 2 (<= 4).

python -I -X utf8 art-src/swap_landmarks.py swaps_d4_hoabinh hoa-binh
"""

SWAP = {
    "hoa-binh": [
        ("nha-may-duong", "den-chua-thac-bo", "Đền Chúa Thác Bờ", 34, 28,
         "https://mia.vn/cam-nang-du-lich/chiem-bai-den-chua-thac-bo-an-yen-giua-manh-dat-hoa-binh-11829",
         "Vietnamese lakeside temple facade in warm pink-red and ochre: a tall central gate tower with three "
         "stacked curved tiled roofs, dragon and phoenix figures on the ridges, small colorful flags on poles, "
         "an arched entrance below and red-shingled side roofs on round columns; building only, no people "
         "(no text)."),
        ("vuon-cam", "nha-may-in-tien", "Nhà máy in tiền Chi Nê", 22, 30,
         "https://mia.vn/cam-nang-du-lich/lich-su-va-kinh-nghiem-tham-quan-di-tich-nha-may-in-tien-21884",
         "Restored single-storey French colonial plantation house painted white: wide triangular gable with "
         "vent slats, dark tiled awning roofs over a small front porch, tall brown wooden doors and shuttered "
         "windows with red trim, low white balustrade, standing on a reddish brick yard with clipped green "
         "trees beside it (no text)."),
        ("xuong-tho-cam", "quang-truong-hoa-binh", "Quảng trường Hòa Bình", 26, 30,
         "https://daidoanket.vn/hoa-binh-12-ty-de-cai-tao-sua-chua-quang-truong-hoa-binh-10262191.html",
         "Modern monument of Hoa Binh square: a cluster of tall pale grey concrete pylons of different heights "
         "carrying a big round bronze gong-like disc at the center, standing on a grassy stepped mound with "
         "wide grey stone staircases climbing up both sides (no text)."),
        ("ruong-mia", "suoi-khoang-kim-boi", "Khu tắm khoáng Kim Bôi", 24, 30,
         "https://mia.vn/cam-nang-du-lich/suoi-khoang-kim-boi-vien-ngoc-quy-giua-nui-rung-phia-bac-11826",
         "Hot-spring bathing resort nestled under limestone peaks: a curving turquoise mineral-water pool with "
         "pale mosaic edges, a small thatched round pavilion by the water, big dark-thatched conical-roof "
         "buildings and long low pavilions with grey shingle roofs among green lawns and trees."),
        ("ben-thuyen-ho", "thung-nai", "Lòng hồ Thung Nai", 26, 30,
         "https://mia.vn/cam-nang-du-lich/tam-ho-thung-nai-hoa-binh-tham-ban-lang-dam-van-hoa-dan-toc-11824",
         "Hoa Binh reservoir at Thung Nai seen from above: a broad jade-green lake dotted with small round "
         "forest-covered limestone islands, a dirt road winding over the biggest island, layered blue-green "
         "mountain ridges behind. Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE "
         "against the magenta: let rocks, banks, trees or grass form the silhouette and taper off at both "
         "sides — NO rectangular crop, no straight cut edges, no postcard frame, no sky inside the shape."),
        ("deo-thung-khe", "deo-thung-khe-that", "Đèo Thung Khe (đèo Đá Trắng)", 30, 30,
         "https://mia.vn/cam-nang-du-lich/hung-vi-deo-da-trang-cung-duong-ngoan-muc-giua-tay-bac-11886",
         "Thung Khe pass summit: a chalk-white limestone slope like snow, a sharp white rocky peak behind, a "
         "row of small stilt huts with blue and brown tarpaulin roofs (the roadside market) perched on the "
         "white crest, patches of green shrubs and distant misty karst hills. Draw it as a free-standing "
         "vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: let rocks, banks, trees or grass "
         "form the silhouette and taper off at both sides — NO rectangular crop, no straight cut edges, no "
         "postcard frame, no sky inside the shape."),
        ("bo-mia", "coi-xay-gio-thung-nai", "Cối xay gió Thung Nai", 24, 18,
         "https://www.vietnambooking.com/du-lich/blog-du-lich/du-lich-thung-nai-hoa-binh-2-ngay-1-dem.html",
         "Famous windmill of Thung Nai islet: a squat dark brick tower on a green hilltop carrying four long "
         "yellow lattice blades, a narrow stone staircase climbing the grassy slope up to it, a few trees "
         "around (no text)."),
    ],
}
