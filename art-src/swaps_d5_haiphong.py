# -*- coding: utf-8 -*-
"""Dot 5: nang hai-phong len >= 10 dia danh that ve theo anh.

Thay 3 o chung chung (tau container, nha may xi mang cu, quan oc) bang 3 dia
danh that co anh trang du lich da soat bang mat (ref/<id>.jpg, credits.json
ghi "khong ro giay phep, chi lam anh tham khao").
Giu nguyen 9 o r*/s* cu (Nha hat Lon, Nha tho Lon, tuong dai Le Chan, cau
Binh, biet thu Bao Dai, ga Hai Phong, Casino Do Son, ben tau Cat Ba, chua Du
Hang) -> tong 12.
Phong canh 0 o (hai dang Long Chau la cong trinh, chan da ve vignette).
Tam linh 3 o: nha tho Lon, chua Du Hang, dinh Hang Kenh.
Bo: cau Tan Vu - Lach Huyen (da co cau Binh), cang / can cau (da co o can cau
+ canh xa), Cat Ba / Bach Long Vi (phong canh), cho Sat, cot co Do Son.

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_haiphong hai-phong
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: "
            "let rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular "
            "crop, no straight cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside "
            "the shape.")

SWAP = {
    "hai-phong": [
        ("tau-container", "bao-tang-hai-phong", "Bảo tàng Hải Phòng", 30, 30,
         "https://mia.vn/cam-nang-du-lich/nguoc-dong-lich-su-kham-pha-bao-tang-hai-phong-4351",
         "French-colonial museum building as a flat front elevation: two storeys of pale yellow plaster with "
         "white Corinthian-style pilasters and white mouldings, tall arched ground-floor windows and a central "
         "arched doorway with a green fanlight, rectangular upper windows with dark maroon wooden louvred "
         "shutters and small white balustraded balconies, a white balustrade parapet along the flat roofline "
         "with a small urn finial in the middle, a cream name band under the cornice (no text), a red flag on a "
         "short pole at the centre, and a low white ornamental wrought-iron fence with gates in front."),
        ("xi-mang", "hai-dang-long-chau", "Hải đăng Long Châu", 44, 22,
         "https://mia.vn/cam-nang-du-lich/hai-dang-long-chau-co-gi-19892",
         "Old French stone lighthouse on Long Chau island, side view: a tall slender round tower of grey stone "
         "blocks with a white gallery railing and a small black-and-white lantern room with a dark dome on top, "
         "rising from a square two-storey grey-white stone keeper's house with small windows and a flat roof, "
         "standing on a jagged pale-grey karst limestone ridge with a few dry green shrubs and a narrow white "
         "concrete path with short bollards." + VIGNETTE),
        ("quan-oc", "dinh-hang-kenh", "Đình Hàng Kênh", 18, 30,
         "https://vinwonders.com/vi/wonderpedia/news/dinh-hang-kenh-hai-phong/",
         "Ancient Vietnamese communal house, front elevation: one long low hall with a huge heavy hipped roof of "
         "faded orange-brown clay tiles taking up most of the height, a white plaster ridge with curling dragon "
         "and cloud ornaments and upturned corner tips, a dark brown wooden facade of many bays with round "
         "ironwood columns and lattice panels on a low stone base, a small stone incense altar and potted bonsai "
         "in front on a brick-paved yard."),
    ],
}
