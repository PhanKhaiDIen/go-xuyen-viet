"""Sinh art-src/CREDITS-ANH.md từ mọi provinces/<tỉnh>/credits.json (chỉ công trình còn trong spec.json).

python -I -X utf8 art-src/make_credits.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
HEAD = """# Nguồn ảnh mẫu địa danh

Các công trình dưới đây được vẽ lại (pixel art) dựa trên ảnh thật. Ảnh gốc không nằm trong repo. Có hai loại nguồn:

- Ảnh Wikimedia Commons giấy phép tự do (CC BY / BY-SA / CC0 / PD): bản vẽ lại là tác phẩm phái sinh và giữ nguyên
  ghi công + giấy phép của ảnh gốc.
- Ảnh báo / trang du lịch (dòng ghi "không rõ giấy phép"): chỉ dùng làm ảnh tham khảo hình dáng cho Codex vẽ lại,
  không chép, không phát hành ảnh gốc. Ghi nguồn thật để biết bản vẽ dựa vào đâu.
"""


def main():
    out, n = [HEAD], 0
    for d in sorted((HERE / "provinces").iterdir()):
        cp = d / "credits.json"
        if not cp.exists():
            continue
        ids = {b["id"] for b in json.loads((d / "spec.json").read_text(encoding="utf-8"))["buildings"]}
        credits = json.loads(cp.read_text(encoding="utf-8"))
        rows = [(k, c) for k, c in credits.items() if k in ids]
        if not rows:
            continue
        out.append(f"\n## {d.name}\n")
        for k, c in rows:
            name = c["file"].removeprefix("File:")
            out.append(f"- `{k}`: [{name}]({c['page']}) — {c.get('author') or 'không rõ'} — {c['license']}")
            n += 1
    (HERE / "CREDITS-ANH.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(n, "ảnh")


if __name__ == "__main__":
    main()
