# -*- coding: utf-8 -*-
"""Dot 4: nang lao-cai len >= 10 dia danh that ve theo anh.

Thay 7 o chung chung (mo apatit, lo thao qua, vuon dau tay, lan cho phien,
cay do quyen, cap treo chung chung, ga tau chung chung) bang 7 thang canh
that co anh bao / trang du lich da soat bang mat (ref/<id>.jpg, credits.json
ghi "khong ro giay phep, chi lam anh tham khao"). Giu nguyen 3 o r*/s* cu
(chop Fansipan, Dai Phat Fansipan, dinh Hoang A Tuong) -> tong 10.
Tam linh sau swap: Dai Phat + den Thuong + nha tho da = 3 (<= 4).

python -I -X utf8 art-src/swap_landmarks.py swaps_d4_laocai lao-cai
"""

SWAP = {
    "lao-cai": [
        ("vuon-dau", "nha-tho-da-sapa", "Nhà thờ đá Sa Pa", 30, 24,
         "https://vinwonders.com/vi/wonderpedia/news/nha-tho-da-sa-pa-lao-cai/",
         "Small French colonial stone church built of rough grey rock, seen from the front: a tall narrow "
         "bell tower with a cross on top rising above the entrance, steep dark tiled roof and pointed "
         "arched windows with pale trim."),
        ("mo-apatit", "den-thuong-lao-cai", "Đền Thượng Lào Cai", 22, 28,
         "https://dulichvietnam.com.vn/den-thuong-lao-cai.html",
         "Low Vietnamese temple hall with a dark double-tiered tiled roof with upturned corners, red wooden "
         "doors and columns, two square grey stone pillars flanking the front and a dark bronze incense urn "
         "on a pedestal in the paved courtyard."),
        ("cho-bac-ha", "cho-phien-bac-ha", "Chợ phiên Bắc Hà", 20, 30,
         "https://mia.vn/cam-nang-du-lich/doc-dao-cho-phien-bac-ha-phien-cho-lon-nhat-con-mang-net-don-so-mien-son-cuoc-485",
         "Open-air highland market scene on dusty ochre ground: low wooden stalls and tables with baskets, "
         "jugs and plastic buckets of produce, crowded with Flower Hmong women in bright pink-and-green "
         "embroidered skirts and colorful headscarves. Draw it as a free-standing vignette with an IRREGULAR "
         "ORGANIC OUTLINE against the magenta: let rocks, banks, trees or grass form the silhouette and taper "
         "off at both sides — NO rectangular crop, no straight cut edges, no postcard frame, no sky inside "
         "the shape."),
        ("lo-thao-qua", "thac-bac-sapa", "Thác Bạc Sa Pa", 42, 24,
         "https://vinwonders.com/vi/wonderpedia/news/thac-bac-sa-pa-lao-cai/",
         "Tall white waterfall plunging in several foaming braids down a dark rock face between steep green "
         "forested slopes, with a small red-railed footbridge crossing the stream at its foot. Draw it as a "
         "free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: let rocks, banks, "
         "trees or grass form the silhouette and taper off at both sides — NO rectangular crop, no straight "
         "cut edges, no postcard frame, no sky inside the shape."),
        ("do-quyen", "ban-cat-cat", "Bản Cát Cát", 28, 30,
         "https://vinwonders.com/vi/wonderpedia/news/ban-cat-cat-sa-pa-lao-cai/",
         "Cat Cat village scene: a wide rocky stream with a low waterfall, big wooden water wheels turning "
         "beside it, bamboo railings lined with red flowers and dark wooden stilt houses climbing the lush "
         "green hillside behind. Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE "
         "against the magenta: let rocks, banks, trees or grass form the silhouette and taper off at both "
         "sides — NO rectangular crop, no straight cut edges, no postcard frame, no sky inside the shape."),
        ("cap-treo", "ga-cap-treo-fansipan", "Ga cáp treo Fansipan", 34, 28,
         "https://sunparadiseland.com/SunParadiseLandSaPa/tin-tuc/he-thong-nha-ga-cap-treo-fansipan-can-biet-khi-du-lich-sapa-6794",
         "Grand French colonial style cable-car station in warm yellow ochre with grey stone trim: ornate "
         "multi-storey facade with rows of arched windows and a tall corner tower topped by a pointed grey "
         "dome (no text)."),
        ("ga-nui", "cua-khau-lao-cai", "Cửa khẩu quốc tế Lào Cai", 26, 28,
         "https://vnexpress.net/cua-khau-quoc-te-lao-cai-ha-khau-hoat-dong-tro-lai-4791646.html",
         "Monumental grey stone border gate: two massive square carved pillars carrying a wide stepped "
         "pediment with a round national emblem at its center, and a long white control building with rows "
         "of windows visible behind (no text)."),
    ],
}
