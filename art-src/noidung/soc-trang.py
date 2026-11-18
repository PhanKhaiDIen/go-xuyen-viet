"""Bản nháp nội dung tỉnh Sóc Trăng (vùng ĐBSCL) — cùng định dạng content_dnb.py / landmarks_dnb.py."""

R = "real"
FREE = "a free-standing object with NO background and NO rectangular frame"

PROVINCE = {
    "id": "soc-trang", "en": "SOC TRANG province (Khmer pagodas with flaming golden roofs: the Bat pagoda full of fruit bats, the porcelain-studded Chen Kieu pagoda, the Clay pagoda with giant candles and the huge reclining Buddha of Som Rong; Ok Om Bok moon festival and ngo long-boat races, Vung Thom pia cakes and Chinese sausage, Vinh Chau purple shallots, ST25 rice, shrimp ponds at the Hau river mouth)",
    "palette": "Khmer temple gold and saffron orange over white and pale grey walls, deep palm and tamarind green, purple shallot violet and lacquer red accents, on warm reddish earth",
    "ground": {"type": "village", "path": "#b48b63", "pathDk": "#926c48", "grass": "#5eab4e"},
    "back": [
        ("cong-phum-soc", "Cổng phum sóc Khmer", 30, 30, "a Khmer village gate: a tall white and gold gateway with a tiered pointed top and naga serpent ends on both sides"),
        ("chua-dat-set", "Chùa Đất Sét", 28, 30, "the Clay pagoda (Buu Son tu)", R),
        ("lo-banh-pia", "Lò bánh pía", 24, 26, "a Teochew bakery shophouse with a rolling shutter open on stacked bamboo trays of round flaky pia cakes, a brick oven glowing inside and red paper cake boxes piled by the door"),
        ("nha-khmer", "Nhà người Khmer", 26, 28, "a Khmer village house of dark wood raised on short stilts, a steep gable roof of grey-brown palm-leaf thatch, a wooden ladder to the porch, a big clay water jar and a betel tree beside it"),
        ("san-khau-du-ke", "Sân khấu Dù kê", 28, 30, "an open wooden Khmer folk-theatre stage under a corrugated roof, a gilded pointed proscenium frame with naga ends, a painted forest-palace backdrop, a red curtain pulled to the side and two small actors in glittering costumes"),
        ("chua-chen-kieu", "Chùa Chén Kiểu", 34, 30, "the Chen Kieu (Salon) pagoda covered in broken porcelain", R),
        ("chua-doi", "Chùa Dơi", 40, 32, "the Bat pagoda (Mahatup)", R),
        ("phat-nam-som-rong", "Tượng Phật nằm chùa Som Rong", 22, 32, "the giant reclining Buddha of Som Rong pagoda", R),
        ("kho-hanh-tim", "Kho phơi hành tím", 22, 30, "an open-sided drying shed with a palm-leaf roof, bundles of purple shallots with dry leaves hanging in long rows from bamboo poles, and baskets of shallots stacked on the floor"),
        ("rung-ban", "Rừng bần Cù Lao Dung", 24, 28, "a grove of tall ban (mangrove apple) trees standing on a muddy riverbank with exposed roots"),
        ("nha-pho-hoa", "Nhà phố người Hoa", 32, 22, "an old two-storey Teochew shophouse with a pale yellow facade, green wooden shutters, a carved balcony with a row of red lanterns, a blank red sign board and a tiled shop front"),
        ("trai-tom", "Trại tôm", 20, 32, "a small wooden shrimp-farm hut on stilts at the edge of a square pond, two orange paddle-wheel aerators spinning and splashing white foam in the water"),
        ("cang-ca", "Cảng cá cửa biển", 24, 32, "a river-mouth fishing wharf: a long blue wooden trawler with a white cabin and stacked nets moored beside a concrete quay with blue plastic fish crates and an ice shed"),
    ],
    "front": [
        ("ghe-ngo", "Đua ghe ngo", 10, 32, "a very long narrow Khmer ngo racing boat painted gold, red and green with a curling naga-head prow, a row of rowers in matching shirts paddling hard, facing right"),
        ("banh-pia", "Bánh pía", 10, 16, "a tray of round flaky pia cakes with a red stamp in the middle, one cake cut open to show yellow mung bean, durian and salted egg yolk filling, as " + FREE),
        ("hanh-tim", "Thúng hành tím", 10, 18, "a round woven bamboo basket heaped with shiny purple shallots and a few bunches with dry stalks beside it, as " + FREE),
        ("gia-com-dep", "Giã cốm dẹp", 18, 18, "two people pounding young rice into flattened green com dep with long wooden pestles in a big wooden mortar, a basket of roasted rice beside them"),
        ("cung-trang", "Mâm cúng trăng", 14, 18, "a low round tray of moon-worship offerings for the Ok Om Bok festival: a heap of green flattened rice, bananas, sweet potatoes, taro and a small candle, as " + FREE),
        ("den-nuoc", "Thả đèn nước", 12, 24, "small glowing floating lanterns shaped like boats and naga made of banana stems and coloured paper, drifting on dark water"),
        ("dan-ngu-am", "Dàn nhạc ngũ âm", 12, 22, "a Khmer pin peat ensemble: a curved boat-shaped wooden xylophone on a carved red-gold stand, a horseshoe circle of small bronze gongs and a pair of barrel drums, as " + FREE),
        ("mat-na-ro-bam", "Mặt nạ Rô băm", 16, 18, "a wooden rack holding three tall painted masks of Khmer Ro bam dance-drama: a green demon king with a pointed golden crown, a white monkey and a red giant, as " + FREE),
        ("banh-ong-la-dua", "Bánh ống lá dứa", 12, 18, "a Khmer street vendor's steamer of green pandan rice cakes in little tubes, with grated coconut"),
        ("bun-goi-da", "Bún gỏi dà", 12, 18, "a street noodle stall with a pot of clear sweet broth, bowls of thin rice noodles topped with pink shrimp, pork slices and bean sprouts, and a bottle of chili sauce"),
        ("dan-doi", "Đàn dơi quạ", 22, 24, "a big old tree branch with many large dark brown fruit bats hanging upside down, wings folded like little umbrellas, one bat flying with wings spread"),
        ("bao-gao-st25", "Gạo ST25", 14, 22, "a wooden hand cart stacked with white woven rice sacks printed with a green rice-plant logo, an open sack showing long slender white grains, as " + FREE),
    ],
    "backdrop": [
        ("song-hau", 12, 46, "the wide mouth of the Hau river with a small car ferry crossing"),
        ("cu-lao-dung", 16, 46, "a far flat river island of sugarcane fields edged with low trees"),
        ("ruong-lua", 10, 46, "far flat green rice fields with a few lone tall sugar palms"),
        ("dong-hanh", 10, 46, "far rows of shallot beds on sandy coastal soil with green shoots"),
        ("rung-cay-sao", 30, 40, "a far grove of very tall straight old sao trees with dark crowns where bats roost"),
        ("mai-chua-khmer", 26, 44, "far golden pointed Khmer pagoda roofs peeking above palm trees"),
        ("ao-tom", 10, 46, "far square shrimp ponds with tiny paddle-wheel aerators"),
        ("bien-tran-de", 12, 46, "a far muddy coast with fishing boats at a river mouth"),
        ("vuon-cay-trai", 18, 44, "a far orchard of rounded fruit trees along a canal"),
    ],
}

LANDMARKS = [
    # cao / nổi bật
    ("chua-doi", "File:Chùa Dơi Sóc Trăng (40553739771).jpg",
     "the Bat pagoda (Mahatup) seen from the corner: a long Khmer prayer hall on a high base decorated with a frieze of"
     " gold and red reliefs, white walls with tall dark wooden windows between slim white columns topped by gold"
     " capitals, a double-tiered steep roof of pale grey-silver tiles with orange-gold edges, a gold triangular gable"
     " with flame-like ornaments and a tall thin golden spire on the ridge, curling naga finials at every roof corner;"
     " leave out people and trees"),
    ("chua-chen-kieu", "File:Chùa Chén Kiểu.jpg",
     "the Chen Kieu (Salon) pagoda main hall: a white and pale blue-grey Khmer hall raised on a high floor, a wide"
     " central staircase with colourful tiled steps and two naga balustrades leading up to a verandah of slim pillars"
     " wrapped in coiled painted naga serpents, walls and columns studded with pieces of broken blue-and-white"
     " porcelain bowls and plates, a steep silver-grey layered roof with a pointed golden gable and a tall thin golden"
     " spire, two small white goddess statues on pedestals at the foot of the stairs; leave out the cypress trees"),
    # thấp rộng
    ("chua-dat-set", "File:Chùa Đất Sét Sóc Trăng.jpg",
     "the Clay pagoda (Buu Son tu): a low single-storey Chinese-Vietnamese temple house with peach-cream walls and"
     " jade-green doors and window frames, a flat roof edge with a white parapet carrying colourful clay dragons curling"
     " along it and a round sun medallion in the middle, a row of red pillars with golden dragons coiling around them,"
     " round red lanterns hanging under the eave and red boards with golden characters above the doors; make the name"
     " boards blank, leave out the flags, people and tree"),
    ("phat-nam-som-rong", "File:Tượng phật nằm tại Sóc Trăng 2.jpg",
     "the giant reclining Buddha of Som Rong pagoda: a huge smooth white-grey Buddha lying on his right side, head"
     " propped on his right hand, a pointed ushnisha top, a golden pillow under the elbow, robe folds down to the bare"
     " feet, resting on top of a long low cream-grey building with a row of small dark arched niches and a decorated"
     " gold and brown frieze along the roofline; leave out people"),
]

NOTES = """Sóc Trăng: 4 địa danh thật, đều là chùa (đúng mức tối đa 4 công trình tâm linh), chọn 4 dáng khác hẳn nhau:
chùa Dơi (chính điện Khmer mái bạc nhiều tầng, xây cuối ở giữa), chùa Chén Kiểu (chính điện trắng có cầu thang lớn, ốp
mảnh sành sứ), chùa Đất Sét (nhà kiểu Hoa thấp, cột rồng — ảnh duy nhất là mặt tiền chụp chéo, ảnh nội thất đèn cầy
khổng lồ thì không dùng làm công trình được), tượng Phật nằm chùa Som Rong (dáng nằm dài, khác hẳn các chính điện).
- BỎ chùa Kh'leang: có ảnh (File:Chùa Khléang.jpg, bị thân cây thốt nốt che một phần) nhưng dáng chính điện Khmer
  trùng với chùa Dơi và đã đủ 4 công trình tâm linh. Muốn đổi thì thay chùa Đất Sét hoặc Som Rong.
- Không có ảnh dùng được: Bảo tàng Văn hóa Khmer Sóc Trăng (tìm ra bảo tàng Trà Vinh), trụ sở UBND tỉnh, chợ Sóc
  Trăng, Hồ Nước Ngọt (chỉ có ảnh đêm / toàn cảnh mặt hồ), Bưu điện (ảnh vòng xoay ban đêm). Commons gần như chỉ có
  ảnh chùa → mọi mục còn lại là nghề / món ăn / lễ hội (bánh pía, lạp xưởng, hành tím Vĩnh Châu, gạo ST25, trại tôm,
  Dù kê, Rô băm, ngũ âm, Oóc Om Bóc, bánh cống, bún gỏi dà), không mang tên công trình.
- "Gạo ST25" chỉ là bao gạo / nhà máy xay không tên thương hiệu. Không dùng điện gió (dành Bạc Liêu)."""

NOTES += " | 18/11: doi mon trung trong vung: nha-may-gao, lap-xuong, banh-cong"
