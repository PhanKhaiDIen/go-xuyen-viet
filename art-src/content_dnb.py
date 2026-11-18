"""Nội dung vùng Đông Nam Bộ (6 tỉnh) cho make_prompts.py.

Người dùng 17/11/2026: "muốn có sự khác biệt giữa các tỉnh, hãy tìm 25 địa danh cho các tỉnh rồi vẽ" + áp quy tắc
"nhìn là biết tỉnh nào": càng nhiều địa danh THẬT (có ảnh, landmarks_dnb.py, trường thứ 6 "real") càng tốt; chỗ còn lại
là nghề, món ăn, đời sống riêng của tỉnh, không mang tên công trình cụ thể. Vẽ theo art_bible.py.
Quy tắc như content_btb.py: tối đa 4 công trình tâm linh / tỉnh; món chung của vùng chỉ MỘT tỉnh. Mỗi tỉnh một palette.

Mỗi tỉnh: back = 13 hàng sau (TRÁI → PHẢI, index 6 = biểu tượng xây CUỐI ở giữa), front = 12 hàng trước (thấp ≤ 24),
backdrop = 9 cảnh xa. Mục: (id, tên, cao, rộng, mô tả[, "real"]). Cảnh xa: (id, cao, rộng, mô tả).
"""

R = "real"
FREE = "a free-standing object with NO background and NO rectangular frame"

PROVINCES = [
    {
        "id": "tp-hcm", "en": "HO CHI MINH CITY (Saigon: French colonial landmarks, Ben Thanh market, glass skyscrapers, Saigon river, Cholon Chinatown, motorbikes and street food)",
        "palette": "sunny Saigon: cream-yellow and white French colonial facades, terracotta red tiles, modern blue-grey glass, tropical green trees, with bright pink and orange street accents",
        "ground": {"type": "pavement", "plaza": "#d9cdb4", "brick": "#b85a3c", "road": "#4a4d52"},
        "back": [
            ("landmark-81", "Landmark 81", 46, 18, "the Landmark 81 skyscraper", R),
            ("nha-tho-tan-dinh", "Nhà thờ Tân Định", 40, 24, "the pink Tan Dinh church", R),
            ("dinh-doc-lap", "Dinh Độc Lập", 24, 32, "the Independence Palace", R),
            ("nha-tho-duc-ba", "Nhà thờ Đức Bà", 44, 28, "the Notre-Dame Cathedral of Saigon", R),
            ("buu-dien", "Bưu điện Thành phố", 26, 32, "the Saigon Central Post Office", R),
            ("ubnd-tp", "Trụ sở UBND Thành phố", 30, 30, "the Ho Chi Minh City Hall", R),
            ("cho-ben-thanh", "Chợ Bến Thành", 30, 32, "Ben Thanh market", R),
            ("nha-hat-tp", "Nhà hát Thành phố", 28, 30, "the Saigon Opera House", R),
            ("bitexco", "Tháp Bitexco", 46, 18, "the Bitexco Financial Tower", R),
            ("ben-nha-rong", "Bến Nhà Rồng", 26, 30, "the Nha Rong wharf building", R),
            ("vinh-nghiem", "Chùa Vĩnh Nghiêm", 40, 20, "the seven-storey tower of Vinh Nghiem pagoda", R),
            ("hoi-quan-thien-hau", "Hội quán Thiên Hậu", 22, 30, "the Thien Hau temple in Cholon", R),
            ("chung-cu-cu", "Chung cư cũ", 34, 24, "an old five-storey Saigon apartment block with laundry hanging on every balcony, potted plants, air-conditioner boxes and a narrow stair tower"),
        ],
        "front": [
            ("cho-binh-tay", "Chợ Bình Tây", 22, 32, "Binh Tay market in Cholon", R),
            ("com-tam", "Quán cơm tấm", 14, 22, "a street stall of broken-rice plates with a grilled pork chop, a fried egg and pickles, next to a small charcoal grill"),
            ("xe-banh-mi", "Xe bánh mì", 16, 18, "a glass-cased street cart full of crusty baguettes, pate and cold cuts, with a red umbrella"),
            ("ca-phe-vot", "Cà phê vợt", 14, 20, "a sidewalk coffee corner: a cloth coffee sock filter hanging over a tall enamel pot, low plastic stools and iced glasses"),
            ("hu-tieu-go", "Hủ tiếu gõ", 16, 20, "a small mobile noodle-soup cart with a steaming pot, glass shelves and bowls"),
            ("xe-may-sg", "Dòng xe máy", 14, 24, "a motorbike carrying a whole family with helmets, and a second motorbike stacked with goods, facing right"),
            ("metro-sg", "Tàu metro số 1", 16, 32, "a short modern white metro train with a blue stripe on an elevated concrete track, facing right"),
            ("banh-trang-tron", "Bánh tráng trộn", 12, 18, "a street snack seller's tray with bags of mixed rice-paper salad, quail eggs and dried shrimp"),
            ("hem-sai-gon", "Hẻm Sài Gòn", 24, 22, "the mouth of a narrow Saigon alley: a thin tube house with a rolling shutter, a tangle of power cables overhead and a little shrine on the wall"),
            ("hoa-tet", "Đường hoa Nguyễn Huệ", 14, 26, "a long flower-street display of yellow apricot blossoms and marigold pots"),
            ("xe-nuoc-mia", "Xe nước mía", 16, 18, "a sugarcane juice cart with a pressing machine, cane stalks and plastic cups"),
            ("ghe-hang-kenh", "Ghe trên kênh", 10, 26, "a small cargo boat on a city canal, facing right"),
        ],
        "backdrop": [
            ("skyline-q1", 30, 46, "a far skyline of many modern glass towers"),
            ("song-sai-gon", 12, 46, "the wide Saigon river with a small ferry"),
            ("cau-phu-my", 22, 46, "a far cable-stayed bridge with two tall pylons"),
            ("thu-thiem", 26, 44, "far new high-rise towers across the river"),
            ("cang-sg", 22, 44, "far port cranes and a container ship"),
            ("can-gio", 14, 46, "a far mangrove forest coast"),
            ("cau-ba-son", 18, 46, "a far modern single-pylon bridge"),
            ("chung-cu-xa", 22, 40, "far apartment blocks"),
            ("may-sg", 12, 46, "white tropical clouds"),
        ],
    },
]

# 5 tỉnh còn lại: mỗi tỉnh một file art-src/noidung/<id>.py (PROVINCE + LANDMARKS + NOTES) do agent tìm ảnh soạn
# 17/11/2026, Claude soát lại (bỏ địa danh không xác nhận được, đổi món trùng trong vùng).
import runpy as _rp  # noqa: E402
from pathlib import Path as _P  # noqa: E402

DNB_FILES = ["binh-phuoc", "tay-ninh", "binh-duong", "dong-nai", "ba-ria-vung-tau"]
PROVINCES += [_rp.run_path(str(_P(__file__).parent / "noidung" / f"{_i}.py"))["PROVINCE"]
              for _i in DNB_FILES if (_P(__file__).parent / "noidung" / f"{_i}.py").exists()]
