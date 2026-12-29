#!/bin/bash
# nushalar.sh: ünitenin bütün nüshalarını kurar, denetler ve hedef klasöre koyar (öğrenci, öğretmen, siyah beyaz, matbaa CMYK).
#   bash nushalar.sh <ünite klasörü> <hedef klasör> [dosya adı] [kuse|hamur]
#   bash nushalar.sh /tmp/kimya/kitap/9-sinif-yerel/04-periyodik-tablo /tmp/teslim 9-04-periyodik-tablo
# Günlükler <hedef>/gunluk/ içindedir. Önce bir kez: bash araclari_kur.sh
# Çıkış kodu: 0 temiz · 1 kurulamadı · 2 düzeltilecek kusur var (taşma, çakışma, yanlış hesap, Type 3, ön kontrol hatası)
set -uo pipefail
[ $# -ge 2 ] || { sed -n '2,6p' "$0" | cut -c3-; exit 1; }
export PYTHONDONTWRITEBYTECODE=1
S=$(cd "$(dirname "$0")" && pwd); U=$(cd "$1" && pwd) || exit 1; mkdir -p "$2/gunluk"; C=$(cd "$2" && pwd); G=$C/gunluk
KOK=$(basename "$U"); AD=${3:-$KOK}; KAGIT=${4:-kuse}; KUSUR=0
O=$U; while [ "$O" != / ] && [ ! -d "$O/yerel-ortak" ]; do O=$(dirname "$O"); done; O=$O/yerel-ortak
[ -f "$O/ek_olc.js" ] || { echo "HATA: $O/ek_olc.js yok; önce kitap-eki/* dosyalarını yerel-ortak/ içine kopyala (kitap_dali.sh)"; exit 1; }
cd "$U" || exit 1
python3 uretec/kur.py > "$G/kur.log" 2>&1 && python3 uretec/kur.py --fotokopi >> "$G/kur.log" 2>&1 || { tail -5 "$G/kur.log"; echo "HATA: ünite kurulamadı"; exit 1; }
grep -i "uyarı" "$G/kur.log"
( node "$O/render.js" .; node "$O/ek_olc.js" unite.html ) > "$G/ogrenci.log" 2>&1 &
( node "$O/render.js" . --ogretmen --baski; node "$O/ek_olc.js" unite.html ogretmen ) > "$G/ogretmen.log" 2>&1 &
( node "$O/render.js" . --fotokopi; node "$O/ek_olc.js" unite-fotokopi.html ) > "$G/siyah-beyaz.log" 2>&1 &
python3 uretec/dogrula.py > "$G/dogrula.log" 2>&1 &
wait
bak() { # ad, günlük, aranan satır: yoksa kusurdur
  if grep -q "$3" "$G/$2.log"; then echo "temiz  $1"; return; fi
  KUSUR=2; echo "KUSUR  $1 → $G/$2.log"
  { if [ "$2" = dogrula ]; then grep "^HATA" "$G/$2.log"; tail -2 "$G/$2.log"; else grep "^s[0-9]*: \|HATA\|taş" "$G/$2.log" | grep -v "'de bitiyor"; fi; } | head -12 | cut -c1-200 | sed 's/^/         /'; }
bak "öğrenci: taşma" ogrenci "^Taşma yok"; bak "öğrenci: yerleşim" ogrenci "^yerleşim temiz"
bak "öğretmen: taşma" ogretmen "taşma yok"; bak "öğretmen: yerleşim" ogretmen "^yerleşim temiz"
bak "siyah beyaz: yerleşim" siyah-beyaz "^yerleşim temiz"; bak "hesaplar: $(grep -c '^OK' "$G/dogrula.log") denetim" dogrula "SONUÇ: hepsi doğru"
ELLE=$(grep -c '^ELLE' "$G/dogrula.log"); [ "$ELLE" = 0 ] || echo "bak    $ELLE sözlü bilgi hesapla değil sayfadaki sözle bağlandı; doğruluğunu danışmana sor (gunluk/dogrula.log, ELLE satırları)"
grep "BİLGİ:" "$G/dogrula.log" | cut -c1-300 | sed 's/^ *BİLGİ:/bak   /'
cp "$KOK.pdf" "$C/$AD.pdf"; cp "$KOK-ogretmen.pdf" "$C/$AD-ogretmen.pdf"; cp "$KOK-fotokopi.pdf" "$C/$AD-siyah-beyaz.pdf"
BASLIK=$(sed -n 's#.*<title>\(.*\)</title>.*#\1#p' unite.html | head -1)
python3 "$S/baskiya_hazirla.py" "$KOK-baski.pdf" -o "$C/$AD-matbaa-cmyk.pdf" --baslik "${BASLIK:-$AD}" --kagit "$KAGIT" > "$G/cmyk.log" 2>&1 || { KUSUR=2; echo "KUSUR  CMYK → $G/cmyk.log"; tail -4 "$G/cmyk.log"; }
if [ -f "$C/$AD-matbaa-cmyk.pdf" ]; then
  python3 "$S/on_kontrol.py" "$C/$AD-matbaa-cmyk.pdf" --boy 210x297 > "$G/on-kontrol.log" 2>&1 || true
  if grep -q "^ *HATA" "$G/on-kontrol.log"; then KUSUR=2; echo "KUSUR  ön kontrol"; else echo "temiz  ön kontrol"; fi
  grep "HATA\|UYARI" "$G/on-kontrol.log" | cut -c1-200 | sed 's/^/         /'
fi
for f in "$C/$AD".pdf "$C/$AD"-*.pdf; do
  t=$(pdffonts "$f" 2>/dev/null | grep -c "Type 3"); [ "$t" = 0 ] || KUSUR=2
  echo "$(basename "$f") · $(pdfinfo "$f" | awk '/^Pages/{print $2}') sayfa · $(du -h "$f" | cut -f1) · Type 3: $t"
done
[ $KUSUR = 0 ] && echo "SONUÇ: bütün nüshalar temiz" || echo "SONUÇ: düzeltilecek kusur var"
exit $KUSUR
