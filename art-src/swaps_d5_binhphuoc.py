# -*- coding: utf-8 -*-
"""Dot 5: nang binh-phuoc len >= 10 dia danh that ve theo anh.

Thay 6 o chung chung (chay gia gao, ga rung, vuon dieu, rung cao su, kho lua,
rung lo o) bang 6 dia danh that co anh trang du lich mia.vn da soat bang mat
(ref/<id>.jpg co san, credits.json ghi "khong ro giay phep, chi lam anh tham
khao"). Giu nguyen 5 o r* cu (cap treo Ba Ra, cong KDL Ba Ra, tuong dai chien
thang, benh vien Loc Ninh, Duc Me Thac Mo) -> tong 11.
Phong canh dung 2 o, deu hang back: trang co Bu Lach + ho thuy dien Thac Mo.
Tam linh sau swap: Phat Quoc Van Thanh (+ Duc Me Thac Mo cu) = 2 (<= 4).

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_binhphuoc binh-phuoc
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: let "
            "rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular crop, "
            "no straight cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside the "
            "shape.")

SWAP = {
    "binh-phuoc": [
        ("chay-gao-bom-bo", "cong-soc-bom-bo", "Cổng Sóc Bom Bo", 24, 28,
         "https://mia.vn/cam-nang-du-lich/review-soc-bom-bo-dia-danh-luu-giu-tieng-chay-gia-gao-cua-dong-bao-xua-7239",
         "Gate of Soc Bom Bo village: a tall brick-red concrete gate shaped like a S'tieng communal-house roof, "
         "a steep A-frame peak with crossed horn finials, long sloping red beams reaching down to the ground on "
         "both sides like a giant tent, a white-and-red arch over the road, slim red pillars and a yellow oval "
         "sign board at the top (no text), small clipped green shrubs at its feet."),
        ("ga-rung", "can-cu-ta-thiet", "Căn cứ Bộ Chỉ huy Miền Tà Thiết", 18, 30,
         "https://mia.vn/cam-nang-du-lich/di-tich-lich-su-khu-can-cu-ta-thiet-dau-an-cua-mot-thoi-oanh-hung-7127",
         "Restored jungle headquarters hut of the Ta Thiet base: a long low open-sided house on short dark "
         "wooden stilts under a huge shaggy grey-brown thatched hip roof with deep eaves, dark timber posts, "
         "a cross-braced wooden railing around a raised plank floor, a small wooden staircase at the front and "
         "a small white sign plate under the eave (no text), green grass around."),
        ("vuon-dieu", "trang-co-bu-lach-that", "Trảng cỏ Bù Lạch", 22, 30,
         "https://mia.vn/cam-nang-du-lich/trang-co-bu-lach-du-hanh-cung-buc-tranh-thuy-mac-dep-nuc-long-nguoi-7031",
         "Bu Lach grassland as a flat side-view elevation: a wide flat meadow of bright emerald-green grass, a "
         "row of small rustic stilt huts with straw roofs and one big round conical thatched pavilion at its "
         "far edge, a low line of dark green forest behind the huts." + VIGNETTE),
        ("rung-cao-su", "phat-quoc-van-thanh", "Chùa Phật Quốc Vạn Thành", 40, 30,
         "https://mia.vn/cam-nang-du-lich/kham-pha-phat-quoc-van-thanh-binh-phuoc-cao-nhat-dong-nam-a-9126",
         "Phat Quoc Van Thanh pagoda: a huge pure-white seated Buddha statue in meditation sitting on top of a "
         "wide pale cream-yellow main hall, the hall has a row of tall white round columns across its facade, "
         "dark brown doors, two tiers of upturned golden-yellow roof eaves with ornate ridge ends, a wide flight "
         "of steps in front; the Buddha is as tall as the hall itself (no text)."),
        ("kho-lua", "tuong-dai-tau-o", "Di tích chốt chặn Tàu Ô", 42, 20,
         "https://mia.vn/cam-nang-du-lich/du-lich-binh-phuoc-12837",
         "Tau O blocking-position memorial: a tall slender square pillar of polished dark grey granite with a "
         "lighter grey front panel and a small gold star near the top, crowned by a bronze-gold sculpture of "
         "soldiers charging with rifles and a flag, standing on a low wide base wrapped by a long bronze relief "
         "wall of battle figures, on a pale paved plinth (no text)."),
        ("rung-lo-o", "thuy-dien-thac-mo", "Hồ thủy điện Thác Mơ", 26, 30,
         "https://mia.vn/cam-nang-du-lich/ho-thuy-dien-thac-mo-diem-du-lich-tu-tuc-cho-nhung-kham-pha-tuyet-voi-6983",
         "Thac Mo hydropower reservoir as a flat side-view elevation: a broad deep-blue lake held by a long low "
         "pale grey concrete dam with a row of small spillway gates, steep green forested hills with patches of "
         "bare red-orange earth sloping down to the water at both ends." + VIGNETTE),
    ],
}
