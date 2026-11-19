# -*- coding: utf-8 -*-
"""Dot 5: nang hung-yen len >= 10 dia danh that ve theo anh.

Thay 5 o chung chung (toa nha Ecopark ve chung, thuong diem Ha Lan, nha co
lang Nom ve chung, cho Pho Hien xua, chum tuong Ban) bang 5 dia danh that co
anh bao / trang du lich da soat bang mat (ref/<id>.jpg co san, credits.json
ghi "khong ro giay phep, chi lam anh tham khao"). Giu nguyen 5 o r*/s* cu
(chua Chuong, Van mieu Xich Dang, den Da Hoa, vuon nhan co choi canh,
nha kinh Van Giang) -> tong 10 o r*/s*.
Phong canh: chi vuon nhan cu = 1 (<= 2). Tam linh sau swap: chua Chuong,
Van mieu, den Da Hoa + den Mau = 4 (<= 4).
Bo: cau Yen Lenh (khong tim duoc anh ngoai Commons), ho Ban Nguyet (chi co
anh chup tu tren cao, lai la phong canh), nha tho Pho Hien / dinh An Vu (vuot
tran tam linh), Grand World (kien truc Venice, khong mang dau an Hung Yen).

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_hungyen hung-yen
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: let "
            "rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular crop, "
            "no straight cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside the shape.")

SWAP = {
    "hung-yen": [
        ("ecopark", "sol-forest", "Tháp xanh Sol Forest Ecopark", 46, 26,
         "https://vneconomy.vn/ky-cong-van-hanh-400-vuon-tren-may-cua-thap-xanh-solforest-tai-ecopark.htm",
         "Two slender modern residential towers side by side (the left one taller), pale cream-white concrete "
         "frames with glass windows, every floor wrapped in staggered balconies overflowing with green trees and "
         "hanging plants, giving a 'vertical forest' look; flat roofs with small green rooftop gardens (no text)."),
        ("thuong-diem", "den-mau", "Đền Mẫu Hưng Yên", 30, 30,
         "https://mia.vn/cam-nang-du-lich/den-mau-hung-yen-14009",
         "Old Vietnamese temple hall: a long low building with a wide dark-brown weathered tiled roof whose four "
         "corners curl sharply upward, a smaller second roof tier above, dark red wooden columns and red lacquered "
         "doors along the open front, a stone-paved terrace in front, and a huge ancient banyan tree with tangled "
         "aerial roots growing right beside the hall on the left (no text)."),
        ("nha-co-nom", "cau-da-nom", "Cầu đá làng Nôm", 18, 30,
         "https://nguoiquansat.vn/chiem-nguong-cay-cau-da-co-tram-nam-tuoi-doc-nhat-vo-nhi-dep-nhat-bac-bo-100747.html",
         "Ancient low flat stone bridge of Nom village: long grey-green mossy stone slabs laid end to end on many "
         "pairs of square stone pillars with carved cloud-shaped crossbeams, about nine short spans crossing a "
         "calm green river, weathered and moss-stained, seen as a flat side-view elevation." + VIGNETTE),
        ("cho-pho-hien", "cho-nom", "Chợ Nôm", 22, 30,
         "https://mia.vn/cam-nang-du-lich/kham-pha-lang-nom-17790",
         "Old village market hall of Nom: a long single-storey open-sided shelter with a low dark weathered "
         "tiled roof resting on a row of thick square dark-red brick pillars, brick-paved floor, low brick "
         "counters between the pillars, shown as a flat side-view elevation of the long side (no text)."),
        ("chum-tuong", "cong-lang-nom", "Cổng làng Nôm", 24, 18,
         "https://mia.vn/cam-nang-du-lich/kham-pha-lang-nom-17790",
         "Old village gate of Nom: a tall weathered grey-black stuccoed brick gate with one round-arched passage "
         "and a small tiled roof with upturned corners on top, flanked by two square pillars topped with "
         "lantern-shaped finials and short side walls stepping down, plain blank plaque above the arch (no text)."),
    ],
}
