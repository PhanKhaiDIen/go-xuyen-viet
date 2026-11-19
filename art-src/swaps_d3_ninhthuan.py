"""ĐỢT 3 — NINH THUẬN lên ≥ 10 địa danh thật (người dùng 18/11/2026). Thay 8 ô chung chung / trùng chủ đề
(nho × 3, cừu × 2, dê × 2, xương rồng × 2, táo × 2) bằng thắng cảnh thật vẽ theo ảnh. Ảnh = báo / trang du lịch
(Bing Images, KHÔNG Wikimedia), đã soát bằng mắt, chép sẵn vào provinces/ninh-thuan/ref/, credits.json ghi
"không rõ giấy phép, chỉ làm ảnh tham khảo". Giữ 2 tháp Chăm r1/s1 (Po Klong Garai, Po Rome) → 10 ô thật.
Ứng viên có ảnh nhưng không dùng (hết chỗ): đồi cát Nam Cương, biển Ninh Chữ."""

# tỉnh: [(id cũ, id mới, tên, cao, rộng, URL bài gốc, mô tả tiếng Anh)]
SWAP = {
    "ninh-thuan": [
        ("vuon-nho", "vuon-nho-thai-an", "Vườn nho Thái An", 18, 30,
         "https://huyennho.com/dia-chi-du-lich-vuon-nho-thai-an-ninh-thuan",
         "Thai An grape farm: long straight rows of grapevines on head-high wooden trellis posts, dense green leaf"
         " canopy on top and bunches of red grapes hanging under it, bare sandy soil aisles between the rows"),
        ("ruong-muoi-ca-na", "dong-muoi-ca-na", "Đồng muối Cà Ná", 16, 30,
         "https://toplist.vn/top-list/canh-dong-muoi-dep-nhat-viet-nam-13826.htm",
         "Ca Na salt field: a flat shallow brine pan like a mirror with rows of small bright-white conical salt"
         " mounds, a few workers in conical hats raking, dry brown-green mountains along the horizon"),
        ("lang-gom-bau-truc", "nha-trung-bay-bau-truc", "Nhà trưng bày gốm Bàu Trúc", 22, 30,
         "https://nvsk.vnanet.vn/bao-ton-va-phat-trien-nghe-lam-gom-cua-nguoi-cham-o-ninh-thuan-bai-1-tinh-hoa-nghe-gom-1-49162.vna",
         "the Bau Truc pottery showroom: a single-storey cream-yellow building with a low red tiled roof and a wide"
         " arched entrance, tall brown terracotta jars and vases displayed in front, pink bougainvillea flowers over"
         " the porch (no text on the sign)"),
        ("dong-cuu", "dong-cuu-an-hoa", "Đồng cừu An Hòa", 16, 30,
         "https://vinpearl.com/vi/dong-cuu-an-hoa-ninh-thuan-khanh-hoa",
         "An Hoa sheep field: a flock of white woolly sheep resting and grazing on a flat green grass plain,"
         " one dry leafless tree, low blue-grey mountains behind under a pale sky"),
        ("trai-de", "ga-thap-cham", "Ga Tháp Chàm", 20, 30,
         "https://walk.vn/ga-thap-cham-1/",
         "Thap Cham railway station: a low cream-white station building with a taller pointed Cham-tower-shaped"
         " central porch, red tiled roof edges, palm trees in front of the forecourt (no text on the sign)"),
        ("xuong-rong", "hai-dang-mui-dinh", "Hải đăng Mũi Dinh", 34, 24,
         "https://www.traveloka.com/vi-vn/explore/destination/hai-dang-mui-dinh/326467",
         "Mui Dinh lighthouse: a slim round grey stone lighthouse tower with a black lantern dome on top, standing"
         " on a headland of huge rounded yellow-brown granite boulders with green shrubs, blue sea behind"),
        ("ao-tom", "hang-rai", "Hang Rái", 18, 30,
         "https://ilaca.vn/kinh-nghiem-du-lich-hang-rai-ninh-thuan/",
         "Hang Rai ancient coral reef: a wide terrace of jagged pitted grey-brown fossil coral rock with small"
         " round tide pools, piled rough boulders behind, waves washing over the lower ledge at dusk"),
        ("vuon-tao", "vinh-hy", "Vịnh Vĩnh Hy", 20, 30,
         "https://blog.vexere.com/vinh-vinh-hy-ninh-thuan/",
         "Vinh Hy bay seen from above: a horseshoe of turquoise sea dotted with many small fishing boats and round"
         " floating fish-farm rafts, a fishing village of low red-roofed houses on the near shore, steep green"
         " mountains enclosing the bay"),
    ],
}
