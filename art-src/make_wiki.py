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
TITLE = {
    # Hà Nội + ĐBSH
    "ha-noi/nha-tho-lon": "Nhà thờ Lớn Hà Nội", "ha-noi/thap-rua": "Tháp Rùa", "ha-noi/doan-mon": "Đoan Môn",
    "ha-noi/the-huc": "Đền Ngọc Sơn", "ha-noi/keangnam": "Landmark 72", "ha-noi/pho": "Phở",
    "ha-noi/bun-cha": "Bún chả", "ha-noi/bia-hoi": "Bia tươi",
    "bac-ninh/hoa-phong": "Chùa Dâu", "bac-ninh/den-do": "Đền Đô", "bac-ninh/banh-phu-the": "Bánh phu thê",
    "ha-nam/banh-cuon-cha": "Bánh cuốn", "ha-nam/ben-tam-chuc": "Khu du lịch Tam Chúc",
    "hai-duong/gom-chu-dau": "Gốm Chu Đậu – Mỹ Xá", "hai-duong/banh-dau-xanh": "Bánh đậu xanh",
    "hai-duong/xuong-banh": "Bánh đậu xanh", "hai-duong/cha-ruoi": "Chả rươi",
    "hai-phong/banh-da-cua": "Bánh đa cua", "hai-phong/banh-mi-que": "Bánh mì que",
    "hai-phong/nha-tho": "Nhà thờ chính tòa Hải Phòng",
    "hung-yen/cho-pho-hien": "Quần thể di tích Phố Hiến",
    "hung-yen/thuong-diem": "Quần thể di tích Phố Hiến", "hung-yen/chum-tuong": "Tương Bần",
    "hung-yen/xuong-tuong": "Tương Bần",
    "nam-dinh/pho-bo": "Phở", "nam-dinh/xe-pho": "Phở", "nam-dinh/thap-chim": "Vườn quốc gia Xuân Thủy",
    "ninh-binh/bai-dinh-thap": "Chùa Bái Đính", "ninh-binh/hang-thuyen": "Quần thể danh thắng Tràng An",
    "ninh-binh/ben-thuyen": "Khu du lịch sinh thái Tràng An",
    "ninh-binh/cong-hoa-lu": "Cố đô Hoa Lư", "ninh-binh/com-chay": "Cơm cháy", "ninh-binh/dong-thien-ha": "Động Thiên Hà",
    "ninh-binh/thung-nham": "Khu du lịch sinh thái Thung Nham",
    "thai-binh/chua-keo": "Chùa Keo Thái Bình", "thai-binh/banh-cay": "Bánh cáy",
    "vinh-phuc/tay-thien": "Thiền viện Trúc Lâm Tây Thiên", "vinh-phuc/ben-dai-lai": "Hồ Đại Lải", "vinh-phuc/su-su": "Su su",
    # Đông Bắc (tên trong game khác tên bài; đã đọc phần mở đầu bài, đúng nghĩa)
    "bac-giang/vinh-nghiem": "Chùa Vĩnh Nghiêm (Bắc Ninh)",  # Bắc Giang nhập Bắc Ninh 7/2025, bài đổi tên theo
    "bac-giang/lo-gom-tho-ha": "Thổ Hà", "bac-giang/cong-tho-ha": "Thổ Hà",
    "bac-giang/doi-vai": "Vải thiều",
    "bac-kan/xuong-mien": "Miến", "bac-kan/me-mien": "Miến", "bac-kan/nha-san-tay": "Nhà sàn",
    "cao-bang/banh-cuon-trung": "Bánh cuốn", "cao-bang/mat-than": "Núi Thủng",
    "ha-giang/thang-co": "Thắng cố",
    "lang-son/lon-quay": "Lợn quay", "lang-son/hat-de-ls": "Bánh khảo", "lang-son/bao-hoi": "Đại hồi",
    "lao-cai/chop-fansipan": "Fansipan", "lao-cai/bai-da-co": "Bãi đá cổ Sa Pa", "lao-cai/rau-cai-meo": "Cải mèo",
    "phu-tho/den-thuong": "Đền Hùng", "phu-tho/vuon-buoi": "Bưởi Đoan Hùng", "phu-tho/sap-buoi": "Bưởi Đoan Hùng",
    "phu-tho/trau-cau": "Ăn trầu", "phu-tho/lo-banh-chung": "Bánh chưng",
    "quang-ninh/yen-tu": "Yên Tử", "quang-ninh/sa-sung": "Sá sùng", "quang-ninh/hai-dang": "Hải đăng",
    "thai-nguyen/banh-chung-bo-dau": "Bánh chưng", "thai-nguyen/doi-che": "Trà Tân Cương",
    "thai-nguyen/sap-che": "Trà Tân Cương", "thai-nguyen/lo-cao": "Lò cao", "thai-nguyen/thap-nuoc": "Tháp nước",
    "tuyen-quang/vuon-cam": "Cam sành", "tuyen-quang/sap-cam": "Cam sành",
    "yen-bai/dap-thac-ba": "Thủy điện Thác Bà", "yen-bai/ben-thac-ba": "Hồ Thác Bà", "yen-bai/tao-meo": "Táo mèo",
    "yen-bai/mat-ong": "Mật ong", "yen-bai/lo-say-que": "Quế", "yen-bai/nha-san-thai": "Nhà sàn",
    # Tây Bắc
    "hoa-binh/lo-ruou-can": "Rượu cần", "hoa-binh/binh-ruou-can": "Rượu cần", "hoa-binh/nha-san-muong": "Nhà sàn",
    "hoa-binh/deo-thung-khe": "Đèo Thung Khe", "lai-chau/am-tra": "Chè Shan tuyết",
    "son-la/xoi-nep-cam": "Gạo nếp cẩm", "son-la/dap-thuy-dien": "Nhà máy thủy điện Sơn La",
}
# "tỉnh/id" — tên khớp một bài nhưng sai nghĩa
SKIP = {
    # không phải công trình / món ăn (người dùng chỉ muốn kiến trúc + đồ ăn)
    "hai-phong/xich-lo", "hai-phong/thuyen-thung", "hai-phong/tau-container", "nam-dinh/thuyen-ca",
    "thai-binh/may-cay", "thai-binh/may-gat", "ninh-binh/cay-gao", "vinh-phuc/cap-treo",
    "bac-giang/coi-xay-thoc", "bac-kan/thuyen-doc-moc", "cao-bang/dan-tinh", "cao-bang/cay-gao",
    "ha-giang/ngua-tho", "hoa-binh/dieu-cay", "lao-cai/ngua-bac-ha", "quang-ninh/thuyen-thung", "son-la/nem-con",
    "son-la/con-nuoc", "yen-bai/con-nuoc", "son-la/bo-sua", "thai-nguyen/phoi-thep",
    # khớp tên nhưng sai nghĩa
    "ha-noi/mau-dich",
    "dien-bien/ga-den",      # gà đen H'Mông, không phải gà ác
    "quang-ninh/mo-than",    # "Mỏ than" chuyển sang bài Than mỏ (khoáng vật)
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
        except (urllib.error.URLError, ConnectionError, TimeoutError):
            time.sleep(5)  # mạng chập chờn (DNS, kết nối bị ngắt) → thử lại
    raise RuntimeError("Wikipedia không trả lời sau 5 lần thử")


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
