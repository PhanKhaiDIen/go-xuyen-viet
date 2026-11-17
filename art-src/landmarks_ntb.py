"""Địa danh CÓ THẬT vùng Duyên hải Nam Trung Bộ vẽ lại từ ảnh Wikimedia Commons (giấy phép tự do) — đã soát ảnh bằng mắt.

Làm "ảnh trước" như landmarks_btb.py. Không có ảnh dùng được (17/11/2026): Thánh địa Mỹ Sơn (chỉ ảnh phế tích sụp dưới
mái che), Cổng Tò Vò và đảo Lý Sơn (chỉ ảnh từ trên cao / ruộng tỏi), Chùa Thiên Ấn (chỉ cổng, tượng), Hải đăng Mũi Điện
(chỉ ảnh mũi đất, hoàng hôn), Eo Gió (phong cảnh rộng). Quảng Ngãi vì thế không có địa danh mang tên thật.
"""

LANDMARKS = {
    "da-nang": [
        ("cau-rong", "File:Da Nang Dragon Bridge (I).jpg",
         "the Dragon Bridge of Da Nang: a long low road bridge whose top is a golden-yellow steel dragon body undulating in"
         " several smooth wave arches along its whole length, with the dragon head raised at one end as in the photo; grey concrete"
         " piers below (draw only the bridge, no river, no city)"),
        ("cau-vang", "File:Golden Bridge at Ba Na Hills 20250718.jpg",
         "the Golden Bridge at Ba Na Hills: a slim curved golden walkway with gold railings, held up from below by two"
         " gigantic weathered grey stone hands with mossy cracks rising from the ground; show the walkway level and the"
         " two hands as one free-standing object, no mountains or forest"),
        ("linh-ung", "File:Son-Tra-Peninsula Da-Nang Vietnam Statue-of-the-Bodhisattva-of-Mercy-01.jpg",
         "the Lady Buddha of Son Tra: a very tall slim pure white statue of the standing Bodhisattva of Mercy in long"
         " flowing robes and a hood, holding a small vase, on a round white lotus pedestal"),
        ("ngu-hanh-son", "File:Da Nang Marble Mountains 2020 IMG 4008.jpg",
         "the Marble Mountains: a steep jagged grey-white marble limestone hill covered with green shrubs, sharp rocky"
         " peaks, drawn as one free-standing rock, NO background, NO rectangular frame, no city"),
    ],
    "quang-nam": [
        ("chua-cau", "File:Hội An, Chùa Cầu, 2020-01 CN-01.jpg",
         "the Japanese Covered Bridge of Hoi An: a short arched wooden bridge on low stone piers, fully covered by a"
         " dark brown-tiled roof with upturned ends, dark red-brown wooden walls and railings, a small temple room in"
         " the middle with a slightly higher roof (draw only the bridge, no canal water, no houses)"),
        ("nha-co-hoi-an", "File:Tiệm153+xeĐạp&cây.jpg",
         "an old Hoi An shophouse: a low one-storey house with bright mustard-yellow walls, a dark brown tiled roof,"
         " dark wooden doors and shutters, an old bicycle leaning in front (no person, no tree)"),
        ("hoi-quan", "File:Fujian Assembly Hall, Hoi An 20190920.jpg",
         "the Fujian Assembly Hall gate of Hoi An: a symmetrical Chinese-style gate with three arched doors, pinkish-red"
         " and cream walls with round and square ornamental windows, two tiers of green-glazed tiled roofs with curved"
         " ridges and ceramic decorations on top"),
    ],
    "binh-dinh": [
        ("thap-doi", "File:Tháp Đôi, Quy Nhơn - 43083336701.jpg",
         "the Twin Towers of Quy Nhon: two square red-brick Cham towers standing side by side, the left one shorter"
         " and the right one taller, each with a curved stepped top like a bell-shaped cap, carved pilasters and an"
         " arched doorway, on a low brick base (draw only the two towers, no palm trees)"),
        ("banh-it", "File:Thap Banh It, Nhon Hoa 01.jpg",
         "the Banh It Cham towers: one tall square red-brick main tower with a stepped pyramid top of shrinking tiers,"
         " beside a much smaller low tower, standing on a small green hilltop, drawn as one free-standing object"),
    ],
    "phu-yen": [
        ("ganh-da-dia", "File:Gành Đá Đĩa - Phú Yên.jpg",
         "the Ganh Da Dia reef: a free-standing mound of tightly packed black-grey hexagonal basalt columns of"
         " different heights, flat hexagonal tops like stacked plates, a little white sea foam at the base, NO"
         " background, NO rectangular frame"),
        ("mang-lang", "File:Nhà thờ Mằng Lăng - Phú Yên.jpg",
         "the Mang Lang church: a gothic church facade of weathered grey-white stone with two square bell towers with"
         " pointed spires and crosses, three pointed-arch doors, a large round rose window in the centre, many small"
         " pointed pinnacles (leave out flags and banners)"),
        ("thap-nhan", "File:Thap Nhan Hindu temple, Tuy Hoa, Phu Yen province, Vietnam 36.jpg",
         "the Nhan tower: one tall square red-brown brick Cham tower with three shrinking stepped tiers on top, carved"
         " pilasters, an arched false door on each tier, on a low base"),
    ],
    "khanh-hoa": [
        ("ponagar", "File:Nha Trang, Po Nagar Cham, North Tower (6223880651).jpg",
         "the Po Nagar towers of Nha Trang: a group of old weathered orange-red brick Cham towers on a stone terrace,"
         " the tall main tower in the middle with a stepped pyramid roof of shrinking tiers and small corner"
         " turrets, smaller towers beside it"),
        ("nha-tho-nui", "File:Nha Trang Cathedral.jpg",
         "the Nha Trang stone cathedral: a dark grey cement-stone gothic church with one tall square bell tower at the"
         " front topped by a clock and a cross, pointed arched windows along a long nave, buttresses"),
        ("hon-chong", "File:Hon Chong from Co Tien beach.JPG",
         "the Hon Chong rocks: a pile of huge rounded granite boulders by the sea, with one big rock balanced on top of"
         " a stack of smaller ones, drawn as one free-standing rock pile, NO sea background, NO rectangular frame"),
        ("thap-tram-huong", "File:Turo Trầm Hương 03.jpg",
         "the Tram Huong tower on Nha Trang beach: a tall slim tower shaped like a closed lotus bud with smooth pale"
         " peach petals wrapping around blue glass windows, on a wide round white base with two big stone sea-shell"
         " sculptures in front"),
    ],
    "ninh-thuan": [
        ("po-klong", "File:Po Klong Garai 00.jpg",
         "the Po Klong Garai tower: a square red-brick Cham tower richly carved, with three stepped tiers on top each"
         " decorated with small corner towers, a tall arched doorway at the front, standing on a brick terrace"),
    ],
    "binh-thuan": [
        ("ke-ga", "File:Kê Gà Leuchtturm Phan Thiet - Mui Ne - Vietnam.jpg",
         "the Ke Ga lighthouse: a very tall slim octagonal tower of light grey granite blocks, narrowing towards the"
         " top, with a small balcony and a black lantern room with a little dome on top, on a small green mound"),
        ("po-sah-inu", "File:Thap Po Sah Inu temples complex, Phu Hai, Vietnam (38690812995).jpg",
         "the Po Sah Inu tower: a square orange-red brick Cham tower with a stepped top of shrinking tiers, an arched"
         " doorway with a small porch, and a smaller low tower beside it, on a brick base"),
        ("thap-nuoc-pt", "File:Phan Thiết Water Tower - Bình Thuận Jan 1970 & Mar 1971 - Photo by Robert C Dash (9941844523).jpg",
         "the Phan Thiet water tower: a round cream-yellow tower in several stacked drum-shaped floors, the top floor"
         " slightly wider with a ring of small windows and a little pointed roof, decorative trim between floors"),
        ("doi-cat-mui-ne", "File:Vietnam, Mui Ne sand dune.jpg",
         "the Mui Ne sand dunes: a smooth orange-gold sand dune with a sharp curving crest and wind ripples on its"
         " slope, drawn as one free-standing dune, NO sky, NO rectangular frame"),
    ],
}
