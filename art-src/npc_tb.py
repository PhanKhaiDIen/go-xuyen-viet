"""NPC bản địa vùng Tây Bắc: mỗi tỉnh 4 người mặc trang phục / làm việc đặc trưng (người dùng 16/11/2026:
"4 npc, 3 thợ xây"). Dân tộc chọn đúng nhóm sống ở tỉnh đó, trang phục vẽ theo ảnh thật.

Mỗi NPC: (id, tên, "File:..." ảnh Wikimedia đã soát bằng mắt hoặc None, mô tả tiếng Anh, cao, rộng, [câu nói]).
- Có ảnh: trang phục / con vật / đồ nghề đặc trưng phải giống ảnh.
- None: chỉ dùng cho đồ thường ngày (nón lá, áo lao động, quân phục...) không cần kiểm chứng.
Câu nói là sự thật về tỉnh (đừng bịa) hoặc lời rao / chào hỏi.
Cao / rộng là đơn vị logic của game (cư dân cao 13).
"""

NPCS = {
    "lai-chau": [
        ("ha-nhi", "Cô gái Hà Nhì",
         "File:Woman's costume, Ha Nhi, Muong Te, Lai Chau, 1980 - Vietnamese Women's Museum - Hanoi, Vietnam - DSC04302.JPG",
         "a young Ha Nhi woman wearing the costume from the photo: short black jacket with wide stripes of red, orange, "
         "blue and white on the sleeves and an embroidered front edge, over a long plain dark indigo skirt-tunic reaching "
         "the ankles, black head wrap, walking with a small woven bamboo basket", 15, 14,
         ["Chào khách từ xa đến bản!", "Người Hà Nhì sống nhiều ở Mường Tè, Lai Châu."]),
        ("lu", "Bà người Lự", "File:Người Lự ở Lai Châu.jpg",
         "an older Lu woman exactly as in the photo: black indigo jacket crossing over the chest with colorful embroidered "
         "trim, a skirt with bright horizontal stripes of red, green, white and purple, tall black turban wrapped around "
         "the head, holding a folded piece of woven cloth", 15, 14,
         ["Vải dệt tay của người Lự đẹp không?", "Người Lự ở Tam Đường, Lai Châu."]),
        ("hmong-lc", "Cô gái H'Mông", "File:Apron, Hmong, Lai Chau, 1991, view 1 - Vietnamese Women's Museum - Hanoi, Vietnam - DSC03777.JPG",
         "a Hmong girl in a dark indigo jacket and pleated knee-length skirt, wearing in front the long narrow apron from "
         "the photo (red-orange cloth densely embroidered with small diamond patterns), dark leg wraps, carrying a tall "
         "woven bamboo back basket", 15, 14,
         ["Chào bạn! Lên chợ phiên với mình không?", "Áo váy này mình tự thêu đấy."]),
        ("sam", "Người đi hái sâm", None,
         "a man in a dark padded jacket, dark trousers and rubber boots, a woven bamboo basket on his back, holding a "
         "small bunch of green leafy herb plants with roots in one hand and a short digging stick in the other", 15, 14,
         ["Đèo Ô Quy Hồ nối Lai Châu với Lào Cai.", "Trên núi cao sương lạnh lắm, mặc ấm vào nhé!"]),
    ],
    "dien-bien": [
        ("xoe", "Cô gái múa xòe",
         "File:Ambassador Ted Osius’s Visit to HIV AIDS Programs in Dien Bien (29564030532).jpg",
         "a Thai woman dancing xoe as in the photo: short fitted bright blouse (yellow or white) with a row of small silver "
         "buttons, long black tube skirt to the ankles, hair in a high bun, waving a long bright pink scarf in both hands "
         "(draw only one dancer, no stage, no crowd)", 15, 20,
         ["Xòe hoa nắm tay nhau thật vui!", "Nghệ thuật Xòe Thái là di sản văn hóa của nhân loại."]),
        ("hmong-dan-moi", "Bà H'Mông thổi đàn môi", "File:Hmong woman playing Dan Moi, Vietnam.jpg",
         "an older Hmong woman exactly as in the photo: dark indigo jacket with colorful embroidered collar and pink-striped "
         "cuffs, black cloth head wrap, silver bracelets, holding a tiny brass mouth harp (dan moi) to her lips with both "
         "hands", 15, 12,
         ["Tiếng đàn môi để nói lời thương đấy.", "Chào bạn, ăn mèn mén chưa?"]),
        ("lua-muong-thanh", "Bác nông dân Mường Thanh", None,
         "a farmer man in a conical hat, faded blue shirt and rolled-up trousers, carrying a big sheaf of golden ripe rice "
         "on his shoulder and a sickle in his hand", 15, 16,
         ["Cánh đồng Mường Thanh là cánh đồng lớn nhất Tây Bắc.", "Gạo Điện Biên dẻo thơm lắm!"]),
        ("cuu-chien-binh", "Cựu chiến binh", None,
         "an old veteran with white hair in an olive-green army uniform with a few medals on the chest and an olive-green "
         "pith helmet (mu coi), standing straight and saluting", 15, 12,
         ["Chiến thắng Điện Biên Phủ ngày 7 tháng 5 năm 1954.", "Đồi A1 ngày xưa đánh nhau ác liệt lắm."]),
    ],
    "son-la": [
        ("theu-pieu", "Cô gái thêu khăn piêu",
         "File:Turban with 8-petal flowers in running stitch, Thai Den, Son La, 1990 - Vietnamese Women's Museum - Hanoi, Vietnam - DSC03735.JPG",
         "a Black Thai woman sitting on a low stool embroidering a khan pieu head scarf like the one in the photo (black "
         "cloth with big colorful diamond and flower motifs in red, yellow, green at both ends), short dark fitted blouse "
         "with silver buttons, long black tube skirt, hair in a bun", 13, 18,
         ["Khăn piêu là quà con gái Thái tặng người thương.", "Người Thái đen ở Sơn La đông lắm đấy."]),
        ("hai-che", "Người hái chè Mộc Châu", "File:Chemocchau.jpg",
         "a tea picker as in the photo: conical hat, long-sleeved shirt and trousers, a woven basket at the hip, picking "
         "young green tea leaves with one hand (draw only the person, no tea rows)", 15, 14,
         ["Đồi chè trái tim Mộc Châu đẹp lắm!", "Chè non hái lúc sớm mai là thơm nhất."]),
        ("hmong-moc-chau", "Cô gái H'Mông Mộc Châu", "File:Thị trấn Mộc Châu, Sơn La.jpg",
         "a Hmong woman in festive dress like the people in the photo of Moc Chau town: dark jacket with colorful striped "
         "sleeves and embroidered collar, wide pleated knee-length skirt with red and pink bands, colorful apron, dark leg "
         "wraps, holding a closed umbrella", 15, 14,
         ["Tết H'Mông lên Mộc Châu chơi nhé!", "Váy xòe đẹp nên phải mặc đi chợ chứ!"]),
        ("bo-sua", "Người nuôi bò sữa", None,
         "a dairy farmer in a blue work jacket, cap and rubber boots, holding a metal milk can, leading a black-and-white "
         "Holstein dairy cow on a rope", 15, 30,
         ["Sữa bò Mộc Châu tươi ngon đây!", "Cao nguyên Mộc Châu mát nên bò sữa khỏe."]),
    ],
    "hoa-binh": [
        ("muong", "Cô gái Mường",
         "File:Costume, Muong, Hoa Binh, 1980, view 1, cotton, belt with extra silk thread - Vietnamese Women's Museum - Hanoi, Vietnam - DSC03870.JPG",
         "a Muong woman in the costume from the photo: short plain cream-white blouse, very long dark skirt with a wide "
         "decorated waistband in stripes of red, blue-green and white just under the chest, white head scarf", 15, 12,
         ["Chào khách đến với đất Mường Hòa Bình!", "Mời vào nhà sàn uống rượu cần."]),
        ("cong-chieng", "Nghệ nhân cồng chiêng Mường", "File:Bo cong (gong set), Muong - Vietnam Museum of Ethnology - Hanoi, Vietnam - DSC02727.JPG",
         "a Muong man in a dark indigo shirt and trousers with a white head cloth, holding up by a cord one round bronze "
         "gong with a raised central boss like those in the photo, striking it with a padded wooden stick", 15, 16,
         ["Tiếng cồng chiêng Mường vang khắp bản!", "Mùa xuân bản Mường đánh chiêng mừng năm mới."]),
        ("dao-tien", "Cô gái Dao Tiền", "File:Turban, Dao Tien, Hoa Binh, late 20th century, cotton, aluminum - Vietnamese Women's Museum - Hanoi, Vietnam - DSC03965.JPG",
         "a Dao Tien woman wearing the turban from the photo (a tall cylindrical head wrap in bright red woven cloth with "
         "fine stripes, dark top edge and two red tassels), long dark indigo tunic and dark trousers, carrying a small "
         "rattan basket", 15, 12,
         ["Người Dao Tiền vẽ hoa văn lên vải bằng sáp ong đấy.", "Chào bạn ghé bản!"]),
        ("cam-cao-phong", "Người trồng cam Cao Phong", None,
         "a farmer woman in a conical hat and a long-sleeved floral shirt, carrying a shoulder pole with two baskets "
         "heaped with round orange-green oranges with leaves", 15, 24,
         ["Cam Cao Phong ngọt mát đây!", "Hồ thủy điện Hòa Bình nằm trên sông Đà."]),
    ],
}
