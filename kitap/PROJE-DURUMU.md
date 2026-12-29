# Kimya Rotası · Kısa devam notu

Yeni oturumda yalnızca bunu oku. Ayrıntı gerekirse `kitap/PROJE-AYRINTI.md` içinde ilgili başlığı bul ve yalnız o bölümü oku.

## TYT/AYT konu anlatımı kitapları

- Bu iş `claude/upbeat-rubin-zlk1sh` dalında yürüyor (birleşince ana hatta): skill `.claude/skills/tyt-ayt-kimya-kitabi`, iş günlüğü `isler/2026-12-29-tyt-ayt-kimya-konu-anlatimi-kitaplari/IS.md`. Oradan sürdür; `kitap/SKILL-DEVIR.md` eskidi.
- Bu daldaki hazır üniteler temel alınır. Gereken üniteyi ayrı klasöre skill'in `scripts/kitap_dali.sh` betiği açar.
- Otomatik sıfırlama sınırı 100 binde kalıyor (kullanıcı kararı), yeniden sorma.
- Karar bekleyenler: hedef sınav yılı, kitap boyu ve kâğıt, haritanın konu başına mı ünite başına mı olacağı.

## Hazır ünitelerde giderilen eski kusurlar (29 Aralık 2026, kullanıcı onayladı)

- **Üst şerit, 11 ünite:** uzun yer adlarında akçe kutusu sayfanın sağından taşıyordu, 65 sayfada kesikti. Şimdi sığmayan 99 sayfada rota adı yazılmıyor, durak ve yer adı kalıyor. Ünitenin `uretec/kur.py` dosyasında tek satır: `sayfa_duzeni.serit(u)`. `yeni_unite.py` ile açılan üniteye de eklenir.
- **9/03:** s.12'de üst üste binen kartlar ayrıldı. Dört Sınav Radarı kutusunda "sık sorulur" yerine gerçek soru sayısı ve yıllar var: `{{radar-sayi|kazanım}}`, `yerel-ortak/radar.py`, `cikmis_sorular.json`.
- **10/05 s.2:** çözünme çiziminde kristalde 4 artı 4 eksi iyon var, ayrılınca aynı sekiz iyon kalıyor. `dogrula.py` bunu sayfadan sayar.
- 9/03 dışındaki on ünite yeniden kurulunca Kasım'daki yazı tipi düzeltmesi de sayfalara geçti: ortak rozet yazıları Baloo oldu, taşan yok. Dokuz ünitenin kendi çizimlerinde (9/03 ve 10/02 dışında, `uretec/*.py`) ad hâlâ tırnaksız; o yazılar Nunito görünüyor.
- `onizleme/` görüntüleri bilerek yenilenmedi (170 dosya, 181 MB; her oturum bütün depoyu indiriyor). Güncel olan PDF'lerdir. Önizleme gerekirse `render.js` üretir; toplu kayıtta dışarıda bırak.
- **9/05 ve 10/05:** mühürlerin altında "VAN GÖLÜ TURU" yazıyordu; şimdi "MADEN YOLU II" ve "PAMUKKALE–AFYON". Ortak çizimin varsayılanı Van Gölü'dür: `yeni_unite.py` ile açılan her ünitenin `kur.py` dosyasında `muhur` yer tutucusu yolun adıyla tanımlanır. `dogrula.py` adı sayfadan denetler.
- **9/03 s.2 ve s.4:** üç balonun ok ucu bir harfi kapatıyordu; uç artık yazının altında (`::after { z-index: -1 }`, ünitenin `sablon.html` dosyasında). Resimli romanın balonu ortak `stil.css`'ten gelir (`.pano .konus::after`), ortak dosyaya dokunulmadı; o bölüm başka üniteye taşınırsa aynı satır gerekir.
- Görüldü, dokunulmadı: 9/01, 9/03 ve 10/01'de mührün altındaki uzun ad ortadaki "YANLIŞ" ya da "DOĞRU" yazısına hafifçe değiyor (mühür 17 mm, büyütünce belli oluyor). Çözümü 10/05'in `kur.py` dosyasındaki `muhur` işlevi.

## Kurallar
Depo kökündeki `CLAUDE.md` dosyasında; oturum başında kendiliğinden yüklenir.

## Şu an
- Kullanıcı "başla" dedi (21 Kasım 2026): yaygınlaştırma planı (AYRINTI §4) başladı. Şimdilik yalnız tasarım yapılıyor.
- Adım 1 bitti: özellikler ortak kütüphanede. API: `yerel-ortak/TASARIM-SISTEMI.md` §16; örnek: `yerel-ortak/katalog/bilesenler/`.
  - Tırnaksız font hatası ortak kodda düzeltildi; biten üniteler 29 Aralık 2026'da yeniden kuruldu ve kontrol edildi.
  - `yeni_unite.py` iskelete sınıfa göre `palet` alanını koyuyor (9 → `cini-toprak`, 10 → `gol-rasathane`; `--palet` seçeneği var).
- Adım 2: 9/03 pilotu kuruldu (16 → 26 sayfa; dogrula 324 denetim doğru, taşma yok, Type 3 = 0). Planı ve sapmalar: `9-sinif-yerel/03-atom-ve-yapisi/PILOT-PLAN.md` §0.1.
  - Kullanıcı onayladı ("olur yap bakalım"): ünitenin 10 sayfa uzaması, iki sayfa 3B, ünite başına 1600 akçe (Kalfa 450, Usta 900, Üstad 1300).
  - Deneme baskısı hazır ve gönderildi: `9-sinif-yerel/03-atom-ve-yapisi/DENEME-BASKISI.md` ve `03-atom-ve-yapisi-deneme.pdf` (10 sayfa, A4). Kâğıt geri bildirimi bekleniyor. Bütün ünitelere ancak bu geri bildirim ve onaydan sonra geçilir.
  - Çerçeve kaynağı (`yerel-cerceve/uretec/sayfalar.py`) 1600'e güncellendi. Çerçeve, üniteler 1600'e dönünce yeniden kurulacak (adım 4).
  - 3. adım hazırlığı (22 Kasım 2026): `yeni_unite.py` iskeleti 1600 düzeninde (Hülasa → Katla 40 → Karma 160; tek durak sayısında Hülasa'dan önce akçesiz bonus sayfa; 4/5/6 durakta 16/18/18 sayfa; 5 ve 6 duraklı denemeler kur, dogrula, olc ve Type 3 denetiminden geçti).
    Ortak akçe rayı parametreli: `{{info|akce_rayi|ÜSTAD|1600}}`; varsayılan 1400, çünkü öteki üniteler 3. adıma kadar 1400'de kalıyor. 9/03 bu ortak rayı kullanıyor (çıktısı değişmedi).
  - 9/06 Şifreli Kapı kelimesi: **İYONİK** (6 soru; kullanıcı seçti, 22 Kasım 2026). Yanlış harfler başka Türkçe kelime kurmamalı (bkz. `gelistirme/katla/README.md`).

## Durum
- **Klasik tasarım:** 16 ünitenin hepsi tamam (`kitap/9-sinif`, `kitap/10-sinif`).
- **Yeni tasarım** (`kitap/*-sinif-yerel`; ortak kod `kitap/yerel-ortak`, belgesi `yerel-ortak/TASARIM-SISTEMI.md`):
  - Tamam: 10/01–10/06, 9/03, 9/04, 9/05.
  - Son kontrol bekliyor: 9/01 ve 9/02 (doğrulamaları geçiyor).
  - Başlanmadı: 9/06–9/10. Rotaları: `yerel-ortak/ROTALAR.md`.
- **Kitap çerçevesi:** `kitap/yerel-cerceve`; birleşik kitabı `kitap_yerel.js` kurar.
- **Özellik örnekleri** (`kitap/gelistirme`):
  - Hap Bilgi ailesi, konu karakterleri, karma paletler (9. sınıf "Çini ve Toprak", 10. sınıf "Göl ve Rasathane")
  - 3B gözlük (`uc-boyut`), katlama (`katla`)
  - Kullanıcı hepsini beğendi; katla ve 3B'nin ağırlığı fazla olsun istiyor.
- **Yeni fikir örnekleri** (`kitap/gelistirme/yeni-fikirler`): Usturlap Çarkı, Gizli cevap, Kâğıtta animasyon, Ustanın Sırrı (ebru). Kullanıcıya gönderildi, görüşü bekleniyor.

## Kullanıcıdan beklenenler
1. **Deneme baskısının kâğıt sonucu** (3B derinliği, katlama, gözlük; tablo `DENEME-BASKISI.md` içinde). İyiyse onayla plan sürer: bütün üniteler → birleşik kitaplar (AYRINTI §4).
2. **Yeni fikir örneklerine görüş** ve kitaba hangi oranda gireceği. Seçilmemiş öteki fikirler: AYRINTI §5.
3. **Eski kararlar:**
   - Kitap adı ve yazar
   - Elektronegatiflik değerleri (şu an Pauling ölçeği kullanılıyor)
   - Roma rakamından önce boşluk olacak mı

## Komutlar
- Ünite: `cd <ünite> && python3 uretec/kur.py && python3 uretec/dogrula.py && bash uretec/olc.sh`
- Sürümler: `node kitap/yerel-ortak/render.js <ünite> --hepsi`
- Kontrol: `pdffonts x.pdf | grep -c "Type 3"` → 0 olmalı
- Kayıt: `git add -A kitap ':!kitap/kimya-rotasi-*-yerel*.pdf' ':!kitap/*-sinif-yerel/*/onizleme/*'`, ardından commit ve push