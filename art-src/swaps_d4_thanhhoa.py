# -*- coding: utf-8 -*-
"""Dot 4: nang thanh-hoa len >= 10 dia danh that ve theo anh.

Thay 7 o chung chung (nha may loc dau ve chung, ben song, lo nem, cang ca,
rung ven ho, hang phi lao, xe dap doi) bang 7 dia danh that co anh bao /
trang du lich da soat bang mat (ref/<id>.jpg co san, credits.json ghi "khong
ro giay phep, chi lam anh tham khao"). Giu nguyen 4 o r*/s* cu (Lam Kinh,
hon Trong Mai, cau Ham Rong, thanh nha Ho) -> tong 11.
Phong canh 2 o: hon Trong Mai (cu) + ruong bac thang Pu Luong (hang back).
Tam linh 4 o: Lam Kinh (cu) + den Ba Trieu + den Song Son + den Doc Cuoc.

python -I -X utf8 art-src/swap_landmarks.py swaps_d4_thanhhoa thanh-hoa
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: "
            "let rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular "
            "crop, no straight cut edges, no postcard frame, no sky inside the shape.")

SWAP = {
    "thanh-hoa": [
        ("loc-dau", "loc-dau-nghi-son", "Nhà máy lọc hóa dầu Nghi Sơn", 34, 30,
         "https://theinvestor.vn/vietnams-largest-refinery-avoids-suspension-with-improved-cash-flow-d5496.html",
         "Huge modern oil refinery complex seen from afar in daylight: a skyline of tall slender pale grey "
         "distillation columns and chimneys of different heights with red-white striped tips, steel pipe racks "
         "and lattice frames, a few round white storage tanks and low blue-roofed sheds in front (no text)."),
        ("ben-song-ma", "den-ba-trieu", "Đền Bà Triệu", 32, 30,
         "https://vinpearl.com/vi/den-ba-trieu-thanh-hoa-den-tho-nu-tuong-trieu-thi-trinh-gan-2000-nam-tuoi",
         "Weathered grey stone gate of Lady Trieu temple: a tall central gate tower with a big arched dark "
         "wooden double door, an upper tier with a small arched opening and two stacked curved tiled roofs "
         "with dragon ridge ornaments, square carved pillars topped with stone lotus finials, and lower side "
         "gates with arched doorways under terracotta tile roofs, green forested hill behind (no text)."),
        ("lo-nem", "den-song-son", "Đền Sòng Sơn", 30, 30,
         "https://mia.vn/cam-nang-du-lich/den-song-son-thanh-hoa-17988",
         "Wide ochre-yellow temple gate front of Song Son temple: three tall square bell-tower pavilions "
         "(one in the middle, one at each end) each with an arched opening and a small curved grey tiled "
         "roof with upturned corners, linked by a white balustrade over a row of arched doorways with red "
         "couplet pillars, orange tiled hall roofs visible behind (no text)."),
        ("cang-ca", "con-tau-tap-ket", "Tượng đài con tàu tập kết ra Bắc", 28, 30,
         "https://sunparadiseland.com/SunParadiseLandThanhHoa/tin-tuc/tuong-dai-con-tau-tap-ket-o-sam-son-dau-an-lich-su-ven-bien-thanh-hoa-17030",
         "Monument shaped like a giant pale grey stone ship bow rising from carved white stone waves, with "
         "a railing along the deck, a small bridge house at the stern, an anchor chain, a long relief of "
         "crowds carved on its hull and a small red flag with yellow star on the bow, on a curved stepped "
         "light-grey plaza with a small statue group of a family beside it (no text)."),
        ("rung-ben-en", "pu-luong", "Ruộng bậc thang Pù Luông", 30, 30,
         "https://mia.vn/cam-nang-du-lich/kham-pha-pu-luong-thanh-hoa-voi-net-dep-binh-yen-dung-di-11848",
         "Bright green curving rice terraces stepping down a valley slope, with a cluster of Thai stilt houses "
         "with steep dark-brown thatched hip roofs among clumps of trees and bamboo, a small dirt path "
         "winding between them." + VIGNETTE),
        ("hang-phi-lao", "den-doc-cuoc", "Đền Độc Cước", 30, 28,
         "https://mia.vn/cam-nang-du-lich/den-doc-cuoc-xu-thanh-17953",
         "Old weathered cream-yellow stucco temple gate of Doc Cuoc temple on Truong Le mountain: a tall "
         "central arch topped by a carved pediment with a small lotus finial, curling dragon-shaped roof "
         "ends, couplet panels on the pillars, a lower side arch to the right, dark brown tiled hall roofs "
         "behind and a leaning pandanus tree at the side (no text)."),
        ("xe-dap-doi", "lang-co-dong-son", "Làng cổ Đông Sơn", 24, 28,
         "https://baovanhoa.vn/van-hoa/ham-rong-tu-toa-do-lua-thanh-diem-den-hut-khach-xu-thanh-231576.html",
         "Ancient weathered alley gate of Dong Son village: a thick moss-stained grey-ochre stucco gate with "
         "one big round arch, crumbling plaster showing laterite stones, a small decorated pediment on top "
         "and a low old tiled-roof house beside it, with a few conical straw hats hanging as lanterns above "
         "(no text)."),
    ],
}
