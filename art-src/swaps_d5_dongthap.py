# -*- coding: utf-8 -*-
"""Dot 5: nang dong-thap len >= 10 dia danh that ve theo anh.

Thay 3 o chung chung hang back (lang hoa ve chung, thap ngam chim chung,
dam sen chung) bang 3 dia danh that co anh mia.vn da soat bang mat
(ref/<id>.jpg co san, credits.json ghi "khong ro giay phep, chi lam anh tham
khao"). Giu nguyen 9 o r* cu -> tong 12.
Phong canh: lang hoa Tan Quy Dong + dong sen Thap Muoi = 2 (deu hang back).
Tam linh khong doi: chua Phuoc Hung, Kien An Cung, den Thien Ho Duong,
khu mo cu Nguyen Sinh Sac = 4.

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_dongthap dong-thap
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: let "
            "rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular crop, "
            "no straight cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside the shape.")

SWAP = {
    "dong-thap": [
        ("lang-hoa-sa-dec", "lang-hoa-tan-quy-dong", "Làng hoa Sa Đéc", 38, 30,
         "https://mia.vn/cam-nang-du-lich/lang-hoa-sa-dec-dong-thap-13373",
         "Sa Dec flower village garden: a tall red steel lattice lookout tower with two round railed platforms "
         "and a slim spire stands behind long rows of potted flowers raised on low grey wooden-and-concrete racks "
         "above the ground (flowers that never touch the soil), rows of yellow, orange, red and pink blooms and "
         "green shrubs, a narrow concrete path between them and a small red arched flower gate at the back "
         "(no text)." + VIGNETTE),
        ("thap-quan-sat-chim", "cong-tram-chim", "Cổng Vườn quốc gia Tràm Chim", 30, 30,
         "https://mia.vn/cam-nang-du-lich/vuon-quoc-gia-tram-chim-dong-thap-muoi-thu-nho-mua-nuoc-noi-12162",
         "Entrance gate of Tram Chim National Park: two thick rough brown tree-trunk posts carrying a deep "
         "shaggy grey-brown palm-thatch roof, a curved varnished wooden signboard hanging under it (no text), "
         "and behind the gate a big round thatched visitor pavilion with a conical two-tier thatch roof on "
         "wooden posts, potted plants and green shrubs around its base, as a flat side-view elevation."),
        ("dam-sen", "dong-sen-thap-muoi", "Đồng sen Tháp Mười", 24, 30,
         "https://mia.vn/cam-nang-du-lich/du-ngoan-dong-sen-thap-muoi-13812",
         "Thap Muoi lotus field: a rustic open hut with a thick shaggy straw-thatch hip roof on thin dark wooden "
         "stilts and a low wooden railing, standing at the edge of a dense lotus pond packed with big round "
         "green leaves and many pink lotus flowers and buds, a little yellow rice field strip behind." + VIGNETTE),
    ],
}
