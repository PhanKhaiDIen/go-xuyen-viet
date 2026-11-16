"""Tải ảnh mẫu trang phục và sinh prompt vẽ NPC bản địa (tấm <vùng>-1, <vùng>-2… lưới 2×2 — tấm n1-n5 cũ là ĐBSH đợt 1, mỗi ô một NPC).

python -I -X utf8 art-src/make_npc.py npc_<vùng> ...    # tải ảnh vào art-src/npc/ref/, ghi credits.json + <vùng>-<k>.txt/.refs
bash art-src/run_npc_sheets.sh                           # Codex vẽ các tấm chưa có (HỎI người dùng trước)
python -I -X utf8 art-src/build_npc.py npc_dbsh         # cắt → src/renderer/npc.png + npc.js
"""
import importlib
import json
import sys
import time
from io import BytesIO
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import fetch_refs as f  # noqa: E402
from PIL import Image  # noqa: E402

OUT = HERE / "npc"
STYLE = HERE / "gen-villager" / "generated.png"  # cùng nét với cư dân
NL = chr(10)
PER_SHEET = 4  # Codex nhận tối đa 5 ảnh: 1 style + 4 ảnh thật

HEAD = """Create one image, 1536x1024 pixels, landscape.

A character sprite sheet laid out as an exact grid of 2 columns x 2 rows (each cell 768x512 px) on a perfectly flat, uniform pure magenta background (#FF00FF). No grid lines, no borders, no labels, no text, no letters, no numbers anywhere.

Attached image 1 is the STYLE REFERENCE: draw every character in exactly the same art style and the same cute chibi proportions as the villager in image 1 (big round head about 40% of the body height, flat colors with one light side and one shade side, bold simple shapes, thin dark outline, light from the upper left). Do not copy its green shirt or hats.
{photos}
Every cell: ONE Vietnamese local character seen from the side for a 2D side-scrolling game, FACING RIGHT, full body with feet (or seat / boat bottom) on the bottom edge of its cell, horizontally centered, the person about 300 px tall, with at least 30 px of magenta margin on the left, right and top. Any animal or object they hold is drawn at true scale next to them. No ground strip, no water, no background, no other people, no lettering.
"""
PHOTOS = """
Attached images 2 to {last} are real PHOTOGRAPHS used as costume and object references. Copy the clothing (cut, layers, colors, headwear), tools, animals and objects FAITHFULLY from the photo named in each cell so people who know the tradition recognize it instantly. Do not draw the real person's face: draw a generic cute chibi face in the style of image 1.
"""


def main():
    """Chỉ xếp tấm cho NPC CHƯA có trong sheets.json (tấm cũ giữ nguyên); tấm mới tên <vùng>-<k>."""
    for mod_name in sys.argv[1:]:
        make(mod_name)


def make(mod_name):
    mod = importlib.import_module(mod_name)
    region = mod_name.removeprefix("npc_")
    (OUT / "ref").mkdir(parents=True, exist_ok=True)
    cred_p, sheets_p = OUT / "credits.json", OUT / "sheets.json"
    credits = json.loads(cred_p.read_text(encoding="utf-8")) if cred_p.exists() else {}
    sheets = json.loads(sheets_p.read_text(encoding="utf-8")) if sheets_p.exists() else {}
    done = {k for keys in sheets.values() for k in keys}
    flat = [(pid, *n) for pid, items in mod.NPCS.items() for n in items if f"{pid}/{n[0]}" not in done]
    k0 = sum(1 for s in sheets if s.startswith(region + "-"))
    for gi in range(0, len(flat), PER_SHEET):
        sheet = f"{region}-{k0 + gi // PER_SHEET + 1}"
        refs, lines = [str(STYLE)], []
        for ci, (pid, nid, _name, file, desc, _h, _w, _lines) in enumerate(flat[gi:gi + PER_SHEET]):
            key = f"{pid}/{nid}"
            if ci % 2 == 0:
                lines.append(f"{NL}Row {ci // 2 + 1}, left to right:")
            if file:
                ref = OUT / "ref" / f"{pid}-{nid}.jpg"
                if not ref.exists():
                    c = f.candidates(file)[0]
                    Image.open(BytesIO(f.get(c["thumb"]))).convert("RGB").save(ref, quality=88)
                    credits[key] = {**c, "query": file}
                    time.sleep(3)
                refs.append(str(ref))
                lines.append(f"{ci + 1}. (costume reference: attached image {len(refs)}) {desc}.")
            else:
                credits.pop(key, None)
                lines.append(f"{ci + 1}. (everyday clothes, no photo) {desc}.")
            sheets.setdefault(sheet, []).append(key)
        for ci in range(len(flat[gi:gi + PER_SHEET]), 4):
            if ci % 2 == 0:
                lines.append(f"{NL}Row {ci // 2 + 1}, left to right:")
            lines.append(f"{ci + 1}. Leave this cell completely empty magenta.")
        photos = PHOTOS.format(last=len(refs)) if len(refs) > 1 else ""
        (OUT / f"{sheet}.txt").write_text(HEAD.format(photos=photos) + NL.join(lines) + NL, encoding="utf-8")
        (OUT / f"{sheet}.refs").write_text(NL.join(refs) + NL, encoding="utf-8", newline=NL)
        print(sheet, sheets[sheet], f"{len(refs) - 1} ảnh")
        cred_p.write_text(json.dumps(credits, ensure_ascii=False, indent=1), encoding="utf-8")
        sheets_p.write_text(json.dumps(sheets, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
