# -*- coding: utf-8 -*-
"""Dot 4: nang khanh-hoa len >= 10 dia danh that ve theo anh.

Thay 7 o (nha nuoi yen, tram lan, phao boi, xe dien chung chung;
cho Dam / cap treo / Vien Hai duong hoc dang la ban ve bia) bang 7 dia danh
that co anh bao / trang du lich da soat bang mat (ref/<id>.jpg co san,
credits.json ghi "khong ro giay phep, chi lam anh tham khao"). Giu nguyen
4 o r1 cu (Hon Chong, thap Tram Huong, nha tho Nui, thap Ba Ponagar) -> 11.
Phong canh: chi Hon Chong (1). Tam linh: nha tho Nui, Ponagar + chua Long Son = 3.

python -I -X utf8 art-src/swap_landmarks.py swaps_d4_khanhhoa khanh-hoa
"""

SWAP = {
    "khanh-hoa": [
        ("cho-dam", "cho-dam-hoa-sen", "Chợ Đầm", 24, 30,
         "https://mia.vn/cam-nang-du-lich/goc-nhin-lai-da-tung-co-mot-cho-dam-nha-trang-tap-nap-nguoi-buon-ke-ban-616",
         "Big round market hall drawn as a flat side-view elevation: a low circular drum of pale cream and "
         "light green walls with rows of small windows, crowned by a wide shallow dome of rust-red "
         "petal-shaped concrete roof segments fanning out like an open lotus, with a white rim between "
         "petals and a small square entrance block with a white arch in front (no text)."),
        ("vien-hai-duong", "vien-hdh-that", "Viện Hải dương học Nha Trang", 32, 30,
         "https://mia.vn/cam-nang-du-lich/vien-hai-duong-hoc-nha-trang-noi-bao-ton-mau-vat-cua-hon-5000-loai-sinh-vat-bien-570",
         "Three-storey French colonial institute building painted pale peach-cream with a symmetric facade: "
         "rows of tall maroon-red louvred shutters, thin white balconies, a flat parapet roof with a small "
         "flagpole, and a grand white double staircase with balustrades curving up from a dark stone "
         "basement with arched openings; big green trees at both sides (no text)."),
        ("nha-yen", "chua-long-son", "Chùa Long Sơn", 40, 28,
         "https://mia.vn/cam-nang-du-lich/chua-long-son-nha-trang-choang-ngop-voi-ve-dep-cua-buc-tuong-phat-trang-lon-nhat-tai-viet-nam-587",
         "Vietnamese pagoda at the foot of a green wooded hill: a main hall with two-tiered curved orange-red "
         "tiled roofs, upturned dragon eaves and red columns, a small multi-tiered grey stone stupa beside "
         "it, and high on the hilltop behind a huge seated white Buddha statue on a white lotus pedestal "
         "rising above the trees (no text)."),
        ("tram-lan", "biet-thu-bao-dai", "Biệt thự Bảo Đại", 30, 30,
         "https://www.sggp.org.vn/di-tich-lau-bao-dai-mo-cua-don-khach-sau-hon-10-nam-dong-cua-post850141.html",
         "1920s French seaside villa on a rocky green headland: two storeys with white-cream stucco walls, a "
         "flat roof with a low parapet and a small square rooftop lookout, tall arched windows with pale blue "
         "shutters framed by dark red arch trims, a dark red painted plinth along the base and frangipani "
         "trees beside it (no text)."),
        ("cap-treo-bien", "tru-cap-treo-hon-tre", "Trụ cáp treo vượt biển Hòn Tre", 44, 22,
         "https://mia.vn/cam-nang-du-lich/cap-treo-vinpearl-nha-trang-13398",
         "Very tall slender steel lattice pylon of the sea-crossing cable car, painted in red and white "
         "bands like an Eiffel-tower silhouette, with a wide crossarm at the top carrying cables that slope "
         "down both sides with one small red and one small blue gondola cabin hanging, standing on a squat "
         "yellow concrete base block with a little turquoise water splash at its foot (no text)."),
        ("xe-dien", "ga-nha-trang", "Ga Nha Trang", 22, 30,
         "https://mia.vn/cam-nang-du-lich/ga-nha-trang-niem-tu-hao-cua-nguoi-dan-thanh-pho-bien-xinh-dep-2561",
         "1936 French colonial railway station: a long low cream-white building with steep terracotta red "
         "tiled hip roofs, a raised central entrance block with a stepped white gable, a row of round-arched "
         "windows over a shaded porch on square white pillars, low hedges along the front and a palm tree at "
         "one end (no text)."),
        ("phao-boi", "cong-thanh-dien-khanh", "Cổng thành cổ Diên Khánh", 24, 24,
         "https://mia.vn/cam-nang-du-lich/di-tich-thanh-co-dien-khanh-13344",
         "Old citadel gate of weathered pinkish-red brick and plaster: a thick wall block pierced by one big "
         "round-arched dark gateway, topped by a small square watchtower pavilion with a flat parapet roof "
         "and tiny arched windows, crenellated wall stubs at both sides with patches of grey moss and grass "
         "on top (no text)."),
    ],
}
