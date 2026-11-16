#!/usr/bin/env bash
# Vẽ các tấm NPC (art-src/npc/n*.txt) chưa có bằng Codex. Hỏi người dùng trước khi chạy.
# bash art-src/run_npc_sheets.sh [n1 n2 ...]
set -u
S="C:/Users/dien.phan/.claude/skills/generate2dmedia/scripts/route_media.py"
CR=$(printf '\r')
cd "$(dirname "$0")/npc" || exit 1
if [ $# -eq 0 ]; then set -- $(ls n*.refs | sed 's/\.refs$//'); fi
for k in "$@"; do
  [ -f "gen-$k/generated.png" ] && continue
  args=()
  while IFS= read -r line; do
    line="${line%"$CR"}"
    [ -n "$line" ] && args+=(--reference "$line")
  done < "$k.refs"
  python "$S" image --prompt-file "$k.txt" "${args[@]}" --size 1536x1024 --route codex-cli \
    --out-dir "gen-$k" --purpose "Lang Go NPC $k" --timeout 1500 2>&1 | tail -1 | cut -c1-70
done
