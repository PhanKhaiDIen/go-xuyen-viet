"""Tải ảnh mẫu địa danh thật từ Wikimedia Commons (chỉ giấy phép tự do) và ghi credits.

python -I -X utf8 art-src/fetch_refs.py landmarks_dbsh [tỉnh ...] [--pick tỉnh/id=N | --file tỉnh/id="File:..."]

- Mỗi địa danh: tìm trên Commons, lọc ảnh JPEG/PNG có giấy phép CC BY / CC BY-SA / CC0 / Public domain, rộng ≥ 600 px,
  tải bản thu nhỏ chuẩn 960 px vào art-src/provinces/<tỉnh>/ref/<id>.jpg (ảnh KHÔNG đưa lên git).
- Ghi art-src/provinces/<tỉnh>/credits.json: file, link, tác giả, giấy phép, các ứng viên khác (để đổi khi ảnh sai).
- Ghép art-src/provinces/<tỉnh>/ref/contact.png (mọi ảnh + id) để soát bằng mắt.
"""
import importlib
import io
import json
import re
import sys
import time
import urllib.parse
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from PIL import Image, ImageDraw  # noqa: E402

API = "https://commons.wikimedia.org/w/api.php"
UA = "LangGoArtTool/0.1 (pixel game landmark references)"
FREE = re.compile(r"^(CC BY(-SA)?( \d\.\d)?|CC0|Public domain|PD.*)", re.I)


def get(url):
    """tải có chờ lịch sự: Wikimedia giới hạn tốc độ (429) → chờ theo Retry-After rồi thử lại."""
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for i in range(6):
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or i == 5:
                raise
            wait = int(e.headers.get("Retry-After") or 0) or 10 * (i + 1)
            print(f"  429, chờ {wait}s")
            time.sleep(wait)
        except Exception:  # noqa: BLE001
            if i == 5:
                raise
            time.sleep(3 + i * 3)


def strip_html(s):
    return re.sub(r"<[^>]+>", "", s or "").strip()


def candidates(query):
    if query.startswith("File:"):
        params = {"titles": query}
    else:
        params = {"generator": "search", "gsrnamespace": 6, "gsrsearch": query, "gsrlimit": 12}
    params.update({"action": "query", "format": "json", "prop": "imageinfo",
                   "iiprop": "url|extmetadata|size|mime", "iiurlwidth": 960})
    d = json.loads(get(API + "?" + urllib.parse.urlencode(params)))
    pages = sorted(d.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0))
    out = []
    for p in pages:
        ii = (p.get("imageinfo") or [{}])[0]
        meta = ii.get("extmetadata", {})
        lic = strip_html(meta.get("LicenseShortName", {}).get("value"))
        if ii.get("mime") not in ("image/jpeg", "image/png") or ii.get("width", 0) < 600 or not FREE.match(lic):
            continue
        out.append({"file": p["title"], "page": ii.get("descriptionurl"), "thumb": ii.get("thumburl"),
                    "author": strip_html(meta.get("Artist", {}).get("value"))[:120], "license": lic,
                    "licenseUrl": strip_html(meta.get("LicenseUrl", {}).get("value"))})
    return out


def fetch_province(pid, items, picks):
    d = HERE / "provinces" / pid
    ref = d / "ref"
    ref.mkdir(parents=True, exist_ok=True)
    cpath = d / "credits.json"
    credits = json.loads(cpath.read_text(encoding="utf-8")) if cpath.exists() else {}
    for lid, query, _desc in items:
        key = f"{pid}/{lid}"
        forced_file = picks.get(key) if isinstance(picks.get(key), str) else None
        idx = picks.get(key) if isinstance(picks.get(key), int) else 0
        if key not in picks and lid in credits and (ref / f"{lid}.jpg").exists():
            continue
        cands = candidates(forced_file or query)
        if not cands:
            print(f"MISS {key}: không có ảnh tự do cho '{forced_file or query}'")
            continue
        c = cands[min(idx, len(cands) - 1)]
        im = Image.open(io.BytesIO(get(c["thumb"]))).convert("RGB")
        im.save(ref / f"{lid}.jpg", quality=88)
        credits[lid] = {**c, "query": query, "alternatives": [x["file"] for x in cands[:6]]}
        print(f"ok   {key}: {c['file'][:70]} [{c['license']}]")
        time.sleep(3)
    cpath.write_text(json.dumps(credits, ensure_ascii=False, indent=1), encoding="utf-8")
    contact(pid, items, ref)


def contact(pid, items, ref):
    tiles = []
    for lid, *_ in items:
        p = ref / f"{lid}.jpg"
        if p.exists():
            im = Image.open(p).convert("RGB")
            im.thumbnail((260, 200))
            tiles.append((lid, im))
    if not tiles:
        return
    cols = 4
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 270, rows * 222), (40, 40, 40))
    dr = ImageDraw.Draw(sheet)
    for i, (lid, im) in enumerate(tiles):
        x, y = (i % cols) * 270 + 5, (i // cols) * 222 + 18
        sheet.paste(im, (x, y))
        dr.text((x, y - 15), lid, fill=(255, 230, 120))
    sheet.save(ref / "contact.png")


if __name__ == "__main__":
    args = sys.argv[1:]
    mod = importlib.import_module(args.pop(0))
    picks, only = {}, []
    while args:
        a = args.pop(0)
        if a == "--pick":
            k, v = args.pop(0).split("=", 1)
            picks[k] = int(v)
        elif a == "--file":
            k, v = args.pop(0).split("=", 1)
            picks[k] = v
        else:
            only.append(a)
    for pid, items in mod.LANDMARKS.items():
        if not only or pid in only:
            fetch_province(pid, items, picks)
