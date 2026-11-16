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


def cells_of(path, rows, cols):
    im = np.asarray(Image.open(path).convert("RGB")).astype(np.float32)
    H, W = im.shape[:2]
    rgb, alpha = key_magenta(im)
    out = {}
    for i in range(rows * cols):
        r, c = divmod(i, cols)
        y0, y1 = round(r * H / rows), round((r + 1) * H / rows)
        x0, x1 = round(c * W / cols), round((c + 1) * W / cols)
        a = alpha[y0:y1, x0:x1].copy()
        mask = biggest_parts(a, 0.02)
        a[~ndimage.binary_dilation(mask, iterations=2)] = 0
        ys, xs = np.nonzero(a > 0.05)
        if len(ys) == 0:
            continue
        cy0, cy1, cx0, cx1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        out[i] = (rgb[y0:y1, x0:x1][cy0:cy1, cx0:cx1], a[cy0:cy1, cx0:cx1])
    return out


def fit(crgb, ca, lh, lw):
    sh, sw = ca.shape
    th = lh * SCALE
    tw = round(sw * th / sh)
    if tw > lw * SCALE:
        tw = lw * SCALE
        th = round(sh * tw / sw)
    tw += tw % 2
    th += th % 2
    return area_resize(crgb, ca, tw, th)


def haze(col, hexcol, mix):
    target = np.array([int(hexcol[i:i + 2], 16) for i in (1, 3, 5)], np.float32)
    return col * (1 - mix) + target * mix


def build(pid):
    d = PROV_DIR / pid
    spec = json.loads((d / "spec.json").read_text(encoding="utf-8"))
    sheets = {k: cells_of(d / f"gen-{k}" / "generated.png", *rc) for k, rc in spec["sheets"].items()}
    sprites = {}
    buildings, backdrop = [], []
    for b in spec["buildings"]:
        cell = sheets[b["sheet"]].get(b["cell"])
        if cell is None:
            print(f"warn: {b['id']} trống ô {b['sheet']}{b['cell']}")
            continue
        col, aa = fit(*cell, b["h"], b["w"])
        key = f"{pid}/{b['id']}"
        sprites[key] = finish(col, aa)
        buildings.append({"key": key, "name": b["name"], "row": b["row"], "pos": b.get("pos")})
    for p in spec.get("backdrop", []):
        cell = sheets[p["sheet"]].get(p["cell"])
        if cell is None:
            print(f"warn: nền {p['id']} trống")
            continue
        col, aa = fit(*cell, p["h"], p["w"])
        col = haze(col, spec.get("haze", "#dde6ea"), spec.get("hazeMix", 0.35))
        key = f"{pid}/bg-{p['id']}"
        sprites[key] = finish(col, aa)
        backdrop.append({"key": key, "x": p["x"], "dy": p.get("dy", 0), "flip": p.get("flip", False)})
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
