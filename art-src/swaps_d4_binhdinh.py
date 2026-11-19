# -*- coding: utf-8 -*-
"""Dot 4: nang binh-dinh len >= 10 dia danh that ve theo anh.

Thay 7 o chung chung (cau vuot dam, cay gao, lang non ngua, vuon dua Tam Quan,
cang Quy Nhon, lo ruou Bau Da, cau tre) bang 7 dia danh that co anh mia.vn da
soat bang mat (ref/<id>.jpg co san, credits.json ghi "khong ro giay phep, chi
lam anh tham khao"). Giu nguyen 4 o r*/s* cu (thap Duong Long, thap Banh It,
bao tang Quang Trung, thap Doi) -> tong 11.
Phong canh dung 1 o, hang back: Eo Gio.
Tam linh sau swap: 3 thap Cham + nha tho chinh toa Quy Nhon = 4 (<= 4);
mo Han Mac Tu la mo / dai tuong niem, khong tinh la noi tho tu.
Bo: thanh Hoang De (chi co anh flycam mo), Trung tam kham pha khoa hoc
(chi co anh ben trong).

python -I -X utf8 art-src/swap_landmarks.py swaps_d4_binhdinh binh-dinh
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: "
            "let rocks, banks, trees or grass form the silhouette and taper off at both sides — NO "
            "rectangular crop, no straight cut edges, no postcard frame, no sky inside the shape.")

SWAP = {
    "binh-dinh": [
        ("cau-vuot-dam", "cau-thi-nai", "Cầu Thị Nại", 18, 30,
         "https://mia.vn/cam-nang-du-lich/cau-thi-nai-quy-nhon-13811",
         "Thi Nai sea-crossing bridge: a very long, low, flat grey concrete road deck running diagonally "
         "across calm blue lagoon water on many slim paired pillars, a row of tall lamp posts along both "
         "edges, a small rocky shore at the near end and hazy mountains far behind (no text)."),
        ("cay-gao", "hai-dang-cu-lao-xanh", "Hải đăng Cù Lao Xanh", 40, 18,
         "https://mia.vn/cam-nang-du-lich/hai-dang-cu-lao-xanh-20254",
         "Cu Lao Xanh lighthouse: a slender white cylindrical stone tower with one broad black band around "
         "its middle, a small round lantern room with black railing on top and a few small windows, rising "
         "from big rounded granite boulders and green scrub on the island hilltop (no text)."),
        ("lang-non-ngua", "nha-tho-chinh-toa", "Nhà thờ chính tòa Quy Nhơn", 42, 22,
         "https://mia.vn/cam-nang-du-lich/nha-tho-chinh-toa-quy-nhon-19073",
         "Quy Nhon cathedral: a long two-storey nave painted pale blue-white with rows of tall arched "
         "windows and an orange tiled gable roof, joined at the front by one very tall slim square bell "
         "tower with a clock face, small arched openings and a sharp orange-red needle spire on top; a few "
         "palm trees in front (no text)."),
        ("vuon-dua-tam-quan", "eo-gio", "Eo Gió", 26, 30,
         "https://mia.vn/cam-nang-du-lich/hanh-trinh-chinh-phuc-eo-gio-quy-nhon-hung-vi-hoang-so-giua-dat-troi-mien-trung-11755",
         "Eo Gio cove on the Phuong Mai peninsula: a pale concrete walkway with a white railing hugging a "
         "steep green cliff, tumbled brown granite boulders below meeting clear turquoise sea with white "
         "foam, a rocky headland jutting out on the far side." + VIGNETTE),
        ("cang-quy-nhon", "tuong-dai-cha-con-bac-ho", "Tượng đài Nguyễn Sinh Sắc - Nguyễn Tất Thành", 34, 30,
         "https://mia.vn/cam-nang-du-lich/quang-truong-nguyen-tat-thanh-quy-nhon-16776",
         "Monument on Nguyen Tat Thanh square: two tall dark bronze standing figures side by side (an older "
         "man in a long robe and a young man) on a low square red-granite pedestal, in front of a wide low "
         "grey stone relief wall shaped like rolling waves, on a reddish polished stone plaza (no text)."),
        ("lo-ruou-bau-da", "chung-vien-lang-song", "Tiểu chủng viện Làng Sông", 22, 30,
         "https://mia.vn/cam-nang-du-lich/tieu-chung-vien-lang-song-binh-dinh-14265",
         "Lang Song minor seminary: a long two-storey French colonial building painted cream-yellow with "
         "continuous arched verandas on both floors, white balustrades, dark green shutters and a low "
         "brown-red tiled hip roof, tall old trees and a green lawn in front (no text)."),
        ("cau-tre", "mo-han-mac-tu", "Mộ Hàn Mặc Tử", 24, 22,
         "https://mia.vn/cam-nang-du-lich/len-doi-thi-nhan-tham-mo-han-mac-tu-vi-thi-si-tai-hoa-yeu-menh-11790",
         "Poet Han Mac Tu's tomb on Thi Nhan hill: a grey granite stepped memorial with a tall square pillar "
         "holding a dark plaque, topped by a small white marble statue of the Virgin Mary, low wide stone "
         "steps all around on green grass, two dark green lamp posts with white globe lamps at the sides "
         "(no text)."),
    ],
}
