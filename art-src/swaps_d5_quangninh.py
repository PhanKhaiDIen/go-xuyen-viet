# -*- coding: utf-8 -*-
"""Dot 5: nang quang-ninh len >= 10 dia danh that ve theo anh.

Thay 5 o chung chung (hai dang dao, trai ngoc trai, tau ngu dem, cang tau
du lich, o bai bien) bang 5 dia danh that co anh bao / trang du lich da soat
bang mat (ref/<id>.jpg, credits.json ghi "khong ro giay phep, chi lam anh
tham khao"). Giu nguyen 7 o r*/s* cu (vuon thap Yen Tu, Sun Wheel, cau Bai
Chay, Bao tang Quang Ninh, Hon Ga Choi, chua Dong Yen Tu, lang chai Cua Van)
-> tong 12.
Phong canh 2 o (giu nguyen): Hon Ga Choi, lang chai Cua Van.
Tam linh 4 o: vuon thap Yen Tu, chua Dong Yen Tu, chua Ba Vang, nha tho Tra Co.
Bo: nha tho Nui Ha Long (khong tim thay bai / anh), cap treo Nu Hoang (cot
cap cao + cabin, na na Sun Wheel cung khu), cau Bach Dang (cau day vang, da
co Bai Chay), cot moc 1378 (anh chi la mot cot nho giua bien), hang Sung Sot
(da du 2 o phong canh).

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_quangninh quang-ninh
"""

SWAP = {
    "quang-ninh": [
        ("hai-dang", "cot-dong-ho", "Cột đồng hồ Quảng Ninh", 40, 16,
         "https://sunparadiseland.com/SunParadiseLandQuangNinh/tin-tuc/cot-dong-ho-quang-ninh-bieu-tuong-dac-biet-cua-ha-long-21346",
         "Ha Long city clock tower: a tall slender square obelisk clad in olive-green tinted glass panels with a "
         "thin dark grid, rising out of a stepped cluster of mirror-gold glass cubes of different heights around "
         "its base, small black digital clock panels and a red flag panel with a yellow star on the cubes (no "
         "text), standing in a shallow fountain pool with small water jets."),
        ("trai-ngoc", "chua-ba-vang", "Chùa Ba Vàng", 30, 30,
         "https://mia.vn/cam-nang-du-lich/chua-ba-vang-diem-du-lich-tam-linh-hang-dau-tai-quang-ninh-3491",
         "Ba Vang pagoda main hall seen straight from the front: a huge two-storey hall with mustard-yellow walls "
         "and dark red-brown wooden columns, two tiers of wide red-orange tiled roofs with deep eaves, curling "
         "dark bronze dragon ornaments along the ridges and sharply upturned corners, a row of small dark "
         "lattice windows on the upper floor, red lanterns under the eaves, a broad grey stone staircase with "
         "white balustrades rising to the central doors, a green frangipani tree at one side."),
        ("tau-ngu-dem", "nha-tho-tra-co", "Nhà thờ Trà Cổ", 44, 26,
         "https://mia.vn/cam-nang-du-lich/nha-tho-tra-co-ha-long-16059",
         "Tra Co Gothic stone church in Mong Cai: weathered dark grey-black stone facade with one very tall "
         "central bell tower ending in a sharp pointed spire, dense rows of small pinnacles along the roof "
         "edges and buttresses, tall pointed-arch tracery windows with a rose window in the tower, a large "
         "pointed-arch main door painted red with a white cross, smaller pointed side doors, a few white saint "
         "statues on pedestals at the base."),
        ("cang-tau", "cung-ca-heo", "Cung Quy hoạch - Hội chợ - Triển lãm (Cung Cá Heo)", 20, 30,
         "https://nguoiquansat.vn/cong-trinh-ca-heo-chau-ngoc-hon-1-000-ty-dong-o-viet-nam-nam-ngay-ben-bo-vinh-di-san-duoc-unesco-cong-nhan-143033.html",
         "Quang Ninh exhibition palace on the bay shore, as a flat side-view elevation: a low wide pure-white "
         "building shaped like a giant flattened round seashell with fine radial ribs on its domed top, and "
         "joined to it a long smooth white curved wing that sweeps up and over like a leaping dolphin's back "
         "with a dark glass band underneath, set on a pale grey plaza with a few green palm trees."),
        ("o-bien", "tuong-dai-tho-mo", "Tượng đài Vinh quang thợ mỏ Việt Nam", 26, 20,
         "https://vinwonders.com/vi/wonderpedia/news/quang-truong-12-11-cam-pha-quang-ninh/",
         "Cam Pha coal miners monument: a pale grey granite statue group of three standing coal miners in "
         "helmets and work clothes, one raising a pickaxe on his shoulder, with a jagged stone wing shape "
         "rising behind them, on a tall rough-cut light grey granite block pedestal with a small gold laurel "
         "emblem (no text), on wide low grey stone steps."),
    ],
}
