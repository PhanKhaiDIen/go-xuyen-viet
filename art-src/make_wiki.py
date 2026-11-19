"""Sinh src/renderer/wiki.js: công trình / món ăn của từng tỉnh → bài Wikipedia tiếng Việt (bấm vào để mở).

Người dùng 16/11/2026: "click vào kiến trúc nào đã xây thì mở link wiki của kiến trúc đó, nếu là đồ ăn thì mở wiki
của đồ ăn đó". KHÔNG đoán link: chỉ nhận bài CÓ THẬT trên vi.wikipedia.org.

python -I -X utf8 art-src/make_wiki.py           # tra lại mọi tỉnh, ghi wiki.js + bảng soát wiki-review.txt
1. Tra đúng tên công trình (theo redirect). Bài định hướng (disambiguation) thì bỏ.
2. Không có → tra TITLE[id] (tên bài chọn tay sau khi soát) nếu có.
3. SKIP: tên trùng một bài không đúng nghĩa (vd tên chung chung) → không gắn link.
Sau khi chạy, soát wiki-review.txt: dòng "?" là gợi ý tìm kiếm, chưa gắn; muốn dùng thì chép vào TITLE.
"""
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "src" / "renderer" / "wiki.js"
API = "https://vi.wikipedia.org/w/api.php"
UA = "LangGoArtTool/0.1 (pixel game wiki links)"

# "tỉnh/id": "Tên bài" — chọn tay sau khi soát gợi ý
TITLE = {
    # Hà Nội + ĐBSH
    "ha-noi/nha-tho-lon": "Nhà thờ Lớn Hà Nội", "ha-noi/thap-rua": "Tháp Rùa", "ha-noi/doan-mon": "Đoan Môn",
    "ha-noi/the-huc": "Đền Ngọc Sơn", "ha-noi/keangnam": "Landmark 72", "ha-noi/pho": "Phở",
    "ha-noi/bun-cha": "Bún chả", "ha-noi/bia-hoi": "Bia tươi",
    "bac-ninh/hoa-phong": "Chùa Dâu", "bac-ninh/den-do": "Đền Đô", "bac-ninh/banh-phu-the": "Bánh phu thê",
    "ha-nam/banh-cuon-cha": "Bánh cuốn", "ha-nam/ben-tam-chuc": "Khu du lịch Tam Chúc",
    "hai-duong/gom-chu-dau": "Gốm Chu Đậu – Mỹ Xá", "hai-duong/banh-dau-xanh": "Bánh đậu xanh",
    "hai-duong/xuong-banh": "Bánh đậu xanh", "hai-duong/cha-ruoi": "Chả rươi",
    "hai-phong/banh-da-cua": "Bánh đa cua", "hai-phong/banh-mi-que": "Bánh mì que",
    "hai-phong/nha-tho": "Nhà thờ chính tòa Hải Phòng",
    "hung-yen/cho-pho-hien": "Quần thể di tích Phố Hiến",
    "hung-yen/thuong-diem": "Quần thể di tích Phố Hiến", "hung-yen/chum-tuong": "Tương Bần",
    "hung-yen/xuong-tuong": "Tương Bần",
    "nam-dinh/pho-bo": "Phở", "nam-dinh/xe-pho": "Phở", "nam-dinh/thap-chim": "Vườn quốc gia Xuân Thủy",
    "ninh-binh/bai-dinh-thap": "Chùa Bái Đính", "ninh-binh/hang-thuyen": "Quần thể danh thắng Tràng An",
    "ninh-binh/ben-thuyen": "Khu du lịch sinh thái Tràng An",
    "ninh-binh/cong-hoa-lu": "Cố đô Hoa Lư", "ninh-binh/com-chay": "Cơm cháy", "ninh-binh/dong-thien-ha": "Động Thiên Hà",
    "ninh-binh/thung-nham": "Khu du lịch sinh thái Thung Nham",
    "thai-binh/chua-keo": "Chùa Keo Thái Bình", "thai-binh/banh-cay": "Bánh cáy",
    "vinh-phuc/tay-thien": "Thiền viện Trúc Lâm Tây Thiên", "vinh-phuc/ben-dai-lai": "Hồ Đại Lải", "vinh-phuc/su-su": "Su su",
    # Đông Bắc (tên trong game khác tên bài; đã đọc phần mở đầu bài, đúng nghĩa)
    "bac-giang/vinh-nghiem": "Chùa Vĩnh Nghiêm (Bắc Ninh)",  # Bắc Giang nhập Bắc Ninh 7/2025, bài đổi tên theo
    "bac-giang/lo-gom-tho-ha": "Thổ Hà", "bac-giang/cong-tho-ha": "Thổ Hà",
    "bac-giang/doi-vai": "Vải thiều",
    "bac-kan/xuong-mien": "Miến", "bac-kan/me-mien": "Miến", "bac-kan/nha-san-tay": "Nhà sàn",
    "cao-bang/banh-cuon-trung": "Bánh cuốn", "cao-bang/mat-than": "Núi Thủng",
    "ha-giang/thang-co": "Thắng cố",
    "lang-son/lon-quay": "Lợn quay", "lang-son/hat-de-ls": "Bánh khảo", "lang-son/bao-hoi": "Đại hồi",
    "lao-cai/chop-fansipan": "Fansipan", "lao-cai/bai-da-co": "Bãi đá cổ Sa Pa", "lao-cai/rau-cai-meo": "Cải mèo",
    "phu-tho/den-thuong": "Đền Hùng", "phu-tho/vuon-buoi": "Bưởi Đoan Hùng", "phu-tho/sap-buoi": "Bưởi Đoan Hùng",
    "phu-tho/trau-cau": "Ăn trầu", "phu-tho/lo-banh-chung": "Bánh chưng",
    "quang-ninh/yen-tu": "Yên Tử", "quang-ninh/sa-sung": "Sá sùng", "quang-ninh/hai-dang": "Hải đăng",
    "thai-nguyen/banh-chung-bo-dau": "Bánh chưng", "thai-nguyen/doi-che": "Trà Tân Cương",
    "thai-nguyen/sap-che": "Trà Tân Cương", "thai-nguyen/lo-cao": "Lò cao", "thai-nguyen/thap-nuoc": "Tháp nước",
    "tuyen-quang/vuon-cam": "Cam sành", "tuyen-quang/sap-cam": "Cam sành",
    "yen-bai/dap-thac-ba": "Thủy điện Thác Bà", "yen-bai/ben-thac-ba": "Hồ Thác Bà", "yen-bai/tao-meo": "Táo mèo",
    "yen-bai/mat-ong": "Mật ong", "yen-bai/lo-say-que": "Quế", "yen-bai/nha-san-thai": "Nhà sàn",
    # Tây Bắc
    "hoa-binh/lo-ruou-can": "Rượu cần", "hoa-binh/binh-ruou-can": "Rượu cần", "hoa-binh/nha-san-muong": "Nhà sàn",
    "hoa-binh/deo-thung-khe": "Đèo Thung Khe", "lai-chau/am-tra": "Chè Shan tuyết",
    "son-la/xoi-nep-cam": "Gạo nếp cẩm", "son-la/dap-thuy-dien": "Nhà máy thủy điện Sơn La",
    # 38 tỉnh miền Trung, Tây Nguyên, Nam Bộ (18/11/2026): đã tra API + đọc câu mở đầu; bỏ bài sai nghĩa
    "an-giang/nha-bac-ton": "Khu lưu niệm Chủ tịch Tôn Đức Thắng", "an-giang/phat-di-lac-nui-cam": "Núi Cấm",
    "ba-ria-vung-tau/banh-canh-ghe": "Bánh canh", "ba-ria-vung-tau/hon-ba": "Hòn Bà (Vũng Tàu)",
    "ba-ria-vung-tau/tuong-chua-kito": "Tượng Chúa Kitô Vua (Vũng Tàu)", "bac-lieu/dien-gio": "Nhà máy điện gió Bạc Liêu",
    "bac-lieu/nha-cong-tu": "Công tử Bạc Liêu", "bac-lieu/nhan-bac-lieu": "Nhãn",
    "ben-tre/dao-dua": "Đạo Dừa", "binh-dinh/banh-hoi": "Bánh hỏi",
    "binh-dinh/ben-ca-no": "Bãi Kỳ Co", "binh-dinh/cau-vuot-dam": "Cầu Thị Nại",
    "binh-dinh/choi-bai-choi": "Bài Chòi", "binh-dinh/lo-ruou-bau-da": "Rượu Bàu Đá",
    "binh-duong/banh-beo-bi": "Bánh bèo", "binh-duong/nha-tho-phu-cuong": "Nhà thờ chính tòa Phú Cường",
    "binh-duong/xuong-son-mai": "Sơn mài", "binh-phuoc/cong-ba-ra": "Núi Bà Rá",
    "binh-phuoc/dieu-rang-muoi": "Điều", "binh-phuoc/trai-dieu": "Điều",
    "binh-thuan/lang-chai-mui-ne": "Mũi Né", "binh-thuan/po-sah-inu": "Tháp Po Sah Inư",
    "binh-thuan/suoi-tien": "Suối Tiên (Mũi Né)", "binh-thuan/tuong-phat-nam-ta-cu": "Núi Tà Cú",
    "binh-thuan/vuon-thanh-long": "Thanh long", "ca-mau/cot-co-mui-ca-mau": "Mũi Cà Mau",
    "ca-mau/hai-dang-hon-khoai": "Quần đảo Hòn Khoai", "ca-mau/khi-dien-dam": "Dự án Khí – Điện – Đạm Cà Mau",
    "ca-mau/mat-ong-u-minh": "Mật ong", "ca-mau/mui-ca-mau": "Mũi Cà Mau",
    "can-tho/banh-hoi-heo-quay": "Bánh hỏi", "can-tho/chua-ong": "Hội quán Quảng Triệu (Cần Thơ)",
    "can-tho/lau-chuong-truc-lam": "Thiền viện Trúc Lâm Phương Nam", "can-tho/nem-nuong-cai-rang": "Nem nướng",
    "can-tho/tuong-bac-ninh-kieu": "Bến Ninh Kiều", "da-nang/ba-na": "Bà Nà",
    "da-nang/bai-tam-my-khe": "Bãi biển Mỹ Khê", "da-nang/linh-ung": "Chùa Linh Ứng",
    "da-nang/nha-tho-con-ga": "Nhà thờ chính tòa Đà Nẵng", "dak-lak/ben-ho-lak": "Hồ Lắk",
    "dak-lak/doi-ca-phe": "Cà phê", "dak-nong/dray-sap": "Thác Đray Sáp",
    "dak-nong/hang-nui-lua": "Hang động núi lửa Krông Nô", "dak-nong/macca": "Mắc ca",
    "dak-nong/tram-dia-chat": "Công viên địa chất Đắk Nông", "dak-nong/vuon-macca": "Mắc ca",
    "dong-nai/cay-rung-cat-tien": "Vườn quốc gia Cát Tiên", "dong-nai/chom-chom": "Chôm chôm",
    "dong-nai/da-buu-long": "Khu du lịch Bửu Long", "dong-nai/khue-van-cac": "Văn miếu Trấn Biên",
    "dong-nai/lang-da": "Khu du lịch Bửu Long", "dong-nai/nha-ga-san-bay": "Sân bay quốc tế Long Thành",
    "dong-nai/nha-tho-xuan-loc": "Nhà thờ chính tòa Xuân Lộc", "dong-thap/banh-phong-tom": "Bánh phồng tôm",
    "dong-thap/cong-go-thap": "Gò Tháp", "dong-thap/mo-nguyen-sinh-sac": "Khu di tích Nguyễn Sinh Sắc",
    "gia-lai/bui-da-quy": "Dã quỳ", "gia-lai/nha-mo": "Nhà mồ Tây Nguyên",
    "ha-tinh/cang-vung-ang": "Cảng Sơn Dương – Vũng Áng", "ha-tinh/lo-cu-do": "Kẹo Cu Đơ",
    "ha-tinh/thien-cam": "Thiên Cầm", "ha-tinh/vuon-buoi-phuc-trach": "Bưởi Phúc Trạch",
    "hau-giang/nga-bay": "Chợ nổi Ngã Bảy", "hau-giang/ruong-khom": "Khóm Cầu Đúc",
    "hau-giang/tram-kiem-lam-lnh": "Khu bảo tồn thiên nhiên Lung Ngọc Hoàng", "hau-giang/vuon-chanh": "Chanh không hạt",
    "hue/bun-bo": "Bún bò Huế", "hue/truong-quoc-hoc": "Trường Trung học phổ thông chuyên Quốc Học – Huế",
    "hue/xuong-non": "Nón bài thơ", "khanh-hoa/cho-dam": "Chợ Đầm",
    "khanh-hoa/nem-nuong": "Nem nướng", "khanh-hoa/nha-yen": "Yến sào",
    "khanh-hoa/ponagar": "Tháp Po Nagar", "kien-giang/ga-cap-treo-hon-thom": "Cáp treo Hòn Thơm",
    "kien-giang/lang-mac-cuu": "Mạc Cửu", "kien-giang/nha-thung-nuoc-mam": "Nước mắm Phú Quốc",
    "kien-giang/vuon-tieu": "Hồ tiêu", "kon-tum/nha-rong": "Nhà rông",
    "kon-tum/nha-san-bahnar": "Nhà sàn", "kon-tum/sam-ngoc-linh": "Sâm Ngọc Linh",
    "kon-tum/thong-mang-den": "Măng Đen", "kon-tum/vuon-sam": "Sâm Ngọc Linh",
    "lam-dong/biet-thu-phap": "Kiến trúc Đà Lạt", "lam-dong/dau-nanh": "Sữa đậu nành",
    "lam-dong/dau-tay": "Dâu tây", "lam-dong/nha-tho-con-ga": "Nhà thờ chính tòa Đà Lạt",
    "lam-dong/truc-lam": "Thiền viện Trúc Lâm Đà Lạt", "long-an/lap-xuong": "Lạp xưởng",
    "long-an/tuong-dai-vam-nhut-tao": "Trận Nhựt Tảo", "nghe-an/cot-co-cua-lo": "Cửa Lò",
    "nghe-an/me-xung": "Kẹo Cu Đơ", "nghe-an/san-khau-vi-giam": "Dân ca ví, giặm Nghệ Tĩnh",
    "ninh-thuan/de-nuong": "Thịt dê", "ninh-thuan/gom-cham": "Làng gốm Bàu Trúc",
    "ninh-thuan/lang-det": "Làng Chăm Mỹ Nghiệp", "ninh-thuan/nho-tim": "Nho",
    "ninh-thuan/ruong-muoi-ca-na": "Cà Ná", "ninh-thuan/ruou-vang": "Rượu vang",
    "ninh-thuan/tho-cam": "Làng Chăm Mỹ Nghiệp", "phu-yen/da-luc-giac": "Gành Đá Đĩa",
    "quang-binh/ben-thuyen-phong-nha": "Sông Son", "quang-binh/cau-nhat-le": "Cầu Nhật Lệ",
    "quang-binh/cong-dong-hoi": "Quảng Bình quan", "quang-binh/rung-ke-bang": "Vườn quốc gia Phong Nha – Kẻ Bàng",
    "quang-nam/com-ga": "Cơm gà", "quang-nam/lo-cao-lau": "Cao lầu",
    "quang-nam/nha-co-hoi-an": "Phố cổ Hội An", "quang-nam/xe-banh-mi": "Bánh mì Phượng",
    "quang-ngai/ben-tau-ra-dao": "Lý Sơn", "quang-ngai/bo-que": "Quế",
    "quang-ngai/chua-hang": "Chùa Hang (Quảng Ngãi)", "quang-ngai/mo-chum-sa-huynh": "Văn hóa Sa Huỳnh",
    "quang-ngai/quan-don": "Don (món ăn)", "quang-ngai/ruong-toi": "Tỏi Lý Sơn",
    "quang-ngai/vach-da-nui-lua": "Lý Sơn", "quang-ngai/vuon-que": "Quế",
    "quang-tri/cot-co-hien-luong": "Cầu Hiền Lương", "quang-tri/dao-con-co": "Cồn Cỏ",
    "quang-tri/dia-dao": "Địa đạo Vịnh Mốc", "quang-tri/doi-ca-phe": "Khe Sanh",
    "soc-trang/hanh-tim": "Allium ascalonicum", "soc-trang/kho-hanh-tim": "Allium ascalonicum",
    "soc-trang/lo-banh-pia": "Bánh pía", "soc-trang/phat-nam-som-rong": "Chùa Som Rong",
    "tay-ninh/banh-trang-cuon": "Bánh tráng phơi sương", "tay-ninh/bieu-tuong-moc-bai": "Cửa khẩu Mộc Bài",
    "tay-ninh/can-cu-tw-cuc": "Khu di tích Căn cứ Trung ương Cục miền Nam", "tay-ninh/chua-ba": "Núi Bà Đen",
    "tay-ninh/cong-toa-thanh": "Tòa Thánh Tây Ninh", "tay-ninh/ga-cap-treo": "Núi Bà Đen",
    "tay-ninh/lo-banh-trang": "Bánh tráng phơi sương", "tay-ninh/mang-cau": "Chi Na",
    "tay-ninh/toa-thanh": "Tòa Thánh Tây Ninh", "tay-ninh/tuong-phat-ba": "Núi Bà Đen",
    "thanh-hoa/lo-banh-gai": "Bánh gai", "thanh-hoa/lo-nem": "Nem chua",
    "thanh-hoa/xuong-coi": "Chiếu cói", "tien-giang/banh-gia": "Bánh giá",
    "tien-giang/nha-tho-my-tho": "Nhà thờ chính tòa Mỹ Tho", "tien-giang/sau-rieng": "Sầu riêng",
    "tien-giang/so-ri": "Hồng ngọc mai", "tien-giang/trai-ran": "Trại rắn Đồng Tâm",
    "tien-giang/tuong-dai-rach-gam": "Trận Rạch Gầm – Xoài Mút", "tien-giang/vuon-sau-rieng": "Sầu riêng",
    "tien-giang/vuon-vu-sua": "Vú sữa Lò Rèn Vĩnh Kim", "tp-hcm/bitexco": "Bitexco Financial Tower",
    "tp-hcm/buu-dien": "Bưu điện Sài Gòn", "tp-hcm/com-tam": "Cơm tấm",
    "tp-hcm/hoi-quan-thien-hau": "Hội quán Tuệ Thành", "tp-hcm/nha-tho-duc-ba": "Nhà thờ chính tòa Đức Bà Sài Gòn",
    "tp-hcm/ubnd-tp": "Trụ sở Ủy ban nhân dân Thành phố Hồ Chí Minh", "tp-hcm/vinh-nghiem": "Chùa Vĩnh Nghiêm (Thành phố Hồ Chí Minh)",
    "tp-hcm/xe-banh-mi": "Bánh mì Việt Nam", "tp-hcm/xe-nuoc-mia": "Nước mía",
    "tra-vinh/chua-hang": "Chùa Hang (Trà Vinh)", "tra-vinh/den-tho-bac-tv": "Đền thờ Chủ tịch Hồ Chí Minh (Trà Vinh)",
    "tra-vinh/vuon-dua-sap": "Dừa sáp", "vinh-long/cam-sanh": "Cam sành",
    "vinh-long/homestay-cu-lao": "Cù lao An Bình", "vinh-long/khoai-lang": "Khoai lang",
    "vinh-long/nha-tho-vinh-long": "Nhà thờ chính tòa Vĩnh Long", "vinh-long/vuon-buoi": "Bưởi Năm Roi",
    "bac-giang/cong-xuong-giang": "Thành Xương Giang",
    # Dot 4-5 (19/11/2026): dia danh that moi, agent soat cau mo dau bai; bai quan the khi khong co bai rieng
    "bac-giang/chua-bo-da": "Chùa Bổ Đà", "bac-giang/dam-ha-bac": "Nhà máy Phân đạm Hà Bắc",
    "bac-kan/dao-ba-goa": "Hồ Ba Bể", "bac-kan/deo-giang": "Đèo Giàng",
    "bac-lieu/quan-am-phat-dai": "Quan Âm Phật Đài (Bạc Liêu)", "bac-lieu/tuong-dong-noc-nang": "Đồng Nọc Nạng",
    "bac-ninh/cong-thanh": "Thành cổ Bắc Ninh", "bac-ninh/dinh-bang": "Đình Bảng",
    "binh-duong/thap-doi": "Trung tâm hành chính Thành phố Hồ Chí Minh (cơ sở 2)", "binh-phuoc/thuy-dien-thac-mo": "Thủy điện Thác Mơ",
    "binh-phuoc/tuong-dai-tau-o": "Địa điểm chiến thắng chốt chặn Tàu Ô", "binh-thuan/dinh-van-thuy-tu": "Vạn Thủy Tú",
    "ca-mau/cot-moc-gps": "Mốc tọa độ GPS 0001, Việt Nam", "cao-bang/nui-mat-than": "Núi Thủng",
    "cao-bang/pac-bo": "Suối Lê Nin", "da-nang/bao-tang-cham": "Bảo tàng Điêu khắc Chăm Đà Nẵng",
    "da-nang/lang-phap-ba-na": "Bà Nà", "dak-lak/mo-vua-voi": "Mộ vua voi",
    "dak-lak/nha-tho-bmt": "Nhà thờ chính tòa Ban Mê Thuột", "dak-lak/thac-dray-nur": "Thác Đray Nur",
    "dak-lak/thap-yang-prong": "Tháp Yang Prong", "dak-nong/nha-nguc-dak-mil": "Nhà ngục Đăk Mil",
    "dak-nong/thac-dak-glun": "Thác Đắk G'Lun", "dien-bien/bao-tang-dbp": "Khu di tích chiến trường Điện Biên Phủ",
    "dien-bien/cau-muong-thanh": "Khu di tích chiến trường Điện Biên Phủ", "dien-bien/doi-a1": "Trận đồi A1",
    "dien-bien/ham-de-castries": "Khu di tích chiến trường Điện Biên Phủ", "dien-bien/muong-phang": "Khu di tích chiến trường Điện Biên Phủ",
    "dong-nai/san-bay-long-thanh": "Sân bay quốc tế Long Thành", "dong-nai/thanh-bien-hoa": "Thành cổ Biên Hòa",
    "gia-lai/bien-ho": "Hồ T'Nưng", "gia-lai/minh-thanh": "Chùa Minh Thành (Pleiku)",
    "gia-lai/nui-lua-chu-dang-ya": "Núi Chư Đang Ya", "gia-lai/tay-son-thuong-dao": "Quần thể di tích Tây Sơn Thượng đạo",
    "ha-giang/cho-dong-van": "Phố cổ Đồng Văn", "ha-giang/nui-doi-quan-ba": "Núi Đôi Quản Bạ",
    "ha-nam/chua-doi-son": "Chùa Long Đọi Sơn", "ha-nam/dien-tam-the": "Khu du lịch Tam Chúc",
    "ha-nam/kem-trong-song-day": "Kẽm Trống", "ha-tinh/cap-treo-huong-tich": "Chùa Hương Tích",
    "ha-tinh/den-ba-hai": "Đền Bà Hải", "ha-tinh/hoanh-son-quan": "Đèo Ngang",
    "ha-tinh/nguyen-du": "Khu lưu niệm Đại thi hào Nguyễn Du", "hai-duong/dao-co-an-duong": "Đảo Cò Chi Lăng Nam",
    "hai-duong/rung-thong": "Khu di tích Côn Sơn – Kiếp Bạc", "hai-phong/du-hang": "Chùa Phúc Lâm (Hải Phòng)",
    "hau-giang/bo-ke-xa-no": "Kênh Xáng Xà No", "hau-giang/tam-vu": "Khu di tích Chiến thắng Tầm Vu",
    "hoa-binh/deo-thung-khe-that": "Đèo Thung Khe", "hoa-binh/suoi-khoang-kim-boi": "Suối nước nóng Kim Bôi",
    "hue/dien-thai-hoa": "Điện Thái Hòa (Hoàng thành Huế)", "hue/ngo-mon": "Ngọ Môn (Hoàng thành Huế)",
    "khanh-hoa/chua-long-son": "Chùa Long Sơn (Nha Trang)", "khanh-hoa/cong-thanh-dien-khanh": "Thành cổ Diên Khánh",
    "khanh-hoa/tru-cap-treo-hon-tre": "Cáp treo Vinpearl Land", "kien-giang/cong-tam-quan-rach-gia": "Cổng Tam quan (Rạch Giá)",
    "kien-giang/dinh-nguyen-trung-truc": "Đình thần Nguyễn Trung Trực (Rạch Giá)", "kien-giang/trai-giam-phu-quoc": "Nhà tù Phú Quốc",
    "kon-tum/rung-thong-mang-den": "Cao nguyên Măng Đen", "kon-tum/tuong-duc-me-mang-den": "Đức Mẹ Măng Đen",
    "lai-chau/cong-troi-o-quy-ho": "Đèo Ô Quý Hồ", "lam-dong/dinh-toan-quyen": "Dinh II",
    "lang-son/thanh-nha-mac": "Thành nhà Mạc (Lạng Sơn)", "lao-cai/ga-cap-treo-fansipan": "Cáp treo Fansipan",
    "lao-cai/thac-bac-sapa": "Thác Bạc (Sa Pa)", "long-an/lang-sen": "Khu bảo tồn đất ngập nước Láng Sen",
    "long-an/nha-tram-cot": "Nhà trăm cột", "long-an/phao-dai-rach-cat": "Đồn Rạch Cát",
    "nam-dinh/cau-ngoi-hai-anh": "Cầu ngói chợ Lương", "nam-dinh/den-tran": "Đền Trần (Nam Định)",
    "nghe-an/den-ong-hoang-muoi": "Đền Ông Hoàng Mười", "ninh-binh/trang-an": "Quần thể danh thắng Tràng An",
    "ninh-thuan/hai-dang-mui-dinh": "Mũi Dinh", "phu-tho/cong-den-hung": "Đền Hùng",
    "phu-yen/cau-da-rang-cu": "Cầu đường bộ Đà Rằng (nội ô Tuy Hòa)", "phu-yen/hai-dang-dai-lanh": "Mũi Điện",
    "quang-nam/cong-vien-dat-nung": "Làng Thanh Hà", "quang-nam/thap-bang-an": "Tháp Bằng An",
    "quang-nam/tuong-dai-me-thu": "Tượng đài Bà mẹ Việt Nam anh hùng", "quang-ngai/cong-to-vo": "Cổng Tò Vò (Lý Sơn)",
    "quang-ninh/chua-dong-yen-tu": "Chùa Đồng", "quang-tri/la-vang": "Vương cung thánh đường Đức Mẹ La Vang",
    "soc-trang/bao-tang-khmer": "Bảo tàng Khmer Sóc Trăng", "tay-ninh/tuong-dai-tua-hai": "Di tích chiến thắng Tua Hai",
    "thai-binh/den-tran": "Đền Trần (Long Hưng)", "thai-nguyen/bao-tang-dan-toc": "Bảo tàng Văn hóa các Dân tộc Việt Nam",
    "thai-nguyen/hang-phuong-hoang": "Hang Phượng Hoàng - suối Mỏ Gà", "thai-nguyen/thac-mua-roi": "Thác Nậm Rứt",
    "thanh-hoa/hon-trong-mai": "Hòn Trống Mái (Sầm Sơn)", "thanh-hoa/lang-co-dong-son": "Đông Sơn (làng cổ)",
    "thanh-hoa/loc-dau-nghi-son": "Nhà máy lọc dầu Nghi Sơn", "thanh-hoa/pu-luong": "Khu bảo tồn thiên nhiên Pù Luông",
    "tien-giang/lang-hoang-gia": "Lăng Hoàng gia", "tien-giang/nha-doc-phu-hai": "Dinh Đốc phủ Hải",
    "tra-vinh/bao-tang-khmer": "Bảo tàng văn hóa dân tộc Khmer tỉnh Vĩnh Long", "tuyen-quang/cay-da-tan-trao": "Chiến khu Tân Trào",
    "tuyen-quang/dinh-tan-trao": "Chiến khu Tân Trào", "vinh-long/cua-huu-thanh-long-ho": "Thành Vĩnh Long",
    "vinh-phuc/chua-thuong": "Khu di tích và danh thắng Tây Thiên",
    "yen-bai/che-co-thu-suoi-giang": "Chè tuyết Suối Giàng",
}
# "tỉnh/id" — tên khớp một bài nhưng sai nghĩa
SKIP = {
    # không phải công trình / món ăn (người dùng chỉ muốn kiến trúc + đồ ăn)
    "hai-phong/xich-lo", "hai-phong/thuyen-thung", "hai-phong/tau-container", "nam-dinh/thuyen-ca",
    "thai-binh/may-cay", "thai-binh/may-gat", "ninh-binh/cay-gao", "vinh-phuc/cap-treo",
    "bac-giang/coi-xay-thoc", "bac-kan/thuyen-doc-moc", "cao-bang/dan-tinh", "cao-bang/cay-gao",
    "ha-giang/ngua-tho", "hoa-binh/dieu-cay", "lao-cai/ngua-bac-ha", "quang-ninh/thuyen-thung", "son-la/nem-con",
    "son-la/con-nuoc", "yen-bai/con-nuoc", "son-la/bo-sua", "thai-nguyen/phoi-thep",
    # khớp tên nhưng sai nghĩa
    "ha-noi/mau-dich",
    "dien-bien/ga-den",      # gà đen H'Mông, không phải gà ác
    "quang-ninh/mo-than",    # "Mỏ than" chuyển sang bài Than mỏ (khoáng vật)
    # 38 tỉnh mới: xe / thuyền / thú / cây / đồ vật (chỉ kiến trúc + món ăn)
    "ba-ria-vung-tau/tau-canh-ngam", "binh-dinh/cau-tre", "binh-dinh/cay-gao",
    "binh-dinh/ga-choi", "binh-dinh/ngua-tay-son", "binh-phuoc/ga-rung",
    "binh-thuan/rua-bien", "ca-mau/ca-thoi-loi", "ca-mau/chim-bien",
    "ca-mau/vo-lai", "ca-mau/xuong-ba-la", "da-nang/phao-cuu-sinh",
    "da-nang/xe-buyt-2-tang", "dak-lak/cay-ca-phe", "dak-lak/thuyen-doc-moc",
    "dak-lak/vong", "dak-nong/da-bazan", "dak-nong/dan-da",
    "dong-thap/seu-dau-do", "gia-lai/xe-cong-nong", "ha-tinh/nhung-huou",
    "hau-giang/ga-noi", "hue/den-long-hue", "hue/non-bai-tho",
    "hue/xich-lo", "khanh-hoa/cay-dua-nho", "khanh-hoa/du-thuyen",
    "khanh-hoa/ngoc-trai", "khanh-hoa/phao-boi", "khanh-hoa/san-ho",
    "kien-giang/cho-phu-quoc", "kien-giang/ngoc-trai", "kien-giang/sao-bien",
    "lam-dong/ca-tam", "lam-dong/cap-treo", "lam-dong/xe-ngua",
    "long-an/bong-sung", "nghe-an/ga-chuc", "nghe-an/non-la",
    "ninh-thuan/xuong-rong", "phu-yen/ca-ngu", "phu-yen/sao-bien",
    "quang-binh/bo-tot", "quang-binh/vooc", "quang-nam/thung-chai",
    "quang-ngai/xe-cong-nong", "quang-tri/hoa-sim", "quang-tri/non-qt",
    "tay-ninh/may-cay", "thanh-hoa/chieu-coi",
    # khớp tên nhưng sai nghĩa
    "binh-dinh/banh-it-la-gai",  # bánh ít lá gai ≠ bánh gai miền Bắc
    "binh-thuan/goi-ca-mai",  # ra bài loài cá, không phải món gỏi
    "da-nang/su-tu-da",  # ra Sư tử đá Trung Quốc
    "hue/ca-tru",  # ra Đàn tranh (nhạc cụ)
    "kien-giang/ruou-sim",  # ra Mật sim
    "kien-giang/tieu",  # ra bài Phú Quốc
    "nghe-an/rung-pu-mat",  # ra Rừng nguyên sinh chung chung
    "quang-ngai/ghe-do",  # ra Họ Cua bơi
}


def api(params):
    params = {**params, "format": "json", "formatversion": 2}
    req = urllib.request.Request(API + "?" + urllib.parse.urlencode(params), headers={"User-Agent": UA})
    for _ in range(5):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
            time.sleep(int(e.headers.get("Retry-After", "10")))
        except (urllib.error.URLError, ConnectionError, TimeoutError):
            time.sleep(5)  # mạng chập chờn (DNS, kết nối bị ngắt) → thử lại
    raise RuntimeError("Wikipedia không trả lời sau 5 lần thử")


def lookup(titles):
    """{tên gốc: tên bài thật} cho các tên có bài (không phải trang định hướng)."""
    out = {}
    for i in range(0, len(titles), 40):
        chunk = titles[i:i + 40]
        d = api({"action": "query", "titles": "|".join(chunk), "redirects": 1, "prop": "pageprops",
                 "ppprop": "disambiguation"})["query"]
        alias = {}
        for k in ("normalized", "redirects"):
            for x in d.get(k, []):
                alias[x["from"]] = x["to"]
        good = {p["title"] for p in d.get("pages", []) if not p.get("missing") and not p.get("invalid")
                and "disambiguation" not in p.get("pageprops", {})}
        for t in chunk:
            r = t
            while r in alias:
                r = alias[r]
            if r in good:
                out[t] = r
        time.sleep(1)
    return out


def search(q):
    d = api({"action": "query", "list": "search", "srsearch": q, "srlimit": 1})
    hits = d["query"]["search"]
    time.sleep(0.5)
    return hits[0]["title"] if hits else None


def main():
    items = []  # (key, tên)
    for spec_p in sorted((HERE / "provinces").glob("*/spec.json")):
        spec = json.loads(spec_p.read_text(encoding="utf-8"))
        items += [(f"{spec['id']}/{b['id']}", b["name"]) for b in spec["buildings"]]
    found = lookup(sorted({n for _, n in items} | set(TITLE.values())))
    wiki, review = {}, []
    for key, name in items:
        if key in SKIP:
            review.append(f"x  {key:34} {name}")
            continue
        t = found.get(TITLE[key]) if key in TITLE else found.get(name)
        if t:
            wiki[key] = t
            review.append(f"=  {key:34} {name}  →  {t}")
        else:
            s = search(name) if "--search" in sys.argv else None
            review.append(f"?  {key:34} {name}" + (f"  (gợi ý: {s})" if s else ""))
    (HERE / "wiki-review.txt").write_text("\n".join(review) + "\n", encoding="utf-8")
    body = json.dumps(wiki, ensure_ascii=False, indent=1, sort_keys=True)
    OUT.write_text("// SINH TỪ art-src/make_wiki.py — đừng sửa tay. \"tỉnh/công trình\": tên bài vi.wikipedia.org\n"
                   f"window.WIKI = {body};\n", encoding="utf-8")
    print(len(wiki), "/", len(items), "có link")


if __name__ == "__main__":
    main()
