# -*- coding: utf-8 -*-
"""Dot 5: nang bac-giang len 11 dia danh that ve theo anh.

Thay 2 o chung chung hang back (nha co gach Tho Ha - trung chu de voi dinh,
cong, lo, chum Tho Ha; xuong banh da chung chung) bang 2 cong trinh co hinh
dang rieng, anh bao da soat bang mat (ref/<id>.jpg co san, credits.json ghi
"khong ro giay phep, chi lam anh tham khao"). Giu nguyen 9 o r*/s* cu -> 11.
Phong canh van 2 (dong Cao, ho Cam Son) nen bo suoi Mo; tam linh da du
(Vinh Nghiem, Bo Da, Tay Yen Tu, dinh Tho Ha, lang Dinh Huong) nen khong them
chua / den nao.

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_bacgiang bac-giang
"""

SWAP = {
    "bac-giang": [
        ("nha-co-tho-ha", "tuong-hoang-hoa-tham", "Tượng đài Hoàng Hoa Thám", 40, 28,
         "https://baophapluat.vn/theo-dau-chan-cu-de-tham-tai-bac-ninh.html",
         "Bronze statue of a standing Vietnamese rebel leader in a wrapped turban and long knee-length tunic, "
         "right fist at his chest and left hand on his hip, on a tall plain dark grey-black polished granite "
         "pedestal block, flanked by low grey granite wing walls with short stone staircases on both sides and "
         "a wide stepped granite base in front; statue and pedestal only, no flags (no text)."),
        ("banh-da-ke", "dam-ha-bac", "Nhà máy Đạm Hà Bắc", 44, 30,
         "https://tapchicongthuong.vn/dam-ha-bac--dong-bo-giai-phap--nang-cao-hieu-qua-su-dung-nang-luong-548581.htm",
         "Fertilizer chemical plant: a cluster of four very tall slender silver-white steel process columns of "
         "different heights ringed with yellow railed service platforms and ladders, thin pipes running up "
         "their sides, standing behind a low weathered yellow two-storey factory block with louvered windows "
         "and a grey steel pipe rack bridge to the side, trimmed green shrubs at the base (no text)."),
    ],
}
