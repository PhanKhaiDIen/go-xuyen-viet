"""Địa danh CÓ THẬT vùng Đông Nam Bộ vẽ lại từ ảnh Wikimedia Commons (giấy phép tự do) — đã soát ảnh bằng mắt.

Làm "ảnh trước" như landmarks_tn.py. Thứ tự trong mỗi tỉnh = thứ tự chia tấm r1, r2… (4 ảnh / tấm): xếp các công
trình cùng dáng (cao mảnh / thấp rộng) chung một tấm cho Codex dễ bố cục.

TP.HCM (17/11/2026): bỏ chùa Ngọc Hoàng (giống dáng Hội quán Thiên Hậu, quá 4 công trình tâm linh), nhà thờ Huyện Sỹ,
Bảo tàng TP (lại thêm một nhà Pháp màu kem). Không vẽ được: địa đạo Củ Chi (ảnh chỉ là cái hố), cầu Ba Son (chỉ ảnh gầm
cầu; cầu dài cũng bị thu quá dẹt). "Nha Rong" trên Commons ra nhà rông Tây Nguyên — dùng đích danh "Dragon Wharf".
"""

LANDMARKS = {
    "tp-hcm": [
        # r1: cao mảnh
        ("landmark-81", "File:Landmark 81 view from Saigon River.jpg",
         "Landmark 81: an extremely tall slender skyscraper made of a bundle of square glass tubes of different heights"
         " that step up to a tall narrow crown, blue-grey glass with thin vertical white lines, narrowing toward the top"),
        ("bitexco", "File:Bitexco Financial Tower, Ciudad Ho Chi Minh, Vietnam, 2013-08-14, DD 02.JPG",
         "the Bitexco Financial Tower: a tall slim blue-grey glass skyscraper shaped like a lotus bud, narrowing to a"
         " slanted pointed top, with a round helipad disc sticking out from one side near the top"),
        ("nha-tho-tan-dinh", "File:Tân Định Church 20190922.jpg",
         "Tan Dinh church: a bright pink church with white trim, one very tall central bell tower with a round clock and a"
         " slim pointed spire with a cross, rows of narrow pointed-arch windows, small pinnacles on both sides"),
        ("vinh-nghiem", "File:Chua Vinh nghiem, tphcm vietnam - panoramio (1).jpg",
         "the Vinh Nghiem pagoda tower: a slim square seven-storey tower, light grey walls, seven tiers of dark brown curved"
         " tile roofs with upturned corners getting smaller toward the top, a pointed finial; leave out the flags"),
        # r2: nhà Pháp lớn + biểu tượng
        ("nha-tho-duc-ba", "File:Basílica de Nuestra Señora, Ciudad Ho Chi Minh, Vietnam, 2013-08-14, DD 09.JPG",
         "the Notre-Dame Cathedral of Saigon: red-orange brick neo-Romanesque cathedral with two tall square bell towers"
         " topped by slim blue-grey pointed iron spires with crosses, a big round rose window between the towers,"
         " three arched doorways"),
        ("cho-ben-thanh", "File:Ben Thanh Market, 2023 (02).jpg",
         "Ben Thanh market: a cream-white market hall with a central square clock tower (round clocks on its face, a small"
         " pitched roof on top) over a big arched entrance, and low wings with red-tile roofs on both sides; turn the name"
         " sign into a blank panel"),
        ("buu-dien", "File:Ho Chi Minh City, Central Post Office, 2020-01 CN-01.jpg",
         "the Saigon Central Post Office: a long yellow French colonial building with white trim, a central pavilion with a"
         " tall arched entrance, a round clock and a curved pediment above, two long wings with rows of arched windows"
         " with green shutters, a slim radio mast on top"),
        ("ubnd-tp", "File:Ho Chi Minh City, City Hall, 2020-01 CN-03.jpg",
         "Ho Chi Minh City Hall: a cream-yellow French colonial palace with ornate white decorations, orange-red tiled"
         " mansard roofs on the corner pavilions, a central clock tower with a flagpole and red flag; draw only the"
         " building, leave out the statue and garden in front"),
        # r3: thấp rộng
        ("nha-hat-tp", "File:Ho Chi Minh City Opera House (3157990551).jpg",
         "the Saigon Opera House: an elegant white French theatre facade, a large central arched window under a curved"
         " roof, two white statues beside the arch, columns, wide front steps"),
        ("dinh-doc-lap", "File:Independence Palace.jpg",
         "the Independence Palace: a wide modernist white-grey concrete palace, a long horizontal block whose facade is a"
         " grid of thin vertical concrete fins like bamboo screens, a flat roof with a small pavilion and a flagpole with"
         " a red flag, a broad front terrace"),
        ("ben-nha-rong", "File:Dragon Wharf.jpg",
         "the Nha Rong wharf building: a two-storey colonial building with long rows of arches on both floors, salmon-pink"
         " walls with white trim, red flags along the front, and two small green dragons on the roof ridge"),
        ("hoi-quan-thien-hau", "File:Thien Hau Temple, Cholon (51208102653).jpg",
         "the Thien Hau temple in Cholon: a low Chinese temple facade with green-glazed tile roofs covered by rows of"
         " colourful ceramic figurines and dragons on the ridges, red wooden doors, two round red lanterns"),
        # r4
        ("cho-binh-tay", "File:Binh Tay Market 2011.jpg",
         "Binh Tay market: a yellow Chinese-colonial market building with a central clock tower crowned by green-tiled"
         " curved roofs in several tiers, low wings with green tile roofs; leave out umbrellas and people, blank signs"),
    ],
}

# 5 tỉnh còn lại: lấy LANDMARKS từ art-src/noidung/<id>.py (xem content_dnb.py)
import runpy as _rp  # noqa: E402
from pathlib import Path as _P  # noqa: E402

for _i in ["binh-phuoc", "tay-ninh", "binh-duong", "dong-nai", "ba-ria-vung-tau"]:
    _f = _P(__file__).parent / "noidung" / f"{_i}.py"
    if _f.exists():
        LANDMARKS[_i] = _rp.run_path(str(_f))["LANDMARKS"]
