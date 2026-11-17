"""NPC bản địa vùng Đông Nam Bộ: mỗi tỉnh 4 người mặc trang phục / làm nghề đặc trưng (người dùng 16/11/2026:
"4 npc, 3 thợ xây" → mỗi tỉnh 4 NPC bản địa, vẽ theo ảnh thật).

Mỗi NPC: (id, tên, "File:..." ảnh Wikimedia đã soát bằng mắt hoặc None, mô tả tiếng Anh, cao, rộng, [câu nói]).
- Có ảnh: trang phục / con vật / đồ nghề đặc trưng phải giống ảnh.
- None: chỉ dùng cho đồ thường ngày (nón lá, áo lao động, đồng phục...) không cần kiểm chứng.
Câu nói là sự thật về tỉnh (đừng bịa) hoặc lời rao / chào hỏi.
Cao / rộng là đơn vị logic của game (cư dân cao 13).
"""

NPCS = {
    "binh-phuoc": [
        ("nong-dan-dieu", "Nông dân trồng điều", "File:Anacardium occidentale from Margarita island.jpg",
         "a farmer woman in a conical hat, long-sleeved floral blouse and dark trousers, carrying a woven bamboo basket "
         "heaped with ripe cashew fruits: bright red-orange pear-shaped cashew apples each with the grey kidney-shaped nut "
         "hanging below, exactly like the fruit in the photo", 15, 16,
         ["Bình Phước là thủ phủ cây điều của cả nước.", "Trái điều chín đỏ, hạt treo bên dưới đó!"]),
        ("cao-mu", "Công nhân cạo mủ cao su", "File:Vietnam - Harvesting natural rubber.jpg",
         "a rubber tapper in a dark long-sleeved shirt, cloth face scarf and a small headlamp on a cap, holding a curved "
         "tapping knife in one hand and a bucket of white latex in the other; the little latex cup is like the one on the "
         "tapped tree in the photo (draw no tree, just the person)", 15, 14,
         ["Cạo mủ phải dậy từ lúc trời còn tối.", "Rừng cao su phủ xanh đất đỏ Bình Phước."]),
        ("bien-phong", "Chiến sĩ biên phòng", None,
         "a young border guard in an olive-green uniform with a green pith helmet bearing a red star badge, standing at "
         "attention, binoculars hanging on his chest", 15, 12,
         ["Bình Phước có đường biên giới giáp Campuchia.", "Chào bạn, chúc một ngày bình an!"]),
        ("ban-hat-dieu", "Người bán hạt điều rang", None,
         "an old woman in a plain blouse and checked scarf sitting on a tiny stool beside a big flat round tray of roasted "
         "cashew nuts still in their thin brown skins, scooping some into a small paper bag", 13, 20,
         ["Hạt điều rang muối đây, giòn béo lắm!", "Mua về làm quà cho cả nhà nhé!"]),
    ],
    "tay-ninh": [
        ("tin-do-cao-dai", "Tín đồ Cao Đài", "File:The Cao Đài Tây Ninh Holy See (12162576046).jpg",
         "an elderly Cao Dai follower exactly as in the photo: all-white long tunic (ao dai) over white trousers, short grey "
         "hair, sitting cross-legged in prayer with hands resting on his knees (draw no temple, just the man)", 13, 14,
         ["Tòa Thánh Tây Ninh là trung tâm của đạo Cao Đài.", "Chào bạn, mời vào thăm Tòa Thánh."]),
        ("banh-trang", "Người phơi bánh tráng", "File:Handmade rice paper wrappers drying on bamboo mats.jpg",
         "a woman in a conical hat and a flowered blouse carrying a woven bamboo drying rack covered with thin round white "
         "rice-paper sheets, the rack and sheets look like the photo", 15, 22,
         ["Bánh tráng phơi sương Trảng Bàng cuốn thịt luộc là ngon nhất!", "Bánh phơi nắng rồi phơi sương đêm nên mềm dẻo."]),
        ("muoi-tom", "Người bán muối tôm", None,
         "a cheerful woman in a conical hat and a light blouse standing behind a small wooden stand with rows of clear plastic "
         "jars filled with orange-red shrimp salt (muoi tom), holding one jar up", 15, 18,
         ["Muối tôm Tây Ninh đây, chấm trái cây là hết ý!", "Cay cay, mặn mặn, thơm mùi tôm!"]),
        ("mang-cau", "Người bán mãng cầu Bà Đen", None,
         "a man in a straw hat and short-sleeved shirt carrying two baskets on a shoulder pole, both heaped with green "
         "lumpy round sugar apples (custard apples) with bumpy scale-like skin", 15, 24,
         ["Mãng cầu Bà Đen ngọt lịm đây!", "Núi Bà Đen là ngọn núi cao nhất Nam Bộ."]),
    ],
    "binh-duong": [
        ("gom-lai-thieu", "Thợ gốm Lái Thiêu", "File:Saigon Lai Thieu Ceramic (9997303916).jpg",
         "a potter woman in a work apron over a simple blouse, hair tied back, holding up a white ceramic plate painted "
         "with a pink flower and green leaves inside a blue rim, the plate exactly like the one in the photo", 15, 14,
         ["Gốm Lái Thiêu vẽ hoa lá rất dân dã.", "Chén dĩa này nặn và vẽ bằng tay đó!"]),
        ("son-mai", "Thợ sơn mài", "File:Hanoi-Atelier de peinture sur laque (1).jpg",
         "a young lacquer painter in a blue polo shirt seated at a low work table, painting a small glossy black lacquer "
         "panel with bright colors using a fine brush, little pots of lacquer beside him, as in the photo", 13, 20,
         ["Làng sơn mài Tương Bình Hiệp có từ lâu đời.", "Sơn mài phải mài đi mài lại nhiều lần mới bóng."]),
        ("mang-cut", "Người bán măng cụt", "File:Mangosteen Basket.jpg",
         "a woman in a conical hat and a flowered blouse holding a woven basket full of round dark purple mangosteens with "
         "green caps, like the fruit in the photo", 15, 16,
         ["Măng cụt Lái Thiêu ngọt thanh đây!", "Vườn trái cây Lái Thiêu nổi tiếng từ xưa."]),
        ("cong-nhan", "Công nhân khu công nghiệp", None,
         "a young factory worker in a light blue uniform shirt with a name badge, dark trousers and a blue cap, carrying a "
         "lunch box", 15, 12,
         ["Bình Dương có rất nhiều khu công nghiệp.", "Tan ca rồi, về nhà nghỉ thôi!"]),
    ],
    "dong-nai": [
        ("kiem-lam", "Kiểm lâm Cát Tiên", None,
         "a forest ranger in an olive-green uniform shirt and trousers, a soft wide-brim green jungle hat, high rubber boots, "
         "binoculars on his chest and a small backpack", 15, 14,
         ["Vườn quốc gia Cát Tiên giữ một vùng rừng nhiệt đới lớn.", "Vào rừng nhớ đi theo lối mòn nhé!"]),
        ("gom-bien-hoa", "Thợ gốm Biên Hòa", "File:Bảo tàng Mỹ thuật Tp (Đồ gốm Biên Hòa, chiếc bình gốm họa hình con ngựa).jpg",
         "a potter man in a plain work shirt, apron and rolled-up trousers holding a round-bellied cream ceramic vase with a "
         "dark blue band and a painted dark blue horse, exactly like the vase in the photo", 15, 14,
         ["Trường Mỹ nghệ Biên Hòa dạy làm gốm từ năm 1903.", "Bình này vẽ con ngựa bằng tay đó!"]),
        ("buoi", "Người bán bưởi Tân Triều", "File:Pomelos am Baum Vietnam.JPG",
         "a woman in a conical hat and a long-sleeved blouse carrying a big woven basket of large round green pomelos with "
         "a few leaves, like the pomelos in the photo", 15, 16,
         ["Bưởi Tân Triều ở Biên Hòa ngọt thanh, mọng nước.", "Mua bưởi về cúng Tết nha!"]),
        ("chom-chom", "Người bán chôm chôm Long Khánh", "File:Qua-chom-chom-viet-nam-tuoi.jpg",
         "a young man in a baseball cap and a short-sleeved shirt holding up bunches of hairy bright red rambutans, with a "
         "basket full of them at his feet, the fruit look like the photo", 15, 18,
         ["Chôm chôm Long Khánh chín đỏ rồi đây!", "Long Khánh là xứ trái cây miền Đông."]),
    ],
    "tp-hcm": [
        ("xe-om", "Bác xe ôm", "File:Bác xe ôm ở Chợ lớn Sài gòn (Explored ^38) A Motorcycle Taxi rider in Chinatown Sai gon Viet Nam - Flickr - Tri Nguyen , P h o t o g r a p h y.jpg",
         "an old motorcycle-taxi driver exactly as in the photo: flat cap, short-sleeved shirt, sitting sideways on his small "
         "motorbike parked at the curb, waiting for customers (draw only the man and his motorbike)", 13, 30,
         ["Xe ôm không? Đi đâu chú chở!", "Chợ Lớn là khu người Hoa lâu đời của Sài Gòn."]),
        ("banh-mi", "Cô bán bánh mì", "File:Bánh-mì - Phương-thảo.jpg",
         "a woman vendor in a cap and an apron standing beside a small stainless-steel street cart with a glass case full of "
         "baguettes on top, like the cart in the photo", 15, 24,
         ["Bánh mì nóng giòn đây!", "Bánh mì Sài Gòn đủ thứ nhân, ăn là ghiền."]),
        ("ca-phe-vot", "Người pha cà phê vợt", "File:Making net-filter coffee at Cheo Leo Café, Ho Chi Minh City.jpg",
         "an old man in a short-sleeved shirt lifting a long cloth coffee sock filter on a wire handle out of a dented "
         "aluminium kettle, a small charcoal stove beside him, exactly like the coffee tools in the photo", 15, 18,
         ["Cà phê vợt pha bằng túi vải như cái vợt.", "Ngồi đây uống ly cà phê sữa đá nha!"]),
        ("hu-tieu-go", "Cậu bé hủ tiếu gõ", None,
         "a boy in a T-shirt and shorts with flip-flops, knocking two short bamboo sticks together to call customers, a tray "
         "with a bowl of noodle soup in his other hand", 15, 12,
         ["Lốc cốc! Hủ tiếu gõ đây!", "Đêm Sài Gòn nghe tiếng gõ là biết hủ tiếu tới."]),
    ],
    "ba-ria-vung-tau": [
        ("ngu-dan", "Ngư dân Vũng Tàu", None,
         "a sun-tanned fisherman in a faded long-sleeved shirt, a cloth wrapped around his head under a worn cap, trousers "
         "rolled up, carrying a round woven bamboo basket boat (thung chai) on his back", 15, 18,
         ["Mới về bờ, cá còn tươi rói đây!", "Biển Vũng Tàu sáng nào cũng nhộn nhịp ghe thuyền."]),
        ("dau-khi", "Kỹ sư dầu khí", None,
         "an offshore oil worker in a bright orange coverall with reflective stripes, a white hard hat and safety gloves, "
         "holding a big wrench", 15, 12,
         ["Vũng Tàu là thủ phủ dầu khí của Việt Nam.", "Mỏ Bạch Hổ nằm ngoài khơi Vũng Tàu."]),
        ("banh-khot", "Cô bán bánh khọt", "File:Bánh khọt trên khuôn.jpg",
         "a woman in a conical hat and a flowered blouse sitting on a low stool before a round cast-iron mold with small "
         "cups over a charcoal stove, the little golden crispy cakes topped with shrimp look like the photo", 13, 22,
         ["Bánh khọt Vũng Tàu giòn rụm đây!", "Ăn kèm rau sống với nước mắm chua ngọt nha!"]),
        ("rua-bien", "Người bảo vệ rùa biển", None,
         "a young national park staff member in a green park T-shirt, cap and shorts, carrying a small woven basket of "
         "baby sea turtles to release to the sea", 15, 14,
         ["Rùa biển lên bãi Côn Đảo đẻ trứng mỗi mùa hè.", "Thả rùa con về biển nào!"]),
    ],
}
