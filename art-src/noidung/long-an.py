"""Bản nháp Long An (Đông Nam Bộ / cửa ngõ miền Tây) — gộp vào content_dnb.py / landmarks_dnb.py sau khi duyệt."""

R = "real"

PROVINCE = {
    "id": "long-an",
    "en": "LONG AN province (gateway to the Mekong delta: Tan Lap floating village lookout tower in the Dong Thap Muoi"
          " wetlands, the Vam Nhut Tao battle memorial, Ton Thanh pagoda of Can Giuoc, Can Duoc fragrant rice and"
          " Chinese sausages, Ben Luc pineapples, river port and factories along the Vam Co rivers)",
    "palette": "ripe golden rice yellow and young-rice green, flooded-field silver water, warm sausage red and"
               " clay-brown wood, with whitewashed walls and container-port blue accents",
    "ground": {"type": "paddy"},
    "back": [
        ("cang-long-an", "Cảng Long An", 40, 30, "a river port quay: a tall blue gantry crane over a stack of red, blue"
         " and orange shipping containers on a concrete wharf"),
        ("nha-may-xay-lua", "Nhà máy xay lúa", 34, 28, "a rice mill: a tall corrugated-iron shed, a slanted conveyor belt"
         " climbing to a round husk silo, a thin chimney and a pile of golden rice husk at the side"),
        ("dai-hoc-tan-tao", "Đại học Tân Tạo", 24, 32, "the main building of Tan Tao University", R),
        ("chua-ton-thanh", "Chùa Tôn Thạnh", 22, 32, "the old Ton Thanh pagoda of Can Giuoc", R),
        ("nha-cot-go", "Nhà cổ cột gỗ", 22, 32, "an old southern wooden house: a long low dark-tiled roof resting on"
         " a forest of round dark-brown wooden columns along an open veranda, carved wooden panels, brick steps"),
        ("cong-giac-nguyen", "Cổng chùa Giác Nguyên", 30, 30, "the ornate gate of Giac Nguyen pagoda", R),
        ("lang-noi-tan-lap", "Làng nổi Tân Lập", 46, 18, "the lookout tower of Tan Lap floating village", R),
        ("tuong-dai-vam-nhut-tao", "Tượng đài Vàm Nhựt Tảo", 34, 24, "the Vam Nhut Tao victory monument", R),
        ("kho-lua", "Kho lúa", 36, 26, "two tall round galvanised-steel rice silos joined by a high walkway, with a small"
         " ladder tower and a truck-loading chute"),
        ("trai-vit", "Trại vịt chạy đồng", 30, 24, "a duck farm: a low thatched duck shed with a bamboo fence and a flock of white ducks on a wet rice stubble field"),
        ("khu-cong-nghiep", "Khu công nghiệp", 26, 32, "a modern factory: a long white-and-blue steel shed with a"
         " saw-tooth roof, a row of small windows, a loading bay and a short chimney"),
        ("cong-thuy-loi", "Cống thủy lợi", 26, 30, "a concrete irrigation sluice gate across a canal: two grey towers"
         " with a steel gate between them and a small control hut on top"),
        ("tram-bien-phong", "Trạm biên phòng", 28, 22, "a small border-guard post: a cream two-storey house with a"
         " green tile roof, a short watchtower and a red flag on a pole"),
    ],
    "front": [
        ("lap-xuong", "Lạp xưởng Cần Đước", 18, 22, "a bamboo drying rack hung with many links of shiny dark-red"
         " Chinese sausages tied with string"),
        ("gao-nang-thom", "Gạo Nàng Thơm", 12, 22, "a stack of white rice sacks with blank green labels next to an"
         " open sack of long white grains and a sheaf of golden rice stalks"),
        ("khom-ben-luc", "Khóm Bến Lức", 12, 20, "a pile of small golden-yellow pineapples with spiky green crowns in a"
         " flat bamboo basket"),
        ("ruou-go-den", "Rượu đế Gò Đen", 12, 20, "a row of brown clay jars of rice wine beside a small copper still with a bamboo pipe"),
        ("dau-phong-phoi", "Đậu phộng phơi", 10, 18, "peanuts in their shells spread to dry on a woven bamboo mat with a wooden rake"),
        ("bong-sung", "Bông súng", 10, 20, "bundles of long purple-pink water-lily stems with a few open flowers,"
         " tied for market"),
        ("san-phoi-lua", "Sân phơi lúa", 10, 30, "a flat drying yard spread with golden rice grains raked into"
         " stripes, a wooden rake and a conical hat lying on it"),
        ("dua-hau", "Dưa hấu", 10, 20, "a heap of big round green-striped watermelons, one cut open showing red flesh"),
        ("may-cay-tay", "Máy cày tay", 12, 22, "a red two-wheel hand tractor towing a small wooden trailer, facing right"),
        ("nam-rom", "Trại nấm rơm", 12, 24, "long low beds of rice straw covered with small grey-white straw"
         " mushrooms, under a sheet of plastic on hoops"),
        ("xe-tai-lua", "Xe tải chở lúa", 16, 28, "a small blue truck loaded high with white rice sacks, facing right"),
        ("cot-moc", "Cột mốc biên giới", 16, 12, "a white stone border marker post with a red-painted top, standing in"
         " short grass"),
    ],
    "backdrop": [
        ("dong-lua-xa", 12, 46, "far flat golden rice fields to the horizon"),
        ("dong-ngap-xa", 14, 46, "far flooded wetland plain with reeds and white birds"),
        ("song-vam-co", 12, 46, "a wide brown river with a long loaded barge"),
        ("cang-xa", 22, 44, "far river-port cranes and stacked containers"),
        ("nha-may-xa", 22, 44, "far factory roofs and chimneys of an industrial park"),
        ("cau-xa", 18, 46, "a far long concrete highway bridge over a river"),
        ("cot-dien-xa", 26, 40, "far high-voltage power pylons across the fields"),
        ("hang-cay-xa", 16, 46, "a far line of tall trees along a canal"),
        ("may-dong-bang", 12, 46, "big white clouds over a flat delta sky"),
    ],
}

LANDMARKS = [
    ("lang-noi-tan-lap", "File:Làng nổi Tân Lập.jpg",
     "the lookout tower of Tan Lap floating village: a slim square concrete tower about eight storeys tall, white"
     " walls with a pale sky-blue band and railing wrapping every floor, topped by a small orange-red"
     " tiled pyramid roof; standing at the edge of dense green forest by a narrow canal; draw only the tower"),
    ("tuong-dai-vam-nhut-tao", "File:An Nhựt Tân, Tân Trụ, Long An, Vietnam - panoramio.jpg",
     "the Vam Nhut Tao victory monument: a white stone sculpture on a wide low black granite plinth: a tall"
     " surging column of curling carved waves, and on its crest a heroic warrior leaping forward with one arm"
     " stretched out; leave out the trees, bench and urn"),
    ("chua-ton-thanh", "File:Chùa Tôn Thạnh.jpg",
     "Ton Thanh pagoda: a low old southern pagoda hall open on all sides, one wide steep dark brown-red clay-tile hip"
     " roof with small dragon figures on the ridge, the roof resting on rows of dark wooden columns, a raised stone platform"
     " with steps, a red bronze incense urn in the yard; leave out the white statues and the plants"),
    ("cong-giac-nguyen", "File:Cong Chua Giac Nguyen, Xa Tân Tập, Cần Giuộc, Long An, Việt Nam - panoramio.jpg",
     "the gate of Giac Nguyen pagoda: a tall three-opening ceremonial gate, golden-yellow with red panels and"
     " round red medallions, a large central arch and two smaller side arches, each pillar topped by a slim stacked"
     " pinnacle of tiny curved roofs, a red horizontal name board turned into a blank panel; leave out the road and trees"),
    ("dai-hoc-tan-tao", "File:Tan Tao University.jpg",
     "the Tan Tao University main building: a long symmetrical cream-white neoclassical building four storeys high"
     " with a taller central bay with columns and an arched entrance, long side wings with rows of"
     " windows, low dark-green roofs; leave out the lawn and fountain"),
]

NOTES = (
    "Long An rất ít ảnh tự do trên Commons. Chỉ 5 địa danh thật. KHÔNG có ảnh: Nhà Trăm Cột (Long Hựu Đông, Cần Đước —"
    " tìm 'Nhà Trăm Cột', 'hundred columns house', 'Long Hựu' đều ra sai) → thay bằng 'nhà cổ cột gỗ' không tên;"
    " cầu đi bộ / boardwalk Tân Lập chỉ có ảnh chụp từ trên cao → chỉ vẽ tháp quan sát; Lăng Nguyễn Huỳnh Đức, Bảo tàng"
    " Long An, khu di tích Bình Tả / Gò Xoài, cửa khẩu Bình Hiệp, chợ Tân An, nhà thờ Tân An: không có ảnh đúng."
    " 'Tháp Quan Sát.jpg' (tháp mái cam giữa rừng tràm) không ghi là Tân Lập nên không dùng. Tượng đài Vàm Nhựt Tảo: ảnh"
    " panoramio chụp tại xã An Nhựt Tân (cùng loạt có ảnh bia 'Văn bia di tích Vàm Nhựt Tảo') — gần như chắc chắn đúng,"
    " nên soát lại. Cổng chùa Giác Nguyên (Tân Tập, Cần Giuộc) là cổng chùa, tính là 1 công trình tâm linh (cùng chùa"
    " Tôn Thạnh = 2). Không dùng rừng tràm / sen (dành tỉnh khác) dù Tân Lập là rừng tràm."
)

NOTES += " | 18/11: doi mon trung trong vung: bong-dien-dien, ca-loc-nuong-trui, nha-san-nuoc-noi, luoi-ca-linh"
