"""Sinh prompt Codex cho các tấm kỷ vật (4x4, 1024x1024, nền magenta) từ kyvat.py.

python -I -X utf8 art-src/make_kyvat.py      → art-src/kyvat/k1.txt, k2.txt… (16 món / tấm, theo thứ tự ITEMS)
Tấm đã vẽ (gen-k<n>/generated.png) thì KHÔNG ghi đè prompt. Vẽ: bash art-src/run_kyvat.sh (hỏi người dùng trước),
dựng: python -I -X utf8 art-src/build_kyvat.py.
"""
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from kyvat import ITEMS, RARITY_VN  # noqa: E402

OUT = HERE / "kyvat"
N = 16
HEAD = """Create one image, 1024x1024 pixels, square.

A sprite sheet laid out as an exact grid of 4 columns x 4 rows (each cell 256x256 px) on a perfectly flat, uniform pure magenta background (#FF00FF). No grid lines, no borders, no labels, no text, no letters, no numbers, no writing on any object.

The attached image is the STYLE REFERENCE: match its art style exactly (charming, polished 2D game art, flat colors with one light side and one shade side, bold simple shapes, clean dark outline, light from the upper left). Do not copy its objects.

Each cell holds exactly ONE collectible item: a famous local specialty, craft or treasure of a Vietnamese province, drawn as a single compact object (or one tight little group) that fills most of its cell, centered, with at least 24 px of magenta margin on every side. No ground, no table, no cast shadow, no glow, no sparkles, no people, no hands, nothing between cells. Each item will be shown as a tiny 40-pixel icon, so give it a strong, instantly readable silhouette, a few big shapes, true real-life colours and good light/dark contrast; leave out tiny clutter. Every cell must look clearly different from the others.
"""


def main():
    ids = [x[0] for x in ITEMS]
    assert len(ids) == len(set(ids)), "trùng id"
    OUT.mkdir(exist_ok=True)
    for s in range((len(ITEMS) + N - 1) // N):
        k = f"k{s + 1}"
        if (OUT / f"gen-{k}" / "generated.png").exists():
            continue
        group = ITEMS[s * N:(s + 1) * N]
        lines = []
        for i in range(N):
            if i % 4 == 0:
                lines.append(f"\nRow {i // 4 + 1}, left to right:")
            if i < len(group):
                t = group[i][4].replace(", radiating a soft golden glow", "").replace(" and radiating a soft golden glow", "")
                lines.append(f"{i + 1}. {t[0].upper() + t[1:]}.")
            else:
                lines.append(f"{i + 1}. Leave this cell completely empty magenta.")
        (OUT / f"{k}.txt").write_text(HEAD + "\n".join(lines) + "\n", encoding="utf-8")
    c = Counter(x[3] for x in ITEMS)
    print(len(ITEMS), "món,", (len(ITEMS) + N - 1) // N, "tấm;", ", ".join(f"{RARITY_VN[r]} {c[r]}" for r in sorted(c)))
    print("số tỉnh có món:", len({x[2] for x in ITEMS}))


if __name__ == "__main__":
    main()
