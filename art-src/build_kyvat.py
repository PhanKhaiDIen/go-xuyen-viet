"""Cắt các tấm kỷ vật Codex đã vẽ → src/renderer/kyvat.png + kyvat.js (window.KYVAT).

python -I -X utf8 art-src/build_kyvat.py
KYVAT = {img, frames {id: [x, y, w, h]} (2x), list [{id, name, prov, r}]}. Món chưa vẽ thì không có frame → game vẽ
hộp quà thay thế. Soát art-src/kyvat/review.png.
"""
import json
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from build_atlas import pack  # noqa: E402
from build_province import cells_of, fit, polish  # noqa: E402
from kyvat import ITEMS  # noqa: E402

SRC = HERE / "kyvat"
OUT = HERE.parent / "src" / "renderer"
SIZE = 20  # ô logic 20x20 (biểu tượng 22x22 trong bảng sưu tập)
N = 16


def main():
    sprites = {}
    for s in range((len(ITEMS) + N - 1) // N):
        png = SRC / f"gen-k{s + 1}" / "generated.png"
        if not png.exists():
            continue
        cells = cells_of(png, 4, 4)
        for i, it in enumerate(ITEMS[s * N:(s + 1) * N]):
            if i not in cells:
                print("THIẾU ô", f"k{s + 1}", i + 1, it[0])
                continue
            col, a = fit(*cells[i], SIZE, SIZE)
            sprites[it[0]] = polish(col, a)  # polish đã gồm finish (24 màu + viền mực)
    frames = {}
    if sprites:
        atlas, frames = pack(sprites)
        atlas.save(OUT / "kyvat.png")
        # bảng soát: nền tối, phóng 3 lần
        cols = 16
        rows = (len(sprites) + cols - 1) // cols
        rv = Image.new("RGBA", (cols * 44, rows * 44), (43, 33, 24, 255))
        for n, k in enumerate(x[0] for x in ITEMS if x[0] in sprites):
            im = sprites[k]
            rv.alpha_composite(im, ((n % cols) * 44 + (44 - im.width) // 2, (n // cols) * 44 + (44 - im.height) // 2))
        rv.resize((rv.width * 3, rv.height * 3), Image.NEAREST).save(SRC / "review.png")
    data = {"img": "kyvat.png" if sprites else None, "frames": frames,
            "list": [{"id": i, "name": n, "prov": p, "r": r} for i, n, p, r, _ in ITEMS]}
    (OUT / "kyvat.js").write_text("// SINH TỪ art-src/build_kyvat.py — đừng sửa tay\nwindow.KYVAT = "
                                  + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
    print(f"{len(sprites)}/{len(ITEMS)} món có hình")


if __name__ == "__main__":
    main()
