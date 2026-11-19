# -*- coding: utf-8 -*-
"""Dot 5: nang ninh-binh len >= 10 dia danh that ve theo anh.

Thay 5 o chung chung (hang Trang An ve chung, ga ve chung, vuon chim Thung Nham,
cua dong Thien Ha, nha da Kim Son ve chung) bang 5 dia danh that co anh trang
du lich mia.vn / vnexpress da soat bang mat (ref/<id>.jpg, credits.json ghi
"khong ro giay phep, chi lam anh tham khao"). Giu nguyen 6 o r*/s* cu (thap Bai
Dinh, nha tho da Phat Diem, chua Bich Dong, den vua Dinh, cong thanh Hoa Lu,
Hang Mua) -> tong 11.
Phong canh 2 o: Hang Mua (giu), Trang An (hang back, thay hang Trang An cu).
Tam linh 4 o (giu, da kin tran): thap Bai Dinh, Phat Diem, Bich Dong, den vua Dinh.
Bo: phim truong Kong (da do bo nam 2019), thap Tu An / chua Bac pho co Hoa Lu va
nha tho Phuc Nhac (tam linh, het tran), tuong dai Dinh Tien Hoang quang truong
(khong tim duoc anh), nui Non Nuoc / Tam Coc / Van Long / Cuc Phuong (them phong
canh), cau Non Nuoc (khong co anh ro).

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_ninhbinh ninh-binh
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: "
            "let rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular "
            "crop, no straight cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside "
            "the shape.")

SWAP = {
    "ninh-binh": [
        ("hang-thuyen", "trang-an", "Danh thắng Tràng An", 30, 30,
         "https://mia.vn/cam-nang-du-lich/an-tuong-ve-dep-hung-vi-noi-quan-the-danh-thang-trang-an-2945",
         "Trang An scenery: a calm jade-green river winding between two or three steep, rounded limestone karst "
         "towers with sheer grey rock faces cloaked in dense dark-green jungle, a strip of bright green reeds "
         "and grass along the banks, a small low bamboo rowing sampan on the water, a thin wisp of white mist "
         "at the foot of the cliffs." + VIGNETTE),
        ("ga", "ga-ninh-binh", "Ga Ninh Bình", 24, 30,
         "https://mia.vn/cam-nang-du-lich/kham-pha-ga-ninh-binh-15659",
         "Ninh Binh railway station seen from the front: a long low hall with a wide shallow-pitched green metal "
         "roof, a raised central gable frontage with an exposed fan of light timber trusses over a tall glass "
         "entrance, dark grey stone-clad lower walls with a row of glass doors, white lettering sign bar on the "
         "roof ridge (no text), tall fan palms at one side and a grey paved forecourt."),
        ("thung-nham", "cho-rong", "Chợ Rồng Ninh Bình", 24, 30,
         "https://mia.vn/cam-nang-du-lich/kham-pha-cho-rong-ninh-binh-tu-a-den-z-3122",
         "Rong market hall: a wide two-storey concrete market building with a cream-yellow facade, long bands of "
         "dark windows and colourful shop sign boards along the upper floor, a flat roof edged with a red "
         "lettered sign frame (no text), approached by a short concrete footbridge with a dark green iron "
         "railing over the Van river, green trees at the sides."),
        ("dong-thien-ha", "pho-co-hoa-lu", "Phố cổ Hoa Lư", 24, 30,
         "https://mia.vn/cam-nang-du-lich/kham-pha-pho-co-hoa-lu-moi-toanh-giua-long-ninh-binh-8109",
         "Hoa Lu ancient town shophouse: a long single-storey building in Dai Viet style with a deep dark-brown "
         "tiled roof on heavy timber posts, dark olive-green walls and tall wooden double doors opening onto "
         "open shop fronts, many round silk lanterns in red, orange, yellow and green hanging under the eaves, "
         "potted chrysanthemums and wooden crates on a grey stone-paved walkway, a big shady tree beside it."),
        ("nha-da", "nha-da-ninh-van", "Nhà đá cổ Ninh Vân", 20, 28,
         "https://vnexpress.net/nha-da-tram-tuoi-doc-nhat-o-co-do-hoa-lu-3494456.html",
         "Century-old stone house of Ninh Van as a flat side-view elevation: a low one-storey traditional house "
         "with a red-orange clay tile roof with curled ridge ends, a front veranda of round pale-grey stone "
         "columns, dark wooden lattice doors behind, rough-cut grey limestone block walls and a carved stone "
         "window screen on the gable wing, a small stone lantern and potted bonsai on a stone-slab courtyard "
         "with grass between the slabs."),
    ],
}
