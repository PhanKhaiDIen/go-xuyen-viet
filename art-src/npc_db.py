"""NPC bản địa vùng Đông Bắc: mỗi tỉnh 4 người mặc trang phục / làm việc đặc trưng (người dùng 16/11/2026:
"4 npc, 3 thợ xây").

Mỗi NPC: (id, tên, "File:..." ảnh Wikimedia đã soát bằng mắt hoặc None, mô tả tiếng Anh, cao, rộng, [câu nói]).
- Có ảnh: trang phục / con vật / đồ nghề đặc trưng phải giống ảnh.
- None: chỉ dùng cho đồ thường ngày (nón lá, áo lao động, áo phản quang...) không cần kiểm chứng.
Câu nói là sự thật về tỉnh (đừng bịa) hoặc lời rao / chào hỏi.
Cao / rộng là đơn vị logic của game (cư dân cao 13).
Lưu ý: Thái Nguyên, Bắc Giang chưa có ảnh nào (đồ thường ngày).
"""

NPCS = {
    "ha-giang": [
        ("lo-lo", "Cô gái Lô Lô",
         "File:Woman's costume, Black Lo Lo, Ha Giang province - Vietnam National Museum of Fine Arts - Hanoi, Vietnam - DSC05139.JPG",
         "a Lo Lo woman wearing the Black Lo Lo costume from the photo: black jacket with sleeves made of many bands of "
         "colorful patchwork triangles, long dark tunic with patterned panels, black head wrap", 15, 14,
         ["Chào bạn, lên Lũng Cú chơi nhé!", "Người Lô Lô sống dưới chân cột cờ Lũng Cú."]),
        ("me-hmong", "Mẹ H'Mông đi chợ", "File:Mèo Vạc market - 06.jpg",
         "a H'Mong mother as in the photo: bright pink long-sleeved blouse, green head scarf, pleated skirt, carrying her "
         "baby in a cloth carrier on her back", 15, 14,
         ["Đi chợ phiên Mèo Vạc thôi!", "Chợ phiên họp theo tuần, đông vui lắm."]),
        ("dat-bo", "Người dắt bò chợ phiên", "File:A corner in Dong Van Market.jpg",
         "a H'Mong man in a dark jacket and dark trousers leading a light brown cow with short horns by a rope, like the "
         "cattle at the market in the photo (draw only the man and his cow)", 15, 30,
         ["Bò này khỏe lắm, mua không?", "Chợ phiên Đồng Văn có cả chợ bán bò."]),
        ("lai-do-nho-que", "Người lái thuyền Nho Quế", None,
         "a young boatman in a plain grey jacket and a cap, holding a long bamboo pole for pushing a boat", 15, 14,
         ["Sông Nho Quế chảy dưới chân đèo Mã Pì Lèng.", "Lên thuyền ngắm hẻm Tu Sản nào!"]),
    ],
    "cao-bang": [
        ("co-tay", "Cô gái Tày áo chàm",
         "File:Costume, Tay, Cao Bang, 1962, handmade cotton, indigo - Vietnamese Women's Museum - Hanoi, Vietnam - DSC03864.JPG",
         "a Tay woman in the plain indigo costume from the photo: long dark indigo tunic buttoned at the right side, "
         "dark trousers, indigo head scarf, a thin blue band on the sleeves", 15, 12,
         ["Chào khách lên Cao Bằng!", "Áo chàm của người Tày nhuộm từ lá chàm."]),
        ("hat-then", "Nghệ nhân hát then", "File:Dan Tinh lute from Vietnam.jpg",
         "a Then singer in a long dark indigo tunic and head scarf, sitting and playing a dan tinh lute exactly like the "
         "one in the photo: round gourd body and a long thin wooden neck", 13, 18,
         ["Tiếng đàn tính gọi bạn về!", "Thực hành Then là di sản văn hóa phi vật thể của nhân loại."]),
        ("tho-ren", "Thợ rèn Nùng",
         "File:563 Das Volk der Nung ist bekannt für seine Schmiedekünste.JPG",
         "a Nung blacksmith in dark work clothes holding a hammer, standing by a rack of hand-forged knives, sickles and "
         "tools like the ones hanging in the photo", 15, 18,
         ["Dao rèn tay sắc lắm!", "Làng rèn Phúc Sen của người Nùng An nổi tiếng khắp vùng."]),
        ("hat-de", "Người bán hạt dẻ", None,
         "a woman in a warm padded jacket and wool scarf sitting beside a big basket of roasted brown chestnuts, holding "
         "a paper cone of chestnuts", 13, 18,
         ["Hạt dẻ Trùng Khánh rang nóng đây!", "Gần đây có thác Bản Giốc đẹp lắm."]),
    ],
    "lao-cai": [
        ("hmong-den", "Cô gái H'Mông đen", "File:Hmong women in Sa Pa.jpg",
         "a Black H'Mong woman as in the photo: dark indigo jacket and short indigo skirt, indigo leg wraps, sitting on "
         "a low stool and embroidering a piece of cloth", 13, 14,
         ["Mua vải thêu không bạn ơi?", "Sa Pa có ruộng bậc thang đẹp lắm."]),
        ("dao-do", "Bà Dao đỏ", "File:Red Dao seamstress, Vietnam.jpg",
         "an older Red Dao woman as in the photo: big red turban-like headdress, dark indigo jacket with red embroidered "
         "trim, holding a strip of colorful embroidered cloth", 15, 14,
         ["Khăn đỏ là của người Dao đỏ đấy!", "Tắm lá thuốc người Dao cho khỏe người."]),
        ("hmong-hoa", "Cô gái H'Mông hoa", "File:2007-12-09 Bac Ha market, Flower Hmong girl.jpg",
         "a Flower H'Mong girl as in the photo: many-colored striped and embroidered blouse and wide skirt with bright "
         "pink, blue and red bands, colorful head scarf, a small woven basket", 15, 14,
         ["Đi chợ Bắc Hà ngày Chủ nhật nhé!", "Váy hoa H'Mông thêu tay nhiều tháng mới xong."]),
        ("giay", "Cô gái Giáy", "File:Tả Van的Giáy婦女.jpg",
         "a Giay woman as in the photo: pale patterned blouse fastened at the side with a colorful band at the collar and "
         "cuffs, dark trousers, hair tied with a head band", 15, 12,
         ["Chào bạn đến bản Tả Van!", "Người Giáy sống ở thung lũng Mường Hoa."]),
    ],
    "bac-kan": [
        ("hong-khong-hat", "Người bán hồng không hạt", "File:Bac Kan seedless persimmon.jpg",
         "a woman in a plain brown jacket and conical hat carrying a basket of yellow-orange persimmons with green "
         "calyxes like the fruit in the photo", 15, 16,
         ["Hồng không hạt Bắc Kạn đây!", "Hồng chín vào mùa thu, ngọt lắm."]),
        ("ba-tay", "Bà Tày", "File:Tay Women.jpg",
         "an old Tay grandmother as in the photo: loose long-sleeved blue tunic, black head wrap, dark trousers, sitting "
         "on a little stool", 13, 12,
         ["Vào nhà sàn uống chén nước đã!", "Người Tày là dân tộc đông nhất Bắc Kạn."]),
        ("thuyen-ba-be", "Người chèo thuyền Ba Bể", None,
         "a man in a plain dark jacket sitting in a long narrow wooden canoe, holding a single wooden paddle (draw the "
         "canoe without water)", 13, 30,
         ["Hồ Ba Bể là hồ nước ngọt tự nhiên lớn nhất Việt Nam.", "Ngồi yên nhé, thuyền đi đây!"]),
        ("mien-dong", "Người phơi miến dong", None,
         "a woman in a plain work shirt and head scarf carrying a bamboo rack hung with long grey-white glass noodles to "
         "dry", 15, 20,
         ["Miến dong Na Rì dai ngon lắm!", "Phơi nắng mấy hôm là xong mẻ miến."]),
    ],
    "lang-son": [
        ("hai-hoi", "Người thu hái hoa hồi", "File:Star anise seeds.jpg",
         "a woman in a plain dark jacket and head scarf carrying a woven basket full of brown star anise pods exactly "
         "like those in the photo, holding one star-shaped pod up", 15, 16,
         ["Hoa hồi Lạng Sơn thơm lắm!", "Hồi là đặc sản nổi tiếng của xứ Lạng."]),
        ("lon-quay", "Người bán lợn quay", None,
         "a cook in a white apron holding a big crispy roast pig with shiny red-brown skin on a tray", 15, 20,
         ["Lợn quay lá mắc mật đây!", "Ăn lợn quay Lạng Sơn phải chấm nước sốt chua ngọt."]),
        ("na-chi-lang", "Người bán na Chi Lăng", None,
         "a woman in a conical hat and plain blouse carrying a shoulder pole with two baskets of green custard apples",
         15, 24,
         ["Na Chi Lăng chín rồi đây!", "Na trồng trên núi đá vôi ngọt lắm."]),
        ("bien-phong", "Bộ đội biên phòng", None,
         "a border guard soldier in a green uniform and a green peaked cap with a red star badge, standing straight", 15, 12,
         ["Chào đồng bào!", "Lạng Sơn có cửa khẩu Hữu Nghị ở biên giới phía Bắc."]),
    ],
    "tuyen-quang": [
        ("pa-then", "Cô gái Pà Thẻn", "File:Pa Then.JPG",
         "a Pa Then girl as in the photo: bright red woven turban-like headdress, red long-sleeved jacket and skirt with "
         "bands of woven patterns, long braids", 15, 14,
         ["Người Pà Thẻn có lễ nhảy lửa đấy!", "Chào bạn đến Lâm Bình!"]),
        ("cam-sanh", "Người trồng cam sành", None,
         "a farmer in a plain shirt and conical hat holding a basket of round green-orange king oranges with bumpy skin",
         15, 16,
         ["Cam sành Hàm Yên ngọt lắm!", "Mùa cam vào cuối năm."]),
        ("long-den", "Người rước đèn Trung thu", None,
         "a young man in a red T-shirt holding up a big glowing star-shaped paper lantern on a bamboo pole", 15, 16,
         ["Tuyên Quang có lễ hội Thành Tuyên vào dịp Trung thu.", "Rước đèn vui lắm!"]),
        ("dao-quan-trang", "Cô gái Dao Quần Trắng",
         "File:Headdress 1, Dao Quan Trang, Tuyen Quang, 1980 - Vietnamese Women's Museum - Hanoi, Vietnam - DSC03719.JPG",
         "a Dao Quan Trang (White-Trousers Dao) woman: on her head the black triangular headscarf from the photo, "
         "embroidered with a red and white eight-pointed star and hanging red-orange tassels at the point; dark indigo "
         "long-sleeved jacket and plain WHITE trousers", 15, 14,
         ["Người Dao Quần Trắng mặc quần màu trắng nên có tên như vậy.", "Chào bạn đến Tuyên Quang!"]),
    ],
    "yen-bai": [
        ("hmong-mcc", "Cô gái H'Mông Mù Cang Chải", "File:PXL 20230910 035616715.PORTRAIT.jpg",
         "a young H'Mong girl as in the photo: pink and purple embroidered H'Mong blouse and pleated skirt, holding a "
         "bunch of golden rice stalks", 15, 14,
         ["Mùa lúa chín Mù Cang Chải vàng cả núi!", "Ruộng bậc thang ở đây đẹp nổi tiếng."]),
        ("che-shan", "Người hái chè Shan tuyết", "File:Suoi Giang tea.JPG",
         "a tea picker in a plain jacket and head scarf with a basket on her back, holding a twig of the old tea tree "
         "from the photo (gnarled branches, pale silvery leaves)", 15, 16,
         ["Chè Shan tuyết Suối Giàng đây!", "Cây chè cổ ở Suối Giàng có cây hàng trăm năm tuổi."]),
        ("boc-que", "Người bóc vỏ quế", None,
         "a man in plain work clothes sitting and peeling bark from a cinnamon log with a knife, a bundle of rolled "
         "brown cinnamon bark beside him", 13, 20,
         ["Quế Văn Yên thơm lắm!", "Phơi quế khô rồi mới đem bán."]),
        ("xoe-muong-lo", "Cô gái Thái múa xòe", "File:Muong Lo, Nghia Lo market.jpg",
         "a Thai woman of Muong Lo wearing the costume on the white mannequin in the photo: tight short white blouse with "
         "a vertical row of small silver buttons down the front, bright green sash at the waist, long plain black tube "
         "skirt, black hair tied in a high bun; holding a small open fan for the xoe dance (draw only the woman)", 15, 14,
         ["Nghệ thuật Xòe Thái là di sản văn hóa của nhân loại.", "Nhất Thanh, nhì Lò: cánh đồng Mường Lò rộng lắm!"]),
    ],
    "thai-nguyen": [
        ("hai-che", "Cô hái chè Tân Cương", None,
         "a woman in a conical hat, long-sleeved shirt and gloves, with a woven basket on her hip, picking tea leaves",
         15, 14,
         ["Chè Tân Cương nước xanh, vị ngọt hậu!", "Thái Nguyên là vùng chè nổi tiếng."]),
        ("sao-che", "Người sao chè", None,
         "a man in a plain shirt sitting by a big metal pan over a stove, stirring tea leaves with his hands", 13, 20,
         ["Sao chè phải đều tay mới thơm.", "Mời bạn uống chén chè mới."]),
        ("cong-nhan-dien-tu", "Công nhân điện tử", None,
         "a young factory worker in a light blue uniform, white cap and face mask, holding a smartphone circuit board",
         15, 12,
         ["Hết ca rồi, về thôi!", "Thái Nguyên có nhiều nhà máy điện tử lớn."]),
        ("gang-thep", "Công nhân gang thép", None,
         "a steel worker in a silver heat-proof coat and helmet with a face visor, holding a long iron rod", 15, 14,
         ["Khu Gang thép Thái Nguyên có từ thập niên 1960.", "Lò nóng lắm, đứng xa nhé!"]),
    ],
    "phu-tho": [
        ("hat-xoan", "Đào hát Xoan", "File:Hatxoan.jpg",
         "a Xoan singer as in the photo: long red tunic over white trousers, red head wrap, holding a small fan", 15, 14,
         ["Hát Xoan Phú Thọ là di sản văn hóa của nhân loại.", "Mời bạn nghe một khúc Xoan!"]),
        ("buoi", "Người hái bưởi Đoan Hùng", "File:Bưởi Bằng Luân.jpg",
         "a farmer in a plain shirt and conical hat carrying a basket of round yellow-green pomelos like those in the photo",
         15, 16,
         ["Bưởi Đoan Hùng ngọt mát đây!", "Bưởi Bằng Luân là đặc sản Đoan Hùng."]),
        ("muong", "Cô gái Mường",
         "File:Costume, Muong, Hoa Binh, 1980, view 1, cotton, belt with extra silk thread - Vietnamese Women's Museum - Hanoi, Vietnam - DSC03870.JPG",
         "a Muong woman in the costume from the photo: short light-colored blouse, long dark tube skirt with a wide "
         "patterned waistband, white head scarf", 15, 12,
         ["Chào bạn, người Mường mời rượu cần!", "Phú Thọ có nhiều bản người Mường."]),
        ("banh-chung", "Người gói bánh chưng", None,
         "a man in a plain brown shirt sitting on a low stool, wrapping a square sticky rice cake in green dong leaves "
         "and tying it with bamboo strips", 13, 18,
         ["Giỗ Tổ Hùng Vương vào mùng 10 tháng 3 âm lịch.", "Bánh chưng gói vuông cho đẹp!"]),
    ],
    "bac-giang": [
        ("hai-vai", "Người hái vải Lục Ngạn", None,
         "a farmer in a conical hat and long-sleeved shirt standing on a short bamboo ladder, holding a bunch of red "
         "lychees", 15, 16,
         ["Vải thiều Lục Ngạn chín rồi!", "Mùa vải vào khoảng tháng 6."]),
        ("mi-chu", "Người phơi mì Chũ", None,
         "a woman in a plain blouse and head scarf carrying a bamboo rack with bundles of brown rice noodles drying",
         15, 20,
         ["Mì Chũ làm từ gạo, dai mà thơm.", "Mua mì Chũ về làm quà nhé!"]),
        ("ga-yen-the", "Người nuôi gà đồi Yên Thế", None,
         "a farmer in a plain shirt holding a brown rooster under one arm and a small basket of grain", 15, 14,
         ["Gà đồi Yên Thế chắc thịt lắm!", "Yên Thế là đất của nghĩa quân Hoàng Hoa Thám."]),
        ("banh-da", "Người làm bánh đa nem Thổ Hà", None,
         "a woman in a conical hat carrying a bamboo drying rack with round thin white rice paper sheets", 15, 18,
         ["Làng Thổ Hà nổi tiếng bánh đa nem.", "Bánh phơi nắng mới giòn."]),
    ],
    "quang-ninh": [
        ("dao-thanh-phan", "Cô gái Dao Thanh Phán",
         "File:Costume, Dao Thanh Phan, Quang Ninh, 2004, industrial cotton and dyes - Vietnamese Women's Museum - Hanoi, Vietnam - DSC03714.JPG",
         "a Dao Thanh Phan woman in the costume from the photo: black jacket and black trousers with red and orange "
         "trim bands, red pointed headdress", 15, 12,
         ["Chào bạn đến Bình Liêu!", "Người Dao Thanh Phán sống ở miền núi Quảng Ninh."]),
        ("cha-muc", "Người bán chả mực", "File:Chả mực.jpg",
         "a woman vendor in a conical hat and plain blouse holding a plate of round golden fried squid cakes like the "
         "ones in the photo", 15, 14,
         ["Chả mực Hạ Long giòn ngon đây!", "Mực giã tay mới dai."]),
        ("tho-mo", "Thợ mỏ than", None,
         "a coal miner in dark blue work clothes with reflective stripes, a white hard hat with a headlamp, face smudged "
         "with coal dust, holding a shovel", 15, 14,
         ["Quảng Ninh là vùng than lớn nhất cả nước.", "Hết ca rồi, tắm rửa thôi!"]),
        ("su-yen-tu", "Nhà sư Yên Tử", None,
         "a Buddhist monk with a shaved head in a plain brown robe, holding a string of prayer beads", 15, 12,
         ["A Di Đà Phật!", "Yên Tử là nơi vua Trần Nhân Tông tu hành."]),
    ],
}
