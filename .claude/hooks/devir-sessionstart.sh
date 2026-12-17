#!/usr/bin/env bash
# DEVİR MODU — SessionStart (compact / clear / resume)
# Sıfırlamadan sonra modele son devir belgesini okumasını söyler.
dir="${CLAUDE_PROJECT_DIR:-$PWD}/.claude/devir"
[ -f "$dir/SON-DEVIR.md" ] || exit 0
jq -n --arg p "$dir/SON-DEVIR.md" '{hookSpecificOutput:{hookEventName:"SessionStart",additionalContext:("DEVİR MODU: Bağlam sıfırlandı. İşe devam etmeden önce son devir belgesini oku: " + $p + " — \"Sıradaki adımlar\" bölümünden devam et ve kullanıcıya kaldığın yeri tek cümleyle bildir.")}}'
