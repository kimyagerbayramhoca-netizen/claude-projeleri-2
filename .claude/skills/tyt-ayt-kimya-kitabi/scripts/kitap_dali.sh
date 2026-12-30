#!/bin/bash
# kitap_dali.sh: kitap dalını ayrı bir klasöre açar (yalnız gereken dosyalar iner) ve skill'in eklerini yerel-ortak'a koyar.
#   bash kitap_dali.sh <hedef klasör> [ünite …]
#   bash kitap_dali.sh /tmp/kimya 9-sinif-yerel/04-periyodik-tablo 10-sinif-yerel/02-mol-kavrami
# Aynı klasörle yeniden çalıştırınca yeni üniteyi ekler ve ekleri tazeler; var olan dosyalara dokunmaz.
# Klasör skill deposunun dışında dursun. Kitap dalına push etmek için kullanıcıdan izin iste.
set -euo pipefail
DAL=claude/max-file-upload-limit-62wc8f
[ $# -ge 1 ] || { sed -n '2,6p' "$0" | cut -c3-; exit 1; }
S=$(cd "$(dirname "$0")/.." && pwd); H=$1; shift
# uretec klasörleri hep iner (küçüktür): bazı dogrula.py dosyaları komşu ünitenin, çerçevenin ya da eski sınıf klasörünün verisini okur
ORTAK=(/CLAUDE.md '/kitap/*.md' /kitap/fontlar/ /kitap/yerel-ortak/ /kitap/yerel-cerceve/rotalar.json /kitap/yerel-cerceve/uretec/
       '/kitap/9-sinif/*/uretec/' '/kitap/9-sinif-yerel/*/uretec/' '/kitap/10-sinif-yerel/*/uretec/')
UNITE=(); for u in "$@"; do u=${u#kitap/}; u=${u%/}; UNITE+=("/kitap/$u/" "!/kitap/$u/onizleme/"); done
if [ ! -d "$H/.git" ]; then
  git clone -q --depth 1 --filter=blob:none --no-checkout --single-branch --branch "$DAL" "$(git -C "$S" remote get-url origin)" "$H"
  git -C "$H" sparse-checkout set --no-cone "${ORTAK[@]}" ${UNITE[@]+"${UNITE[@]}"}
  git -C "$H" checkout -q
elif [ ${#UNITE[@]} -gt 0 ]; then
  git -C "$H" sparse-checkout add "${UNITE[@]}"
fi
for u in "$@"; do u=${u#kitap/}; git -C "$H" cat-file -e "HEAD:kitap/${u%/}" 2>/dev/null || { echo "HATA: kitap/$u bu dalda yok. Üniteler:"; git -C "$H" ls-tree -d --name-only HEAD kitap/9-sinif-yerel/ kitap/10-sinif-yerel/; exit 2; }; done
# yalnız dosyalar (önbellek klasörü değil); harita iki kitapta da kullanılır, plan_veri.py Sınav Radarı'na durakları verir
cp "$S"/kitap-eki/*.* "$S/scripts/akil_haritasi.py" "$S/plan/plan_veri.py" "$H/kitap/yerel-ortak/"
echo "hazır: $H/kitap  (ekler yerel-ortak/ içinde; bu dala kayıt yalnız kullanıcı isterse yapılır)"
