"""Bản nháp nội dung tỉnh Bạc Liêu (vùng ĐBSCL) — cùng định dạng content_dnb.py / landmarks_dnb.py."""

R = "real"
FREE = "a free-standing object with NO background and NO rectangular frame"

PROVINCE = {
    "id": "bac-lieu", "en": "BAC LIEU province (the rich Prince of Bac Lieu's French villa, a sea wind farm of tall white turbines standing in the shallow sea, the Cao Van Lau theatre with its white conical-hat roof and don ca tai tu folk music, the white Quan Am statue by the sea, Tac Say church, the ancient Vinh Hung brick tower, white salt fields, bird sanctuary, longan orchards and shrimp farms on muddy coast)",
    "palette": "salt white and pale sea-mist blue, cream-yellow colonial walls, turbine white over silver-brown muddy sea, with longan tan, egret white and silk-red music accents",
    "ground": {"type": "village", "path": "#b9ad94", "pathDk": "#978b73", "grass": "#6aae58"},
    "back": [
        ("thap-vinh-hung", "Tháp cổ Vĩnh Hưng", 30, 18, "the ancient Vinh Hung brick tower", R),
        ("nha-yen", "Nhà nuôi yến", 34, 22, "a tall windowless grey concrete swiftlet house of four storeys with rows of small dark slot openings, a speaker horn on the roof and swifts circling around it"),
        ("nha-tho-tac-say", "Nhà thờ Tắc Sậy", 44, 30, "the white modern Tac Say church with its tall spire", R),
        ("kho-muoi", "Kho muối", 20, 30, "a long low salt barn with a steep thatched roof almost touching the ground, its open end showing a big white heap of coarse salt, a wooden wheelbarrow beside it"),
        ("nha-hat-cao-van-lau", "Nhà hát Cao Văn Lầu", 26, 32, "the Cao Van Lau theatre with its white conical-hat roof", R),
        ("lo-say-nhan", "Lò sấy nhãn", 22, 28, "a small brick longan-drying kiln with a smoking chimney, bamboo trays of brown dried longans on racks outside and a basket of fresh longan bunches"),
        ("nha-cong-tu", "Nhà Công tử Bạc Liêu", 28, 32, "the Prince of Bac Lieu's French villa", R),
        ("tuong-dai-chien-thang", "Tượng đài Chiến thắng", 44, 18, "the Victory monument of Bac Lieu", R),
        ("nha-may-tom", "Nhà máy chế biến tôm", 24, 32, "a clean white shrimp-processing factory with a blue metal roof, a refrigerated truck at the loading bay and stacks of blue plastic crates"),
        ("quan-am-phat-dai", "Quán Âm Phật Đài", 44, 18, "the white Quan Am statue of Bac Lieu", R),
        ("dien-gio", "Cánh đồng điện gió", 46, 30, "the Bac Lieu sea wind farm", R),
        ("quan-hai-san", "Quán hải sản trên sàn", 22, 32, "a wooden seafood restaurant on tall stilts over the grey-brown mudflat, a thatched roof, a long plank walkway to it, hanging lanterns and fish traps"),
        ("chim-vuon", "Vườn chim", 26, 30, "a dense clump of low mangrove-like trees full of white egrets and dark cormorants nesting on every branch, a wooden bird-watching tower peeking out"),
    ],
    "front": [
        ("canh-dong-muoi", "Cánh đồng muối", 12, 32, "flat square salt pans of shining water and white salt crystals, small cone-shaped heaps of salt along the dikes and a worker in a conical hat raking salt"),
        ("ganh-muoi", "Gánh muối", 16, 18, "a salt worker in a conical hat carrying two round baskets of white salt on a shoulder pole, facing right"),
        ("don-ca-tai-tu", "Đờn ca tài tử", 16, 26, "a small don ca tai tu folk music group on a woven mat: a man playing a long-necked moon lute (dan kim), another with a long zither (dan tranh) and a woman in a red ao dai singing"),
        ("dan-kim", "Cây đàn kìm", 18, 12, "a big moon-shaped two-stringed lute (dan kim) with a long slim neck and tall tuning pegs, a round wooden body, standing upright, as " + FREE),
        ("xe-hoi-co", "Xe hơi cổ", 14, 24, "a shiny black 1920s open touring car with big spoked wheels, running boards, round headlamps and a folded canvas top, facing right"),
        ("nhan-bac-lieu", "Nhãn Bạc Liêu", 10, 18, "a woven basket overflowing with bunches of round tan-brown longans with green leaves, one longan peeled to show the white flesh, as " + FREE),
        ("bun-bo-cay", "Bún bò cay", 12, 18, "a street stall with a big pot of red-orange spicy beef noodle soup, bowls topped with beef, blood cake and herbs, a jar of red chili"),
        ("banh-tam-bi", "Bánh tằm bì", 10, 18, "a plate of thick white silkworm-shaped rice noodles topped with shredded pork skin, herbs and a drizzle of white sauce, with a bowl of dipping fish sauce, as " + FREE),
        ("so-huyet", "Sò huyết nướng", 10, 18, "a small charcoal grill of blood cockles roasting with green scallion oil and chopped peanuts, wisps of smoke"),
        ("kho-ca-khoai", "Khô cá khoai", 14, 20, "split dried fish hung in rows on a bamboo drying rack in the sun"),
        ("ruong-lua-tom", "Ruộng lúa tôm", 10, 32, "a flooded rice field with green rice plants and a ditch where small shrimp jump, a bamboo shrimp trap at the edge"),
        ("ghe-cao", "Ghe đi biển", 12, 30, "a small wooden coastal fishing boat painted blue and red with a little cabin and a raised net boom, facing right"),
    ],
    "backdrop": [
        ("dien-gio-xa", 30, 46, "far rows of tall white wind turbines standing in a shallow sea, linked by a long low trestle walkway"),
        ("bai-bun", 10, 46, "a wide grey-brown muddy coast at low tide with shallow channels"),
        ("dong-muoi-xa", 8, 46, "far flat silver salt pans with small white salt heaps"),
        ("song-bac-lieu", 12, 46, "a wide brown town river with small boats and a riverside road of shophouses"),
        ("rung-phong-ho", 18, 46, "a far low coastal protection forest of grey-green mangrove trees"),
        ("vuon-nhan", 18, 44, "a far orchard of round dark-green longan trees"),
        ("ruong-tom", 10, 46, "far square shrimp ponds with tiny paddle-wheel aerators"),
        ("pho-bac-lieu", 22, 44, "far low town rooftops and a few four-storey hotels"),
        ("dan-co-bay", 16, 44, "a flock of white egrets flying low over the fields"),
    ],
}

LANDMARKS = [
    # cao mảnh
    ("dien-gio", "File:Bạc Liêu windpower farm (cropped).jpg",
     "the Bac Lieu sea wind farm: two or three very tall slim white three-blade wind turbines standing on round piles"
     " directly in the shallow grey-brown sea, joined at their feet by a long low concrete trestle walkway on thin"
     " legs; draw them close together, overlapping, as one tall group"),
    ("nha-tho-tac-say", "File:Nhà thờ Tắc Sậy.jpg",
     "Tac Say church: a large modern white church with a long steep pale-blue metal roof sloping down from a very tall"
     " thin white square bell tower topped by a white cross, a wide entrance porch with a flat canopy and white pillars,"
     " broad front steps, a white statue of a priest on a pedestal in front; leave out the buses, people and palms"),
    ("quan-am-phat-dai", "File:Tượng Quán Thế Âm ở Bạc Liêu.jpg",
     "the Quan Am statue of Bac Lieu: a very tall slim pure-white standing statue of the Bodhisattva Quan Am in long"
     " flowing robes with thin blue-green edges, a tall white headdress, right hand raised, left hand holding a small"
     " green vase, standing on a big pink lotus flower pedestal with a green rim"),
    ("tuong-dai-chien-thang", "File:Tượng đài Chiến Thắng Bạc Liêu.jpg",
     "the Bac Lieu Victory monument: a tall square grey stone pillar carrying a dramatic grey bronze group of a soldier"
     " raising a gun and a woman holding a big waving flag on top, a red lotus-shaped base at the foot; leave out the"
     " palm trees and lawn"),
    ("thap-vinh-hung", "File:Vinh Hung tower, Vinh Loi, Bac Lieu.jpg",
     "the ancient Vinh Hung tower: a weathered square red-orange brick tower ruin, slightly tapered with a flat broken"
     " top and stepped layers, a small dark doorway with a short stair at the bottom, standing on a low brick platform"
     " surrounded by a shallow reflecting pool"),
    # thấp rộng
    ("nha-cong-tu", "File:Nhà Công tử Bạc Liêu.jpg",
     "the Prince of Bac Lieu's villa: an elegant two-storey French colonial mansion with cream-yellow walls and white"
     " trim, tall windows with bright blue shutters, white balustrades along the upper floor and the flat roof edge,"
     " decorative cornices, a front gate with square cream pillars; leave out the car"),
    ("nha-hat-cao-van-lau", "File:Nhà hát Cao Văn Lầu 2 Bạc Liêu.jpg",
     "the Cao Van Lau theatre: a round building with a curving facade of blue glass between white ribs, a central"
     " entrance with a white frame and a gold lotus-and-instrument emblem, under a huge thin white shell roof made of"
     " three overlapping conical-hat (non la) shapes whose wide edges curl out over the walls; blank name lettering,"
     " leave out the trees"),
]

NOTES = """Bạc Liêu: 7 địa danh thật — điện gió trên biển, nhà thờ Tắc Sậy, tượng Quán Âm, tượng đài Chiến thắng, tháp cổ
Vĩnh Hưng, nhà Công tử Bạc Liêu (xây cuối ở giữa), nhà hát Cao Văn Lầu (mái 3 chiếc nón lá). Tâm linh: 3 (Tắc Sậy,
Quán Âm, tháp Vĩnh Hưng) — 3 dáng khác hẳn.
- CHƯA CHẮC: ảnh "Tượng Quán Thế Âm ở Bạc Liêu.jpg" chỉ ghi "ở Bạc Liêu", nhiều khả năng là tượng ở Quán Âm Phật Đài
  (Nhà Mát) nhưng file không ghi rõ — nên soát lại; ảnh "Quan Âm Phật Đài.jpg" chỉ thấy mái chùa thấp ở xa, không dùng.
- Bỏ: vườn chim Bạc Liêu (Commons chỉ có ảnh biển tên và cổng → thành mục chung "Vườn chim" không mang tên), chùa
  Xiêm Cán (tìm ra ảnh vịt xiêm), cánh đồng muối (không có ảnh — làm mục chung, không mang tên), tượng/khu lưu niệm
  Cao Văn Lầu (xem ghi chú dưới), nhà Mát / Hồ Nam (không có ảnh).
- "Xe hơi cổ" là gợi ý giai thoại công tử Bạc Liêu, không vẽ xe cụ thể nào."""

NOTES += " | 18/11: doi mon trung trong vung: co-trang"
