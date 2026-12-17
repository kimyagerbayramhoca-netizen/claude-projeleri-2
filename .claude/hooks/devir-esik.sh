#!/usr/bin/env bash
# DEVİR MODU — eşik bekçisi (UserPromptSubmit, PostToolUse)
# Otomatik sıkıştırma %40'ta devreye girmezse (ör. ayar oturum açıkken eklendiyse)
# bağlam DEVIR_ESIK yüzdesini geçince modele devir belgesini yazdırır.
input=$(cat)
tp=$(jq -r '.transcript_path // empty' <<<"$input"); sid=$(jq -r '.session_id // "x"' <<<"$input")
ev=$(jq -r '.hook_event_name // "PostToolUse"' <<<"$input")
[ -f "$tp" ] || exit 0
used=$(tail -n 400 "$tp" | jq -r 'select(.type=="assistant" and (.isSidechain|not) and .message.usage) | .message.usage | ((.input_tokens//0)+(.cache_read_input_tokens//0)+(.cache_creation_input_tokens//0))' 2>/dev/null | tail -1)
[ -n "$used" ] || exit 0
win=${DEVIR_PENCERE:-1000000}; esik=${DEVIR_ESIK:-42}
pct=$(( used * 100 / win ))
dir="${CLAUDE_PROJECT_DIR:-$PWD}/.claude/devir"; mkdir -p "$dir"; flag="$dir/.esik-$sid"
if [ "$pct" -lt "$esik" ]; then rm -f "$flag"; exit 0; fi
[ -f "$flag" ] && exit 0
touch "$flag"
msg="DEVİR MODU: Bağlam %$pct doldu (eşik %$esik). Şimdi başka iş yapmadan /devir komutunun talimatlarına göre devir belgesini yaz, .claude/devir/DEVIR-<tarih>.md ve .claude/devir/SON-DEVIR.md dosyalarına kaydet, sonra kullanıcıya /clear yazmasını söyle."
jq -n --arg e "$ev" --arg m "$msg" --arg p "$pct" '{systemMessage:("Devir modu: bağlam %"+$p+" — devir belgesi yazılıyor, ardından /clear yazın."),hookSpecificOutput:{hookEventName:$e,additionalContext:$m}}'
