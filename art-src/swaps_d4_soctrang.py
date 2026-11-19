# -*- coding: utf-8 -*-
"""Dot 4: nang soc-trang len >= 10 dia danh that ve theo anh.

Thay 6 o chung chung (nha nguoi Khmer, cong phum soc, nha pho nguoi Hoa,
cang ca cua bien, tha den nuoc, gao ST25) bang 6 dia danh that co anh trang
du lich da soat bang mat (ref/<id>.jpg co san, credits.json ghi "khong ro giay
phep, chi lam anh tham khao"). Giu nguyen 4 o r1 cu (chua Chen Kieu, tuong
Phat nam Som Rong, chua Dat Set, chua Doi) -> tong 10.
Phong canh: ho Nuoc Ngot (hang back) + rung ban Cu Lao Dung cu = 2.
Tam linh: 4 chua cu, khong them (bao tang Khmer la bao tang, khu can cu la di
tich lich su).
Bo: vuon co Tan Long (anh chi co chim, khong thay thap quan sat), dien gio
Vinh Chau (trung Bac Lieu), nha thap My Tu (noi tho Phat), cang Tran De / cho
Soc Trang / cau Dai Ngai (khong co anh toan canh dung).

python -I -X utf8 art-src/swap_landmarks.py swaps_d4_soctrang soc-trang
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: let "
            "rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular crop, "
            "no straight cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside the "
            "shape.")

SWAP = {
    "soc-trang": [
        ("nha-khmer", "bao-tang-khmer", "Bảo tàng Văn hóa Khmer Sóc Trăng", 34, 30,
         "https://mia.vn/cam-nang-du-lich/kham-pha-bao-tang-khmer-soc-trang-cung-net-dep-van-hoa-dac-sac-10813",
         "Single-storey museum hall with mustard-yellow plastered walls, three tall dark red shuttered windows "
         "with pointed pink frames and a central dark doorway up white steps; above it a steep stacked Khmer "
         "roof of orange-red tiles in three tiers with white serpent-finial eaves, a carved white pediment "
         "and one slim grey multi-tiered spire on top (no text)."),
        ("cong-phum-soc", "can-cu-tinh-uy", "Khu căn cứ Tỉnh ủy Sóc Trăng", 26, 30,
         "https://mia.vn/cam-nang-du-lich/khu-can-cu-tinh-uy-soc-trang-chung-nhan-cho-lich-su-cach-mang-hao-hung-10796",
         "Wide memorial hall of the revolutionary base: cream-yellow walls behind a front gallery of slim dark "
         "brown columns, a broad two-tier orange-red tiled roof with gently upturned corners and a small "
         "gabled porch roof at the center, white balustrade along the base and low grey steps in front, "
         "seen as a flat side-view elevation (no text)."),
        ("nha-pho-hoa", "nha-co-ho-lai", "Nhà cổ trăm tuổi họ Lai (Vĩnh Châu)", 22, 30,
         "https://mytour.vn/en/blog/du-lich/journey-to-the-past-visiting-a-100-year-old-5-room-wooden-house-in-soc-trang-mytour.html",
         "Long low century-old five-bay Chinese-Vietnamese wooden house: one wide sloping roof of mossy dark "
         "brown yin-yang clay tiles, a shaded front veranda on thick round white columns, dark wooden doors "
         "and red lanterns inside, and a low white pierced balustrade wall along a reddish brick yard (no text)."),
        ("cang-ca", "ho-nuoc-ngot", "Hồ Nước Ngọt", 24, 30,
         "https://mia.vn/cam-nang-du-lich/ho-nuoc-ngot-soc-trang-khong-gian-xanh-giua-trung-tam-thanh-pho-10724",
         "City lake park: calm dark green water edged by a low white-and-yellow stone embankment with "
         "light-blue railings, a light-blue steel arched footbridge crossing the water, two small red "
         "multi-tiered Khmer-style pavilion shelters on the lawn and big leafy shade trees around." + VIGNETTE),
        ("den-nuoc", "cho-noi-nga-nam", "Chợ nổi Ngã Năm", 18, 30,
         "https://mia.vn/cam-nang-du-lich/kham-pha-cho-noi-nga-nam-va-khong-khi-nhon-nhip-sang-tinh-mo-10862",
         "Floating market on a brown river: a cluster of long wooden boats and small sampans with blue, green "
         "and white canopies, piled with green fruit, vegetables and produce, floating water hyacinth clumps, "
         "and a row of tin-roofed riverside stilt houses behind; boats and goods only, no people." + VIGNETTE),
        ("bao-gao-st25", "bao-tang-tinh", "Bảo tàng tỉnh Sóc Trăng", 24, 30,
         "https://mia.vn/cam-nang-du-lich/tham-quan-bao-tang-tinh-soc-trang-tim-hieu-them-ve-xu-chua-vang-10819",
         "Two-storey provincial museum in pale salmon-pink and cream: a flat orange-red tiled hip roof with "
         "wide eaves, a rounded cylindrical corner pavilion beside the entrance, tall white square columns "
         "and grey-white grilled windows, a broad flight of white steps in front with small clipped trees "
         "(no text)."),
    ],
}
