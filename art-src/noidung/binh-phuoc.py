"""Ban nhap noi dung + dia danh that cho Binh Phuoc (Dong Nam Bo). Anh da soat bang mat tren preview_refs."""

R = "real"
FREE = "a free-standing object with NO background and NO rectangular frame"

PROVINCE = {
    "id": "binh-phuoc", "en": "BINH PHUOC province (the cashew capital of Vietnam, endless rubber plantations and latex tapping, S'tieng people and the rice-pounding pestles of Soc Bom Bo, Ba Ra mountain and its cable car, Thac Mo lake and hydropower, the Our Lady of Thac Mo shrine, Loc Ninh colonial relics, Bu Gia Map forest)",
    "palette": "red basalt earth and grey-green rubber forest, cashew-apple red, orange and yellow with roasted-nut beige, S'tieng brocade black with red and white, and Thac Mo lake blue",
    "ground": {"type": "village", "path": "#b25f3d", "pathDk": "#8e4729", "grass": "#6aa24e"},
    "back": [
        ("nha-may-dieu", "Nhà máy chế biến điều", 26, 32, "a big cashew factory: a long white steel hall with a tall metal chimney, a large rotating steel roasting drum outside and a mountain of jute sacks of raw cashew nuts"),
        ("benh-vien-loc-ninh", "Bệnh viện Lộc Ninh", 20, 32, "the old French colonial Loc Ninh hospital", R),
        ("tuong-dai-bu-dop", "Tượng đài chiến thắng", 36, 22, "a victory monument", R),
        ("nha-dai-stieng", "Nhà dài S'tiêng", 24, 32, "a S'tieng long house on low wooden stilts: woven bamboo walls, a long steep thatched roof reaching low down the sides, a log ladder with notched steps and jars under the floor"),
        ("cong-ba-ra", "Khu du lịch cáp treo Bà Rá", 24, 32, "the entrance building of the Ba Ra cable car resort", R),
        ("vuon-dieu", "Vườn điều", 30, 28, "a spreading cashew tree with glossy leaves, hung with bright red, orange and yellow cashew apples each carrying a grey kidney-shaped nut"),
        ("duc-me-thac-mo", "Đức Mẹ Thác Mơ", 40, 30, "the Our Lady of Thac Mo shrine", R),
        ("cap-treo-ba-ra", "Cáp treo núi Bà Rá", 46, 22, "the Ba Ra mountain cable car pylon with gondolas", R),
        ("rung-cao-su", "Rừng cao su", 34, 26, "a few straight rubber trees in a row, each trunk with a fresh spiral tapping cut and a little cup catching white latex"),
        ("nha-may-mu", "Nhà máy mủ cao su", 26, 30, "a latex processing plant: tin-roofed sheds, a smoke-house with a short chimney, pale rubber sheets hanging to dry and stacked white rubber bales"),
        ("tram-thu-mu", "Trạm thu mủ", 20, 28, "a latex collection point in the plantation: a small open shed with a big white tank, a hanging scale and rows of latex buckets"),
        ("kho-lua", "Kho lúa S'tiêng", 22, 18, "a small S'tieng rice granary raised high on wooden posts, with a woven bamboo body and a thatched roof"),
        ("rung-lo-o", "Rừng lồ ô Bù Gia Mập", 36, 24, "a dense clump of tall arching lo o bamboo with a few fresh bamboo shoots at its foot"),
    ],
    "front": [
        ("chay-gao-bom-bo", "Chày giã gạo Bom Bo", 16, 20, "a big wooden rice mortar with two long wooden pestles standing in it, a woven winnowing tray and a basket of rice beside it"),
        ("dieu-rang-muoi", "Điều rang muối", 10, 18, "a woven tray of roasted salted cashew nuts still in their thin brown skins"),
        ("trai-dieu", "Trái điều", 10, 16, "a basket of ripe red and yellow cashew apples with their grey nuts attached"),
        ("phoi-hat-dieu", "Sân phơi hạt điều", 10, 26, "round woven bamboo trays of grey raw cashew nuts drying on red earth, with a wooden rake"),
        ("to-mu", "Tờ mủ phơi", 14, 22, "a bamboo pole rack hung with thin pale-yellow rubber sheets drying in the sun"),
        ("xe-cho-mu", "Xe máy chở mủ", 14, 22, "an old motorbike carrying two big white latex cans tied on both sides, facing right"),
        ("canh-thut", "Canh thụt", 12, 14, "a green bamboo tube stuffed with wild vegetables and fish, standing over glowing embers"),
        ("tho-cam-stieng", "Thổ cẩm S'tiêng", 10, 18, "a folded S'tieng brocade cloth, black with fine red and white bands, on a low wooden stool"),
        ("mat-ong-rung", "Mật ong rừng", 12, 16, "a wild honeycomb on a banana leaf next to two glass bottles of dark amber honey"),
        ("ga-rung", "Gà rừng", 12, 14, "a red junglefowl rooster with a red comb, orange neck feathers and a glossy dark green tail, facing right"),
        ("bao-dieu", "Xe kéo bao điều", 14, 20, "a two-wheeled hand cart loaded with stacked jute sacks of cashew nuts, facing right"),
        ("thuyen-thac-mo", "Thuyền câu hồ Thác Mơ", 10, 24, "a small wooden fishing boat with a folded net and a fishing rod on calm lake water, facing right, as " + FREE),
    ],
    "backdrop": [
        ("nui-ba-ra", 30, 46, "a single steep forested mountain cone standing above flat land and a lake"),
        ("ho-thac-mo", 14, 46, "a very wide blue reservoir with a long earth dam and a small orange gantry crane on it"),
        ("rung-bu-gia-map", 24, 46, "far dense evergreen forest on rolling hills"),
        ("trang-co-bu-lach", 12, 46, "a wide flat open grassland with a few lone trees"),
        ("doi-cao-su-xa", 18, 46, "far straight rows of rubber trees covering low hills"),
        ("vuon-dieu-xa", 16, 44, "far low cashew orchards on red earth"),
        ("thac-dung", 18, 40, "a far small waterfall pouring over dark rocks in the forest"),
        ("dong-xoai-xa", 20, 44, "a far small town with a few mid-rise buildings among trees"),
        ("may-bp", 12, 46, "white tropical clouds"),
    ],
}

LANDMARKS = [
    ("duc-me-thac-mo", "File:Đức Mẹ Thác Mơ.jpg",
     "the Our Lady of Thac Mo shrine: a wide open-sided hall whose long dark-blue roof sweeps up in a shallow curve at"
     " both ends over dark railings, and rising from its centre a tall slim white pillar with a cross on its front,"
     " ending in a tall pointed-arch niche lined in sky blue that holds a small white statue of the Virgin Mary; leave"
     " out the paved plaza and trees"),
    ("cap-treo-ba-ra", "File:Cáp treo núi Bà Rá.jpg",
     "the Ba Ra mountain cable car: a tall red-painted steel lattice pylon with a wide T-shaped crossarm carrying the"
     " cable wheels, and a short line of three or four rounded dark purple-blue gondola cabins with big windows hanging"
     " from the cable beside it; no forest"),
    ("cong-ba-ra", "File:Khu du lịch Cáp treo Bà Rá.jpg",
     "the entrance building of the Ba Ra cable car resort: a symmetrical cream-white gatehouse with a big central"
     " round-topped arch carrying a curved blank name band and a small red-tiled roof above it, two lower side wings"
     " with terracotta red tiled roofs and rows of arched openings; leave out the road and trees"),
    ("benh-vien-loc-ninh", "File:Benh vien Loc Ninh.png",
     "the old Loc Ninh hospital: a long single-storey French colonial building with weathered mustard-yellow walls and"
     " dark streaks of age, a dark grey-brown tiled hip roof with a deep overhang, a raised plain band over the central"
     " entrance (leave it blank) and tall green-shuttered windows"),
    ("tuong-dai-bu-dop", "File:Tuongdaichienthang .jp.jpg",
     "the Bu Dop victory monument: a tall plain dark-grey stone pedestal on a low stepped base, topped by a white stone"
     " statue group of soldiers with one figure raising an arm high; leave out the flags, hedges and path"),
]

NOTES = (
    "Binh Phuoc rat it anh tren Commons. KHONG co anh: Soc Bom Bo (chi co chan dung nguoi), nha tu Ba Ra, can cu Ta Thiet, "
    "ga Loc Ninh (anh nho / khong lot bo loc), nguoi S'tieng (chi tranh khac thoi Phap), VQG Bu Gia Map (chi co duong "
    "vao). Nui Ba Ra, ho Thac Mo (dap + gian cau cam), trang co Bu Lach, thac Dung: anh chi la phong canh -> lam canh xa. "
    "Bom Bo, S'tieng, dieu, cao su dung mon thuong khong ten. Tuong dai: file 'Tuongdaichienthang .jp.jpg' chi mo ta "
    "'tuong da', duoc dung trong bai vi.wikipedia Bu Dop -> doan la Tuong dai Chien thang Bu Dop, CAN NGUOI DUNG XAC NHAN. "
    "Bo: san van dong Binh Phuoc, TTTM Phuoc Long, cong chao Binh Long (it nhan dien). Xuong hat dieu nho da co o Dak "
    "Nong -> o day ve nha may lon + san phoi cho khac. Tam linh chi 1 (Duc Me Thac Mo)."
)

NOTES += " | 18/11: anh tuong dai khong chac la Bu Dop -> giu anh, bo ten Bu Dop"
