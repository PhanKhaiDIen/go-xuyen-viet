# -*- coding: utf-8 -*-
"""Dot 6: giam o tam linh cua nam-dinh tu 5 xuong 4.

Nam Dinh co 5 o tam linh (thap Pho Minh, den Tran, nha tho Bui Chu, Phu Nhai,
Hai Ly) trong do 3 nha tho. Thay o Nha tho Phu Nhai (hang back, pos 4) bang
cong chinh cho Rong - cong trinh doi thuong co dang rieng (hai con rong dap
noi tren mai, hinh tron am duong o giua). Anh bao Thanh Nien da soat bang mat
(ref/cho-rong.jpg, credits.json ghi "khong ro giay phep, chi lam anh tham
khao"). O "Sap vai cho Rong" hang truoc la sap hang, khong trung hinh.

python -I -X utf8 art-src/swap_landmarks.py swaps_d6_namdinh nam-dinh
"""

SWAP = {
    "nam-dinh": [
        ("phu-nhai", "cho-rong", "Chợ Rồng", 40, 30,
         "https://thanhnien.vn/tieu-thuong-cho-rong-lon-nhat-nam-dinh-dong-loat-dong-cua-ngung-kinh-doanh-185250605132452925.htm",
         "Front gate of a 1990s concrete market hall, drawn as a flat front elevation: a tall central gate "
         "block in pale cream and grey with a large square opening and a squared arch above, a small pink "
         "clock panel and a short red-tiled awning over the passage, flanked by two lower pale yellow "
         "two-storey wings with blue metal awnings. The roofline is crowned by a big ornamental grey-green "
         "crest with a black-and-white yin-yang disc in the middle and two long sculpted grey dragons "
         "stretching along the roof on either side; building only, no trees in front, no vehicles "
         "(no text)."),
    ],
}
