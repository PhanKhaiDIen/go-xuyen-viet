"""Đổi chỗ để địa danh thật (có trong credits.json) ở hàng sau lộ ra khỏi hàng trước.

python -I -X utf8 art-src/lo_dia_danh.py [tỉnh ...] [--apply]   (không --apply = chỉ in)
rồi build_province.py các tỉnh đã đổi. Phần lộ = cao sprite + 5 (BACK_DY) − cao món hàng trước chồng lên; nên ≥ 12.
Leo doi: doi pos de dia danh (co credits.json) o hang sau lo ra nhieu nhat. Diem = tong min(lo ra, 14).
Nuoc di: doi 2 mon hang truoc; doi o hang sau cua dia danh voi o khong phai dia danh / khong phai o giua (pos 6).
Toi da 5 nuoc moi tinh, moi nuoc phai tang diem >= 2."""
import json, sys, itertools
from pathlib import Path
APPLY = '--apply' in sys.argv
K = 425 / 340
X = lambda b: round((17 + 28 * b['pos']) * K) if b['row'] == 'front' else round((14 + 26 * b['pos']) * K)
tot0 = tot1 = 0
ONLY = [a for a in sys.argv[1:] if not a.startswith('--')]
for d in sorted(Path('art-src/provinces').iterdir()):
    if ONLY and d.name not in ONLY:
        continue
    p = d.name
    if not (d / 'credits.json').exists() or not (d / 'meta.json').exists(): continue
    raw = (d / 'spec.json').read_text(encoding='utf-8'); spec = json.loads(raw)
    fr = json.loads((d / 'meta.json').read_text(encoding='utf-8'))['frames']
    ids = set(json.loads((d / 'credits.json').read_text(encoding='utf-8')))
    bs = spec['buildings']
    WH = {}
    for b in bs:
        f = fr.get(f'{p}/{b["id"]}') or fr.get(b['id']); WH[b['id']] = (f[2] / 2, f[3] / 2)
    front = [b for b in bs if b['row'] == 'front']; back = [b for b in bs if b['row'] == 'back']
    marks = [b for b in back if b['id'] in ids]
    if not marks: continue
    def shown(t):
        w, h = WH[t['id']]
        return h + 5 - max([WH[f['id']][1] for f in front if abs(X(f) - X(t)) < (WH[f['id']][0] + w) / 2 - 2] or [0])
    def score(): return sum(min(shown(t), 14) for t in marks)
    before = {t['id']: shown(t) for t in marks}; s0 = score(); log = []
    moves = list(itertools.combinations(front, 2)) + [(t, o) for t in marks for o in back
                                                       if o['id'] not in ids and o['pos'] != 6 and t['pos'] != 6]
    for _ in range(5):
        cur = score(); best = None
        for a, c in moves:
            a['pos'], c['pos'] = c['pos'], a['pos']; g = score(); a['pos'], c['pos'] = c['pos'], a['pos']
            if g >= cur + 2 and (best is None or g > best[0]): best = (g, a, c)
        if not best: break
        _, a, c = best; a['pos'], c['pos'] = c['pos'], a['pos']; log.append(f'{a["row"]}: {a["name"]} <-> {c["name"]}')
    tot0 += sum(1 for v in before.values() if v < 12); tot1 += sum(1 for t in marks if shown(t) < 12)
    if log:
        ch = [f'{t["name"]} {before[t["id"]]:.0f}->{shown(t):.0f}' for t in marks if shown(t) != before[t['id']]]
        print(f'{p}: diem {s0:.0f}->{score():.0f} | ' + ', '.join(ch))
        for l in log: print('     ' + l)
        if APPLY:
            (d / 'spec.json').write_text(json.dumps(spec, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''),
                                         encoding='utf-8', newline='\n')
print(f'dia danh lo < 12 px: {tot0} -> {tot1}')
