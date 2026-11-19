# -*- coding: utf-8 -*-
"""Dot 5: nang ben-tre len >= 10 dia danh that ve theo anh.

Thay 5 o chung chung (xe loi, vuon dua, vuon cay giong, lo banh trang My Long,
xuong thach dua) bang 5 dia danh that co anh mia.vn da soat bang mat
(ref/<id>.jpg, credits.json ghi "khong ro giay phep, chi lam anh tham khao").
Giu nguyen 6 o r* cu (nha tho Cai Mon, Bao tang, den tho Nguyen Dinh Chieu,
Dao Dua con Phung, cho Cho Lach, nha bia Truong Vinh Ky) -> tong 11.
Phong canh 1 o: lang hoa kieng Cai Mon (hang back).
Tam linh 4 o: nha tho Cai Mon, den tho Nguyen Dinh Chieu, Dao Dua, nha tuong
niem khu luu niem Nguyen Thi Dinh (nha bia Truong Vinh Ky tinh la nha bia
tuong niem, khong phai noi tho).
Bo: cau Ham Luong (cung la cau day vang, da co Rach Mieu 2), lang mo Nguyen
Dinh Chieu (na na den tho da co), bien Thanh Phu / Binh Dai (anh dong nguoi
hoac hoang hon, them o phong canh), nha co Huynh Phu chi lay mat tien (anh co
nha bia nho che giua -> mo ta bo nha bia).
Luu y: canh xa da co "cau-rach-mieu" nho; o cong trinh la cau Rach Mieu 2
(khanh thanh 2025, cach cau cu 3,8 km) ve to, ro.

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_bentre ben-tre
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: "
            "let rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular "
            "crop, no straight cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside "
            "the shape.")

SWAP = {
    "ben-tre": [
        ("xe-loi", "nha-co-huynh-phu", "Nhà cổ Huỳnh Phủ", 22, 30,
         "https://mia.vn/cam-nang-du-lich/nha-co-huynh-phu-kien-truc-doc-dao-hon-tram-nam-tuoi-10969",
         "Century-old French-colonial villa of a Mekong landowner: a long single-storey house with cream-yellow "
         "plaster walls, a row of tall round-arched windows and doors along the front veranda behind a low "
         "white balustrade, a wide low hipped roof of faded red-brown clay tiles with a light grey ridge, small "
         "green bonsai shrubs in pots along the base, a red-brick tiled forecourt in front. Draw only the house "
         "(omit the small stele pavilion standing in front of it)."),
        ("vuon-dua", "nha-truyen-thong-dong-khoi", "Nhà truyền thống Đồng Khởi", 38, 30,
         "https://mia.vn/cam-nang-du-lich/khu-di-tich-dong-khoi-ben-tre-noi-ghi-dau-lich-su-hao-hung-10887",
         "Dong Khoi uprising memorial hall: a wide low white building shaped like a stepped truncated pyramid "
         "with steep sloping white walls, a small square white upper tier, and on top a huge glossy magenta-"
         "pink lotus-bud dome of overlapping pointed petals rising to a sharp tip; a red banner board over the "
         "glass entrance (no text), a short flight of grey steps, rows of conical trimmed cypress trees in "
         "white round planters lining the pale plaza in front."),
        ("vuon-cay-giong", "lang-hoa-kieng-cai-mon", "Làng hoa kiểng Cái Mơn", 22, 30,
         "https://mia.vn/cam-nang-du-lich/lang-hoa-kieng-cai-mon-dep-tu-thanh-pham-cho-den-cai-nghe-11457",
         "Cai Mon flower village nursery field: long raised beds of hundreds of potted orange and golden-yellow "
         "marigolds in neat converging rows on dark soil, narrow earth paths between them, a few tall coconut "
         "palms and a low line of green orchard trees and a small tin-roofed shed behind." + VIGNETTE),
        ("lo-banh-trang", "cau-rach-mieu-2", "Cầu Rạch Miễu 2", 30, 30,
         "https://mia.vn/cam-nang-du-lich/thong-tin-cau-rach-mieu-2-19136",
         "Cable-stayed bridge over the wide brown Tien river, as a flat side-view elevation: two tall slender "
         "pale grey concrete H-shaped pylons, each with a crossbeam just under the deck and one high near the "
         "top, dense fans of thin white stay cables spreading down both sides to a long straight dark-grey "
         "deck with light railings, the pylons standing on wide pale concrete pier caps in the water, low green "
         "coconut-lined banks at both ends." + VIGNETTE),
        ("xuong-thach-dua", "khu-luu-niem-nguyen-thi-dinh", "Khu lưu niệm Nữ tướng Nguyễn Thị Định", 32, 30,
         "https://mia.vn/cam-nang-du-lich/khu-luu-niem-nguyen-thi-dinh-noi-ghi-dau-cuoc-doi-vi-nu-tuong-dang-kinh-10506",
         "Memorial hall in traditional Vietnamese style seen straight from the front: two stacked tiers of "
         "orange-red tiled roofs with white-edged eaves and upturned curled white dragon-tail corners, a band "
         "of small pale green and gold ornamental panels between the tiers, a white-walled hall below with a "
         "front row of six round red lacquered columns and a dark open central doorway, a wide flight of grey "
         "stone steps across the front, round green bonsai trees in large dark pots at both sides."),
    ],
}
