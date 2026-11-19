# -*- coding: utf-8 -*-
"""Dot 5: nang binh-thuan len 11 dia danh that ve theo anh.

Thay 6 o chung chung (goi ca mai, lau tha, thung da ca, tram luot van dieu,
ho Bau Trang ve chung, lo say ca) bang 6 dia danh that co anh bao / trang du
lich da soat bang mat (ref/<id>.jpg co san, credits.json ghi "khong ro giay
phep, chi lam anh tham khao"). Giu nguyen 5 o r*/s* cu (hai dang Ke Ga,
thap Po Sah Inu, thap nuoc Phan Thiet, doi cat Mui Ne, tuong Phat nam Ta Cu)
-> tong 11.
Phong canh: doi cat Mui Ne + suoi Tien (o chung cu) = 2 (bo Bau Trang).
Tam linh sau swap: Po Sah Inu, Ta Cu, dinh Van Thuy Tu, chua Co Thach = 4.

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_binhthuan binh-thuan
"""

SWAP = {
    "binh-thuan": [
        ("goi-ca-mai", "truong-duc-thanh", "Trường Dục Thanh", 18, 30,
         "https://vinwonders.com/vi/wonderpedia/news/truong-duc-thanh/",
         "Old single-storey schoolhouse of dark brown wooden walls under a wide low hipped roof of weathered "
         "red-brown clay tiles with white-plastered ridges, behind a low dark wooden plank fence; at the right "
         "a small roofed wooden gate with two dark plank doors and its own tiny tiled hip roof, green clipped "
         "hedges along the fence (no text)."),
        ("lau-tha", "cho-phan-thiet", "Chợ Phan Thiết", 24, 30,
         "https://vinwonders.com/vi/wonderpedia/news/cho-phan-thiet/",
         "Big modern market hall seen from the front: a pale grey and white concrete block with louvered vents, "
         "a central coral-red facade panel with a round white clock, under a shallow arched steel truss canopy "
         "on top; a row of blue awning stalls along the ground floor in front (no text)."),
        ("thung-da-ca", "dinh-van-thuy-tu", "Dinh Vạn Thủy Tú", 22, 28,
         "https://vinwonders.com/vi/wonderpedia/news/dinh-van-thuy-tu/",
         "Whale-worship temple gate: a white-pillared fence with ornate white lattice panels and a red iron "
         "gate, behind it a two-tier gatehouse with orange glazed tile roofs, dragon figures on the ridge, a red "
         "signboard and red column couplets, and a taller red-walled hall with an orange tiled roof behind "
         "(no text)."),
        ("tram-van-dieu", "lau-ong-hoang", "Lầu Ông Hoàng", 30, 16,
         "https://mia.vn/cam-nang-du-lich/lau-ong-hoang-di-vang-vang-son-cua-chuyen-tinh-thi-si-han-mac-tu-7253",
         "Ruined square tower of a French villa: a tall weathered beige-grey stone and brick shaft with crumbling "
         "uneven top edge sprouting small green weeds, rows of small dark square holes, one dark doorway at the "
         "base, standing on a small dry grassy hilltop with a few bare shrubs."),
        ("ho-bau-trang", "lau-dai-ruou-vang", "Lâu đài rượu vang", 30, 30,
         "https://www.vietnambooking.com/du-lich/blog-du-lich/lau-dai-ruou-vang-phan-thiet.html",
         "European-style wine castle: a long terracotta-orange brick arcade wall with round arches and a "
         "crenellated parapet, flanked by two tall square grey-stone towers with crenellated tops and green ivy "
         "climbing their sides, a cobbled courtyard and round green shrubs in front (no text)."),
        ("lo-say-ca", "chua-co-thach", "Chùa Cổ Thạch", 32, 28,
         "https://mia.vn/cam-nang-du-lich/ve-dep-chua-hang-binh-thuan-chua-co-thach-linh-thieng-say-me-long-nguoi-7302",
         "Cliffside pagoda among giant boulders: a cream-white square bell tower with arched openings and a "
         "curved roof crowned by colorful ceramic-mosaic dragons, a lower shrine gate with mosaic-tiled curved "
         "eaves below, set against huge rounded brown granite boulders and leafy green trees (no text)."),
    ],
}
