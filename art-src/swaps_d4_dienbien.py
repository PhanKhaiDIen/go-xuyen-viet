# -*- coding: utf-8 -*-
"""Dot 4: nang dien-bien len >= 10 dia danh that ve theo anh.

Thay 7 o chung chung (khan pieu trung Yen Bai, xe thap dieu khien chung chung,
ruong ve tay, lan trai chung chung, hang dong, nha may xi mang, khan pieu)
bang 7 di tich / cong trinh that co anh bao / trang du lich da soat bang mat
(ref/<id>.jpg, credits.json ghi "khong ro giay phep, chi lam anh tham khao").
Giu nguyen 4 o r1 cu (bao tang DBP, cau Muong Thanh, ham Do Cat, tuong dai
Chien thang) -> tong 11. Phong canh: chi canh dong Muong Thanh (1 o, hang back).
Tam linh sau swap: thap Muong Luan + nha tuong niem nghia trang A1 = 2 (<= 4).

python -I -X utf8 art-src/swap_landmarks.py swaps_d4_dienbien dien-bien
"""

SWAP = {
    "dien-bien": [
        ("khan-pieu", "nghia-trang-a1", "Nghĩa trang liệt sĩ A1", 24, 26,
         "https://dulichmocchau.org/tim-ve-nghia-trang-liet-si-a1-dien-bien-phu-n.html",
         "Memorial house of the A1 martyrs' cemetery in Dien Bien Phu: a steep "
         "A-shaped pyramid building of warm beige stone slats with a dark doorway "
         "at its base and a gold star at the top, flanked by two small golden "
         "kneeling statues and low green hedges (no text)."),
        ("ruong-muong-thanh", "canh-dong-mt", "Cánh đồng Mường Thanh", 18, 30,
         "https://happyvietnam.vnanet.vn/dien-bien-mua-vang-tren-canh-dong-muong-thanh/38277.html",
         "Vast flat golden ripe-rice plain of the Muong Thanh valley with a small "
         "straight road crossing it and low blue-green mountains on the horizon. "
         "Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE "
         "against the magenta: let rocks, banks, trees or grass form the "
         "silhouette and taper off at both sides — NO rectangular crop, no "
         "straight cut edges, no postcard frame, no sky inside the shape."),
        ("lan-trai", "muong-phang", "Sở chỉ huy Mường Phăng", 22, 28,
         "https://mia.vn/cam-nang-du-lich/muong-phang-dien-bien-21125",
         "General Giap's command hut at Muong Phang: a low rectangular hut of "
         "woven bamboo walls and a thick shaggy thatched leaf roof, standing on "
         "bare earth under tall dark forest trees, with a simple wooden bench in "
         "front."),
        ("doi-xe-tang", "doi-a1", "Đồi A1", 24, 30,
         "https://dienbientour.com/di-tich-doi-a1/",
         "Wrecked French Chaffee tank relic on A1 hill, Dien Bien Phu: a rusty "
         "olive-drab tank with its gun barrel forward, displayed on a low stone "
         "plinth under a modern flat glass canopy held by slim steel columns, "
         "grass and shrubs around it."),
        ("hang-dong", "thap-muong-luan", "Tháp Mường Luân", 40, 20,
         "https://redsvn.net/chum-anh-bon-ngon-thap-co-cua-nguoi-lao-o-vung-nui-tay-bac2/",
         "Ancient Lao-style brick tower of Muong Luan: a slender square grey-brown "
         "stone tower about 15 m tall on a wide square base, its shaft ringed by "
         "carved mouldings and tapering to a pointed multi-tiered spire, weathered "
         "with dark moss patches."),
        ("nha-may-xi-mang", "tuong-dai-keo-phao", "Tượng đài kéo pháo", 28, 30,
         "https://baokhanhhoa.vn/ky-niem-70-nam-chien-thang-dien-bien-phu/202405/ky-uc-ve-con-duong-keo-phao-huyen-thoai-3d10341/",
         "Monumental grey stone sculpture group on a hillside: a long diagonal "
         "relief of many soldiers straining on ropes to haul a large artillery "
         "gun up a slope, set on a wide dark stone pedestal with small red flags "
         "at its corners."),
        ("thap-dieu-khien", "dai-khong-luu", "Đài kiểm soát không lưu Điện Biên", 36, 20,
         "https://one2fly.net.vn/one2-news/khanh-thanh-dai-kiem-soat-khong-luu-thiet-ke-hoa-ban-cach-dieu-doc-dao-301412.html",
         "New air traffic control tower of Dien Bien airport shaped like a "
         "stylized five-petal ban flower: a white concrete shaft flaring into "
         "petal-like fins around a dark glass control cab near the top, with a "
         "slim red-and-white striped mast above (no text)."),
    ],
}
