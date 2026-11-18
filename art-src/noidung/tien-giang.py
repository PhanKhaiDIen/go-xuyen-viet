"""Bản nháp Tiền Giang (Đồng bằng sông Cửu Long) — gộp vào content / landmarks vùng sau khi duyệt."""

R = "real"

PROVINCE = {
    "id": "tien-giang",
    "en": "TIEN GIANG province (My Tho river town on the Tien river: Vinh Trang pagoda, My Tho and Cai Be churches,"
          " the Rach Gam - Xoai Mut victory monument, old colonial Go Cong, Thoi Son fruit island with horse carts and"
          " monkey bridges, Lo Ren milk apples, Cai Lay durians, Hoa Loc mangoes, fried elephant-ear fish, Dong Tam"
          " snake farm)",
    "palette": "lush orchard: deep tropical leaf green and milky purple milk-apple, durian olive and mango yellow,"
               " ochre-brown Mekong water, with Vinh Trang pastel cream, ochre and blue-white porcelain accents",
    "ground": {"type": "river", "water": "#9a8457", "ripple": "#c4b07e"},
    "back": [
        ("nha-ven-song", "Nhà ven sông Bảo Định", 26, 30, "a row of narrow riverside houses on wooden stilts over the"
         " water, faded pastel walls, corrugated roofs, little balconies with potted plants and laundry"),
        ("nha-tho-cai-be", "Nhà thờ Cái Bè", 44, 22, "the white Gothic Cai Be church with its tall spire", R),
        ("dinh-chanh-tham-go-cong", "Dinh Chánh Tham biện Gò Công", 26, 32, "the old colonial administrator's house"
         " in Go Cong", R),
        ("vuon-sau-rieng", "Vườn sầu riêng Cai Lậy", 36, 28, "a delta orchard plot: a big durian tree hung with spiky"
         " green fruits, planted on a raised earth bed between two narrow water ditches, a small wooden plank bridge"),
        ("trai-ran", "Trại rắn", 24, 30, "a snake farm: a round low concrete pit with a green mesh fence, a little"
         " tiled-roof viewing pavilion beside it and a long python coiled on a tree branch above"),
        ("nha-tho-my-tho", "Nhà thờ chánh tòa Mỹ Tho", 40, 28, "the cream-yellow My Tho cathedral", R),
        ("chua-vinh-trang", "Chùa Vĩnh Tràng", 34, 32, "the Vinh Trang pagoda facade", R),
        ("tuong-dai-rach-gam", "Tượng đài Rạch Gầm - Xoài Mút", 40, 28, "the Rach Gam - Xoai Mut victory monument", R),
        ("vuon-vu-sua", "Vườn vú sữa Lò Rèn", 36, 28, "a round leafy milk-apple tree whose leaves are green on top and"
         " golden-brown underneath, hung with shiny round purple fruits each wrapped in a small clear bag"),
        ("vua-trai-cay", "Vựa trái cây", 24, 32, "a wholesale fruit depot shed by the river: an open corrugated-iron"
         " roof, stacks of crates and baskets of green and yellow fruit, a hand scale and a blank sign board"),
        ("nha-co-ven-song", "Nhà cổ ven sông", 22, 32, "an old southern wooden house: a dark tile roof with three"
         " compartments, carved dark-wood door panels across the whole front, a brick yard with bonsai pots"),
        ("ben-cu-lao", "Bến du lịch cù lao", 24, 30, "a riverside island tourist stop: a thatched nipa-leaf hut on a"
         " wooden jetty, hammocks hanging inside, a coconut palm and a hanging banner left blank"),
        ("vua-ca", "Vựa cá Mỹ Tho", 24, 30, "a fish landing jetty: a low shed on piles, blue fishing boats moored"
         " alongside, plastic tubs and baskets of silver fish on the boards"),
    ],
    "front": [
        ("ca-tai-tuong", "Cá tai tượng chiên xù", 14, 22, "a whole golden deep-fried elephant-ear fish standing upright"
         " on a wooden stand on a plate, with rice papers, lettuce and herbs beside it"),
        ("vu-sua", "Vú sữa Lò Rèn", 10, 18, "a woven basket of shiny round purple milk-apple fruits, one cut open"
         " showing white milky flesh"),
        ("sau-rieng", "Sầu riêng Cai Lậy", 12, 20, "a market heap of big spiky olive-green durians, one split open"
         " showing creamy yellow pods"),
        ("xoai-hoa-loc", "Xoài cát Hòa Lộc", 10, 18, "a tray of long golden-yellow ripe mangoes"),
        ("mam-tom-cha", "Mắm tôm chà Gò Công", 12, 18, "rows of glass jars of bright orange-red shrimp paste with red"
         " lids on a little wooden shelf"),
        ("banh-gia", "Bánh giá Gò Công", 12, 18, "a small frying stall: a pan of hot oil with round crispy bean-sprout"
         " fritters topped with a shrimp, a plate of finished golden fritters"),
        ("so-ri", "Sơ ri Gò Công", 10, 16, "a basket of small bright red acerola cherries with green leaves"),
        ("tran-trai-ran", "Trăn ở trại rắn", 12, 22, "a big yellow-and-brown python coiled on a low tree stump"),
        ("xe-ngua", "Xe ngựa cù lao", 18, 28, "a small brown horse pulling a two-wheeled wooden cart with a little"
         " canopy roof and a bench for tourists along a country lane, facing right"),
        ("xuong-dong-ghe", "Xưởng đóng ghe", 18, 26, "a riverside boat-building yard: a half-built wooden boat hull on trestles with planks and tools"),
        ("cau-khi", "Cầu khỉ", 16, 30, "a thin monkey bridge of a single bamboo pole across a small canal with a"
         " bamboo handrail on one side"),
        ("lu-nuoc-mua", "Lu nước mưa", 14, 22, "big glazed brown rainwater jars with dragon patterns under a tin gutter, a coconut-shell ladle on top"),
    ],
    "backdrop": [
        ("song-tien", 12, 46, "the wide brown Tien river with a sand barge"),
        ("cu-lao-xa", 16, 46, "far low green river islands thick with coconut and fruit trees"),
        ("my-tho-xa", 20, 44, "far rooftops of a river town with a church spire"),
        ("vuon-cay-xa", 16, 46, "far orchards of round fruit trees"),
        ("bien-go-cong", 12, 46, "a far flat muddy coast with rows of clam-farming poles in the sea"),
        ("cao-toc-xa", 16, 46, "a far elevated expressway on slim concrete pillars"),
        ("dong-lua-tg", 12, 46, "far green rice fields"),
        ("hang-dua-xa", 18, 44, "a far line of nipa palms along the riverbank"),
        ("may-tg", 12, 46, "white clouds over the river"),
    ],
}

LANDMARKS = [
    ("chua-vinh-trang", "File:Vinh Trang Pagoda.JPG",
     "Vinh Trang pagoda: a wide symmetrical facade mixing Asian and European styles, pastel cream and ochre walls, a"
     " long row of round arches on the front veranda, columns and arches inlaid with blue-and-white porcelain"
     " mosaics, a raised central gable crowned with ornate scrolling plaster decoration, little decorative turrets on"
     " the corners, red tile roofs behind; leave out the potted bonsai and plants in the yard"),
    ("nha-tho-my-tho", "File:Cathedral My Tho.jpg",
     "My Tho cathedral: a pale cream-yellow church with white trim, a front gable with a white cross on top, a large"
     " round rose window and tall pointed-arch windows, a white square bell tower with round clocks rising on the left side, slim"
     " pinnacles on the corners; leave out the trees and the lamp post"),
    ("nha-tho-cai-be", "File:Nhà thờ Cái Bè.jpg",
     "Cai Be church: an all-white Gothic church with one very tall slim central bell tower made of stacked stages"
     " with a clock, ending in a needle-thin pointed spire with a cross, a pointed-arch doorway at the base, a low"
     " nave with pointed windows and a few small pinnacles, a light blue band near the bottom"),
    ("tuong-dai-rach-gam", "File:Tượng đài Rạch Gầm-Xoài Mút.JPG",
     "the Rach Gam - Xoai Mut victory monument: a wide terracotta-red square base building with wide front steps,"
     " a black patterned band on top and roofs swept up into large golden-yellow sail-like points on both sides, in"
     " the centre a tall square red-brick pillar topped by a dark bronze sculpture of the warrior king Nguyen Hue"
     " holding a sword level above a cluster of fighting figures; leave out the lamp posts and the plaque text"),
    ("dinh-chanh-tham-go-cong", "File:Dinh Chánh Tham Gò Công.jpg",
     "the old colonial administrator's house of Go Cong: a two-storey French colonial building with weathered"
     " yellow-grey walls stained with age, tall arched windows with faded green shutters on both floors, a raised"
     " central bay with a small pediment, a balustrade along the flat roof edge; leave out the trees"),
]

NOTES = (
    "5 địa danh thật (3 tâm linh: Vĩnh Tràng, 2 nhà thờ). KHÔNG có ảnh dùng được: nhà Đốc phủ Hải (chỉ có 1 ảnh chụp"
    " flycam từ trên xuống 'Dinh Đốc phủ Hải - Tp.Gò Công.jpg' → không vẽ được mặt đứng); Lăng Hoàng Gia (Lăng Phạm Đăng"
    " Hưng) chỉ có ảnh cận hoa văn bia đá; chùa Bửu Lâm (chỉ ảnh tượng Di Lặc trong chùa); Lăng Trương Định, đình Long"
    " Hưng, nhà cổ ông Kiệt Cái Bè (chỉ ảnh bàn thờ trong nhà), trại rắn Đồng Tâm, cù lao Thới Sơn, chợ Mỹ Tho, chợ Gò"
    " Công (chỉ ảnh flycam) → thay bằng cảnh đời thường không tên (trại rắn, nhà cổ ven sông, bến cù lao, vựa cá, nhà ven"
    " sông Bảo Định). Sầu riêng: Đắk Nông (Tây Nguyên) cũng có vườn sầu riêng + trái — ở đây vẽ khác (vườn mương miệt"
    " vườn) nhưng vẫn có thể bị coi là trùng. Xe ngựa cũng đã có ở Tây Nguyên (khác vùng)."
)

NOTES += " | 18/11: doi mon trung trong vung: don-ca-tai-tu, sap-trai-cay"
