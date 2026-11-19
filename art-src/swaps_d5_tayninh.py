# -*- coding: utf-8 -*-
"""Dot 5: nang tay-ninh len >= 10 dia danh that ve theo anh.

Giu 9 o r*/s* cu (Toa Thanh, cong Toa Thanh, chua Ba, tuong Phat Ba, ga cap
treo, can cu TW Cuc, cua khau Moc Bai + bieu tuong, cho Long Hoa) va thay 3 o
chung chung hang back (nha nghi Ba Den, cong thuy loi, xuong bot mi) bang 3
dia danh that co anh bao / trang du lich da soat bang mat (ref/<id>.jpg co san,
credits.json ghi "khong ro giay phep, chi lam anh tham khao") -> tong 12.
Phong canh: 1 (thap dieu ap ho Dau Tieng). Tam linh: 4 o cu, khong them.

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_tayninh tay-ninh
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: "
            "let rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular "
            "crop, no straight cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside "
            "the shape.")

SWAP = {
    "tay-ninh": [
        ("cong-thuy-loi", "thap-ho-dau-tieng", "Tháp điều áp hồ Dầu Tiếng", 32, 28,
         "https://mia.vn/cam-nang-du-lich/tham-quan-ho-dau-tieng-tay-ninh-chiem-nguong-ve-dep-hoang-so-9168",
         "The pastel-pink water intake tower of Dau Tieng lake, as a flat side-view elevation: a round "
         "flared crown-shaped body widening upward, ringed with tall pointed slanted blue window panes "
         "between pink ribs, a flat pink rim with small antennas on top, a narrow pink base with a blue "
         "grilled door and a pink railing platform, standing on short piers in a patch of turquoise lake "
         "water, reached by a long thin grey concrete footbridge with metal railings from the left "
         "(no text)." + VIGNETTE),
        ("nha-nghi-ba-den", "tuong-dai-tua-hai", "Tượng đài Chiến thắng Tua Hai", 44, 28,
         "https://mia.vn/cam-nang-du-lich/di-tich-chien-thang-tua-hai-noi-ghi-lai-lich-su-cua-phong-trao-dong-khoi-8972",
         "White concrete victory monument: a tall slender white spire with a red flag on a thin pole at the "
         "top, a bronze-gold cylindrical column with carved bands in its middle, two angular white wings "
         "flaring out low on both sides above a golden dome-shaped drum, on a white pillared base with a "
         "wide pinkish-red granite staircase and low red stone terrace walls with green lawn (no text)."),
        ("xuong-bot-mi", "tuong-dai-junction-city", "Tượng đài Chiến thắng Junction City", 40, 18,
         "https://sunparadiseland.com/SunParadiseLandTayNinh/tin-tuc/tuong-dai-chien-thang-junction-city-dau-an-lich-su-giua-rung-21643",
         "Tall off-white carved stone statue group with faceted angular cubist folds: a soldier with one fist "
         "raised high stands behind a second soldier holding a rifle, rising above a pile of crushed tank "
         "tracks and wheels, all on a tall plain pale stone pedestal with a dark bronze plaque on its front "
         "(no text)."),
    ],
}
