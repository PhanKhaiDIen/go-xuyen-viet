"""ĐỢT 3 "MỖI TỈNH ÍT NHẤT 10 ĐỊA DANH THẬT" — Quảng Ngãi (18/11/2026): tỉnh chỉ có 2 ô thật (Sơn Mỹ, chùa Hang
Lý Sơn), thay 8 ô chung chung (món ăn, đồ vật, thuyền bè, núi lửa vẽ chung) bằng thắng cảnh thật vẽ theo ảnh.

Dùng với swap_landmarks.py (cùng định dạng swaps_nhan_dien.py). Ảnh = URL bài báo / trang du lịch (tìm qua Bing,
không dùng Wikimedia vì đang bị chặn 429), ĐÃ SOÁT BẰNG MẮT và chép sẵn vào provinces/quang-ngai/ref/ (không vào
git); credits.json ghi nguồn thật + "không rõ giấy phép, chỉ làm ảnh tham khảo".

Đã cân nhắc nhưng KHÔNG dùng: đập Thạch Nham (ảnh tìm được toàn cầu mới xây / ảnh xa không rõ hình dáng),
thành cổ Châu Sa (chỉ còn bờ đất, không có ảnh nhận diện được), hải đăng Mù Cu (ảnh nhỏ, chọn Ba Làng An thay),
đảo Bé Lý Sơn (ảnh toàn cảnh biển, không có khối kiến trúc rõ).
"""

# tỉnh: [(id cũ, id mới, tên, cao, rộng, URL bài gốc, mô tả tiếng Anh)]
SWAP = {
    "quang-ngai": [
        ("mieng-nui-lua", "thoi-loi", "Miệng núi lửa Thới Lới", 24, 30,
         "https://luhanhvietnam.com.vn/du-lich/mieng-nui-lua-thoi-loi-quang-ngai.html",
         "Thoi Loi volcano crater on Ly Son island seen from the air: a wide green bowl-shaped crater with a dark"
         " round lake inside, steep grassy rim slopes, and a patchwork of tiny garlic fields and the blue sea at"
         " its foot"),
        ("vach-da-nui-lua", "hang-cau", "Vách đá Hang Câu", 26, 30,
         "https://www.ivivu.com/blog/2023/04/hang-cau-ly-son-thang-canh-hoang-so-trieu-nam-dep-sung-so/",
         "Hang Cau cliff on Ly Son island: a long volcanic cliff of layered brown-grey ash strata with diagonal"
         " bands, flat green grassy top, and a narrow strip of white sand and clear turquoise sea at the base"),
        ("chua-hang", "nui-thien-an", "Chùa Thiên Ấn", 42, 24,
         "https://cocotravel.vn/tour-kham-pha-nui-thien-an-bieu-tuong-cua-quang-ngai/",
         "the pagoda tower of Thien An pagoda on Thien An hill: a tall slim octagonal tower of many storeys, pale"
         " cream walls with arched niches, each storey ringed by a small curved grey-green tiled roof, tapering to"
         " a pointed finial, green garden trees around its foot (no text)"),
        ("tau-cau-muc", "hai-dang-ba-lang-an", "Hải đăng Ba Làng An", 40, 16,
         "https://cungphuot.info/ba-lang-an-ngon-hai-dang-co-ten-la-ben-bo-bien-quang-ngai-post26135.cp",
         "Ba Lang An lighthouse: a tall round lighthouse tower painted in bold horizontal red and white bands, a"
         " white gallery railing and small red lantern room on top, seen against a bright blue sky with low green"
         " trees at its base"),
        ("ben-tau-ra-dao", "cau-co-luy", "Cầu Cổ Lũy", 30, 30,
         "https://topquangngai.vn/check-in-cau-co-luy-cau-day-vang-o-quang-ngai/",
         "Co Luy cable-stayed bridge over the wide Tra Khuc river mouth: a long pale concrete deck carried by a row"
         " of A-shaped pylons, red-orange at the top and white below, with fans of white cables, calm brown-green"
         " river water underneath (no text)"),
        ("quan-don", "benh-xa-dang-thuy-tram", "Bệnh xá Đặng Thùy Trâm", 22, 28,
         "https://timkiemduongdi.com/dia-diem/benh-xa-dang-thuy-tram-ah1-pho-cuong-duc-pho-quang-ngai",
         "the Dang Thuy Tram clinic memorial house: a long one-storey house with white walls, dark timber posts and"
         " a steep dark-brown shingle roof with a small gabled upper level, a flagpole with a red flag in the"
         " paved yard and small trees in front (no text)"),
        ("phao-luoi", "cong-to-vo", "Cổng Tò Vò", 16, 26,
         "https://nhandan.vn/thang-canh-cong-to-vo-o-dac-khu-ly-son-duoc-xep-hang-di-tich-quoc-gia-post907061.html",
         "To Vo arch on Ly Son island: a low natural arch of rough black volcanic basalt rock standing on a rocky"
         " shore, a flat slab bridging two stacked rock piles with the sea seen through the opening"),
        ("dua-hau", "dong-muoi-sa-huynh", "Đồng muối Sa Huỳnh", 10, 28,
         "https://vtcnews.vn/ve-quang-ngai-ghe-ruong-muoi-sa-huynh-noi-dat-va-troi-hoa-lam-mot-nhin-ma-me-ar667296.html",
         "Sa Huynh salt fields: flat shallow rectangular salt pans of wet grey mud divided by low earthen banks,"
         " with small bright white heaps and fans of raked sea salt scattered across them, no people"),
    ],
}
