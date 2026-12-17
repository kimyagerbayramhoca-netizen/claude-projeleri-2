# Devir modu: bağlam %40 eşiği + devir belgesi hook'ları (tüm oturumlar)
mkdir -p /opt/devir /etc/claude-code
cat > /opt/devir/devir.sh <<'DEVIR_EOF'
#!/usr/bin/env bash
# DEVİR MODU (genel) — kullanım: devir.sh pre|post|start|esik
# Projenin kendi devir hook'ları varsa onlar çalışır, bu sessiz kalır.
P="${CLAUDE_PROJECT_DIR:-$PWD}"
[ -f "$P/.claude/hooks/devir-precompact.sh" ] && exit 0
in=$(cat); D="$HOME/.claude/devir/$(basename "$P")"; mkdir -p "$D"
j(){ jq -r "$1" <<<"$in" 2>/dev/null; }
B="Amaç; Yapılanlar (dosya yolları, commit'ler, komutlar); Şu anki durum;"
B="$B Sıradaki adımlar (numaralı); Kararlar ve gerekçeleri;"
B="$B Önemli bağlam (hatalar, çözümler, kullanıcı tercihleri); Açık sorular"
ts=$(date +%Y%m%d-%H%M%S)
case "$1" in
pre)
  echo "DEVİR MODU: Bu özeti, işi sıfırdan devralacak bir oturum için"
  echo "eksiksiz bir Türkçe DEVİR BELGESİ olarak şu başlıklarla yaz: $B."
  echo "Bağlamı hiç görmemiş biri yalnızca bununla devam edebilmeli." ;;
post)
  s=$(j '.compact_summary // .summary // empty'); F="$D/DEVIR-$ts.md"
  { echo "# Devir belgesi — $ts ($(j '.trigger // "?"'))"; echo
    if [ -n "$s" ]; then printf '%s\n' "$s"
    else echo '_Özet alanı yok; ham girdi:_'; printf '%s\n' "$in"; fi
  } > "$F"
  cp "$F" "$D/SON-DEVIR.md"
  echo "{\"systemMessage\":\"Devir modu: bağlam sıfırlandı, belge: $F\"}" ;;
start)
  [ -f "$D/SON-DEVIR.md" ] || exit 0
  m="DEVİR MODU: Bağlam sıfırlandı. Önce son devir belgesini oku: $D/SON-DEVIR.md"
  m="$m — Sıradaki adımlardan devam et, kullanıcıya kaldığın yeri tek cümleyle söyle."
  jq -n --arg m "$m" \
    '{hookSpecificOutput:{hookEventName:"SessionStart",additionalContext:$m}}' ;;
esik)
  tp=$(j '.transcript_path // empty'); sid=$(j '.session_id // "x"')
  ev=$(j '.hook_event_name // "PostToolUse"'); [ -f "$tp" ] || exit 0
  q='select(.type=="assistant" and (.isSidechain|not) and .message.usage)'
  q="$q"'|.message.usage|((.input_tokens//0)+(.cache_read_input_tokens//0)'
  q="$q"'+(.cache_creation_input_tokens//0))'
  u=$(tail -n 400 "$tp" | jq -r "$q" 2>/dev/null | tail -1); [ -n "$u" ] || exit 0
  e=${DEVIR_ESIK:-42}; pct=$(( u * 100 / ${DEVIR_PENCERE:-1000000} ))
  f="$D/.esik-$sid"
  if [ "$pct" -lt "$e" ]; then rm -f "$f"; exit 0; fi
  [ -f "$f" ] && exit 0; touch "$f"
  m="DEVİR MODU: Bağlam %$pct doldu (eşik %$e). Başka iş yapmadan"
  m="$m Türkçe devir belgesi yaz (başlıklar: $B),"
  m="$m $D/DEVIR-$ts.md ve $D/SON-DEVIR.md dosyalarına kaydet,"
  m="$m sonra kullanıcıya /clear yazmasını söyle."
  s="Devir modu: bağlam %$pct — devir belgesi yazılıyor, ardından /clear yazın."
  jq -n --arg e "$ev" --arg m "$m" --arg s "$s" \
    '{systemMessage:$s,hookSpecificOutput:{hookEventName:$e,additionalContext:$m}}' ;;
esac
DEVIR_EOF
chmod +x /opt/devir/devir.sh
h(){ echo "[{\"matcher\":\"$2\",\"hooks\":[{\"type\":\"command\",\"command\":\"/opt/devir/devir.sh $1\",\"timeout\":15}]}]"; }
jq -n --argjson a "$(h pre 'auto|manual')" --argjson b "$(h post 'auto|manual')" \
  --argjson c "$(h start 'compact|clear|resume')" --argjson d "$(h esik '*')" \
  '{env:{CLAUDE_AUTOCOMPACT_PCT_OVERRIDE:"40"},hooks:{PreCompact:$a,PostCompact:$b,
  SessionStart:$c,UserPromptSubmit:$d,PostToolUse:$d}}' > /opt/devir/ayar.json
M=/etc/claude-code/managed-settings.json
if [ -f "$M" ]; then jq -s '.[0] * .[1]' "$M" /opt/devir/ayar.json > "$M.yeni" && mv "$M.yeni" "$M"
else cp /opt/devir/ayar.json "$M"; fi
