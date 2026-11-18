"""Bản nháp nội dung tỉnh An Giang (Châu Đốc, Núi Sam, Bảy Núi, Trà Sư, người Chăm, thốt nốt) — chờ gộp vào content_<vùng>.py.

Địa danh "real" đều đã soát ảnh Wikimedia bằng mắt (preview_refs.py), giấy phép tự do. Mục khác là nghề, món ăn,
thiên nhiên, đời sống, không mang tên công trình cụ thể.
"""

R = "real"
FREE = "a free-standing object with NO background and NO rectangular frame"

PROVINCE = {
    "id": "an-giang", "en": "AN GIANG province (Chau Doc on the Hau river, Sam mountain and the temple of the Lady of the Realm, the Seven Mountains of Bay Nui with Cam mountain, Tra Su cajuput forest, Cham Muslim villages, Khmer sugar palms, floating fish-farm houses and Chau Doc fermented fish)",
    "palette": "sugar-palm green and Sam mountain granite grey, ripe rice gold, with green-glazed temple tiles, Cham white-and-mint-green and fermented-fish amber-brown accents",
    "ground": {"type": "village", "path": "#b39a76", "pathDk": "#927a58", "grass": "#6aae52"},
    "back": [
        ("nha-tho-long-xuyen", "Nhà thờ chính tòa Long Xuyên", 46, 26, "the Long Xuyen cathedral with its tall praying-hands bell tower", R),
        ("thanh-duong-jamiul-azhar", "Thánh đường Jamiul Azhar", 34, 30, "the Jamiul Azhar Cham mosque near Chau Doc", R),
        ("lo-duong-thot-not", "Lò nấu đường thốt nốt", 22, 30, "a Khmer palm-sugar kitchen: an open shed thatched with dry palm leaves, a long clay stove with three big iron woks of boiling golden palm juice, bamboo tubes of sap stacked beside it"),
        ("rung-tram-tra-su", "Rừng tràm Trà Sư", 32, 30, "the Tra Su cajuput forest", R),
        ("tuong-ca-basa", "Tượng đài cá basa", 46, 14, "the basa fish monument on the Chau Doc riverbank", R),
        ("lang-thoai-ngoc-hau", "Lăng Thoại Ngọc Hầu", 26, 32, "the mausoleum of Thoai Ngoc Hau at the foot of Sam mountain", R),
        ("ba-chua-xu", "Miếu Bà Chúa Xứ Núi Sam", 40, 32, "the temple of the Lady of the Realm on Sam mountain", R),
        ("phat-di-lac-nui-cam", "Tượng Phật Di Lặc núi Cấm", 34, 32, "the giant Maitreya Buddha statue on Cam mountain", R),
        ("cay-thot-not", "Hàng thốt nốt", 46, 24, "a cluster of three very tall sugar palms with straight grey trunks and round fan-leaf crowns, a bamboo ladder tied up one trunk and clusters of dark round fruits under the leaves"),
        ("nha-bac-ton", "Nhà thời niên thiếu Bác Tôn", 22, 30, "the childhood house of President Ton Duc Thang", R),
        ("cho-long-xuyen", "Chợ Long Xuyên", 26, 32, "the Long Xuyen city market hall", R),
        ("nha-san-cham", "Nhà sàn người Chăm", 30, 28, "a tall Cham wooden stilt house painted pale mint green, high posts, a steep tile roof, a wooden staircase up the front and a brocade loom in the shade under the floor"),
        ("nha-may-ca-tra", "Nhà máy chế biến cá tra", 32, 30, "a riverside pangasius fish-processing factory: a long white shed with a blue metal roof, a small cold-storage block and a fish truck at the loading bay"),
    ],
    "front": [
        ("be-ca", "Nhà bè nuôi cá", 18, 30, "a floating fish-farm house on the river: a small wooden house with a tin roof on a raft of floats, a fenced fish cage beside it, old car tyres hung as fenders, a little red flag on a pole"),
        ("mam-chau-doc", "Sạp mắm Châu Đốc", 14, 22, "a market stall of Chau Doc fermented fish: big clay jars and plastic tubs piled with orange-brown fish pastes, small fish in rows and a hand-written price stick"),
        ("duong-thot-not", "Đường thốt nốt", 12, 16, "cakes of golden palm sugar wrapped in dry palm-leaf parcels, a bamboo tube of fresh sap and a few cut-open palm fruits with white jelly flesh"),
        ("bo-dua", "Đua bò Bảy Núi", 18, 30, "a Khmer ox race: two brown oxen pulling a wooden harrow through muddy water, a rider standing on the harrow with a stick, facing right"),
        ("det-tho-cam-cham", "Khung dệt Chăm", 14, 22, "a Cham wooden hand loom with a half-woven brocade cloth in red, purple and gold patterns"),
        ("bun-ca", "Bún cá Châu Đốc", 12, 18, "a bowl of fish noodle soup with yellow turmeric broth, white fish pieces, a pile of fresh herbs and yellow sesbania flowers beside it"),
        ("lua-tan-chau", "Lụa Tân Châu", 20, 24, "glossy black Lanh My A silk cloth hung to dry on long bamboo racks"),
        ("ca-linh", "Lưới cá linh mùa nước nổi", 14, 24, "a fisherman's net full of tiny silver linh fish lifted from brown flood water, held on two bamboo poles"),
        ("bong-dien-dien", "Bông điên điển", 12, 18, "a woven basket heaped with bright yellow sesbania flowers"),
        ("ga-dot-la-chuc", "Gà đốt lá chúc", 16, 28, "a Tri Ton street grill of whole chickens roasting in a bed of kaffir-lime (chuc) leaves over charcoal"),
        ("ca-tra", "Thúng cá tra", 12, 20, "two yellow plastic baskets full of big shiny grey tra catfish"),
        ("banh-xeo-rau-rung", "Bánh xèo rau rừng", 12, 20, "a big crispy yellow pancake folded on a plate, next to a basket of many kinds of wild mountain leaves"),
    ],
    "backdrop": [
        ("nui-sam", 26, 46, "a lone rocky rounded hill with a few temple roofs scattered on its slopes"),
        ("nui-cam", 30, 46, "a high forested mountain with a tiny white statue near the top"),
        ("bay-nui", 20, 46, "a chain of small rocky hills rising from a flat plain"),
        ("song-hau-chau-doc", 12, 46, "the wide brown Hau river with a row of floating houses"),
        ("ho-ta-pa", 18, 44, "a calm turquoise quarry lake under a granite hill with a small golden pagoda on top"),
        ("dong-lua-thot-not", 14, 46, "endless golden rice fields with a line of sugar palms on the dikes"),
        ("rung-tram-xa", 22, 46, "a far dark-green cajuput forest with a small watch tower"),
        ("doi-da-tuc-dup", 22, 40, "a far hill of huge piled granite boulders"),
        ("thi-xa-chau-doc", 18, 40, "a far riverside town with low houses and a mosque dome"),
    ],
}

LANDMARKS = [
    # cao mảnh
    ("nha-tho-long-xuyen", "File:Nhà thờ chính tòa Long Xuyên (cropped).jpg",
     "the Long Xuyen cathedral: a very tall slim grey concrete bell tower shaped like two hands pressed together in"
     " prayer, tapering to a narrow top with a cross, a white statue of the Virgin in a niche at its foot, and beside it"
     " a low wide white church hall with a gently curved flat roof and walls of white openwork concrete blocks; leave out"
     " street lamps, banners and trees"),
    ("tuong-ca-basa", "File:Tượng đài cá Basa.jpg",
     "the basa fish monument: a tall slim grey metal sculpture of several catfish leaping up around a twisting column with"
     " curling wave shapes, the biggest fish on the very top pointing to the sky, standing on a square black stone"
     " pedestal; draw only the statue and pedestal, no railing"),
    ("thanh-duong-jamiul-azhar", "File:Mosque of Cham Community (Jamiul Azhar) - Chau Doc - Vietnam (3774712446).jpg",
     "the Jamiul Azhar Cham mosque: a white one-storey mosque with a row of pointed arches along the front, a large white"
     " onion dome in the middle flanked by two smaller domes, a slender white minaret with mint-green bands, a balcony"
     " and a small onion top, and a white gate arch with green trim and a crescent and star; leave out the lamps and"
     " fence"),
    ("phat-di-lac-nui-cam", "File:Tượng Di Lặc trên núi Cấm.jpg",
     "the Maitreya Buddha on Cam mountain: a giant white seated laughing Buddha with a big round belly and smiling face,"
     " sitting on top of a mound of grey-violet artificial rocks carved with a coiling dragon, a small round-arched shrine"
     " doorway with columns set into the rocks at the bottom, wide stone steps in front; leave out people and plants"),
    # thấp rộng
    ("ba-chua-xu", "File:Miếu Bà Chúa Xứ Núi Sam.jpg",
     "the temple of the Lady of the Realm on Sam mountain: a three-tiered square pavilion roof of green-glazed tiles with"
     " upturned corners and a small top pavilion, round windows on each tier, standing on a wide hall whose lower walls"
     " are grey rough stone with a big round window in the middle, red wooden columns and doors, lower green-tiled side"
     " wings; leave out people and benches"),
    ("lang-thoai-ngoc-hau", "File:Lăng Thoại Ngọc Hầu.JPG",
     "the mausoleum of Thoai Ngoc Hau: an old weathered grey stone gate wall with tall carved stone pillars and red"
     " couplet panels, a large stone bonsai basin in the middle, and behind it a low yellow-walled shrine hall with a dark"
     " curved tile roof and two square red-and-yellow banners on poles; leave out the hill and trees"),
    ("nha-bac-ton", "File:Nhà thời niên thiếu của Tôn Đức Thắng.jpg",
     "the childhood house of Ton Duc Thang: a traditional southern wooden house on low stilts with dark brown plank walls"
     " and a very big low-hanging hipped roof of old brown clay tiles, a shaded front veranda; leave out the garden"),
    ("cho-long-xuyen", "File:Chợ thành phố Long Xuyên.jpg",
     "the Long Xuyen market hall: a wide pale mint-green building with a big folded white roof like a wide M with two"
     " pointed peaks over the entrance, a row of tall round-arched windows across the front and a central doorway; turn"
     " the name sign into a blank red panel, leave out people and vehicles"),
    ("rung-tram-tra-su", "File:Rừng tràm Trà Sư (37001375653).jpg",
     "the Tra Su cajuput forest: a stand of tall thin cajuput trees with pale twisting trunks and soft grey-green leafy"
     " crowns, standing in still water completely covered by a carpet of bright green duckweed, a narrow waterway between"
     " them; draw it as " + FREE),
]

NOTES = """An Giang: 9 địa danh thật có ảnh.
Bỏ vì quá 4 công trình tâm linh (đã chọn Bà Chúa Xứ, Jamiul Azhar, nhà thờ Long Xuyên, Phật Di Lặc núi Cấm):
chùa Tây An (có ảnh tốt: File:Chùa Tây An núi Sam.jpg — tháp mái vòm kiểu Ấn), nhà thờ Cù Lao Giêng
(File:Thánh đường Cù Lao Giêng,.jpg), đình Châu Phú (File:Đình Châu Phú tại chợ Châu Đốc.jpg) — có thể đổi chỗ nếu muốn.
Thánh đường Mubarak: Commons không ra ảnh đúng tên; "File:Mosque near Chau Doc, Vietnam.jpg" không rõ là thánh đường nào
→ dùng Jamiul Azhar (tên file ghi rõ). Chùa Tà Pạ: chỉ có ảnh chụp rất xa (File:Chùa Tà Pạ (37540245062).jpg) → bỏ,
chỉ để hồ Tà Pạ ở cảnh xa không tên. Làng bè Châu Đốc, cây thốt nốt, đua bò: vẽ dạng cảnh đời thường (không ảnh riêng).
Óc Eo / Ba Thê: ảnh chỉ là đồi và chợ → bỏ. Đồi Tức Dụp: chỉ ảnh mô hình trong hang → để cảnh xa không tên."""

NOTES += " | 18/11: doi mon trung trong vung: nha-may-xay-lua, xe-loi, co-trang"
