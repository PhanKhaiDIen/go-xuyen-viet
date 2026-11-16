"""Tải 4 ảnh ứng viên cỡ nhỏ cho từng địa danh rồi ghép bảng để chọn bằng mắt.

python -I -X utf8 art-src/preview_refs.py <ảnh_ra.png> "tỉnh/id=từ khoá" ...
In ra danh sách "tỉnh/id#n: File:..." để dùng với fetch_refs.py --file.
"""
import io
import json
import sys
import time
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fetch_refs as f  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402


def small(query, n=4):
    if query.startswith("File:"):  # nhiều tên file ngăn bằng "|"
        params = {"titles": query}
    else:
        params = {"generator": "search", "gsrnamespace": 6, "gsrsearch": query, "gsrlimit": 15}
    params.update({"action": "query", "format": "json", "prop": "imageinfo", "iiprop": "url|extmetadata|size|mime",
                   "iiurlwidth": 330})
    d = json.loads(f.get(f.API + "?" + urllib.parse.urlencode(params)))
    pages = sorted(d.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0))
    out = []
    for p in pages:
        ii = (p.get("imageinfo") or [{}])[0]
        lic = f.strip_html(ii.get("extmetadata", {}).get("LicenseShortName", {}).get("value"))
        if ii.get("mime") in ("image/jpeg", "image/png") and ii.get("width", 0) >= 600 and f.FREE.match(lic):
            out.append((p["title"], ii["thumburl"]))
        if len(out) >= n:
            break
    return out


def main():
    out = sys.argv[1]
    rows = []
    for arg in sys.argv[2:]:
        key, q = arg.split("=", 1)
        cands = small(q)
        ims = []
        for i, (title, url) in enumerate(cands):
            try:
                im = Image.open(io.BytesIO(f.get(url))).convert("RGB")
                im.thumbnail((220, 150))
                ims.append(im)
                print(f"{key}#{i}: {title}")
            except Exception as e:  # noqa: BLE001
                print(f"{key}#{i}: lỗi {e}")
            time.sleep(1.5)
        rows.append((key, ims))
        time.sleep(1.5)
    sheet = Image.new("RGB", (190 + 4 * 228, len(rows) * 165 + 5), (40, 40, 40))
    dr = ImageDraw.Draw(sheet)
    for r, (key, ims) in enumerate(rows):
        y = r * 165 + 5
        dr.text((5, y + 60), key, fill=(255, 230, 120))
        for i, im in enumerate(ims):
            x = 190 + i * 228
            sheet.paste(im, (x, y))
            dr.text((x + 3, y + 2), str(i), fill=(255, 60, 60))
    sheet.save(out)


if __name__ == "__main__":
    main()
