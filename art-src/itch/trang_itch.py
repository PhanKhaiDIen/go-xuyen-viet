"""Giao diện trang itch kiểu pixel: nền 2560×1440 (vẽ 640×360 rồi ×4), biển tiêu đề mục bằng phông Tiny5,
dải phân cách, và ảnh xem thử cả trang. Chạy: python -I art-src/itch/trang_itch.py <repo> docs/itch/trang"""
import math
import os
import random
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

REPO, OUT = sys.argv[1], sys.argv[2]
ITCH = f"{REPO}/docs/itch"
FONTS = f"{REPO}/src/renderer/fonts"
random.seed(5)


def hexc(h, a=255):
    return (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), a)


class Canvas:
    def __init__(self, w, h, bg=(0, 0, 0, 0)):
        self.im = Image.new("RGBA", (w, h), bg)
        self.d = ImageDraw.Draw(self.im)
        self.w, self.h = w, h

    def rect(self, x, y, w, h, c):
        if w > 0 and h > 0:
            self.d.rectangle([x, y, x + w - 1, y + h - 1], fill=hexc(c) if isinstance(c, str) else c)

    def put(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.im.putpixel((x, y), hexc(c) if isinstance(c, str) else c)

    def bitmap(self, rows, x, y, pal, flip=False):
        for j, row in enumerate(rows):
            row = row[::-1] if flip else row
            for i, ch in enumerate(row):
                if ch in pal:
                    self.put(x + i, y + j, pal[ch])


# =====================================================================================
# 1) NỀN TRANG 640×360 logic → 2560×1440
# =====================================================================================
W, H = 640, 360
BOT = "#78b84a"  # màu ruộng cuối ảnh = màu nền trang (Background color) để nối liền
c = Canvas(W, H)

# trời sáng: dải màu + chấm ô chuyển tiếp
SKY = [(0, "#4aaeec"), (16, "#55b4ee"), (30, "#62bbf0"), (44, "#70c3f2"), (56, "#80cbf4"), (68, "#91d3f6"),
       (78, "#a3dbf7"), (88, "#b5e3f9"), (98, "#c8ebfa"), (108, "#dbf3fc")]
for i, (y0, col) in enumerate(SKY):
    y1 = SKY[i + 1][0] if i + 1 < len(SKY) else 240
    c.rect(0, y0, W, y1 - y0, col)
    if i:
        for x in range(0, W, 2):
            c.put(x + (y0 // 2) % 2, y0, SKY[i - 1][1])
            if x % 4 == 0:
                c.put(x + 1, y0 + 1, SKY[i - 1][1])

# mặt trời góc trái
for r, col in ((20, "#fff3c0"), (15, "#ffe27a"), (11, "#ffd23f")):
    for y in range(-r, r + 1):
        for x in range(-r, r + 1):
            if x * x + y * y <= r * r and (r < 20 or (x + y) % 2 == 0):
                c.put(86 + x, 46 + y, col)

CLOUD = ["......######........", "....##########......", "..###############...", ".##################.", "####################",
         ".##################.", "...####....######..."]
for x, y, f in ((150, 22, 0), (8, 86, 1), (470, 30, 1), (560, 72, 0), (330, 12, 0), (250, 64, 1), (420, 96, 0)):
    for j, row in enumerate(CLOUD):
        row = row[::-1] if f else row
        for i, ch in enumerate(row):
            if ch == "#":
                c.put(x + i, y + j, "#ffffff" if j < 5 else "#dff2fb")

# cò trắng bay
BIRD = ["#.....#", ".##.##.", "...#..."]
for x, y in ((120, 60), (132, 54), (140, 66), (505, 70), (516, 63), (590, 52)):
    c.bitmap(BIRD, x, y, {"#": "#ffffff"})
    c.put(x + 3, y + 3, "#f0a020")


# núi đá vôi xa (dáng tháp, đỉnh tròn) 2 lớp
def karst(cx, top, w, base, col, lit, dk):
    for y in range(top, base):
        t = y - top
        half = min(w, 3 + int(math.sqrt(t * 6))) + max(0, (t - 20) // 4)
        c.rect(cx - half, y, half * 2, 1, col)
        c.rect(cx - half, y, max(1, half // 3), 1, lit)
        c.rect(cx + half - max(1, half // 4), y, max(1, half // 4), 1, dk)


for cx, top, w in ((20, 70, 12), (58, 52, 14), (100, 78, 11), (160, 60, 13), (250, 80, 10), (390, 72, 12),
                   (470, 56, 14), (520, 80, 10), (570, 60, 13), (618, 48, 14)):
    karst(cx, top, w, 160, "#9dc6d6", "#b9dbe6", "#86b3c5")
for cx, top, w in ((36, 96, 13), (128, 102, 12), (214, 108, 11), (430, 104, 12), (528, 92, 14), (600, 106, 12)):
    karst(cx, top, w, 166, "#6fae9a", "#8cc7b1", "#5b977f")

# đồi xanh gần
for y in range(126, 190):
    for x in range(W):
        h1 = 142 + 10 * math.sin(x / 47) + 6 * math.sin(x / 19 + 1)
        if y >= h1:
            c.put(x, y, "#5fa83f" if y > h1 + 2 else "#86c75a")

# ruộng bậc thang: các bậc cong, mép bờ sáng, nước lấp lánh
TERR = ["#9fd65a", "#8bca4c", "#b6e06a", "#7fbf45", "#a8da5e", "#93cf50", "#c3e679"]
y0 = 164
k = 0
while y0 < 336:
    hgt = 9 + k // 2
    col = TERR[k % len(TERR)]
    for x in range(W):
        off = round(4 * math.sin(x / (38 + k * 7) + k * 1.7))
        top = y0 + off
        c.rect(x, top, 1, hgt + 6, col)
        c.put(x, top, "#d9f29a")  # mép bờ sáng
        c.put(x, top + 1, "#5e9a35")  # bờ đất
        if (x * 7 + k * 13) % 23 == 0:
            c.put(x, top + 3 + (x % 3), "#e9f8c0")  # lúa non lấp lánh
    y0 += hgt
    k += 1
c.rect(0, 336, W, 24, BOT)
for x in range(0, W, 2):
    c.put(x, 336, TERR[(k - 1) % len(TERR)])

def cau(x, base, hgt):
    for y in range(base - hgt, base):
        c.put(x + (base - y) // 18, y, "#8a7a5a")
        c.put(x + 1 + (base - y) // 18, y, "#a8987a")
    tx, ty = x + hgt // 18, base - hgt
    for a in range(8):
        ang = a / 8 * math.pi * 2
        for t in range(1, 10):
            c.put(tx + round(math.cos(ang) * t), ty + round(math.sin(ang) * t * 0.6 + t * t * 0.04), "#3f8a30" if t > 5 else "#5aa83c")


cau(214, 200, 46)
cau(424, 206, 52)
cau(436, 204, 40)


# lũy tre hai bên mép cột nội dung (ô 120-200 & 440-520 logic là phần thấy được trên màn 1920)
def bamboo(x0, sgn, n, base, tall):
    for kk in range(n):
        x = x0 + sgn * kk * 4
        top = base - tall + (kk * 17) % 30
        lean = sgn * (1 + kk % 2)
        for y in range(top, base):
            xx = x + (lean * (base - y)) // 34
            c.rect(xx, y, 2, 1, "#3d8a32" if kk % 2 else "#4c9c3c")
            c.put(xx, y, "#6bbf4f")
            if (y - top) % 9 == 0:
                c.rect(xx - 1, y, 4, 1, "#2a5e22")
        tx = x + (lean * (base - top)) // 34
        for j in range(6):
            for side in (-1, 1):
                for t in range(8 - j):
                    c.put(tx + 1 + side * (t + 1), top + j * 5 + t // 2, "#7cc451" if t < 3 else "#4e9a38")




def village(name, x0, x1, dx, base):
    v = np.array(Image.open(f"{ITCH}/{name}.png").convert("RGBA").resize((425, 76), Image.NEAREST))
    sky = np.abs(v[..., :3].astype(int) - (191, 230, 247)).max(axis=2) < 10
    v[sky, 3] = 0
    part = Image.fromarray(v).crop((x0, 0, x1, 76))
    c.im.alpha_composite(part, (dx, base - 76))


village("anh-3-cho-phien-hoi-an", 0, 215, -8, 230)
village("anh-4-tet-ha-giang", 200, 425, 438, 230)
bamboo(178, 1, 3, 236, 150)
bamboo(462, -1, 3, 236, 150)
bamboo(6, 1, 4, 246, 130)
bamboo(634, -1, 4, 246, 130)

bg = c.im.resize((2560, 1440), Image.NEAREST)
bg.convert("RGB").save(f"{OUT}/itch-nen-pixel.png", optimize=True)

# =====================================================================================
# 2) BIỂN TIÊU ĐỀ MỤC (gỗ nổi khối như thanh HUD, chữ Tiny5 màu giấy) 150×18 logic → 600×72
# =====================================================================================
FT = {n: ImageFont.truetype(f"{FONTS}/tiny5-{n}.woff2", 10) for n in ("latin", "latin-ext", "vietnamese")}


VI = set(range(0x1EA0, 0x1EFA)) | {0x102, 0x103, 0x110, 0x111, 0x128, 0x129, 0x168, 0x169, 0x1A0, 0x1A1, 0x1AF, 0x1B0}


def font_for(ch):
    o = ord(ch)
    if o < 0x100:
        return FT["latin"]
    return FT["vietnamese"] if o in VI else FT["latin-ext"]


import unicodedata

MARK = {  # dấu pixel tự vẽ, đặt trên chữ hoa đủ cao (Tiny5 thu nhỏ chữ hoa có dấu)
    "̀": ["#.", ".#"], "́": [".#", "#."], "̉": ["##", ".#", "#."], "̃": [".#.#", "#.#."],
    "̂": [".#.", "#.#"], "̆": ["#..#", ".##."], "̣": ["#"],
}
CT = 10  # hàng đỉnh chữ hoa trong mặt nạ


def text_mask(s):
    m = Image.new("L", (len(s) * 9 + 4, 24), 0)
    d = ImageDraw.Draw(m)
    d.fontmode = "1"
    x = 1
    for ch in s:
        parts = unicodedata.normalize("NFD", ch)
        base, marks = parts[0], list(parts[1:])
        if "̛" in marks:  # móc Ơ Ư: dùng chữ có sẵn
            marks.remove("̛")
            base = {"O": "Ơ", "U": "Ư"}[base]
        f = font_for(base)
        d.text((x, CT - 2), base, font=f, fill=255)
        wch = round(f.getlength(base))
        cx = x + (wch - 1) // 2
        top = CT - 1
        for mk in sorted(marks, key=lambda k: k not in ("̂", "̆")):
            bm = MARK[mk]
            if mk == "̣":
                d.point((cx, CT + 8), fill=255)
                continue
            mw = len(bm[0])
            top -= len(bm) + 1
            for j, row in enumerate(bm):
                for i, c_ in enumerate(row):
                    if c_ == "#":
                        d.point((cx - (mw - 1) // 2 + i, top + 1 + j), fill=255)
        x += wch
    bb = m.getbbox()
    return m.crop((bb[0], 0, bb[2], 24)), bb


ICON = {
    "non": ["....##....", "...#oo#...", "..#oooo#..", ".#oooooo#.", "##########"],
    "ruong": [".########.", "#oooyyoooo#"[:10], "##########", "#ooo##ooo#", "#oooooooo#", "##########"],
    "tau": ["..####....", ".#oooo####", "##o##oooo#", "##########", ".#.#..#.#."],
    "khien": ["##########", "#oooooooo#", "#oo####oo#", ".#oooooo#.", "..#oooo#..", "...####..."],
    "cho": ["##########", "#r#r#r#r#r", "#oooooooo#", "#o#....#o#", "#o#....#o#"],
    "den": ["...##...", "..#rr#..", ".#rrrr#.", ".#rrrr#.", "..#rr#..", "...yy..."],
    "sao": ["...y...", "...y...", "yyyyyyy", ".yyyyy.", "..yyy..", ".yy.yy.", "y.....y"],
    "but": ["........##", "......##o#", "....##oo#.", "..##oo#...", ".#o##.....", "#y#......."],
}
IPAL = {"#": "#2a1408", "o": "#f0c040", "r": "#d8382c", "y": "#ffe27a"}


VTF = {n: ImageFont.truetype(f"{os.path.dirname(os.path.abspath(__file__))}/fonts/vt323-{n}.woff2", 54)
       for n in ("latin", "latin-ext", "vietnamese")}
VT_ASC = VTF["latin"].getmetrics()[0]


def vt_mask(text, size):
    """Mặt nạ chữ VT323 (ghép 3 tệp con theo dải mã), làm nét: ngưỡng alpha để mép vuông như pixel."""
    W_ = sum(round(VTF["latin"].getlength("M")) + 2 for _ in text) + 8
    m = Image.new("L", (W_, VT_ASC + VTF["latin"].getmetrics()[1] + 4), 0)
    d = ImageDraw.Draw(m)
    x = 0
    for ch in text:
        o = ord(ch)
        f = VTF["latin"] if o < 0x100 else (VTF["vietnamese"] if o in VI else VTF["latin-ext"])
        d.text((x, 0), ch, font=f, fill=255)
        x += round(f.getlength(ch))
    m = m.point(lambda v: 255 if v > 110 else 0)
    bb = m.getbbox()
    return m.crop((bb[0], 0, bb[2], m.height))


def sign(label, icon, name, color="#4a3826"):
    Wl, Hl = 150, 22
    s = Canvas(Wl, Hl)
    # gỗ: viền đen, nổi khối sáng trên-trái tối dưới-phải, vân gỗ
    s.rect(0, 1, Wl, Hl - 2, "#120c07")
    s.rect(1, 0, Wl - 2, Hl, "#120c07")
    s.rect(1, 1, Wl - 2, Hl - 2, color)
    s.rect(1, 1, Wl - 2, 1, "#6e5538")
    s.rect(1, 1, 1, Hl - 2, "#6e5538")
    s.rect(1, Hl - 2, Wl - 2, 1, "#22180f")
    s.rect(Wl - 2, 1, 1, Hl - 2, "#22180f")
    for y, x0, x1 in ((5, 30, 70), (11, 90, 140), (13, 12, 40), (7, 100, 120)):
        s.rect(x0, y, x1 - x0, 1, "#3e2e1e")
    # đinh hai đầu
    for x in (4, Wl - 6):
        s.rect(x, 9, 2, 2, "#c9b48a")
        s.put(x, 9, "#fff6de")
    # dải đỏ trái + biểu tượng
    s.rect(9, 4, 16, 13, "#120c07")
    s.rect(10, 5, 14, 11, "#c0392b")
    s.rect(10, 5, 14, 1, "#e8665d")
    rows = ICON[icon]
    s.bitmap(rows, 17 - len(rows[0]) // 2, 11 - len(rows) // 2, IPAL)
    # chữ: VT323 (cùng phông với chữ trên trang itch) vẽ ở độ phân giải thật, viền nét rồi bóng đen
    big = s.im.resize((Wl * 4, Hl * 4), Image.NEAREST)
    m = vt_mask(label, 54)
    x0 = 30 * 4 + (Wl * 4 - 36 * 4 - m.width) // 2
    y0 = 62 - VT_ASC  # đường chân chữ ở y = 62
    for dx, dy, col in ((4, 4, "#22180f"), (0, 0, "#fff3c4")):
        big.paste(Image.new("RGBA", m.size, hexc(col)), (x0 + dx, y0 + dy), m)
    big.save(f"{OUT}/muc-{name}.png", optimize=True)
    return big


SIGNS = [
    ("Đi khắp Việt Nam", "tau", "di-khap-viet-nam"),
    ("Sưu tầm & khám phá", "ruong", "suu-tam"),
    ("Chợ phiên & mùa lễ", "den", "cho-phien"),
    ("Khoe với bạn bè", "but", "khoe"),
    ("Quyền riêng tư", "khien", "rieng-tu"),
    ("Cài đặt", "non", "cai-dat"),
    ("Đây là bản demo", "cho", "ban-demo"),
    ("English", "non", "english"),
    ("Tiếng Việt", "sao", "tieng-viet"),
    ("Features", "tau", "en-features"),
    ("Privacy", "khien", "en-privacy"),
    ("Install", "cho", "en-install"),
    ("Feedback", "but", "en-feedback"),
]
signs = [sign(*a) for a in SIGNS]

# dải phân cách: hàng ngói âm dương nhỏ 150×6 → 600×24
dv = Canvas(150, 6)
for i in range(0, 150, 6):
    dv.rect(i, 0, 6, 6, "#120c07")
    dv.rect(i + 1, 1, 4, 4, "#c8582c")
    dv.rect(i + 1, 1, 4, 1, "#e88a5a")
    dv.rect(i + 1, 4, 4, 1, "#8e3a1c")
divider = dv.im.resize((600, 24), Image.NEAREST)
divider.save(f"{OUT}/phan-cach-ngoi.png")

# dải mái ngói vảy cá 175×10 → 700×40 (kiểu thanh phân cách trên trang Lancer Tactics)
mv = Canvas(175, 10)
mv.rect(0, 0, 175, 2, "#120c07")
mv.rect(0, 0, 175, 1, "#f0c040")  # bờ nóc vàng
for i in range(-4, 175, 8):
    for row, off in ((2, 0), (5, 4)):
        x = i + off
        mv.rect(x, row, 8, 5, "#120c07")
        mv.rect(x + 1, row, 6, 4, "#c8582c")
        mv.rect(x + 1, row, 2, 3, "#e88a5a")
        mv.rect(x + 6, row + 1, 1, 3, "#8e3a1c")
mv.rect(0, 9, 175, 1, "#120c07")
mv.im.resize((700, 40), Image.NEAREST).save(f"{OUT}/phan-cach-mai.png")

# =====================================================================================
# 3) XEM THỬ trang ở màn 1920×1080 (cuộn xuống ~1900 px)
# =====================================================================================
PH = 2000
pv = Image.new("RGBA", (1920, PH), hexc(BOT))
pv.alpha_composite(bg.crop((320, 0, 2240, 1440)), (0, 0))
d = ImageDraw.Draw(pv)
d.rectangle([0, 0, 1920, 40], fill=hexc("#ffffff"))
x0 = (1920 - 960) // 2
d.rectangle([x0, 60, x0 + 960, PH], fill=hexc("#fff6de"))
banner = Image.open(f"{ITCH}/itch-banner-pixel.png").convert("RGBA")
pv.alpha_composite(banner, (x0, 60))
# cột trái mô tả (≈ 600), cột phải ảnh chụp
y = 490
lines = lambda n, w=560: [d.rectangle([x0 + 30, yy, x0 + 30 + (w if i % 3 else w - 120), yy + 10], fill=hexc("#7a6448")) for i, yy in enumerate(range(y, y + n * 22, 22))]
for i, sg in enumerate(signs[:5]):
    pv.alpha_composite(sg, (x0 + 24, y))
    y += 90
    lines(4)
    y += 4 * 22 + 20
    if i in (1, 3):
        pv.alpha_composite(divider, (x0 + 24, y))
        y += 44
for i, n in enumerate(("anh-1-ha-noi", "anh-3-cho-phien-hoi-an", "anh-4-tet-ha-giang", "anh-2-da-nang-dem")):
    sc = Image.open(f"{ITCH}/{n}.png").convert("RGBA")
    sc = sc.resize((300, round(sc.height * 300 / sc.width)))
    pv.alpha_composite(sc, (x0 + 640, 490 + i * 120))
d.rectangle([x0 + 640, 990, x0 + 940, 1040], fill=hexc("#e8b04a"))
pv.convert("RGB").save(f"{OUT}/xem-trang-itch.jpg", quality=88)
pv.crop((0, 0, 1920, 1080)).convert("RGB").save(f"{OUT}/xem-trang-itch-man1.jpg", quality=88)
print("ok")
