"""Đợt 3 "mỗi tỉnh ít nhất 10 địa danh thật" — HẬU GIANG (trước chỉ có 2 ô thật: thiền viện Trúc Lâm,
tượng đài Chương Thiện; 6 ô mía trùng lặp). Thay 10 ô chung chung bằng 10 thắng cảnh thật → 12 ô r*/s*.
Ảnh: báo / trang du lịch (Commons đang bị chặn 429), đã soát bằng mắt, chép sẵn vào provinces/hau-giang/ref/,
credits.json ghi nguồn thật + "chỉ làm ảnh tham khảo". Tâm linh đúng trần 4: thiền viện (giữ) + đền thờ Bác Hồ
+ chùa Aranhứt + nhà thờ Vị Hưng. Giữ bản sắc mía: nhà máy đường + bó mía tím vẫn còn.

Dùng với swap_landmarks.py (cùng định dạng swaps_nhan_dien.py).
"""

# tỉnh: [(id cũ, id mới, tên, cao, rộng, URL bài gốc, mô tả tiếng Anh)]
SWAP = {
    "hau-giang": [
        ("nga-bay", "cho-noi-nga-bay", "Chợ nổi Ngã Bảy", 16, 30,
         "https://bazantravel.com/cho-noi-nga-bay-hau-giang/",
         "Nga Bay floating market: many long wooden sampan boats crowded side by side on a brown river, piled high"
         " with green pineapples, vegetables and clay pots, vendors in conical hats sitting among the goods (no text)"),
        ("tram-kiem-lam-lnh", "thap-canh-lnh", "Tháp canh Lung Ngọc Hoàng", 36, 18,
         "https://nucuoimekong.com/khu-du-lich-lung-ngoc-hoang-hau-giang",
         "the fire-watch tower of Lung Ngoc Hoang reserve: a tall slim grey steel lattice tower rising above the"
         " cajuput forest, with two square railed observation decks, the top one covered by a small flat roof"),
        ("lo-duong-thung", "tam-vu", "Di tích Chiến thắng Tầm Vu", 36, 20,
         "https://grooviet.com/destination/tam-vu-victory-monument/",
         "the Tam Vu victory monument: a tall tapering grey concrete tower on a wide stepped base, topped by a"
         " statue of a soldier lifting a captured cannon barrel overhead, thin tall trees around (no text)"),
        ("kho-mia", "den-tho-bac-ho", "Đền thờ Bác Hồ Lương Tâm", 24, 30,
         "https://laodong.vn/xa-hoi/am-long-ngay-gio-bac-1236451.ldo",
         "a memorial temple: one low wide hall with a double-layered orange tiled roof with upswept corners, cream"
         " walls and dark red columns, standing across a wide paved courtyard with clipped green shrubs (no text)"),
        ("truong-hoc-que", "chua-aranhut", "Chùa Aranhứt", 30, 30,
         "https://www.pinterest.com/pin/1048705463206620574/",
         "an old Khmer pagoda: a long low hall with layered orange-and-gold roofs with pointed gilded finials, a"
         " taller golden spire tower at one end, cream walls with gilded columns, tall green trees around"),
        ("nha-san-kenh", "nha-tho-vi-hung", "Nhà thờ Vị Hưng", 34, 26,
         "https://cmctourist.com.vn/trai-nghiem-1-ngay-o-hau-giang/",
         "Vi Hung church: a cream-and-white church with orange tiled roofs and two tall openwork steel bell towers"
         " with pointed tops flanking the triangular gabled facade (no text)"),
        ("ben-pha", "can-cu-tinh-uy", "Căn cứ Tỉnh ủy Cần Thơ", 18, 28,
         "https://vnanet.vn/vi/anh/anh-thoi-su-trong-nuoc-1014/di-tich-can-cu-tinh-uy-can-tho-dia-chi-do-giao-duc-truyen-thong-cach-mang-7991858.html",
         "a restored revolutionary-base memorial house: a single-storey cream house with a hipped grey tiled roof"
         " and an open front veranda on square columns, a slim flagpole in the swept yard, big trees behind (no text)"),
        ("xe-cho-mia", "bo-ke-xa-no", "Kênh xáng Xà No", 14, 30,
         "https://mia.vn/cam-nang-du-lich/vi-thanh-hau-giang-kinh-nghiem-du-lich-20579",
         "the Xa No canal at Vi Thanh: a straight muddy-green canal carrying one long green cargo barge, low grey"
         " stone embankments and a tree-lined paved promenade on both banks, a small road bridge crossing behind"),
        ("duong-phen", "cong-vien-xa-no", "Công viên Xà No", 14, 28,
         "https://dulichhaugiang.com.vn/cong-vien-xa-no-vi-thanh-hau-giang/",
         "a riverside park promenade: a paved walkway with a round flower bed, trees covered in hanging yellow"
         " blossom, white railings along the canal edge and a low arched bridge in the distance (no text)"),
        ("dao-mia", "cho-chom-hom", "Chợ chồm hổm Vị Thanh", 12, 28,
         "https://congly.vn/kham-pha-net-dep-doc-dao-cho-chom-hom-vi-thanh-466836.html",
         "an open-air squatting market on a wide paved square: rows of vendors in conical hats crouching behind low"
         " piles of vegetables and fruit laid on sheets on the ground, one woman carrying a shoulder pole walking"
         " in front, low market sheds behind (no text)"),
    ],
}
