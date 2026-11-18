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
}
