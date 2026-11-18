#!/usr/bin/env bash
# Vẽ đủ các tấm của những tỉnh truyền vào: a/b/c/d (ảnh style chung) rồi r*/s* (ảnh thật), bỏ qua tấm đã có.
# bash art-src/run_sheets.sh ha-giang cao-bang ...
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
ART="$(cd "$(dirname "$0")" && pwd)"
# route_media.py của skill generate2dmedia (máy văn phòng); máy khác tự lùi về codex_image.py (codex CLI)
S="${ROUTE_MEDIA:-C:/Users/dien.phan/.claude/skills/generate2dmedia/scripts/route_media.py}"
[ -f "$S" ] || S="$ART/codex_image.py"
STYLE="$HERE/gen-buildings/generated.png"
cd "$HERE/provinces" || exit 1
for p in "$@"; do
  for k in a b c d p1 p2 p3; do  # p* = tấm gom 4x4 (pack_prompts.py)
    [ -f "$p/$k.txt" ] || continue
    [ -f "$p/gen-$k/generated.png" ] && continue
    (cd "$p" && python "$S" image --prompt-file "$k.txt" --reference "$STYLE" --size 1536x1024 --route codex-cli \
      --out-dir "gen-$k" --purpose "Lang Go $p $k" --timeout 1500 2>&1 | tail -1 | cut -c1-70)
  done
done
bash "$HERE/run_ref_sheets.sh" "$@"
