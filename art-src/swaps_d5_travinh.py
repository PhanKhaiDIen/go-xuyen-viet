# -*- coding: utf-8 -*-
"""Dot 5: nang tra-vinh len >= 10 dia danh that ve theo anh.

Thay 5 o hang back chung chung (nha van hoa phum soc, vuon dua sap, nhiet dien
ve chung, dam tom, cho Tra Vinh ve chung) bang 5 dia danh that co anh bao /
trang du lich da soat bang mat (ref/<id>.jpg, credits.json ghi "khong ro giay
phep, chi lam anh tham khao"). Giu nguyen 5 o r* cu (cong chua Hang, den tho
Bac Ho, Bao tang Van hoa Khmer, ao Ba Om, chua Ang) -> tong 10.
Phong canh 2 o: ao Ba Om (cu) + ke bien Ba Dong.
Tam linh 4 o: chua Hang + chua Ang + den tho Bac + nha tho Mac Bac.
Bo: cau Co Chien (chi co anh chup doc mat cau, anh cau Co Chien 2 la ban dung
3D), cho Tra Vinh / tuong dai Toan dan Chien thang (khong tim duoc anh),
chua Co / Phuoc Minh Cung / Thien vien Truc Lam (vuot tran 4 tam linh),
con Chim / rung ngap man Long Khanh (vuot tran 2 phong canh).

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_travinh tra-vinh
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE against the magenta: "
            "let rocks, banks, trees or grass form the silhouette and taper off at both sides — NO rectangular "
            "crop, no straight cut edges, no postcard frame, no sea horizon, no mountains behind, no sky inside "
            "the shape.")

SWAP = {
    "tra-vinh": [
        ("nha-van-hoa-phum", "nha-tho-mac-bac", "Nhà thờ Mặc Bắc", 40, 26,
         "https://mia.vn/cam-nang-du-lich/nha-tho-mac-bac-tra-vinh-18117",
         "Gothic-style Catholic church in salmon-orange plaster with white trim: twin square bell towers "
         "topped by tall pointed red-orange spires with small crosses, a central gable with a cross over a "
         "big white round rose window, rows of white arched windows, three arched entrance doors at the top "
         "of a wide grey stone stair, and a white statue of Christ on a blue globe on a pedestal in front "
         "(no text)."),
        ("vuon-dua-sap", "dien-gio-duyen-hai", "Điện gió Duyên Hải", 42, 26,
         "https://mia.vn/cam-nang-du-lich/du-lich-tra-vinh-12533",
         "Coastal wind farm: three tall slender white three-bladed wind turbines on white tubular towers "
         "standing in shallow brown-green tidal water, each on a small round concrete base, with a long low "
         "yellow-railed concrete service trestle running out to them." + VIGNETTE),
        ("nha-may-dien-duyen-hai", "nhiet-dien-duyen-hai", "Nhiệt điện Duyên Hải", 34, 30,
         "https://baodautu.vn/nhiet-dien-duyen-hai-kiem-soat-chat-moi-truong-d53981.html",
         "Coal power plant seen as a flat side-view elevation: a long wide block clad in bright blue metal "
         "panels, two taller open grey steel-frame boiler structures with blue roofs on top, and one tall "
         "round chimney striped in red and white bands rising behind, grey pipework and small white "
         "buildings at the base (no text)."),
        ("dam-tom-tv", "bien-ba-dong-ke", "Kè biển Ba Động", 16, 30,
         "https://mia.vn/cam-nang-du-lich/bien-ba-dong-ben-hang-duong-trai-dai-o-xu-tra-vinh-12188",
         "Ba Dong beach seawall: a long pale grey concrete promenade with a row of chunky stepped concrete "
         "wave-breaker blocks along its edge, a sloping paved revetment of dark grey hexagonal concrete "
         "tiles running down into shallow brown-ochre sea water with white foaming waves." + VIGNETTE),
        ("cho-tra-vinh", "dai-hoc-tra-vinh", "Đại học Trà Vinh", 24, 30,
         "https://www.sggp.org.vn/dai-hoc-tra-vinh-25-nam-dong-hanh-kien-tao-tuong-lai-post857393.html",
         "Tra Vinh University building painted bright lemon yellow: a three-storey block with a rounded "
         "corner tower, long rows of small square windows with white frames and a flat roof with a white "
         "parapet, a projecting yellow entrance porch with dark doors, green trees along the front "
         "(no text)."),
    ],
}
