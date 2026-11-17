"""Dựng hình riêng của một tỉnh từ các sheet Codex vẽ (nền magenta) theo spec.json.

python -I -X utf8 art-src/build_province.py ha-noi

Đọc art-src/provinces/<id>/spec.json + gen-<sheet>/generated.png, tách nền, thu nhỏ về kích thước
game (2x toạ độ logic), làm gọn kiểu pixel, đóng gói thành src/renderer/art/<id>.png và ghi
art-src/provinces/<id>/meta.json. Sau đó gộp meta của MỌI tỉnh thành src/renderer/art/index.js.
Ảnh xem nhanh: art-src/provinces/<id>/review.png.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I không tự thêm thư mục script

import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402
from scipy import ndimage  # noqa: E402

from build_atlas import SCALE, area_resize, biggest_parts, finish, key_magenta, pack  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PROV_DIR = ROOT / "art-src" / "provinces"
OUT_DIR = ROOT / "src" / "renderer" / "art"

# Làng rộng 425 logic (cửa sổ 850 px) thay vì 340: spec.json vẫn ghi w / h / x theo khung 340 cũ, lúc dựng thì giãn
# chiều rộng (và vị trí cảnh xa) theo WIDE. Hàng sau được cao thêm cùng tỉ lệ nhưng không quá BACK_MAX_H; hàng
# trước giữ trần chiều cao cũ để không che hàng sau nhiều hơn. Phải khớp W trong game.js.
WIDE = 425 / 340
BACK_MAX_H = 46


def cells_of(path, rows, cols):
    """cắt theo QUYỀN SỞ HỮU: mỗi mảng hình thuộc ô chứa tâm của nó (Codex hay vẽ lấn ranh giới ô vài px,
    cắt theo lưới cứng sẽ làm cụt chân nhà và để lại vạch thừa ở ô bên dưới)."""
    im = np.asarray(Image.open(path).convert("RGB")).astype(np.float32)
    H, W = im.shape[:2]
    rgb, alpha = key_magenta(im)
    lab, n = ndimage.label(alpha > 0.5)
    if n == 0:
        return {}
    idx = np.arange(1, n + 1)
    sizes = ndimage.sum(np.ones_like(lab), lab, idx)
    cents = ndimage.center_of_mass(np.ones_like(lab), lab, idx)
    owner = {}
    for k, (cy, cx), sz in zip(idx, cents, sizes):
        r = min(rows - 1, int(cy * rows / H))
        c = min(cols - 1, int(cx * cols / W))
        owner.setdefault(r * cols + c, []).append((k, sz))
    out = {}
    for cell, comps in owner.items():
        big = max(sz for _, sz in comps)
        keep = [k for k, sz in comps if sz >= big * 0.02]
        mask = np.isin(lab, keep)
        mask = ndimage.binary_dilation(mask, iterations=2)
        a = np.where(mask, alpha, 0)
        ys, xs = np.nonzero(a > 0.05)
        cy0, cy1, cx0, cx1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        out[cell] = (rgb[cy0:cy1, cx0:cx1], a[cy0:cy1, cx0:cx1])
    return out


def fit(crgb, ca, lh, lw):
    sh, sw = ca.shape
    th = round(lh * SCALE)
    tw = round(sw * th / sh)
    if tw > round(lw * SCALE):
        tw = round(lw * SCALE)
        th = round(sh * tw / sw)
    tw += tw % 2
    th += th % 2
    return area_resize(crgb, ca, tw, th)


def polish(col, aa, sat=1.18, con=1.10, edge=0.55):
    """Hậu kỳ cho sprite nhỏ (xem art_bible.py): thu nhỏ kiểu trung bình làm màu xỉn và nhoè viền, nên bù tương phản +
    độ bão hoà, giảm còn 24 màu, rồi tô viền trong 1 px tối màu mực để công trình tách khỏi nền."""
    solid = aa >= 0.5
    c = col.astype(np.float32)
    if solid.any():
        mean = c[solid].mean(0)
        c = mean + (c - mean) * con
        g = c.mean(-1, keepdims=True)
        c = g + (c - g) * sat
    im = finish(np.clip(c, 0, 255), aa)
    px = np.asarray(im)
    a = px[..., 3] > 0
    rgb = px[..., :3].astype(np.float32)
    rim = a & ~ndimage.binary_erosion(a, structure=np.ones((3, 3)), border_value=0)
    rgb[rim] = rgb[rim] * (1 - edge) + np.array(INK, np.float32) * edge
    return Image.fromarray(np.dstack([rgb.astype(np.uint8), (a * 255).astype(np.uint8)]), "RGBA")


INK = (42, 26, 20)  # màu viền: nâu đen, giống viền của ảnh style


def haze(col, hexcol, mix):
    target = np.array([int(hexcol[i:i + 2], 16) for i in (1, 3, 5)], np.float32)
    return col * (1 - mix) + target * mix


def build(pid):
    d = PROV_DIR / pid
    spec = json.loads((d / "spec.json").read_text(encoding="utf-8"))
    # chỉ nạp tấm được dùng: tấm mà mọi ô đã chuyển sang tấm vẽ theo ảnh (r*) thì không cần vẽ (vd tp-hcm/a)
    used = {x["sheet"] for x in spec["buildings"] + spec.get("backdrop", [])}
    sheets = {k: cells_of(d / f"gen-{k}" / "generated.png", *rc) for k, rc in spec["sheets"].items() if k in used}
    sprites = {}
    buildings, backdrop = [], []
    for b in spec["buildings"]:
        cell = sheets[b["sheet"]].get(b["cell"])
        if cell is None:
            print(f"warn: {b['id']} trống ô {b['sheet']}{b['cell']}")
            continue
        lh = b["h"] if b["row"] == "front" else min(b["h"] * WIDE, max(b["h"], BACK_MAX_H))
        col, aa = fit(*cell, lh, b["w"] * WIDE)
        key = f"{pid}/{b['id']}"
        sprites[key] = polish(col, aa)
        buildings.append({"key": key, "name": b["name"], "row": b["row"], "pos": b.get("pos")})
    for p in spec.get("backdrop", []):
        cell = sheets[p["sheet"]].get(p["cell"])
        if cell is None:
            print(f"warn: nền {p['id']} trống")
            continue
        col, aa = fit(*cell, p["h"], p["w"] * WIDE)
        col = haze(col, spec.get("haze", "#dde6ea"), spec.get("hazeMix", 0.35))
        key = f"{pid}/bg-{p['id']}"
        sprites[key] = finish(col, aa)
        backdrop.append({"key": key, "x": round(p["x"] * WIDE), "dy": p.get("dy", 0), "flip": p.get("flip", False)})
    atlas, frames = pack(sprites)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    atlas.save(OUT_DIR / f"{pid}.png", optimize=True)
    meta = {"img": f"art/{pid}.png", "frames": frames, "buildings": buildings, "backdrop": backdrop,
            "ground": spec.get("ground", {"type": "grass"})}
    (d / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    review(sprites, buildings, backdrop, d / "review.png")
    print(json.dumps({"province": pid, "buildings": len(buildings), "backdrop": len(backdrop), "atlas": atlas.size}))


def review(sprites, buildings, backdrop, path):
    """bảng xem nhanh 3x: hàng 1 công trình theo thứ tự xây, hàng 2 cảnh xa."""
    rows = [[b["key"] for b in buildings], [p["key"] for p in backdrop]]
    gap = 4
    ws = [sum(sprites[k].width + gap for k in r) for r in rows]
    hs = [max((sprites[k].height for k in r), default=0) for r in rows]
    W, H = max(ws) + gap, sum(hs) + gap * 3
    bg = Image.new("RGBA", (W, H), (159, 183, 201, 255))
    y = gap
    for r, h in zip(rows, hs):
        x = gap
        for k in r:
            im = sprites[k]
            bg.alpha_composite(im, (x, y + h - im.height))
            x += im.width + gap
        y += h + gap
    bg.resize((W * 3, H * 3), Image.NEAREST).save(path)


def write_index():
    allmeta = {}
    for m in sorted(PROV_DIR.glob("*/meta.json")):
        allmeta[m.parent.name] = json.loads(m.read_text(encoding="utf-8"))
    (OUT_DIR / "index.js").write_text(
        "// Tạo bởi art-src/build_province.py — hình riêng từng tỉnh (toạ độ ảnh ở 2x). Đừng sửa tay.\n"
        "window.PROVINCE_ART = " + json.dumps(allmeta, ensure_ascii=False, separators=(",", ":")) + ";\n",
        encoding="utf-8",
    )
    print(json.dumps({"index": sorted(allmeta)}))


if __name__ == "__main__":
    for pid in sys.argv[1:]:
        build(pid)
    write_index()
