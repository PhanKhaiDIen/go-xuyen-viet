"""Ban nhap noi dung + dia danh that cho Dong Nai (Dong Nam Bo). Anh da soat bang mat tren preview_refs."""

R = "real"
FREE = "a free-standing object with NO background and NO rectangular frame"

PROVINCE = {
    "id": "dong-nai", "en": "DONG NAI province (Bien Hoa on the Dong Nai river, Tran Bien Temple of Literature, Tan Lan communal house with ceramic roof figures, Buu Long rock lake, the balanced Ba Chong rocks of Dinh Quan, Xuan Loc cathedral, Nam Cat Tien rainforest with gaur and crocodiles, Tri An lake, Tan Trieu pomelo, Bien Hoa ceramics, Long Thanh airport)",
    "palette": "deep rainforest green and wet grey-brown granite, Dong Nai river olive-blue, Bien Hoa ceramic copper-green and ochre glazes, with pomelo yellow-green and terracotta church accents",
    "ground": {"type": "river", "water": "#5f8f86", "ripple": "#8fb8ad"},
    "back": [
        ("lo-gom-bien-hoa", "Lò gốm Biên Hòa", 24, 30, "a Bien Hoa ceramics workshop: a round brick kiln with a short chimney, shelves of big vases glazed copper-green, ochre and white with carved relief patterns"),
        ("thuy-dien-tri-an", "Thủy điện Trị An", 26, 28, "the Tri An hydropower dam intake tower", R),
        ("nha-tho-xuan-loc", "Nhà thờ Chính tòa Xuân Lộc", 44, 24, "the Xuan Loc cathedral", R),
        ("thac-giang-dien", "Thác Giang Điền", 18, 32, "the wide low Giang Dien waterfall", R),
        ("dinh-tan-lan", "Đình Tân Lân", 22, 32, "the Tan Lan communal house with ceramic figures on its roof", R),
        ("dai-thanh-dien", "Văn miếu Trấn Biên", 26, 32, "the main hall of the Tran Bien Temple of Literature", R),
        ("khue-van-cac", "Khuê Văn Các Trấn Biên", 40, 26, "the Khue Van Cac pavilion gate of the Tran Bien Temple of Literature", R),
        ("da-buu-long", "Đá Bửu Long", 30, 26, "the rock pinnacles of Buu Long lake", R),
        ("da-ba-chong", "Đá Ba Chồng", 34, 24, "the three stacked boulders of Dinh Quan", R),
        ("nha-ga-san-bay", "Nhà ga sân bay mới", 22, 32, "a modern airport terminal with a long glass front and a big white wavy roof shaped like lotus petals, a small airliner parked beside it facing right"),
        ("lang-da", "Làng đá Bửu Long", 22, 30, "a stone-carving yard: grey granite lions, stone lanterns and a half-carved block under a simple tin shed"),
        ("vuon-buoi", "Vườn bưởi Tân Triều", 26, 30, "a riverside pomelo orchard: round trees hung with big green-yellow pomelos, some wrapped in paper bags, and a small wooden hut"),
        ("cay-rung-cat-tien", "Cây cổ thụ Cát Tiên", 46, 28, "a giant rainforest tree with huge buttress roots, a straight pale trunk, thick hanging lianas and a wide dark green crown"),
    ],
    "front": [
        ("buoi", "Bưởi Tân Triều", 12, 18, "a pile of large round green-yellow pomelos, one peeled showing pale pink segments"),
        ("bo-tot", "Bò tót Cát Tiên", 18, 26, "a gaur: a huge dark brown-black wild ox with a high shoulder hump, curved pale horns and white lower legs like socks, facing right"),
        ("gom-xanh-dong", "Gốm Biên Hòa", 14, 18, "a Bien Hoa ceramic vase glazed shiny copper-green with a carved white lotus relief, next to a small ochre pot"),
        ("vooc", "Voọc chà vá chân đen", 16, 16, "a black-shanked douc langur with a grey body, black legs and a pale face, sitting on a short leafy branch"),
        ("ca-sau", "Cá sấu Bàu Sấu", 8, 24, "a Siamese crocodile lying low at a muddy lake edge, facing right"),
        ("chom-chom", "Chôm chôm Long Khánh", 10, 16, "a woven basket of bright red hairy rambutans on their leafy stems"),
        ("kho-ca", "Khô cá Trị An", 16, 24, "split fish drying in the sun on bamboo racks beside a small woven basket"),
        ("long-be", "Lồng bè cá", 12, 28, "a floating fish-farm raft: square net cages on blue plastic barrels with a little tin-roofed hut, as " + FREE),
        ("may-bay", "Máy bay cất cánh", 16, 32, "a white passenger jet just lifting off with its wheels down, facing right, as " + FREE),
        ("trai-heo", "Trại heo", 14, 22, "a small pig farm shed with a low tin roof, a feeding trough and pink pigs"),
        ("ghe-cat", "Ghe chở cát", 12, 28, "a low steel river barge heaped with yellow sand and a small wheelhouse at the back, facing right"),
        ("nai", "Nai rừng", 16, 18, "a sambar deer with branched antlers and a brown coat, standing in tall grass, facing right"),
    ],
    "backdrop": [
        ("ho-tri-an", 12, 46, "a huge calm reservoir dotted with small forested islands"),
        ("cau-ghenh", 16, 46, "a far old steel truss railway bridge with arched spans across a river"),
        ("nui-chua-chan", 26, 46, "a lone rounded green mountain rising above flat farmland"),
        ("rung-cat-tien", 24, 46, "far dense tropical rainforest with very tall emergent trees"),
        ("song-dong-nai", 12, 46, "a wide olive-blue river with small sand barges"),
        ("cu-lao-pho", 14, 44, "a long low river island covered in fruit trees"),
        ("bien-hoa-xa", 22, 44, "a far riverside city with a few mid-rise buildings and factory roofs"),
        ("dong-co-cat-tien", 12, 46, "open wet grassland with a few tall palms"),
        ("may-dn", 12, 46, "white tropical clouds"),
    ],
}

LANDMARKS = [
    ("khue-van-cac", "File:Văn Miếu Trấn Biên Đồng Nai, ngày 27 tháng 9 năm 2019 (1).jpg",
     "Khue Van Cac of the Tran Bien Temple of Literature: a tall square two-storey pavilion gate, white walls and square"
     " pillars, a wide opening at ground level, an upper floor with a white balustrade and dark wooden lattice screens,"
     " two stacked roofs of dark green-grey glazed tiles with sharply upturned dragon-tipped corners and a small ornament"
     " on the ridge"),
    ("dai-thanh-dien", "File:Van mieu Tran Bien Bien Hoa.jpg",
     "the main hall of the Tran Bien Temple of Literature: a wide symmetrical hall with white walls and red pillars, two"
     " stacked tiers of jade-green glazed tile roofs with upturned corners, lower side wings with the same green roofs,"
     " on a raised stone terrace with steps; leave out the pond, flags and trees"),
    ("dinh-tan-lan", "File:Đình Tân Lân - panoramio.jpg",
     "Tan Lan communal house in Bien Hoa: a wide low hall with ochre-yellow walls and five tall dark red wooden doors"
     " between red pillars, a low grey-brown tiled roof whose ridge and eaves are crowded with rows of small intricate"
     " grey-green ceramic figures of people, dragons and houses; leave out the trees and pot plants"),
    ("da-buu-long", "File:Bửu Long, Bien Hoa, Dong Nai, Vietnam - panoramio (6).jpg",
     "the Buu Long rocks (as in the photo): a steep grey-brown rocky cliff with jagged ledges and green shrubs on top,"
     " rising from the edge of a calm green lake, as a free-standing rock piece with a little water at the base"),
    ("da-ba-chong", "File:Đá ba chồng - panoramio (1).jpg",
     "the Ba Chong rocks of Dinh Quan: three huge rounded grey granite boulders with dark streaks stacked one on top of"
     " another on a wide rocky base, the top boulder balanced at a tilt as if it could roll off; a few shrubs at the base"),
    ("nha-tho-xuan-loc", "File:Nhà thờ Chính tòa Giáo phận Xuân Lộc.jpg",
     "the Xuan Loc cathedral: a Gothic Revival church with salmon-pink walls with lighter pink trim, one very tall"
     " slender central bell tower ending in a sharp white pointed spire with a cross, a long nave with a steep red-brown tiled roof,"
     " rows of tall narrow pointed-arch windows and buttresses; leave out the pine trees"),
    ("thac-giang-dien", "File:Giang Dien Waterfall.JPG",
     "the Giang Dien waterfall: a wide low waterfall where many small white cascades pour side by side over a long dark"
     " rocky ledge into a shallow pool full of black boulders, a few green bushes at both ends; as a free-standing piece"),
    ("thuy-dien-tri-an", "File:Tri An Hydroelectric Dam.jpg",
     "the Tri An hydropower spillway (as in the photo): a long grey concrete spillway with a row of gates releasing"
     " white foaming water, and on top orange steel gantry crane frames with a white cabin bearing a small blue logo"),
]

NOTES = (
    "Bo: Nha Xanh (truong My thuat Bien Hoa), chua Ong / That Phu Co Mieu, chua Buu Phong, chua Long Thien, Thanh Ken, "
    "cho Bien Hoa, Sonadezi tower: Commons khong co anh dung (ra ban ve thanh co, cho noi khac, anh mo ho). "
    "Mo cu thach Hang Gon: chi ra van ban scan. Nui Chua Chan, ho Tri An, cau Ghenh, rung Cat Tien de lam canh xa. "
    "Bo tot / voc / ca sau ve chung (khong co anh Commons dung). "
    "Can kiem: anh san bay Long Thanh chi co anh chup tu tren cao luc dang xay -> Codex phai tu suy ra mat dung, "
    "neu ve lech thi doi thanh mon thuong 'nha ga san bay' khong ten. "
    "4 cong trinh tam linh: Khue Van Cac + Dai Thanh dien (Van mieu), dinh Tan Lan, nha tho Xuan Loc."
)

NOTES += " | 18/11: san bay Long Thanh chi co anh flycam luc dang xay -> nha ga san bay khong ten"

NOTES += " | 18/11: da-buu-long, thuy-dien-tri-an dung anh bao (mo ta sua theo anh); dinh-tan-lan, nha-tho-xuan-loc cho anh Commons; chieu 18/11 da co anh, ve tam r3"
