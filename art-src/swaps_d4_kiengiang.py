# -*- coding: utf-8 -*-
"""Dot 4: nang kien-giang len >= 10 dia danh that ve theo anh.

Thay 7 o chung chung (goi ca trich, cho Phu Quoc, ghe bai bien, vuon tieu,
khu nghi ven bien, trai ngoc trai, rang dua) bang 7 dia danh that co anh bao /
trang du lich da soat bang mat (ref/<id>.jpg co san, credits.json ghi "khong ro
giay phep, chi lam anh tham khao"). Giu nguyen 4 o r1 cu (ga cap treo Hon Thom,
den lang Mac Cuu, Thach Dong, Dinh Cau) -> tong 11.
Phong canh: chi Thach Dong (1 o). Tam linh sau swap: Mac Cuu, Dinh Cau, chua
Ho Quoc, dinh Nguyen Trung Truc = 4 (<= 4).
Bo: Cau Hon (anh chi co canh hoang hon / nguoc sang, dang cau mong khong ro
khi ve sprite), chua Phu Dung (vuot tran 4 tam linh), Hon Phu Tu (da co trong
canh xa), tuong dai Nguyen Trung Truc (khong tim duoc anh ro).

python -I -X utf8 art-src/swap_landmarks.py swaps_d4_kiengiang kien-giang
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: "
            "let rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular "
            "crop, no straight cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside "
            "the shape.")

SWAP = {
    "kien-giang": [
        ("vuon-tieu", "chua-ho-quoc", "Chùa Hộ Quốc (Phú Quốc)", 30, 30,
         "https://mia.vn/cam-nang-du-lich/chua-ho-quoc-thien-vien-truc-lam-ho-quoc-dai-danh-thang-dung-bo-lo-cua-phu-quoc-33",
         "Grand three-arch gate of Ho Quoc Zen monastery: ochre-yellow walls with three round-arched openings, "
         "a tall central bay crowned by a two-tier curved roof of golden-orange glazed tiles with upswept "
         "corner tips and a dharma wheel on the ridge, lower matching roofs on the side bays, painted guardian "
         "figures beside the arches, a wide white stone staircase in front flanked by clipped green cycads "
         "(no text)."),
        ("rang-dua-bien", "thap-dong-ho-sunset", "Tháp đồng hồ Sunset Town", 46, 16,
         "https://sunparadiseland.com/SunParadiseLandPhuQuoc/tin-tuc/kinh-nghiem-di-cau-hon-phu-quoc-nhat-dinh-phai-biet-21083",
         "Slender Venetian campanile-style clock tower of Sunset Town: a tall square shaft of red-orange brick "
         "with thin vertical pilaster strips, a white stone belfry with arched openings near the top, a white "
         "clock face on each side, and a steep pointed pyramid roof with a small finial, rising above a low "
         "cream Mediterranean building with terracotta roof tiles at its foot (no text)."),
        ("bungalow", "kenh-venice-grand-world", "Kênh Venice Grand World", 28, 30,
         "https://mia.vn/cam-nang-du-lich/grand-world-phu-quoc-15047",
         "Venice-style canal of Grand World Phu Quoc: rows of narrow 3-4 storey townhouses painted in bright "
         "pastel pink, yellow, turquoise and white with arched windows and small balconies lining both banks, "
         "a covered blue-and-white bridge with two little onion-domed towers spanning the calm green canal in "
         "the middle (no text)." + VIGNETTE),
        ("trai-ngoc-trai", "huyen-thoai-tre", "Huyền thoại Tre (Grand World)", 26, 30,
         "https://mia.vn/cam-nang-du-lich/grand-world-phu-quoc-15047",
         "Bamboo Legend pavilion at Grand World: a huge box-shaped building made entirely of a dense lattice of "
         "golden-tan bamboo poles, walls flaring slightly outward toward the top like an inverted trapezoid, "
         "a pointed arched doorway at one end, standing on a stone plaza beside a shallow reflecting pool "
         "(no text)."),
        ("goi-ca-trich", "dinh-nguyen-trung-truc", "Đình Nguyễn Trung Trực (Rạch Giá)", 22, 28,
         "https://mia.vn/cam-nang-du-lich/tim-ve-dinh-nguyen-trung-truc-khong-gian-van-hoa-tai-kien-giang-11679",
         "Front gate of Nguyen Trung Truc temple in Rach Gia: a pale blue-grey gatehouse with a red lacquered "
         "double door carrying round gold medallions, a small two-tier tiled roof above with dragon figures "
         "and colorful ceramic ornaments on the ridge, white balustrade walls with blue-yellow tiled panels "
         "on both sides, grey-tiled temple roofs behind (no text)."),
        ("cho-phu-quoc", "trai-giam-phu-quoc", "Nhà tù Phú Quốc (trại Cây Dừa)", 26, 22,
         "https://mia.vn/cam-nang-du-lich/nha-tu-phu-quoc-nha-lao-cay-dua-diem-den-lich-su-khong-the-bo-qua-6",
         "Phu Quoc prison historic site: a tall black steel-framed guard watchtower on four braced legs with a "
         "small railed lookout and a flat roof on top, behind a long barbed-wire fence of grey posts, a grey "
         "standing stone marker in front on a trimmed green lawn (no text)."),
        ("ghe-nam-bai-bien", "cong-tam-quan-rach-gia", "Cổng Tam Quan Rạch Giá", 22, 30,
         "https://sunparadiseland.com/SunParadiseLandPhuQuoc/tin-tuc/cong-tam-quan-rach-gia-bieu-tuong-kien-truc-tai-an-giang-21118",
         "Rach Gia's 1955 triple-arch city gate spanning a road: one big round central arch and two smaller "
         "side arches, walls painted salmon pink with darker coral-red trim bands and pilasters, each arch "
         "topped by a small stacked pavilion with two tiers of pink tiled roofs and tiny curled ridge "
         "ornaments, a red flag on a thin pole above the center (no text)."),
    ],
}
