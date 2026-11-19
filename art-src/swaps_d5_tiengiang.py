# -*- coding: utf-8 -*-
"""Dot 5: nang tien-giang len >= 10 dia danh that ve theo anh.

Thay 6 o chung chung (trai ran ve chung, vua trai cay, nha co ven song chung,
vua ca, mam tom cha, lu nuoc mua) bang 6 dia danh that co anh trang du lich
mia.vn da soat bang mat (ref/<id>.jpg, credits.json ghi "khong ro giay phep,
chi lam anh tham khao"). Giu nguyen 5 o r* cu (nha tho chanh toa My Tho,
tuong dai Rach Gam - Xoai Mut, dinh Chanh Tham bien Go Cong, nha tho Cai Be,
chua Vinh Trang) -> tong 11.
Phong canh 0 o. Tam linh 4 o: 2 nha tho + chua Vinh Trang + Lang Hoang Gia.
Bo: cau My Thuan (Vinh Long da dung), cau Rach Mieu (Ben Tre da dung lam canh
xa), cho noi Cai Be (anh nao cung dong nguoi / nguoi dung truoc), cu lao Thoi
Son va bien Tan Thanh (khong co anh dung duoc), nha co Ba Duc / Huyen Chieu
(na na nha Doc phu Hai), Thien vien Truc Lam (vuot tran 4 o tam linh).

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_tiengiang tien-giang
"""

SWAP = {
    "tien-giang": [
        ("trai-ran", "trai-ran-dong-tam", "Trại rắn Đồng Tâm", 28, 30,
         "https://mia.vn/cam-nang-du-lich/mot-ngay-tai-trai-ran-dong-tam-tien-giang-lon-nhat-viet-nam-5242",
         "Wide entrance gate of a snake farm: one big round arch in cream-beige plaster between two square "
         "pillars with grey bases, a long flat roof slab of orange-red tiles on top with a dark underside, a "
         "red title band over the arch (no text) with a small round red-and-gold emblem, low cream side walls "
         "with orange tile caps and teal-blue ornamental iron side gates in small arches."),
        ("vua-trai-cay", "cang-du-thuyen-my-tho", "Cảng du thuyền Mỹ Tho", 30, 30,
         "https://mia.vn/cam-nang-du-lich/cang-du-thuyen-my-tho-19857",
         "Modern riverside cruise terminal: a white three-storey building with softly rounded corners, a huge "
         "taupe-brown swooping arch band framing a big half-round blue glass window over the entrance, long "
         "horizontal ribbon windows of blue glass, a row of small round porthole windows, a thin blue name "
         "strip on the roof edge (no text), trimmed green topiary bushes in front, as a flat side-view "
         "elevation."),
        ("nha-co-ven-song", "nha-co-ong-kiet", "Nhà cổ ông Kiệt (Cái Bè)", 24, 30,
         "https://mia.vn/cam-nang-du-lich/can-canh-loi-kien-truc-doc-quyen-nam-bo-tai-nha-co-ong-kiet-5266",
         "Low 19th-century southern Vietnamese wooden house: one long heavy roof of dark reddish-brown "
         "fish-scale tiles with a carved ridge ornament and small finial, a front wall of dark brown vertical "
         "wooden slats, an open dark central doorway with two yellow silk lanterns, brick front steps lined with "
         "orange and yellow marigold pots, a trimmed bonsai tree and a pale carved rock stele beside the house "
         "(no text)."),
        ("vua-ca", "bao-tang-tien-giang", "Bảo tàng Tiền Giang", 26, 30,
         "https://mia.vn/cam-nang-du-lich/bao-tang-tien-giang-noi-luu-giu-dang-gia-cua-lich-su-5488",
         "French colonial villa museum: a one-storey white building with a tall hipped roof of bright "
         "orange-red tiles topped by a white wrought-iron roof railing with two thin spires, a front arcade of "
         "round white arches over pale blue-grey shutter doors, a curved pale-teal metal canopy on slim iron "
         "posts over the central door, and a white balustraded double staircase curving down both sides, "
         "magenta bougainvillea bushes and bonsai pots in front."),
        ("mam-tom-cha", "nha-doc-phu-hai", "Nhà Đốc phủ Hải (Gò Công)", 22, 28,
         "https://mia.vn/cam-nang-du-lich/nha-doc-phu-hai-noi-giao-thoa-day-an-tuong-cua-kien-truc-dong-tay-5416",
         "One-storey French-Vietnamese mansion painted bright yellow: a taller central entrance block with a "
         "deep round-arched doorway and a curly baroque grey-white stucco pediment with corner urns, low wings "
         "on both sides with round-arched shuttered windows, grey stucco garlands and a white balustrade along "
         "the flat roof edge, big brown pots with small green trees in front."),
        ("lu-nuoc-mua", "lang-hoang-gia", "Lăng Hoàng Gia (Gò Công)", 22, 26,
         "https://mia.vn/cam-nang-du-lich/kham-pha-di-tich-lang-mo-hoang-gia-mang-dam-dau-an-kien-truc-thoi-nguyen-5417",
         "Royal tomb gate of the Nguyen dynasty: a tall square gate tower in mustard-yellow plaster capped by a "
         "small roof of red-brown tiles with white dragon ornaments on the corners, white carved capitals on the "
         "two pillars, a row of three small openings with white relief figures above the door, and a pair of "
         "black wooden lattice doors with gold carved patterns, low curving yellow walls sweeping out on both "
         "sides, a red brick path inside (no text)."),
    ],
}
