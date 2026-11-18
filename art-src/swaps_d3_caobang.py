"""DOT 3 "moi tinh it nhat 10 dia danh that" — cao-bang: thay 8 o chung chung (mon an, do vat, mon trung tinh khac)
bang thang canh that ve theo anh bao / trang du lich (da soat bang mat, anh o ref/, credits ghi nguon that).
Khong tim duoc anh dung cho deo Ma Phuc (chi ra anh duong deo chung chung, trung dang voi Khau Coc Cha) -> bo."""

# tỉnh: [(id cũ, id mới, tên, cao, rộng, URL bài gốc, mô tả tiếng Anh)]
SWAP = {
    "cao-bang": [
        ("lang-huong", "pac-bo", "Suối Lê-nin — Pác Bó", 30, 30,
         "https://dulichvietnam.com.vn/du-lich-khu-di-tich-pac-bo-cao-bang.html",
         "Lenin stream at Pac Bo: a wide calm stream of vivid jade-turquoise water between grey boulders, dense green"
         " jungle trees hanging over both banks and a low dark cliff behind (no text)"),
        ("cho-phien-cb", "nguom-ngao", "Động Ngườm Ngao", 32, 30,
         "https://vov2.vov.vn/van-hoa-giai-tri/dong-nguom-ngao-kiet-tac-cua-thien-nhien-32093.vov2",
         "the entrance of Nguom Ngao cave: a low wide dark cave mouth at the foot of a grey limestone cliff overgrown"
         " with green shrubs and hanging vines, a simple dirt path leading in (no text)"),
        ("lo-vit-quay", "khau-coc-cha", "Đèo Khau Cốc Chà", 40, 28,
         "https://vov.gov.vn/kham-pha-khau-coc-cha-con-deo-ky-vi-tu-ban-tay-con-nguoi-dtnew-599507",
         "Khau Coc Cha pass: a narrow grey road zigzagging in about fifteen tight stacked switchbacks straight up the"
         " face of one steep green mountain, low clouds along the ridge above"),
        ("cay-gao", "khuoi-ky", "Làng đá Khuổi Ky", 28, 30,
         "https://www.traveloka.com/vi-vn/explore/destination/gns-lang-da-khuoi-ky/218748",
         "a stone stilt house of Khuoi Ky village: a two-storey house with walls of stacked rough grey stones of many"
         " shades, a dark grey tiled gable roof, a wooden upper balcony, and a low stacked-stone fence in front"),
        ("be-tre", "quay-son", "Sông Quây Sơn", 14, 30,
         "https://mia.vn/cam-nang-du-lich/song-quay-son-cao-bang-16641",
         "the Quay Son river: a winding ribbon of jade-green water curving through flat golden rice fields, with small"
         " rounded green karst hills at the back"),
        ("vit-quay", "kim-dong", "Khu di tích Kim Đồng", 20, 28,
         "https://toplist.vn/top-list/dia-diem-du-lich-can-ghe-khi-den-cao-bang-2561.htm",
         "the Kim Dong memorial: a white stone stele on a stepped grey terrace in front of a long carved grey stone"
         " relief wall, red flower pots along the steps, forested mountain behind (no text)"),
        ("banh-cuon-trung", "thang-hen", "Hồ Thang Hen", 24, 30,
         "https://gody.vn/chau-a/viet-nam/cao-bang/ho-thang-hen",
         "Thang Hen lake: a pool of milky emerald-green water enclosed by steep grey-white limestone crags covered in"
         " green scrub, bare rock ledges reaching into the water"),
        ("ap-chao", "vinh-quy", "Đồi cỏ Vinh Quý", 18, 30,
         "https://www.thegioicombo.vn/tin-tuc/doi-co-chay-vinh-quy-ha-lang-cao-bang-ct2606.html",
         "the Vinh Quy grass hills: a cluster of smooth rounded hills completely covered in yellow-golden dry grass,"
         " overlapping like dunes under a pale sky, one thin walking path along a ridge"),
    ],
}
