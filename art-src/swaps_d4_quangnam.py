# -*- coding: utf-8 -*-
"""Dot 4: nang quang-nam len >= 10 dia danh that ve theo anh.

Thay 7 o chung chung (tiem may, quan tre ven bien, tiem den long, lang rau
Tra Que, rung dua Bay Mau ve chung, xe banh mi, ghe may) bang 7 dia danh that
co anh bao / trang du lich da soat bang mat (ref/<id>.jpg co san,
credits.json ghi "khong ro giay phep, chi lam anh tham khao"). Mo rong ra ca
tinh: thap Bang An (Dien Ban), tuong dai Me Thu (Tam Ky), lang bich hoa Tam
Thanh (Tam Ky), cau Cua Dai (Hoi An - Duy Xuyen). Giu nguyen 4 o r*/s* cu
(hoi quan Phuc Kien, nha co pho Hoi, thanh dia My Son, chua Cau) -> tong 11.
Phong canh: 1 o (rung dua Bay Mau, hang back). Tam linh sau swap: My Son,
hoi quan Phuc Kien, chua Cau + thap Bang An = 4.

python -I -X utf8 art-src/swap_landmarks.py swaps_d4_quangnam quang-nam
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: let "
            "rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular crop, "
            "no straight cut edges, no postcard frame, no sky inside the shape.")

SWAP = {
    "quang-nam": [
        ("tiem-may", "thap-bang-an", "Tháp Chăm Bằng An", 34, 22,
         "https://vinpearl.com/vi/thap-bang-an-di-tich-lich-su-cham-pa-doc-dao-nghin-nam-tuoi-gan-hoi-an",
         "Ancient Cham brick tower with an OCTAGONAL body in weathered red-orange brick: a plain eight-sided "
         "shaft with no carved pilasters, a projecting arched entrance porch with a pointed brick arch on the "
         "front, and a tapering eight-faced curved pyramidal top with small shrubs growing on it; set on "
         "green lawn with a yellow-flowering bush at its foot."),
        ("quan-tre-bien", "tuong-dai-me-thu", "Tượng đài Mẹ Việt Nam Anh hùng", 30, 30,
         "https://vinwonders.com/vi/wonderpedia/news/tuong-dai-me-thu-quang-nam/",
         "Monumental pale grey stone relief: a giant sculpted head and shoulders of an elderly Vietnamese "
         "mother with hair swept back rises at the center of a long low wall of angular carved stone blocks "
         "with small cascades, the whole mass reflected in a still pool edged by a strip of yellow and red "
         "flowers."),
        ("rung-dua-bay-mau", "rung-dua-bay-mau-that", "Rừng dừa Bảy Mẫu", 24, 30,
         "https://mia.vn/cam-nang-du-lich/kham-pha-rung-dua-bay-mau-16267",
         "Dense thicket of bright green nipa water-coconut palms with feathery fronds lining a calm green "
         "channel, several small round bamboo basket boats (thung chai) (empty, no people) floating in "
         "front." + VIGNETTE),
        ("tiem-den-long", "cho-hoi-an", "Chợ Hội An", 24, 30,
         "https://vinwonders.com/vi/wonderpedia/news/cho-hoi-an-kinh-nghiem-an-choi-chi-tiet-moi-nhat-2024/",
         "Long colonial-era market hall: a mustard-yellow plastered gable front with a round vent window and "
         "two tall arched brown wooden windows, a very long sloping dark grey tiled roof stretching back, dark "
         "green canvas awnings over stalls of colorful goods along the side (no text)."),
        ("lang-rau-tra-que", "cau-cua-dai", "Cầu Cửa Đại", 16, 30,
         "https://vinpearl.com/vi/cau-cua-dai-hoi-an-niem-tu-hao-cua-nguoi-dan-xu-quang",
         "Long modern concrete river bridge: a smooth pale grey box-girder deck with thin railings arching "
         "slightly higher over the main span, resting on chunky rounded concrete piers standing in blue water, "
         "a small wooden fishing boat below."),
        ("xe-banh-mi", "cong-vien-dat-nung", "Công viên đất nung Thanh Hà", 22, 26,
         "https://vinwonders.com/vi/wonderpedia/news/lang-gom-thanh-ha-hoi-an-kinh-nghiem-tham-quan-day-du/",
         "Terracotta museum building built entirely of red-orange brick: a wide low facade of perforated "
         "lattice brickwork with small arched doorways, terracotta jars, wheels and figurines displayed in "
         "front, a short red-brick staircase between green lawns and a pink bougainvillea bush; no people."),
        ("ghe-may", "bich-hoa-tam-thanh", "Làng bích họa Tam Thanh", 24, 26,
         "https://vinwonders.com/vi/wonderpedia/news/lang-bich-hoa-tam-thanh-thien-duong-song-ao-o-quang-nam/",
         "Two-storey white fishing-village house whose whole side wall is painted with a huge colorful mural "
         "of children playing football, next to a small single-storey house with sky-blue walls, green "
         "pillars and a red-trimmed tiled roof (no text)."),
    ],
}
