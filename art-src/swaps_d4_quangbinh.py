"""DOT 4 "moi tinh it nhat 10 dia danh that" — quang-binh: thay 8 o chung chung (ruou, kayak, mu den tham hiem,
den pin ban do, nha ga chung, cau chung, doi cat generic, ben thuyen generic) bang thang canh that ve theo anh
bao / trang du lich (da soat bang mat, anh o ref/, credits ghi nguon that, khong ro giay phep — chi lam anh tham khao).
Dong Thien Duong bi bo: moi anh tim duoc deu chup trong hang toi, khong dung lam mau ve ngoai troi duoc."""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: let rocks,"
            " banks, trees or grass form the silhouette and taper off at both sides — NO rectangular crop, no straight"
            " cut edges, no postcard frame, no sky inside the shape.")

# tỉnh: [(id cũ, id mới, tên, cao, rộng, URL bài gốc, mô tả tiếng Anh)]
SWAP = {
    "quang-binh": [
        ("doi-cat", "doi-cat-quang-phu", "Đồi cát Quang Phú", 18, 30,
         "https://phuot3mien.com/doi-cat-quang-phu-dong-hoi.html",
         "the Quang Phu sand dunes: smooth pale cream-white sand dunes with a soft ridge line running diagonally,"
         " scattered footprints on the slope and a thin strip of green shrubs far behind." + VIGNETTE),
        ("ben-thuyen-phong-nha", "ben-song-son", "Bến thuyền sông Son", 16, 30,
         "https://baoquangtri.vn/van-hoa/202307/song-son-2210619/",
         "the Son river boat wharf at Phong Nha: a row of blue wooden tour boats with dark roofs moored side by side"
         " on calm green water, red flowering pot plants along the stone quay and low green hills behind." + VIGNETTE),
        ("cau-nhat-le", "cau-nhat-le-2", "Cầu Nhật Lệ 2", 24, 30,
         "https://topquangbinh.vn/dong-hoi-co-gi-choi-kinh-nghiem-di-choi-o-dong-hoi/",
         "Nhat Le 2 bridge at dusk: a cable-stayed bridge with one single tall A-shaped pylon in the middle and fans"
         " of thin cables down to a long straight deck over a wide river, lit with warm golden lights (no text)"),
        ("nha-ga-dong-hoi", "ga-dong-hoi", "Ga Đồng Hới", 20, 30,
         "https://quangbinhtravel.vn/ga-dong-hoi-danh-sach-cac-tau-chay-gio-tau.html",
         "Dong Hoi railway station: a two-storey rectangular station building with a pale blue upper floor, a white"
         " awning over the entrance, a red banner across the facade and small clipped trees in front (no text)"),
        ("kayak-hang", "bien-nhat-le", "Biển Nhật Lệ", 12, 30,
         "https://ticotravel.com.vn/bien-dong-hoi/",
         "Nhat Le beach: a long curve of flat white sand with lines of low foamy waves rolling in from a turquoise"
         " sea, a small thatched gazebo and a row of green coastal trees along the back edge." + VIGNETTE),
        ("ruou-ngu-vi", "me-suot", "Tượng đài Mẹ Suốt", 20, 14,
         "https://phongnhaexplorer.com/quang-tri/thong-tin-du-lich-quang-binh/ben-tuong-dai-suot-diem-den-khong-bo-qua-tai-dong-hoi.html",
         "the Me Suot monument in Dong Hoi: a grey carved stone statue of a standing woman ferry rower leaning back"
         " and holding a long oar, on a carved wave-shaped stone base over a dark plinth, by a riverside promenade"),
        ("quat-giay", "suoi-mooc", "Suối nước Moọc", 16, 30,
         "https://qbtravel.vn/khu-du-lich-suoi-nuoc-mooc-quang-binh/",
         "Mooc spring: a clear stream tumbling over big rounded grey-brown boulders into a deep turquoise-green pool,"
         " crossed by a low wooden plank footbridge, with thatched hut roofs and lush green trees around." + VIGNETTE),
        ("mu-bao-ho", "vung-chua", "Vũng Chùa - Đảo Yến", 14, 30,
         "https://sovaba.travel/blog/kham-pha-vung-chua-dao-yen",
         "Vung Chua bay with Yen island: a rounded green island rising from a calm two-tone blue sea, a pale sandy"
         " shallow in front and a band of low green coastal trees at the bottom." + VIGNETTE),
    ],
}
