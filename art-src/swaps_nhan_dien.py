"""Địa danh THẬT bổ sung cho 39 tỉnh đã vẽ (người dùng 17/11/2026: "các địa danh nổi tiếng và không khí ở đó chính xác
tới mức nhìn là biết ở tỉnh nào"). Ảnh Wikimedia Commons giấy phép tự do, ĐÃ SOÁT BẰNG MẮT; mỗi mục thay một công trình
chung chung (đồ ăn, nhà chung, dịch vụ) cùng hàng. Dùng với swap_landmarks.py.

Không tìm được ảnh dùng được (17/11/2026): Chùa Tam Chúc, Chùa Bà Đanh, Chợ Rồng, Hồ Núi Cốc (chỉ phong cảnh), Chùa Bổ Đà,
Tây Yên Tử, Đình Hồng Thái, Lán Nà Nưa, Đền An Mã, Động Puông (chỉ ảnh trong hang), Hang Pác Bó, Động Tam Thanh, Thành nhà
Mạc, Nàng Tô Thị, Nhà thờ đá Sa Pa (Commons trả nhà thờ Ba Lan), Đồi Mâm Xôi, Cầu kính Rồng Mây (ảnh ra cầu Đông Giang,
Quảng Nam), Đồi A1, Đền Độc Cước, Làng Sen, Đền Cuông, Hương Tích, Khu lưu niệm Nguyễn Du, Sơn Đoòng (chỉ trong hang),
La Vang (ảnh ra Vang Vieng, Lào), Bảo tàng Chăm (chỉ tượng), Hội quán Quảng Đông (trùng dáng Hội quán Phúc Kiến), Cổng Tò Vò,
Thiên Ấn, Eo Gió, Ghềnh Ráng, Mũi Điện, Chùa Long Sơn, Hang Rái, Thủy điện Sơn La (báo chỉ có ảnh Hòa Bình / ảnh lễ).

Commons chặn IP (429) giữa chừng → 18 tỉnh từ Hà Giang trở đi (người dùng đồng ý "tìm ảnh ngoài") dùng ảnh báo / trang
du lịch, ĐÃ SOÁT BẰNG MẮT: trường thứ 6 là URL bài gốc thay cho "File:...", ảnh đã chép sẵn vào provinces/<tỉnh>/ref/
(không vào git), credits.json ghi nguồn thật + "không rõ giấy phép, chỉ làm ảnh tham khảo". Máy mới thiếu ref/ thì
phải tải lại tay từ URL đó.
"""

# tỉnh: [(id cũ, id mới, tên, cao, rộng, "File:..." hoặc URL bài gốc, mô tả tiếng Anh)]
SWAP = {
    "ha-noi": [
        ("cay-bang", "lang-bac", "Lăng Chủ tịch Hồ Chí Minh", 24, 28, "File:Ho chi minh mausoleum.jpg",
         "the Ho Chi Minh Mausoleum: a massive grey granite cube-like building on a wide stepped grey stone podium; the top"
         " part is a row of tall square grey pillars carrying a flat heavy roof with a stepped cornice, with dark red-brown"
         " wall behind the pillars; the name plate under the roof becomes a blank dark panel; small bonsai pots at the base"),
        ("tau-dien", "cau-long-bien", "Cầu Long Biên", 18, 28, "File:Long Bien Bridge 3796092037 9c2b2a236a.jpg",
         "Long Bien bridge: a long old rusty brown-grey steel cantilever truss bridge, the trusses rising into repeated"
         " tall humps with dense diagonal criss-cross girders, on stone piers (draw two or three spans, no river)"),
    ],
    "quang-ninh": [
        ("khach-san-bien", "hon-ga-choi", "Hòn Gà Chọi", 30, 28, "File:Ha Long bay The Kissing Rocks.jpg",
         "the Fighting Cocks islet of Ha Long Bay: two tall grey limestone rocks standing in the sea facing each other like"
         " two roosters, each wider at the top than at the eroded narrow base, small green shrubs on top, a strip of calm"
         " blue-grey water at the bottom only"),
        ("resort", "chua-dong-yen-tu", "Chùa Đồng Yên Tử", 30, 26, "File:Chùa Đồng, Yên Tử 3.jpg",
         "the Bronze Pagoda on Yen Tu summit: a small square pavilion made entirely of dark bronze, two tiers of curved"
         " bronze roofs with strongly upturned dragon-tail corners, standing on a stone platform on top of big grey"
         " granite boulders (no people)"),
    ],
    "nam-dinh": [
        ("biet-thu", "den-tran", "Đền Trần Nam Định", 30, 30, "File:Den Tran Nam Dinh.jpg",
         "the Tran temple gate of Nam Dinh: two tall square grey stone gate pillars topped with carved lanterns and"
         " sitting stone lions, with long vertical panels on their faces, a low side gate house with a small tiled roof,"
         " old trees behind; the vertical inscriptions become blank panels"),
    ],
    "thai-nguyen": [
        ("giang-duong", "bao-tang-dan-toc", "Bảo tàng Văn hóa các dân tộc Việt Nam", 28, 32,
         "File:Bảo tàng Văn hóa các Dân tộc Việt Nam.jpg",
         "the Museum of Cultures of Vietnam's Ethnic Groups: a long symmetrical salmon-pink building with a deep columned"
         " portico of square pink pillars, two raised square corner pavilions, a wide flight of grey stone steps in front"
         " and two red flags on poles on the roof"),
        ("ky-tuc-xa", "atk-dinh-hoa", "Khu di tích ATK Định Hóa", 30, 30, "File:ATK DH Thai Nguyen.JPG",
         "the ATK Dinh Hoa memorial temple: a traditional hall with two tiers of red-brown tiled roofs with curled corners,"
         " red pillars, on a hillside with dark green conifer trees along a stairway (no people)"),
        ("doi-che", "doi-che-tan-cuong", "Đồi chè Tân Cương", 34, 32, "File:Tea hill in Thai Nguyen.jpg",
         "the Tan Cuong tea hill: a rounded hill covered by neat parallel rows of bright green tea bushes following the"
         " slope, a narrow path between rows and a few slim shade trees on the top, drawn as one free-standing hill"),
    ],
    "phu-tho": [
        ("thanh-pho-ngai-ba-song", "cong-den-hung", "Cổng Đền Hùng", 32, 30, "File:Đền Hùng.JPG",
         "the main gate of the Hung Kings temple: a tall pinkish-red brick and plaster gate with one big round-arched"
         " doorway, a tiered top with small curved roofs and a carved panel, flanked by short wings with smaller openings,"
         " on top of a flight of stone steps (no people; the Chinese inscription becomes a blank panel)"),
    ],
    "cao-bang": [
        ("don-bien-phong", "chua-truc-lam-ban-gioc", "Chùa Phật Tích Trúc Lâm Bản Giốc", 28, 32,
         "File:Flickr. Chùa Phật Tích Trúc Lâm, Bản Giốc, 02-04-2015 (1).jpg",
         "the Truc Lam Ban Gioc pagoda: a two-storey wooden temple with two tiers of dark red-brown tiled roofs with"
         " upturned corners, on a wide paved stone terrace with railings, small green karst peaks behind it"),
        ("mat-than", "nui-mat-than", "Núi Mắt Thần", 34, 30, "File:Núi Mắt Thần.jpg",
         "the Eye of God mountain: a steep green karst mountain with a big round hole right through its upper part so you"
         " see the sky through it, covered in bushes, its reflection-less base resting on a strip of flat green field"),
    ],
    "ha-giang": [
        ("man-trang", "nui-doi-quan-ba", "Núi đôi Cô Tiên", 26, 32, "https://mia.vn/cam-nang-du-lich/nui-doi-quan-ba-chiem-nguong-toa-thien-nhien-quyen-ru-noi-dia-dau-to-quoc-3441",
         "the Twin Mountains of Quan Ba: two smooth round cone-shaped green hills of the same size standing side by side,"
         " with yellow-green terraced rice fields and a few small houses at their feet"),
    ],
    "lang-son": [
        ("tram-kiem-soat", "cua-khau-huu-nghi", "Cửa khẩu Hữu Nghị", 26, 32,
         "https://cafef.vn/du-an-len-doi-cua-khau-huu-nghi-dang-thi-cong-ra-sao-188260918163306785.chn",
         "the Huu Nghi international border checkpoint building on the Vietnamese side: a long low modern building with a"
         " wide red pointed gable roof in the centre holding a round emblem, glass and cream walls, a long flat canopy"
         " over the lanes (the emblem and signs become blank panels)"),
    ],
    "lao-cai": [
        ("khach-san-sapa", "dai-phat-fansipan", "Đại Phật Fansipan", 38, 26, "https://sunparadiseland.com/SunParadiseLandSaPa/tin-tuc/chiem-bai-va-kham-pha-dai-tuong-phat-a-di-da-fansipan-25752",
         "the giant Amitabha Buddha on Fansipan: a huge dark bronze seated Buddha with hands in the lap, on a tall round"
         " dark bronze lotus throne decorated with petals, standing on a grey stone pedestal (no clouds, no people)"),
    ],
    "yen-bai": [
        ("ruong-bac-thang", "ruong-mu-cang-chai", "Ruộng bậc thang Mù Cang Chải", 40, 32, "https://mia.vn/cam-nang-du-lich/ruc-ro-mua-vang-noi-ruong-bac-thang-la-pan-tan-4149",
         "the Mu Cang Chai rice terraces: a steep hill cut into many narrow curved terraces of golden-green ripening rice"
         " stepping down, each step with a thin dark edge, a small thatched wooden hut on stilts on one terrace (no"
         " person), drawn as one free-standing terraced hill"),
    ],
    "son-la": [
        ("cot-dien-cao-the", "cau-kinh-bach-long", "Cầu kính Bạch Long", 30, 32, "https://vnexpress.net/ba-cau-kinh-o-viet-nam-4426926.html",
         "the Bach Long glass bridge of Moc Chau: a very long white suspension footbridge with a glass floor and white"
         " lattice railings with a red top rail, hung by many thin vertical cables from two slanted main cables, spanning"
         " between two green forested rocky cliffs"),
    ],
    "hoa-binh": [
        ("homestay-mai-chau", "nha-san-mai-chau", "Nhà sàn bản Lác Mai Châu", 26, 30, "https://tapchicongthuong.vn/ban-lac-hoa-binh--noi-luu-giu-nhung-mien-nho-107810.htm",
         "a Thai stilt house of Lac village, Mai Chau: a long wooden house raised on many wooden posts, plank walls with"
         " small windows, a big dark brown roof with hipped ends, a wooden ladder-stair to the floor, open space under it"),
    ],
    "thanh-hoa": [
        ("khach-san-bien", "hon-trong-mai", "Hòn Trống Mái", 30, 30, "https://plo.vn/can-canh-hon-trong-mai-ngan-nam-o-thanh-pho-bien-sam-son-post724716.html",
         "the Trong Mai rocks of Sam Son: two big rounded grey granite boulders balanced on top of a wide low granite rock,"
         " the left one long and flat like a hen, the right one taller and leaning like a rooster, small shrubs around"),
        ("choi-cuu-ho", "lam-kinh", "Khu di tích Lam Kinh", 28, 30, "https://thuonghieucongluan.com.vn/lam-kinh-noi-lich-su-trieu-hau-le-van-con-vang-vong-a308213.html",
         "the Lam Kinh main hall: a long low traditional wooden hall with a double-tiered dark red-brown tiled roof with"
         " upturned curved ridge ends, a row of dark wooden columns and red lanterns along the front, on a red-brick"
         " terrace, big dark green trees behind"),
    ],
    "nghe-an": [
        ("thap-truyen-hinh", "quang-truong-hcm-vinh", "Quảng trường Hồ Chí Minh (Vinh)", 42, 26,
         "https://baovanhoa.vn/van-hoa/khanh-thanh-phong-trung-bay-bo-sung-ve-quang-truong-ho-chi-minh-45117.html",
         "the Ho Chi Minh statue on the square of Vinh: a very tall light grey granite statue of a thin old man in a"
         " long coat walking forward, one hand slightly raised, on a low dark red granite pedestal (no people)"),
        ("cho-vinh", "thanh-co-vinh", "Thành cổ Vinh", 28, 32,
         "https://vnexpress.net/tan-tich-thanh-co-vinh-3304878.html",
         "the gate of the old Vinh citadel: a grey stone wall with an arched gateway topped by a small two-tier watch"
         " pavilion with curved tiled roofs, a low stone bridge crossing the moat in front (draw it in daylight colours)"),
    ],
    "ha-tinh": [
        ("nha-tho-giao-xu", "nga-ba-dong-loc", "Ngã ba Đồng Lộc", 28, 32, "https://vinwonders.com/?p=168908",
         "the Dong Loc junction memorial gate: a big white-grey carved stone gate, two tall square pillars covered in"
         " relief carvings with swirling cloud-shaped tops, a high arched beam between them with a blank name panel,"
         " lower curved side arches, a row of small coloured flags on top (no people, no car)"),
    ],
    "quang-tri": [
        ("nghia-trang-hoa", "cau-dakrong", "Cầu treo Đakrông", 28, 32, "https://voh.com.vn/giao-thong/quang-tri-de-nghi-xay-cau-be-tong-de-dam-bao-an-toan-cho-cau-treo-dakrong-529873.html",
         "the Dakrong bridge: a white concrete cable-stayed bridge with one tall H-shaped white tower in the middle, fans"
         " of straight white cables down to a flat deck with grey railings, green jungle hills behind"),
    ],
    "hue": [
        ("tram-sen", "ky-dai", "Kỳ Đài Huế", 30, 32, "https://vinwonders.com/vi/wonderpedia/news/ky-dai-hue/",
         "the Flag Tower of the Hue citadel: a low massive dark grey stone bastion of three stepped flat tiers, with a very"
         " tall slim flagpole on top carrying a big red flag"),
        ("phuong-duc-dong", "dien-thai-hoa", "Điện Thái Hòa", 26, 32, "https://vtcnews.vn/choang-ngop-dien-mao-moi-noi-13-vua-trieu-nguyen-dang-quang-ar909171.html",
         "the Thai Hoa throne palace of Hue: a long low wooden hall with two tiers of heavy yellow-and-brown glazed tile"
         " roofs, ornate ceramic dragons on the ridges, a row of dark red doors, on a wide stone terrace with steps"),
        ("vuon-thanh-tra", "lang-tu-duc", "Lăng Tự Đức", 24, 32, "https://khamphahue.com.vn/en-us/Discover-Hue/Detail/tid/Tomb-of-Tu-Duc-Khiem-Mausoleum.html/pid/15500/cid/482",
         "the Xung Khiem pavilion of Tu Duc tomb: a long low dark wooden pavilion with a bright yellow-orange glazed tiled"
         " roof with curved corners and ornate ridge decorations, built on wooden stilts at the edge of a lotus lake, a"
         " grey stone embankment in front"),
        ("nha-vuon", "lang-minh-mang", "Lăng Minh Mạng", 32, 30, "https://mia.vn/cam-nang-du-lich/lang-minh-mang-voi-net-dep-truyen-thong-dam-da-mau-sac-nho-giao-2444",
         "the Minh Lau pavilion of Minh Mang tomb: a square two-storey pavilion with yellow walls, red-brown curved tiled"
         " roofs on both tiers, standing on top of a high grey stone terrace with three flights of steps"),
        ("thuyen-rong", "cau-ngoi-thanh-toan", "Cầu ngói Thanh Toàn", 20, 32, "https://vinwonders.com/vi/wonderpedia/news/cau-ngoi-thanh-toan/",
         "the Thanh Toan tile-roofed bridge: a long low wooden footbridge on many wooden posts over the water, completely"
         " covered by a long grey-brown tiled roof with a slightly raised middle section, dark wood benches inside"),
    ],
    "da-nang": [
        ("nha-hang-hai-san", "nha-tho-con-ga", "Nhà thờ Con Gà", 40, 24, "https://vinwonders.com/vi/wonderpedia/news/nha-tho-chinh-toa-da-nang/",
         "the Da Nang Cathedral (Rooster church): a gothic church facade painted pastel pink with white trim, one tall"
         " central bell tower ending in a slim pointed spire with a small rooster weathervane, a round rose window,"
         " pointed-arch doors and many small pointed pinnacles"),
    ],
    "quang-nam": [
        ("xuong-dong-ghe", "my-son", "Thánh địa Mỹ Sơn", 32, 26, "https://mia.vn/cam-nang-du-lich/thanh-dia-my-son-tham-quan-thanh-dia-lich-su-cua-vuong-quoc-cham-pa-gan-hoi-an-273",
         "a Cham tower of the My Son sanctuary: an old square red-brown brick tower with a dark doorway and a projecting"
         " entrance porch, carved pilasters and false doors, a stepped crumbling top with some grass growing on it"),
    ],
    "quang-ngai": [
        ("xuong-dong-tau", "chua-hang-ly-son", "Chùa Hang Lý Sơn", 30, 32, "https://mia.vn/cam-nang-du-lich/chua-hang-ly-son-19303",
         "the Hang pagoda of Ly Son island: a tall layered brown volcanic rock cliff with green shrubs on top and a wide"
         " cave opening at its foot (the pagoda inside), a small white statue at the entrance, a short pale stone path"),
        ("lo-mach-nha", "son-my", "Khu chứng tích Sơn Mỹ", 32, 30, "https://www.sggp.org.vn/quang-ngai-ton-tao-di-tich-quoc-gia-khu-chung-tich-son-my-post704799.html",
         "the Son My memorial: a large white stone sculpture group on a wide stepped white plinth, a woman standing with"
         " one fist raised high above a group of figures, framed by dark green pine trees"),
    ],
    "binh-dinh": [
        ("vo-duong", "tuong-quang-trung", "Bảo tàng Quang Trung", 38, 26,
         "https://www.sggp.org.vn/dong-nguoi-dong-nghet-den-tham-quan-bao-tang-vua-quang-trung-nguyen-hue-dip-dau-xuan-post676754.html",
         "the Quang Trung statue at the Quang Trung museum: a tall dark bronze statue of an emperor in armour and a cape"
         " with one hand raised, on a tall black granite pedestal, the red-roofed museum hall low behind it"),
        ("lo-banh-trang", "thap-duong-long", "Tháp Dương Long", 34, 32,
         "https://baovanhoa.vn/van-hoa/hon-93-ti-dong-tu-bo-ton-tao-di-tich-quoc-dac-biet-thap-duong-long-115688.html",
         "the Duong Long Cham towers: three tall square red-orange brick towers in a row, the middle one tallest, with"
         " stepped tops, carved grey stone corners and dark arched doorways, a little grass growing on the tops"),
    ],
    "phu-yen": [
        ("nui-da-bia", "nui-da-bia-anh", "Núi Đá Bia", 34, 24, "https://mia.vn/cam-nang-du-lich/ve-dep-oai-ve-cua-nui-da-bia-giua-dat-troi-phu-yen-bao-la-rong-lon-2207",
         "Da Bia mountain: a green forested mountain whose summit is one huge upright grey granite rock pillar like a"
         " giant stone stele, drawn as one free-standing mountain"),
    ],
    "ninh-thuan": [
        ("ham-ruou-vang", "thap-po-rome", "Tháp Po Rome", 34, 28, "https://daibieunhandan.vn/den-ninh-thuan-khong-nen-bo-qua-thap-po-rome-10274368.html",
         "the Po Rome Cham tower: a square red-brown brick tower with three shrinking stepped tiers on top, each tier with"
         " small corner towers, arched false doors, on a low brick base on a rocky hill"),
    ],
    "binh-thuan": [
        ("resort", "tuong-phat-nam-ta-cu", "Tượng Phật nằm Tà Cú", 20, 32, "https://plo.vn/ton-vinh-nhung-nguoi-hop-suc-xay-tuong-phat-dai-49m-tren-nui-ta-cu-post693741.html",
         "the reclining Buddha of Ta Cu mountain: a very long white reclining Buddha statue lying on its side with the head"
         " resting on one hand, on a long grey stone base with steps, green forest behind (no people)"),
    ],
}
