# -*- coding: utf-8 -*-
"""Dot 4: nang ha-giang len >= 10 dia danh that ve theo anh.

Thay 6 o bang 6 dia danh that co anh bao / trang du lich da soat bang mat
(ref/<id>.jpg, credits.json ghi "khong ro giay phep, chi lam anh tham khao"):
deo Ma Pi Leng (o cu ve theo mo ta -> thay bang anh that), hem Tu San,
nha cua Pao, cho co Dong Van, moc Km0, tuong dai TNXP mo duong Hanh Phuc.
Giu nguyen 4 o r*/s* cu (dinh thu ho Vuong, pho co Dong Van, nui doi Co Tien,
cot co Lung Cu) -> tong 10. Phong canh dung 2 o (Ma Pi Leng + Tu San), ca hai
o hang back theo yeu cau nguoi dung; con lai la cong trinh. Tam linh: 0.
Bo cong troi Quan Ba (anh bao chi co bien may / nui, khong co cong that)
va doc Tham Ma (vuot tran 2 o phong canh).

python -I -X utf8 art-src/swap_landmarks.py swaps_d4_hagiang ha-giang
"""

VIGNETTE = (" Draw it as a free-standing vignette with an IRREGULAR ORGANIC OUTLINE "
            "against the magenta: let rocks, banks, trees or grass form the silhouette "
            "and taper off at both sides — NO rectangular crop, no straight cut edges, "
            "no postcard frame, no sky inside the shape.")

SWAP = {
    "ha-giang": [
        ("deo-ma-pi-leng", "ma-pi-leng", "Đèo Mã Pí Lèng", 36, 30,
         "https://mia.vn/cam-nang-du-lich/bo-tui-kinh-nghiem-chinh-phuc-deo-ma-pi-leng-ngay-trong-tam-tay-3729",
         "Aerial view of the Ma Pi Leng pass viewpoint: a narrow rocky promontory with a small "
         "dirt path jutting out high above a deep canyon, the pale jade Nho Que river bending far "
         "below between towering dark mountain walls." + VIGNETTE),
        ("cho-ngua", "hem-tu-san", "Hẻm Tu Sản", 44, 28,
         "https://baovanhoa.vn/diem-den/hem-tu-san-diem-den-khong-the-bo-qua-61468.html",
         "Deep river gorge seen from above: the wide jade-green Nho Que river narrowing into the "
         "sheer Tu San canyon between steep green-brown cliff slopes, a tiny tour boat leaving a "
         "long white wake on the water." + VIGNETTE),
        ("homestay", "nha-cua-pao", "Nhà của Pao", 26, 30,
         "https://mia.vn/cam-nang-du-lich/nha-cua-pao-khong-gian-my-mieu-buoc-ra-tu-dien-anh-10375",
         "Traditional Hmong rammed-earth house of the film 'Pao's story': ochre-yellow clay walls, "
         "two storeys with a dark wooden balcony running along the upper floor under a grey "
         "yin-yang tiled roof, stone-slab yard and low stone steps in front (no text)."),
        ("ruou-ngo", "cho-dong-van", "Chợ cổ Đồng Văn", 26, 30,
         "https://baovanhoa.vn/du-lich/co-mot-cho-phien-dong-van-xua-trong-ky-uc-190323.html",
         "Old Dong Van highland market: a massive brick market hall with a wide arched gateway on "
         "the right, old stone-and-tile houses behind, and a dense crowd of Hmong women in bright "
         "pink and green pleated skirts carrying bamboo baskets across the sunlit yard (no text)."
         + VIGNETTE),
        ("thang-co", "moc-km0", "Mốc Km0 Hà Giang", 18, 14,
         "https://mia.vn/cam-nang-du-lich/gioi-tre-do-xo-check-in-chay-may-tai-cot-moc-km-so-0-ha-giang-3407",
         "The kilometre-zero road marker of Ha Giang city: a short white concrete milestone with a "
         "rounded red-banded top, standing on a small square stone base beside a paved sidewalk "
         "with green trees behind (no text)."),
        ("truong-vung-cao", "tuong-dai-tnxp", "Tượng đài TNXP mở đường Hạnh Phúc", 40, 24,
         "https://baovanhoa.vn/du-lich/cum-tuong-dai-thanh-nien-xung-phong-mo-duong-hanh-phuc-duoc-cong-nhan-diem-du-lich-252812.html",
         "Grey stone memorial to the youth volunteers who carved the Happiness Road: a cluster of "
         "heroic carved figures raising picks and tools on top of a tall sculpted stone block with "
         "relief panels, seen from below against a bright sky (no text)."),
    ],
}
