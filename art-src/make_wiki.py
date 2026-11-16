"""Sinh src/renderer/wiki.js: công trình / món ăn của từng tỉnh → bài Wikipedia tiếng Việt (bấm vào để mở).

Người dùng 16/11/2026: "click vào kiến trúc nào đã xây thì mở link wiki của kiến trúc đó, nếu là đồ ăn thì mở wiki
của đồ ăn đó". KHÔNG đoán link: chỉ nhận bài CÓ THẬT trên vi.wikipedia.org.

python -I -X utf8 art-src/make_wiki.py           # tra lại mọi tỉnh, ghi wiki.js + bảng soát wiki-review.txt
1. Tra đúng tên công trình (theo redirect). Bài định hướng (disambiguation) thì bỏ.
2. Không có → tra TITLE[id] (tên bài chọn tay sau khi soát) nếu có.
3. SKIP: tên trùng một bài không đúng nghĩa (vd tên chung chung) → không gắn link.
Sau khi chạy, soát wiki-review.txt: dòng "?" là gợi ý tìm kiếm, chưa gắn; muốn dùng thì chép vào TITLE.
"""
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "src" / "renderer" / "wiki.js"
API = "https://vi.wikipedia.org/w/api.php"
UA = "LangGoArtTool/0.1 (pixel game wiki links)"

# "tỉnh/id": "Tên bài" — chọn tay sau khi soát gợi ý
TITLE = {}
# "tỉnh/id" — tên khớp một bài nhưng sai nghĩa
SKIP = {
    # không phải công trình / món ăn (người dùng chỉ muốn kiến trúc + đồ ăn)
    "hai-phong/xich-lo", "hai-phong/thuyen-thung", "hai-phong/tau-container", "nam-dinh/thuyen-ca",
    "thai-binh/may-cay", "thai-binh/may-gat", "ninh-binh/cay-gao", "vinh-phuc/cap-treo",
    # khớp tên nhưng sai nghĩa
    "ha-noi/mau-dich",
}


def api(params):
    params = {**params, "format": "json", "formatversion": 2}
    req = urllib.request.Request(API + "?" + urllib.parse.urlencode(params), headers={"User-Agent": UA})
    for _ in range(5):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
            time.sleep(int(e.headers.get("Retry-After", "10")))
    raise RuntimeError("Wikipedia 429")


def lookup(titles):
    """{tên gốc: tên bài thật} cho các tên có bài (không phải trang định hướng)."""
    out = {}
    for i in range(0, len(titles), 40):
        chunk = titles[i:i + 40]
        d = api({"action": "query", "titles": "|".join(chunk), "redirects": 1, "prop": "pageprops",
                 "ppprop": "disambiguation"})["query"]
        alias = {}
        for k in ("normalized", "redirects"):
            for x in d.get(k, []):
                alias[x["from"]] = x["to"]
        good = {p["title"] for p in d.get("pages", []) if not p.get("missing") and not p.get("invalid")
                and "disambiguation" not in p.get("pageprops", {})}
        for t in chunk:
            r = t
            while r in alias:
                r = alias[r]
            if r in good:
                out[t] = r
        time.sleep(1)
    return out


def search(q):
    d = api({"action": "query", "list": "search", "srsearch": q, "srlimit": 1})
    hits = d["query"]["search"]
    time.sleep(0.5)
    return hits[0]["title"] if hits else None


def main():
    items = []  # (key, tên)
    for spec_p in sorted((HERE / "provinces").glob("*/spec.json")):
        spec = json.loads(spec_p.read_text(encoding="utf-8"))
        items += [(f"{spec['id']}/{b['id']}", b["name"]) for b in spec["buildings"]]
    found = lookup(sorted({n for _, n in items} | set(TITLE.values())))
    wiki, review = {}, []
    for key, name in items:
        if key in SKIP:
            review.append(f"x  {key:34} {name}")
            continue
        t = found.get(TITLE[key]) if key in TITLE else found.get(name)
        if t:
            wiki[key] = t
            review.append(f"=  {key:34} {name}  →  {t}")
        else:
            s = search(name) if "--search" in sys.argv else None
            review.append(f"?  {key:34} {name}" + (f"  (gợi ý: {s})" if s else ""))
    (HERE / "wiki-review.txt").write_text("\n".join(review) + "\n", encoding="utf-8")
    body = json.dumps(wiki, ensure_ascii=False, indent=1, sort_keys=True)
    OUT.write_text("// SINH TỪ art-src/make_wiki.py — đừng sửa tay. \"tỉnh/công trình\": tên bài vi.wikipedia.org\n"
                   f"window.WIKI = {body};\n", encoding="utf-8")
    print(len(wiki), "/", len(items), "có link")


if __name__ == "__main__":
    main()
