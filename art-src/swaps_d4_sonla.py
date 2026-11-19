# -*- coding: utf-8 -*-
"""Dot 4: nang son-la len >= 10 dia danh that ve theo anh.

Thay 7 o chung chung (nem con, con nuoc, san phoi ca phe, bao ca phe,
dap thuy dien chung chung, doi hoa cai, song lung khung long ve chung chung)
bang 7 dia danh that co anh bao / trang du lich da soat bang mat
(ref/<id>.jpg, credits.json ghi "khong ro giay phep, chi lam anh tham khao").
Giu nguyen 4 o r*/s* cu (cau Pa Uon, cau kinh Bach Long, doi che Moc Chau,
nha tu Son La) -> tong 11.

Rang buoc da soat: toi da 2 o phong canh (Ta Xua + thung lung man Na Ka),
ca hai deu o hang back; con lai la cong trinh / khoi thac. Tam linh sau swap:
den Le Thai Tong = 1 (<= 4). Anh Co Noi da cat bo dam dong phia duoi.

python -I -X utf8 art-src/swap_landmarks.py swaps_d4_sonla son-la
"""

NOTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE "
        "against the magenta: let rocks, banks, trees or grass form the silhouette "
        "and taper off at both sides — NO rectangular crop, no straight cut edges, "
        "no postcard frame, no sky inside the shape.")

SWAP = {
    "son-la": [
        ("song-lung-khung-long", "ta-xua", "Sống lưng khủng long Tà Xùa", 26, 30,
         "https://vnexpress.net/cam-nang-du-lich-ta-xua-4656282.html",
         "Narrow grassy mountain ridge known as the dinosaur spine of Ta Xua: a winding "
         "dirt path along the knife-edge crest with steep green slopes falling away on "
         "both sides and white clouds drifting below the summit." + NOTE),
        ("dap-thuy-dien", "thuy-dien-son-la", "Thủy điện Sơn La", 30, 30,
         "https://tapchicongthuong.vn/an-tuong-voi-thuy-dien-son-la-97575.htm",
         "Massive concrete gravity dam of the Son La hydropower plant spanning a river "
         "gorge between forested mountains: stepped grey dam wall with a row of spillway "
         "chutes on the left, a long row of warm lights along the crest and the "
         "powerhouse at its foot reflected in the water (no text)."),
        ("san-ca-phe", "thac-dai-yem", "Thác Dải Yếm", 28, 28,
         "https://mia.vn/cam-nang-du-lich/thac-dai-yem-khung-canh-non-nuoc-huu-tinh-giua-cao-nguyen-moc-chau-3860",
         "Broad limestone travertine waterfall in several mossy golden-brown tiers, thin "
         "white curtains of water spilling over each rounded ledge into a calm green pool, "
         "lush trees crowding both banks." + NOTE),
        ("con-nuoc", "tuong-dai-tay-bac", "Tượng đài Tây Bắc", 24, 26,
         "https://vietnamnet.vn/net-hien-dai-cua-thanh-pho-thuoc-tinh-trong-nhom-ngheo-nhat-nuoc-2279864.html",
         "Monument plaza in Son La city: a dark bronze statue group of a leader with "
         "ethnic highland people on a stone pedestal, backed by a wide curved white stone "
         "relief wall, with a small red-roofed memorial temple on the green hill behind "
         "(no text)."),
        ("doi-hoa-cai", "thung-lung-na-ka", "Thung lũng mận Nà Ka", 26, 30,
         "https://mia.vn/cam-nang-du-lich/thung-lung-man-na-ka-xu-so-hoa-man-dep-nhu-tien-canh-3803",
         "Plum-blossom valley of Na Ka in Moc Chau: rolling hillsides covered in plum "
         "trees in full white bloom, a few dark-roofed farm huts nestled among the "
         "snowy-white canopies." + NOTE),
        ("nem-con", "nga-ba-co-noi", "Tượng đài Ngã ba Cò Nòi", 26, 24,
         "https://baovanhoa.vn/doi-song/dang-huong-tuong-nho-cac-anh-hung-liet-si-thanh-nien-xung-phong-tai-nga-ba-co-noi-248607.html",
         "War memorial of the youth volunteers at Co Noi junction: three heroic pale grey "
         "stone figures raising a flag and tools on a tall stone pedestal, flanked by a "
         "long carved stone relief wall, with pine trees on the slope behind (no text)."),
        ("bao-ca-phe", "den-le-thai-tong", "Đền thờ vua Lê Thái Tông", 22, 26,
         "https://mia.vn/cam-nang-du-lich/que-lam-ngu-che-20754",
         "Small Vietnamese temple hall honoring King Le Thai Tong: dark grey double-tiered "
         "tiled roof with gently upturned corners, dark wooden doors between red-brown "
         "columns, a stone incense urn in the paved front yard and green trees behind "
         "(no text)."),
    ],
}
