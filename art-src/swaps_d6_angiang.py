# -*- coding: utf-8 -*-
"""Dot 6: giam o tam linh cua an-giang tu 5 xuong 4.

Thay Nha tho chinh toa Long Xuyen (r1 o 0, hang back pos 0) bang Nha trung bay
Van hoa Oc Eo (Thoai Son, chan nui Ba The) - cong trinh bao tang co dang rieng,
khong phai noi tho cung, khong phai phong canh. Anh trang du lich da soat bang
mat (ref/nha-trung-bay-oc-eo.jpg), credits.json ghi "khong ro giay phep, chi lam
anh tham khao". Tam linh sau swap: lang Thoai Ngoc Hau, tuong Phat Di Lac nui
Cam, thanh duong Jamiul Azhar, mieu Ba Chua Xu = 4. Phong canh giu 2.

Da thu va bo: cua khau quoc te Tinh Bien (anh bao chi chi thay xe tai, khong ro
kien truc), nha san Cham Chau Giang (khong co anh nha san ro, toan thanh duong),
Cong Troi Tri Ton (la cong chua Koh Kas -> tam linh).

python -I -X utf8 art-src/swap_landmarks.py swaps_d6_angiang an-giang
"""

SWAP = {
    "an-giang": [
        ("nha-tho-long-xuyen", "nha-trung-bay-oc-eo", "Nhà trưng bày Văn hóa Óc Eo", 30, 30,
         "https://sunparadiseland.com/SunParadiseLandPhuQuoc/tin-tuc/bao-tang-van-hoa-oc-eo-noi-luu-giu-bao-vat-quoc-gia-22202",
         "Symmetrical two-storey museum facade in pale pink and cream stucco with dark terracotta-red brick "
         "pilasters and corner piers: a tall central bay crowned by a small hipped orange-tiled roof with "
         "louvred vents, a big white semicircular arch over the entrance (no text), a dark wooden double door "
         "at the top of a short flight of steps, tall red window panels on the lower wings with cream "
         "cornices; in front a low white-and-brick fence whose posts are shaped like small stupas with gold "
         "tips, and two pale blue-grey Hindu deity statues beside the steps, drawn as a flat front elevation."),
    ],
}
