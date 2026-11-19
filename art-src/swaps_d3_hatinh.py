"""DOT 3 — Hà Tĩnh lên ≥ 10 địa danh thật (đợt "mỗi tỉnh ít nhất 10 địa danh", 18/11/2026).

Tỉnh đang có 2 ô thật (Ngã ba Đồng Lộc s1, biển Thiên Cầm r1); thay 9 ô chung chung (món ăn, đồ vật,
món trùng tỉnh khác: chợ quê, lò kẹo cu đơ, thuyền câu, cột mốc cây số, ghế nhựa quán cóc…) bằng
thắng cảnh thật vẽ theo ảnh. Ảnh = bài báo / trang du lịch (Commons bị chặn 429), đã soát bằng mắt,
chép sẵn vào provinces/ha-tinh/ref/, credits.json ghi nguồn thật + "chỉ làm ảnh tham khảo".
Tâm linh sau swap: chùa Hương Tích, đền Bà Hải, Văn Miếu (+ Hoành Sơn Quan là cổng đá lịch sử) ≤ 4.
"""

# tỉnh: [(id cũ, id mới, tên, cao, rộng, URL bài gốc, mô tả tiếng Anh)]
SWAP = {
    "ha-tinh": [
        ("lo-cu-do", "hoanh-son-quan", "Hoành Sơn Quan", 28, 26,
         "https://vjst.vn/hoanh-son-quan-deo-ngang-danh-thuc-gia-tri-di-san-noi-cua-ngo-mien-trung-86683.html",
         "Hoanh Son Quan gate on the Ngang pass: a small ancient dark-grey stone gate with one arched doorway and"
         " a plain rectangular upper block, standing alone on a ridge, worn wide stone steps climbing up to it"
         " between low green shrubs, a forested mountain slope behind (no text)"),
        ("doi-sim", "chua-huong-tich", "Chùa Hương Tích", 34, 30,
         "https://baohatinh.vn/le-hoi-chua-huong-tich-mo-dau-nam-du-lich-ha-tinh-2024-post260394.html",
         "Huong Tich pagoda of Ha Tinh seen from above: a cluster of dark reddish-brown curved tiled roofs with"
         " upturned corners stacked on a steep forested mountainside, white-grey walls between the roofs, and a"
         " small pale stone tower standing on the wooded peak higher up behind the pagoda"),
        ("cho-que", "van-mieu-ha-tinh", "Văn Miếu Hà Tĩnh", 30, 30,
         "https://phuongnam.vanhoavaphattrien.vn/pho-thu-tuong-tran-hong-ha-tham-du-khai-mac-le-hoi-van-mieu-ha-tinh-2024-a28026.html",
         "Van Mieu temple of literature in Ha Tinh: a symmetric walled compound with a tall central two-storey"
         " gate pavilion with stacked red-brown tiled roofs and upturned corners, white-grey walls, flanked by"
         " two smaller gate roofs, a semicircular pond and low white fence in front (no text)"),
        ("nha-ruong-ht", "nguyen-du", "Khu lưu niệm Nguyễn Du", 24, 30,
         "https://baohatinh.vn/ky-2-hanh-trinh-ve-mien-di-san-va-thien-nhien-hung-vi-post308993.html",
         "the Nguyen Du memorial house in Tien Dien: a long low one-storey timber hall with dark brown wooden"
         " columns and a gently curved terracotta tiled roof, a dark bronze statue of the poet standing on a"
         " stone pedestal in the brick courtyard in front, clipped round bushes on both sides (no text)"),
        ("trai-huou", "tuong-dai-xo-viet", "Tượng đài Xô viết Nghệ Tĩnh", 32, 28,
         "https://baonghean.vn/dong-chi-phan-xuan-vu-tam-guong-kien-trung-trong-phong-trao-xo-viet-nghe-tinh-10284041.html",
         "the Xo viet Nghe Tinh uprising monument: a beige-grey granite sculpture group of farmers and workers"
         " surging forward with raised arms, carved in one rough block, topped by a big angular stone flag slab,"
         " all standing on a wide low stepped stone base with green trees behind"),
        ("lang-chai", "den-ba-hai", "Đền bà Nguyễn Thị Bích Châu", 26, 26,
         "https://vinwonders.com/vi/wonderpedia/news/den-ba-nguyen-thi-bich-chau-ha-tinh/",
         "the gate of Ba Hai temple in Ky Anh: a cream-yellow masonry three-door gate, the tall middle bay rising"
         " in two tiers with small grey curved tiled roofs and upturned corners, ornate moulded trim, pots of"
         " yellow flowers at its foot and old trees leaning over it (no text)"),
        ("thuyen-thien-cam", "ho-ke-go", "Hồ Kẻ Gỗ", 18, 30,
         "https://www.ivivu.com/blog/2023/11/ho-ke-go-cong-trinh-lich-su-giua-thien-nhien-ha-tinh-trong-xanh/",
         "Ke Go reservoir: a wide calm pale-blue lake with a small green tree-covered islet linked to the wooded"
         " shore by a long low concrete footbridge just above the water, low forested hills along the horizon"),
        ("ghe-nhua", "bien-xuan-thanh", "Biển Xuân Thành", 14, 28,
         "https://vinwonders.com/vi/wonderpedia/news/bien-ha-tinh/",
         "Xuan Thanh beach: a long straight strip of pale golden sand beside turquoise sea with a line of white"
         " foam, a dense row of green casuarina trees and small low resort roofs behind the sand, faint blue"
         " mountains far in the background"),
        ("cot-moc-km", "cap-treo-huong-tich", "Cáp treo Hương Tích", 24, 14,
         "https://giaoducthudo.giaoducthoidai.vn/ve-ha-tinh-trai-nghiem-du-lich-van-hoa-tam-linh-125563.html",
         "the Huong Tich cable car: one slim grey lattice-steel pylon carrying two cables, with two small"
         " rounded red-and-white gondola cabins hanging from them at different heights, green forested hill"
         " in the background (no text)"),
    ],
}
