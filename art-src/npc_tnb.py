"""NPC bản địa vùng Đồng bằng sông Cửu Long (13 tỉnh): mỗi tỉnh 4 người mặc trang phục / làm nghề đặc trưng
(người dùng 16/11/2026: "4 npc, 3 thợ xây").

Tránh 13 tỉnh giống hệt nhau (áo bà ba + khăn rằn + xuồng ở khắp nơi): mỗi tỉnh một nét riêng — văn hoá Khmer
(Sóc Trăng, Trà Vinh, đua bò Bảy Núi), người Chăm (An Giang), đờn ca tài tử (Bạc Liêu), kẹo dừa (Bến Tre),
chợ nổi chỉ ở Cái Bè và Cái Răng, sen / làng hoa Sa Đéc (Đồng Tháp), nước mắm và chó Phú Quốc (Kiên Giang),
cua và than đước (Cà Mau), gạch gốm Mang Thít (Vĩnh Long)...

Mỗi NPC: (id, tên, "File:..." ảnh Wikimedia đã soát bằng mắt hoặc None, mô tả tiếng Anh, cao, rộng, [câu nói]).
- Có ảnh: trang phục / con vật / đồ nghề đặc trưng phải giống ảnh.
- None: chỉ dùng cho đồ thường ngày (nón lá, áo lao động...) không cần kiểm chứng.
Câu nói là sự thật về tỉnh (đừng bịa) hoặc lời rao / chào hỏi.
Cao / rộng là đơn vị logic của game (cư dân cao 13).
"""

NPCS = {
    "long-an": [
        ("thanh-long", "Người hái thanh long", None,
         "a farmer woman with a conical hat, long-sleeved work shirt and cotton gloves, holding pruning shears in one hand "
         "and a plastic crate heaped with bright pink dragon fruit with green-tipped scales under the other arm", 15, 18,
         ["Thanh long Châu Thành, Long An đây!", "Ruột trắng hay ruột đỏ đều ngọt cả."]),
        ("chan-vit", "Người chăn vịt chạy đồng", "File:Ben Tre - Ententeich.jpg",
         "a duck herder in a faded shirt, rolled-up trousers and a worn conical hat holding a long bamboo pole with a strip "
         "of cloth tied at the tip, three brown-and-white ducks waddling in front of him (the ducks look like the ducks in "
         "the photo)", 15, 28,
         ["Lùa vịt ra đồng ăn lúa rơi đây!", "Gặt xong là tới mùa chạy vịt đồng."]),
        ("gao-cho-dao", "Người gánh gạo Chợ Đào", None,
         "an old farmer with a white beard, plain brown shirt and black trousers, carrying a bamboo shoulder pole with two "
         "round woven baskets of white rice", 15, 24,
         ["Gạo nàng thơm Chợ Đào nấu cơm thơm lắm!", "Chợ Đào ở huyện Cần Đước, Long An."]),
        ("cong-nhan", "Công nhân khu công nghiệp", None,
         "a young factory worker woman in a light blue company uniform shirt, dark trousers and a white cap, a cloth face "
         "mask pulled down to her chin, holding a lunch box in one hand and a motorbike helmet in the other", 15, 12,
         ["Tan ca rồi, về thôi!", "Long An giáp TP. Hồ Chí Minh nên nhiều khu công nghiệp lắm."]),
    ],
    "dong-thap": [
        ("hai-sen", "Người hái sen", None,
         "a woman with a conical hat and a long-sleeved purple blouse holding a bundle of pink lotus flowers with long stems "
         "and two big round lotus leaves, a green lotus seed pod in her other hand", 15, 16,
         ["Đồng Tháp là đất sen hồng.", "Hạt sen tươi ăn ngọt lắm, mua không?"]),
        ("hoa-sa-dec", "Người bán hoa Sa Đéc", "File:LanghoaSaDec.jpg",
         "a man in a white shirt and straw hat carrying a bamboo shoulder pole with a potted yellow chrysanthemum hanging at "
         "each end, the pots wrapped in white plastic like the flower pots lined up along the road in the photo", 15, 24,
         ["Hoa Tết Sa Đéc đây!", "Làng hoa Sa Đéc nổi tiếng khắp miền Tây."]),
        ("ca-linh", "Người đánh cá linh mùa nước nổi", None,
         "a fisherman with a checked scarf around his neck and a conical hat, carrying a folded fishing net over his shoulder "
         "and a small woven basket full of tiny silver fish", 15, 16,
         ["Mùa nước nổi về là có cá linh.", "Cá linh nấu canh bông điên điển ngon hết sẩy!"]),
        ("xoai", "Người bán xoài Cao Lãnh", None,
         "a cheerful woman in a floral blouse and dark trousers sitting on a tiny stool beside a round flat basket heaped "
         "with long yellow-green mangoes, holding one mango up", 13, 20,
         ["Xoài Cao Lãnh đây, ngọt thơm lắm!", "Cao Lãnh nổi tiếng trồng xoài."]),
    ],
    "an-giang": [
        ("co-gai-cham", "Cô gái Chăm", "File:Cham Woman - Chau Doc - Vietnam - 01.JPG",
         "a Cham Muslim woman riding a bicycle, exactly as in the photo: bright pink long-sleeved tunic over a long pink "
         "sarong, a pink headscarf covering her hair and falling to her shoulders (draw her side-on on the bicycle)", 15, 22,
         ["Xin chào, ghé làng Chăm Châu Giang chơi nhé!", "Người Chăm ở An Giang dệt thổ cẩm rất đẹp."]),
        ("dua-bo", "Nài đua bò Bảy Núi", "File:Đua bò Bảy Núi 2012.JPG",
         "a Khmer ox-race jockey in a dark t-shirt and shorts, barefoot, standing on a wooden harrow pulled by a pair of "
         "white humped oxen under a yoke, as in the photo (no mud, no crowd)", 15, 30,
         ["Đua bò Bảy Núi diễn ra dịp lễ Sene Dolta của người Khmer.", "Giữ chắc bừa, không là té đó!"]),
        ("thot-not", "Người lấy nước thốt nốt", None,
         "a Khmer man with a checked krama scarf wrapped on his head and a plain shirt, carrying on a shoulder pole several "
         "long bamboo tubes filled with palm sap, a short bamboo ladder strapped to his back", 15, 18,
         ["Nước thốt nốt Tri Tôn ngọt mát lắm!", "Đường thốt nốt là đặc sản vùng Bảy Núi."]),
        ("ban-mam", "Người bán mắm Châu Đốc", None,
         "a plump woman vendor in a printed blouse standing behind a small stand with several brown clay jars and glass "
         "jars of fermented fish (mam), holding a ladle", 15, 18,
         ["Mắm thái, mắm cá linh đây!", "Châu Đốc là xứ mắm nổi tiếng miền Tây."]),
    ],
    "tien-giang": [
        ("cho-noi-cai-be", "Cô lái xuồng chợ nổi Cái Bè",
         "File:Vietnam 08 - 119 - Cai Be floating market (3185899494).jpg",
         "a woman standing at the back of a small wooden boat rowing with a long oar, exactly as in the photo: conical hat, "
         "loose white long-sleeved blouse, dark green trousers, a red basket in the boat (draw the boat without water)",
         13, 30,
         ["Chợ nổi Cái Bè họp từ sáng sớm.", "Muốn mua gì cứ nhìn cây bẹo nghen!"]),
        ("vu-sua", "Người bán vú sữa Lò Rèn", "File:Vu sua lo ren vo bong.jpg",
         "a smiling farmer in a checked shirt carrying a big woven basket heaped with round shiny purple-green star apples "
         "(vu sua) that look like the fruit in the photo", 15, 16,
         ["Vú sữa Lò Rèn Vĩnh Kim đây!", "Bóp nhẹ là ra dòng sữa ngọt."]),
        ("hu-tieu", "Người bán hủ tiếu Mỹ Tho", "File:Tô hủ tiếu Mỹ Tho, ng14th8n2022 (chén gan thêm) (1).jpg",
         "a noodle vendor in a white apron and cap carrying a blue-and-white bowl of noodle soup like the one in the photo "
         "(clear broth, thin rice noodles, pork slices, chopped spring onion) and a pair of chopsticks", 15, 14,
         ["Hủ tiếu Mỹ Tho nóng hổi đây!", "Sợi hủ tiếu Mỹ Tho dai mà mềm."]),
        ("nuoi-ong", "Người nuôi ong Thới Sơn", None,
         "a beekeeper in a long-sleeved shirt and a wide hat with a mesh veil, holding up a wooden honeycomb frame covered "
         "with tiny bees", 15, 14,
         ["Mời uống trà mật ong!", "Cù lao Thới Sơn nằm giữa sông Tiền."]),
    ],
    "vinh-long": [
        ("tho-gach", "Thợ lò gạch Mang Thít", "File:Woman in a handmade brick kiln in Vinh Long, Vietnam.jpg",
         "a kiln worker woman carrying a big red-orange clay brick in both hands, exactly as in the photo: conical hat with "
         "a chin strap, purple face mask, blue plaid long-sleeved shirt, red floral trousers", 15, 14,
         ["Mang Thít là xứ gạch gốm đỏ.", "Lò gạch tròn như cái tổ ong khổng lồ vậy."]),
        ("buoi-nam-roi", "Người bán bưởi Năm Roi",
         "File:Thu hoạch bưởi năm roi tại huyện Kế Sách, tỉnh Sóc Trăng..jpg",
         "a farmer in a cap and t-shirt carrying a big bamboo basket heaped with pear-shaped green-yellow pomelos like the "
         "ones in the photo", 15, 16,
         ["Bưởi Năm Roi Bình Minh ngọt lắm!", "Mua về chưng Tết cũng đẹp."]),
        ("khoai-lang", "Người bán khoai lang Bình Tân", None,
         "a woman in a conical hat and green blouse sitting on a low stool beside a pile of purple-skinned sweet potatoes "
         "in a woven basket, holding one up", 13, 20,
         ["Khoai lang Bình Tân đây!", "Khoai nướng thơm, ăn bùi lắm."]),
        ("nha-vuon", "Chủ nhà vườn cù lao An Bình", None,
         "a friendly old man in a white undershirt and black trousers holding a tray with a teapot and two cups, a small "
         "basket of red rambutans beside him", 15, 16,
         ["Ghé nhà vườn uống miếng nước nghen!", "Cù lao An Bình có nhiều vườn trái cây."]),
    ],
    "ben-tre": [
        ("keo-dua", "Thợ làm kẹo dừa", "File:Ben Tre Cocoa-coconut candy (1).jpg",
         "a woman in a white apron and head cloth sitting at a low table cutting a slab of brown coconut candy into "
         "rectangular bars and wrapping them in paper, the candy bars look like the photo", 13, 22,
         ["Kẹo dừa Bến Tre ngọt béo đây!", "Kẹo dừa Mỏ Cày nổi tiếng khắp nơi."]),
        ("ganh-dua", "Người gánh dừa", None,
         "a strong man in a sleeveless shirt and shorts carrying a shoulder pole with a bunch of green coconuts at each end, "
         "a machete in a sheath at his hip", 15, 24,
         ["Dừa tươi đây, uống cho mát!", "Bến Tre là xứ dừa."]),
        ("dan-la-dua", "Bà đan lá dừa", None,
         "an old woman with a checked scarf sitting on a mat, weaving a toy grasshopper out of green coconut leaves, a "
         "bundle of fresh coconut fronds beside her", 13, 20,
         ["Đan cho con châu chấu lá dừa nè!", "Ở Bến Tre cái gì cũng làm từ dừa."]),
        ("cay-giong", "Người bán cây giống Cái Mơn", None,
         "a gardener in a straw hat and green work shirt carrying a flat wooden tray of small fruit tree saplings in black "
         "nursery bags", 15, 18,
         ["Cây giống Cái Mơn, trồng là ra trái!", "Chợ Lách là xứ cây giống, hoa kiểng."]),
    ],
    "can-tho": [
        ("cho-noi-cai-rang", "Thương lái chợ nổi Cái Răng", "File:Can Tho, Vietnam, Floating Market, Sale.jpg",
         "a woman standing in a small wooden boat heaped with green cabbages, rowing with two crossed oars, exactly as in "
         "the photo: conical hat, patterned long-sleeved blouse and trousers (draw the boat without water)", 13, 30,
         ["Chợ nổi Cái Răng bán gì cũng có!", "Ai mua bắp cải hôn?"]),
        ("banh-trang", "Người làm bánh tráng Thuận Hưng", None,
         "a woman with a head scarf sitting by a small clay stove, spreading rice batter on a cloth stretched over a pot, "
         "a bamboo rack of round white rice papers drying beside her", 13, 22,
         ["Bánh tráng Thuận Hưng mỏng mà dẻo.", "Tráng bánh phải đều tay mới đẹp."]),
        ("ky-su-lua", "Kỹ sư lúa", None,
         "an agricultural engineer in a white shirt, rubber boots and a sun hat, holding a clipboard and a bunch of golden "
         "rice stalks with a paper tag", 15, 14,
         ["Viện Lúa Đồng bằng sông Cửu Long ở Cần Thơ.", "Giống lúa mới năm nay trúng lắm!"]),
        ("sinh-vien", "Sinh viên Cần Thơ", None,
         "a university student in a white shirt, dark trousers and a backpack, riding a bicycle with a book in the front "
         "basket", 15, 22,
         ["Chào bạn, đi dạo bến Ninh Kiều không?", "Cần Thơ là thành phố lớn nhất miền Tây."]),
    ],
    "kien-giang": [
        ("cho-phu-quoc", "Người dắt chó Phú Quốc", "File:Phu Quoc ridgeback.jpg",
         "a boy in a t-shirt and shorts walking a Phu Quoc ridgeback dog on a leash: short reddish-brown coat with a ridge "
         "of hair growing backwards along the spine, upright ears, like the dog in the photo", 15, 26,
         ["Chó Phú Quốc có cái xoáy dọc sống lưng đó!", "Chó Phú Quốc là giống chó quý của Việt Nam."]),
        ("nuoc-mam", "Thợ nước mắm Phú Quốc",
         "File:Vats at a Fish Sauce Factory on Phu Quoc Island in Vietnam 01.jpg",
         "a fish sauce worker in a tank top, rubber apron and rubber boots standing beside a big round wooden fermenting "
         "vat bound with hoops and painted orange-red like the vats in the photo, holding a long ladle", 15, 22,
         ["Nước mắm Phú Quốc ủ trong thùng gỗ lớn.", "Cá cơm tươi mới ra nước mắm ngon!"]),
        ("ngoc-trai", "Người bán ngọc trai", None,
         "a young woman in a light summer blouse, long skirt and straw hat holding up a necklace of white pearls, an open "
         "oyster shell with a pearl in her other hand", 15, 14,
         ["Ngọc trai đây, đeo đẹp lắm!", "Phú Quốc là đảo lớn nhất Việt Nam."]),
        ("cau-muc", "Người câu mực đêm", None,
         "a fisherman in a dark long-sleeved shirt and knit cap sitting with a hand line, a small lantern and a basket of "
         "squid beside him", 13, 18,
         ["Đêm nay trời tối, mực lên nhiều lắm!", "Đi câu mực đêm vui lắm nghen!"]),
    ],
    "tra-vinh": [
        ("dua-sap", "Người bán dừa sáp Cầu Kè", "File:Dừa sáp Cầu Kè, Trà Vinh.jpg",
         "a woman in a conical hat and floral blouse holding a husked wax coconut (dua sap) like the one in the photo, a "
         "small basket of them at her feet", 15, 16,
         ["Dừa sáp Cầu Kè đây, cơm dừa dẻo như sáp!", "Dừa sáp là đặc sản của Trà Vinh."]),
        ("banh-tet", "Người bán bánh tét Trà Cuôn", None,
         "a woman in an apron carrying a long round banana-leaf-wrapped rice cake tied with strings, one sliced end showing "
         "green-tinted sticky rice, yellow mung bean and pork", 15, 16,
         ["Bánh tét Trà Cuôn đây!", "Bánh tét làng Trà Cuôn là đặc sản Trà Vinh."]),
        ("bun-nuoc-leo", "Người bán bún nước lèo", None,
         "a Khmer woman vendor with a checked krama scarf on her shoulder carrying a shoulder pole with a pot of fish broth "
         "on one end and a basket of rice noodles and fresh herbs on the other", 15, 24,
         ["Bún nước lèo nóng hổi đây!", "Bún nước lèo là món ngon của người Khmer Trà Vinh."]),
        ("ao-ba-om", "Cụ ông dạo Ao Bà Om", None,
         "an old Khmer man with grey hair, a white short-sleeved shirt and a checked sarong, walking with a wooden cane",
         15, 12,
         ["Ao Bà Om là thắng cảnh của Trà Vinh.", "Hàng cây dầu quanh ao già lắm rồi."]),
    ],
    "hau-giang": [
        ("khom", "Người bán khóm Cầu Đúc", "File:Vente d'ananas - marché flottant sur le Mékong.JPG",
         "a woman in a conical hat, light long-sleeved blouse and floral trousers bending over a pile of pineapples and "
         "holding one up, exactly as in the photo", 13, 20,
         ["Khóm Cầu Đúc ngọt lịm đây!", "Khóm Cầu Đúc là đặc sản của Hậu Giang."]),
        ("mia", "Người bán mía", None,
         "a man in a plain t-shirt and a conical hat carrying a big bundle of long purple sugarcane stalks on his shoulder",
         15, 18,
         ["Mía Phụng Hiệp đây!", "Phụng Hiệp trồng mía nhiều lắm."]),
        ("cha-ca", "Người làm chả cá thát lát", None,
         "a woman in an apron sitting at a low table beating fish paste in a big stone mortar with a wooden pestle, a plate "
         "of round fried fish cakes beside her", 13, 20,
         ["Chả cá thát lát chiên vàng đây!", "Cá thát lát làm chả dai ngon lắm."]),
        ("gat-lua", "Người gặt lúa", None,
         "a farmer in a conical hat with a checked scarf over the face, long sleeves and gloves, holding a sickle and an "
         "armful of golden rice stalks", 15, 16,
         ["Lúa chín vàng đồng rồi!", "Hậu Giang được tách ra từ Cần Thơ năm 2004."]),
    ],
    "soc-trang": [
        ("su-khmer", "Sư sãi chùa Dơi", "File:Sóc Trăng, Vietnam - Soc Trang (South Vietnam).jpg",
         "a smiling young Khmer Theravada monk with a shaved head, wrapped in the bright saffron-orange robe from the photo "
         "(one shoulder bare, a lighter yellow cloth underneath), holding a round black alms bowl", 15, 14,
         ["Chùa Dơi có hàng ngàn con dơi treo trên cây.", "Chào thí chủ."]),
        ("ghe-ngo", "Tay chèo ghe Ngo", "File:Đua Ghe Ngo Phước Long 2025 (1).jpg",
         "a Khmer ghe ngo racer in a red team shirt, shorts and a headband, sitting and pulling a short wooden paddle, "
         "colors like the rowers in the photo (draw only one rower, no boat, no water)", 13, 16,
         ["Lễ hội Oóc Om Bóc có đua ghe Ngo trên sông Maspero.", "Một, hai, chèo!"]),
        ("banh-pia", "Thợ làm bánh pía", None,
         "a baker in a white apron and cap holding a baking tray of round flaky golden pastries (banh pia) with a small red "
         "stamp on top", 15, 16,
         ["Bánh pía Sóc Trăng nhân sầu riêng trứng muối đây!", "Mới ra lò, còn nóng nè."]),
        ("hanh-tim", "Người trồng hành tím Vĩnh Châu", None,
         "a farmer woman in a conical hat with a checked scarf and long sleeves, carrying a woven basket full of small "
         "red-purple shallots with their dry green tops", 15, 16,
         ["Hành tím Vĩnh Châu thơm nồng lắm!", "Vĩnh Châu trồng hành tím trên đất giồng cát."]),
    ],
    "bac-lieu": [
        ("don-ca", "Nghệ nhân đờn ca tài tử", "File:Ban nhạc đờn ca tài tử (2).jpeg",
         "a traditional southern musician sitting on a low stool, in a long dark ao dai tunic, white trousers and a wrapped "
         "khan dong turban like the musicians in the old photo, playing a moon-shaped lute (dan kim) with a long neck",
         13, 18,
         ["Đờn ca tài tử là di sản văn hóa của nhân loại.", "Bản Dạ cổ hoài lang ra đời ở Bạc Liêu đó!"]),
        ("lam-muoi", "Diêm dân Bạc Liêu", None,
         "a salt worker in a conical hat and long-sleeved shirt, trousers rolled up, pushing a wide wooden rake to gather a "
         "small pile of white salt", 15, 20,
         ["Muối Bạc Liêu trắng tinh!", "Làm muối phải chờ nắng to."]),
        ("dien-gio", "Kỹ sư điện gió", None,
         "a wind farm engineer in a white hard hat, blue coverall with a safety harness and orange vest, holding a small "
         "model of a white three-blade wind turbine", 15, 14,
         ["Điện gió Bạc Liêu dựng ngay trên bãi biển.", "Gió biển ở đây thổi quanh năm."]),
        ("hai-nhan", "Người hái nhãn", None,
         "a woman in a conical hat and pink blouse holding a bamboo basket of light-brown longan bunches", 15, 14,
         ["Nhãn Bạc Liêu ngọt lắm, ăn thử nghen!", "Bạc Liêu có vườn nhãn cổ hơn trăm năm."]),
    ],
    "ca-mau": [
        ("ban-cua", "Người bán cua Cà Mau", "File:Cua Cà Mau bán trên đường NS, ng30th7n2023 (1).jpg",
         "a fisherman in a cap and t-shirt holding up a big mud crab with its claws tied with string, a basket of tied crabs "
         "at his feet, the crabs look like the photo", 15, 16,
         ["Cua Cà Mau chắc thịt đây!", "Mua cua về hấp bia là hết sẩy."]),
        ("keo-vo", "Ngư dân kéo vó", "File:Fishing, Cà Mau.jpg",
         "a fisherman in a faded shirt and conical hat holding the rope of a square lift net hung from crossed bamboo poles "
         "like the big lift nets in the photo (draw a small version of the net beside him, no water)", 15, 24,
         ["Kéo vó lên coi được nhiêu cá nè!", "Cà Mau sông rạch chằng chịt, cá tôm nhiều lắm."]),
        ("than-duoc", "Thợ than đước", None,
         "a charcoal worker smudged with black dust, dark shirt and a cloth tied on his head, carrying a bundle of short "
         "mangrove wood logs on his shoulder", 15, 14,
         ["Than đước cháy đượm lắm!", "Rừng đước Cà Mau là rừng ngập mặn lớn của Việt Nam."]),
        ("mat-ong", "Người gác kèo ong U Minh", None,
         "a honey hunter in a long-sleeved shirt and conical hat holding a smoking bundle of dry coconut husk in one hand "
         "and a piece of golden honeycomb in the other", 15, 16,
         ["Mật ong rừng tràm U Minh đây!", "Gác kèo ong là nghề riêng của rừng U Minh."]),
    ],
}
