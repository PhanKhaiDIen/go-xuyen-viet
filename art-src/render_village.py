"""python -I -X utf8 art-src/render_village.py <tỉnh> <ra.png> [phóng]
Ve nhanh lang mot tinh tu meta + atlas (khong NPC) de gui nguoi dung xem. render_village.py <tinh> <out.png> [scale]"""
import json, sys
from PIL import Image, ImageDraw
pid, out = sys.argv[1], sys.argv[2]; k = int(sys.argv[3]) if len(sys.argv) > 3 else 3
W, H, GY, BDY = 425, 66, 56, 5; WIDE = W / 340
meta = json.load(open(f'art-src/provinces/{pid}/meta.json', encoding='utf-8'))
atlas = Image.open(f'src/renderer/art/{pid}.png').convert('RGBA')
S2 = 2  # atlas o 2x
img = Image.new('RGBA', (W * S2, H * S2), (191, 227, 245, 255)); d = ImageDraw.Draw(img)
d.rectangle([0, (GY - BDY) * S2, W * S2, GY * S2], fill=(217, 205, 180)); d.rectangle([0, GY * S2, W * S2, (GY + 6) * S2], fill=(184, 90, 60))
d.rectangle([0, (GY + 6) * S2, W * S2, H * S2], fill=(74, 77, 82))
def put(key, cx, gy):
    sx, sy, sw, sh = meta['frames'][key][:4]
    spr = atlas.crop((sx, sy, sx + sw, sy + sh)); img.alpha_composite(spr, (round(cx * S2 - sw / 2), round(gy * S2 - sh)))
for p in meta['backdrop']: put(p['key'], p['x'], GY - BDY + 1 + p.get('dy', 0))
X = lambda b: round((17 + 28 * b['pos']) * WIDE) if b['row'] == 'front' else round((14 + 26 * b['pos']) * WIDE)
for row, base in (('back', GY - BDY), ('front', GY)):
    for b in meta['buildings']:
        if b['row'] == row: put(b['key'], X(b), base)
img.resize((W * S2 * k // 2, H * S2 * k // 2), Image.NEAREST).save(out)
print(out)
