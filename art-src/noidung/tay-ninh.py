"""Ban nhap noi dung + dia danh that cho Tay Ninh (Dong Nam Bo). Anh da soat bang mat tren preview_refs."""

R = "real"
FREE = "a free-standing object with NO background and NO rectangular frame"

PROVINCE = {
    "id": "tay-ninh", "en": "TAY NINH province (the Cao Dai Holy See and its dragon gates, Ba Den mountain with its pagoda, giant bronze Bodhisattva statue and cable car, Moc Bai border gate, Trang Bang dew-dried rice paper, shrimp salt, sugarcane and cassava fields, Dau Tieng lake)",
    "palette": "Cao Dai temple colors: bright ochre-yellow and sky blue with pink and white trim, against dusty red laterite earth, sugarcane green and the dark blue-grey silhouette of Ba Den mountain",
    "ground": {"type": "village", "path": "#b9774d", "pathDk": "#985a36", "grass": "#78ad55"},
    "back": [
        ("nha-may-duong", "Nhà máy đường", 30, 30, "a sugar mill: a big corrugated-metal factory hall with two tall chimneys, a conveyor belt and a mountain of cut sugarcane stalks beside it"),
        ("ga-cap-treo", "Ga cáp treo Bà Đen", 24, 32, "the Ba Den mountain cable car station", R),
        ("chua-ba", "Chùa Bà núi Bà Đen", 30, 30, "the Linh Son Tien Thach pagoda on Ba Den mountain", R),
        ("tuong-phat-ba", "Tượng Phật Bà Tây Bổ Đà Sơn", 46, 18, "the giant bronze Tay Bo Da Son Bodhisattva statue on top of Ba Den mountain", R),
        ("bieu-tuong-moc-bai", "Biểu tượng cửa khẩu Mộc Bài", 40, 14, "the Moc Bai border gate monument column", R),
        ("cong-toa-thanh", "Cổng chính Tòa Thánh", 28, 32, "the main gate of the Cao Dai Holy See with two dragons", R),
        ("toa-thanh", "Tòa Thánh Cao Đài", 44, 32, "the Cao Dai Holy See of Tay Ninh", R),
        ("cho-long-hoa", "Chợ Long Hoa", 24, 32, "Long Hoa market", R),
        ("cua-khau-moc-bai", "Cửa khẩu Mộc Bài", 26, 32, "the Moc Bai international border gate building", R),
        ("nha-nghi-ba-den", "Trạm dừng chân núi Bà Đen", 24, 30, "a two-storey hillside rest house with a red tile roof, an outside staircase and a terrace with potted plants, on a stone base"),
        ("lo-banh-trang", "Lò bánh tráng", 22, 30, "a rice-paper workshop: an open brick shed with a steaming cloth-covered pot over a wood fire and stacks of round rice papers"),
        ("cong-thuy-loi", "Cống thủy lợi kênh Đông", 22, 30, "a concrete irrigation sluice gate across a canal: square concrete piers, steel gates with big hand-wheels on top and water gushing through, as " + FREE),
        ("xuong-bot-mi", "Xưởng bột khoai mì", 30, 30, "a cassava starch factory: a tall steel drying tower and silo, a long tin-roofed shed and a wide yard of white starch drying in the sun"),
    ],
    "front": [
        ("banh-trang-phoi", "Bánh tráng phơi sương", 14, 26, "Trang Bang dew-dried rice papers: slanted woven bamboo racks covered in round white rice papers drying in the open air"),
        ("banh-canh", "Bánh canh Trảng Bàng", 14, 22, "a street stall of thick-noodle soup with boiled pork leg: a big steaming pot, bowls and a basket of many fresh herbs"),
        ("muoi-tom", "Muối tôm", 12, 18, "rows of small jars and bags of bright orange-red Tay Ninh shrimp salt on a little wooden stand"),
        ("mang-cau", "Mãng cầu Bà Đen", 12, 16, "a woven basket piled with bumpy green custard apples, one split open showing white flesh"),
        ("xe-cho-mia", "Xe tải chở mía", 16, 28, "an old blue farm truck piled high with long sugarcane stalks tied with rope, facing right"),
        ("bo-to", "Bò tơ nướng", 12, 20, "a small charcoal grill with slices of young veal, a plate of rice paper, herbs and a dipping bowl"),
        ("can-cu-tw-cuc", "Căn cứ Trung ương Cục", 18, 28, "the thatched huts of the Central Office for South Vietnam base", R),
        ("khoai-mi", "Đống khoai mì", 12, 22, "a heap of freshly dug brown cassava roots on a woven mat with a hoe"),
        ("vo-ca", "Vó cá hồ Dầu Tiếng", 18, 24, "a square fishing lift net hung from crossed bamboo poles over shallow lake water, as " + FREE),
        ("banh-trang-cuon", "Bánh tráng cuốn thịt luộc", 10, 20, "a plate of soft rice-paper rolls with sliced boiled pork, a bunch of wild greens and a bowl of fish sauce"),
        ("chuong-bo", "Chuồng bò tơ", 16, 24, "a simple open cattle shed with a tin roof and two young cows eating straw"),
        ("may-cay", "Máy cày", 14, 24, "a small red two-wheel tractor ploughing reddish soil, facing right"),
    ],
    "backdrop": [
        ("nui-ba-den", 30, 46, "a single tall cone-shaped mountain rising alone from the flat plain, dark blue-green forest with grey granite boulders, a cloud at its summit"),
        ("ho-dau-tieng", 12, 46, "a very wide calm lake with flooded trees standing in the water"),
        ("cap-treo-xa", 24, 46, "a long cable car line climbing a mountain slope on tall white pylons with small red gondolas"),
        ("song-vam-co", 12, 46, "a slow winding brown river between low green banks"),
        ("rung-xa-mat", 22, 44, "a far flat lowland forest with tall dipterocarp trees"),
        ("dong-mia-xa", 14, 46, "far fields of tall green sugarcane"),
        ("kenh-dong", 10, 46, "a long straight irrigation canal with a small concrete bridge"),
        ("nui-heo-phung", 18, 44, "two small low rocky hills side by side"),
        ("may-tn", 12, 46, "white tropical clouds over the plain"),
    ],
}

LANDMARKS = [
    ("toa-thanh", "File:Cao Dai Holy See, Tay Ninh.jpg",
     "the Cao Dai Holy See of Tay Ninh, front view: a long ornate temple facade painted bright ochre-yellow with sky-blue,"
     " pink and white trim; two tall square towers, one at each side of the front, each four tiers high with rows of small"
     " arched windows and topped by a small curved pagoda-style roof; between them a lower central porch with a balcony"
     " and an arched entrance, a large painted eye inside a triangle above it, and blue colonnades along the nave behind;"
     " leave out the people and trees in front"),
    ("cong-toa-thanh", "File:Cao Dai Holy See, main entrance.jpg",
     "the main gate of the Cao Dai Holy See: a wide ceremonial gateway of three openings on square cream pillars painted"
     " with red vertical bands, a broad flat roof with upturned grey-blue eaves, a blue name board (leave it blank), and"
     " on top two big green-and-gold dragons facing each other around a central globe on a lotus; blue iron gates"),
    ("chua-ba", "File:Chùa Linh Sơn Tiên Thạch - Hòa Thành - Núi Bà Đen - Tây Ninh (1).jpg",
     "the Linh Son Tien Thach pagoda (Chua Ba) on Ba Den mountain, front view: a two-storey hall with red-pink walls and"
     " white columns, two stacked roofs of red-brown tiles with sharply upturned golden corners and golden dragons on the"
     " ridges, ornate cream-and-gold trim; leave out the prayer flags, people and vendors"),
    ("tuong-phat-ba", "File:Tay Bo Da Son Buddha statue sunset Ba Den Mountain Tay Ninh Vietnam.jpg",
     "the Tay Bo Da Son Bodhisattva statue on the summit of Ba Den mountain: a colossal dark bronze standing figure seen"
     " from the side, wearing a tall ornate pointed crown and long flowing robes, one hand raised holding a small vase,"
     " on a plain stone pedestal; draw only the statue, no sky or clouds"),
    ("ga-cap-treo", "File:Ba Den Station.jpg",
     "the Ba Den cable car base station: a wide modern building with a dramatic orange-yellow swooping roof that rises to a"
     " sharp upturned point at the right end, a long glass front with dark blue window bands, white-grey lower walls and"
     " a row of glass entrance doors; turn the name lettering into a blank panel"),
    ("bieu-tuong-moc-bai", "File:Bieu tuong Cua Khau Moc Bai-Lợi Thuận, Bến Cầu, Tây Ninh, Việt Nam - panoramio.jpg",
     "the Moc Bai border gate monument: a single very tall slim grey stone column on a stepped square base, topped by a"
     " large round white emblem shaped like a wheel with a flower-like rim"),
    ("cua-khau-moc-bai", "File:Moc Bai Border 2.JPG",
     "the Moc Bai international border gate building: a symmetrical modern beige-brown building with a central glass"
     " block, two outer wings whose thick white roofs sweep up into huge curved horn-like tips at both ends, a national"
     " emblem in the centre, a row of glass doors; leave out the signs"),
    ("cho-long-hoa", "File:Chợ Long Hoa.jpg",
     "Long Hoa market: a long low two-storey market hall with a white facade and pale teal-green bands, rows of small"
     " windows, a taller central entrance block with a big blank sign panel, a tin awning running along the ground floor;"
     " leave out the parked motorbikes and people"),
    ("can-cu-tw-cuc", "File:Nguyenvanlinh-twcucmiennam.png",
     "a hut of the Central Office for South Vietnam jungle base: a low open-sided shelter on wooden posts with a thick"
     " shaggy thatched roof of dried leaves, half-height walls of rough wooden planks and a plain wooden table inside;"
     " leave out the sign board and the forest"),
]

NOTES = (
    "Bo: thap Chot Mat, thap Binh Thanh (Commons khong co anh / tim ra noi khac), Thien Lam tu Go Ken (khong co anh), "
    "nha tho Tay Ninh (tim ra ban ve thanh co), Dien tho Phat Mau (chi co anh cong bi nguoi dung che), cap treo "
    "Ba Den chi co anh chup tu trong cabin -> dung ga cap treo + cap treo o canh xa. Ho Dau Tieng chi lam canh xa. "
    "4 cong trinh tam linh: Toa Thanh, cong chinh Toa Thanh, chua Ba, tuong Phat Ba. "
    "Can kiem lai: anh Bao tang nui Ba Den (dang nha giong chua, ten file ghi bao tang); can cu TW Cuc la anh png nho."
)

NOTES += " | 18/11: bo bao-tang-ba-den (anh trong nhu chua, khong xac nhan duoc la bao tang) -> tram dung chan khong ten"

NOTES += " | 18/11: bieu-tuong-moc-bai, cho-long-hoa chi co anh Commons (dang bi chan) -> cho"
