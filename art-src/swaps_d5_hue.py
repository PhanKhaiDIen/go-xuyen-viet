# -*- coding: utf-8 -*-
"""Dot 5: nang hue len >= 10 dia danh that ve theo anh.

Thay 3 o chung chung hang back (cho Dong Ba ve chung, truong hoc do ve chung,
xuong non bai tho) bang 3 cong trinh that co anh trang du lich da soat bang
mat (ref/<id>.jpg co san, credits.json ghi "khong ro giay phep, chi lam anh
tham khao"). Giu nguyen 9 o r*/s* cu (Ngo Mon, thap Phuoc Duyen, cau Truong
Tien, lang Khai Dinh, Ky Dai, Dien Thai Hoa, lang Tu Duc, lang Minh Mang,
cau ngoi Thanh Toan) -> tong 12.
Phong canh: 0 (khong them). Tam linh: thap Phuoc Duyen + 3 lang vua = 4 (da
cham tran) nen chi chon cong trinh doi thuong.
Bo ga Hue: cung tuong do kieu Phap 2 tang nhu truong Quoc Hoc -> na na nhau.

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_hue hue
"""

SWAP = {
    "hue": [
        ("cho-dong-ba", "cho-dong-ba-that", "Chợ Đông Ba", 22, 30,
         "https://mia.vn/cam-nang-du-lich/kham-pha-cho-dong-ba-khu-cho-phon-hoa-bac-nhat-xu-kinh-ky-2251",
         "Dong Ba market front: a long low pale grey concrete hall with a shallow zigzag folded roof, a "
         "wide salmon-tiled sign band above the entrance with a red trim line, a blue "
         "badge emblem at the roof peak with a tall flag pole and two small red flags, and a row of blue, "
         "white and striped canvas awnings over the stalls along the ground floor (no text)."),
        ("truong-quoc-hoc", "quoc-hoc", "Trường Quốc Học Huế", 22, 32,
         "https://mia.vn/cam-nang-du-lich/truong-quoc-hoc-hue-chiem-nguong-ve-dep-dam-chat-troi-au-tai-co-do-2448",
         "Quoc Hoc high school main building: a long symmetrical two-storey French colonial block painted "
         "deep crimson red with crisp white pilasters, cornices and window trims, tall arched shuttered "
         "windows, a low brown hipped tiled roof with a small white decorative central pediment, and a "
         "gilded bronze standing statue on a dark plinth in the front courtyard with two red flags (no text)."),
        ("xuong-non", "cung-an-dinh", "Cung An Định", 24, 30,
         "https://mia.vn/cam-nang-du-lich/kham-pha-cung-an-dinh-hue-cong-trinh-mang-theo-ve-dep-cua-thoi-gian-7959",
         "An Dinh Palace: a weathered two-storey European-style villa with ochre-yellow stucco walls "
         "streaked with grey age stains, dark brown hipped tiled roof with small upturned ridge ends, "
         "arched brown wooden shutters, white stone balustrades and a side balcony with a curving outdoor "
         "staircase, and a tiered white stone fountain in front among low pink-flowering garden beds."),
    ],
}
