"""Bản nháp nội dung tỉnh Đồng Tháp (đất sen, Tràm Chim, Sa Đéc, Cao Lãnh, Gò Tháp) — chờ gộp vào content_<vùng>.py.

Địa danh "real" đều đã soát ảnh Wikimedia bằng mắt (preview_refs.py), giấy phép tự do. Mục khác là nghề, món ăn,
thiên nhiên, đời sống, không mang tên công trình cụ thể.
"""

R = "real"
FREE = "a free-standing object with NO background and NO rectangular frame"

PROVINCE = {
    "id": "dong-thap", "en": "DONG THAP province (land of pink lotus ponds in the Plain of Reeds, Tram Chim wetland with red-crowned cranes, the Sa Dec flower village and old Sa Dec houses, Cao Lanh city and the memorial of Nguyen Sinh Sac, the ancient Go Thap site, Lai Vung tangerines and Cao Lanh mangoes)",
    "palette": "lotus pink and lotus-leaf green, reed-marsh olive and flood-water silver, with Sa Dec flower-field magenta and marigold yellow and old-house cream-white accents",
    "ground": {"type": "paddy"},
    "back": [
        ("bao-tang-dong-thap", "Bảo tàng Đồng Tháp", 40, 30, "the Dong Thap museum with its tiered tower", R),
        ("dam-sen", "Đầm sen", 24, 32, "a lotus pond full of big round green leaves and tall pink lotus flowers and buds, with a small thatched lookout hut on stilts and a bamboo walkway"),
        ("kien-an-cung", "Kiến An Cung", 28, 32, "the Kien An Cung Chinese assembly hall in Sa Dec", R),
        ("nha-co-huynh-thuy-le", "Nhà cổ Huỳnh Thủy Lê", 30, 30, "the old house of Huynh Thuy Le in Sa Dec", R),
        ("lang-hoa-sa-dec", "Làng hoa Sa Đéc", 22, 32, "a flower-village field: long rows of flower pots in pink, magenta, yellow and red standing on raised wooden racks above a wet field, a tall rack of yellow marigolds at the back"),
        ("van-mieu-cao-lanh", "Văn miếu Cao Lãnh", 32, 30, "the gate of the Cao Lanh temple of literature", R),
        ("mo-nguyen-sinh-sac", "Khu mộ cụ Nguyễn Sinh Sắc", 28, 32, "the tomb of Nguyen Sinh Sac in Cao Lanh", R),
        ("phuoc-hung-tu", "Chùa Phước Hưng", 30, 32, "the Phuoc Hung pagoda in Sa Dec", R),
        ("thap-quan-sat-chim", "Tháp ngắm chim", 44, 22, "a tall wooden bird-watching tower with a small roofed platform on top and a zigzag ladder, standing in a reed marsh, two cranes flying past"),
        ("cong-go-thap", "Cổng khu di tích Gò Tháp", 30, 30, "the entrance gate of the Go Thap relic site", R),
        ("den-thien-ho-duong", "Đền thờ Thiên Hộ Dương", 32, 32, "the memorial temple of Thien Ho Duong and Doc Binh Kieu at Go Thap", R),
        ("cho-cao-lanh", "Chợ Cao Lãnh", 28, 32, "the Cao Lanh city market", R),
        ("nha-san-nuoc-noi", "Nhà sàn mùa nước nổi", 28, 28, "a wooden house raised on tall stilts over flood water, a tin roof, a plank ladder down to the water and fish traps hanging from the veranda"),
    ],
    "front": [
        ("hat-sen", "Gương sen, hạt sen", 12, 18, "a woven basket of green lotus seed pods next to a heap of peeled white lotus seeds"),
        ("tra-sen", "Trà sen", 12, 18, "a brown clay teapot and small cups on a wooden tray, beside an open pink lotus flower and a bag of lotus tea"),
        ("seu-dau-do", "Sếu đầu đỏ", 22, 24, "two tall grey red-crowned cranes with bright red heads dancing with wings open on marsh grass"),
        ("chuot-dong-nuong", "Chuột đồng nướng", 12, 20, "field rats grilled golden on bamboo skewers over a small charcoal stove"),
        ("xe-cho-hoa", "Xe chở hoa Tết", 18, 28, "a three-wheeled cargo cart piled with pots of yellow marigolds and chrysanthemums, facing right"),
        ("goi-ngo-sen", "Gỏi ngó sen", 10, 18, "a plate of white lotus-stem salad with shrimp, pork, herbs and peanuts"),
        ("nem-lai-vung", "Nem Lai Vung", 12, 18, "a bunch of small fermented pork rolls wrapped in green banana leaves and tied with red string"),
        ("quyt-hong", "Quýt hồng Lai Vung", 20, 18, "a small potted tangerine tree full of shiny orange-pink fruits, in a glazed pot"),
        ("banh-phong-tom", "Bánh phồng tôm Sa Giang", 14, 24, "a bamboo drying rack covered with rows of pink raw shrimp crackers drying in the sun"),
        ("chieu-dinh-yen", "Chiếu Định Yên", 14, 24, "a wooden sedge-mat loom with a colorful patterned mat half woven, and rolled red and green mats beside it"),
        ("xoai-cao-lanh", "Xoài Cao Lãnh", 12, 18, "a woven basket of ripe golden-yellow mangoes with a few green leaves"),
        ("ca-loc-nuong-trui", "Cá lóc nướng trui", 10, 22, "a whole snakehead fish skewered on a stick, roasted black under burning straw"),
    ],
    "backdrop": [
        ("dong-thap-muoi", 14, 46, "a flat wide marsh plain with lotus ponds and reeds"),
        ("tram-chim-xa", 18, 46, "a far wetland of grass and water with flocks of birds flying"),
        ("cau-cao-lanh", 22, 46, "a far cable-stayed bridge with two slim pylons over a wide river"),
        ("song-tien", 12, 46, "the wide brown Tien river with a small cargo barge"),
        ("pho-sa-dec", 18, 40, "a far riverside street of old two-storey houses"),
        ("dong-hoa-xa", 12, 44, "far flower fields in stripes of pink, yellow and red"),
        ("ruong-lua-nuoc-noi", 12, 46, "flooded rice fields shining like a mirror"),
        ("vuon-xoai-xa", 20, 44, "a far mango orchard of round dark-green trees"),
        ("may-dong-thap", 12, 46, "soft white clouds over the plain"),
    ],
}

LANDMARKS = [
    # cao mảnh
    ("bao-tang-dong-thap", "File:Bảo tàng Đồng Tháp.jpg",
     "the Dong Thap museum: a cream-white building with red-orange tiled roofs; in the middle a gabled white entrance"
     " pavilion, and behind it a tall octagonal tower of three stacked tiers, each tier with a ring of windows and its own"
     " red-orange tiled roof with upturned eaves, a small pointed top; side wings with long red-tile roofs; blank name"
     " panel, leave out the bonsai and trees"),
    ("van-mieu-cao-lanh", "File:Văn miếu Cao Lãnh.jpg",
     "the gate of the Cao Lanh temple of literature: a white plastered triple gate, a tall central arch topped by a"
     " two-tier curved tile roof with upturned dragon-tail ends and a red horizontal plaque, lower side openings with"
     " their own small roofs, square white pillars; blank plaque, draw only the gate"),
    ("den-thien-ho-duong", "File:Đền thờ Võ Duy Dương và Đốc Binh Kiều.jpg",
     "the memorial of Thien Ho Duong at Go Thap: a tall white sculpture of a warrior raising a sword in front of a big"
     " white crescent-shaped wing, on a stepped white base, and beside it a low temple hall with a red-brown tiled roof in"
     " two tiers, white walls and a dark doorway; leave out the trees"),
    ("cong-go-thap", "File:Cong vao khu di tich go thap.xa My hoa, huyen Tháp Mười, Đồng Tháp, Việt Nam - panoramio.jpg",
     "the entrance gate of the Go Thap relic site: a wide arch gate built of patterned grey-brown bricks in herringbone"
     " bands, two square brick pillars and a wide top beam, crowned by three pointed-arch brick panels, the middle one"
     " higher with a dark carved figure relief, a small red flag on top; turn the lettering into a blank band"),
    # thấp rộng
    ("mo-nguyen-sinh-sac", "File:Nơi an nghỉ Cụ Phó bảng Nguyễn Sinh Sắc tại TP Cao Lãnh, Đồng Tháp - panoramio.jpg",
     "the tomb of Nguyen Sinh Sac: a large pure white concrete canopy shaped like a stylised shell or open lotus with"
     " pleated ridges fanning out and the front edge sweeping up high, resting on slim supports over a raised white"
     " platform with wide white steps, a small altar and portrait in the middle; leave out the trees, keep a few round"
     " bonsai pots"),
    ("nha-co-huynh-thuy-le", "File:Nhà cổ Huỳnh Thủy Lê.jpg",
     "the old house of Huynh Thuy Le: a one-storey Sino-French house with a weathered white-grey facade of three big"
     " round arches with ornate plaster decoration, a balustrade along the front, and a dark brown tile roof with curled"
     " Chinese ridge ornaments; big clay pots of lotus plants at the front steps"),
    ("kien-an-cung", "File:Kiến An Cung 1.jpg",
     "the Kien An Cung assembly hall: a Fujian-style Chinese temple with two layers of deep-red curved roofs whose ridges"
     " sweep up into high pointed tips, ceramic figurines on the ridges, red and green painted walls, and in front two"
     " stepped orange-and-cream gate pillars like small staircases; blank plaques"),
    ("phuoc-hung-tu", "File:Phước Hưng Tự.jpg",
     "the Phuoc Hung pagoda: a wide low hall with a grey-blue tile roof in two tiers, the upper tier ending in ornate"
     " curling dragon ridge ornaments, the front wall cream and white with three big round-arched windows with iron"
     " grilles, round white relief medallions on the walls and colorful tiled bands; leave out the plants"),
    ("cho-cao-lanh", "File:Chợ thành phố Cao Lãnh.jpg",
     "the Cao Lanh city market: a long two-storey cream-yellow concrete building with bands of windows, and a tall central"
     " entrance block with a big rounded arch top like a semicircle, a tall glass window and the market name; blank name"
     " sign, leave out the trucks, awnings and people"),
]

NOTES = """Đồng Tháp: 9 địa danh thật có ảnh.
Tâm linh đúng 4: Kiến An Cung, chùa Phước Hưng, Văn miếu Cao Lãnh (cổng), đền thờ Thiên Hộ Dương (mộ cụ Nguyễn Sinh Sắc
tính là khu mộ / tưởng niệm). Bỏ: đình Vĩnh Phước Sa Đéc (có ảnh nhưng quá 4 + giống dáng đình), nhà trưng bày Nguyễn Sinh
Sắc (ảnh có nhưng dáng nhà mái ngói chung chung). Chùa/hội quán Phước Kiến: Commons ra hội quán Phúc Kiến Hội An → loại.
Gò Tháp (tháp cổ / đài quan sát Tháp Mười): không có ảnh tháp, chỉ có ảnh cổng → dùng cổng; tháp ngắm chim Tràm Chim
vẽ không tên. Tràm Chim, đồng sen, làng hoa Sa Đéc: ảnh chỉ là cảnh rộng / chim bay → vẽ dạng cảnh đời thường, sếu đầu
đỏ không có ảnh chụp tại Tràm Chim (chỉ có cò nhạn) nên để mục thường. Xẻo Quýt: ảnh chỉ là rạch trong rừng → bỏ.
"Văn miếu Cao Lãnh" là tên trên Commons (khu di tích này còn gọi Văn Thánh miếu Cao Lãnh) — chỉ vẽ cổng tam quan.
Cầu Cao Lãnh để cảnh xa (cầu dài)."""
