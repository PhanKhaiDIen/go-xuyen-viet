#!/usr/bin/env bash
# Vẽ các tấm NPC (art-src/npc/*.txt) chưa có bằng Codex. Hỏi người dùng trước khi chạy.
# bash art-src/run_npc_sheets.sh [tấm ...]
set -u
# Có skill generate2dmedia thì dùng route_media.py, không thì gọi thẳng Codex CLI (codex_imagegen.py).
S="${ROUTE_MEDIA:-$HOME/.claude/skills/generate2dmedia/scripts/route_media.py}"
[ -f "$S" ] || S="$(cd "$(dirname "$0")" && pwd)/codex_imagegen.py"
CR=$(printf '\r')
cd "$(dirname "$0")/npc" || exit 1
if [ $# -eq 0 ]; then set -- $(ls *.refs | sed 's/\.refs$//'); fi
for k in "$@"; do
  [ -f "gen-$k/generated.png" ] && continue
  args=()
  while IFS= read -r line; do
    line="${line%"$CR"}"
    [ -n "$line" ] && args+=(--reference "$line")
  done < "$k.refs"
  if [ "${S##*/}" = codex_imagegen.py ]; then
    python -I -X utf8 "$S" --prompt-file "$k.txt" "${args[@]}" --out-dir "gen-$k" 2>&1 | tail -1 | cut -c1-90
  else
    python "$S" image --prompt-file "$k.txt" "${args[@]}" --size 1536x1024 --route codex-cli \
      --out-dir "gen-$k" --purpose "Lang Go NPC $k" --timeout 1500 2>&1 | tail -1 | cut -c1-70
  fi
done
