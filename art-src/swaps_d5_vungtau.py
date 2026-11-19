# -*- coding: utf-8 -*-
"""Dot 5: nang ba-ria-vung-tau len >= 10 dia danh that ve theo anh.

Thay 4 o chung chung (nha lang chai, choi cuu ho, lau ca duoi, xe dap doi)
bang 4 dia danh that co anh bao / trang du lich da soat bang mat
(ref/<id>.jpg, credits.json ghi "khong ro giay phep, chi lam anh tham khao").
Giu nguyen 8 o r* cu (tuong Chua Kito Vua, hai dang Vung Tau, Thich Ca Phat
Dai, Niet Ban Tinh Xa, Bach Dinh, nha tu Con Dao, Nha Lon Long Son, Hon Ba)
-> tong 12.
Phong canh 1 o: Hon Ba (cau tau 914 la cong trinh ben, ve vignette).
Tam linh 4 o: tuong Chua Kito, Thich Ca Phat Dai, Niet Ban Tinh Xa, Nha Lon
Long Son -> khong them noi tho nao (bo dinh Thang Tam / lang ca Ong, nha tho
Vung Tau).
Bo: mui Nghinh Phong (them o phong canh), gian khoan / cang Cai Mep (da co o
gian khoan + canh xa cang Cai Mep), tram radar Nui Lon (khong co anh ro).

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_vungtau ba-ria-vung-tau
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: "
            "let rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular "
            "crop, no straight cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside "
            "the shape.")

SWAP = {
    "ba-ria-vung-tau": [
        ("nha-lang-chai", "dinh-chua-dao", "Dinh Chúa Đảo Côn Đảo", 24, 30,
         "https://mia.vn/cam-nang-du-lich/kham-pha-dinh-chua-dao-noi-bao-ton-gia-tri-lich-su-dan-toc-6847",
         "French-colonial governor's residence on Con Dao: a long single-storey house with warm yellow plaster "
         "walls, a wide two-tier hipped roof of faded red-brown clay tiles (a smaller raised upper roof over the "
         "middle), a deep front veranda of square yellow pillars with a low white-and-yellow balustrade and a "
         "short central flight of steps, round trimmed bonsai shrubs in big pots and a strip of yellow flowers "
         "along the front, a large tree with orange-red blossoms beside it."),
        ("choi-cuu-ho", "bao-tang-vu-khi-co", "Bảo tàng Vũ khí cổ Robert Taylor", 32, 26,
         "https://vinwonders.com/vi/wonderpedia/news/bao-tang-vu-khi-co-robert-taylor-vung-tau/",
         "Old two-storey French colonial villa housing an arms museum: cream-beige plaster facade with "
         "pilasters and moulded cornice bands, tall arched windows and doors fitted with dark brown wooden "
         "louvred shutters on both floors, a thin dark flat-hipped roof edge with a decorative frieze, a row of "
         "slender areca palms and potted orange flowers along the front, a small red flag on the roofline."),
        ("lau-ca-duoi", "cau-tau-914", "Cầu tàu 914 Côn Đảo", 18, 30,
         "https://mia.vn/cam-nang-du-lich/cau-tau-914-con-dao-chung-tich-lich-su-cua-nhung-anh-hung-dat-viet-6829",
         "Historic stone pier of Con Dao as a flat side-view elevation: a long low grey stone causeway with "
         "white-capped parapet walls running out over turquoise water, and at its landward end a tall slanted "
         "dark-red memorial stele shaped like a wedge (one vertical edge, one sloping edge) with a small dark "
         "plaque (no text), standing on a grey stone plinth, one wooden utility pole beside it." + VIGNETTE),
        ("xe-dap-doi", "tran-dia-phao-nui-lon", "Trận địa pháo Núi Lớn", 14, 28,
         "https://nguoiquansat.vn/toan-canh-tran-dia-phao-co-lon-nhat-dong-duong-tren-ngon-nui-cao-245m-di-tich-quoc-gia-luu-giu-nhieu-hien-vat-lich-su-hao-hung-173764.html",
         "Old French coastal artillery gun on Nui Lon hill, side view: a very long thick black cast-iron cannon "
         "barrel on a heavy dark green-black steel carriage with riveted side plates, mounted on a round "
         "rotating iron base set in a circular sunken pit with a low grey stone rim, mossy grey cobblestone "
         "paving around it and a small frangipani tree beside it."),
    ],
}
