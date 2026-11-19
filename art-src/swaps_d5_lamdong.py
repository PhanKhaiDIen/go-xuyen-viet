# -*- coding: utf-8 -*-
"""Dot 5: nang lam-dong len >= 10 dia danh that ve theo anh.

Thay 4 o chung chung (biet thu Phap ve chung, doi thong, doi che Bao Loc ve
chung, ca tam) bang 4 dia danh that co anh mia.vn da soat bang mat
(ref/<id>.jpg, credits.json ghi "khong ro giay phep, chi lam anh tham khao").
Giu nguyen 8 o r* cu (ga Da Lat, nha tho Con Ga, Dinh Bao Dai, chua Linh
Phuoc, biet thu Hang Nga, nha tho Domaine de Marie, Cao dang Su pham, Thien
vien Truc Lam) -> tong 12.
Phong canh 1 o that: doi che Cau Dat.
Tam linh 4 o (giu nguyen): nha tho Con Ga, Domaine de Marie, chua Linh Phuoc,
Truc Lam.
Bo: ho Xuan Huong, thac Datanla, Langbiang (da co o canh xa, them phong canh);
Vien Pasteur (du 12 o, anh mia khong ro).

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_lamdong lam-dong
"""

VIG = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: let "
       "rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular crop, "
       "no straight cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside the shape.")

SWAP = {
    "lam-dong": [
        ("biet-thu-phap", "dinh-toan-quyen", "Dinh Toàn quyền (Dinh II)", 30, 30,
         "https://mia.vn/cam-nang-du-lich/dinh-2-da-lat-dinh-toan-quyen-decoux-dinh-thu-xa-hoa-long-lay-giua-doi-thong-1309",
         "1930s Art Deco governor's villa: a two-storey ochre-yellow building with flat roofs and thin white "
         "cantilevered concrete eaves, a rounded curved bay at the front corner with tall green-framed windows "
         "and a curved balcony above under a deep flat white canopy, a slightly taller block with a small "
         "round chimney behind, a vine-covered wooden pergola along the right side, trimmed green hedges and "
         "red flower beds at the base, tall pines behind."),
        ("hang-thong", "cho-da-lat", "Chợ Đà Lạt", 26, 30,
         "https://mia.vn/cam-nang-du-lich/kham-pha-cho-da-lat-khu-cho-sam-uat-hang-dau-thanh-pho-ngan-hoa-1331",
         "1958 modernist market hall: a long low white concrete building, an upper white band with big "
         "orange-red block letters (no text), below it a long orange tiled awning over rows of grey louvered "
         "vertical fins, a striped teal-and-white canvas awning over the central entrance, wide white "
         "zig-zag outdoor staircases with railings climbing both ends to the roof terrace, small palm trees "
         "at the front, as a flat side-view elevation."),
        ("doi-che-bao-loc", "doi-che-cau-dat", "Đồi chè Cầu Đất", 20, 30,
         "https://mia.vn/cam-nang-du-lich/doi-che-cau-dat-ve-dep-ngut-ngan-giua-thien-nhien-da-lat-9205",
         "Rolling highland tea hill: a gentle rounded hill covered in neat curving parallel rows of bright "
         "yellow-green tea bushes following the contour, thin dark soil paths between the rows, a few tall "
         "dark green pine trees standing on the crest." + VIG),
        ("ca-tam", "atiso-lam-vien", "Nụ Atiso kính quảng trường Lâm Viên", 24, 24,
         "https://mia.vn/cam-nang-du-lich/quang-truong-lam-vien-bieu-tuong-cua-thanh-pho-da-lat-tho-mong-1340",
         "Giant glass artichoke-bud building on Lam Vien Square: a tilted rounded bud shape made of "
         "overlapping curved layers of triangular glass panels, pale yellow-green and teal glass with thin "
         "dark steel frames, the top layer curling to a point like a bud leaf, a dark green glazed entrance at "
         "the base, sitting on light grey granite paving with a row of small flower pots (no text)."),
    ],
}
