"""Địa danh CÓ THẬT vùng Tây Bắc vẽ lại từ ảnh Wikimedia Commons (giấy phép tự do) — đã soát ảnh bằng mắt.

Làm "ảnh trước" như landmarks_db.py. Không tìm được ảnh: Thủy điện Sơn La (đổi thành đập chung không tên),
bản Lác Mai Châu (đổi thành nhà sàn homestay chung).
"""

LANDMARKS = {
    "lai-chau": [
        ("tuong-dai-lc", "File:Lai Châu Town Square Monument (2014).jpg",
         "the Lai Chau town square monument: a tall pointed grey-white tower with carved relief panels rising from a wide stone base"),
    ],
    "dien-bien": [
        ("ham-de-castries", "File:Bunker of Colonel de Castries - Dien Bien Phu - Vietnam - 02 (48168824237).jpg",
         "the De Castries command bunker: a low long bunker roofed with curved rusty corrugated steel sheets and walls of beige sandbags"),
        ("cau-muong-thanh", "File:Muong Thanh Bridge with 1954 Battle Monument - Dien Bien Phu - Vietnam (48159214017).jpg",
         "the Muong Thanh bridge: an old low steel truss footbridge with grey railings (draw only the bridge)"),
        ("bao-tang-dbp", "File:The Museum of Dien Bien Phu Victory (front, 2022).jpg",
         "the Dien Bien Phu Victory Museum: a wide round drum-shaped building whose walls are a grey criss-cross diamond lattice like a camouflage net"),
        ("tuong-dai-dbp", "File:The Victory Monument of Dien Bien Phu (front).jpg",
         "the Dien Bien Phu Victory Monument: a huge dark bronze statue of three soldiers holding up a flag, on a stone pedestal"),
    ],
    "son-la": [
        ("doi-che-moc-chau", "File:Moc-chau-tea-doi-2094890 960 720.jpg",
         "a Moc Chau tea hill: a rounded hill with neat curving rows of tea bushes and one bare tree"),
        ("nha-tu-son-la", "File:Nhatusonla.jpg",
         "the Son La prison ruins: crumbling old brick walls and a white colonial building with a dark tile roof behind"),
        ("cau-pa-uon", "File:Cầu Pá Uôn, Sơn La Province.jpg",
         "the Pa Uon bridge: a long white concrete bridge on very tall slim piers over a lake"),
    ],
    "hoa-binh": [
        ("nha-may-thuy-dien", "File:Hoa Binh Dam Power Plant.JPG",
         "the Hoa Binh hydropower plant building: a wide cream building with a long flat roof and rows of windows (turn the big lettering into a blank band)"),
        ("tuong-bac-ho", "File:Hoa Binh Dam - Ho Chi Minh statue.jpg",
         "the Ho Chi Minh statue on the Hoa Binh dam: a tall dark statue of a standing man on a tall square stone pedestal"),
        ("thac-bo", "File:DongThacBo.jpg",
         "Thac Bo cave temple: a small multi-tier pagoda tower built against a steep grey limestone cliff above turquoise water"),
    ],
}
