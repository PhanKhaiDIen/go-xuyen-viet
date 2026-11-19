"""Cắt tấm gian chợ phiên Codex đã vẽ (art-src/cho/gen-c1/generated.png, lưới 2×2) → src/renderer/cho.png + cho.js.

python -I -X utf8 art-src/build_cho.py
window.CHO_ART = {img, frames {id: [x, y, w, h]} (2x)}. Thiếu ảnh thì game vẽ gian bằng code (drawStalls).
Soát art-src/cho/review.png.
"""
import json
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from build_atlas import pack  # noqa: E402
from build_province import cells_of, fit, polish  # noqa: E402

SRC = HERE / "cho"
OUT = HERE.parent / "src" / "renderer"
# (id, ô trong tấm, cao logic, rộng tối đa logic) — đáy gian = mép dưới canvas, đừng cao quá che hàng nhà trước
STALLS = [("doi", 0, 17, 24), ("ongdo", 1, 17, 24), ("dacsan", 2, 17, 24), ("hoa", 3, 13, 22)]


def main():
    png = SRC / "gen-c1" / "generated.png"
    if not png.exists():
        sys.exit("chưa có " + str(png))
    cells = cells_of(png, 2, 2)
    sprites = {}
    for sid, cell, h, w in STALLS:
        if cell not in cells:
            print("THIẾU ô", cell + 1, sid)
            continue
        col, a = fit(*cells[cell], h, w)
        sprites["cho_" + sid] = polish(col, a)
    atlas, frames = pack(sprites)
    atlas.save(OUT / "cho.png")
    rv = Image.new("RGBA", (sum(s.width + 8 for s in sprites.values()) + 8, max(s.height for s in sprites.values()) + 16),
                   (43, 33, 24, 255))
    x = 8
    for s in sprites.values():
        rv.alpha_composite(s, (x, rv.height - 8 - s.height))
        x += s.width + 8
    rv.resize((rv.width * 3, rv.height * 3), Image.NEAREST).save(SRC / "review.png")
    data = {"img": "cho.png", "frames": frames}
    (OUT / "cho.js").write_text("// SINH TỪ art-src/build_cho.py — đừng sửa tay\nwindow.CHO_ART = "
                                + json.dumps(data, separators=(",", ":")) + ";\n", encoding="utf-8")
    print({k: v.size for k, v in sprites.items()})


if __name__ == "__main__":
    main()
