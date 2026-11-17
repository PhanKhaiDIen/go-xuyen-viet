"""Địa danh CÓ THẬT vùng Tây Nguyên vẽ lại từ ảnh Wikimedia Commons (giấy phép tự do) — đã soát ảnh bằng mắt.

Làm "ảnh trước" như landmarks_btb.py. Không có ảnh dùng được (để thành mục không mang tên): núi lửa Chư Đăng Ya
(tìm ra ảnh sai hẳn), nhà mồ Gia Rai, quảng trường Đại Đoàn Kết Pleiku, Biển Hồ (chỉ ảnh mặt hồ), Bảo tàng Thế giới
Cà phê, cầu treo Kon Klor, thác Gia Long (ảnh mờ), hồ Tà Đùng (ra ảnh Tà Năng, Lâm Đồng), nhà máy alumin Nhân Cơ.
Nhà dài Ê Đê: ảnh nhà dài thật dựng lại ở Bảo tàng Dân tộc học (Hà Nội) — mang tên chung, không tên buôn cụ thể.
"""

LANDMARKS = {
    "kon-tum": [
        ("nha-tho-go", "File:Kontum wooden catholic church.jpg",
         "the Kon Tum wooden church: a long dark-brown wooden church with steep dark roofs, a front facade with a round rose window and arched doors, and one tall pointed spire tower over the entrance"),
        ("nha-rong", "File:Nhà rông Kon Klor Kon Tum.png",
         "the Kon Klor rong house: a huge, very tall and steep axe-blade shaped thatched roof on a wooden house raised on stilts"),
        ("nguc-kon-tum", "File:KonTumPrison.jpg",
         "the Kon Tum prison memorial: two cream halls with tall pointed brown roofs and columns, and a grey stone statue in front"),
    ],
    "gia-lai": [
        ("minh-thanh", "File:Minh Thanh Temple in Pleiku.jpg",
         "the Minh Thanh pagoda tower in Pleiku: a slim tall red many-storey tower with dark curved roofs on every storey and a spire"),
    ],
    "dak-lak": [
        ("khai-doan", "File:Khai doan pagoda.jpg",
         "Khai Doan pagoda: a two-storey wooden hall with a tall sloping Central Highlands roof, a red staircase in front"),
        ("tuong-dai-bmt", "File:Buôn Ma Thuột city square.jpg",
         "the Buon Ma Thuot victory monument: a tall slim white column topped by a dark bronze statue of a soldier raising a flag, with two white curved arches sweeping around its base"),
        ("nha-dai-ede", "File:Dan toc hoc 19.jpg",
         "an Ede longhouse: a very long low wooden house on stilts with a big thatched roof, a notched log ladder at the front"),
        ("nha-day", "File:Buôn Ma Thuột - buildings at Exile House former prison Apr 2024 06.jpg",
         "the Buon Ma Thuot exile prison memorial gate: a small yellow colonial gate house with columns and an ornate curved gable on top"),
    ],
    "dak-nong": [
        ("dray-sap", "File:Draysap01.JPG",
         "the Dray Sap waterfall: a wide curtain of many white water streams falling over a long dark basalt rock ledge, with a small strip of foamy water at its foot; draw it as a free-standing object with NO background, NO sky, NO trees and NO rectangular frame"),
    ],
    "lam-dong": [
        ("ga-da-lat", "File:Da Lat train station 02.JPG",
         "Da Lat railway station: a long cream and orange-brown building with three tall pointed triangular gables in the middle"),
        ("nha-tho-con-ga", "File:Cathedral of Da Lat (2).jpg",
         "the Da Lat Rooster cathedral: a pinkish-orange church with one very tall slim pointed bell tower topped by a rooster"),
        ("dinh-bao-dai", "File:Bao Dai's Summer Palace 08.jpg",
         "Bao Dai summer palace: a pale yellow two-storey art-deco villa with flat roofs, a rounded tower block in the middle and a wide semicircular flat canopy porch on thin columns over the entrance"),
        ("linh-phuoc", "File:Da Lat - Linh Phuoc Temple 01.jpg",
         "the Linh Phuoc pagoda tower: a tall multi-storey bell tower covered in colorful ceramic mosaic with many curved roofs"),
        ("domaine-marie", "File:Nha tho Domaine de Marie - Huy Phuong 1.jpg",
         "the Domaine de Marie church: a pink church with very steep brown tiled roofs, a tall triangular front gable with a round rose window and a small pointed spire, and outside staircases on both sides of the front"),
        ("su-pham", "File:Pedagogical College of Da Lat 2025.jpg",
         "the Da Lat pedagogical college: a long curved red-brick building with many arched windows and a tall pointed tower"),
        ("hang-nga", "File:HangNgaCrazyHouse2.jpg",
         "the Hang Nga crazy house: a fantasy building shaped like a giant twisted tree trunk with odd windows"),
        ("truc-lam", "File:Zen Monastery Truc Lam Da Lat.JPG",
         "the Truc Lam zen monastery hall: a temple hall with golden-yellow two-tier curved roofs with upturned corners, brown wooden columns, standing on a low terrace"),
    ],
}
