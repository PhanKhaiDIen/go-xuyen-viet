# -*- coding: utf-8 -*-
"""Dot 4: nang ca-mau len >= 10 dia danh that ve theo anh.

Thay 6 o chung chung (bao than duoc, lo than duoc, gac keo ong, nha san ven
rach, vua cua, cho Ca Mau) bang 6 dia danh that co anh bao / trang du lich da
soat bang mat (ref/<id>.jpg co san, credits.json ghi "khong ro giay phep, chi
lam anh tham khao"). Giu nguyen 4 o r1 cu (cot co Mui Ca Mau, hon Da Bac, hai
dang Hon Khoai, bieu tuong mui Ca Mau) -> tong 10.
Phong canh: chi hon Da Bac (1). Tam linh sau swap: chua Monivongsa Bopharam +
den tho Lac Long Quan = 2 (<= 4).
Bo: Khu tuong niem Bac Ho (chi co anh cong tam quan, de thanh cong chua chung),
nha may Khi - Dien - Dam (chi co anh dem / mat ca, khong co anh toan canh ban
ngay), cau Ganh Hao (cau dam thuong, nua thuoc Bac Lieu cu).

python -I -X utf8 art-src/swap_landmarks.py swaps_d4_camau ca-mau
"""

SWAP = {
    "ca-mau": [
        ("than-duoc", "cot-moc-gps", "Mốc tọa độ quốc gia GPS 0001", 20, 22,
         "https://mia.vn/cam-nang-du-lich/cac-dia-diem-tham-quan-tai-ca-mau-nhat-dinh-phai-ghe-tham-9612",
         "The national coordinate marker GPS 0001 at Cape Ca Mau: a squat polished dark red-brown granite "
         "block monument with a wider flat cap slab on top and a thin grey stone band under the cap, gold "
         "lettering panels (no text), standing on a low pale grey granite platform edged with white stone "
         "steps and a few clipped green shrubs at its sides."),
        ("lo-than-duoc", "bieu-tuong-con-tom", "Biểu tượng con tôm Cà Mau", 40, 26,
         "https://nguoiquansat.vn/con-tom-ca-mau-tri-gia-22-ty-dong-173092.html",
         "Giant shrimp monument of Phan Ngoc Hien square: a big curved yellow-green tiger shrimp with "
         "striped segmented body and long antennae arching over and hugging a large blue-and-green globe, "
         "the globe held up by white stylised sculpted sea-wave curls, on a low dark grey square plinth "
         "inside a round shallow pool (no text)."),
        ("vuon-ong-u-minh", "dai-quan-sat-u-minh", "Đài quan sát rừng U Minh Hạ", 40, 18,
         "https://mia.vn/cam-nang-du-lich/kinh-nghiem-phuot-dai-quan-sat-rung-u-minh-ha-khong-nen-bo-qua-9783",
         "Forest fire-watch observation tower of U Minh Ha national park: a tall slender four-legged steel "
         "lattice tower painted turquoise blue with zigzag steel staircases climbing inside, topped by a "
         "square open lookout platform with railings and a flat turquoise roof slab, a small antenna on "
         "top, standing among low green melaleuca bushes at its foot."),
        ("nha-san-ca-mau", "den-lac-long-quan", "Đền thờ Lạc Long Quân (Đất Mũi)", 26, 30,
         "https://mia.vn/cam-nang-du-lich/kham-pha-cong-vien-van-hoa-du-lich-ca-mau-co-gi-hap-dan-9625",
         "Lac Long Quan temple at Cape Ca Mau: a wide one-storey Vietnamese temple hall with two stacked "
         "red-orange tiled curved roofs with upturned corner tips and a dragon-decorated ridge, a front "
         "row of dark red round columns forming an open veranda, set on a broad pale stone plaza with "
         "curved low steps and a small bonsai tree at one side (no text)."),
        ("cho-cua", "km-2436", "Cột mốc Km 2436 đường Hồ Chí Minh", 38, 16,
         "https://mia.vn/cam-nang-du-lich/kham-pha-cong-vien-van-hoa-du-lich-ca-mau-co-gi-hap-dan-9625",
         "Km 2436 marker at the end of the Ho Chi Minh road: a tall slim four-sided obelisk of warm "
         "orange-salmon sandstone with carved geometric relief bands, a small inscription plaque near the "
         "base (no text) and a round emblem near the pointed top, on a stepped square base at the top of "
         "a wide stone staircase flanked by low carved orange balustrades."),
        ("cho-ca-mau", "chua-monivongsa", "Chùa Monivongsa Bopharam", 34, 30,
         "https://mytour.vn/vi/blog/bai-viet/chua-monivongsa-bopharam-diem-den-doc-dao-cua-phat-giao-nam-tong.html",
         "Khmer Theravada pagoda Monivongsa Bopharam in Ca Mau city: a main hall with three stacked steep "
         "golden-yellow and blue-edged tiered roofs, red-orange gable boards and golden naga finials curling "
         "up at every roof corner, a tall thin golden spire on the ridge, ornate golden-ochre carved walls "
         "and columns, on a raised base with a low turquoise patterned fence and coconut palms beside it "
         "(no text)."),
    ],
}
