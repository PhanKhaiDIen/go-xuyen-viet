"""Ban nhap noi dung + dia danh that cho Binh Duong (Dong Nam Bo). Anh da soat bang mat tren preview_refs."""

R = "real"
FREE = "a free-standing object with NO background and NO rectangular frame"

PROVINCE = {
    "id": "binh-duong", "en": "BINH DUONG province (the blue-glass twin towers of the new city administrative centre, Thu Dau Mot town, Hoi Khanh pagoda's reclining Buddha, Dai Nam golden temple park, Phu Cuong cathedral, Lai Thieu blue-and-white ceramics and dragon jars, Tuong Binh Hiep lacquerware, huge industrial parks, Lai Thieu mangosteen and durian orchards)",
    "palette": "modern blue glass and clean white concrete of the new city and factories, lacquer black with red and gold, cobalt-blue on cream glazed ceramics, and lush orchard green with mangosteen purple accents",
    "ground": {"type": "pavement", "plaza": "#cfd2cc", "brick": "#a8573f", "road": "#50545a"},
    "back": [
        ("khu-cong-nghiep", "Khu công nghiệp", 26, 32, "a big modern factory hall of white and blue steel panels with a sawtooth roof, a loading dock with roller doors and a small chimney"),
        ("nha-tu-phu-loi", "Nhà tù Phú Lợi", 20, 32, "the Phu Loi prison relic", R),
        ("lo-gom", "Lò gốm Lái Thiêu", 22, 32, "a long brick pottery kiln stepping up a slope in several chambers with small round fire holes, short chimneys with smoke and stacks of glazed jars beside it"),
        ("nha-tho-phu-cuong", "Nhà thờ Phú Cường", 44, 28, "the Phu Cuong cathedral", R),
        ("hoi-khanh", "Chùa Hội Khánh", 30, 32, "Hoi Khanh pagoda with the reclining Buddha on its roof", R),
        ("dai-nam-van-hien", "Đại Nam Văn Hiến", 30, 32, "the golden Dai Nam Van Hien temple of Dai Nam park", R),
        ("thap-doi", "Trung tâm Hành chính tỉnh", 46, 30, "the twin towers of the Binh Duong administrative centre", R),
        ("cong-dai-nam", "Cổng Đại Nam", 28, 30, "the arched entrance gate of Dai Nam park", R),
        ("cho-thu-dau-mot", "Chợ Thủ Dầu Một", 24, 32, "Thu Dau Mot market", R),
        ("xuong-son-mai", "Xưởng sơn mài", 24, 30, "a lacquer workshop: an open wooden house with black lacquer panels drying on racks and a red-and-gold lacquered screen at the door"),
        ("vuon-mang-cut", "Vườn măng cụt Lái Thiêu", 30, 30, "an old fruit orchard: a big leafy mangosteen tree full of purple fruits, a spiky-fruited durian tree and a small tin-roofed garden hut"),
        ("day-tro", "Dãy trọ công nhân", 20, 32, "a long single-storey row of small rented rooms for factory workers: identical blue doors, laundry on lines, a tin awning and a water tank on the roof"),
        ("cong-kcn", "Cổng khu công nghiệp", 22, 32, "a large modern industrial park entrance: a wide flat white canopy on two grey pillars, a blank sign panel and a row of flagpoles"),
    ],
    "front": [
        ("gom-lai-thieu", "Gốm Lái Thiêu", 14, 22, "a display of Lai Thieu ceramics: cream-glazed vases and bowls hand-painted with cobalt-blue chrysanthemums and the famous rooster bowl"),
        ("lu-rong", "Lu rồng", 16, 20, "two big round brown-glazed water jars with a raised dragon coiling around the belly"),
        ("ban-xoay-gom", "Bàn xoay gốm", 14, 16, "a potter's wheel with a half-shaped wet clay pot on it and a bucket of water"),
        ("tranh-son-mai", "Tranh sơn mài", 18, 16, "a glossy black lacquer painting on a wooden easel, with gold-leaf trees and white eggshell inlay"),
        ("tu-go-cham", "Tủ gỗ chạm", 18, 16, "a dark carved wooden cabinet with mother-of-pearl inlay, from the local furniture workshops"),
        ("mang-cut", "Măng cụt", 10, 16, "a woven basket of round purple mangosteens with green caps, one cut open showing white segments"),
        ("sau-rieng", "Sầu riêng", 12, 18, "a pile of spiky green durians on a wooden crate, one split open showing yellow flesh"),
        ("goi-ga-mang-cut", "Gỏi gà măng cụt", 10, 18, "a plate of shredded chicken salad with white mangosteen segments, herbs and onion"),
        ("banh-beo-bi", "Bánh bèo bì", 10, 18, "a tray of small rice-cake saucers topped with shredded pork skin, scallion oil and coconut cream"),
        ("xe-container", "Xe container", 16, 32, "a big truck pulling a blue shipping container, facing right"),
        ("xe-nang", "Xe nâng hàng", 14, 20, "a yellow forklift carrying a pallet of cardboard boxes, facing right"),
        ("xe-buyt-xanh", "Xe buýt thành phố mới", 16, 30, "a modern green-and-white city bus, facing right"),
    ],
    "backdrop": [
        ("thanh-pho-moi-xa", 28, 44, "far new-city towers of blue glass and white apartment blocks"),
        ("song-sai-gon-xa", 12, 46, "a wide brown river curving between green orchard banks"),
        ("cau-xa", 18, 46, "a far modern concrete road bridge over a river"),
        ("kcn-xa", 18, 46, "far rows of white factory roofs with a few chimneys"),
        ("cang-can", 20, 44, "a far dry port with colourful containers stacked high and a gantry crane"),
        ("vuon-cay-xa", 18, 46, "far dense fruit orchards with tall durian trees"),
        ("rung-chien-khu", 20, 44, "a far dark green forest on low hills"),
        ("duong-cao-toc", 10, 46, "a far raised highway with tiny trucks"),
        ("may-bd", 12, 46, "white tropical clouds"),
    ],
}

LANDMARKS = [
    ("thap-doi", "File:Trung tam hanh chinh tinh Binh Duong.jpg",
     "the Binh Duong administrative centre: two identical very tall slab towers of blue-tinted glass with thin white"
     " vertical frames, standing side by side and joined at the top by a wide bridge block several storeys high, so the"
     " whole building looks like a giant gate with a tall rectangular opening in the middle; a white podium with steps"
     " at the base; leave out the flags and lawn"),
    ("hoi-khanh", "File:Hoi Khanh Pagoda in Binh Duong.jpg",
     "Hoi Khanh pagoda: a long low hall with ochre-yellow walls, rows of arched windows and dark green pillars, a flat"
     " terrace roof with a golden balustrade, and lying along the whole roof a huge white reclining Buddha resting on one"
     " arm; leave out the trees and pot plants"),
    ("dai-nam-van-hien", "File:Đại Nam Văn Hiến.jpg",
     "Dai Nam Van Hien temple at Dai Nam park: a grand wide temple hall with two stacked tiers of bright jade-green glazed"
     " tile roofs, golden ridges and sharply upturned golden dragon-tipped corners, golden-yellow walls and columns, on a"
     " wide raised terrace with a grey stone balustrade in front"),
    ("cong-dai-nam", "File:Cong vao Dai Nam Quoc Tu.jpg",
     "the entrance gate of Dai Nam park: a huge round-topped arch decorated with green and gold relief patterns, crowned by"
     " a small golden pagoda-style roof with upturned corners and a round red emblem, low ornate walls at both sides;"
     " leave out the traffic and signs"),
    ("nha-tho-phu-cuong", "File:Nha tho Chanh toa Phu cuong- binh duong-Phú Cường, tp. Thủ Dầu Một, Bình Dương, Việt Nam - panoramio.jpg",
     "the Phu Cuong cathedral: a dark slate-grey Gothic church with crisp white outlines, two tall front towers ending in"
     " sharp pointed spires with crosses, a round rose window over the pointed-arch entrance, steep grey roof and a round"
     " dome with a small lantern rising behind; leave out the cypress trees and power lines"),
    ("cho-thu-dau-mot", "File:Chợ Thủ Dầu Một 1.jpg",
     "Thu Dau Mot market: a cream-white market building with a tall central entrance gable shaped like a big rounded"
     " arch topped by a semicircular crest, a long blue-and-red sign band (leave it blank), and two-storey side wings with"
     " rows of windows; leave out the vehicles and people"),
    ("nha-tu-phu-loi", "File:Nhà tù Phú Lợi, lối vào di tích nhà tù.jpg",
     "the Phu Loi prison relic: a long low single-storey barracks with dark red-brown brick walls, a low-pitched dark"
     " tiled roof with deep overhanging eaves, a dark central doorway and small barred windows, on a bare concrete"
     " walkway; leave out the trees"),
]

NOTES = (
    "Bo: chua Ba Thien Hau Thu Dau Mot (co anh tot nhung dang hoi quan mai ngoi xanh + tuong gom trung voi Hoi quan "
    "Thien Hau TP.HCM -> bo de khac biet). Becamex Tower: anh tim ra la thap o TP.HCM (Ham Nghi) hoac khong chac la toa "
    "o Binh Duong -> bo. Nha tho Lai Thieu, nha co Tran Van Ho, son mai Tuong Binh Hiep: Commons khong co anh dung. "
    "Dinh Phu Cuong co anh nhung dang nha mai ngoi thuong, tam linh da du 4. Chua Tay Tang: anh mo ho. "
    "Gom Lai Thieu chi co anh binh trong bao tang -> dung lam mo ta mon do (men kem, hoa cuc lam), khong ghi la dia danh. "
    "4 cong trinh tam linh: Hoi Khanh, Dai Nam Van Hien, cong Dai Nam, nha tho Phu Cuong."
)
