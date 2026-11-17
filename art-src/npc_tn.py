"""NPC bản địa vùng Tây Nguyên: mỗi tỉnh 4 người mặc trang phục / làm việc đặc trưng (người dùng 16/11/2026:
"4 npc, 3 thợ xây"). Dân tộc đúng nơi sinh sống: Ba Na, Xơ Đăng (Kon Tum), Gia Rai (Gia Lai), Ê Đê (Đắk Lắk),
M'Nông (Đắk Nông, Đắk Lắk), K'Ho (Lâm Đồng).

Mỗi NPC: (id, tên, "File:..." ảnh Wikimedia đã soát bằng mắt hoặc None, mô tả tiếng Anh, cao, rộng, [câu nói]).
- Có ảnh: trang phục / con vật / đồ nghề đặc trưng phải giống ảnh.
- None: chỉ dùng cho đồ thường ngày (áo khoác, nón lá, mũ len...) không cần kiểm chứng.
Câu nói là sự thật về tỉnh (đừng bịa) hoặc lời rao / chào hỏi.
Cao / rộng là đơn vị logic của game (cư dân cao 13).
"""

NPCS = {
    "kon-tum": [
        ("gui-ba-na", "Cô gái Ba Na đeo gùi",
         "File:Harvest basket, Ba-na, Kon Tum, 1998 - Vietnamese Women's Museum - Hanoi, Vietnam - DSC04231.JPG",
         "a Ba Na woman walking, plain dark blouse and dark wrap skirt, carrying on her back by two shoulder straps the "
         "tall tapering woven bamboo harvest basket (gui) from the photo: narrow round base, wide open mouth, natural "
         "bamboo color with dark woven bands", 15, 14,
         ["Đi rẫy về rồi đây!", "Cái gùi này đan bằng tre, đeo lên lưng mà đi rẫy."]),
        ("xo-dang", "Thiếu nữ Xơ Đăng", "File:Trang phuc Xo Dang.jpg",
         "a young Xo Dang woman wearing exactly the traditional costume shown on the museum mannequin in the photo "
         "(copy its colors, stripes and cut), standing and smiling", 15, 12,
         ["Chào khách đến Kon Tum!", "Người Xơ Đăng sống nhiều ở Kon Tum."]),
        ("cong-chieng", "Người đánh cồng chiêng", "File:Tay Nguyen gongs.JPG",
         "a man in a simple dark indigo shirt and dark trousers holding up by its cord one bronze bossed gong like the "
         "gongs in the photo (round, dark bronze, raised knob in the center) and striking it with a padded stick", 15, 16,
         ["Nghe tiếng cồng chiêng là biết có lễ hội!", "Không gian văn hóa cồng chiêng Tây Nguyên là di sản của nhân loại."]),
        ("sam-ngoc-linh", "Người trồng sâm Ngọc Linh", None,
         "a farmer in a warm brown jacket and knitted cap walking with a small woven basket at the hip, holding a little "
         "ginseng plant with a few palm-shaped green leaves and a tiny cluster of red berries", 15, 14,
         ["Sâm Ngọc Linh mọc trên núi cao lắm đấy!", "Núi Ngọc Linh cao nhất Tây Nguyên."]),
    ],
    "gia-lai": [
        ("dan-gia-rai", "Nghệ nhân đàn Gia Rai", "File:Jarai man playing the traditional string instument.jpg",
         "a Jarai man sitting cross-legged on the ground playing the long bamboo-tube string instrument held upright "
         "against his chest exactly as in the photo, dark navy shirt and dark trousers", 13, 14,
         ["Nghe một bài đàn của người Gia Rai nhé!", "Tiếng đàn tre vang khắp buôn làng."]),
        ("nong-dan-gia-rai", "Chị nông dân Gia Rai", "File:Jarai Farmer.jpg",
         "a Jarai farmer woman as in the photo: colorful patterned blouse, dark skirt, head scarf, a woven bamboo basket "
         "(gui) on her back, walking through tall grass (draw only the woman and her basket)", 15, 14,
         ["Mùa này lên rẫy cắt cỏ đây!", "Chào khách ghé Gia Lai!"]),
        ("hai-tieu", "Người hái tiêu", None,
         "a farmer in a long-sleeved work shirt, conical hat and cloth face mask, standing on a short bamboo ladder "
         "picking clusters of small green and red pepper berries into a cloth bag at the hip", 15, 14,
         ["Tiêu chín đỏ rồi, hái nhanh thôi!", "Gia Lai trồng nhiều hồ tiêu và cà phê."]),
        ("hai-che", "Cô hái chè Biển Hồ", None,
         "a young woman tea picker in a wide-brimmed hat, long-sleeved shirt and gloves, carrying a big woven basket of "
         "fresh green tea leaves on her back", 15, 14,
         ["Chè Biển Hồ thơm lắm!", "Đồi chè Biển Hồ nằm ngay gần Pleiku."]),
    ],
    "dak-lak": [
        ("thieu-nu-e-de", "Thiếu nữ Ê Đê", "File:The young child people of Ede.jpg",
         "an Ede woman wearing the traditional costume of the woman in the photo: black blouse and long black wrap skirt "
         "with narrow red and white woven stripes at the hem, hair tied back, holding a small woven bamboo basket "
         "(draw only her, no child)", 15, 14,
         ["Mời khách vào nhà dài uống ly cà phê!", "Người Ê Đê ở nhà dài sàn gỗ."]),
        ("hai-ca-phe", "Người hái cà phê", "File:The papoose of people Ede.jpg",
         "a coffee picker woman with a conical hat and long-sleeved shirt, carrying on her back the woven bamboo Ede "
         "basket from the photo (wide round mouth, square foot, carried by straps) filled with bright red coffee cherries", 15, 14,
         ["Cà phê chín đỏ cả đồi rồi!", "Buôn Ma Thuột được gọi là thủ phủ cà phê."]),
        ("quan-tuong", "Quản tượng Buôn Đôn", "File:DKoehl Buon Don Mnong elephant blessing ceremony2 2012.jpg",
         "a Mnong mahout in the striped dark woven vest from the photo standing beside a big grey Asian elephant and "
         "patting its trunk, as in the photo (draw only the man and the elephant)", 15, 30,
         ["Voi nhà tôi hiền lắm!", "Buôn Đôn nổi tiếng với nghề săn bắt và thuần dưỡng voi xưa."]),
        ("dan-bro", "Người chơi đàn Brố", "File:Musical instrument Bro of Ede people.JPG",
         "an Ede man in a dark shirt sitting and playing the Bro from the photo: a long thin wooden stick zither with a "
         "round gourd resonator pressed against his chest", 13, 16,
         ["Đàn Brố của người Ê Đê chỉ có vài dây thôi.", "Ngồi nghe một bài đàn đã nhé!"]),
    ],
    "dak-nong": [
        ("me-m-nong", "Mẹ M'Nông đeo gùi", "File:MNong people.jpg",
         "a Mnong mother as the woman in the photo: long dark wrap skirt, colorful blouse, a woven bamboo basket on her "
         "back and a baby carried in a cloth sling at her side", 15, 16,
         ["Chào khách đến buôn M'Nông!", "Người M'Nông sống nhiều ở Đắk Nông."]),
        ("chang-trai-m-nong", "Chàng trai M'Nông", "File:DKoehl Buon Don Mnong elephant blessing ceremony 2012.jpg",
         "a Mnong man in the festival costume from the photo: bare chest, loincloth, red headband, holding a long "
         "spear-like staff upright, exactly as the man in the photo", 15, 14,
         ["Hôm nay buôn làng có lễ hội!", "Người M'Nông giỏi thuần voi từ xưa."]),
        ("mac-ca", "Người trồng mắc ca", None,
         "a farmer in a plain work shirt and cap carrying a cloth sack, holding up a handful of round brown macadamia "
         "nuts in green husks", 15, 14,
         ["Mắc ca nứt vỏ ăn béo lắm!", "Đắk Nông trồng nhiều mắc ca."]),
        ("dia-chat", "Hướng dẫn viên hang động", None,
         "a cave guide in a khaki shirt and trousers, yellow safety helmet with a headlamp, backpack and a coiled rope on "
         "one shoulder", 15, 12,
         ["Đắk Nông có công viên địa chất toàn cầu UNESCO.", "Theo tôi vào xem hang núi lửa nhé!"]),
    ],
    "lam-dong": [
        ("co-gai-k-ho", "Cô gái K'Ho", "File:K'ho Nop people.jpg",
         "a K'Ho woman like the women in the photo: dark blouse with woven trim, dark wrap skirt, colorful red patterned "
         "head wrap, carrying a woven basket on her back", 15, 14,
         ["Chào khách lên Lâm Đồng!", "Người K'Ho sống nhiều ở Lâm Đồng."]),
        ("det-k-ho", "Nghệ nhân dệt K'Ho",
         "File:Back loom, Co-ho, Lat, Lac Duong, Lam Dong, 1994 - Vietnamese Women's Museum - Hanoi, Vietnam - DSC04306.JPG",
         "a K'Ho woman sitting on the ground with legs stretched out, weaving on the back-strap loom from the photo "
         "(wooden bars, many thin sticks, a strip of dark cloth with colorful red, yellow and blue patterns)", 13, 22,
         ["Dệt một tấm thổ cẩm mất nhiều ngày lắm.", "Thổ cẩm K'Ho dệt bằng khung dệt đeo lưng."]),
        ("ban-dau", "Cô bán dâu tây", "File:Da Lat 1212-0793.jpg",
         "a market woman as in the photo: conical hat, grey hooded jacket, crouching beside a red plastic basin heaped "
         "with fresh red strawberries and a small scale", 13, 18,
         ["Dâu tây Đà Lạt ngọt lắm, mua đi!", "Đà Lạt mát quanh năm nên trồng được dâu."]),
        ("trong-hoa", "Người trồng hoa", None,
         "a flower farmer in a warm padded jacket and knitted hat carrying a big armful of colorful flowers (yellow, "
         "purple and white) wrapped in newspaper", 15, 16,
         ["Hoa vừa cắt sáng nay đây!", "Đà Lạt được gọi là thành phố ngàn hoa."]),
    ],
}
