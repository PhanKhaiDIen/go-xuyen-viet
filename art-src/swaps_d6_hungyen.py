# -*- coding: utf-8 -*-
"""Dot 6: nang hung-yen tu 8 len 10 dia danh that ve theo anh.

Thay 2 o s1 chi la canh doi thuong (vuon nhan co choi canh, nha kinh hoa cay
canh Van Giang) bang 2 dia danh that co anh bao / trang du lich da soat bang
mat (ref/<id>.jpg co san, credits.json ghi "khong ro giay phep, chi lam anh
tham khao"). Giu hang / vi tri / thu tu xay cua o cu (ca hai deu hang back).
Phong canh: bien tao song VinWonders Wave Park = 1 (<= 2). Tam linh khong doi
(chua Chuong, Van mieu, den Da Hoa, den Mau = 4).
Bo: cau Yen Lenh (da co o ve chung; khong tim duoc anh ngoai Commons), DH Su
pham Ky thuat (anh chi co bang ron / dong nguoi), TTTM noi Ecopark (anh phoi
canh, chua xay), cay nhan to chua Hien (khong co anh ro), Dong Do Quang Hoi /
dinh Hien (vuot tran tam linh).

python -I -X utf8 art-src/swap_landmarks.py swaps_d6_hungyen hung-yen
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: let "
            "rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular crop, "
            "no straight cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside the shape.")

SWAP = {
    "hung-yen": [
        ("choi-vuon-nhan", "bien-tao-song", "Biển tạo sóng VinWonders Wave Park", 28, 28,
         "https://mia.vn/cam-nang-du-lich/cong-vien-royal-wave-park-17899",
         "Artificial wave beach of Vinhomes Ocean Park 2: a calm turquoise saltwater lagoon with a white sand "
         "beach and rows of tall coconut palms, behind it a rugged grey-brown rock island with small white "
         "waterfalls pouring down, crowned by ruined sandstone-colored Greek-style columns and stone lintels like "
         "an ancient temple ruin, a few colorful beach umbrellas on the sand; no buildings, no cranes "
         "(no text)." + VIGNETTE),
        ("nha-kinh-van-giang", "cau-hoa-giay", "Cầu hoa giấy Ecopark", 22, 30,
         "https://nhadautu.vn/phat-sot-voi-con-duong-hoa-giay-dep-quen-loi-ve-o-ecopark-d38124.html",
         "Long low grey concrete road bridge of Ecopark over the green Bac Hung Hai canal, a flat girder deck "
         "on a few short square piers, both railings completely smothered in dense crimson-red and deep rose "
         "bougainvillea hedges (paint the flowers red-rose, never pure magenta) spilling over the edges, a slim street lamp on the deck, leafy green trees on "
         "both banks, seen as a flat side-view elevation (no text)." + VIGNETTE),
    ],
}
