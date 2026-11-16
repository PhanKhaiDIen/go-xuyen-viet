"""Sinh 4 prompt Codex (a, b, c = công trình; d = cảnh xa) và spec.json cho từng tỉnh từ file nội dung.

python -I -X utf8 art-src/make_prompts.py content_dbsh [tỉnh ...]

Sheet: a = hàng sau 0-8, b = hàng sau 9-12 + hàng trước 0-4, c = hàng trước 5-11 (2 ô trống), d = 9 cảnh xa.
Thứ tự xây: xen kẽ hàng trước / hàng sau từ giữa ra ngoài; công trình hàng sau ở giữa (index 6) xây CUỐI.
"""
import importlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

HEAD = """Create one image, 1536x1024 pixels, landscape.

A sprite sheet laid out as an exact grid of 3 columns x 3 rows (each cell 512x341 px) on a perfectly flat, uniform pure magenta background (#FF00FF). No grid lines, no borders, no labels, no text, no letters, no numbers, no signs with writing anywhere.

The attached image is the STYLE REFERENCE: match its art style exactly (charming polished 2D game art, flat colors with one light side and one shade side, bold simple shapes, thin dark outline, light from the upper left, warm cheerful palette). Do not copy its buildings.
"""
BODY = """
Each cell holds exactly one {what} of {en}, Vietnam, seen straight from the front (flat side-view elevation for a 2D side-scrolling game), standing on the bottom edge of its cell, horizontally centered, with at least 24 px of magenta margin on the left, right and top. No ground, no grass, no cast shadow, no people, nothing between cells. Vehicles and animals face RIGHT. Each must be instantly recognizable and authentic to this place, with its real signature silhouette and details. Follow each description closely and give every cell its own distinct shape: do NOT fall back on a generic orange-roofed temple look unless the description asks for it.
Color direction for this place: {palette}.
"""
BODY_D = """
These are FAR BACKGROUND scenery pieces of {en}, Vietnam, that will sit far behind the village: use softer, slightly desaturated colors and less detail than foreground buildings. Each cell holds exactly one piece, seen from the side (flat 2D side-scrolling view), standing on the bottom edge of its cell, horizontally centered, with at least 20 px of magenta margin on the left, right and top. No ground strip, no cast shadow, no people, nothing between cells.
Color direction for this place: {palette}.
"""

# mục có trường thứ 6 = "real": địa danh có thật, phải vẽ GIỐNG NGOÀI ĐỜI (người dùng yêu cầu 16/11/2026)
REAL_NOTE = (" REAL FAMOUS LANDMARK: draw the actual building faithfully as it looks in real life (true silhouette,"
             " proportions, materials, colors, number of floors or tiers, roof form and signature details) so Vietnamese"
             " people recognize it at first sight; do not invent, simplify into, or swap it for a generic building.")

FRONT_ORDER = [5, 6, 4, 7, 3, 8, 2, 9, 1, 10, 0, 11]
BACK_ORDER = [5, 7, 4, 8, 3, 9, 2, 10, 1, 11, 0, 12]  # 6 = công trình biểu tượng, xây cuối


def shape_note(h, w):
    if h >= w * 1.25:
        return " (TALL: clearly taller than wide)"
    if h <= w * 0.7:
        return " (low: wider than tall)"
    return ""


def cells_text(items, empty_from=None):
    out = []
    for i in range(9):
        r, c = divmod(i, 3)
        if c == 0:
            out.append(f"\nRow {r + 1}, left to right:")
        if i < len(items):
            _id, _vn, h, w, desc = items[i][:5]
            real = REAL_NOTE if len(items[i]) > 5 and items[i][5] == "real" else ""
            out.append(f"{i + 1}. {desc[0].upper() + desc[1:]}{shape_note(h, w)}.{real}")
        else:
            out.append(f"{i + 1}. Leave this cell completely empty magenta.")
    return "\n".join(out) + "\n"


def backdrop_text(items):
    out = []
    for i, (_id, h, w, desc) in enumerate(items):
        r, c = divmod(i, 3)
        if c == 0:
            out.append(f"\nRow {r + 1}, left to right:")
        out.append(f"{i + 1}. {desc[0].upper() + desc[1:]}{shape_note(h, w)}.")
    return "\n".join(out) + "\n"


def make(p):
    d = HERE / "provinces" / p["id"]
    d.mkdir(parents=True, exist_ok=True)
    back, front = p["back"], p["front"]
    assert len(back) == 13 and len(front) == 12 and len(p["backdrop"]) == 9, p["id"]
    sheets = {"a": back[0:9], "b": back[9:13] + front[0:5], "c": front[5:12]}
    for k, items in sheets.items():
        what = "landmark or building" if k != "c" else "street-life building or object"
        (d / f"{k}.txt").write_text(HEAD + BODY.format(what=what, en=p["en"], palette=p.get("palette", "warm cheerful colors")) + cells_text(items), encoding="utf-8")
    (d / "d.txt").write_text(HEAD.replace("Do not copy its buildings.", "Do not copy its objects.")
                             + BODY_D.format(en=p["en"], palette=p.get("palette", "warm cheerful colors")) + backdrop_text(p["backdrop"]), encoding="utf-8")

    def where(row, idx):
        if row == "back":
            return ("a", idx) if idx < 9 else ("b", idx - 9)
        return ("b", 4 + idx) if idx < 5 else ("c", idx - 5)

    def entry(row, idx):
        _id, vn, h, w, _desc = (back if row == "back" else front)[idx][:5]
        sheet, cell = where(row, idx)
        return {"id": _id, "name": vn, "sheet": sheet, "cell": cell, "row": row, "pos": idx, "h": h, "w": w}

    order = []
    for f, b in zip(FRONT_ORDER, BACK_ORDER):
        order += [entry("front", f), entry("back", b)]
    order.append(entry("back", 6))
    spec = {
        "id": p["id"],
        "ground": p.get("ground", {"type": "grass"}),
        "haze": p.get("haze", "#dde6ea"),
        "hazeMix": p.get("hazeMix", 0.38),
        "sheets": {"a": [3, 3], "b": [3, 3], "c": [3, 3], "d": [3, 3]},
        "buildings": order,
        "backdrop": [{"id": _id, "sheet": "d", "cell": i, "h": h, "w": w, "x": round(20 + i * 37.5)}
                     for i, (_id, h, w, _desc) in enumerate(p["backdrop"])],
    }
    (d / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
    print(p["id"], "ok")


if __name__ == "__main__":
    mod = importlib.import_module(sys.argv[1])
    only = set(sys.argv[2:])
    for p in mod.PROVINCES:
        if not only or p["id"] in only:
            make(p)
