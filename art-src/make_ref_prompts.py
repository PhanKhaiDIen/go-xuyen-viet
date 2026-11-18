"""Sinh prompt vẽ lại địa danh THẬT từ ảnh mẫu và trỏ spec.json của tỉnh sang các tấm mới.

python -I -X utf8 art-src/make_ref_prompts.py landmarks_dbsh [tỉnh ...]

Với mỗi tỉnh: các địa danh có ảnh trong ref/ được chia nhóm 4 → tấm r1, r2… (lưới 2x2; Codex chỉ nhận tối đa 5 ảnh).
Ghi r<n>.txt + r<n>.refs (danh sách ảnh đính kèm theo đúng thứ tự: ảnh style trước, rồi ảnh thật) và sửa spec.json:
công trình đó lấy hình từ tấm r<n> thay cho tấm a/b/c cũ.
"""
import importlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from art_bible import PHOTO_FIDELITY, STYLE as STYLE_TEXT  # noqa: E402
STYLE = HERE / "gen-buildings" / "generated.png"
PER_SHEET = 4  # công cụ vẽ của Codex nhận tối đa 5 ảnh: 1 ảnh style + 4 ảnh thật

# tên tiếng Anh của tỉnh cho prompt: lấy từ các file nội dung vùng, Hà Nội làm tay
EN = {"ha-noi": "HANOI city"}
for _m in ("content_dbsh", "content_db", "content_tb", "content_btb", "content_ntb", "content_tn", "content_dnb", "content_tnb"):
    try:
        for _p in importlib.import_module(_m).PROVINCES:
            EN[_p["id"]] = _p["en"]
    except ImportError:
        pass

HEAD = """Create one image, 1536x1024 pixels, landscape.

A sprite sheet laid out as an exact grid of 2 columns x 2 rows (each cell 768x512 px) on a perfectly flat, uniform pure magenta background (#FF00FF). No grid lines, no borders, no labels, no text, no letters, no numbers anywhere.

Attached image 1 is the STYLE REFERENCE only: match its art style exactly ({STYLE}). Do not copy its buildings.

Attached images 2 to {last} are real PHOTOGRAPHS of famous landmarks of {en}, Vietnam. Redraw each photographed landmark FAITHFULLY in the style of image 1, so people who know the real place recognize it instantly: keep its true silhouette, proportions, number of floors or tiers, roof shape, window and arch pattern, materials and real colors exactly as in the photo. Show it straight from the front as a flat side-view elevation for a 2D side-scrolling game, standing on the bottom edge of its cell, horizontally centered, with at least 24 px of magenta margin on the left, right and top. Draw ONLY the landmark itself: leave out people, vehicles, trees in front, sky, clouds, water reflections, ground, and turn any signboard or lettering into a blank colored panel. Do not invent features that are not in the photo. {PHOTO}
"""
HEAD = HEAD.replace("{STYLE}", STYLE_TEXT).replace("{PHOTO}", PHOTO_FIDELITY)  # chuẩn mỹ thuật chung, xem art_bible.py


def shape_note(h, w):
    if h >= w * 1.25:
        return "tall: clearly taller than wide"
    if h <= w * 0.7:
        return "low: wider than tall"
    return "about as tall as wide"


def make(pid, items):
    d = HERE / "provinces" / pid
    spec_p = d / "spec.json"
    spec = json.loads(spec_p.read_text(encoding="utf-8"))
    by_id = {b["id"]: b for b in spec["buildings"]}
    # tấm r* ĐÃ VẼ thì giữ nguyên (không chia lại nhóm), địa danh mới có ảnh xếp vào tấm r kế tiếp
    drawn = {k for k in spec["sheets"] if k[:1] == "r" and k[1:].isdigit() and (d / f"gen-{k}" / "generated.png").exists()}
    have = [(lid, desc) for lid, _q, desc in items if (d / "ref" / f"{lid}.jpg").exists() and lid in by_id
            and by_id[lid]["sheet"] not in drawn]
    en = EN.get(pid) or pid.replace("-", " ").upper()
    groups = [have[i:i + PER_SHEET] for i in range(0, len(have), PER_SHEET)]
    first = 1 + max([int(k[1:]) for k in drawn] or [0])
    for gi, group in enumerate(groups, first):
        sheet = f"r{gi}"
        lines = []
        for ci in range(4):
            r, c = divmod(ci, 2)
            if c == 0:
                lines.append(f"\nRow {r + 1}, left to right:")
            if ci < len(group):
                lid, desc = group[ci]
                b = by_id[lid]
                lines.append(f"{ci + 1}. The landmark in attached image {ci + 2}: {desc} ({shape_note(b['h'], b['w'])}).")
                b["sheet"], b["cell"] = sheet, ci
            else:
                lines.append(f"{ci + 1}. Leave this cell completely empty magenta.")
        (d / f"{sheet}.txt").write_text(HEAD.format(last=len(group) + 1, en=en) + "\n".join(lines) + "\n", encoding="utf-8")
        (d / f"{sheet}.refs").write_text("\n".join([str(STYLE)] + [str(d / "ref" / f"{lid}.jpg") for lid, _ in group]) + "\n",
                                         encoding="utf-8", newline=chr(10))
        spec["sheets"][sheet] = [2, 2]
    spec_p.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
    print(pid, f"{len(have)} địa danh mới → {len(groups)} tấm (giữ {len(drawn)} tấm đã vẽ)")


if __name__ == "__main__":
    mod = importlib.import_module(sys.argv[1])
    only = set(sys.argv[2:])
    for pid, items in mod.LANDMARKS.items():
        if not only or pid in only:
            make(pid, items)
