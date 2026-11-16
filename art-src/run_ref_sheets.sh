#!/usr/bin/env bash
# Vẽ các tấm địa danh thật (r1, r2…) của những tỉnh truyền vào, bỏ qua tấm đã có.
# bash art-src/run_ref_sheets.sh ha-noi vinh-phuc ...
set -u
S="C:/Users/dien.phan/.claude/skills/generate2dmedia/scripts/route_media.py"
CR=$(printf '\r')
cd "$(dirname "$0")/provinces" || exit 1
for p in "$@"; do
  for refs in "$p"/[rs]*.refs; do
    [ -f "$refs" ] || continue
    k=$(basename "$refs" .refs)
    [ -f "$p/gen-$k/generated.png" ] && continue
    args=()
    while IFS= read -r line; do
      line="${line%"$CR"}"
      [ -n "$line" ] && args+=(--reference "$line")
    done < "$refs"
    (cd "$p" && python "$S" image --prompt-file "$k.txt" "${args[@]}" --size 1536x1024 --route codex-cli \
      --out-dir "gen-$k" --purpose "Lang Go $p $k (anh that)" --timeout 1500 2>&1 | tail -1 | cut -c1-70)
  done
done
