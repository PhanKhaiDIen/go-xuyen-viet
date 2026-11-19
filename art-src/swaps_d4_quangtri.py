"""ĐỢT 4 "MỖI TỈNH ÍT NHẤT 10 ĐỊA DANH THẬT" — Quảng Trị (18/11/2026): tỉnh mới có 3 ô thật (cầu Hiền Lương,
cầu treo Đakrông, thành cổ Quảng Trị), thay 7 ô chung chung (cháo bột, bánh bột lọc, mũ tai bèo, loa kẽm,
hoa sim, xe đạp thồ, lối vào địa đạo generic) bằng thắng cảnh thật vẽ theo ảnh.

Dùng với swap_landmarks.py (cùng định dạng swaps_nhan_dien.py). Ảnh = URL bài báo / trang du lịch (tìm qua Bing,
không dùng Wikimedia vì đang bị chặn 429), ĐÃ SOÁT BẰNG MẮT và chép sẵn vào provinces/quang-tri/ref/ (không vào
git); credits.json ghi nguồn thật + "không rõ giấy phép, chỉ làm ảnh tham khảo".

Đã cân nhắc nhưng KHÔNG dùng: kỳ đài cột cờ Hiền Lương (trùng ô cột cờ bờ sông sẵn có), đảo Cồn Cỏ (đã có ô
đảo ngoài khơi, ảnh toàn cảnh biển không có khối rõ), cầu Thạch Hãn (ảnh tìm được đều chụp đêm / xa mờ).
"""

# tỉnh: [(id cũ, id mới, tên, cao, rộng, URL bài gốc, mô tả tiếng Anh)]
SWAP = {
    "quang-tri": [
        ("dia-dao", "vinh-moc", "Địa đạo Vịnh Mốc", 18, 28,
         "https://vietnam-shoreexcursions.com/vinh-moc-tunnels.html",
         "the entrance of Vinh Moc tunnels: a dark arched tunnel doorway set into a grassy earth mound, framed by"
         " tall weathered grey concrete slabs leaning like a palisade, worn reddish-brown brick steps leading down"
         " to it and green bamboo growing on the mound above (no text)"),
        ("chao-bot", "cho-dong-ha", "Chợ Đông Hà", 18, 28,
         "https://quangbinhtravel.vn/cho-dong-ha-tai-quang-tri.html",
         "Dong Ha central market: a long two-storey white market hall whose roofline is a row of tall pointed"
         " sail-shaped white gables edged with orange tile, a bigger central gable over the entrance, small square"
         " windows, and awnings of market stalls along the ground floor (no text)"),
        ("banh-bot-loc", "ben-tha-hoa", "Bến thả hoa sông Thạch Hãn", 14, 28,
         "https://vnanet.vn/vi/anh/anh-thoi-su-trong-nuoc-1014/di-tich-quoc-gia-dac-biet-thanh-co-quang-tri-4878769.html",
         "the flower-releasing memorial wharf on the Thach Han river bank: a small pavilion with layered red tiled"
         " roofs and white columns standing on a platform, wide grey stone terraced steps fanning down to the calm"
         " river edge, low trimmed green trees at both sides. Draw it as a free-standing vignette with an IRREGULAR"
         " ORGANIC OUTLINE against the magenta: let rocks, banks, trees or grass form the silhouette and taper off"
         " at both sides — NO rectangular crop, no straight cut edges, no postcard frame, no sky inside the shape."),
        ("mu-tai-beo", "gieng-gio-an", "Giếng cổ Gio An", 10, 22,
         "https://www.vietnamplus.vn/thiet-ke-gieng-co-gio-an-nghin-nam-tuoi-cua-nguoi-cham-co-gi-doc-dao-post1052714.vnp",
         "an ancient Cham well of Gio An: a low rounded wall of mossy dark basalt boulders on a slope, clear water"
         " pouring from flat stone slab spouts into a shallow stone-paved pool below, lush green ferns and plants"
         " growing between the wet rocks"),
        ("hoa-sim", "ta-con", "Sân bay Tà Cơn", 16, 30,
         "https://thuonghieucongluan.com.vn/quang-tri-tiep-nhan-may-bay-c-119-trung-bay-tai-san-bay-ta-con-o-khe-sanh-a212471.html",
         "Ta Con airfield relic at Khe Sanh: an old dark olive-green twin-rotor Chinook military helicopter parked"
         " on a flat grassy airstrip, green hills on the horizon. Draw it as a free-standing vignette with an"
         " IRREGULAR ORGANIC OUTLINE against the magenta: let rocks, banks, trees or grass form the silhouette and"
         " taper off at both sides — NO rectangular crop, no straight cut edges, no postcard frame, no sky inside"
         " the shape."),
        ("bo-doi-xe", "truong-son", "Nghĩa trang liệt sĩ Trường Sơn", 24, 26,
         "https://quangbinhtravel.vn/top-12-dia-diem-du-lich-quang-tri-nen-den-nhat.html",
         "Truong Son martyrs cemetery memorial: a pale grey stone monument shaped like a stylised flame or leaf"
         " with a sculpted relief group of three soldiers at its base, standing on a round stepped stone platform"
         " among tall dark pine trees. Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE"
         " against the magenta: let rocks, banks, trees or grass form the silhouette and taper off at both sides —"
         " NO rectangular crop, no straight cut edges, no postcard frame, no sky inside the shape."),
        ("nhan-dan-loa", "la-vang", "Tháp cổ La Vang", 26, 16,
         "https://grandart.vn/ve-voi-thanh-dia-la-vang-diem-dung-linh-thieng-cua-moi-nguoi-con-duc-me",
         "the old ruined bell tower of La Vang sanctuary: a tall square tower of weathered dark grey-brown brick"
         " with white mortar patches, tiers of arched openings on each face, slim corner pilasters and a small"
         " pointed tiled cap on top, bare and aged with no roof around it (no text)"),
    ],
}
