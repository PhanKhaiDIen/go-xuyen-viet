# -*- coding: utf-8 -*-
"""Dot 4: nang phu-yen len >= 10 dia danh that ve theo anh.

Thay 6 o chung chung (doi hoa vang, canh dong Tuy Hoa, cau song Da Rang ve
chung, be nuoi ca, choi canh dam, cot da luc giac trung Ganh Da Dia) bang 6
cong trinh that co anh bao / trang du lich da soat bang mat (ref/<id>.jpg co
san, credits.json ghi "khong ro giay phep, chi lam anh tham khao"). Giu nguyen
4 o r*/s* cu (thap Nhan, nui Da Bia, nha tho Mang Lang, Ganh Da Dia) -> tong 10.
Phong canh van 2 o (nui Da Bia, Ganh Da Dia), khong them.
Tam linh sau swap: thap Nhan, nha tho Mang Lang, chua Thanh Luong, den tho
Bac Ho = 4 (<= 4) -> bo chua Tu Quang (Da Trang).

python -I -X utf8 art-src/swap_landmarks.py swaps_d4_phuyen phu-yen
"""

SWAP = {
    "phu-yen": [
        ("canh-dong-tuy-hoa", "hai-dang-dai-lanh", "Hải đăng Đại Lãnh (Mũi Điện)", 40, 18,
         "https://mia.vn/cam-nang-du-lich/den-hai-dang-dai-lanh-don-binh-minh-tuyet-dep-moi-som-mai-9847",
         "Dai Lanh lighthouse on Mui Dien cape: a slender round white masonry tower with a dark grey lantern "
         "room and railed gallery on top, standing on a green hilltop of rounded tan granite boulders, a white "
         "railed footpath climbing the slope and a small low white keeper's house beside the tower base."),
        ("doi-hoa-vang", "thap-nghinh-phong", "Tháp Nghinh Phong", 44, 24,
         "https://mia.vn/cam-nang-du-lich/chiem-nguong-thap-nghinh-phong-doc-dao-giua-long-phu-yen-9476",
         "Nghinh Phong tower, Tuy Hoa: a very tall pale grey stone spire split down the middle by a narrow "
         "slit, built from many stacked rectangular columns that step down in height like a stone staircase "
         "on both sides, rising from a wide plaza of grey hexagonal basalt-like stepped blocks (no text)."),
        ("cau-da-rang", "cau-da-rang-cu", "Cầu Đà Rằng (cầu sắt cũ)", 18, 30,
         "https://mia.vn/cam-nang-du-lich/cau-da-rang-phu-yen-dau-an-lich-su-thoi-phap-thuoc-1936",
         "Old Da Rang railway bridge from the French era: a long row of white-painted steel truss spans with "
         "diagonal X lattice, resting on heavy square grey concrete piers standing in a wide calm blue river, "
         "a low concrete road deck with railings running alongside (no text)."),
        ("be-ca-vinh", "chua-thanh-luong", "Chùa Thanh Lương (chùa san hô)", 28, 30,
         "https://mia.vn/cam-nang-du-lich/chua-thanh-luong-phu-yen-net-kien-truc-doc-dao-tu-san-ho-va-gao-dua-2171",
         "Thanh Luong pagoda main hall: walls and columns encrusted with pale grey-white coral stone, a two-tier "
         "dark grey tiled roof with sharply upturned curling eaves, red lanterns and round gold dragon medallions "
         "on the facade, wide stone steps with yellow lion statues, a stone incense urn and lanterns in front "
         "(no text)."),
        ("choi-dam", "den-tho-bac-ho", "Đền thờ Bác Hồ (Sơn Hòa)", 24, 30,
         "https://mia.vn/cam-nang-du-lich/nha-tho-bac-ho-phu-yen-dia-diem-tuong-nho-vi-cha-gia-dan-toc-dac-biet-xu-nau-2228",
         "Memorial house of Uncle Ho in Son Hoa: a long low dark-brown wooden hall raised on a stone base, a "
         "big hipped roof of brown tiles with a small gable at the ridge, wooden railings and a wide brick-red "
         "staircase in front, green trees and a red flag pole beside it (no text)."),
        ("da-luc-giac", "dap-dong-cam", "Đập Đồng Cam", 20, 26,
         "https://vinpearl.com/vi/dap-dong-cam-phu-yen-dak-lak",
         "Dong Cam dam built by the French in 1932: a massive dark grey rubble-stone masonry pier stepped at "
         "the top with a thin metal railing and ladder, beside it a low curved weir with white water pouring "
         "over into a short strip of muddy yellow-brown water at its foot; structure only, no hills or sky."),
    ],
}
