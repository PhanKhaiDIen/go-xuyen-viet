"""Cắt các tấm NPC (art-src/npc/gen-n*/generated.png) → src/renderer/npc.png + npc.js.

python -I -X utf8 art-src/build_npc.py npc_dbsh [npc_<vùng> ...]
npc.js: window.NPC_ART = { img, frames: {"<tỉnh>/<id>": [x, y, w, h]}, list: {<tỉnh>: [{key, name, lines, walk}]} }
Xem art-src/npc/review.png.
"""
import importlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from build_atlas import pack, slice_sheet  # noqa: E402
from PIL import Image  # noqa: E402

ROOT = HERE.parent
NPC = HERE / "npc"


def main():
    info = {}
    for m in sys.argv[1:]:
        for pid, items in importlib.import_module(m).NPCS.items():
            for nid, name, _file, _desc, h, w, lines in items:
                info[f"{pid}/{nid}"] = (pid, name, h, w, lines)
    sheets = json.loads((NPC / "sheets.json").read_text(encoding="utf-8"))
    sprites = {}
    for sheet, keys in sheets.items():
        png = NPC / f"gen-{sheet}" / "generated.png"
        if not png.exists():
            print(f"bỏ qua {sheet}: chưa vẽ")
            continue
        spec = [(k, info[k][2], info[k][3]) for k in keys] + [None] * (4 - len(keys))
        sprites.update(slice_sheet(png, 2, 2, spec))
    atlas, frames = pack(sprites)
    atlas.save(ROOT / "src" / "renderer" / "npc.png")
    lst = {}
    for k, (pid, name, h, _w, lines) in info.items():
        if k in frames:
            lst.setdefault(pid, []).append({"key": k, "name": name, "lines": lines, "walk": h >= 15})
    data = {"img": "npc.png", "frames": frames, "list": lst}
    (ROOT / "src" / "renderer" / "npc.js").write_text(
        "// SINH TỪ art-src/build_npc.py — đừng sửa tay\nwindow.NPC_ART = "
        + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
    # bảng soát: mỗi NPC phóng 3x đứng cạnh một cư dân cao 13
    ims = [sprites[k] for k in frames]
    sw = sum(i.width for i in ims) * 3 // 2 + 8 * len(ims) + 8
    review = Image.new("RGBA", (max(sw, 64), 34 * 3 + 16), (150, 170, 190, 255))
    x = 8
    for im in ims:
        big = im.resize((im.width * 3 // 2, im.height * 3 // 2), Image.NEAREST)
        review.alpha_composite(big, (x, review.height - 8 - big.height))
        x += big.width + 8
    review.save(NPC / "review.png")
    print(json.dumps({"npc": len(frames), "atlas": list(atlas.size)}))


if __name__ == "__main__":
    main()
