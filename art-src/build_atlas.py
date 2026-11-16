"""Cắt 2 sprite sheet do Codex vẽ, tách nền magenta, thu nhỏ về kích thước game
(gấp đôi toạ độ logic), làm gọn kiểu pixel và đóng gói thành src/renderer/sprites.png + sprites.js.

python -I -X utf8 art-src/build_atlas.py <buildings.png> <props.png> <villager.png>
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = Path(__file__).resolve().parent.parent
OUT_PNG = ROOT / "src" / "renderer" / "sprites.png"
OUT_JS = ROOT / "src" / "renderer" / "sprites.js"
REVIEW = ROOT / "art-src" / "review.png"

SCALE = 2  # sprite lưu ở 2x so với toạ độ logic của game

# (key, chiều cao logic, chiều rộng logic tối đa) theo thứ tự ô trong sheet
BUILDINGS = [
    ("nhatranh", 22, 30), ("nhangoi1", 20, 28), ("nhangoi2", 31, 28), ("nhangoi3", 42, 28),
    ("gieng", 17, 22), ("cayda", 33, 32), ("caphe", 25, 30), ("banhmi", 23, 28),
    ("vanphong", 38, 26), ("chua", 38, 30), ("thap", 48, 20), None,
]
PROPS = [
    ("denlong", 16, 10), ("chauhoa", 9, 9), ("ghenda", 6, 11), ("butre", 20, 12),
    ("hangrao", 8, 16), ("caymai", 16, 14), ("caydao", 17, 14), ("xedap", 9, 13),
    ("xemay", 10, 14), ("ga", 9, 9), ("meo", 7, 10), ("trau", 11, 15),
    ("lan", 13, 15), ("chest", 8, 9), ("chest_rare", 8, 9), None,
]


def key_magenta(rgb):
    """alpha theo khoảng cách tới magenta, rồi khử ánh hồng ở viền."""
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    # độ "magenta": r và b cao, g thấp
    mag = np.clip((np.minimum(r, b) - g) / 255.0, 0, 1)
    alpha = np.clip(1.0 - (mag - 0.35) / 0.4, 0, 1)
    # khử viền: kéo r, b về mức g ở pixel bán trong suốt
    out = rgb.copy()
    spill = (1 - alpha)[..., None]
    out[..., 0] = r - (r - np.minimum(r, g + 40)) * spill[..., 0]
    out[..., 2] = b - (b - np.minimum(b, g + 40)) * spill[..., 0]
    return out, alpha


def biggest_parts(alpha, min_frac=0.02):
    """giữ các mảng đủ lớn (bỏ bụi lẻ tẻ), trả về mask."""
    lab, n = ndimage.label(alpha > 0.5)
    if n == 0:
        return alpha > 0.5
    sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
    keep = [i + 1 for i, s in enumerate(sizes) if s >= sizes.max() * min_frac]
    return np.isin(lab, keep)


def area_resize(rgb, alpha, w, h):
    """thu nhỏ có nhân trước alpha (premultiplied) để viền không bị bẩn."""
    pre = np.dstack([rgb * alpha[..., None], alpha * 255]).astype(np.float32)
    chans = [np.asarray(Image.fromarray(pre[..., i]).resize((w, h), Image.BOX)) for i in range(4)]
    a = chans[3] / 255.0
    safe = np.maximum(a, 1e-4)[..., None]
    col = np.dstack(chans[:3]) / safe
    return np.clip(col, 0, 255), a


def finish(rgb, a):
    """alpha nhị phân + giảm màu nhẹ cho cảm giác pixel art sạch."""
    solid = a >= 0.5
    img = Image.fromarray(np.dstack([rgb.astype(np.uint8), (solid * 255).astype(np.uint8)]), "RGBA")
    q = img.convert("RGB").quantize(colors=24, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")
    out = np.dstack([np.asarray(q), (solid * 255).astype(np.uint8)])
    return Image.fromarray(out, "RGBA")


def slice_sheet(path, rows, cols, spec):
    im = np.asarray(Image.open(path).convert("RGB")).astype(np.float32)
    H, W = im.shape[:2]
    rgb, alpha = key_magenta(im)
    out = {}
    for i, item in enumerate(spec):
        if item is None:
            continue
        key, lh, lw = item
        r, c = divmod(i, cols)
        y0, y1 = round(r * H / rows), round((r + 1) * H / rows)
        x0, x1 = round(c * W / cols), round((c + 1) * W / cols)
        a = alpha[y0:y1, x0:x1].copy()
        mask = biggest_parts(a)
        a[~ndimage.binary_dilation(mask, iterations=2)] = 0
        ys, xs = np.nonzero(a > 0.05)
        if len(ys) == 0:
            print(f"warn: {key} trống")
            continue
        cy0, cy1, cx0, cx1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        crop_rgb = rgb[y0:y1, x0:x1][cy0:cy1, cx0:cx1]
        crop_a = a[cy0:cy1, cx0:cx1]
        sh, sw = crop_a.shape
        th = lh * SCALE
        tw = round(sw * th / sh)
        if tw > lw * SCALE:  # quá rộng thì co theo chiều rộng
            tw = lw * SCALE
            th = round(sh * tw / sw)
        tw += tw % 2
        th += th % 2
        col, aa = area_resize(crop_rgb, crop_a, tw, th)
        out[key] = finish(col, aa)
        edge = (ys.min() <= 1, xs.min() <= 1, ys.max() >= a.shape[0] - 2, xs.max() >= a.shape[1] - 2)
        if any(edge):
            print(f"warn: {key} chạm mép ô {edge}")
    return out


def pack(sprites):
    pad = 2
    items = sorted(sprites.items(), key=lambda kv: -kv[1].height)
    maxw = 512
    x = y = rowh = 0
    pos = {}
    for k, im in items:
        if x + im.width > maxw:
            x, y, rowh = 0, y + rowh + pad, 0
        pos[k] = (x, y)
        x += im.width + pad
        rowh = max(rowh, im.height)
    atlas = Image.new("RGBA", (maxw, y + rowh), (0, 0, 0, 0))
    frames = {}
    for k, im in items:
        px, py = pos[k]
        atlas.paste(im, (px, py))
        frames[k] = [px, py, im.width, im.height]
    return atlas, frames


def review(sprites):
    """bảng xem nhanh ở 4x trên nền sáng và tối."""
    order = [s[0] for s in BUILDINGS + PROPS if s] + [k for k in sprites if k.startswith(("vil_", "hat_")) and ("_" + SHIRTS[1][1:] in k or k.startswith("hat_"))]
    w = sum(sprites[k].width + 4 for k in order if k in sprites)
    h = max(im.height for im in sprites.values())
    sheet = Image.new("RGBA", (w, h * 2 + 6), (0, 0, 0, 0))
    bg = Image.new("RGBA", sheet.size, (207, 216, 227, 255))
    bg.paste((40, 44, 56, 255), (0, h + 6, w, h * 2 + 6))
    x = 0
    for k in order:
        if k not in sprites:
            continue
        im = sprites[k]
        bg.alpha_composite(im, (x, h - im.height))
        bg.alpha_composite(im, (x, h * 2 + 6 - im.height))
        x += im.width + 4
    bg = bg.resize((bg.width * 2, bg.height * 2), Image.NEAREST)
    bg.save(REVIEW)


# ---------------- CƯ DÂN ----------------
VIL_H = 13  # chiều cao logic của cư dân khi đứng
VIL_POSES = ["idle", "walk1", "walk2", "cheer", "work1", "work2", "sleep", None]
HATS = [("nonla", 1.0, 0.38), ("mubaohiem", 0.78, 0.5), ("noncoi", 0.8, 0.45), ("vuongmien", 0.55, 0.12)]
# màu áo trùng với SHIRTS trong game.js
SHIRTS = ["#e74c3c", "#3498db", "#27ae60", "#f39c12", "#9b59b6", "#16a085", "#e67e22", "#ecf0f1", "#ff6fa8"]


def shirt_mask(rgb):
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    return (g > 50) & (g > 1.45 * np.maximum(r, b))


def recolor(rgb, mask, hexcol):
    base = np.array([int(hexcol[i:i + 2], 16) for i in (1, 3, 5)], np.float32)
    lum = (rgb[..., 1] / 224.0)[..., None]  # áo gốc #00E000
    shade = np.where(lum <= 1, base * lum, base + (255 - base) * (lum - 1) * 2)
    out = rgb.copy()
    out[mask] = np.clip(shade, 0, 255)[mask]
    return out


def villager(path):
    im = np.asarray(Image.open(path).convert("RGB")).astype(np.float32)
    H, W = im.shape[:2]
    rows, cols = 3, 4
    rgb, alpha = key_magenta(im)
    cells = {}
    for i in range(12):
        r, c = divmod(i, cols)
        y0, y1 = round(r * H / rows), round((r + 1) * H / rows)
        x0, x1 = round(c * W / cols), round((c + 1) * W / cols)
        a = alpha[y0:y1, x0:x1].copy()
        mask = biggest_parts(a, 0.01)
        a[~ndimage.binary_dilation(mask, iterations=2)] = 0
        ys, xs = np.nonzero(a > 0.05)
        if len(ys) == 0:
            continue
        cy0, cy1, cx0, cx1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        cells[i] = (rgb[y0:y1, x0:x1][cy0:cy1, cx0:cx1], a[cy0:cy1, cx0:cx1], (x1 - x0) / 2 - cx0, cy0, a)
    # một tỉ lệ chung cho mọi tư thế, lấy theo dáng đứng
    idle_rgb, idle_a, _, _, _ = cells[0]
    k = VIL_H * SCALE / idle_a.shape[0]
    sprites, anchors = {}, {}

    def put(key, crgb, ca, ax, kk):
        th = max(2, round(ca.shape[0] * kk))
        tw = max(2, round(ca.shape[1] * kk))
        col, aa = area_resize(crgb, ca, tw, th)
        sprites[key] = finish(col, aa)
        anchors[key] = round(ax * tw / ca.shape[1])

    for i, pose in enumerate(VIL_POSES):
        if pose is None:
            continue
        crgb, ca, ax, _, _ = cells[i]
        m = shirt_mask(crgb)
        for sc in SHIRTS:
            put(f"vil_{pose}_{sc[1:]}", recolor(crgb, m, sc), ca, ax, k)

    def head(i):
        crgb, ca, ax, _, _ = cells[i]
        hh = int(ca.shape[0] * 0.42)
        ys, xs = np.nonzero(ca[:hh] > 0.5)
        return {"top": round(ca.shape[0] * k / SCALE, 2), "dx": round((xs.mean() - ax) * k / SCALE, 2), "h": round(hh * k / SCALE, 2)}

    meta = {"stand": head(0), "sleep": head(6), "hats": {}}
    for j, (hid, mult, sink) in enumerate(HATS):
        crgb, ca, ax, _, _ = cells[8 + j]
        put("hat_" + hid, crgb, ca, ca.shape[1] / 2, k * mult)
        meta["hats"][hid] = sink  # phần mũ trùm xuống đầu, theo tỉ lệ chiều cao đầu
    return sprites, anchors, meta


def main():
    b, p, v = sys.argv[1], sys.argv[2], sys.argv[3]
    sprites = {}
    sprites.update(slice_sheet(b, 3, 4, BUILDINGS))
    sprites.update(slice_sheet(p, 4, 4, PROPS))
    vs, anchors, vmeta = villager(v)
    sprites.update(vs)
    atlas, frames = pack(sprites)
    for kk, ax in anchors.items():
        frames[kk].append(ax)
    atlas.save(OUT_PNG, optimize=True)
    OUT_JS.write_text(
        "// Tạo bởi art-src/build_atlas.py từ sprite sheet do Codex vẽ. Toạ độ ở 2x.\n"
        "window.SPRITES = " + json.dumps({"img": "sprites.png", "frames": frames, "vil": vmeta}, separators=(",", ":")) + ";\n",
        encoding="utf-8",
    )
    review(sprites)
    print(json.dumps({"sprites": len(sprites), "atlas": atlas.size}))


if __name__ == "__main__":
    main()
