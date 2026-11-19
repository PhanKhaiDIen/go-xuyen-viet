# -*- coding: utf-8 -*-
"""Dot 5: nang binh-duong len >= 10 dia danh that ve theo anh.

Thay 4 o chung chung (goi ga mang cut, lo gom chung, day tro cong nhan,
cong khu cong nghiep) bang 4 dia danh that co anh bai mia.vn / vov.vn da soat
bang mat (ref/<id>.jpg, credits.json ghi "khong ro giay phep, chi lam anh
tham khao"). Giu nguyen 7 o r* cu (Trung tam Hanh chinh thap doi, chua Hoi
Khanh, den Dai Nam Van Hien, cong Dai Nam, nha tho Phu Cuong, cho Thu Dau
Mot, nha tu Phu Loi) -> tong 11.
Phong canh 0 o.
Tam linh 4 o: chua Hoi Khanh, den Dai Nam Van Hien, nha tho Phu Cuong,
chua Ba Thien Hau.
Bo: Becamex Tower (chi co anh chup tu tren cao / mat bang), chua nui Chau Thoi
(thanh o tam linh thu 5), dia dao Tay Nam Ben Cat (khong tim duoc anh),
Lac Canh Dai Nam (trung Dai Nam), nha co Tran Van Ho (khong co anh rieng).

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_binhduong binh-duong
"""

SWAP = {
    "binh-duong": [
        ("goi-ga-mang-cut", "nha-co-tran-cong-vang", "Nhà cổ Trần Công Vàng", 20, 28,
         "https://mia.vn/cam-nang-du-lich/tham-quan-nha-co-ong-tran-cong-vang-cung-voi-kien-truc-nghe-thuat-xua-6647",
         "Century-old southern Vietnamese wooden house as a flat side-view elevation: one low storey under a "
         "very large, steep hipped roof of weathered orange-brown clay tiles that covers most of the height, "
         "a white plastered gable ridge cap, dark brown lacquered wooden wall panels and carved lattice "
         "transom windows under the deep eaves, a low raised brick plinth with bonsai trees in grey stone "
         "pots lined up in front (no text)."),
        ("lo-gom", "lo-lu-dai-hung", "Lò lu Đại Hưng", 24, 30,
         "https://vov.vn/van-hoa/ve-lo-lu-dai-hung-lang-nghe-cau-chuyen-cua-dat-lua-va-thoi-gian-post1340995.vov",
         "Traditional handmade pottery yard of the 180-year-old Dai Hung jar kiln: a long open-sided shed "
         "with a low-pitched rusty corrugated tin roof on thin dark wooden posts, under and in front of it "
         "dense rows of unglazed terracotta-orange round jars and wide pots drying on the bare earth, more "
         "jars stacked in the shade at the back (no text)."),
        ("day-tro", "chua-ba-thien-hau", "Chùa Bà Thiên Hậu", 26, 30,
         "https://mia.vn/cam-nang-du-lich/chua-ba-thien-hau-binh-duong-tim-ve-chon-binh-yen-noi-cua-phat-6521",
         "Chinese-style Thien Hau temple of Thu Dau Mot seen from the front: a wide low hall of beige-tan "
         "brick with a green glazed tile roof edged in red, the ridge crowded with colourful ceramic "
         "figurines and two curling green dragons, red lattice windows, red pillars wrapped by gold dragons "
         "flanking a yellow-framed doorway, two big red round lanterns, white stone lions on gold pedestals, "
         "a gold bronze incense urn and trimmed green shrubs in front (no text)."),
        ("cong-kcn", "tuong-dai-bau-bang", "Tượng đài chiến thắng Bàu Bàng", 40, 22,
         "https://mia.vn/cam-nang-du-lich/khu-tuong-dai-chien-thang-bau-bang-khac-ghi-dau-an-ve-mot-thoi-vang-son-6585",
         "Bau Bang victory monument: a tall light-grey granite sculpture of three soldiers in angular, "
         "blocky cubist style, one on top raising a fist and a rifle, the others aiming rifles forward, "
         "rising from a stepped tapering pillar of large grey stone blocks on a low granite base with "
         "wide steps, a red flag with a yellow star on a thin pole beside it and round green shrubs at "
         "the foot (no text)."),
    ],
}
