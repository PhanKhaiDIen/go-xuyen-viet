"""NPC bản địa vùng Duyên hải Nam Trung Bộ: mỗi tỉnh 4 người mặc trang phục / làm việc đặc trưng (người dùng
16/11/2026: "4 npc, 3 thợ xây"). Người Chăm ở Ninh Thuận, Bình Thuận; người Raglai ở Khánh Hòa.

Mỗi NPC: (id, tên, "File:..." ảnh Wikimedia đã soát bằng mắt hoặc None, mô tả tiếng Anh, cao, rộng, [câu nói]).
- Có ảnh: trang phục / con vật / đồ nghề đặc trưng phải giống ảnh.
- None: chỉ dùng cho đồ thường ngày (nón lá, áo lao động, đồ cứu hộ...) không cần kiểm chứng.
Câu nói là sự thật về tỉnh (đừng bịa) hoặc lời rao / chào hỏi.
Cao / rộng là đơn vị logic của game (cư dân cao 13).
"""

NPCS = {
    "da-nang": [
        ("thung-chai", "Ngư dân thúng chai", "File:Da-Nang Vietnam Coracles-02.jpg",
         "a fisherman in a conical hat, long-sleeved shirt and rolled-up trousers sitting in a round woven bamboo basket "
         "boat (thung chai) like the one in the photo: dark tarred hull with a white painted number, paddling with one "
         "oar (draw the boat without water)", 13, 22,
         ["Thúng chai tròn vậy mà không lật đâu!", "Sáng sớm ra khơi, trưa về bán cá."]),
        ("mi-quang", "Cô bán mì Quảng", "File:Mì Quảng, Da Nang, Vietnam.jpg",
         "a woman vendor in a conical hat and flowered blouse holding out a bowl of mi Quang like the photo: wide yellow "
         "rice noodles, a little broth, meat, peanuts and herbs, with a round sesame rice cracker on top", 15, 16,
         ["Mì Quảng đây, ăn với bánh tráng mè nè!", "Mì Quảng là món quen của người Quảng Nam, Đà Nẵng."]),
        ("cuu-ho", "Nhân viên cứu hộ biển", None,
         "a beach lifeguard in a red T-shirt and red shorts, white sun hat, whistle around the neck, holding an orange "
         "rescue float under one arm", 15, 14,
         ["Tắm biển nhớ bơi trong vùng có cờ nhé!", "Biển Mỹ Khê ở Đà Nẵng cát trắng, sóng êm."]),
        ("tho-da", "Thợ đá Non Nước", None,
         "a stone carver in a dusty grey work shirt, cloth face mask and cap, sitting on a low stool tapping with a hammer "
         "and chisel on a small white marble lion statue", 13, 18,
         ["Làng đá Non Nước nằm dưới chân Ngũ Hành Sơn.", "Đục từng nhát mới ra con sư tử này!"]),
    ],
    "quang-nam": [
        ("hoa-dang", "Bà bán hoa đăng", "File:Lantern Seller, Hoi An, Vietnam - Flickr - . Ray in Manila.jpg",
         "an old woman as in the photo: conical hat, dark blue blouse and trousers, crouching beside a tray of small "
         "colorful paper lotus lanterns (red, yellow, green) with candles inside", 13, 18,
         ["Mua hoa đăng thả sông Hoài cầu may nè!", "Đêm phố cổ Hội An lung linh đèn lồng."]),
        ("long-den", "Thợ làm đèn lồng", "File:A lantern shop in Hoi An (3415884304).jpg",
         "a lantern maker in a plain shirt sitting on a low stool fitting colorful silk onto a round bamboo lantern frame, "
         "two finished silk lanterns (red and yellow, like those in the photo) hanging from a short bamboo pole beside him", 13, 20,
         ["Đèn lồng Hội An làm bằng khung tre bọc vải lụa.", "Chọn một chiếc đèn mang về nhé!"]),
        ("bai-choi", "Anh hiệu bài chòi", "File:Bài chòi Hội An.JPG",
         "a bai choi game caller exactly as the singer in the photo: bright yellow ao dai tunic over white trousers, "
         "the yellow headwear from the photo, walking and singing while holding up a bamboo tube of game cards", 15, 14,
         ["Mời bà con vô chơi bài chòi!", "Bài chòi Trung Bộ là di sản văn hóa của nhân loại."]),
        ("tra-que", "Người trồng rau Trà Quế", None,
         "a farmer in a conical hat, faded shirt and rolled-up trousers carrying a shoulder pole with two round metal "
         "watering cans hanging from it, one at each end", 15, 24,
         ["Rau Trà Quế thơm vì bón bằng rong sông.", "Tưới bằng đôi thùng gánh trên vai đây!"]),
    ],
    "quang-ngai": [
        ("toi-ly-son", "Cô bán tỏi Lý Sơn", "File:Rổ tỏi Lý Sơn ng5th2n2023.jpg",
         "a woman in a conical hat and plain blouse holding a round yellow plastic basket heaped with small purple-red "
         "Ly Son garlic bulbs and a bundle of dried garlic stalks, like the basket in the photo", 15, 16,
         ["Tỏi Lý Sơn cô đơn, thơm lắm nè!", "Tỏi trồng trên cát đảo Lý Sơn."]),
        ("chan-trau", "Cậu bé chăn trâu", "File:Bubalo sin paŝtanta en Quang Ngai 01.jpg",
         "a country boy in a straw hat, plain T-shirt and shorts holding a rope tied to a big dark grey water buffalo "
         "with curved horns like the buffalo in the photo", 15, 28,
         ["Trâu ơi đi về nào!", "Đồng quê Quảng Ngãi xanh mướt."]),
        ("duong-phen", "Người bán đường phèn", None,
         "a woman vendor in a conical hat carrying a flat bamboo tray of pale yellow rock sugar crystals and a few small "
         "jars of golden malt syrup", 15, 18,
         ["Đường phèn, mạch nha Quảng Ngãi đây!", "Quảng Ngãi nổi tiếng đường phèn và mạch nha."]),
        ("ca-bong", "Người bán cá bống sông Trà", None,
         "a woman with a conical hat squatting beside a small clay pot of braised little fish and a basket of tiny "
         "river gobies", 13, 18,
         ["Cá bống sông Trà kho tiêu đây!", "Ăn với cơm nóng là hết sẩy."]),
    ],
    "binh-dinh": [
        ("vo-su", "Võ sư Bình Định", "File:Martial-arts-statue,-Quy-Nhon-beach,-1500px.jpg",
         "a martial artist in a plain black kung-fu style uniform with a cloth sash, in the low wide-legged fighting "
         "stance of the statue in the photo, thrusting a long wooden staff forward with both hands", 15, 26,
         ["Bình Định là đất võ!", "Tượng võ sĩ đứng ngay bên bờ biển Quy Nhơn."]),
        ("nong-dan", "Chị nông dân gánh lúa", "File:Binh Dinh farmer.jpg",
         "a farmer woman in a conical hat and long-sleeved dark clothes carrying a shoulder pole with two big bundles of "
         "green rice straw, walking, as in the photo (draw only the woman and her load)", 15, 24,
         ["Lúa đồng mình năm nay tốt lắm!", "Chào khách ghé Bình Định!"]),
        ("banh-it", "Cô bán bánh ít lá gai", None,
         "a woman vendor in a conical hat carrying a flat bamboo basket of small pyramid-shaped black sticky rice cakes "
         "wrapped in green banana leaves", 15, 16,
         ["Bánh ít lá gai đây, ngọt dẻo lắm!", "Bánh ít lá gai là quà quê Bình Định."]),
        ("ruou-bau-da", "Người nấu rượu Bàu Đá", None,
         "a man in a brown shirt and rolled-up trousers carrying a round brown clay wine jar in both arms", 15, 14,
         ["Rượu Bàu Đá An Nhơn nổi tiếng lắm đó!", "Uống ít thôi cho vui nhé."]),
    ],
    "phu-yen": [
        ("banh-trang", "Cô phơi bánh tráng", "File:Handmade rice paper wrappers drying on bamboo mats.jpg",
         "a woman in a conical hat and simple blouse carrying a woven bamboo drying mat with round thin white rice paper "
         "sheets laid on it, like the mats in the photo", 15, 22,
         ["Bánh tráng Hòa Đa phơi nắng giòn rụm!", "Làng bánh tráng Hòa Đa ở Tuy An, Phú Yên."]),
        ("ca-ngu", "Ngư dân câu cá ngừ", None,
         "a sun-tanned fisherman in a cap, long-sleeved shirt and rubber boots carrying over his shoulder a big dark blue "
         "and silver tuna fish almost as long as himself", 15, 22,
         ["Chuyến này câu được cá ngừ to lắm!", "Phú Yên nổi tiếng cá ngừ đại dương."]),
        ("so-huyet", "Người bán sò huyết", None,
         "a woman vendor with a conical hat squatting beside a round basket of dark ridged blood cockles", 13, 18,
         ["Sò huyết đầm Ô Loan tươi rói đây!", "Đầm Ô Loan nổi tiếng sò huyết."]),
        ("dua-ngua", "Nài ngựa Gò Thì Thùng", None,
         "a young jockey in a colorful shirt and headband standing beside a small brown horse with a simple bridle, "
         "holding the reins", 15, 26,
         ["Đầu xuân là đua ngựa Gò Thì Thùng!", "Ngựa chạy nhanh như gió đó!"]),
    ],
    "khanh-hoa": [
        ("raglai", "Nghệ nhân Raglai", "File:Sarakel mouth organ from Raglai people, Central Vietnam.jpg",
         "a Raglai man in a plain dark shirt and dark trousers playing the gourd mouth organ from the photo: a round "
         "pale gourd with a curved spout to blow into and a bundle of thin bamboo pipes sticking up", 15, 14,
         ["Nghe tiếng khèn bầu của người Raglai nhé!", "Người Raglai sống nhiều ở Khánh Sơn, Khánh Vĩnh."]),
        ("yen-sao", "Người khai thác yến", "File:Tổ yến sào.jpg",
         "a bird's nest collector in a work helmet, long-sleeved shirt and harness with a coiled rope on one shoulder, "
         "holding a small basket of pale cream cup-shaped swiftlet nests like those in the photo", 15, 14,
         ["Yến sào Khánh Hòa quý lắm đó!", "Chim yến làm tổ trong hang đảo ngoài khơi."]),
        ("lam-muoi", "Diêm dân Ninh Hòa", "File:Ninh Hòa salt production - alt.JPG",
         "a salt worker in a conical hat and long-sleeved clothes carrying a shoulder pole with two baskets of white salt, "
         "like the workers in the photo (draw only the worker, no salt field)", 15, 24,
         ["Nắng to là muối trắng đồng!", "Đồng muối Ninh Hòa nằm gần Hòn Khói."]),
        ("lan-bien", "Thợ lặn Hòn Mun", None,
         "a scuba diver in a black wetsuit, diving mask pushed up on the forehead, air tank on the back, holding a pair of "
         "yellow fins", 15, 14,
         ["Xuống Hòn Mun ngắm san hô nhé!", "Vịnh Nha Trang có nhiều đảo đẹp."]),
    ],
    "ninh-thuan": [
        ("doi-nuoc", "Vũ nữ Chăm đội nước", "File:Cham women with traditional costume, Vietnam.jpg",
         "a Cham dancer exactly as in the photo: long red tunic over white trousers, pink-red shawl spread like wings, "
         "balancing a clay water jar on her head", 15, 18,
         ["Múa đội nước là điệu múa của người Chăm.", "Chào khách đến xứ nắng Ninh Thuận!"]),
        ("gom-bau-truc", "Nghệ nhân gốm Bàu Trúc", "File:Gốm Bàu Trúc.JPG",
         "an old Cham potter woman in a long tunic and head scarf, bending over a low unfired clay pot, shaping it with "
         "her hands while walking backward around it (no potter's wheel); the pots look like the brown pottery in the photo", 13, 18,
         ["Gốm Bàu Trúc nặn tay, không dùng bàn xoay.", "Gốm Chăm được UNESCO ghi danh cần bảo vệ khẩn cấp."]),
        ("hai-nho", "Người hái nho", "File:Vườn Nho ở Phan Rang, Ninh Thuận.JPG",
         "a farmer in a wide straw hat and long-sleeved shirt holding a pair of scissors and a basket of grape bunches "
         "(green and purple-red, like the grapes on the trellis in the photo)", 15, 16,
         ["Nho Phan Rang chín ngọt lịm!", "Ninh Thuận nắng nhiều nên trồng được nho."]),
        ("chan-cuu", "Người chăn cừu", "File:Chăn nuôi Cừu ở Ninh Thuận.JPG",
         "a shepherd in a conical hat and long-sleeved shirt with a long bamboo stick, next to a white-and-cream sheep "
         "like the flock in the photo", 15, 24,
         ["Đàn cừu về chuồng thôi!", "Cừu Ninh Thuận nổi tiếng lắm đó!"]),
    ],
    "binh-thuan": [
        ("kate", "Người Chăm dự lễ Katê", "File:Parade from \"Kate\" festival of Cham people, Central Vietnam.jpg",
         "a Cham man from the Kate festival parade in the photo: long white robe, white turban, a red-orange sash over "
         "one shoulder, holding a small bronze gong", 15, 14,
         ["Lễ Katê là lễ lớn của người Chăm.", "Chúc mừng Katê!"]),
        ("thanh-long", "Người trồng thanh long", "File:Dragon fruit farm PT.JPG",
         "a farmer in a conical hat and long-sleeved shirt carrying a basket of bright pink dragon fruits with green tips, "
         "next to a short green dragon fruit cactus branch like the plants in the photo", 15, 18,
         ["Thanh long Bình Thuận ngọt mát đây!", "Bình Thuận trồng nhiều thanh long nhất nước."]),
        ("luot-van", "Người lướt ván diều", "File:Vietnam, Mui Ne beach, Kitesurfing on the beach.jpg",
         "a kitesurfer in a black wetsuit and harness walking on sand, holding the bar of a big crescent-shaped kite "
         "(pink-red and yellow like the kite in the photo) and carrying a small board", 15, 28,
         ["Gió Mũi Né lướt ván diều đã lắm!", "Mũi Né có đồi cát và biển xanh."]),
        ("nuoc-mam", "Người làm nước mắm", None,
         "a man in a brown work shirt and rolled-up trousers stirring a big wooden barrel of fish sauce with a long wooden "
         "paddle", 15, 18,
         ["Nước mắm Phan Thiết thơm lừng!", "Cá cơm ủ muối lâu ngày mới thành nước mắm."]),
    ],
}
