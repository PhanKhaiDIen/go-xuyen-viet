# -*- coding: utf-8 -*-
"""Dot 5: nang long-an len >= 10 dia danh that ve theo anh.

Thay 7 o chung chung (nha co cot go chung, kho lua, trai vit, cong thuy loi,
may cay tay, xe tai lua, cang Long An ve chung) bang 7 dia danh that co anh
bao / trang du lich da soat bang mat (ref/<id>.jpg, credits.json ghi "khong ro
giay phep, chi lam anh tham khao"). Giu nguyen 5 o r*/s* cu (cong chua Giac
Nguyen, tuong dai Vam Nhut Tao, chua Ton Thanh, dai hoc Tan Tao, lang noi
Tan Lap) -> tong 12.
Phong canh 2 o: lang noi Tan Lap (cu) + Lang Sen (hang back).
Tam linh 2 o: cong chua Giac Nguyen + chua Ton Thanh (<= 4).
Bo: tuong dai nghia si Can Giuoc (na na tuong dai Vam Nhut Tao), nha Tong
Than (anh 2 tang khong khop bai noi 1 tang), thap co Binh Ta (khong con
thap, chi la go dat), Bao tang Long An / nha tho Tan An (khong tim duoc anh).

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_longan long-an
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: "
            "let rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular "
            "crop, no straight cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside "
            "the shape.")

SWAP = {
    "long-an": [
        ("nha-cot-go", "nha-tram-cot", "Nhà trăm cột Cần Đước", 22, 30,
         "https://mia.vn/cam-nang-du-lich/di-tich-nha-tram-cot-long-an-14126",
         "Long low 19th-century wooden house on a whitewashed plinth: one huge hipped roof of dark brown "
         "fish-scale tiles with flared corners, a deep front veranda on many slim dark wooden columns, a row "
         "of teal-green wooden shutter doors and panels with ochre-yellow plaster end walls, terracotta flower "
         "pots lined along the pale paved yard (no text)."),
        ("may-cay-tay", "phao-dai-rach-cat", "Pháo đài Rạch Cát", 18, 28,
         "https://mia.vn/cam-nang-du-lich/phao-dai-rach-cat-20658",
         "French coastal fort gun emplacement: a round sunken pit with thick weathered grey concrete walls, a "
         "big rusty brown naval cannon with a long barrel on a stepped circular steel mount in the middle, "
         "moss stains on the concrete and green shrubs growing over the parapet rim (no text)."),
        ("xe-tai-lua", "cho-can-duoc", "Chợ Cần Đước", 22, 30,
         "https://mia.vn/cam-nang-du-lich/du-lich-can-duoc-long-an-co-gi-20569",
         "Old district market hall: a wide pale ochre-yellow concrete facade with a low triangular gable, "
         "a grid of square ventilation blocks under the gable, a white sign board on top (no text), dark "
         "tin roofs sloping to both sides and a row of blue and grey canvas stall awnings along the front; "
         "building only."),
        ("kho-lua", "nha-co-thanh-phu-long", "Nhà cổ Thạnh Phú Long", 26, 30,
         "https://mia.vn/cam-nang-du-lich/nha-co-thanh-phu-long-18956",
         "Single-storey Franco-Vietnamese manor house: mustard-yellow plaster facade with a long arcade of "
         "round arches framed by white pilasters, a red-brown tiled hip roof with a decorated ridge, a white "
         "balustrade terrace in front and a central flight of steps with white side railings (no text)."),
        ("trai-vit", "lang-sen", "Khu bảo tồn Láng Sen", 26, 30,
         "https://mia.vn/cam-nang-du-lich/khu-bao-ton-dat-ngap-nuoc-lang-sen-15805",
         "Dong Thap Muoi wetland: a winding silver-blue channel of still water through bright yellow-green "
         "flooded grassland, round green lotus leaf patches with a few pink lotus flowers, a small wooden "
         "sampan moored at the edge and a low dark-green line of cajeput (melaleuca) trees behind, a few white "
         "storks." + VIGNETTE),
        ("cong-thuy-loi", "cau-vam-co-tay", "Cầu dây văng Vàm Cỏ Tây", 30, 30,
         "https://www.sggp.org.vn/long-an-hop-long-cau-bac-qua-song-vam-co-tay-post703945.html",
         "Cable-stayed bridge over the brown Vam Co Tay river, as a flat side-view elevation: two tall slender "
         "pale jade-green pylons shaped like closed lotus buds with gold trim, fans of bright red stay cables "
         "spreading down to a straight pale concrete deck with white railings, short approach spans on low "
         "piers and leafy river banks at both ends." + VIGNETTE),
        ("cang-long-an", "cot-co-cang-long-an", "Cột cờ Cảng quốc tế Long An", 46, 22,
         "https://nguoiquansat.vn/khong-phai-lung-cu-day-moi-chinh-la-cot-co-cao-nhat-viet-nam-252224.html",
         "Record 63 m steel flagpole of Long An International Port: a very tall slim white tapering steel "
         "pole flying a big red flag with a yellow star at the top, standing on a round white-railed plaza "
         "with a raised green-and-yellow relief map of Vietnam and a small fountain at its foot, a low white "
         "curved wall with red lettering behind (no text)."),
    ],
}
