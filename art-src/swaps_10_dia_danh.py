"""ĐỢT "MỖI TỈNH ÍT NHẤT 10 ĐỊA DANH THẬT" (người dùng 18/11/2026: nhiều tỉnh "rất sơ sài và bị lặp" → chọn nâng mỗi
tỉnh lên ≥ 10 danh lam thắng cảnh thật, thay các ô món ăn / đồ vật / món trùng giữa các tỉnh).

Dùng với swap_landmarks.py (cùng định dạng swaps_nhan_dien.py). Ảnh: "File:..." = Wikimedia Commons; URL = bài báo /
trang du lịch (Commons gần như không có ảnh thắng cảnh miền núi), ảnh ĐÃ SOÁT BẰNG MẮT và chép sẵn vào
provinces/<tỉnh>/ref/ (không vào git), credits.json ghi nguồn thật + "chỉ làm ảnh tham khảo".
Làm theo đợt từ tỉnh yếu nhất; tỉnh nào không tìm đủ 10 thắng cảnh có hình dáng riêng thì ghi rõ ở đây.

Đã có ảnh nhưng KHÔNG dùng: động Nàng Tiên (chỉ ảnh trong hang), thác Roọm (trùng dáng thác Đầu Đẳng).
"""

# tỉnh: [(id cũ, id mới, tên, cao, rộng, "File:..." hoặc URL bài gốc, mô tả tiếng Anh)]
SWAP = {
    "bac-kan": [
        ("tram-kiem-lam", "thac-dau-dang", "Thác Đầu Đẳng", 30, 28, "File:Dau Dank Waterfall 2014.jpg",
         "Dau Dang waterfall: a white foaming river tumbling down in several low steps between huge rounded grey"
         " boulders, dense green jungle trees leaning over both banks"),
        ("dong-puong", "cua-dong-puong", "Động Puông", 32, 30, "File:Ba Be Lake - Puong cave.JPG",
         "the mouth of Puong cave: a huge dark limestone arch like a tunnel through a cliff, with a calm green river"
         " flowing through it and bright green forest and a limestone peak seen through the opening; hanging stalactites"
         " along the top edge of the arch"),
        ("mieu-dao", "dao-ba-goa", "Đảo Bà Góa", 28, 28,
         "https://successluggage.com/kinh-nghiem-va-gia-ve-tham-quan-dong-hua-ma-ba-be.html",
         "the Widow islet of Ba Be lake: one small rocky islet with reddish-brown undercut rock walls rising straight"
         " out of the water, wider at the top, crowned with a thick clump of green trees; a narrow strip of green lake"
         " water at the bottom with one tiny dugout canoe"),
        ("thuy-dien-nho", "thac-na-khoang", "Thác Nà Khoang", 32, 26,
         "https://luhanhvietnam.com.vn/du-lich/den-thac-na-khoang-bac-kan-hit-ha-khong-khi-trong-lanh.html",
         "Na Khoang waterfall: a white waterfall sliding diagonally down a smooth grey rock slope in two stages into a"
         " round green pool, framed by dark forest"),
        ("cau-treo", "ban-pac-ngoi", "Bản Pác Ngòi", 24, 30, "https://viptrip.vn/ban-pac-ngoi-ba-be.html",
         "Pac Ngoi village: a cluster of Tay wooden stilt houses with dark brown tiled roofs stepping up a steep green"
         " forested hillside right at the edge of the lake, a strip of calm green water in front"),
        ("mo-chi-kem", "dong-hua-ma", "Động Hua Mạ", 30, 26,
         "https://www.ivivu.com/blog/2015/12/buc-tranh-thien-nhien-mua-thu-ba-be/",
         "the entrance of Hua Ma cave: a small dark cave mouth low in a tall pale grey limestone cliff, stone steps with"
         " a railing climbing up to it, a small red-roofed notice board beside the steps (blank, no text), green trees"
         " around"),
        ("bo-cui", "deo-giang", "Di tích đèo Giàng", 18, 28,
         "https://vietsensetravel.com/tong-hop-dia-diem-du-lich-dep-tai-bac-kan-n.html",
         "the Giang pass victory monument: a long low grey stone wall carved with a bas-relief of soldiers, standing on a"
         " stepped stone terrace with red flower beds in front, a green hill behind"),
        ("ong-buong", "na-tu", "Khu di tích Nà Tu", 22, 24, "https://baolaichau.vn/xa-hoi/ve-na-tu-noi-bac-tang-thanh-nien-bon-cau-tho-bat-tu",
         "the Na Tu youth volunteers monument: a white-grey stone sculpture group of young road-building volunteers"
         " leaning forward together, carved from one jagged block, on a wide low stone pedestal"),
        ("vit-bau", "atk-cho-don", "Lán ATK Chợ Đồn", 18, 26, "https://vietnamtourism.gov.vn/post/43265",
         "a historic hideout hut of the Cho Don safety zone: a small wooden stilt hut with split-bamboo walls and a thick"
         " grey-brown palm-thatch roof, open underneath between the posts"),
        ("chuoi-rung", "ao-tien", "Ao Tiên", 16, 28, "https://www.kynghidongduong.vn/blog/ao-tien-coi-mong-ben-ho-ba-be.html",
         "the Fairy pond of Ba Be: a small still green pond enclosed by a wall of jungle-covered limestone, with a"
         " bamboo raft jetty reaching out into the water"),
    ],
    "yen-bai": [
        ("lo-say-que", "chua-ngoc-am", "Tháp chùa Ngọc Am", 44, 20,
         "https://chonthieng.com/dia-diem/chua-ngoc-am-tung-lam-tu-thanh-pho-yen-bai-yen-bai/",
         "the tower of Ngoc Am pagoda: a tall slim nine-storey octagonal pagoda tower, each storey with white walls, red"
         " columns and a small curved blue-grey tiled roof, tapering to a finial, with a low stone gate at its foot"),
        ("con-nuoc", "thac-pu-nhu", "Thác Pú Nhu", 34, 22,
         "https://tueantravel.com/kinh-nghiem-qua-cac-mua-du-lich-mu-cang-chai-phan-1/",
         "Pu Nhu waterfall: one tall white waterfall dropping straight down a dark rock cliff into a small pool with"
         " big boulders, green bushes on both sides"),
        ("choi-canh-lua", "doi-mam-xoi", "Đồi Mâm Xôi", 28, 30,
         "https://taybac.tv/01-so-hinh-anh-ruong-bac-thang-mu-cang-chai-tuyet-dep/",
         "the Mam Xoi (sticky rice tray) hill of Mu Cang Chai: a round dome-shaped hill ringed by many concentric"
         " terraced rice fields like a stack of golden-yellow plates, each terrace edged with a green bank, a tiny"
         " thatched hut on one side"),
        ("dap-thac-ba", "thuy-dien-thac-ba", "Thủy điện Thác Bà", 24, 30,
         "https://songda.vn/chuyen-de/chi-tiet/nha-may-thuy-dien-thac-ba/93",
         "Thac Ba hydropower plant: a long low grey concrete dam with a row of spillway gates and a boxy powerhouse,"
         " blue reservoir water behind it and a narrow outflow channel in front, green banks"),
        ("ben-thac-ba", "ho-thac-ba", "Hồ Thác Bà", 20, 30, "File:Thác Bà lake.jpg",
         "Thac Ba lake: several small round green forested islands with sandy yellow shores scattered on calm"
         " blue-green water, a small temple with a tiled roof on the nearest island"),
        ("kho-lua", "den-dong-cuong", "Đền Đông Cuông", 26, 30, "https://vietsensetravel.com/den-mau-dong-cuong-n.html",
         "Dong Cuong temple: a wide wooden temple hall with dark red columns and a heavy two-tier brown-red tiled roof"
         " with strongly upturned corners, on a broad flight of grey stone steps"),
        ("cay-pomu-yb", "che-co-thu-suoi-giang", "Chè cổ thụ Suối Giàng", 28, 28, "https://motogo.vn/suoi-giang-yen-bai/",
         "an ancient Shan tea tree of Suoi Giang: a very old low wide-spreading tea tree with thick twisted"
         " moss-covered pale branches and a broad flat crown of dark green leaves, a small pale standing stone at its foot (blank, no text)"),
        ("khan-pieu", "tuong-dai-nguyen-thai-hoc", "Tượng đài Nguyễn Thái Học", 24, 20,
         "https://giadinh.suckhoedoisong.vn/tham-di-tich-mo-nguyen-thai-hoc-va-nhung-chien-si-tre-tuoi-trong-cuoc-khoi-nghia-yen-bai-172210325163219593.htm",
         "the Yen Bai uprising memorial: a white stone group of standing figures on a white carved cloud-shaped base,"
         " on a tall dark grey granite pedestal"),
        ("con-dao-cat", "doi-mong-ngua", "Đồi Móng Ngựa", 18, 28, "https://sinhtour.vn/doi-mong-ngua-mu-cang-chai/",
         "the Horseshoe hill of Mu Cang Chai: bright green terraced rice fields curving in a big horseshoe shape around"
         " a hollow, a few pine trees on the ridge behind"),
        ("ca-suoi", "suoi-khoang-tram-tau", "Suối khoáng Trạm Tấu", 16, 28,
         "https://thaiantravel.com/suoi-khoang-nong-tram-tau-yen-bai",
         "the Tram Tau hot spring: a curved turquoise hot-spring pool edged with grey river stones, two small thatched"
         " umbrellas beside it and a wisp of steam"),
        ("non-thai", "rung-truc-pung-luong", "Rừng trúc Púng Luông", 24, 18,
         "https://tourhot24h.vn/tour-du-lich-mu-cang-chai-rung-truc-pu-luong-lai-chau-sapa-bac-ha-4n3d/",
         "the Pung Luong bamboo forest: a dense grove of very tall straight slender bright green bamboo stems with"
         " feathery leaves only at the top"),
    ],
    "lai-chau": [
        ("thac-nuoc", "thac-tac-tinh", "Thác Tác Tình", 40, 22, "https://luhanhvietnam.com.vn/du-lich/kham-pha-thac-Tac-Tinh.html",
         "Tac Tinh waterfall: a very tall thin white waterfall streaming down a steep dark mountain cliff, splitting"
         " into strands near the bottom, green bushes on the cliff"),
        ("cau-treo", "cau-hang-tom", "Cầu Hang Tôm", 22, 30, "https://luhanhvietnam.com.vn/du-lich/kinh-nghiem-tham-quan-cau-hang-tom.html",
         "the old Hang Tom suspension bridge: a long cable suspension bridge with two dark red steel A-shaped towers"
         " and a thin deck hung on many vertical cables, a strip of green river below"),
        ("nha-van-hoa", "den-le-thai-to", "Bia Lê Lợi", 30, 22,
         "https://chonthieng.com/dia-diem/den-tho-vua-le-loi-den-tho-vua-le-thai-to-nam-nhun-lai-chau/",
         "the Le Loi stele pavilion: a small open square pavilion with four dark red wooden columns and a curved"
         " brown-tiled roof with upturned corners, sheltering a grey stone stele (blank), stone lions at its steps"),
        ("cot-phat-song", "cau-kinh-rong-may", "Cầu kính Rồng Mây", 40, 26,
         "https://laichau.gov.vn/du-khach/cau-kinh-rong-may-ky-quan-tien-canh-cua-dat-troi-lai-chau-.html",
         "the Rong May glass bridge: a tall slim steel-and-glass elevator tower rising up a rocky mountainside, with a"
         " glass-floored walkway jutting out horizontally from its top over the drop"),
        ("ruong-bac-thang", "doi-che-tan-uyen", "Đồi chè Tân Uyên", 24, 30,
         "https://www.ivivu.com/blog/2023/02/net-dep-tho-mong-cua-doi-che-tan-uyen-o-lai-chau/",
         "the Tan Uyen tea hills: low rolling hills covered with neat parallel rows of bright green clipped tea bushes"
         " like corduroy, a few thin shade trees, misty mountains behind"),
        ("nha-may-che", "thuy-dien-lai-chau", "Thủy điện Lai Châu", 26, 30,
         "https://dulichdiaphuong.com/du-lich/du-lich-nha-may-thuy-dien-lai-chau-313.html",
         "Lai Chau hydropower dam: a massive pale grey concrete dam between two green mountain slopes, with a row of"
         " spillway gates in the middle shooting white jets of water into the brown river below"),
        ("trai-bo", "dinh-deo-van-long", "Dinh thự Đèo Văn Long", 24, 30,
         "https://diadiemvietnam.vn/dia-diem-du-lich-tai-lai-chau/",
         "the ruins of the Deo Van Long mansion: roofless crumbling stone-and-brick walls with empty arched doorways"
         " and window openings, overgrown with bushes, on top of a green river bank"),
        ("vuon-sam", "ban-sin-suoi-ho", "Bản Sin Suối Hồ", 22, 30, "https://mia.vn/cam-nang-du-lich/du-lich-ban-sin-suoi-ho-lai-chau-20665",
         "Sin Suoi Ho village: a row of three Hmong huts with low earthen walls and big shaggy grey-brown thatched"
         " roofs reaching almost to the ground, a low stone wall in front and pine trees behind"),
        ("cay-sa-mu", "thac-trai-tim", "Thác Trái Tim", 34, 20, "https://thiennhienmoitruong.vn/thac-trai-tim-giua-nui-rung-tay-bac.html",
         "the Heart waterfall of Sin Suoi Ho: a white waterfall falling in one narrow stream that widens into a fan at"
         " the bottom, down a dark rock face deep in thick green forest"),
        ("may-cay", "cong-troi-o-quy-ho", "Cổng trời Ô Quy Hồ", 22, 22, "https://sapatrip.vn/cong-troi-o-quy-ho-sapa/",
         "the Heaven Gate marker of O Quy Ho pass: a grey stone pyramid-shaped milestone with a red-and-gold star"
         " emblem (no text), standing on a rough stone base beside a rustic railing of dark wooden logs"),
        ("luoi-ca", "dong-pu-sam-cap", "Động Pu Sam Cáp", 22, 26,
         "https://www.ivivu.com/blog/2023/02/quan-the-hang-dong-pu-sam-cap-day-an-tuong-o-lai-chau/",
         "the entrance of Pu Sam Cap cave: a tall jagged cave mouth in craggy grey limestone hung with ferns and"
         " stalactites, stone steps leading up into the dark opening"),
    ],
    "gia-lai": [
        ("nui-dang-ya", "nui-lua-chu-dang-ya", "Núi lửa Chư Đăng Ya", 26, 30, "https://touring.vn/nui-lua-chu-dang-ya/",
         "Chu Dang Ya extinct volcano: a broad low cone with a wide shallow funnel crater at the top, its slopes and"
         " crater divided into a patchwork of small green, yellow and red-brown fields"),
        ("ben-bien-ho", "bien-ho", "Biển Hồ T'Nưng", 20, 30,
         "https://mia.vn/cam-nang-du-lich/chiem-nguong-bien-ho-pleiku-bien-ho-tnung-tuyet-dep-8139",
         "Bien Ho (T'Nung lake): a narrow green pine-covered peninsula with a small road running along it out into a"
         " deep blue crater lake, ending at a small red-roofed pavilion, low hills on the far shore"),
        ("nha-may-duong", "thuy-dien-ialy", "Thủy điện Ia Ly", 26, 30,
         "https://caonguyentourist.com/nha-may-thuy-dien-ialy-bieu-tuong-hung-vi-cua-gia-lai",
         "Ia Ly hydropower dam: a long rock-fill dam with a row of concrete spillway gates, turquoise reservoir water"
         " in front, red-earth and forested hills behind"),
        ("dien-mat-troi", "quang-truong-dai-doan-ket", "Quảng trường Đại Đoàn Kết", 24, 30,
         "https://vov.vn/chinh-tri/tuong-dai-bac-ho-voi-cac-dan-toc-tay-nguyen-bieu-tuong-cua-tinh-doan-ket-post1117374.vov",
         "Dai Doan Ket square of Pleiku: a tall bronze statue of a standing man with one arm raised on a stone"
         " pedestal, in front of a long curved pale grey stone relief wall carved like mountains, pine trees behind"),
        ("rung-cao-su", "hang-thong-tram-tuoi", "Hàng thông trăm tuổi", 34, 26,
         "https://mia.vn/cam-nang-du-lich/kinh-nghiem-kham-pha-hang-thong-tram-tuoi-gia-lai-cho-hoi-me-xe-dich-8275",
         "the hundred-year-old pine avenue: two rows of huge old pine trees with thick dark rough trunks and high"
         " spreading crowns meeting over a small straight road"),
        ("tram-cong-chieng", "nha-rong-kon-so-lal", "Nhà rông Kon Sơ Lăl", 40, 24,
         "https://thanhnien.vn/xu-so-nha-rong-tuyet-my-185230401235725677.htm",
         "the Kon So Lal communal house: a Bahnar rong house on wooden stilts with an enormous steep axe-blade-shaped"
         " grey thatched roof about four times as tall as the wooden walls, a wooden stair up to the veranda"),
        ("thap-nuoc-gl", "chua-buu-minh", "Chùa Bửu Minh", 36, 26,
         "https://gody.vn/bai-viet/chua-buu-minh-gia-lai-noi-binh-yen-giua-doi-che-xanh-mat-cua-dai-ngan-8785",
         "Buu Minh pagoda: a tall slim multi-storey pagoda tower with dark brown-red tiled roofs rising behind a wide"
         " hall whose big steep tiled roof is shaped like a highland rong house, set among green tea fields (no text)"),
        ("say-cao-su", "thac-phu-cuong", "Thác Phú Cường", 30, 26, "https://gialai.info/thac-phu-cuong/",
         "Phu Cuong waterfall: a white waterfall plunging in one straight curtain over the edge of a dark basalt"
         " cliff into a rocky stream bed with big black boulders, trees on the rim"),
        ("quan-pho-kho", "nha-tho-plei-chuet", "Nhà thờ Plei Chuet", 32, 20, "https://topgialai.net/nha-tho-pleichuet/",
         "Plei Chuet church: a church built like a Jrai rong house on stilts, with a very tall steep triangular"
         " tin roof, a round patterned emblem and a small cross on the gable, and a wide brick staircase up to the door"),
        ("xe-cong-nong", "nha-luu-niem-nup", "Nhà lưu niệm Anh hùng Núp", 22, 28,
         "https://utotech.vn/du-lich-kbang-gia-lai-co-gi-dang-de-ghe-trai-nghiem-ngay/",
         "the Hero Nup memorial house: a wide building on a raised base with a steep red-tiled gable roof in highland"
         " style, white walls with brown timber trim, a square sun-pattern emblem on the gable and a central staircase"),
        ("banh-can", "tay-son-thuong-dao", "Tây Sơn Thượng đạo", 20, 28, "https://www.greensm.com/vn-vi/news/tay-son-thuong-dao-gia-lai",
         "the Tay Son Thuong Dao temple at An Khe: a single-storey temple with a red-tiled roof with curved corners,"
         " cream-yellow walls, red columns and three doorways, on a low stepped base"),
    ],
    "dak-nong": [
        ("hang-nui-lua", "hang-chu-bluk", "Hang núi lửa Chư Bluk", 26, 30,
         "https://tieudaotu.com/hang-c7-chu-bluk-hang-dong-nui-lua-dak-nong/",
         "a Chu Bluk volcanic lava cave: a collapsed lava-tube skylight seen from inside, a round opening in dark"
         " basalt rock with bright daylight pouring in onto a mound of rubble covered in green ferns and vines"),
        ("mo-bo-xit", "ho-ta-dung", "Hồ Tà Đùng", 22, 30, "https://go2joy.vn/blog/khu-du-lich-ho-ta-dung-dak-nong/",
         "Ta Dung lake: many small rounded green forested islands and peninsulas with irregular shores scattered"
         " across deep blue water, like a miniature bay"),
        ("nha-may-alumin", "tuong-dai-ntrang-long", "Tượng đài N'Trang Lơng", 40, 28,
         "https://tuoitre.vn/khanh-thanh-tuong-dai-n-trang-long-sau-7-nam-xay-dung-20221220093538314.htm",
         "the N'Trang Long monument: a tall grey stone statue of a highland warrior chief standing with a sword and"
         " shield, on a high stepped pedestal whose base is ringed with relief carvings and round bronze-drum emblems"),
        ("vuon-tieu", "thac-lieng-nung", "Thác Liêng Nung", 36, 24,
         "https://www.traveloka.com/vi-vn/explore/destination/thac-lieng-nung-acc/245308",
         "Lieng Nung waterfall: one tall white waterfall dropping from the lip of a curved amphitheatre of dark"
         " columnar basalt cliffs with a deep overhang behind the water, green grassy slopes on both sides"),
        ("vuon-macca", "thac-dak-glun", "Thác Đắk G'lun", 34, 26, "https://52hz.vn/thac-dak-glun/",
         "Dak G'lun waterfall: a thin tall white waterfall falling from a high brown rock ledge into a rocky pool,"
         " framed by lush jungle"),
        ("xuong-hat-dieu", "thien-vien-dao-nguyen", "Thiền viện Trúc Lâm Đạo Nguyên", 28, 28,
         "https://travelsgcc.com/tour/teambuilding-thien-vien-truc-lam-dao-nguyen-dak-nong",
         "Truc Lam Dao Nguyen zen monastery: a dark brown wooden two-storey hall with two tiers of dark tiled roofs"
         " with gently upturned corners, on a stone terrace with a stair and small stone lanterns"),
        ("tram-dia-chat", "nui-lua-nam-kar", "Núi lửa Nâm Kar", 24, 30,
         "https://travelviet.net/vn/news/ha-noi/top-9-ngon-nui-lua-noi-tieng-o-viet-nam-canh-dep-sieu-thuc",
         "Nam Kar volcano: a low round grassy volcanic cone with a deep bowl-shaped crater in its top, the crater"
         " floor yellow-brown, a few trees on the rim"),
        ("rung-tre", "chua-phap-hoa", "Chùa Pháp Hoa", 28, 30, "https://52hz.vn/chua-phap-hoa-dak-nong/",
         "Phap Hoa pagoda of Gia Nghia: a wide temple hall with two tiers of red-brown tiled roofs with strongly"
         " curled upturned corners, dark wooden columns, at the top of a broad stone staircase"),
        ("lo-say-tieu", "thac-gia-long", "Thác Gia Long", 20, 30, "https://luhanhvietnam.com.vn/du-lich/cac-ngon-thac-o-dak-nong.html",
         "Gia Long waterfall: a very wide low curtain of white water pouring over a long straight basalt ledge across"
         " the whole river, a rustic wooden railing in front"),
        ("thung-ong", "nha-nguc-dak-mil", "Nhà ngục Đắk Mil", 20, 28, "https://dulich.daknong.gov.vn/vi/place/details/nha-nguc-dak-mil-23",
         "Dak Mil prison historic site: a long low dark wooden plank house on short stilts with a brown tiled roof,"
         " and in front of it a tall rough natural standing stone on a round grey pedestal (no text)"),
    ],
    "lang-son": [
        ("cho-trung-tam", "cho-dong-kinh", "Chợ Đông Kinh", 26, 30,
         "https://timtaxi.vn/cho-dong-kinh-lang-son-co-gi/",
         "Dong Kinh market of Lang Son: a big boxy three-storey pale blue-green market hall with a wide arched"
         " entrance, rows of small windows and a short tower sign block on the roof (blank, no text)"),
        ("khach-san-bien-gioi", "chua-tam-thanh", "Chùa Tam Thanh", 36, 28,
         "https://buulong.com.vn/chua-tam-thanh-o-lang-son.html",
         "Tam Thanh pagoda of Lang Son: an ochre-yellow three-arched gate with two tiers of red tiled roofs with"
         " upturned corners, built right at the foot of a towering grey-green karst cliff that rises behind it"),
        ("nha-pho", "thanh-nha-mac", "Thành nhà Mạc", 30, 28, "https://antamtour.vn/thanh-nha-mac",
         "the Mac dynasty citadel ruins of Lang Son: a weathered dark stone rampart with an arched gateway on a green"
         " hill, a long stone staircase climbing up to it between rocky karst outcrops"),
        ("ben-xe", "den-ky-cung", "Đền Kỳ Cùng", 26, 28, "https://diadiemvietnam.vn/den-ky-cung/",
         "Ky Cung temple: an ornate ochre-yellow temple gate with three doorways, red-and-gold trim, small curved"
         " green-tiled roofs with dragon finials, and two white stone lions in front"),
        ("cho-dem", "ga-dong-dang", "Ga Đồng Đăng", 24, 30,
         "https://blog.vexere.com/ga-dong-dang/",
         "Dong Dang international railway station: a long cream-yellow French-colonial station building with a taller"
         " arched centre block, green-shuttered windows and a red flag on the roof"),
        ("kho-hang", "ai-chi-lang", "Ải Chi Lăng", 30, 30, "https://vinpearl.com/vi/kham-pha-lich-su-va-ve-dep-cua-ai-chi-lang-lang-son",
         "Chi Lang pass: a narrow green valley with rice fields and a small village squeezed between steep dark"
         " jagged karst mountains rising on both sides"),
        ("thung-hang", "nang-to-thi", "Nàng Tô Thị", 24, 20, "https://www.tichxua.com/hon-vong-phu-truyen-thuyet-nang-to-thi/",
         "the To Thi rock of Lang Son: a natural grey limestone pillar on a hilltop shaped like a standing woman"
         " holding a child, looking out over distant green fields, small bushes at its foot"),
        ("xe-ba-gac", "dong-nhi-thanh", "Động Nhị Thanh", 24, 26,
         "https://vietnamnet.vn/nhi-thanh-hang-dong-ky-vi-giua-pho-thi-lang-son-653187.html",
         "the Nhi Thanh grotto temple: a small ochre temple with red tiled roofs and colourful flags built against"
         " the dark mouth of a cave in a leafy limestone hill"),
    ],
    "tuyen-quang": [
        ("lan-tre", "lan-na-nua", "Lán Nà Nưa", 22, 26, "https://vinpearl.com/vi/cay-da-tan-trao-tuyen-quang",
         "Na Nua hut of Tan Trao: a small bamboo stilt hut with woven bamboo walls and a shaggy grey palm-leaf roof,"
         " standing among tall bamboo, a low red rope fence on short posts in front"),
        ("kho-quan-luong", "thanh-co-tq", "Thành cổ Tuyên Quang", 26, 28,
         "https://vov.vn/xa-hoi/thanh-pho-tuyen-quang-tro-lai-phong-quang-sach-dep-chi-sau-1-ngay-nuoc-rut-post1121112.vov",
         "the ancient citadel gate of Tuyen Quang: a squat weathered brick-and-stone gate with one tall arched"
         " passage, mottled dark grey and brown, bushes growing on its flat top, standing on a city roundabout lawn"),
        ("truong-lang", "quang-truong-ntt", "Quảng trường Nguyễn Tất Thành", 26, 30,
         "https://ecotour.com.vn/dia-diem-du-lich-tuyen-quang",
         "Nguyen Tat Thanh square of Tuyen Quang: a grey stone statue group of a standing leader with raised hand"
         " among workers, backed by a wide jagged mountain-shaped stone relief wall, a tall flagpole beside it"),
        ("suoi-khoang", "den-ha-tq", "Đền Hạ", 26, 28, "https://mia.vn/cam-nang-du-lich/di-tich-den-ha-tuyen-quang-19369",
         "Ha temple of Tuyen Quang: an old temple with layered dark red tiled roofs with gently curved ridges and"
         " dragon ornaments, cream walls and red columns, shaded by old trees with bonsai pots in the yard"),
        ("cho-cam", "den-thuong-tq", "Đền Thượng", 24, 28, "https://vtv.vn/xa-hoi/tuyen-quang-nhieu-hoat-dong-van-hoa-dac-sac-tai-le-hoi-den-ha-den-thuong-den-y-la-20250219105415506.htm",
         "Thuong temple of Tuyen Quang: a small temple with stacked red tiled roofs and red flags, perched on a green"
         " tree-covered bank high above a wide calm river"),
        ("rung-lim", "nui-pac-ta", "Núi Pác Tạ", 38, 28, "https://vtv.vn/doi-song/ngan-ngo-ngam-ve-dep-mong-mo-cua-nui-pac-ta-20240102094250454.htm",
         "Pac Ta mountain of Na Hang: one steep dark green cone-shaped mountain with a bare rocky summit rising alone"
         " above a calm blue-green reservoir, lower forested hills at its base, reflected in the water"),
        ("cau-tre-suoi", "cau-tinh-huc", "Cầu Tình Húc", 20, 30,
         "https://laodong.vn/xa-hoi/lang-banh-ben-song-lo-nghi-ngut-khoi-toa-nhung-ngay-cuoi-nam-1301185.ldo",
         "Tinh Huc bridge over the Lo river: a modern cable-stayed bridge with a single white Y-shaped pylon leaning"
         " slightly, golden-yellow stay cables fanning down to a long pale deck on round piers over a wide river"),
        ("bep-hoang-cam", "thac-ban-ba", "Thác Bản Ba", 30, 26,
         "https://phuongnam.vanhoavaphattrien.vn/chiem-hoa-tuyen-quang-phat-trien-khu-du-lich-thac-ban-ba-theo-huong-ben-vung-khai-thac-hieu-qua-tiem-nang-ve-du-lich-a28576.html",
         "Ban Ba waterfall: a wide waterfall sliding down several mossy rock steps in many white strands into a"
         " round turquoise pool, dense green forest around"),
    ],
    "phu-tho": [
        ("hoa-chat", "den-mau-au-co", "Đền Mẫu Âu Cơ", 28, 28, "https://vanhoatamlinh.com/den-quoc-mau-au-co-o-ha-hoa-phu-tho/",
         "Au Co Mother temple gate: a weathered white-grey stone three-door gate with layered square pillars, a small"
         " two-tier curved roof over the tall middle door and carved panels, old trees behind (no text)"),
        ("nha-may-giay", "quang-truong-hv", "Quảng trường Hùng Vương", 24, 30,
         "https://laodong.vn/du-lich/kham-pha/choi-dau-khi-ghe-tham-viet-tri-dip-nghi-le-1185762.html",
         "Hung Vuong square of Viet Tri: a very wide flat paved plaza with a round lawn circle and rows of flagpoles,"
         " a long low white government building with a dark flat roof across the far side"),
        ("tram-bom", "bao-tang-hung-vuong", "Bảo tàng Hùng Vương", 26, 30,
         "https://aseantraveller.net/tin-tuc/867_bao-tang-hung-vuong-tai-khu-di-tich-den-hung.html",
         "Hung Vuong museum at Den Hung: a white two-storey building in the shape of a traditional communal house on"
         " short stilts, a wide dark red-brown hipped roof, a round bronze-drum emblem on the upper facade, small red flags"),
        ("cho-muong", "cau-di-bo-van-lang", "Cầu đi bộ Văn Lang", 24, 30,
         "https://www.traveloka.com/vi-vn/explore/destination/cong-vien-van-lang-viet-tri/311379",
         "the Van Lang park footbridge of Viet Tri: a gently arched white pedestrian bridge over a lake, carrying at"
         " its middle a slender golden tower of stacked flaring tiers like a stylised lotus"),
        ("cay-thi", "doi-che-long-coc", "Đồi chè Long Cốc", 26, 30, "https://xevietnam.com/doi-che-long-coc-oc-dao-xanh-voi-ve-dep-me-hoac-o-phu-tho",
         "the Long Coc tea hills: several small round mounds completely covered in neat concentric rings of bright"
         " green clipped tea bushes, thin white mist lying between the mounds"),
        ("mieu-hat-xoan", "den-lac-long-quan", "Đền Lạc Long Quân", 26, 28,
         "https://phuthotoplist.com/quan-the-di-tich-den-hung-phu-tho-net-dep-lich-su-viet-nam/",
         "Lac Long Quan temple at Den Hung: a temple gate with three dark-red curved tiled roofs with swooping ridge"
         " ends, cream walls and red doors, on a stepped stone terrace on a green hill with a red flag on top"),
        ("lo-banh-chung", "dam-ao-chau", "Đầm Ao Châu", 20, 30, "https://doanhungtour.vn/vi/p58-dam-ao-chau-gan-doan-hung",
         "Ao Chau lagoon: calm blue-green water dotted with many small rounded islands covered in dark green trees,"
         " low wooded hills on the horizon"),
        ("trau-cau", "thac-xuan-son", "Thác Xuân Sơn", 24, 20,
         "https://mytour.vn/vi/blog/bai-viet/kham-pha-vuon-quoc-gia-xuan-son-voi-he-sinh-thai-da-dang-va-phong-phu.html",
         "a jungle waterfall in Xuan Son national park: a thin white cascade sliding down mossy dark rock steps into a"
         " small clear pool, hemmed in by dense ferns and hanging vines"),
    ],
    "bac-giang": [
        ("nha-may-dam", "tay-yen-tu", "Tây Yên Tử", 36, 28,
         "https://thuonghieucongluan.com.vn/chiem-nguong-ve-dep-cua-khu-du-lich-tam-linh-sinh-thai-tay-yen-tu-a188523.html",
         "the Tay Yen Tu upper temple: brown-red timber temple halls with layered dark tiled roofs standing on a"
         " mountain ridge, reached by a curved stone walkway on arches, forested slopes falling away below"),
        ("kho-lanh", "chua-bo-da", "Vườn tháp chùa Bổ Đà", 26, 30,
         "https://vov.vn/multimedia/anh/can-canh-vuon-thap-co-chua-bo-da-o-bac-giang-dep-nhu-bong-lai-tien-canh-post967985.vov",
         "the stupa garden of Bo Da pagoda: a dense cluster of old brick stupas of different heights, each a stack of"
         " mottled grey-brown brick tiers with a small rounded top, green trees between them"),
        ("cho-vai", "dinh-tho-ha", "Đình Thổ Hà", 26, 30, "http://www.covatvietnam.info/dinh-chua-co/dinh-tho-ha-bac-giang/",
         "Tho Ha communal house: a long low dinh with a huge curved dark-tiled roof whose ridge ends sweep up like"
         " boat prows, rows of dark wooden columns under the deep eaves, a slim flagpole in the brick yard"),
        ("ben-do-song-cau", "ho-cam-son", "Hồ Cấm Sơn", 20, 30,
         "https://vov.vn/multimedia/anh/bac-giang-danh-thuc-tiem-nang-du-lich-ho-cam-son-post950973.vov",
         "Cam Son lake: a wide calm lake with scattered low green islands, bamboo and banana groves along the near"
         " shore, layered blue hills on the horizon"),
        ("cay-vai-co", "cay-da-huong", "Cây dã hương nghìn tuổi", 32, 30,
         "https://afamily.vn/can-canh-cay-da-huong-nghin-nam-tuoi-hut-khach-du-lich-o-bac-giang-20221216150234508.chn",
         "the thousand-year camphor tree of Tien Luc: one colossal tree with a thick gnarled grey trunk and a vast"
         " spreading crown of small dark leaves, ringed by a low red wooden fence with a small stone stele (no text)"),
        ("lo-say-vai", "dong-cao", "Thảo nguyên Đồng Cao", 24, 30,
         "https://muongthanh.com/blog-du-lich/kham-pha-nhung-diem-du-lich-it-nguoi-biet-tai-thanh-pho-bac-giang-n472.html",
         "Dong Cao grassland: smooth rolling hills of short green grass with a few scattered grey boulders, two tiny"
         " camping tents on a crest, hazy mountain ridges behind"),
        ("cau-song-thuong", "lang-dinh-huong", "Lăng Dinh Hương", 20, 28,
         "http://vietlandmarks.com/module/groups/action/view/id/191",
         "Dinh Huong stone tomb: a raised laterite terrace bearing a carved grey stone altar block, flanked by two"
         " weathered stone statues of horses with grooms, worn stone steps in front, bushes around"),
    ],
}
