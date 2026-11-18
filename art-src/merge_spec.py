"""python -I -X utf8 art-src/merge_spec.py content_<vùng> <tỉnh ...>
Dùng khi đã SỬA noidung/<tỉnh>.py (đổi / thay món) sau khi một số tấm đã vẽ. Cập nhật spec.json theo noidung mới (đổi id / tên / vị trí) mà GIỮ ô của món đã vẽ (p*, r*)."""
import json, sys
from pathlib import Path
sys.path.insert(0, 'art-src')
import importlib, make_prompts
mod = importlib.import_module(sys.argv[1])
for p in mod.PROVINCES:
    if p['id'] not in sys.argv[2:]:
        continue
    d = Path('art-src/provinces') / p['id']
    old = json.loads((d / 'spec.json').read_text(encoding='utf-8'))
    keep = {x['id']: x for x in old['buildings'] + old['backdrop']}
    make_prompts.make(p)  # ghi lại a/b/c/d.txt + spec.json mới (thứ tự xây, tên, pos)
    new = json.loads((d / 'spec.json').read_text(encoding='utf-8'))
    moved = []
    for x in new['buildings'] + new['backdrop']:
        if x['id'] in keep and keep[x['id']]['sheet'] not in ('a', 'b', 'c', 'd'):
            x['sheet'], x['cell'] = keep[x['id']]['sheet'], keep[x['id']]['cell']
        elif x['id'] not in keep:
            moved.append(x['id'])
    for k, v in old['sheets'].items():
        new['sheets'].setdefault(k, v)
    (d / 'spec.json').write_text(json.dumps(new, ensure_ascii=False, indent=1), encoding='utf-8')
    print(p['id'], 'mục mới:', moved)
