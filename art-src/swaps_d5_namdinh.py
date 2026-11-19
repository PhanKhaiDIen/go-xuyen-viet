# -*- coding: utf-8 -*-
"""Dot 5: nang nam-dinh len >= 10 dia danh that ve theo anh.

Thay 4 o chung chung (nha may det ve chung, ga ve chung, may det co trung
voi bao tang det, cang ca Hai Thinh chung chung) bang 4 dia danh that co anh
bao / trang du lich da soat bang mat (ref/<id>.jpg, credits.json ghi "khong ro
giay phep, chi lam anh tham khao"). Giu nguyen 7 dia danh o r*/s* cu (thap
Pho Minh, tuong dai Tran Hung Dao, nha tho Phu Nhai, nha tho do Hai Ly, cot
co Nam Dinh, den Tran, nha tho Bui Chu; rap chieu bong s1 la canh doi thuong,
khong tinh) -> tong 11.
Phong canh: 0 o.
Tam linh: 5 o CU (Pho Minh, Phu Nhai, Hai Ly, den Tran, Bui Chu) - da vuot
tran 4 tu truoc, dot nay KHONG them o tam linh nao.
Bo: chua Co Le, phu Day, nha tho Kien Lao, nha tho Hung Nghia (tam linh, da
vuot tran); cau Do Quan (chi co anh ban dem, da co cau Thien Truong); hai dang
Van Ly (khong tim thay anh / bai); cho Rong (khong co anh toan canh toa
nha); ho Vi Xuyen, bien Thinh Long / Quat Lam, VQG Xuan Thuy (phong canh,
khong can).

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_namdinh nam-dinh
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: let "
            "rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular crop, "
            "no straight cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside the shape.")

SWAP = {
    "nam-dinh": [
        ("nha-may-det", "bao-tang-det", "Bảo tàng Dệt may Nam Định", 30, 30,
         "https://mia.vn/cam-nang-du-lich/cau-do-quan-nam-dinh-16049",
         "Old French colonial textile-factory headquarters, now the Nam Dinh textile museum: a two-storey "
         "red-orange brick building with a dark red tiled hip roof and small dormer windows, a projecting "
         "pale-yellow central portico with four white round columns on the upper floor and a tall arched "
         "window, a light blue-grey stuccoed base, and two curving white stone staircases with balustrades "
         "sweeping down left and right to the ground (no text)."),
        ("ga", "ga-nam-dinh", "Ga Nam Định", 26, 30,
         "https://mia.vn/cam-nang-du-lich/ga-nam-dinh-nhung-thong-tin-can-biet-15654",
         "Nam Dinh railway station: a plain modern two-storey station building with pale grey rendered walls, "
         "a flat roof with a row of big rooftop letters (no text, draw them as a thin blank red bar), large "
         "white-framed glass windows across the upper floor with a square white clock panel in the middle, "
         "a long flat concrete canopy over the ground-floor glass doors, and a darker grey pilaster tower "
         "at the left corner."),
        ("may-det", "cau-ngoi-hai-anh", "Cầu Ngói chợ Lương", 20, 30,
         "https://mia.vn/cam-nang-du-lich/kham-pha-hai-hau-nam-dinh-20770",
         "Old covered wooden bridge of Hai Anh (Luong market): a low gently arched bridge with a long curved "
         "roof of weathered brown-red clay tiles on dark wooden posts and open wooden railings, entered through "
         "a small ochre-yellow stucco gatehouse with an arched doorway and a tiny tiled roof at the left end, "
         "with a low grey stone balustrade continuing at the right end." + VIGNETTE),
        ("cang-hai-thinh", "cau-thien-truong", "Cầu Thiên Trường", 30, 30,
         "https://cafef.vn/lien-hoan-du-an-cau-duong-gan-10000-ty-dong-o-ninh-binh-188260901072812057.chn",
         "Thien Truong cable-stayed bridge over the Dao river, as a flat side-view elevation: two tall white "
         "concrete pylons shaped like lotus buds (each pylon is a pointed teardrop-shaped open loop splitting "
         "into two legs that rest on a round pier), fans of thin white stay cables running down to a long flat "
         "grey concrete deck with red railing dots, the deck stepping down onto low piers at both ends over "
         "brown river water." + VIGNETTE),
    ],
}
