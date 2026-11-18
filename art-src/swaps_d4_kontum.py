# -*- coding: utf-8 -*-
"""Dot 4: nang kon-tum len >= 10 dia danh that ve theo anh.

Thay 7 o chung chung (com lam, ca suoi nuong, chum mang, cho phien,
tram kiem lam, cot moc chung chung, rung thong chung chung... — chon 7 o:
com-lam-kt, cau-treo-go, cho-phien-kt, thong-mang-den, thuy-dien-kt,
tram-kiem-lam, cot-moc) bang 7 thang canh that co anh bao / trang du lich
da soat bang mat (ref/<id>.jpg, credits.json ghi "khong ro giay phep,
chi lam anh tham khao"). Giu nguyen 3 o r* cu (nguc Kon Tum, nha rong
Kon Klor, nha tho go Kon Tum) -> tong 10.
Tam linh sau swap: nha tho go + toa giam muc + tuong Duc Me = 3 (<= 4).
Phong canh: thac Pa Sy + rung thong Mang Den = 2 (<= 2), deu hang back.

python -I -X utf8 art-src/swap_landmarks.py swaps_d4_kontum kon-tum
"""

SWAP = {
    "kon-tum": [
        ("cau-treo-go", "cau-treo-kon-klor", "Cầu treo Kon Klor", 24, 30,
         "https://mia.vn/cam-nang-du-lich/check-in-kon-tum-chup-anh-cung-cay-cau-treo-to-dep-nhat-dai-ngan-8011",
         "Kon Klor cable-stayed suspension bridge seen from the side: two tall bright yellow-orange steel "
         "pylons carrying fanned cables over a long red-railed deck, with a red-and-white striped concrete "
         "approach ramp at the near end (no text)."),
        ("tram-kiem-lam", "toa-giam-muc", "Tòa Giám mục Kon Tum", 26, 30,
         "https://mia.vn/cam-nang-du-lich/toa-giam-muc-kon-tum-voi-ve-dep-co-dien-day-cuon-hut-7887",
         "Long two-storey French colonial seminary with a dark brown timber upper floor on a pale masonry "
         "base: rows of wooden shuttered windows, a steep grey tiled roof with a small cross on the central "
         "gable, and a wide double staircase curving up to the first-floor entrance."),
        ("cot-moc", "cot-moc-dong-duong", "Cột mốc ngã ba Đông Dương", 26, 18,
         "https://vtcnews.vn/nga-ba-dac-biet-nhat-viet-nam-noi-ngam-duoc-toan-canh-3-nuoc-dong-duong-mot-luc-ar618552.html",
         "Indochina tri-border marker on a hilltop: a tapering triangular prism of polished grey-white "
         "granite with a round national emblem near the top of each face, standing on a low round paved "
         "platform with grey stone steps (no text)."),
        ("thuy-dien-kt", "tuong-dai-dak-to", "Tượng đài chiến thắng Đắk Tô - Tân Cảnh", 34, 24,
         "https://mia.vn/cam-nang-du-lich/khu-di-tich-chien-thang-dak-to-noi-ghi-dau-chien-cong-oanh-liet-hao-hung-7682",
         "Victory monument of Dak To - Tan Canh: a tall white concrete tower of stacked vertical fins on a "
         "red brick pedestal, with a white sculpted group of soldiers and a raised flag at its foot (no text)."),
        ("cho-phien-kt", "thac-pa-sy", "Thác Pa Sỹ", 36, 26,
         "https://mia.vn/cam-nang-du-lich/chiem-nguong-thac-pa-sy-voi-canh-sac-me-hoac-long-nguoi-7892",
         "Pa Sy waterfall in Mang Den: a single white curtain of water dropping from a dark rock lip into a "
         "round green pool, framed by dense tropical forest on both sides. Draw it as a free-standing "
         "vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: let rocks, banks, trees or grass "
         "form the silhouette and taper off at both sides — NO rectangular crop, no straight cut edges, no "
         "postcard frame, no sky inside the shape."),
        ("thong-mang-den", "rung-thong-mang-den", "Rừng thông Măng Đen", 34, 30,
         "https://mia.vn/cam-nang-du-lich/kdl-sinh-thai-mang-den-diem-den-nen-tho-giua-long-dai-ngan-7780",
         "Mang Den pine forest: tall slender dark-green pines with bare reddish trunks lining a curving "
         "ochre dirt road that disappears between the trees. Draw it as a free-standing vignette with an "
         "IRREGULAR ORGANIC OUTLINE against the magenta: let rocks, banks, trees or grass form the "
         "silhouette and taper off at both sides — NO rectangular crop, no straight cut edges, no postcard "
         "frame, no sky inside the shape."),
        ("com-lam-kt", "tuong-duc-me-mang-den", "Tượng Đức Mẹ Măng Đen", 22, 14,
         "https://mia.vn/cam-nang-du-lich/ghe-tham-trung-tam-hanh-huong-duc-me-mang-den-noi-tieng-kon-tum-7888",
         "Statue of Our Lady of Mang Den on a grey stone pedestal: Virgin Mary in a pale rose robe and "
         "white-blue veil with truncated hands, a rosary and fresh flowers arranged at her feet."),
    ],
}
