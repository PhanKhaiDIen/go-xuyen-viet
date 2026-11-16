"""NPC bản địa vùng ĐBSH: mỗi tỉnh 2 người mặc trang phục / làm việc đặc trưng (người dùng 16/11/2026:
"mỗi tỉnh có npc mặc đồ theo vibe tỉnh đó" → chọn: người bản địa, vẽ theo ảnh thật, thử ĐBSH trước).

Mỗi NPC: (id, tên, "File:..." ảnh Wikimedia đã soát bằng mắt hoặc None, mô tả tiếng Anh, cao, rộng, [câu nói]).
- Có ảnh: trang phục / con vật / đồ nghề đặc trưng phải giống ảnh.
- None: chỉ dùng cho đồ thường ngày (nón lá, áo lao động, áo phản quang...) không cần kiểm chứng.
Câu nói là sự thật về tỉnh (đừng bịa) hoặc lời rao / chào hỏi.
Cao / rộng là đơn vị logic của game (cư dân cao 13).
"""

NPCS = {
    "ha-noi": [
        ("ong-do", "Ông đồ", "File:Ông đồ viết câu đối tết.jpg",
         "an old calligrapher (ong do) sitting cross-legged on a straw mat behind a very low wooden table, long black tunic "
         "(ao the) and black wrapped turban (khan xep), white beard, writing with a brush on a sheet of red paper", 13, 18,
         ["Xin chữ đầu năm cho may mắn nhé!", "Tết nào ông cũng ngồi cho chữ ở Văn Miếu."]),
        ("hang-rong", "Gánh hàng rong", "File:Hanoi street vendor.jpg",
         "a street vendor woman walking with a bamboo shoulder pole (quang ganh) balancing two flat round baskets heaped with "
         "fruit and flowers, conical hat, plain blouse and dark trousers, exactly like the woman in the photo", 15, 24,
         ["Ổi, xoài, hoa sen đây!", "Gánh hàng rong đi khắp phố cổ Hà Nội."]),
    ],
    "bac-ninh": [
        ("lien-chi", "Liền chị quan họ", "File:Liền chị quan họ - Hội Lim, Bắc Ninh.JPG",
         "a female Quan ho folk singer (lien chi) exactly as in the photo: layered long tunic (ao mo ba mo bay) with colorful "
         "inner collars, black head wrap (khan van), holding a big flat round palm hat with tassels (non quai thao)", 15, 16,
         ["Người ơi người ở đừng về!", "Quan họ Bắc Ninh là di sản văn hóa phi vật thể của nhân loại."]),
        ("lien-anh", "Liền anh quan họ", "File:Quan họ cổ - hội Lim, Bắc Ninh.JPG",
         "a male Quan ho folk singer (lien anh) as in the photo: long dark tunic (ao the) over white trousers, black wrapped "
         "turban (khan xep), holding a closed black umbrella", 15, 12,
         ["Mời trầu đã rồi hãy hát!", "Hội Lim mở vào 13 tháng Giêng."]),
    ],
    "vinh-phuc": [
        ("choi-trau", "Người dắt trâu chọi", "File:Choi trau Hai Luu.jpg",
         "a man in a red headband leading a big dark grey fighting water buffalo with long curved horns by a rope, as at the "
         "festival in the photo (draw only the man and his buffalo, no crowd, no fence)", 15, 30,
         ["Mùa xuân làng Hải Lựu mở hội chọi trâu.", "Trâu chọi phải chăm cả năm trời đấy!"]),
        ("su-su", "Người bán su su Tam Đảo", None,
         "a woman in a warm padded jacket and knitted hat, carrying a big woven basket full of fresh green chayote shoots and "
         "chayote squash on her back", 15, 14,
         ["Ngọn su su Tam Đảo xào tỏi ngon lắm!", "Trên Tam Đảo mát quanh năm."]),
    ],
    "hai-duong": [
        ("roi-nuoc", "Nghệ nhân rối nước", "File:Teu, the Water Puppet.jpg",
         "a water puppeteer in dark work clothes and tall rubber waders holding up the wooden puppet Teu from the photo "
         "(chubby smiling boy puppet with a red loincloth and a tuft of hair) on a pole", 15, 16,
         ["Chú Tễu chào bà con!", "Phường rối nước Hồng Phong ở Hải Dương có từ lâu đời."]),
        ("vai-thieu", "Người gánh vải thiều", "File:Vai-thieu-thanh-ha.jpg",
         "a farmer woman with a conical hat and brown blouse carrying a shoulder pole with two baskets heaped with bright red "
         "lychee bunches and green leaves (the lychees look like the photo)", 15, 24,
         ["Vải thiều Thanh Hà chín đỏ vào đầu hè.", "Ăn thử một chùm không?"]),
    ],
    "hai-phong": [
        ("ngu-dan", "Ngư dân Đồ Sơn", None,
         "a fisherman in a worn conical hat, rolled-up trousers and bare feet, carrying a rolled fishing net over his shoulder "
         "and a woven fish basket at his hip", 15, 16,
         ["Sáng nay lưới được nhiều mực lắm!", "Gió biển Đồ Sơn mát lắm!"]),
        ("cong-nhan-cang", "Công nhân cảng", None,
         "a port worker in an orange hard hat, an orange-and-yellow hi-vis safety vest over blue work clothes, holding a "
         "walkie-talkie", 15, 12,
         ["Cảng Hải Phòng là cửa ngõ ra biển của miền Bắc.", "Container hôm nay xếp cao như núi!"]),
    ],
    "hung-yen": [
        ("nhan-long", "Người bán nhãn lồng", "File:Qua-nhan-viet-nam.jpg",
         "a smiling woman with a conical hat sitting on a tiny stool beside a big basket of longan bunches (the fruit look "
         "like the photo), holding one bunch up", 13, 20,
         ["Nhãn lồng Hưng Yên ngày xưa dùng để tiến vua đấy!", "Cùi dày, hạt nhỏ, ngọt lịm!"]),
        ("ga-dong-tao", "Người nuôi gà Đông Tảo", "File:Gà Đông Tảo ở Bình Long, ng7th8n2022 (2).jpg",
         "a farmer in a brown shirt holding a big Dong Tao rooster in his arms: heavy body, dark red and black feathers and "
         "huge thick red scaly legs, like the chicken in the photo", 15, 16,
         ["Gà Đông Tảo chân to như cổ tay!", "Giống gà quý của làng Đông Tảo, Khoái Châu."]),
    ],
    "ha-nam": [
        ("tho-trong", "Thợ trống Đọi Tam", None,
         "a drum maker in simple brown work clothes sitting on a low stool, hammering wooden pegs into a big red wooden drum "
         "with a pale stretched leather skin", 13, 22,
         ["Trống Đọi Tam tiếng vang xa lắm!", "Làng trống Đọi Tam ở Duy Tiên, Hà Nam."]),
        ("dan-may", "Thợ đan mây", None,
         "a woman sitting on a low stool weaving a round rattan basket, a stack of finished rattan baskets beside her, "
         "plain blouse and head scarf", 13, 20,
         ["Làng Ngọc Động đan mây tre đi khắp nơi.", "Đan khéo thì mới bán được nhé!"]),
    ],
    "thai-binh": [
        ("cay-lua", "Người cấy lúa", "File:Rizière au Vietnam-02.JPG",
         "a woman bending over to transplant rice seedlings, conical hat, checked blouse with purple tones, trousers rolled up, "
         "holding a bunch of green seedlings, like the woman in the photo (draw no water, just the woman)", 13, 16,
         ["Thái Bình là quê lúa của miền Bắc.", "Cấy nhanh cho kịp vụ nhé!"]),
        ("banh-cay", "Người bán bánh cáy", None,
         "a woman vendor with a conical hat standing behind a small wooden tray stand stacked with rectangular candy bars "
         "in white, yellow and orange-red layers (banh cay)", 15, 18,
         ["Bánh cáy làng Nguyễn, đặc sản Thái Bình đây!", "Ăn với chén trà là đúng điệu."]),
    ],
    "nam-dinh": [
        ("hau-dong", "Thanh đồng hầu đồng", "File:Hầu đồng Chúa Thành Đông.jpg",
         "a hau dong ritual medium in the shiny embroidered ceremonial robe and headdress from the photo, dancing with a "
         "folding fan", 15, 16,
         ["Phủ Dầy là nơi thờ Mẫu Liễu Hạnh.", "Thờ Mẫu Tam phủ là di sản văn hóa của nhân loại."]),
        ("ganh-pho", "Gánh phở rong", None,
         "a man carrying a traditional pho shoulder pole: at one end a small wooden cabinet with bowls and noodles, at the "
         "other end a big pot of broth over a little charcoal stove with a wisp of steam", 15, 26,
         ["Phở bò đây!", "Làng Vân Cù, Nam Định được coi là quê của phở."]),
    ],
    "ninh-binh": [
        ("lai-do", "Cô lái đò Tam Cốc", "File:Rameuse à Tam Coc (1).jpg",
         "a woman sitting at the back of a small green metal sampan ROWING WITH HER FEET, conical hat, checked shirt and "
         "purple trousers, exactly as in the photo (draw the boat without water)", 13, 30,
         ["Lên thuyền đi Tam Cốc, mình chèo bằng chân đấy!", "Tam Cốc có ba hang xuyên qua núi đá."]),
        ("chan-de", "Người chăn dê núi", "File:Goats in Ninh Hải, Ninh Binh province, Vietnam, 20240201 1521 4871.jpg",
         "a herder with a conical hat and a long bamboo stick, next to a brown-and-white mountain goat like the goats in the "
         "photo", 15, 24,
         ["Dê núi Ninh Bình leo núi đá vôi giỏi lắm.", "Cơm cháy với thịt dê là đặc sản đó!"]),
    ],
}
