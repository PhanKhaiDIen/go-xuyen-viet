"""DOT 4 "moi tinh it nhat 10 dia danh that" — thai-nguyen: thay 8 o chung chung (thep cuon, xuong can thep,
xe dap sinh vien, nha may che, ke sach, san van dong, khu cong nghiep, thung ong) bang thang canh that ve theo
anh bao / trang du lich (da soat bang mat, anh o ref/, credits ghi nguon that).
Khong tim duoc anh dung cho dap Thac Huong (chi ra anh ngap lut, gia co de) va toa nha Dai hoc Thai Nguyen
(anh co chu de len / anh ky tuc xa chung chung) -> bo."""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: let"
            " rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular"
            " crop, no straight cut edges, no postcard frame, no sky inside the shape.")

# tỉnh: [(id cũ, id mới, tên, cao, rộng, URL bài gốc, mô tả tiếng Anh)]
SWAP = {
    "thai-nguyen": [
        ("khu-cong-nghiep", "ho-nui-coc", "Hồ Núi Cốc", 24, 30,
         "https://infotravel-tour.com/san-pham/tour-du-lich-ho-nui-coc-thai-nguyen-dam-chim-trong-thien-nhien-xanh-tuoi/",
         "Nui Coc lake seen from above: calm pale blue-green water dotted with many small rounded islands"
         " covered in dark green forest, thin white morning mist drifting between the farther islands."
         + VIGNETTE),
        ("nha-may-che", "den-duom", "Đền Đuổm", 30, 26,
         "https://hanoimoi.vn/den-duom-diem-den-tam-linh-o-thai-nguyen-522318.html",
         "the old gate of Duom temple: a weathered grey three-arched stone gate darkened with moss, a small"
         " upper storey with curved roof corners and tiny pennant flags, huge old banyan trees shading it"
         " from behind (no text)"),
        ("xuong-can-thep", "chua-hang", "Chùa Hang (Kim Sơn Tự)", 26, 30,
         "https://chonthieng.com/dia-diem/chua-hang-kim-son-tu-thai-nguyen/",
         "Chua Hang pagoda hall: a broad Buddhist hall with two tiers of dark reddish-brown tiled roofs with"
         " upswept corners and cream-yellow walls, built right at the foot of a grey limestone karst cliff"
         " that rises directly behind the roof (no text)"),
        ("san-van-dong", "thac-mua-roi", "Thác Mưa Rơi (Thần Sa)", 34, 26,
         "https://kenh14.vn/tien-canh-duoi-chan-thac-mua-roi-hop-hon-du-khach-khi-den-thai-nguyen-20221203160632954.chn",
         "Mua Roi waterfall at Than Sa: many thin white water curtains falling down a tall dark rock cliff"
         " draped in green vines into a jade-green stream below, a small dirt road running along the water."
         + VIGNETTE),
        ("thep-cuon", "tnxp-915", "Khu di tích TNXP Đại đội 915 Gia Sàng", 20, 28,
         "https://vov.vn/xa-hoi/60-tnxp-dai-doi-915-cung-hy-sinh-khuc-trang-ca-bat-tu-giua-long-thanh-pho-thep-826071.vov",
         "the memorial of Youth Volunteer Company 915: a wide paved grey plaza with a memorial hall of two"
         " stacked red-brown tiled roofs on cream-coloured columns, flanked by two small square pavilions"
         " with the same curved tiled roofs (no text)"),
        ("xe-dap-sv", "nang-cong", "Tượng nàng Công chàng Cốc", 18, 22,
         "http://thainguyentourism.vn/vi/news/Tin-tuc/Khu-du-lich-ho-Nui-Coc-san-sang-but-pha-Mua-Du-lich-2026-1780.html",
         "the legend statues at Nui Coc lake resort: two large golden statues on a white stone pedestal at"
         " the water's edge — a seated young man playing a flute and a kneeling young woman listening —"
         " with green trees and the lake behind"),
        ("ke-sach", "quang-truong-vng", "Quảng trường Võ Nguyên Giáp", 14, 30,
         "https://taxibinhan.com/top-05-diem-den-yeu-thich-o-tinh-thai-nguyen-873.html",
         "Vo Nguyen Giap square in Thai Nguyen city: a wide flat plaza of pale grey paving with neat"
         " rectangles of bright green lawn and rows of small trimmed trees, a few taller city buildings far"
         " behind (no text)." + VIGNETTE),
        ("ong-mat", "hang-phuong-hoang", "Hang Phượng Hoàng — suối Mỏ Gà", 18, 28,
         "https://vonhai.thainguyen.vietnaminfo.net/vi/place/details/hang-phuong-hoang-suoi-mo-ga-9",
         "Mo Ga spring at Phuong Hoang cave: a clear turquoise pool among grey rocks at the foot of a dark"
         " cave mouth, a golden phoenix sculpture perched on the rocks, lush green foliage all around"
         " (no text)." + VIGNETTE),
    ],
}
