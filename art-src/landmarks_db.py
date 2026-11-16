"""Địa danh CÓ THẬT vùng Đông Bắc vẽ lại từ ảnh Wikimedia Commons (giấy phép tự do) — đã soát ảnh bằng mắt.

Làm "ảnh trước": chỉ những địa danh tìm được ảnh đúng mới vào content_db.py dưới tên thật; còn lại dùng cảnh
đời thường / thiên nhiên không mang tên công trình. Mỗi mục: (id trong spec.json, "File:..." đã chọn, mô tả cho Codex).
Đã loại: "Sapa church" ra nhà thờ Soly (Ba Lan); "Youyi Guan" là cổng phía Trung Quốc của Hữu Nghị Quan.
"""

LANDMARKS = {
    "ha-giang": [
        ("lung-cu", "File:Lung Cu flag tower of Ha Giang in 2014 01.jpg",
         "Lung Cu flag tower: a slim octagonal grey stone tower with a big red flag on top"),
        ("vuong", "File:Dinh thự vua Mèo họ Vương - Vuong’s Palace, Đồng Văn.jpg",
         "the Vuong family palace of the Hmong king: two-storey wooden halls with dark yin-yang tile roofs on grey stone bases, seen from the front"),
        ("pho-co-dong-van", "File:Tt. Đồng Văn, Đồng Văn, Hà Giang, Vietnam - panoramio.jpg",
         "Dong Van old quarter: a row of old one-storey houses with rough stone and earth walls, dark tile roofs and wooden doors"),
    ],
    "cao-bang": [
        ("ban-gioc", "File:Ban Gioc - Detian Falls2.jpg",
         "Ban Gioc waterfall: wide multi-tier white waterfalls pouring over green mossy limestone ledges into a turquoise pool, as one compact scene"),
    ],
    "lao-cai": [
        ("hoang-a-tuong", "File:Hoang A Tuong Palace - Bac Ha - Lao Cai Province - Vietnam - 04 (48195125621).jpg",
         "Hoang A Tuong palace in Bac Ha: a cream-yellow two-storey French-Chinese mansion with rows of arched windows and verandas"),
        ("chop-fansipan", "File:Fansipan Summit Mark.jpg",
         "the Fansipan summit marker: a stainless steel triangular pyramid on a rock (no lettering)"),
    ],
    "bac-kan": [
        ("ba-be", "File:Ba Be Lake 5.jpg",
         "Ba Be lake: ONE single steep green limestone rock island standing alone in a small oval patch of emerald water, with two long blue-roofed wooden tourist boats at its foot. Draw it as a free-standing object cut out on magenta: NO background mountains, NO sky, NO rectangular frame or straight edges"),
    ],
    "lang-son": [
        ("cot-co-ls", "File:Cột cờ Lạng Sơn.jpg",
         "Lang Son flag tower on the top of a jagged grey limestone rock hill (Phai Ve), with the red flag"),
    ],
    "tuyen-quang": [
        ("dinh-tan-trao", "File:Đình Tân Trào.jpg",
         "Tan Trao communal house: a long low wooden hall with a huge thick brown THATCHED roof and open sides"),
        ("cay-da-tan-trao", "File:Cây Đa lịch sử Tân Trào.JPG",
         "the historic Tan Trao banyan tree: a huge old banyan with a wide grey trunk of hanging aerial roots"),
    ],
    "phu-tho": [
        ("den-thuong", "File:Thuong temple.JPG",
         "the gate of Den Thuong (upper Hung Kings temple): grey stone gate with a curved roof, carved dragons on the ridge and guardian statues"),
    ],
    "bac-giang": [
        ("vinh-nghiem", "File:Chùa Vĩnh Nghiêm - Yên Dũng - Bắc Giang - panoramio (24).jpg",
         "Vinh Nghiem pagoda: an ancient dark brown wooden hall with a heavy old tile roof and upturned corners"),
        ("cong-tho-ha", "File:Vietnam - village gate of Tho Ha.jpg",
         "the old Tho Ha village gate: a weathered dark red brick gate with an arched opening and a small roof on top"),
    ],
    "quang-ninh": [
        ("cua-van", "File:Cua Van Floating Village.jpg",
         "Cua Van floating fishing village: small colorful houses on rafts in front of a tall green-and-grey limestone karst island"),
        ("bai-chay", "File:Le pont suspendu d'Halong.jpg",
         "Bai Chay bridge: a white cable-stayed bridge with two tall single pylons and fans of cables"),
        ("bao-tang-qn", "File:Quang Ninh Museum facade 1.jpg",
         "Quang Ninh museum: a huge glossy BLACK angular block building like a lump of coal (make the big lettering a blank black wall)"),
        ("sun-wheel", "File:Sun Wheel-Halong Vietnam-Andres Larin.jpg",
         "the Sun Wheel of Ha Long: a giant red-and-white Ferris wheel on a hilltop"),
        ("yen-tu", "File:Vườn tháp Huệ Quang, chùa Đồng, Yên Tử.jpg",
         "Hue Quang stupa garden of Yen Tu: a group of old grey stone stupas of several tiers among pines"),
    ],
}
