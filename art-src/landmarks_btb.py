"""Địa danh CÓ THẬT vùng Bắc Trung Bộ vẽ lại từ ảnh Wikimedia Commons (giấy phép tự do) — đã soát ảnh bằng mắt.

Làm "ảnh trước" như landmarks_db.py. Không có ảnh dùng được: Làng Sen (chỉ có cổng khu di tích Kim Liên),
Đền Cuông, Khu lưu niệm Nguyễn Du, Chùa Hương Tích (ảnh mù sương), Nhà thờ La Vang, Địa đạo Vịnh Mốc (chỉ ảnh trong hầm).
"""

LANDMARKS = {
    "thanh-hoa": [
        ("thanh-nha-ho", "File:Tay Do castle North gate.JPG",
         "the Ho dynasty citadel gate: a massive wall of huge grey-green stone blocks with one tall round arch opening, grass on top"),
        ("ham-rong", "File:Ham Rong Bridge.jpg",
         "Ham Rong bridge: a green-grey steel truss bridge with diagonal girders (draw only the bridge, no people)"),
    ],
    "nghe-an": [
        ("kim-lien", "File:Kim Lien Monuments Park.JPG",
         "the Kim Lien memorial site: low traditional buildings with red tile roofs under a huge spreading old tree"),
    ],
    "ha-tinh": [
        ("thien-cam", "File:Thiencam4.jpg",
         "Thien Cam: a green mountain rising beside a curved golden sand beach with blue sea, as one compact free-standing scene, no sky"),
    ],
    "quang-binh": [
        ("tam-toa", "File:Tam Toa Church, Dong Hoi.jpg",
         "the ruined Tam Toa church bell tower: a tall weathered dark brick tower with a pointed arch door, broken top edges, no roof"),
        ("cong-dong-hoi", "File:Dong Hoi Citadel Gate.JPG",
         "the Dong Hoi citadel gate: an old brick wall with an arched gate and a small two-tier watch pavilion with a curved roof on top"),
        ("phong-nha", "File:Phong Nha cave entrance.jpg",
         "the Phong Nha cave mouth: a big dark cave opening in a grey limestone cliff with a small wooden boat on green water in front, as a free-standing rock"),
    ],
    "quang-tri": [
        ("thanh-co-qt", "File:Thành cổ Quảng Trị 4.jpg",
         "the Quang Tri citadel gate: a dark old brick gate with one arch and a small square tower with a roof on top"),
        ("hien-luong", "File:Cầu Hiền Lương (nhìn từ bờ Nam).JPG",
         "Hien Luong bridge: a long low steel bridge with plank deck and railings, painted half blue half yellow (draw only the bridge)"),
    ],
    "hue": [
        ("ngo-mon", "File:Meridian Gate, Hue (I).jpg",
         "the Ngo Mon (Meridian Gate) of Hue: a long massive stone base with three arch doors, topped by the Five Phoenix pavilion with two tiers of yellow and green tiled roofs"),
        ("thien-mu", "File:Phước Duyên Tower, Thiên Mụ Pagoda, Huế.jpg",
         "Phuoc Duyen tower of Thien Mu pagoda: a slim seven-storey octagonal brick tower, each storey slightly smaller, with a small spire"),
        ("truong-tien", "File:2024-07 Cầu Trường Tiền - Truong Tien Bridge - Huế - img 06.jpg",
         "Truong Tien bridge: a silver steel bridge made of several curved arched truss spans in a row"),
        ("khai-dinh", "File:Huế (2024) - Mausoleum of Emperor Khải Định - exterior - img 01.jpg",
         "Khai Dinh tomb: a dark grey weathered concrete pavilion in ornate European-Asian style with columns and a carved roof, on top of stairs"),
    ],
}
