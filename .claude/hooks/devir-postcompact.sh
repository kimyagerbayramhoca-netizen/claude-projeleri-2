#!/usr/bin/env bash
# DEVİR MODU — PostCompact
# Sıkıştırma özetini (devir belgesi) .claude/devir/ altına kaydeder.
set -u
input=$(cat)
dir="${CLAUDE_PROJECT_DIR:-$PWD}/.claude/devir"
mkdir -p "$dir"
ts=$(date +%Y%m%d-%H%M%S)
file="$dir/DEVIR-$ts.md"
summary=$(printf '%s' "$input" | jq -r '.compact_summary // .summary // empty' 2>/dev/null)
trigger=$(printf '%s' "$input" | jq -r '.trigger // "?"' 2>/dev/null)
session=$(printf '%s' "$input" | jq -r '.session_id // "?"' 2>/dev/null)
{
  echo "# Devir belgesi — $ts"
  echo
  echo "- Tetikleyici: $trigger (auto = bağlam %40 eşiği)"
  echo "- Oturum: $session"
  echo
  if [ -n "$summary" ]; then
    printf '%s\n' "$summary"
  else
    echo "_Özet hook girdisinde bulunamadı; ham girdi:_"
    echo '```json'
    printf '%s\n' "$input"
    echo '```'
  fi
} > "$file"
cp "$file" "$dir/SON-DEVIR.md"
printf '{"systemMessage":"Devir modu: bağlam sıfırlandı, devir belgesi kaydedildi → .claude/devir/DEVIR-%s.md"}\n' "$ts"
