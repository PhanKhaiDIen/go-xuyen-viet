# -*- coding: utf-8 -*-
"""Dot 5: nang bac-lieu len >= 10 dia danh that ve theo anh.

Thay 4 o chung chung (nha nuoi yen, kho muoi, quan hai san tren san, cay dan
kim) bang 4 dia danh that co anh bao / trang du lich da soat bang mat
(ref/<id>.jpg, credits.json ghi "khong ro giay phep, chi lam anh tham khao").
Giu nguyen 7 o r* cu (tuong dai Chien thang, nha hat Cao Van Lau, Quan Am
Phat Dai, nha tho Tac Say, canh dong dien gio, thap co Vinh Hung, nha Cong tu)
-> tong 11.
Phong canh 1 o that: canh dong dien gio.
Tam linh 4 o: Quan Am Phat Dai, nha tho Tac Say, thap co Vinh Hung, chua Xiem Can.
Bo: Lang Ong Nam Hai, chua Ghositaram, Thien vien Truc Lam, chua Giac Hoa, den
tho Bac Ho (them o tam linh thu 5); dong ho mat troi Thai Duong (chi la khoi
gach do thap, kho nhan ra); bieu tuong ba dan toc (cung quang truong voi bieu
tuong dan kim + nha hat); vuon chim, Nha Mat, ho Nam (them phong canh).
Luu y: cay dan kim nho o hang truoc bi thay vi trung y voi bieu tuong dan kim.

python -I -X utf8 art-src/swap_landmarks.py swaps_d5_baclieu bac-lieu
"""

SWAP = {
    "bac-lieu": [
        ("nha-yen", "bieu-tuong-don-kim", "Biểu tượng cây đờn kìm", 44, 26,
         "https://mia.vn/cam-nang-du-lich/ghe-tham-quang-truong-hung-vuong-bac-lieu-16753",
         "Giant white stylized sculpture of a dan kim moon lute on Hung Vuong Square: a large open circular "
         "ring body standing upright with a very long slender fretted neck rising straight up to a curved "
         "headstock with two horizontal tuning pegs, thin strings down the middle, the ring nested in five "
         "big pointed lotus petals made of white curved bands, set in a low dark granite basin with small "
         "fountain jets (no text)."),
        ("kho-muoi", "khu-luu-niem-cao-van-lau", "Khu lưu niệm nhạc sĩ Cao Văn Lầu", 36, 30,
         "https://baovanhoa.vn/van-hoa/ve-mien-bien-man-say-dam-ban-tinh-ca-bat-hu-da-co-hoai-lang-83690.html",
         "Memorial of the tai tu music composer: a low curved semicircular hall with cream-white walls and "
         "a grey carved-stone parapet topped with small round bonsai trees, a tall smooth white stone stele "
         "with a rounded top rising from behind its center, a grey granite statue of a seated musician "
         "playing a moon lute on a stone pedestal in front of a grey relief wall at the left, wide grey "
         "granite steps at the base, dark plaques with gold trim (no text)."),
        ("quan-hai-san", "chua-xiem-can", "Chùa Xiêm Cán", 34, 30,
         "https://mia.vn/cam-nang-du-lich/chua-xiem-can-12883",
         "Khmer Theravada main hall seen from the side: a long hall on a high balustraded platform, cream-"
         "yellow walls behind a row of slim ornate orange-red columns, a steep three-tiered roof of red-"
         "orange tiles with golden gable boards and curling golden naga horns at every corner, a golden "
         "tiered spire on the ridge, a colorful painted panel on the front gable wall, a broad stair with "
         "naga railings and guardian lions, two sugar palms behind (no text)."),
        ("dan-kim", "tuong-dong-noc-nang", "Cụm tượng Đồng Nọc Nạng", 16, 30,
         "https://mia.vn/cam-nang-du-lich/14-toa-do-du-lich-bac-lieu-12367",
         "Historical monument: a long low polished pink granite plinth carrying a row of small statues all "
         "in one uniform orange-red terracotta color (solid clay sculptures only, no living figures) "
         "holding forked sticks and hoes in action poses, with terracotta haystacks, clay jars and a small wooden "
         "lookout frame at the left end, a dark bronze plaque on the plinth front, red brick paving in "
         "front, as a flat side-view elevation (no text)."),
    ],
}
