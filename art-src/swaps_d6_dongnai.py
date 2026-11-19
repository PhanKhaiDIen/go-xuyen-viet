# -*- coding: utf-8 -*-
"""Dot 6: bot o phong canh cua dong-nai (3 -> 2).

Tinh dang co 3 o phong canh (da Buu Long, da Ba Chong, thac Giang Dien),
vuot tran 2. Thay o da-ba-chong (hang back pos 8, tam r1 cu) bang Nha lau
ong Phu (biet thu Vo Ha Thanh, 1924, ven song Dong Nai, Bien Hoa) - cong
trinh that, khong phai phong canh, khong phai noi tho cung (tinh da du 4).
Anh bao SGGP da soat bang mat (ref/nha-lau-ong-phu.jpg, credits.json ghi
"khong ro giay phep, chi lam anh tham khao").

python -I -X utf8 art-src/swap_landmarks.py swaps_d6_dongnai dong-nai
"""

SWAP = {
    "dong-nai": [
        ("da-ba-chong", "nha-lau-ong-phu", "Nhà lầu ông Phủ (biệt thự Võ Hà Thanh)", 32, 30,
         "https://www.sggp.org.vn/cong-trinh-kien-truc-di-tich-van-hoa-lich-su-o-dong-nai-lam-gi-de-bao-ton-phat-huy-gia-tri-post760918.html",
         "Two-storey 1920s French colonial villa in Bien Hoa drawn as a flat side-view elevation: ochre-yellow "
         "stucco walls with a pink-red frieze band between the floors, tall arched windows with dark brown and "
         "teal louvered shutters, a low hipped red-tile roof hidden behind an ornate dark parapet with urn "
         "finials, a decorated pediment over the right bay, and a columned ground-floor porch on the right "
         "carrying a balustraded balcony above; a little green creeper on the walls, building only (no text)."),
    ],
}
