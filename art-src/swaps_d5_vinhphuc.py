# -*- coding: utf-8 -*-
"""Dot 5: nang vinh-phuc len >= 10 dia danh that ve theo anh.

Thay 5 o hang back chung chung (den Mau ve chung, dai ngam canh go, tram
kiem lam, ben du thuyen chung, nha may o to chung) bang 5 dia danh that co
anh bao / trang du lich da soat bang mat (ref/<id>.jpg, credits.json ghi
"khong ro giay phep, chi lam anh tham khao"). Giu nguyen 6 o r*/s* cu (thap
Binh Son, thien vien Tay Thien, thac Bac, cap treo Tay Thien, thap chuong Tay
Thien, chua Thuong) -> tong 11.
Phong canh 2 o: thac Bac, ho Dai Lai (hang back).
Tam linh 4 o: thap Binh Son, thien vien Tay Thien, thap chuong, chua Thuong
(bo o "den Mau Tay Thien" ve chung vi da du 4).
Bo: nha tho da Tam Dao (co anh dep nhung se thanh o tam linh thu 5), nha
may Toyota (chi co anh day chuyen trong nha), quang truong Tam Dao (chu
TAM DAO lon, tinh la phong canh thu 3), quang truong / tuong dai Vinh Yen
(khong tim duoc anh).
Luu y: anh thap truyen hinh chup can tu duoi len (mo ta bo sung theo hinh
thuc te); anh cau Vinh Thinh chup tu tren cao doc truc cau.

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_vinhphuc vinh-phuc
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: "
            "let rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular "
            "crop, no straight cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside "
            "the shape.")

SWAP = {
    "vinh-phuc": [
        ("den-mau", "lau-dai-tam-dao", "Lâu đài Tam Đảo", 40, 26,
         "https://mia.vn/cam-nang-du-lich/du-lich-tam-dao-2-ngay-1-dem-15355",
         "European fairytale castle perched on a forested mountain ridge: a cream-beige stone building of three "
         "to four storeys with many tall arched windows and dark slate-grey steep mansard roofs with pointed "
         "dormers, at the left a tall square clock tower with a yellow-gold clock face and dark ornate upper "
         "storey topped by a very slender black needle spire, small turrets with conical grey caps; dense "
         "dark-green rainforest trees covering the slope below and wisps of white mist at the side (no text)."),
        ("vong-canh", "thap-truyen-hinh", "Tháp truyền hình Tam Đảo", 46, 16,
         "https://mia.vn/cam-nang-du-lich/du-lich-tam-dao-2-ngay-1-dem-15355",
         "Tall slender steel lattice TV transmission tower on the mountain summit, as a flat side-view "
         "elevation: four tapering legs of criss-crossed girders painted in alternating red and white bands, "
         "a square red-white railed observation platform two-thirds up, thin white antenna mast at the very "
         "top, at its foot a small weathered grey stone and concrete equipment house and green shrubs (no text)."),
        ("kiem-lam", "forest-in-the-sky", "Forest in the Sky (Flamingo Đại Lải)", 38, 30,
         "https://thoibaotaichinhvietnam.vn/toa-nha-xanh-nhat-hanh-tinh-forest-in-the-sky-gianh-giai-cong-trinh-xanh-chau-a-99130.html",
         "Famous green resort building, as a flat side-view elevation: a block of about ten white concrete "
         "storeys stepped back in terraces, every balcony and the whole facade overflowing with hanging "
         "green plants and small trees so the building looks like a vertical forest, slim white vertical "
         "fins between the units, a flat white rooftop with a small red sign box (no text), low dark solar-"
         "panel roofed pavilion and tropical palms at its foot."),
        ("ben-dai-lai", "ho-dai-lai", "Hồ Đại Lải", 22, 30,
         "https://mia.vn/cam-nang-du-lich/du-lich-dai-lai-ve-mien-xanh-thien-nhien-chan-hoa-giua-nui-doi-12164",
         "Dai Lai lake island, as a flat side-view elevation: a low wooded green island in calm blue-grey "
         "lake water, dense round dark-green trees and a few pale grass lawns, two low dark-grey hipped-roof "
         "resort pavilions near the shore, a small curling red-orange water slide at one end, a long thin "
         "wooden jetty reaching out on the water and a red tourist boat moored beside it." + VIGNETTE),
        ("nha-may-oto", "cau-vinh-thinh", "Cầu Vĩnh Thịnh", 22, 30,
         "https://vtcnews.vn/chiem-nguong-cay-cau-vuot-song-dai-nhat-viet-nam-tu-tren-cao-ar783128.html",
         "Very long road bridge over the wide brown-grey Red River, as a flat side-view elevation: a straight "
         "flat pale grey concrete box-girder deck with thin white railings and a few street lamps, resting on "
         "many evenly spaced slim grey concrete piers standing in the water, small brown sand barges on the "
         "river below, low green riverbanks with bamboo clumps at both ends (no text)." + VIGNETTE),
    ],
}
