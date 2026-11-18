"""Bản nháp Bến Tre (Đồng bằng sông Cửu Long) — gộp vào content / landmarks vùng sau khi duyệt."""

R = "real"

PROVINCE = {
    "id": "ben-tre",
    "en": "BEN TRE province (the coconut kingdom of the Mekong: endless coconut groves, coconut candy kitchens, coconut"
          " jelly and coir, the strange towers of the Coconut Religion on Phung island, Cai Mon church, the Nguyen Dinh"
          " Chieu memorial temple, the colonial Ben Tre museum, Cho Lach plant nurseries, Ham Luong river, xe loi"
          " trailer-taxis, My Long rice paper and Son Doc puffed crackers)",
    "palette": "coconut world: fresh coconut-leaf green and young-coconut lime, husk brown and coir-rope tan, creamy"
               " coconut-candy white, with ochre river water, pomelo green and brick-orange church accents",
    "ground": {"type": "village", "path": "#b9a27b", "pathDk": "#98815c", "grass": "#55a84c"},
    "back": [
        ("lo-keo-dua", "Lò kẹo dừa", 24, 32, "a coconut candy kitchen: an open shed with a nipa-leaf roof, two big"
         " woks of bubbling brown coconut caramel on brick stoves, a long table where the candy is cut and wrapped in"
         " paper, a heap of brown coconut husks outside"),
        ("nha-tho-cai-mon", "Nhà thờ Cái Mơn", 46, 18, "the tall brick bell tower of Cai Mon church", R),
        ("bao-tang-ben-tre", "Bảo tàng Bến Tre", 26, 32, "the colonial building of the Ben Tre museum", R),
        ("vuon-dua", "Vườn dừa", 44, 28, "three very tall coconut palms leaning in different directions, heavy"
         " bunches of green and yellow coconuts under the crowns, a man in a conical hat climbing one trunk with a"
         " rope loop on his feet"),
        ("den-tho-nguyen-dinh-chieu", "Đền thờ Nguyễn Đình Chiểu", 32, 30, "the memorial temple of the poet Nguyen"
         " Dinh Chieu in Ba Tri", R),
        ("xuong-chi-xo-dua", "Xưởng chỉ xơ dừa", 22, 30, "a coir workshop: a low shed with brown coconut fibre"
         " spread to dry on the ground, coils of coir rope, a hand spinning wheel and a stack of coir doormats"),
        ("dao-dua", "Đạo Dừa cồn Phụng", 46, 30, "the towers of the Coconut Religion on Phung island", R),
        ("cho-lach", "Chợ Chợ Lách", 26, 30, "the Cho Lach market gate building", R),
        ("vuon-cay-giong", "Vườn cây giống", 24, 32, "a plant nursery: rows of potted ornamental trees, bonsai and"
         " grafted fruit saplings in black bags under a green shade net held up by bamboo poles"),
        ("nha-bia-truong-vinh-ky", "Nhà bia Trương Vĩnh Ký", 32, 26, "the memorial pavilion of Truong Vinh Ky at"
         " Cai Mon", R),
        ("nha-la-dua", "Nhà lá dừa", 24, 28, "a country house with walls of woven dried coconut leaves and a thick"
         " thatched coconut-leaf roof, a wooden door, a clay water jar and a hammock under the eaves"),
        ("lo-banh-trang", "Lò bánh tráng Mỹ Lồng", 22, 32, "a rice paper making yard: a small brick stove with a"
         " cloth-covered steamer, round white rice papers drying on long slanted bamboo racks in the sun"),
        ("xuong-thach-dua", "Xưởng thạch dừa", 26, 28, "a small coconut jelly workshop: an open shed with tall"
         " shelves of shallow trays holding thick white translucent slabs of coconut jelly, blue plastic barrels in"
         " front"),
    ],
    "front": [
        ("keo-dua", "Kẹo dừa", 10, 20, "a pile of small rectangular coconut candies wrapped in white rice paper"
         " and colourful paper, a few unwrapped light-brown pieces and a cut coconut"),
        ("thach-dua", "Thạch dừa", 10, 18, "a half coconut shell and glass cups filled with cubes of white"
         " translucent coconut jelly in syrup"),
        ("ghe-cho-dua", "Ghe chở dừa", 14, 32, "a long wooden boat piled high with a mound of dry brown coconuts"
         " floating on brown water, facing right"),
        ("xe-loi", "Xe lôi", 16, 28, "a xe loi: a motorbike towing a small two-wheeled passenger trailer with"
         " benches and a striped canvas canopy, facing right"),
        ("banh-trang-my-long", "Bánh tráng Mỹ Lồng", 8, 20, "a stack of round thin rice papers dotted with coconut"
         " shreds and black sesame, one grilled and puffed"),
        ("banh-phong-son-doc", "Bánh phồng Sơn Đốc", 12, 20, "large round puffed sticky-rice crackers being grilled"
         " on a small charcoal brazier, a stack of flat white uncooked discs beside it"),
        ("buoi-da-xanh", "Bưởi da xanh", 10, 18, "a pile of big round green-skin pomelos, one peeled showing pink"
         " juicy segments"),
        ("do-gao-dua", "Đồ gáo dừa", 10, 20, "coconut shell handicrafts on a mat: polished brown bowls, ladles with"
         " wooden handles, a little lamp and a cup carved from coconut shells"),
        ("xe-cay-giong", "Xe cây giống", 14, 26, "a small cart loaded with potted flowers and grafted fruit saplings,"
         " facing right"),
        ("ruou-dua", "Rượu dừa", 12, 16, "a whole green coconut with a little cork in its top, used as a bottle of"
         " coconut rice wine, next to two small cups"),
        ("oc-gao", "Ốc gạo", 10, 18, "a plate of tiny boiled rice-snails with a small bowl of lemongrass-chili"
         " dipping sauce"),
        ("nao-dua", "Nạo dừa", 12, 20, "a coconut grating stall: a small electric grater, a basin of white grated"
         " coconut, a jug of coconut milk and half shells"),
    ],
    "backdrop": [
        ("cau-rach-mieu", 22, 46, "a far long cable-stayed bridge with two tall pylons over a wide river"),
        ("rung-dua-xa", 18, 46, "an endless far canopy of coconut palm crowns"),
        ("song-ham-luong", 12, 46, "the wide brown Ham Luong river with a small cargo boat"),
        ("con-xa", 14, 46, "far flat river islands covered in coconut palms"),
        ("vuon-buoi-xa", 16, 46, "far orchards of round pomelo trees"),
        ("pho-ben-tre", 20, 44, "far low rooftops of a quiet river town"),
        ("ruong-tom-lua", 12, 46, "far flat rice-and-shrimp ponds with low earth dikes"),
        ("dua-cao-xa", 26, 30, "a few far very tall coconut palms against the sky"),
        ("may-bt", 12, 46, "soft white clouds"),
    ],
}

LANDMARKS = [
    ("dao-dua", "File:Tháp hành đạo của Đạo Dừa.jpg",
     "the Coconut Religion towers on Phung island: a tall slim stacked tower of about nine narrow round tiers, each"
     " tier a brown-orange floor ringed by a white railing, standing next to a tall slim green pole crowned by a"
     " large open metal ring, with thick green columns wrapped by sculpted green dragons at the base and a thin"
     " white spiral stair climbing beside it; leave out the trees, lamps and pergola"),
    ("nha-tho-cai-mon", "File:Nhà thờ họ đạo Cái Mơn.jpg",
     "Cai Mon church: a very tall slim square bell tower in orange-red and cream brick with stacked stages of small"
     " arched openings and a cross, ending in a tall pointed orange spire, rising above a low long church with a red"
     " tile roof; draw it seen from across a river, leave out the boats and trees"),
    ("bao-tang-ben-tre", "File:Bao tang ben tre.JPG",
     "the Ben Tre museum: a two-storey cream-white French colonial building, symmetrical, rows of tall arched windows"
     " with blue shutters on both floors under decorated arch mouldings, a projecting central porch with a big"
     " arched doorway and a curved parapet, short front steps with two big ceramic vases, a low red-brown hipped roof;"
     " turn the name letters into a blank panel, leave out the trees"),
    ("den-tho-nguyen-dinh-chieu", "File:Đền thờ Nguyễn Đình Chiểu.jpg",
     "the Nguyen Dinh Chieu memorial temple: a tall square open pavilion with two tiers of roofs covered in green"
     " glazed tiles with yellow edges and curling upturned corners decorated with yellow dragon scrolls, thick round"
     " dark-red columns on golden bases, a red wooden balcony railing, a dark stone stele inside, wide pale stone"
     " steps in front; leave out the plants"),
    ("cho-lach", "File:Chợ Lách.jpg",
     "the Cho Lach market: a white two-storey market front with one big rounded arch over the wide entrance, a flat"
     " roof parapet carrying a large name sign (turn it into a blank panel), small square blue-and-white tiles on the"
     " side walls, flags on top; leave out the banners, motorbikes and people"),
    ("nha-bia-truong-vinh-ky", "File:Nhà bia Trương Vĩnh Ký.jpg",
     "the Truong Vinh Ky memorial pavilion: a square pavilion with a wide low dark-red tile roof on slim white"
     " columns, and above it a smaller white upper storey with round decorative lattice windows and a dark red"
     " pyramid roof topped by a small cross; leave out the grass and trees"),
]

NOTES = (
    "6 địa danh thật (4 tâm linh: Đạo Dừa, nhà thờ Cái Mơn, đền thờ Nguyễn Đình Chiểu, nhà bia Trương Vĩnh Ký — đúng mức"
    " tối đa; có thể bỏ nhà bia TVK nếu muốn nhẹ hơn). KHÔNG có ảnh: tượng đài Đồng Khởi (Commons chỉ trả về mộ cổ Cần"
    " Giuộc), nhà cổ Huỳnh Phủ (không có ảnh), chùa Viên Minh, chùa Hội Tôn, Lăng Ông Ba Tri, khu Vàm Hồ → không đặt"
    " tên công trình nào. Lăng Nguyễn Đình Chiểu có ảnh cổng mái đỏ ('File:Lăng Nguyễn Đình Chiểu.jpg') nhưng chọn đền thờ"
    " (mái xanh) cho khác dáng. Đạo Dừa: ảnh có cây và dàn hoa che một phần, tháp 9 tầng + cột rồng xanh vẫn rõ; ảnh"
    " 'File:Đạo Dừa.jpg' (nhìn từ sông, thấy các tháp sắt) có thể bổ sung nếu Codex nhận thêm ảnh. Cái Mơn: ảnh chụp từ"
    " xa bên kia sông, tháp chuông rõ nhưng thân nhà thờ khuất cây. Cầu Rạch Miễu chỉ ở cảnh xa (không cần ảnh)."
)
