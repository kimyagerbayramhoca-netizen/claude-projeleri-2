#!/bin/bash
# nushalar.sh: üniteyi kurar ve denetler; hedef klasör verilirse bütün nüshaları oraya koyar (öğrenci, öğretmen, siyah beyaz, matbaa CMYK).
#   bash nushalar.sh <ünite klasörü>                                           yazarken: kur, taşma, yerleşim, hesaplar (birkaç saniye)
#   bash nushalar.sh <ünite klasörü> <hedef klasör> [dosya adı] [kuse|hamur]   teslimden önce: dört nüsha ve bütün denetimler
#   bash nushalar.sh /tmp/kimya/kitap/9-sinif-yerel/04-periyodik-tablo /tmp/teslim 9-04-periyodik-tablo
# Günlükler <hedef>/gunluk/ içindedir. CMYK için önce bir kez: bash araclari_kur.sh
# Çıkış kodu: 0 temiz · 1 kurulamadı · 2 düzeltilecek kusur var (taşma, çakışma, yanlış hesap, örnek kalmış soru, Type 3, ön kontrol hatası)
set -uo pipefail
[ $# -ge 1 ] || { sed -n '2,7p' "$0" | cut -c3-; exit 1; }
export PYTHONDONTWRITEBYTECODE=1
S=$(cd "$(dirname "$0")" && pwd); U=$(cd "$1" 2>/dev/null && pwd) || { echo "HATA: $1 klasörü yok"; exit 1; }
[ -f "$U/uretec/kur.py" ] || { echo "HATA: $U/uretec/kur.py yok; ünite klasörünü ver"; exit 1; }
HEDEF=${2:-}; KOK=$(basename "$U"); AD=${3:-$KOK}; KAGIT=${4:-kuse}; KUSUR=0; EN=12
if [ -n "$HEDEF" ]; then mkdir -p "$HEDEF/gunluk"; C=$(cd "$HEDEF" && pwd); G=$C/gunluk; else G=$(mktemp -d); EN=40; fi
O=$U; while [ "$O" != / ] && [ ! -d "$O/yerel-ortak" ]; do O=$(dirname "$O"); done; O=$O/yerel-ortak
[ -f "$O/ek_olc.js" ] || { echo "HATA: $O/ek_olc.js yok; önce kitap-eki/* dosyalarını yerel-ortak/ içine kopyala (kitap_dali.sh)"; exit 1; }
cd "$U" || exit 1
kur() { python3 uretec/kur.py "$@" >> "$G/kur.log" 2>&1 || { tail -5 "$G/kur.log"; echo "HATA: ünite kurulamadı (günlük: $G/kur.log)"; exit 1; }; }
: > "$G/kur.log"; kur; [ -z "$HEDEF" ] || kur --fotokopi
grep -i "uyarı" "$G/kur.log"
SB=0; grep -q '<section class="sayfa s1 sb ' unite.html && SB=1        # soru bankası: sütunlar, şıklar ve çalışma yeri ayrıca ölçülür
olc() { node "$O/ek_olc.js" "$@"; [ $SB = 0 ] || node "$O/sb_olc.js" "$@" | sed 's/^yerleşim temiz/soru sayfaları temiz/'; }
( node "$O/render.js" .; olc unite.html ) > "$G/ogrenci.log" 2>&1 &
if [ -n "$HEDEF" ]; then
  ( node "$O/render.js" . --ogretmen --baski; olc unite.html ogretmen ) > "$G/ogretmen.log" 2>&1 &
  ( node "$O/render.js" . --fotokopi; olc unite-fotokopi.html ) > "$G/siyah-beyaz.log" 2>&1 &
  node "$S/gri_bak.js" unite-fotokopi.html > "$G/gri-bak.log" 2>&1 &       # renkli kalan öğe, "mavi ok" gibi söz, küçük çizim yazısı
else
  olc unite.html ogretmen > "$G/ogretmen.log" 2>&1 &                       # kırmızı cevaplar satırı uzatır: öğrencide sığan sayfa burada taşabilir
fi
python3 uretec/dogrula.py > "$G/dogrula.log" 2>&1 &
wait
bak() { # ad, günlük, aranan satır: yoksa kusurdur
  if grep -q "$3" "$G/$2.log"; then echo "temiz  $1"; return; fi
  KUSUR=2; echo "KUSUR  $1 → $G/$2.log"
  { if [ "$2" = dogrula ]; then grep "^HATA" "$G/$2.log"; tail -2 "$G/$2.log" | sed 's/: \[.*//'; else grep "^s\.\?[0-9]*\( (kimlik\|: \)\|HATA\|taş\|Error" "$G/$2.log"; fi; } | head -$EN | cut -c1-260 | sed 's/^/         /'; }
bak "öğrenci: taşma" ogrenci "^Taşma yok"; bak "öğrenci: yerleşim" ogrenci "^yerleşim temiz"
[ $SB = 0 ] || bak "öğrenci: soru sayfaları" ogrenci "^soru sayfaları temiz"
if [ -n "$HEDEF" ]; then
  bak "öğretmen: taşma" ogretmen "taşma yok"; bak "öğretmen: yerleşim" ogretmen "^yerleşim temiz"
  bak "siyah beyaz: yerleşim" siyah-beyaz "^yerleşim temiz"
  [ $SB = 0 ] || { bak "öğretmen: soru sayfaları" ogretmen "^soru sayfaları temiz"; bak "siyah beyaz: soru sayfaları" siyah-beyaz "^soru sayfaları temiz"; }
else
  bak "öğretmen: yerleşim" ogretmen "^yerleşim temiz"
fi
bak "hesaplar: $(grep -c '^OK' "$G/dogrula.log") denetim doğru" dogrula "SONUÇ: hepsi doğru"
grep -q "kutu taşması \[kose-ic" "$G/ogrenci.log" && echo "         (kose-ic: ters yazılı neden kutusu dolu; nedenleri kısalt, iki sütunda 7'şer satır var, satır yaklaşık 45 karakter)"
ELLE=$(grep -c '^ELLE' "$G/dogrula.log"); [ "$ELLE" = 0 ] || echo "bak    $ELLE sözlü bilgi hesapla değil \"dayanak\" sözüyle bağlandı; doğruluğunu danışmana sor (dogrula.log, ELLE satırları)"
grep "BİLGİ:" "$G/dogrula.log" | cut -c1-300 | sed 's/^ *BİLGİ:/bak   /'
[ $SB = 0 ] || grep "^BİLGİ" "$G/ogrenci.log" | sed 's/^BİLGİ */bak    /' | head -6
[ -z "$HEDEF" ] || grep "^bak\|Error" "$G/gri-bak.log" | cut -c1-300
grep "^TESTLER" "$G/dogrula.log" | sed 's/^TESTLER */testler  /'      # soru bankasında test test durum: biri bitince ötekilerin ÖRNEK kalması onu kusurlu yapmaz
echo "günlükler: $G/  (dogrula.log, ogrenci.log …)"
[ $KUSUR = 0 ] || echo "         HATA satırı, tutması gerekirken TUTMAYAN koşulu yazar. \"kimlik\", json'daki ve şablondaki sayfa numarasıdır."
if [ -z "$HEDEF" ]; then
  [ $KUSUR = 0 ] && echo "SONUÇ: temiz (öğrenci nüshası ve öğretmen yerleşimi; teslimden önce hedef klasörle çalıştır)" || echo "SONUÇ: düzeltilecek kusur var"
  exit $KUSUR
fi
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
