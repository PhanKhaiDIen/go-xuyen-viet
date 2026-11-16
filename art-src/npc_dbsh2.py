"""NPC bản địa vùng ĐBSH, đợt 2: thêm 2 người mỗi tỉnh để đủ 4 NPC / tỉnh (người dùng 16/11/2026:
"4 npc, 3 thợ xây"). 2 NPC đầu ở npc_dbsh.py — không lặp vai / id.

Mỗi NPC: (id, tên, "File:..." ảnh Wikimedia đã soát bằng mắt hoặc None, mô tả tiếng Anh, cao, rộng, [câu nói]).
- Có ảnh: trang phục / con vật / đồ nghề đặc trưng phải giống ảnh.
- None: chỉ dùng cho đồ thường ngày (nón lá, áo lao động, đồng phục...) không cần kiểm chứng.
Câu nói là sự thật về tỉnh (đừng bịa) hoặc lời rao / chào hỏi.
Cao / rộng là đơn vị logic của game (cư dân cao 13).
"""

NPCS = {
    "ha-noi": [
        ("com-vong", "Cô bán cốm làng Vòng", "File:Com-lang-vong.jpg",
         "a young woman in a conical hat, light brown blouse and black trousers, holding a flat round bamboo basket lined "
         "with big green leaves and heaped with flat pale-green young rice flakes (com), like the com in the photo", 15, 16,
         ["Cốm làng Vòng thơm mùi lúa non đây!", "Mùa thu Hà Nội là mùa cốm."]),
        ("gom-bat-trang", "Thợ gốm Bát Tràng", "File:Bát Tràng DSC 0096.JPG",
         "a potter man in a plain shirt and a clay-stained apron holding a white teapot and a small stack of bowls painted "
         "with cobalt-blue patterns, the blue-and-white ware like the pieces in the photo", 15, 14,
         ["Làng gốm Bát Tràng nằm bên bờ sông Hồng.", "Chén bát này nung trong lò cả ngày đó!"]),
    ],
    "bac-ninh": [
        ("tranh-dong-ho", "Nghệ nhân tranh Đông Hồ", "File:Đám cưới chuột.JPG",
         "an old folk-print artisan in a brown tunic and black turban (khan xep) holding up a finished woodblock print, the "
         "print is the 'Mouse wedding' painting from the photo (cream paper, black outlines, red, yellow and green mice)", 15, 16,
         ["Tranh Đông Hồ in bằng ván gỗ trên giấy điệp.", "Làng tranh Đông Hồ ở Thuận Thành, Bắc Ninh."]),
        ("banh-phu-the", "Người bán bánh phu thê", "File:Bánh phu thê năm 2012.jpg",
         "a woman in a conical hat and a light blouse carrying a round red tray full of small square green leaf-wrapped cakes "
         "(banh phu the) each tied with a red strip, exactly like the cakes in the photo", 15, 16,
         ["Bánh phu thê Đình Bảng dùng trong lễ cưới hỏi.", "Bánh xu xê đây, dẻo thơm lắm!"]),
    ],
    "vinh-phuc": [
        ("gom-huong-canh", "Thợ gốm Hương Canh", None,
         "a potter woman in a brown work blouse, trousers rolled up and a scarf on her head, hugging a big round unglazed "
         "reddish-brown clay jar", 15, 14,
         ["Làng gốm Hương Canh ở Bình Xuyên, Vĩnh Phúc.", "Chum vại này đựng nước mưa mát lắm!"]),
        ("tho-moc", "Thợ mộc Thanh Lãng", None,
         "a carpenter man in a sleeveless vest and work trousers, a pencil behind his ear, carrying a long wooden plank on "
         "his shoulder and a hand saw in the other hand", 15, 20,
         ["Làng mộc Thanh Lãng ở Bình Xuyên quanh năm tiếng cưa đục.", "Gỗ tốt thì bàn ghế mới bền!"]),
    ],
    "hai-duong": [
        ("banh-dau-xanh", "Người bán bánh đậu xanh", "File:Bánh đậu xanh.jpg",
         "a cheerful woman in a light blouse holding a stack of small boxes and an open tray of small square pale-yellow "
         "mung-bean cakes, the cakes like the ones in the photo", 15, 14,
         ["Bánh đậu xanh Hải Dương uống với trà là ngon nhất.", "Mua vài hộp làm quà đi!"]),
        ("gom-chu-dau", "Thợ gốm Chu Đậu", "File:Vietnam, forno di chu dau, piatto da esportazione con decoro floreale, 1450-1550 ca.jpg",
         "a potter man in a plain work shirt, apron and rolled-up trousers holding up a big round plate painted in cobalt "
         "blue on white with a central flower and leafy rings, exactly like the plate in the photo", 15, 14,
         ["Gốm Chu Đậu ở Nam Sách, Hải Dương.", "Gốm men lam Chu Đậu xưa từng theo thuyền buôn đi xa."]),
    ],
    "hai-phong": [
        ("banh-da-cua", "Cô bán bánh đa cua", "File:Bánh đa cua Hải Phòng (27.2 (1).jpg",
         "a woman vendor in an apron and a cloth cap sitting on a low stool behind a big pot of crab broth, holding out a "
         "white bowl of brown flat rice noodles in reddish crab soup with greens, like the bowl in the photo", 13, 20,
         ["Bánh đa cua Hải Phòng nóng hổi đây!", "Sợi bánh đa đỏ nấu với riêu cua đồng."]),
        ("kiem-lam-cat-ba", "Kiểm lâm Cát Bà", None,
         "a forest ranger in an olive-green uniform and cap, holding binoculars up to his eyes, a small backpack on his back",
         15, 12,
         ["Voọc Cát Bà chỉ sống trên quần đảo Cát Bà.", "Đi rừng nhớ giữ yên lặng nhé!"]),
    ],
    "hung-yen": [
        ("tuong-ban", "Người làm tương Bần", "File:Lang nghe tuong Ban Hung Yen.jpg",
         "a woman in a conical hat and work clothes lifting the woven lid off a big brown glazed earthenware jar of fermented "
         "soybean sauce, the jar and lid look like the ones in the photo", 15, 16,
         ["Tương Bần ủ trong chum sành phơi nắng.", "Chấm rau muống luộc với tương là đúng vị!"]),
        ("hoa-van-giang", "Người trồng hoa Văn Giang", None,
         "a man in a straw hat and a short-sleeved shirt pushing a bicycle loaded with pots of bright yellow chrysanthemums "
         "and a small kumquat tree", 15, 26,
         ["Làng hoa Xuân Quan ở Văn Giang tấp nập dịp Tết.", "Mua chậu hoa về chơi Tết không?"]),
    ],
    "ha-nam": [
        ("lua-nha-xa", "Thợ dệt lụa Nha Xá", None,
         "a woman in a simple blouse sitting at a small wooden hand loom weaving a length of shiny off-white silk", 13, 22,
         ["Làng lụa Nha Xá nằm ven sông Hồng ở Duy Tiên.", "Lụa dệt tay mặc mát lắm!"]),
        ("ca-kho-vu-dai", "Người kho cá Vũ Đại", None,
         "a man in a brown shirt sitting on a tiny stool tending a round clay pot (nieu dat) of braised fish on a small "
         "wood-fire stove, a wisp of steam rising", 13, 18,
         ["Cá kho làng Vũ Đại kho trong niêu đất cả ngày.", "Làng Vũ Đại là làng của Chí Phèo trong truyện Nam Cao."]),
    ],
    "thai-binh": [
        ("cham-bac", "Thợ chạm bạc Đồng Xâm", None,
         "a silversmith man in a plain shirt sitting cross-legged on a low wooden bench, tapping a small hammer and chisel "
         "on a shiny silver bowl", 13, 18,
         ["Làng chạm bạc Đồng Xâm ở Kiến Xương, Thái Bình.", "Chạm một cái bát bạc mất nhiều ngày đó!"]),
        ("canh-ca", "Người bán canh cá Quỳnh Côi", None,
         "a woman in a conical hat and a checked blouse standing behind a big steaming pot, holding a bowl of fish noodle "
         "soup and a ladle", 15, 18,
         ["Canh cá Quỳnh Côi nóng hổi đây!", "Bánh đa với cá rô đồng, ăn là nhớ."]),
    ],
    "nam-dinh": [
        ("cong-nhan-det", "Công nhân dệt Nam Định", None,
         "a woman textile worker in a light blue factory uniform and a white cloth cap, carrying a big spool of cotton yarn "
         "in her arms", 15, 14,
         ["Nam Định là thành phố dệt nổi tiếng từ xưa.", "Ca sáng đã dệt xong cả cuộn vải!"]),
        ("duc-dong", "Thợ đúc đồng Tống Xá", None,
         "a bronze caster man in a heat-stained work shirt, gloves and a cloth face mask, holding a small bronze bell by "
         "its handle", 15, 14,
         ["Làng đúc đồng Tống Xá ở Ý Yên, Nam Định.", "Đúc chuông đồng phải nấu đồng thật nóng!"]),
    ],
    "ninh-binh": [
        ("coi-kim-son", "Thợ dệt chiếu cói Kim Sơn", "File:Sedge mat manufacture 03.jpg",
         "an old woman in a purple blouse and dark trousers sitting on the floor at a low wooden weaving frame, pushing sedge "
         "strands into a red-and-cream striped sedge mat, exactly as in the photo", 13, 24,
         ["Cói Kim Sơn trồng ở vùng đất bãi ven biển.", "Chiếu cói nằm mát cả mùa hè!"]),
        ("tho-da", "Thợ đá Ninh Vân", None,
         "a stone carver in a dusty grey work shirt, cloth cap and face mask, tapping a chisel with a mallet on a small "
         "grey stone lion statue", 15, 20,
         ["Làng đá mỹ nghệ Ninh Vân ở Hoa Lư, Ninh Bình.", "Đục đá phải kiên nhẫn từng nhát một."]),
    ],
}
