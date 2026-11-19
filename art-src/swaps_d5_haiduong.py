# -*- coding: utf-8 -*-
"""Dot 5: nang hai-duong len >= 10 dia danh that ve theo anh.

Thay 4 o chung chung (thap nuoc, xuong banh dau xanh, tiem banh dau xanh, dao co
ve theo tri nho) bang 4 dia danh that co anh bao / trang du lich da soat bang mat
(ref/<id>.jpg, credits.json ghi "khong ro giay phep, chi lam anh tham khao").
Giu nguyen 6 o r*/s* la dia danh that (chua Con Son, den Kiep Bac, Van mieu Mao
Dien, nhiet dien Pha Lai, cau Phu Luong, ga Hai Duong) -> tong 10.
(o s1 "rung-thong" la canh doi thuong, khong tinh.)
Phong canh 2 o: rung thong Con Son (giu), dao co Chi Lang Nam (thay ban ve cu).
Tam linh 4 o: chua Con Son, den Kiep Bac, Van mieu Mao Dien, nha tho Dai Lo.
Bo: lo / bao tang gom Chu Dau (chi co anh trong xuong, khong co anh ngoai that),
Dinh Tong doc - UBND tinh (anh can canh, dong nguoi dung truoc), nha tho Hai
Duong (vuot tran 4 tam linh, da chon nha tho Dai Lo doc dao hon), den Chu Van An /
dong Kinh Chu / thap Cuu pham lien hoa (vuot tran tam linh), cau Han (thuoc Hai
Phong cu, lai na na cau Phu Luong), thap Binh Minh (khong tim thay nguon xac nhan).

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_haiduong hai-duong
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: "
            "let rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular "
            "crop, no straight cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside "
            "the shape.")

SWAP = {
    "hai-duong": [
        ("thap-nuoc", "nha-tho-dai-lo", "Nhà thờ Đại Lộ (tháp chuông nghiêng)", 44, 30,
         "https://vtcnews.vn/chiem-nguong-ve-co-kinh-cua-cap-thap-nghieng-hon-tram-tuoi-o-hai-duong-ar658443.html",
         "Dai Lo Gothic church: a pale grey-white stone facade with three pointed-arch portals (grey doors, "
         "a round rose medallion above each side door), slim pinnacles, and one tall central bell tower "
         "with louvred arched windows, a large gold star on its face and a steep dark-red spire with two small "
         "red corner spikes; on both sides, standing apart from the church, a pair of weathered dark-grey "
         "free-standing bell towers with pointed Gothic tops and crosses, each one visibly LEANING outward; "
         "a wide flight of red-brick steps in front."),
        ("xuong-banh", "tuong-dai-tieng-sam", "Tượng đài Tiếng sấm đường 5", 44, 28,
         "https://baohaiphong.vn/chiem-nguong-tuong-dai-tieng-sam-duong-5-o-kim-thanh-400823.html",
         "Route 5 Thunder war memorial carved in pale blue-grey marble: a tall tapering four-sided stone pylon "
         "with a big pierced eight-pointed star cut into its face and a gold inscription panel (no text) near "
         "the top, crowned by a statue group of three standing guerrilla fighters with rifles; around its "
         "base a wide jagged relief of wrecked steam locomotive, rail track, trucks and stylized flames, all "
         "in the same grey marble, on a low stepped stone platform."),
        ("banh-dau-xanh", "nha-thuan-an", "Nhà Pháp cổ 85 Phạm Hồng Thái", 26, 20,
         "https://news.baohaiphong.vn/print/412564.html",
         "Old French-colonial two-storey shophouse on a Hai Duong street: faded ochre-yellow plaster facade "
         "with white stucco trim, three tall round arches on each floor (ground floor closed by pale grey "
         "roll-up shutters, upper floor an open loggia with dark wooden shutters behind and a white baluster "
         "railing), fluted white pilasters, small dark-red inset panels, and a white ornamental parapet on "
         "top with a scrolled crest and a round medallion (no text); a pair of white globe street lamps on "
         "black posts at both front corners."),
        ("dao-co", "dao-co-an-duong", "Đảo cò Chi Lăng Nam", 24, 30,
         "https://mia.vn/cam-nang-du-lich/dao-co-12916",
         "An Duong egret island, as a flat side-view elevation: a low round islet densely covered with dark "
         "and bright green bushy trees rising in soft mounds, a few white egrets perched on top and flying "
         "above it, sitting in a calm pale blue-grey lake with a small white swan pedal boat on the water in "
         "front." + VIGNETTE),
    ],
}
