"""Nháp nội dung tỉnh Cần Thơ (vùng ĐBSCL) — cùng định dạng content_dnb.py + landmarks_dnb.py."""

R = "real"

PROVINCE = {
    "id": "can-tho", "en": "CAN THO city (capital of the Mekong delta: Cai Rang floating market with produce-laden boats, Ninh Kieu riverside wharf, the Binh Thuy ancient house, a Cantonese assembly hall, Khmer and colonial landmarks, fruit orchards and silt-brown rivers)",
    "palette": "Mekong riverside: silt-brown river water and dark tarred wooden boats, lush orchard greens, warm apricot-yellow colonial walls with green shutters, red brick and jade-green glazed Chinese roofs, with bright market-fruit accents (watermelon green, mango yellow, dragon-red)",
    "ground": {"type": "river", "water": "#8c7650", "ripple": "#b8a074"},
    "back": [
        ("khach-san-ven-song", "Khách sạn ven sông", 44, 20, "a tall modern riverside hotel tower, white with blue-tinted glass balconies and a flat roof with a small rooftop bar canopy"),
        ("nha-tho-chinh-toa", "Nhà thờ chính tòa Cần Thơ", 38, 30, "Can Tho cathedral with its concrete tripod bell tower", R),
        ("cho-co-can-tho", "Chợ cổ Cần Thơ", 26, 32, "the old Can Tho market hall on Ninh Kieu wharf", R),
        ("lau-chuong-truc-lam", "Lầu chuông Thiền viện Trúc Lâm Phương Nam", 40, 26, "the three-tier bell tower of Truc Lam Phuong Nam monastery", R),
        ("nha-co-binh-thuy", "Nhà cổ Bình Thủy", 24, 32, "the Binh Thuy ancient house", R),
        ("dai-hoc-can-tho", "Trường Đại học Cần Thơ", 42, 24, "the administration tower of Can Tho University", R),
        ("cho-noi-cai-rang", "Chợ nổi Cái Răng", 32, 32, "a big wholesale boat of Cai Rang floating market with a beo pole of hanging produce", R),
        ("chua-munirensay", "Chùa Munirensay", 40, 22, "the Khmer Munirensay pagoda", R),
        ("bao-tang-can-tho", "Bảo tàng Cần Thơ", 28, 30, "the Can Tho Museum", R),
        ("vuon-trai-cay", "Vườn trái cây Phong Điền", 24, 30, "a Mekong fruit orchard: a low wooden farmhouse with a corrugated roof behind rows of durian, mangosteen and rambutan trees heavy with red and green fruit, a narrow irrigation ditch in front"),
        ("chua-ong", "Chùa Ông (Quảng Triệu hội quán)", 26, 30, "the Cantonese Quang Trieu assembly hall (Ong pagoda)", R),
        ("nha-san-ven-song", "Nhà sàn ven sông", 30, 28, "a cluster of narrow riverside houses on tall wooden stilts over brown water, pastel blue and pink walls, corrugated tin roofs, wooden steps down to the water and potted plants on the balconies"),
        ("tau-nha-hang", "Tàu nhà hàng trên sông Hậu", 22, 32, "a two-deck wooden river dinner cruise boat painted dark red with a curved roof, rows of yellow lanterns and open windows, facing right"),
    ],
    "front": [
        ("tuong-bac-ninh-kieu", "Tượng Bác Hồ bến Ninh Kiều", 24, 14, "the bronze Ho Chi Minh statue at Ninh Kieu wharf", R),
        ("banh-cong", "Bánh cống", 12, 18, "a pan of hot oil with small round ladle-shaped tin molds frying golden mung-bean and shrimp cakes (banh cong), a plate of lettuce and herbs beside"),
        ("nem-nuong-cai-rang", "Nem nướng Cái Răng", 12, 20, "a small charcoal grill with skewers of pink grilled pork sausages, a stack of rice paper, green herbs and a bowl of thick orange dipping sauce"),
        ("vuon-co-bang-lang", "Vườn cò Bằng Lăng", 22, 26, "a dense clump of bamboo and low trees covered with many white storks perching and nesting, a few flying above"),
        ("ve-so-dao", "Vé số dạo", 14, 24, "a lottery-ticket seller's folding stand with strips of colourful tickets clipped on a board and a small stool"),
        ("banh-tet-la-cam", "Bánh tét lá cẩm", 14, 24, "a tray of sliced purple-rimmed sticky rice cakes (banh tet la cam) with whole leaf-wrapped rolls tied with string"),
        ("ben-do-ngang", "Bến đò ngang", 16, 24, "a small river ferry landing: a wooden jetty with a tin-roofed waiting shed and a little ferry boat, facing right"),
        ("hoa-giay-ninh-kieu", "Giàn hoa giấy ven sông", 16, 24, "a riverside promenade corner: a purple bougainvillea arch over a white stone railing, a black iron street lamp and a park bench"),
        ("lau-mam", "Lẩu mắm", 12, 20, "a clay pot of dark fermented-fish hotpot on a small burner, beside a big basket of wild river greens with yellow sesbania flowers and water-lily stems"),
        ("may-gat-lua", "Máy gặt lúa", 16, 30, "a red combine harvester cutting a strip of golden rice, with a pile of rice sacks behind it, facing right"),
        ("banh-hoi-heo-quay", "Bánh hỏi heo quay", 12, 20, "a plate of fine woven rice-vermicelli squares with crispy roast pork, herbs and a dipping bowl"),
        ("ganh-trai-cay", "Gánh trái cây", 16, 18, "a woman in an ao ba ba blouse and checked khan ran scarf carrying a shoulder pole with two baskets of mangoes and pomelos, facing right"),
    ],
    "backdrop": [
        ("cau-can-tho", 24, 46, "a far long cable-stayed bridge with two tall inverted-Y pylons and fans of cables over a wide river"),
        ("song-hau", 12, 46, "the wide silt-brown Hau river with a small ferry and a few boats"),
        ("cau-di-bo-ninh-kieu", 16, 40, "a far curving pedestrian bridge over the river with two pylons shaped like lotus buds"),
        ("skyline-can-tho", 24, 42, "a far city skyline of a few mid-rise hotels and office towers"),
        ("vuon-xa", 14, 46, "far rows of dark green fruit orchards along a canal"),
        ("canh-dong-lua", 10, 46, "far flat golden-green rice fields"),
        ("cang-cai-cui", 20, 40, "far river port cranes and a cargo barge"),
        ("dan-co", 12, 40, "a flock of white storks flying in a line"),
        ("may-ct", 12, 46, "white tropical cumulus clouds"),
    ],
}

LANDMARKS = [
    # cao mảnh
    ("lau-chuong-truc-lam", "File:Lầu chuông Thiền viện Trúc Lâm Phương Nam.jpg",
     "the bell tower of Truc Lam Phuong Nam monastery: a square open wooden pavilion on a stone platform with steps,"
     " three tiers of orange-red tiled roofs with sharply upturned curling corners, each tier smaller, white dragon-tail"
     " ornaments on the corners, red-brown wooden columns and railings, a small pointed finial; leave out benches and trees"),
    ("dai-hoc-can-tho", "File:Can Tho University (41696358552).jpg",
     "the Can Tho University administration building: a tall slim white-and-light-grey modern tower of about ten floors"
     " with a grid of deep recessed balconies and a blue square logo near the top, standing on a wide low three-storey"
     " base with a flat porch roof on thin grey pillars; turn the lettering into a blank band, leave out the stone and flags"),
    ("chua-munirensay", "File:Munirensay Temple.jpg",
     "Munirensay Khmer pagoda: a small ornate Khmer prayer hall raised on a base, layered red-orange tiled roofs with gold"
     " edges stacked in three steps, a tall thin golden spire on top, gilded triangular pediments with flame-like naga"
     " finials on every roof end, cream and gold walls with arched openings; leave out the side buildings and plants"),
    ("nha-tho-chinh-toa", "File:Cathedrale Cần Thơ 2.jpg",
     "Can Tho cathedral: a pale apricot-yellow church facade with white trim, a stepped gable topped by a white cross and"
     " a round window, a tall arched brown wooden door, small white pinnacles at the corners and a statue niche; on the"
     " LEFT a separate tall grey concrete bell tower shaped like a tripod of slanted legs with a round flat disc platform"
     " halfway up and a slim cross on top; leave out lamps and potted trees"),
    # thấp rộng
    ("cho-co-can-tho", "File:Can Tho's market.jpg",
     "the old Can Tho market hall on the riverbank: a long cream-white building with low orange-red tiled hip roofs,"
     " a big central gable end facing forward with a large fan-shaped window of thin vertical slats, smaller gabled"
     " wings on both sides, a row of white pillars along an open ground-floor arcade; leave out the boats and people"),
    ("nha-co-binh-thuy", "File:Nha co Binh Thuy 1.jpg",
     "the Binh Thuy ancient house: a long one-storey French-Vietnamese villa, cream-yellow walls with pink and white"
     " plaster ornaments, a row of tall arched windows and doors with dark green wooden shutters and iron fanlights,"
     " a low dark brown tiled roof with a white lace-like ridge, a curving white balustraded double staircase at the"
     " front, big grey stone flower pots; leave out the plants"),
    ("bao-tang-can-tho", "File:Can Tho Museum.jpg",
     "the Can Tho Museum: a white three-storey building with a grand portico of six tall slim white Roman columns"
     " holding a wide triangular pediment filled with carved white relief, wide grey steps up to three tall dark wooden"
     " arched doors, long balconies on the side wings; leave out the flag, signs and the hotel behind"),
    ("chua-ong", "File:Chùa Ông Cần Thơ.jpg",
     "the Ong pagoda (Quang Trieu Cantonese assembly hall): a low wide Chinese temple front, red-brick walls and square"
     " red-and-white brick gate pillars, a jade-green glazed tile roof with a long ridge crowded with colourful ceramic"
     " figurines and two small dragons, blue and green painted friezes under the eaves, a red wooden central door with a"
     " gold plaque and two red lanterns, lower green-roofed side wings; turn the Chinese name board into a blank red panel"),
    ("cho-noi-cai-rang", "File:Cai Rang Floating Market 2.jpg",
     "a Cai Rang floating market wholesale boat: a long low wooden cargo boat with a dark tarred hull and car tyres hung"
     " along its side, a green-and-blue painted wooden cabin at the stern under a dark canvas awning, the open deck"
     " piled high with a mound of striped green watermelons; add one tall thin bamboo 'beo' pole standing at the bow"
     " with a watermelon, a pumpkin and a bunch of bananas hanging from its top, as the boats there advertise their"
     " goods; draw it floating on a strip of brown river water, no people"),
    # tượng
    ("tuong-bac-ninh-kieu", "File:Công viên Bến Ninh Kiều, Cần Thơ (tượng Bác Hồ), ngày 23 tháng 5 năm 2014 (1).jpg",
     "the Ho Chi Minh statue at Ninh Kieu wharf: a tall dark bronze standing figure of an old man in a long open jacket,"
     " right arm raised high in a waving greeting, on a tall square dark red granite pedestal; leave out the sky and lamps"),
]

NOTES = (
    "Cần Thơ: 10 địa danh thật có ảnh Commons đã soát. Chợ nổi Cái Răng: không tìm được ảnh tự do thấy rõ cây bẹo, dùng"
    " ảnh ghe chở dưa hấu (Cai Rang Floating Market 2.jpg) và GHI THÊM cây bẹo trong mô tả (cây bẹo là đặc trưng thật"
    " của chợ). Bỏ: Victoria Can Tho Resort (ảnh chỉ có hồ bơi ban đêm), đình Bình Thủy / Long Tuyền cổ miếu (ảnh xa,"
    " bị cây che; lại thêm công trình tâm linh), chùa Nam Nhã (giống nhà cổ Bình Thủy), cầu đi bộ Ninh Kiều và cầu Cần"
    " Thơ (cầu dài -> cảnh xa). Tâm linh = 4: chùa Ông, nhà thờ chính tòa, lầu chuông Trúc Lâm, chùa Munirensay."
    " LƯU Ý TRÙNG: bánh cống cũng có trong draft soc-trang.py — một bên phải bỏ (đã tránh nhà máy xay lúa vì Sóc Trăng"
    " có). Đờn ca tài tử là chung Nam Bộ, nếu Bạc Liêu dùng thì bỏ ở đây."
)

NOTES += " | 18/11: doi mon trung trong vung: xe-loi, don-ca-tai-tu, sap-trai-cay, ca-loc-nuong-trui"
