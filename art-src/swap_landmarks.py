"""Thay công trình chung chung bằng địa danh THẬT vẽ theo ảnh (người dùng 17/11/2026: "các địa danh nổi tiếng và
không khí ở đó chính xác tới mức nhìn là biết ở tỉnh nào").

python -I -X utf8 art-src/swap_landmarks.py swaps_nhan_dien [tỉnh ...]
bash art-src/run_ref_sheets.sh <tỉnh…>        # vẽ các tấm s<n> mới (hỏi người dùng trước)
python -I -X utf8 art-src/build_province.py <tỉnh…>

Module nội dung có SWAP = {tỉnh: [(id cũ, id mới, tên, cao, rộng, "File:...", mô tả tiếng Anh)]}.
- Ô mới giữ nguyên hàng / vị trí / thứ tự xây của ô cũ; cao ≤ 26 ở hàng trước, ≤ 46 ở hàng sau.
- Mỗi tỉnh chia nhóm 4 → tấm s<n> kế tiếp chưa dùng (s1 đã có thì thành s2…), lưới 2×2, ảnh style + ≤ 4 ảnh thật.
- Chạy lại an toàn: ô đã đổi (id mới đã có trong spec) thì bỏ qua.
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
from make_ref_prompts import EN, STYLE, shape_note  # noqa: E402
from PIL import Image  # noqa: E402
from swap_dbsh import HEAD, PHOTOS  # noqa: E402

MAX_H = {"front": 26, "back": 46}


def next_sheet(spec):
    n = 1
    while f"s{n}" in spec["sheets"]:
        n += 1
    return n


def swap(pid, items):
    d = HERE / "provinces" / pid
    spec_p, cred_p = d / "spec.json", d / "credits.json"
    spec = json.loads(spec_p.read_text(encoding="utf-8"))
    credits = json.loads(cred_p.read_text(encoding="utf-8")) if cred_p.exists() else {}
    by_id = {b["id"]: b for b in spec["buildings"]}
    todo = [it for it in items if it[1] not in by_id]
    for old, *_ in todo:
        if old not in by_id:
            raise SystemExit(f"{pid}: không có công trình '{old}' trong spec.json")
    (d / "ref").mkdir(exist_ok=True)
    n0 = next_sheet(spec)
    for gi in range(0, len(todo), 4):
        group = todo[gi:gi + 4]
        sheet = f"s{n0 + gi // 4}"
        refs, lines = [str(STYLE)], []
        for ci, (old, new, name, h, w, file, desc) in enumerate(group):
            b = by_id[old]
            h = min(h, MAX_H[b["row"]])
            b.update({"id": new, "name": name, "h": h, "w": w, "sheet": sheet, "cell": ci})
            if ci % 2 == 0:
                lines.append(f"\nRow {ci // 2 + 1}, left to right:")
            ref = d / "ref" / f"{new}.jpg"
            if not ref.exists():
                if not file.startswith("File:"):
                    raise SystemExit(f"{pid}/{new}: ảnh ngoài Commons, tải tay từ {file} vào {ref}")
                c = f.candidates(file)[0]
                Image.open(BytesIO(f.get(c["thumb"]))).convert("RGB").save(ref, quality=88)
                credits[new] = {**c, "query": file, "alternatives": [file]}
                time.sleep(8)
            refs.append(str(ref))
            lines.append(f"{ci + 1}. The landmark in attached image {len(refs)}: {desc} ({shape_note(h, w)}).")
        for ci in range(len(group), 4):
            if ci % 2 == 0:
                lines.append(f"\nRow {ci // 2 + 1}, left to right:")
            lines.append(f"{ci + 1}. Leave this cell completely empty magenta.")
        photos = PHOTOS.format(last=len(refs), en=EN.get(pid, pid))
        (d / f"{sheet}.txt").write_text(HEAD.format(photos=photos) + "\n".join(lines) + "\n", encoding="utf-8")
        (d / f"{sheet}.refs").write_text("\n".join(refs) + "\n", encoding="utf-8", newline=chr(10))
        spec["sheets"][sheet] = [2, 2]
        print(pid, sheet, ", ".join(it[1] for it in group))
    spec_p.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
    cred_p.write_text(json.dumps(credits, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    mod = importlib.import_module(sys.argv[1])
    only = set(sys.argv[2:])
    for pid, items in mod.SWAP.items():
        if not only or pid in only:
            swap(pid, items)
