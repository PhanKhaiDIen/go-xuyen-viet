"""Gom các món CÒN PHẢI VẼ của một tỉnh vào ít tấm hơn: lưới 4x4 (16 ô) thay cho a/b/c/d 3x3.

python -I -X utf8 art-src/pack_prompts.py content_tnb [tỉnh ...]

Người dùng 18/11/2026: "vẽ trong 1 tấm nhiều kiến trúc lên là tiết kiệm được" (gói ChatGPT chỉ ~30-40 ảnh / 24 giờ).
Chạy SAU make_prompts.py + make_ref_prompts.py: lúc đó spec.json đã trỏ địa danh thật sang tấm r*; các món còn ở
tấm a/b/c/d CHƯA có gen-<k>/generated.png (món thường + cảnh xa) được xếp lần lượt vào p1, p2… (4x4, ô 384x256),
spec.json trỏ sang ô mới, a/b/c/d.txt không còn dùng thì xoá để run_sheets.sh bỏ qua. Tấm a/b/c/d đã vẽ thì giữ.
--with-real: gom cả địa danh thật còn kẹt ở a/b/c (không có ảnh). Cảnh xa ghi chú riêng trong từng ô (nhạt, mờ, ít chi tiết). Chạy lại an toàn (tấm p* đã vẽ thì giữ nguyên).
"""
import importlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from make_prompts import BODY, HEAD, REAL_NOTE, shape_note  # noqa: E402

COLS, ROWS = 4, 4
HEAD4 = HEAD.replace("an exact grid of 3 columns x 3 rows (each cell 512x341 px)",
                     f"an exact grid of {COLS} columns x {ROWS} rows (each cell 384x256 px)")
assert HEAD4 != HEAD
BODY4 = BODY.replace("at least 24 px of magenta margin", "at least 16 px of magenta margin")
FAR = (" FAR BACKGROUND scenery piece that sits far behind the village: softer, slightly desaturated colours and less"
       " detail than the other cells")


def pack(p):
    d = HERE / "provinces" / p["id"]
    spec = json.loads((d / "spec.json").read_text(encoding="utf-8"))
    desc = {x[0]: x for x in p["back"] + p["front"]}
    far = {x[0]: x for x in p["backdrop"]}
    drawn = lambda k: (d / f"gen-{k}" / "generated.png").exists()  # noqa: E731
    todo = [x for x in spec["buildings"] + spec["backdrop"]
            if x["sheet"] in ("a", "b", "c", "d") and not drawn(x["sheet"])
            and (WITH_REAL or len(desc.get(x["id"], ())) <= 5)]  # địa danh thật chờ tấm r* (make_ref_prompts)
    n = COLS * ROWS
    first = 1 + max([int(k[1:]) for k in spec["sheets"] if k[:1] == "p" and k[1:].isdigit()] or [0])
    for s in range((len(todo) + n - 1) // n):
        k = f"p{first + s}"  # tấm p mới đánh số tiếp, không đè tấm p đã có
        group = todo[s * n:(s + 1) * n]
        lines = []
        for i in range(n):
            r, c = divmod(i, COLS)
            if c == 0:
                lines.append(f"\nRow {r + 1}, left to right:")
            if i < len(group):
                x = group[i]
                if x["id"] in far:
                    _id, h, w, t = far[x["id"]]
                    lines.append(f"{i + 1}. {t[0].upper() + t[1:]}{shape_note(h, w)}.{FAR}.")
                else:
                    _id, _vn, h, w, t = desc[x["id"]][:5]
                    real = REAL_NOTE if len(desc[x["id"]]) > 5 else ""
                    lines.append(f"{i + 1}. {t[0].upper() + t[1:]}{shape_note(h, w)}.{real}")
                x["sheet"], x["cell"] = k, i
            else:
                lines.append(f"{i + 1}. Leave this cell completely empty magenta.")
        if not drawn(k):
            (d / f"{k}.txt").write_text(HEAD4 + BODY4.format(what="landmark, building or object", en=p["en"],
                                        palette=p.get("palette", "warm cheerful colors")) + "\n".join(lines) + "\n",
                                        encoding="utf-8")
        spec["sheets"][k] = [ROWS, COLS]
    used = {x["sheet"] for x in spec["buildings"] + spec["backdrop"]}
    for k in ("a", "b", "c", "d"):
        if k not in used:
            spec["sheets"].pop(k, None)
        # tấm chưa vẽ mà chỉ còn địa danh thật (chờ r*) → không vẽ tấm này nữa
        pending = [x for x in spec["buildings"] + spec["backdrop"] if x["sheet"] == k]
        if not drawn(k) and all(len(desc.get(x["id"], ())) > 5 for x in pending):
            (d / f"{k}.txt").unlink(missing_ok=True)
    (d / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
    print(p["id"], f"{len(todo)} món → {(len(todo) + n - 1) // n} tấm 4x4; còn dùng: {sorted(used)}")


if __name__ == "__main__":
    WITH_REAL = "--with-real" in sys.argv  # gom luôn địa danh thật không tải được ảnh (vẽ theo mô tả)
    args = [a for a in sys.argv[1:] if a != "--with-real"]
    mod = importlib.import_module(args[0])
    only = set(args[1:])
    for prov in mod.PROVINCES:
        if not only or prov["id"] in only:
            pack(prov)
