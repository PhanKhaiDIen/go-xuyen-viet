"""NPC bản địa vùng Bắc Trung Bộ: mỗi tỉnh 4 người mặc trang phục / làm việc đặc trưng (người dùng 16/11/2026:
"4 npc, 3 thợ xây"). "hue" là Thừa Thiên Huế.

Mỗi NPC: (id, tên, "File:..." ảnh Wikimedia đã soát bằng mắt hoặc None, mô tả tiếng Anh, cao, rộng, [câu nói]).
- Có ảnh: trang phục / con vật / đồ nghề / món ăn đặc trưng phải giống ảnh.
- None: chỉ dùng cho đồ thường ngày (nón lá, áo lao động, áo phản quang...) không cần kiểm chứng.
Câu nói là sự thật về tỉnh (đừng bịa) hoặc lời rao / chào hỏi.
Cao / rộng là đơn vị logic của game (cư dân cao 13).
"""

NPCS = {
    "thanh-hoa": [
        ("nem-chua", "Cô bán nem chua", "File:Nem chua.jpg",
         "a woman vendor in a conical hat and a light blouse carrying a flat round bamboo tray piled with small packets of "
         "nem chua wrapped in green leaves; one opened packet shows the pink fermented pork with a slice of garlic and a "
         "red chili, as in the photo", 15, 18,
         ["Nem chua Thanh Hóa đây, chua chua cay cay!", "Mua về làm quà đi bạn ơi!"]),
        ("trong-dong", "Người giữ trống đồng", "File:Tambour-song-da2.jpg",
         "a museum guide in a white shirt and dark trousers standing beside a dark green-bronze Dong Son drum like the one "
         "in the photo (wide flat top face with engraved rings, bulging upper body, waist and flared foot, small handles), "
         "pointing at it with one hand", 15, 22,
         ["Văn hóa Đông Sơn mang tên làng Đông Sơn ở Thanh Hóa.", "Mặt trống đồng có hình mặt trời và chim Lạc."]),
        ("chieu-coi", "Người dệt chiếu cói Nga Sơn", None,
         "an older woman in a brown blouse and a head scarf sitting on a low stool beside a rolled-up sedge mat with red "
         "and green woven patterns, holding a bundle of dried pale sedge stalks", 13, 22,
         ["Chiếu cói Nga Sơn nằm mát lắm!", "Cói trồng ở vùng đất ven biển Nga Sơn."]),
        ("hai-san", "Cô bán hải sản Sầm Sơn", None,
         "a woman in a conical hat, a cloth face mask pulled down, long-sleeved shirt and rolled-up trousers, carrying a "
         "big round woven basket of crabs, shrimp and squid on her hip", 15, 16,
         ["Cua ghẹ tươi rói mới lên thuyền đây!", "Biển Sầm Sơn đông khách mỗi mùa hè."]),
    ],
    "nghe-an": [
        ("cam-vinh", "Người bán cam Vinh", "File:Giỏ cam Vinh - một giống cam Đặc sản vùng Nghệ An.JPG",
         "a man in a conical hat and a brown shirt holding a woven rattan basket with a tall handle filled with round "
         "green-yellow Vinh oranges with a few leaves, like the basket in the photo", 15, 14,
         ["Cam Vinh vỏ xanh mà ruột ngọt lắm!", "Mua một giỏ về làm quà nhé!"]),
        ("det-tho-cam", "Cô gái Thái dệt thổ cẩm", "File:Traditional weaving of Thai people in in Con Cuong, Nghe An.jpg",
         "a Thai woman in a short dark fitted blouse and long black tube skirt, hair in a bun, holding up a long woven "
         "brocade panel with bright geometric diamond and star patterns in red, yellow, green and white like the textiles "
         "in the photo", 15, 16,
         ["Thổ cẩm này dệt tay ở Con Cuông đấy.", "Chào bạn, ghé bản Thái chơi nhé!"]),
        ("vi-giam", "Người hát ví giặm", None,
         "a woman singer in a plain brown four-panel tunic (ao tu than) over a black skirt, a black head wrap, holding a "
         "conical hat in front of her chest while singing", 15, 12,
         ["Dân ca Ví, Giặm Nghệ Tĩnh là di sản văn hóa của nhân loại.", "Làng Sen, Nam Đàn là quê Bác Hồ."]),
        ("che-thanh-chuong", "Người hái chè Thanh Chương", None,
         "a man in a conical hat, long-sleeved shirt and dark trousers, carrying on his back a big bamboo basket full of "
         "fresh green tea leaves", 15, 14,
         ["Nước chè xanh Nghệ An uống chát mà ngọt hậu.", "Đồi chè Thanh Chương xanh mướt!"]),
    ],
    "ha-tinh": [
        ("keo-cu-do", "Người làm kẹo cu đơ", "File:KeoCudo.JPG",
         "a man in a white shirt and apron holding up a stack of round kẹo cu đơ: two thin crispy rice-paper rounds with "
         "scorch marks sandwiching a brown peanut-molasses filling, as in the photo", 15, 14,
         ["Kẹo cu đơ Hà Tĩnh có lạc, mật mía và gừng.", "Ăn với chè xanh là đúng vị!"]),
        ("ca-tru", "Đào nương ca trù", "File:Ca trù performance.jpg",
         "a ca tru singer as in the photo: pink-red ao dai, round khan van head wrap, sitting on a mat and tapping two small "
         "wooden sticks on a little wooden clapper box (phach) in front of her", 13, 16,
         ["Ca trù là di sản cần bảo vệ khẩn cấp của nhân loại.", "Nghi Xuân, Hà Tĩnh là quê của đại thi hào Nguyễn Du."]),
        ("buoi", "Người bán bưởi Phúc Trạch", None,
         "a woman in a conical hat and floral blouse carrying a shoulder pole with two baskets of big round green-yellow "
         "pomelos", 15, 24,
         ["Bưởi Phúc Trạch ở Hương Khê múi mọng nước lắm!", "Ăn thử một múi đi!"]),
        ("thep-vung-ang", "Công nhân thép Vũng Áng", None,
         "a steel worker in a dark blue coverall with reflective stripes, white hard hat, safety goggles pushed up and thick "
         "gloves, holding a long steel hook", 15, 14,
         ["Khu kinh tế Vũng Áng ở thị xã Kỳ Anh.", "Ca này nóng như lò luyện thép!"]),
    ],
    "quang-binh": [
        ("tham-hiem", "Nhà thám hiểm hang", None,
         "a cave explorer in a bright orange caving suit, a white helmet with a headlamp, a coil of rope over the shoulder "
         "and a backpack", 15, 14,
         ["Sơn Đoòng là một trong những hang động lớn nhất thế giới.", "Nhớ đội mũ bảo hiểm khi vào hang nhé!"]),
        ("do-phong-nha", "Người chèo đò Phong Nha", "File:Phong Nha cave entrance.jpg",
         "a boatman in a conical hat sitting at the stern of a small long dark wooden boat like the one at the cave "
         "entrance in the photo, paddling with a long oar (draw the boat without water)", 13, 30,
         ["Lên đò vào động Phong Nha nào!", "Phong Nha - Kẻ Bàng là di sản thiên nhiên thế giới."]),
        ("dua-thuyen", "Tay chèo đua thuyền Lệ Thủy", None,
         "a young rower in a bright red sleeveless shirt with a matching red headband, shorts, holding a long wooden "
         "paddle upright", 15, 12,
         ["Đua thuyền trên sông Kiến Giang vui lắm!", "Hò dô! Chèo mạnh lên anh em ơi!"]),
        ("ngu-dan-nhat-le", "Ngư dân Nhật Lệ", None,
         "a fisherman in a worn conical hat, a long-sleeved shirt and rolled-up trousers, carrying a woven basket of fish "
         "on a shoulder pole and a coiled net", 15, 18,
         ["Cá tươi sông Nhật Lệ đây!", "Sông Nhật Lệ chảy qua Đồng Hới ra biển."]),
    ],
    "quang-tri": [
        ("bru-van-kieu", "Cô gái Bru - Vân Kiều",
         "File:Costume, Bru - Van Kieu, Quang Tri, 1980, view 1, handmade cotton - Vietnamese Women's Museum - Hanoi, Vietnam - DSC03896.JPG",
         "a Bru-Van Kieu woman in the costume from the photo: long-sleeved dark indigo-black cotton tunic with thin red "
         "and white trim, a dark tube skirt with wide woven bands of red, white and blue patterns near the hem, hair in a "
         "bun, carrying a small back basket", 15, 12,
         ["Người Bru - Vân Kiều sống nhiều ở Hướng Hóa.", "Chào bạn lên miền Tây Quảng Trị!"]),
        ("ca-phe-khe-sanh", "Người trồng cà phê Khe Sanh",
         "File:Khe Sanh thung lũng, th5n2023 (cây cà phê Khe Sanh, hoa cà phê trắng) (10).jpg",
         "a farmer in a conical hat and a long-sleeved shirt holding a coffee branch with dark glossy green leaves and "
         "clusters of small white coffee flowers like in the photo, a woven basket on her back", 15, 14,
         ["Cà phê Khe Sanh thơm nức đây!", "Mùa xuân hoa cà phê nở trắng đồi."]),
        ("ho-tieu", "Người hái hồ tiêu", None,
         "a man in a cap and a work shirt standing with a woven basket full of clusters of small green and red pepper "
         "berries, holding up one long string of pepper berries", 15, 14,
         ["Hồ tiêu Quảng Trị cay thơm lắm!", "Hái tiêu phải hái cả chùm đấy."]),
        ("hien-luong", "Hướng dẫn viên cầu Hiền Lương", None,
         "a young female guide in a white ao dai and a conical hat, holding a small red flag with a yellow star", 15, 12,
         ["Cầu Hiền Lương bắc qua sông Bến Hải, ở vĩ tuyến 17.", "Mời bạn qua cầu, thăm Thành cổ Quảng Trị nhé!"]),
    ],
    "hue": [
        ("ao-dai-non-la", "Cô gái áo dài nón lá", "File:Pagodo Thiên Mụ 03.jpg",
         "a young woman as in the photo at Thien Mu pagoda: long white ao dai over white trousers, conical hat (non bai "
         "tho) on her head with one hand raised to its brim", 15, 12,
         ["Nón bài thơ có thơ lồng giữa hai lớp lá.", "Chùa Thiên Mụ nằm bên bờ sông Hương."]),
        ("ca-hue", "Ca nương ca Huế", "File:Ca Huế trên sông Hương.JPG",
         "a ca Hue singer like the singer in the dark ao dai in the photo: dark purple-black ao dai, a round purple khan "
         "van head wrap, standing and singing with hands folded in front (draw only her, no stage)", 15, 12,
         ["Mời nghe ca Huế trên sông Hương!", "Nhã nhạc cung đình Huế là di sản của nhân loại."]),
        ("dan-nguyet", "Nhạc công đàn nguyệt", "File:Dàn nhạc ca Huế trên sông Huế.JPG",
         "a musician as in the photo: royal blue ao dai, blue khan dong (wrapped turban hat), seated on a low stool "
         "playing a moon lute (dan nguyet) with a round wooden body and long neck", 13, 18,
         ["Đàn nguyệt, đàn tranh hòa cùng ca Huế.", "Chào khách đến xứ Huế!"]),
        ("bun-bo", "Gánh bún bò Huế", None,
         "a woman in a conical hat and a plain blouse carrying a shoulder pole: at one end a big pot of broth with a lid, at "
         "the other a round basket with bowls, noodles and herbs", 15, 26,
         ["Bún bò Huế đây, cay thơm mùi sả!", "Ăn một tô cho ấm bụng nghe!"]),
    ],
}
