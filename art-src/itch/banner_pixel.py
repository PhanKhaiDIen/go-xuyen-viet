"""Banner itch 960×400 kiểu pixel. Chạy: python -I art-src/itch/banner_pixel.py docs/itch <thư mục ra>
Làng = sprite thật của game (ảnh làng Hà Nội 4× thu về 1×), chữ LÀNG GÕ kiểu logo pixel nổi khối có nón lá."""
import os
import random
import sys

import numpy as np
from PIL import Image, ImageDraw

D, OUT = sys.argv[1], sys.argv[2]
TALL = len(sys.argv) > 3 and sys.argv[3] == "cao"  # bản 960×540 kiểu key art (có ruộng + tàu)
W, H, S = (320, 180, 3) if TALL else (320, 134, 3)
VB = 142 if TALL else H - 8  # đáy dải làng
KD = 22 if TALL else 0  # núi lùi xuống theo
random.seed(11)
img = Image.new("RGBA", (W, H))
px = img.load()
d = ImageDraw.Draw(img)


def rect(x, y, w, h, c):
    if w > 0 and h > 0:
        d.rectangle([x, y, x + w - 1, y + h - 1], fill=c)


# ---------- trời: 5 dải màu, chỗ nối chấm ô (dither) ----------
BANDS = [(0, "#5aaee3"), (22, "#6dbbea"), (40, "#86c9ef"), (56, "#a3d7f2"), (70, "#c6e8f5")]
for i, (y0, c) in enumerate(BANDS):
    y1 = BANDS[i + 1][0] if i + 1 < len(BANDS) else H
    rect(0, y0, W, y1 - y0, c)
    if i:
        prev = BANDS[i - 1][1]
        for y in (y0, y0 + 1):
            for x in range(W):
                if (x + y) % 2 == (0 if y == y0 else 1) and (y == y0 or x % 4 == 1):
                    px[x, y] = Image.new("RGBA", (1, 1), prev).getpixel((0, 0))

# ---------- mặt trời + mây vẽ tay ----------
# (bỏ mặt trời: tranh chỗ với chữ)
CLOUD = ["....######......", "..##########....", ".#############..", "################", ".##############.", "....##....###..."]


def cloud(x, y, flip=False):
    for j, row in enumerate(CLOUD):
        row = row[::-1] if flip else row
        for i, ch in enumerate(row):
            if ch == "#":
                px[x + i, y + j] = (255, 255, 255, 255) if j < 4 else (214, 236, 247, 255)


cloud(14, 8); cloud(50, 30, True); cloud(262, 10); cloud(290, 36, True)

# ---------- núi đá vôi xa (2 lớp, dáng tháp đá Hạ Long / Tràng An) ----------
def karst(cx, top, w, base, col, lit):
    for y in range(top, base):
        t = y - top
        half = min(w, 2 + t // 1 if t < w - 2 else w) if t < 6 else w + (t - 6) // 6
        rect(cx - half, y, half * 2, 1, col)
        rect(cx - half, y, max(1, half // 3), 1, lit)


for cx, top, w in [(16, 48, 9), (40, 40, 8), (64, 54, 10), (150, 50, 8), (176, 44, 9), (236, 52, 9), (262, 42, 8), (300, 50, 10)]:
    karst(cx, top + KD, w, 90 + KD, "#9bbcc4", "#b6d2d8")
for cx, top, w in [(28, 60, 9), (92, 62, 11), (206, 60, 10), (284, 58, 10)]:
    karst(cx, top + KD, w, 92 + KD, "#79a596", "#94bbab")

# ---------- làng thật của game: ảnh làng Hà Nội (4×) thu về 1× ----------
v = Image.open(f"{D}/anh-1-ha-noi.png").convert("RGBA")
v = v.resize((v.width // 4, v.height // 4), Image.NEAREST)  # 425 × 76
a = np.array(v)
sky = np.abs(a[..., :3].astype(int) - (191, 230, 247)).max(axis=2) < 10
a[sky, 3] = 0
for yy in range(0, 45):
    for xx in range(250, 425):
        r_, g_, b_ = a[yy, xx, :3].astype(int)
        if a[yy, xx, 3] and r_ > 200 and g_ > 170:
            nb = a[max(0, yy - 1):yy + 2, max(0, xx - 1):xx + 2, 3]
            if (nb > 0).sum() <= 3:
                a[yy, xx, 3] = 0
v = Image.fromarray(a).crop((48, 0, 48 + W, v.height))
img.alpha_composite(v, (0, VB - v.height))

if TALL:
    # ruộng lúa trước làng + đường ray + tàu Thống Nhất
    TER = ["#9fd65a", "#8bca4c", "#b6e06a", "#7fbf45", "#a8da5e"]
    y0, k = VB, 0
    while y0 < H - 8:
        hgt = 5 + k
        for x in range(W):
            top = y0 + round(1.5 * __import__("math").sin(x / (23 + k * 9) + k))
            rect(x, top, 1, hgt + 3, TER[k % len(TER)])
            px[x, top] = (217, 242, 154, 255)
            if top + 1 < H:
                px[x, top + 1] = (94, 154, 53, 255)
        y0 += hgt
        k += 1
    TY = VB + 19  # mặt ray
    rect(0, TY, W, 2, "#6b5a4a"); rect(0, TY + 2, W, 1, "#3a2e24")
    for x in range(0, W, 4):
        rect(x, TY + 1, 2, 2, "#4a3a2c")
    rect(0, TY - 1, W, 1, "#b8b8c0")
    tx = int(os.environ.get("BANNER_TX", 150))  # khung GIF đặt vị trí tàu
    FR = int(os.environ.get("BANNER_F", 0))

    def car(x, loco=False):
        L = 30 if not loco else 26
        rect(x, TY - 12, L, 11, "#16243a")
        rect(x + 1, TY - 11, L - 2, 9, "#2f5fa8" if not loco else "#c0392b")
        rect(x + 1, TY - 11, L - 2, 1, "#6f9be0" if not loco else "#e8665d")
        rect(x + 1, TY - 5, L - 2, 1, "#f0c040")
        if loco:
            rect(x + 18, TY - 10, 6, 4, "#bfe6f7"); rect(x + 2, TY - 15, 6, 3, "#16243a")
        else:
            for wx in range(x + 3, x + L - 4, 5):
                rect(wx, TY - 9, 3, 3, "#bfe6f7")
        for wx in (x + 4, x + L - 8):
            rect(wx, TY - 2, 4, 2, "#16243a")
            rect(wx + 1 + FR % 2 * 2, TY - 2, 1, 1, "#8a9ab0")  # bánh xe quay

    for i in range(3):
        car(tx + i * 32)
    car(tx + 96, True)
    for i in range(4):  # khói bay lên, trôi về sau
        age = i + (FR % 4) / 4
        r = 2 + int(age)
        rect(tx + 101 - round(age * 6), TY - 17 - round(age * 3.5), r, r, (255, 255, 255, 230 - int(age * 45)))


# ---------- thanh taskbar Windows bên dưới: làng "ngồi trên taskbar" ----------
rect(0, H - 8, W, 8, "#1b2430"); rect(0, H - 8, W, 1, "#2c3a4a")
rect(3, H - 6, 5, 4, "#4aa3ff")
for i in range(5):
    rect(12 + i * 9, H - 6, 6, 4, "#3a4a5c")
rect(12, H - 6, 6, 4, "#5c7085")
# biểu tượng nón lá GÕ đang chạy trên taskbar (gạch chân sáng = đang mở)
rect(58, H - 6, 6, 4, "#e8b04a"); rect(60, H - 7, 2, 1, "#e8b04a"); rect(58, H - 1, 6, 1, "#7fc3ff")
for i, w in enumerate((3, 2, 4)):
    rect(W - 22 + i * 6, H - 5, w, 2, "#9fb0c0")

# ---------- lũy tre hai mép (vẽ tay) ----------
def bamboo_old(x0, flip):
    for k in range(5):
        x = x0 + (k * 5 if not flip else -k * 5)
        top = 30 + (k * 13) % 22
        lean = (k % 3) - 1
        for y in range(top, H - 8):
            xx = x + (lean * (H - 8 - y)) // 40
            c = "#4f9a3a" if k % 2 else "#3f8530"
            rect(xx, y, 2, 1, c)
            if (y - top) % 9 == 0:
                rect(xx - 1, y, 4, 1, "#2e6624")
            if (y - top) % 7 == 3 and y < H - 30:  # lá
                dx = 1 if (y // 7 + k) % 2 else -1
                for t in range(6):
                    px_x = xx + 1 + dx * (t + 1)
                    if 0 <= px_x < W:
                        px[px_x, y + t // 2] = (96, 168, 64, 255) if t < 4 else (70, 140, 48, 255)


def bamboo(x0, flip):
    sgn = -1 if flip else 1
    stalks = [(0, 26), (5, 18), (10, 34), (14, 24), (19, 40), (23, 30)]
    for k, (dx, top) in enumerate(stalks):
        x = x0 + sgn * dx
        lean = sgn * (1 if k % 2 else 2)
        for y in range(top, H - 8):
            xx = x + (lean * (H - 8 - y)) // 30
            rect(xx, y, 3, 1, "#3d8a32" if k % 2 else "#4c9c3c")
            rect(xx, y, 1, 1, "#6bbf4f")
            if (y - top) % 10 == 0:
                rect(xx - 1, y, 5, 1, "#2a5e22")
        # ngọn xoè + chùm lá dọc thân
        tx = x + (lean * (H - 8 - top)) // 30
        for j in range(5):
            for side in (-1, 1):
                for t in range(7 - j):
                    X, Y = tx + 1 + side * (t + 1), top + j * 5 + t // 2
                    if 0 <= X < W and Y < H - 10:
                        px[X, Y] = (110, 182, 70, 255) if t < 3 else (78, 148, 52, 255)


bamboo(1, False)
bamboo(W - 4, True)


# ---------- chữ LÀNG GÕ kiểu logo game pixel: nét dày, viền đen, mặt vàng 3 dải, khối nổi nâu ----------
C = 5  # 1 ô chữ = 5×5 điểm ảnh logic
G = {
    "L": ["##...", "##...", "##...", "##...", "##...", "#####", "#####"],
    "A": [".###.", "##.##", "##.##", "#####", "##.##", "##.##", "##.##"],
    "N": ["##..#", "###.#", "#####", "##.##", "##..#", "##..#", "##..#"],
    "G": [".####", "##...", "##...", "##.##", "##..#", "##..#", ".####"],
    "O": [".###.", "##.##", "##.##", "##.##", "##.##", "##.##", ".###."],
}
# dấu vẽ theo điểm ảnh logic (nét 3 điểm)
GRAVE = ["###.....", ".####...", "...####.", ".....###"]
TILDE = ["..###.......###", ".#####.....###.", "###.####..###..", "##....######...", "##.....####...."]
WORD = ["L", "A", "N", "G", " ", "G", "O"]
GAP, SP = 4, 14
tw = sum(SP if ch == " " else len(G[ch][0]) * C + GAP for ch in WORD) - GAP
M = np.zeros((H, W), bool)
ox, oy = (W - tw) // 2 - 2, 26
x = ox
pos = {}
for i, ch in enumerate(WORD):
    if ch == " ":
        x += SP
        continue
    bob = (0, -2, 0, -1, 0, -2, 0)[i]
    for j, row in enumerate(G[ch]):
        for k, c in enumerate(row):
            if c == "#":
                M[oy + bob + j * C: oy + bob + (j + 1) * C, x + k * C: x + (k + 1) * C] = True
    pos[i] = (x, oy + bob)
    x += len(G[ch][0]) * C + GAP


def stamp(bm, X, Y):
    for j, row in enumerate(bm):
        for k, c in enumerate(row):
            if c == "#":
                M[Y + j, X + k] = True


ML = M.copy()
M = np.zeros_like(ML)
ax, ay = pos[1]; stamp(GRAVE, ax + 9, ay - 11)
gx, gy = pos[6]; stamp(TILDE, gx + 5, gy - 12)
MA = M
M = ML | MA


def shift(a, dx, dy):
    b = np.zeros_like(a)
    b[max(dy, 0):H + min(dy, 0), max(dx, 0):W + min(dx, 0)] = a[max(-dy, 0):H - max(dy, 0), max(-dx, 0):W - max(dx, 0)]
    return b


E = np.zeros_like(M)
for k in range(1, 5):
    E |= shift(ML, 0, k) | shift(ML, 1, k) if k > 2 else shift(ML, 0, k)
E |= shift(MA, 0, 1) | shift(MA, 0, 2)
E &= ~M
A_ = M | E
O_ = np.zeros_like(M)
for dx in (-1, 0, 1):
    for dy in (-1, 0, 1):
        O_ |= shift(A_, dx, dy)
O_ |= shift(A_, 0, 2) | shift(A_, 1, 2)  # bóng đậm hơn ở đáy
O_ &= ~A_

arr = np.array(img)
ys = np.arange(H)[:, None].repeat(W, axis=1)
rel = ys - oy


def paint(mask, col):
    arr[mask] = (*tuple(int(col[i:i + 2], 16) for i in (1, 3, 5)), 255)


paint(O_, "#2a1408")
paint(E & (shift(E, 0, -1) | ~shift(E, 0, 1)), "#7a3510")  # đáy khối
paint(E & shift(E, 0, -1) & shift(E, 0, 1), "#b5561a")
paint(E & ~shift(E, 0, 1), "#b5561a")
paint(E & ~shift(E, 0, -1), "#5e2a0c")
paint(M & (rel < 12), "#ffd84a")
paint(M & (rel >= 12) & (rel < 24), "#f6b51f")
paint(M & (rel >= 24), "#e08a12")
top = M & ~shift(M, 0, 1)
paint(top & (rel < 30), "#fff6c4")
paint(M & ~shift(M, 1, 0) & ~top, "#ffe98a")  # mép trái sáng
# vạch bóng chéo lấp lánh trên mỗi chữ
for i, (lx, ly) in pos.items():
    for t in range(4):
        X, Y = lx + 2 + t, ly + 6 - t
        if M[Y, X]:
            arr[Y, X] = (255, 255, 255, 255)
img = Image.fromarray(arr)
d = ImageDraw.Draw(img)
px = img.load()

# nón lá đội nghiêng trên chữ L
lx, ly = pos[0]
HAT = ["......##......", ".....#oo#.....", "....#oooo#....", "...#oo/ooo#...", "..#oooo/ooo#..", ".#oooooo/ooo#.", "##############"]
for j, row in enumerate(HAT):
    for i, c in enumerate(row):
        col = {"#": "#2a1408", "o": "#f6e2a2" if j < 4 else "#e3c070", "/": "#c49c54"}.get(c)
        if col:
            rect(lx - 9 + i * 2, ly - 15 + j * 2, 2, 2, col)
rect(lx - 9, ly - 1, 28, 1, "#7a3510")

big = img.resize((W * S, H * S), Image.NEAREST).crop((0, 0, 960, 540 if TALL else 400))
if os.environ.get("BANNER_FRAME"):  # khung GIF: lưu ảnh logic, ghép sau
    img.convert("RGB").save(os.environ["BANNER_FRAME"])
else:
    big.convert("RGB").save(f"{OUT}/itch-banner-pixel{'-cao' if TALL else ''}.png")
print(big.size, tw)
