#!/usr/bin/env bash
# Vẽ các tấm kỷ vật k1, k2… (bỏ qua tấm đã có). PHẢI chạy từ tab Terminal thường, hỏi người dùng trước.
# bash art-src/run_kyvat.sh [k3 k5 ...]
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
S="${ROUTE_MEDIA:-C:/Users/dien.phan/.claude/skills/generate2dmedia/scripts/route_media.py}"
[ -f "$S" ] || S="$HERE/codex_image.py"
STYLE="$HERE/gen-props/generated.png"
cd "$HERE/kyvat" || exit 1
SHEETS="$*"
[ -n "$SHEETS" ] || SHEETS="$(ls k*.txt | sed 's/\.txt$//' | sort -V)"
for k in $SHEETS; do
  [ -f "$k.txt" ] || continue
  [ -f "gen-$k/generated.png" ] && continue
  echo "== $k $(date +%H:%M:%S)"
  python "$S" image --prompt-file "$k.txt" --reference "$STYLE" --size 1024x1024 --route codex-cli \
    --out-dir "gen-$k" --purpose "Lang Go ky vat $k" --timeout 1500 2>&1 | tail -1 | cut -c1-90
done
