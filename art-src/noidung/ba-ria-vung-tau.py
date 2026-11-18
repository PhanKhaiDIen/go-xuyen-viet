"""Bản nháp Bà Rịa – Vũng Tàu (Đông Nam Bộ) — gộp vào content_dnb.py / landmarks_dnb.py sau khi duyệt."""

R = "real"

PROVINCE = {
    "id": "ba-ria-vung-tau",
    "en": "BA RIA - VUNG TAU province (seaside city on a hilly cape: the giant Christ statue on Small Mountain, the old"
          " lighthouse, the French White Villa, Buddhist hill temples, offshore oil rigs and petroleum, Con Dao island"
          " prison, banh khot and seafood, long sandy beaches)",
    "palette": "bright seaside: white statues and white villas, sea turquoise and deep ocean blue, warm sand beige,"
               " with rusty-orange oil-rig steel, flare orange and golden-yellow temple accents",
    "ground": {"type": "beach", "sand": "#ead9b0", "sandLt": "#f5ead2", "sandDk": "#d2bd8c", "water": "#2fa3c8",
               "foam": "#d8f2f6"},
    "back": [
        ("gian-khoan", "Giàn khoan dầu khí", 44, 26, "an offshore oil platform standing on four tall steel legs in the"
         " sea: stacked rusty-orange and white decks, a tall lattice derrick tower, a flare boom with a small orange"
         " flame, a round helipad on one corner"),
        ("hai-dang-vung-tau", "Hải đăng Vũng Tàu", 44, 18, "the Vung Tau lighthouse", R),
        ("bach-dinh", "Bạch Dinh", 26, 32, "the White Villa (Bach Dinh)", R),
        ("niet-ban-tinh-xa", "Niết Bàn Tịnh Xá", 34, 30, "the Niet Ban Tinh Xa temple with its golden ringed spire", R),
        ("nha-tu-con-dao", "Nhà tù Côn Đảo", 18, 32, "a cell block of the Con Dao prison", R),
        ("thich-ca-phat-dai", "Thích Ca Phật Đài", 36, 26, "the white seated Buddha of Thich Ca Phat Dai", R),
        ("tuong-chua-kito", "Tượng Chúa Kitô Vua", 46, 30, "the giant Christ statue of Vung Tau", R),
        ("nha-lon-long-son", "Nhà Lớn Long Sơn", 26, 32, "the Nha Lon complex on Long Son island", R),
        ("hon-ba", "Hòn Bà", 22, 32, "Hon Ba islet with its little shrine", R),
        ("loc-hoa-dau", "Nhà máy lọc hóa dầu", 34, 30, "a petrochemical plant: two round white storage tanks, a tall"
         " thin distillation column wrapped in pipes and ladders, a red-and-white striped chimney with a small flame"),
        ("cap-treo", "Cáp treo lên núi", 40, 24, "a hill cable-car station: a steel pylon on a green slope, a cable"
         " running up and away, two small red gondola cabins hanging on it"),
        ("nha-lang-chai", "Nhà làng chài", 24, 28, "a fisherman's house by the sea: low walls painted sky blue, a"
         " corrugated iron roof weighed with stones, fishing nets and orange floats drying on a bamboo pole in front"),
        ("choi-cuu-ho", "Chòi cứu hộ", 30, 18, "a tall wooden lifeguard tower on stilts with a small roofed cabin, a"
         " red-and-yellow flag and a life ring hanging on the railing"),
    ],
    "front": [
        ("banh-khot", "Bánh khọt", 14, 22, "a street stall cooking banh khot: a black cast-iron pan with many small"
         " round holes full of crispy yellow mini pancakes topped with pink shrimp, a basket of lettuce and herbs, a"
         " bowl of fish sauce"),
        ("lau-ca-duoi", "Lẩu cá đuối", 12, 20, "a seafood table: a bubbling hot-pot of sour stingray soup on a gas"
         " burner, plates of greens and rice noodles, low red plastic stools"),
        ("banh-canh-ghe", "Bánh canh ghẹ", 12, 18, "a bowl of thick noodle soup with a whole red blue-swimmer crab on"
         " top, beside a tray of more red crabs"),
        ("bong-lan-trung-muoi", "Bánh bông lan trứng muối", 14, 18, "a glass-sided bakery cart with fluffy sponge cakes"
         " topped with orange salted egg yolk and shredded pork floss, stacked in paper boxes"),
        ("ghe-danh-ca", "Ghe đánh cá", 14, 30, "a wooden fishing boat pulled up on the sand, hull painted blue and red"
         " with a painted eye on the bow, a small wheelhouse, nets piled on deck, facing right"),
        ("phoi-muc", "Phơi mực khô", 14, 24, "low bamboo racks covered with flattened squid drying in the sun, pale"
         " cream-pink squid in neat rows"),
        ("tau-canh-ngam", "Tàu cánh ngầm", 14, 32, "a white hydrofoil passenger ferry with a long row of windows and a"
         " blue stripe, lifted on its foils over small waves, facing right"),
        ("rua-bien", "Rùa biển Côn Đảo", 10, 20, "a green sea turtle crawling on sand toward the sea, next to a small"
         " fenced nest of round white eggs"),
        ("suoi-nuoc-nong", "Suối nước nóng", 12, 24, "a small natural hot-spring pool with white steam rising, rocks"
         " around it and a bamboo basket of eggs dipped in the water to boil"),
        ("xe-dap-doi", "Xe đạp đôi", 14, 24, "two tandem bicycles for rent with striped canopies on top, parked on the"
         " seafront, facing right"),
        ("luot-van-dieu", "Lướt ván diều", 22, 22, "a kitesurfing kit on the sand: a big curved red and white kite"
         " half-inflated, its lines running to a short surfboard"),
        ("xe-bon-xang", "Xe bồn xăng dầu", 16, 30, "a fuel tanker truck with a shiny silver cylindrical tank and an"
         " orange cab, facing right"),
    ],
    "backdrop": [
        ("nui-nho", 26, 44, "a far green hill rising from the sea with a tiny white statue with outstretched arms on top"),
        ("nui-lon", 24, 46, "a far bigger forested hill with a thin cable-car line climbing it"),
        ("mo-dau-xa", 18, 46, "far offshore oil platforms on the horizon with small orange flares and smoke"),
        ("cang-cai-mep", 22, 44, "a far deep-water container port with tall gantry cranes and a container ship"),
        ("con-dao-xa", 16, 46, "far green rocky islands on the open sea"),
        ("bai-sau-xa", 12, 46, "a long far beach with rows of small umbrellas and white surf"),
        ("hoa-dau-xa", 24, 40, "far industrial chimneys and storage tanks of a petrochemical zone"),
        ("nui-minh-dam", 20, 46, "far low rocky mountains along the coast"),
        ("may-bien", 12, 46, "white sea clouds and a few seagulls"),
    ],
}

LANDMARKS = [
    # cao mảnh
    ("tuong-chua-kito", "File:Statue of Jesus in Vung Tau.jpg",
     "the Christ the King statue of Vung Tau: a giant all-white standing figure of Jesus in long robes with both arms"
     " stretched straight out to the sides, a thin round halo ring behind the head, standing on a wide white"
     " pedestal whose front holds a dark bronze relief panel of figures at a long table; leave out the trees"),
    ("hai-dang-vung-tau", "File:Hải đăng Vũng Tàu.JPG",
     "the Vung Tau lighthouse: an all-white masonry tower that flares out into a wide angular skirt at the foot and"
     " tapers to a slim shaft, a few small square windows, a narrow white gallery with railing near the top, a glass"
     " lantern room under a small white dome with a thin lightning rod, a tiny red flag; leave out the trees and people"),
    ("thich-ca-phat-dai", "File:VN-vungtau-buddha-1.jpg",
     "the Thich Ca Phat Dai Buddha: a large pure-white statue of the Buddha sitting cross-legged in meditation, hands"
     " in the lap, on a big white lotus throne of layered petals, raised on a tall dark grey stone octagonal base"),
    ("niet-ban-tinh-xa", "File:Vung Tau Niet Ban Tinh Xa 3.JPG",
     "Niet Ban Tinh Xa: a seaside temple roof crowned by a stepped golden-yellow pyramid-cone of about eight"
     " concentric rings with a small white dharma wheel on top, and a long smooth white-and-yellow roof slab that"
     " curves down from it like a wide slide, framed by yellow edges; leave out the flagpole, statue and flowers"),
    # thấp rộng
    ("bach-dinh", "File:Vung Tau Bach Dinh.JPG",
     "Bach Dinh (the White Villa): a square three-storey white French colonial villa, rows of tall round-arched"
     " windows with grey louvred shutters, the lower windows framed by red-brown brick arches, a band of small"
     " patterned mosaic tiles under the wide overhanging eaves, a low hipped roof; leave out the trees and the sign"),
    ("nha-tu-con-dao", "File:Nhà tù Côn Đảo.JPG",
     "a cell block of the Con Dao prison: a long single-storey barrack with a low red clay-tile roof, a veranda held"
     " by thick square white pillars, weathered cream-grey walls with stains, a row of small dark doors with iron"
     " bars; draw one block seen from the side, leave out the second row and the mountain"),
    ("nha-lon-long-son", "File:Nhà Lớn Long Sơn.jpg",
     "Nha Lon on Long Son island: a small square gate pavilion with a double-tiered orange-red tile roof with upturned"
     " corners and little figures on the ridge, red and dark-blue painted pillars, a wooden door with gold details,"
     " and behind it a long two-storey wooden house painted turquoise-blue and white with a balcony and a red tile"
     " roof; leave out the palm tree and potted plants"),
    ("hon-ba", "File:Vung Tau islet.jpg",
     "Hon Ba islet: a small low rocky island of grey-brown boulders rising from the sea, a little cream-walled shrine"
     " with an orange-red roof on its top among a few green trees, small steps, white surf around its base"),
]

NOTES = (
    "8 địa danh thật. Bỏ vì quá 4 công trình tâm linh (đã có tượng Chúa, Phật Đài, Niết Bàn, Nhà Lớn Long Sơn):"
    " Dinh Cô Long Hải (có ảnh tốt 'File:Dinh Cô.jpg' — mái Hoa nhiều tầng trên vách đá) và nhà thờ Vũng Tàu ('File:Vung"
    " Tau church.jpg', tháp chuông vàng) — có thể đổi chỗ nếu muốn. Hòn Bà có miếu nhỏ trên đỉnh nhưng tính là đảo."
    " Không dùng: Bảo tàng BR-VT (ảnh góc hẹp, dáng hiện đại chung chung), Imperial Hotel (đài phun nước che mặt tiền),"
    " chuồng cọp Côn Đảo (ảnh chỉ là lồng sắt, không ra công trình), Mũi Nghinh Phong (chỉ ảnh từ trên cao), cáp treo"
    " Hồ Mây (ảnh xa mờ → vẽ cáp treo không tên), cầu tàu 914 / Dinh Chúa Đảo / Bảo tàng Côn Đảo (Commons không có"
    " ảnh đúng). Giàn khoan để không tên: ảnh 'Vung Tao Oil Field.jpg' không ghi rõ mỏ nào."
    " Ảnh Niết Bàn Tịnh Xá chỉ thấy phần chóp vàng nhiều vòng + mái cong, không thấy toàn bộ chánh điện — nên soát lại khi vẽ."
)
