"""Địa danh CÓ THẬT của vùng ĐBSH sẽ được vẽ lại từ ảnh mẫu (Wikimedia Commons, giấy phép tự do).

Người dùng 16/11/2026: "không muốn bịa ra hình, phải thật sát với thực tế". Mỗi mục: (id công trình trong spec.json,
từ khoá tìm trên Commons, mô tả ngắn để Codex biết đang vẽ gì). Có thể ghi "File:..." để chọn đích danh một ảnh.
Mỗi tỉnh chia thành các tấm 7 địa danh (Codex nhận tối đa 8 ảnh: 1 ảnh style + 7 ảnh thật).
"""

LANDMARKS = {
    "ha-noi": [
        ("thap-rua", "Thap Rua Hoan Kiem Lake tortoise tower", "Turtle Tower in Hoan Kiem Lake"),
        ("the-huc", "The Huc bridge Ngoc Son temple", "red The Huc bridge and Ngoc Son temple gate"),
        ("khue-van-cac", "Khue Van Cac Temple of Literature Hanoi", "Khue Van Cac pavilion, Temple of Literature"),
        ("mot-cot", "One Pillar Pagoda Hanoi", "One Pillar Pagoda"),
        ("nha-hat-lon", "Hanoi Opera House facade", "Hanoi Opera House"),
        ("nha-tho-lon", "St. Joseph's Cathedral Hanoi", "St. Joseph's Cathedral (Nha tho Lon)"),
        ("cot-co", "Flag Tower of Hanoi", "Hanoi Flag Tower"),
        ("doan-mon", "Doan Mon Thang Long Imperial Citadel", "Doan Mon gate of Thang Long citadel"),
        ("ga-ha-noi", "Hanoi railway station facade", "Hanoi railway station"),
        ("keangnam", "Keangnam Hanoi Landmark Tower", "Keangnam Landmark 72 tower"),
        ("tran-quoc", "Tran Quoc Pagoda stupa", "Tran Quoc pagoda stupa"),
        ("buu-dien", "Hanoi Post Office Dinh Tien Hoang", "Hanoi Post Office: the LARGE modern grey-white building with a square clock tower in the BACKGROUND of the photo; do NOT draw the small Turtle Tower in the lake in front"),
        ("mua-roi", "Thang Long Water Puppet Theatre", "Thang Long water puppet theatre"),
    ],
    "vinh-phuc": [
        ("binh-son", "Binh Son tower Vinh Phuc", "Binh Son terracotta tower"),
        ("tay-thien", "Tay Thien Truc Lam Zen monastery", "Tay Thien Zen monastery"),
        ("thac-bac", "Thac Bac Tam Dao waterfall", "Silver waterfall of Tam Dao"),
        ("cap-treo", "Tay Thien cable car", "Tay Thien cable car"),
    ],
    "bac-ninh": [
        ("den-do", "Den Do temple Bac Ninh Ly dynasty", "Do temple of the Ly kings"),
        ("dinh-bang", "Dinh Bang communal house", "Dinh Bang communal house"),
        ("hoa-phong", "Dau pagoda Hoa Phong tower", "Hoa Phong tower of Dau pagoda"),
        ("but-thap", "But Thap pagoda stone stupa", "But Thap pagoda"),
        ("cong-thanh", "Bac Ninh citadel gate", "Bac Ninh ancient citadel gate"),
    ],
    "hai-duong": [
        ("kiep-bac", "Kiep Bac temple", "Kiep Bac temple of Tran Hung Dao"),
        ("con-son", "Con Son pagoda Chi Linh", "Con Son pagoda"),
        ("pha-lai", "Pha Lai thermal power plant", "Pha Lai power plant"),
        ("ga", "Hai Duong railway station", "Hai Duong railway station"),
        ("cau-phu-luong", "Phu Luong bridge Hai Duong", "Phu Luong bridge"),
    ],
    "hai-phong": [
        ("nha-hat", "Hai Phong Opera House", "Hai Phong Opera House"),
        ("nha-tho", "Hai Phong cathedral", "Hai Phong cathedral"),
        ("le-chan", "Le Chan statue Hai Phong", "Le Chan statue"),
        ("cau-binh", "Binh bridge Hai Phong", "Binh bridge"),
        ("bao-dai", "Bao Dai villa Do Son", "Bao Dai villa at Do Son"),
        ("ga", "Hai Phong railway station", "Hai Phong railway station"),
    ],
    "hung-yen": [
        ("chua-chuong", "Chuong pagoda Hung Yen", "Chuong pagoda of Pho Hien"),
        ("van-mieu", "Xich Dang Temple of Literature", "Xich Dang Temple of Literature"),
    ],
    "ha-nam": [
    ],
    "thai-binh": [
        ("nha-tho", "Thai Binh cathedral", "Thai Binh cathedral"),
    ],
    "nam-dinh": [
        ("pho-minh", "Pho Minh tower Nam Dinh", "Pho Minh tower"),
        ("phu-nhai", "Phu Nhai cathedral", "Phu Nhai cathedral"),
        ("hai-ly", "Hai Ly ruined church Nam Dinh", "Hai Ly ruined church"),
        ("cot-co", "Nam Dinh flag tower", "Nam Dinh flag tower"),
        ("tuong-thd", "Tran Hung Dao statue Nam Dinh", "Tran Hung Dao statue"),
    ],
    "ninh-binh": [
        ("hang-mua", "Hang Mua viewpoint dragon Ninh Binh", "Mua cave peak"),
        ("phat-diem", "Phat Diem cathedral", "Phat Diem stone cathedral"),
        ("den-dinh", "Dinh Tien Hoang temple Hoa Lu", "King Dinh Tien Hoang temple"),
        ("bich-dong", "Bich Dong pagoda", "Bich Dong pagoda"),
        ("cong-hoa-lu", "Hoa Lu ancient capital gate", "Hoa Lu citadel gate"),
    ],
}

# ĐÃ THAY (swap_dbsh.py, người dùng: "Thay địa danh khác") — danh sách dưới chỉ để ghi lại.
# Soát ảnh 16/11/2026: KHÔNG có ảnh tự do đúng công trình trên Wikimedia Commons (kết quả tìm toàn ảnh sai:
# chùa Campuchia, ca sĩ, logo, văn bản...). Những công trình này giữ bản vẽ cũ (CHƯA kiểm chứng theo ảnh thật)
# cho tới khi có ảnh do người dùng cung cấp: bỏ ảnh vào art-src/provinces/<tỉnh>/ref/<id>.jpg rồi thêm lại vào LANDMARKS.
NO_PHOTO = {"vinh-phuc": ["nha-tho-da", "truyen-hinh"], "bac-ninh": ["nha-hat-quan-ho"], "hai-duong": ["chu-van-an", "nha-tho"], "hai-phong": ["bao-tang", "dinh-hang-kenh", "hai-dang"], "hung-yen": ["thien-hau", "den-mau", "cau-nom"], "ha-nam": ["tam-chuc", "tam-quan", "long-doi", "cau-hong-phu"], "thai-binh": ["gac-chuong-keo", "den-tran", "den-dong-bang", "cau-tan-de"], "nam-dinh": ["den-tran", "cho-rong"], "ninh-binh": ["bai-dinh-thap"]}
