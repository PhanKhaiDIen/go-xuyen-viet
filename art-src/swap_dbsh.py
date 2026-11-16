"""Thay 22 địa danh ĐBSH không có ảnh thật (NO_PHOTO trong landmarks_dbsh.py) — người dùng 16/11/2026: "Thay địa danh khác".

- Có ảnh Wikimedia đã soát → địa danh thật khác của cùng tỉnh, vẽ theo ảnh.
- Không có ảnh nào → cảnh đời thường tiêu biểu (KHÔNG mang tên một công trình cụ thể nên không bịa).
Mỗi tỉnh một tấm "s1" lưới 2×2 (ảnh style + tối đa 4 ảnh thật), giữ nguyên vị trí / hàng / thứ tự xây của ô cũ.

python -I -X utf8 art-src/swap_dbsh.py      # sửa spec.json, tải ảnh, ghi s1.txt + s1.refs
bash art-src/run_ref_sheets.sh <tỉnh…>     # (đổi tên tấm: script chạy mọi r*.refs và s*.refs)
"""
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import fetch_refs as f  # noqa: E402
from make_ref_prompts import EN, STYLE, shape_note  # noqa: E402

# tỉnh: [(id cũ, id mới, tên, cao, rộng, "File:..." hoặc None, mô tả tiếng Anh)]
SWAP = {
    "vinh-phuc": [
        ("nha-tho-da", "thap-chuong-tay-thien", "Tháp chuông Tây Thiên", 34, 24,
         "File:Tháp chuông - Tây Thiên - panoramio.jpg", "Tay Thien bell tower pavilion among the trees"),
        ("truyen-hinh", "chua-thuong", "Chùa Thượng Tây Thiên", 28, 32,
         "File:Tây Thiên - Chùa Thượng - panoramio.jpg", "Tay Thien upper pagoda hall"),
    ],
    "bac-ninh": [
        ("nha-hat-quan-ho", "tt-van-hoa", "Trung tâm văn hóa Kinh Bắc", 26, 32,
         "File:Trung tâm văn hóa Kinh Bắc.jpg", "Kinh Bac cultural centre"),
    ],
    "hai-duong": [
        ("chu-van-an", "van-mieu-mao-dien", "Văn miếu Mao Điền", 30, 32,
         "File:Văn miếu Mao Điền.jpg", "Mao Dien Temple of Literature (gate and main hall)"),
        ("nha-tho", "rung-thong", "Rừng thông Côn Sơn", 30, 28, None,
         "a hillside of tall pine trees with a little stream and old stone steps"),
    ],
    "hai-phong": [
        ("bao-tang", "du-hang", "Chùa Dư Hàng", 32, 28,
         "File:Chùa Dư Hàng (Phúc Lâm tự).jpg", "Du Hang pagoda gate tower"),
        ("dinh-hang-kenh", "casino-do-son", "Casino Đồ Sơn", 26, 32,
         "File:Casino-Đồ sơn Hải phòng (25824765384).jpg", "Do Son casino villa with red pointed roofs"),
        ("hai-dang", "ben-tau", "Bến tàu đi Cát Bà", 20, 32, None,
         "a passenger ferry pier with a white-and-blue passenger boat moored beside a small ticket hut"),
    ],
    "hung-yen": [
        ("thien-hau", "den-da-hoa", "Đền Đa Hòa", 28, 32,
         "File:Den Da Hoa (Den Chu Dong Tu - Tien Dung).jpg", "Da Hoa temple of Chu Dong Tu"),
        ("den-mau", "choi-vuon-nhan", "Vườn nhãn có chòi canh", 28, 28, None,
         "an old longan orchard with a bamboo watch hut on stilts among the trees"),
        ("cau-nom", "nha-kinh-van-giang", "Nhà kính hoa cây cảnh Văn Giang", 22, 32, None,
         "a plastic greenhouse full of rows of potted kumquat trees and flowers"),
    ],
    "ha-nam": [
        # Hồ Tam Chúc vẽ ra dẹt, nhỏ, trùng 2 ô Tam Chúc khác → cổng Đền Trần Thương làm công trình chính
        ("tam-chuc", "den-tran-thuong", "Đền Trần Thương", 32, 32,
         "File:Đền Trần Thương.jpg", "Tran Thuong temple: its old stone triple-arch gateway with small tiled roofs on top"),
        ("tam-quan", "ben-do", "Bến đò sông Đáy", 20, 32, None,
         "a river ferry landing with a wooden ferry boat and a small waiting shelter"),
        ("long-doi", "lo-voi", "Lò vôi thủ công", 30, 26, None,
         "a traditional lime kiln: a tall round stone-and-brick kiln with smoke and piles of white limestone beside it"),
        ("cau-hong-phu", "khu-do-thi", "Khu đô thị mới Phủ Lý", 36, 26, None,
         "a small cluster of new mid-rise apartment buildings with balconies, cream and blue"),
    ],
    "thai-binh": [
        ("gac-chuong-keo", "chua-keo", "Chùa Keo", 30, 32,
         "File:Chua Keo 6.jpg", "Keo pagoda: long ancient wooden halls with deep sweeping tiled roofs"),
        ("den-tran", "bao-tang", "Bảo tàng Thái Bình", 28, 32,
         "File:ThaiBinh Museum.jpg", "Thai Binh museum: white building with tall columns"),
        ("den-dong-bang", "den-mau", "Đền Mẫu Thái Bình", 26, 30,
         "File:Mother Goddess temple in Thai Binh, 2018.jpg", "a Mother Goddess temple in Thai Binh"),
        ("cau-tan-de", "nha-van-hoa", "Nhà văn hóa Lao động", 26, 32,
         "File:Nha Van Hoa Lao Dong Thai Binh.jpg", "Thai Binh workers cultural house: modern white building with a curved front"),
    ],
    "nam-dinh": [
        ("den-tran", "bui-chu", "Nhà thờ Bùi Chu", 36, 32,
         "File:Cathedrale Bui Chu, Nam Dinh.jpg", "Bui Chu cathedral: golden-yellow facade with twin towers"),
        ("cho-rong", "rap-chieu-bong", "Rạp chiếu bóng cũ", 26, 30, None,
         "an old 1960s town cinema with a tall flat facade, a blank poster board and a small ticket window"),
    ],
    "ninh-binh": [
        ("bai-dinh-thap", "bai-dinh-thap", "Tháp Bái Đính", 44, 18,
         "File:Chua Bai Dinh X18.JPG", "Bai Dinh pagoda stupa: tall multi-tier square tower"),
    ],
}

HEAD = """Create one image, 1536x1024 pixels, landscape.

A sprite sheet laid out as an exact grid of 2 columns x 2 rows (each cell 768x512 px) on a perfectly flat, uniform pure magenta background (#FF00FF). No grid lines, no borders, no labels, no text, no letters, no numbers anywhere.

Attached image 1 is the STYLE REFERENCE only: match its art style exactly (charming polished 2D game art, flat colors with one light side and one shade side, bold simple shapes, thin dark outline, light from the upper left). Do not copy its buildings.
{photos}
Every cell: show the subject straight from the front as a flat side-view elevation for a 2D side-scrolling game, standing on the bottom edge of its cell, horizontally centered, with at least 24 px of magenta margin on the left, right and top. No people, no vehicles unless described, no ground strip, no sky, no lettering (turn signboards into blank colored panels).
"""
PHOTOS = """
Attached images 2 to {last} are real PHOTOGRAPHS of landmarks of {en}, Vietnam. Redraw each photographed landmark FAITHFULLY in the style of image 1, so people who know the real place recognize it instantly: keep its true silhouette, proportions, number of floors or tiers, roof shape, window pattern, materials and real colors exactly as in the photo. Draw ONLY the landmark itself and do not invent features that are not in the photo.
"""


def main():
    for pid, items in SWAP.items():
        d = HERE / "provinces" / pid
        spec_p, cred_p = d / "spec.json", d / "credits.json"
        spec = json.loads(spec_p.read_text(encoding="utf-8"))
        credits = json.loads(cred_p.read_text(encoding="utf-8")) if cred_p.exists() else {}
        by_id = {b["id"]: b for b in spec["buildings"]}
        refs, lines, n_photo = [str(STYLE)], [], 0
        for ci, (old, new, name, h, w, file, desc) in enumerate(items):
            b = by_id.get(old) or by_id[new]
            b.update({"id": new, "name": name, "h": h, "w": w, "sheet": "s1", "cell": ci})
            r = ci // 2
            if ci % 2 == 0:
                lines.append(f"\nRow {r + 1}, left to right:")
            if file:
                ref = d / "ref" / f"{new}.jpg"
                if not ref.exists():
                    c = f.candidates(file)[0]
                    from io import BytesIO
                    from PIL import Image
                    Image.open(BytesIO(f.get(c["thumb"]))).convert("RGB").save(ref, quality=88)
                    credits[new] = {**c, "query": file, "alternatives": [file]}
                    time.sleep(3)
                refs.append(str(ref))
                n_photo += 1
                lines.append(f"{ci + 1}. The landmark in attached image {len(refs)}: {desc} ({shape_note(h, w)}).")
            else:
                credits.pop(new, None)
                lines.append(f"{ci + 1}. (No photo: a typical everyday scene, not a famous building) {desc} ({shape_note(h, w)}).")
        for ci in range(len(items), 4):
            if ci % 2 == 0:
                lines.append(f"\nRow {ci // 2 + 1}, left to right:")
            lines.append(f"{ci + 1}. Leave this cell completely empty magenta.")
        photos = PHOTOS.format(last=len(refs), en=EN.get(pid, pid)) if n_photo else ""
        (d / "s1.txt").write_text(HEAD.format(photos=photos) + "\n".join(lines) + "\n", encoding="utf-8")
        (d / "s1.refs").write_text("\n".join(refs) + "\n", encoding="utf-8", newline=chr(10))
        spec["sheets"]["s1"] = [2, 2]
        spec_p.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
        cred_p.write_text(json.dumps(credits, ensure_ascii=False, indent=1), encoding="utf-8")
        print(pid, f"{len(items)} ô, {n_photo} ảnh thật")


if __name__ == "__main__":
    main()
