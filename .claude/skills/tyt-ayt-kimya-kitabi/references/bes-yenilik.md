# Beş yenilik: dört kitapta ortak ek sayfalar (9, 10, TYT, AYT)

Kullanıcı 29 Aralık 2026'da altı öneriden ilk beşini **bütün kitaplar** için seçti, sonra "skille bunları ekle" dedi. Karekodlu video istenmedi; yeniden önerme.

| # | Ek | Nerede | Sayfa | Modül | Soruların ve yazıların dosyası | Yer tutucu |
|---|---|---|---|---|---|---|
| 1 | **Talim** | her durağın sağ sayfası | 1 | `talim.py` | `uretec/talim.json` | `talim`, `talim-kose` |
| 2 | **3B sayfası** | ünitede bir | 1 | `uc_sayfa.py`, `uc_cisim.py` | `uretec/uc_sayfa.json` | `uc-sayfa` |
| 3 | **Çark** (kes, çevir) | kitapta bir yaprak | 2 | `cark.py` | yok, veri modülde | `cark-on`, `cark-arka`, `cark-hud` |
| 4 | **Sınav Radarı** (çıkmış soru sayımı) | konu sayfalarındaki kutu | – | `radar.py`, `cikmis_sorular.json` | yok, sayım hazır | `radar`, `radar-sayi` |
| 5 | **Mini sınav** | ünite sonu | 2 (AYT 4) | `mini_sinav.py` | `uretec/mini_sinav.json` | `mini-sinav` |

Beşi de hazır ve denendi (`deneme-sonuclari.md`). İlk örnek: TYT Mol Kavramı; sayfaları ve soruları Drive'dadır, depoda değildir. Modüller `kitap-eki/` içindedir. Json alanlarının tam listesi her modülün başındaki açıklamada yazar; json yazmadan önce ilk 60 satırını oku.

**Kod kuralı.** Yeni özellik `stil.css`, `kur_ortak.py` ya da `render.js` içine yazılmaz; `kitap-eki/` altında ayrı modül olur. Modülü çağırmayan ünitenin çıktısı değişmez.

**Onay kuralı.** Hazır 11 üniteye uygulamak ayrı onay ister ve 9/03 deneme baskısının kâğıt sonucunu bekler (köşe katlama, 3B gözlük). Yeni yazılan sayfalar (TYT, AYT, 9/06–9/10) baştan bu düzenle yapılır.

**Depo kuralı.** Depo herkese açıktır. Soruların, cevapların ve sayfa metninin durduğu dosyalar (`talim.json`, `mini_sinav.json`, `uc_sayfa.json`, `sablon.html`) buraya konmaz; yalnız araç konur.

## Kurulum (bütün ekler için aynı)

**1. Kitabı aç.** Yalnız gereken dosyalar iner, birkaç saniye sürer; ekleri `yerel-ortak/` içine de kopyalar. Aynı klasörle yeniden çalıştırınca ünite ekler, modülleri tazeler.

```bash
S=$(git rev-parse --show-toplevel)/.claude/skills/tyt-ayt-kimya-kitabi      # bu skill, tam yol
bash $S/scripts/kitap_dali.sh <klasör> 9-sinif-yerel/04-periyodik-tablo
cd <klasör>/kitap/9-sinif-yerel/04-periyodik-tablo
```

**2. `uretec/kur.py`**: `u = KO.Unite(…)` satırından sonra. Yalnız kullandıklarını yaz; Talim, 3B ve mini sınav json dosyasını ister, yoksa kurulum durur.

```python
import talim, uc_sayfa, radar, mini_sinav, cark  # noqa: E402
talim.bagla(u)
uc_sayfa.bagla(u)
radar.bagla(u)                 # mini sınavdan ÖNCE: ilk sayfadaki radar kutusu buradan gelir
mini_sinav.bagla(u)
cark.bagla(u)                  # kitap meta.json "sinif" alanından okunur (9, 10, "TYT", "AYT")
```

Yeni sayfaların numarasını aynı dosyadaki `SAYFA` (üst şeritteki yer, altbilgi yazısı, akçe çubuğu %) ve `SIMDI` (üst şeritteki nokta) sözlüklerine ekle. Akçe kazandırmayan ekte (3B, çark, mini sınav) çubuk bir önceki sayfanınki kalır.

**3. `uretec/sablon.html`**: `<head>` içine, ünitenin kendi `<style>` bölümünden sonra, kullandıklarının stili; `<body>` içine sayfalar.

```html
{{talim-stil}}{{uc-stil}}{{radar-stil}}{{mini-stil}}{{cark-stil}}
</head>
…
<section class="sayfa s3">{{zemin}}{{hud|3}}{{cini}}{{talim|3}}{{alt|3|kose-on}}</section>
<section class="sayfa s12 uc-sayfa">{{zemin}}{{hud|12}}{{cini}}{{uc-sayfa|12}}{{alt|12}}</section>
<section class="sayfa s14">{{zemin}}{{hud|14}}{{cini}}{{mini-sinav|14}}{{alt|14}}</section>
<section class="sayfa s15">{{zemin}}{{hud|15}}{{cini}}{{mini-sinav|15}}{{alt|15}}</section>
<section class="sayfa s17 cark-sayfa">{{zemin}}{{cark-hud|17}}{{cini}}{{cark-on}}{{alt|17}}</section>
<section class="sayfa s18 cark-sayfa">{{zemin}}{{cark-hud|18}}{{cini}}{{cark-arka}}{{alt|18}}</section>
```

| Ek | Hangi sayfada başlar | Neden |
|---|---|---|
| Talim | tek (sağ) | Sağ alt köşesi katlanır, karşısında anlatım durur |
| Mini sınav | çift (sol) | İki sayfa karşı karşıya gelir; çevirmeden çözülür |
| Çarkın ön yüzü | tek (sağ), kitabın sonunda | Yaprak kesilir; arka yüz hemen ardındaki sayfadır |

Hazır üniteler 15 ya da 16 sayfadır (9/03: 26). 15 sayfalık ünitede mini sınav 16–17'ye oturur. 16 sayfalıkta araya tek sayfalık bir ek girer: 17 3B sayfası, 18–19 mini sınav. Numara zorlanmaz.

**4. `uretec/dogrula.py`**: en alttaki `D.sonuc()` satırından önce.

```python
import talim, uc_sayfa, radar, mini_sinav, cark
from dogrula_ortak import sayfa_oku
ek_html = sayfa_oku(__file__)            # unite.html
talim.denetle(__file__, ek_html); uc_sayfa.denetle(__file__, ek_html)
radar.denetle(ek_html); mini_sinav.denetle(__file__, ek_html); cark.denetle(ek_html)
```

`radar.denetle` hazır ünitelerdeki elle yazılmış "sık sorulur ●●●" kutularını da hata sayar; onları `{{radar|…}}` ile değiştir.

**5. Kur ve denetle.** İlk komut yazarken, ikincisi teslimden önce:

```bash
python3 uretec/kur.py && bash uretec/olc.sh && node ../../yerel-ortak/ek_olc.js unite.html; python3 uretec/dogrula.py | grep "HATA\|SONUÇ"
bash $S/scripts/nushalar.sh . <hedef klasör> [dosya adı]     # öğrenci, öğretmen, siyah beyaz, matbaa CMYK + bütün denetimler
```

`ek_olc.js` üst üste binen kutuları, köşeye ya da çarka giren kartı, sığmayan ters yazıyı ve öğretmen şeridinin altında kalan yazıyı bulur; `render.js` bunları görmez. Kendi başına öğretmen nüshası için: `node ../../yerel-ortak/ek_olc.js unite.html ogretmen`.

**6. Betiğin göremediği iki şey.**
- **Sorular:** cevap anahtarını görmeyen bir danışman ajana (`opus-danisman`) çözdür. Soruları cevapsız, düz metin olarak ver; cevap dizisini ve yalnız sorunlu maddeleri iste. İşlem yapmadan elenen şıkkı, iki anlama gelen kökü ve eksik nedeni ancak böyle görürsün.
- **Görüntü:** sayfaları 900 piksele küçültüp bir yardımcı ajana baktır, kısa metin raporu iste.

### Kısa yazım (json dosyalarındaki bütün metinlerde)

| Yaz | Sayfada | Yaz | Sayfada |
|---|---|---|---|
| `{H2O}`, `{Ca(OH)2}` | H₂O, Ca(OH)₂ | `^63Cu` | ⁶³Cu |
| `6,02·10^23` | 6,02·10²³ | `Ca^{2+}`, `Cl^{−}` | Ca²⁺, Cl⁻ (yükte süslü ayraç şart) |
| `N_A`, `n_{gaz}` | alt simge | `<b>…</b>`, `<span class="cizgi-alti">…</span>` | kalın, altı çizili |

- Ondalık virgülle, çarpma `·`, bölme `÷`, eksi `−` ile yazılır. Çözüm satırındaki her "… = …" işlemi yeniden hesaplanır.
- `hesap` alanı Python'dur: `NA`, `M["Fe"]`, `mk("CO2")` (mol kütlesi), `atom("CO2")` (atom sayısı), `formul("CO2")["O"]`, `yakin(a, b)`.
- Şablondaki `{{…}}` içinde `{ }` ve `|` kullanılamaz: formülü `H<sub>2</sub>O` diye yaz.

## 1. Talim

Üç basamak, 8 soru, 50 akçe. Adlar Ahilik sırasından gelir; Üstad adı zor sorular sayfasında kalır.

| Basamak | Soru | Akçe | Ne ister |
|---|---|---|---|
| Çırak | 3 | 5 | Tek adım: doğru mu yanlış mı, tablo tamamlama, kısa cevap |
| Kalfa | 3 | 5 | İki adım: hesap, geriye gitme, sıralama |
| Usta | 2 | 10 | Beş şıklı sınav sorusu; 9, 10 ve TYT'de TYT düzeyi, AYT'de AYT düzeyi (`"alt"` alanı) |

- Bütün sorular sol sayfada öğretilenle çözülür. Her sorunun sol sayfada bir dönüş adresi vardır; adres bulunamıyorsa soru o durağa ait değildir.
- İlk soru sol sayfadaki örneğin aynısı olmaz. Bir çözüm hem ileri hem geri sorulur.
- Soruların istediği sabit ya da atom kütleleri sayfanın başında yazar (`"sabit"`).
- Her yanlış şık gerçek bir hatadan doğar: hesabı `"hesap"`, nedeni `"neden"` alanına yazılır, betik ikisini de denetler.
- Neden cümlesi o şıktaki **bütün** hatayı söyler. Yargılı soruda yanlış değerlendirilen her yargı anılır: "I yanlış, II doğru: 5 · 0,1 = 0,5 mol." Hepsi tek bir yanılgıdan doğuyorsa o yanılgının hesabı `"sanki"` alanına yazılır; betik, o hesabın tam bu şıkka vardığını denetler.
- Sıralama sorusunda verilerin yalnız birine bakmak doğru sırayı vermez. Öğrenci molleri hiç kullanmadan, yalnız molekülün atom sayısına bakarak doğruyu buluyorsa sayıları değiştir. Betik bunu da denetler.
- Köşedeki cevap, sol sayfada gösterilen yöntemin verdiği biçimde yazılır (2 · 6,02 = 12,04·10²³); öğrenci kendi sonucunu tanısın.
- Köşedeki cevap kısa olur (sekizinci satırda yalnız bir harf sığar). Bu yüzden testler sona konur.

**Hangi ünitede hangi düzen**

| Ünite | Düzen | Cevaplar |
|---|---|---|
| Yeni yazılanlar (TYT, AYT, 9/06–9/10) | Sol anlatım, sağ tam sayfa (`talim`) | Köşe. Arkadaki sol sayfanın sol alt 64 × 64 mm'si boş bırakılır (`talim-kose`) |
| Tek sayfalık duraklar (9/03 dışındaki 10 hazır ünite) | Durak sol sayfaya geçer, talim karşısına eklenir; ünite durak sayısı kadar uzar | Arkadaki sayfanın sol altındaki kart kaldırılabiliyorsa köşe; kaldırılamıyorsa `"cevap": "ters"` (aynı sayfada ters yazılı kutu) |
| 9/03 (sağ sayfaları dolu) | Yarım sayfa (`talim-basamak`): 6 soru, 30 akçe; "Kendini dene" ve "Hızlı görev" yerine | Köşe zaten var: tek cevap yerine liste (`talim-kose`) |

Şablonda: soru sayfası `{{talim|3}}` ve `{{alt|3|kose-on}}`; hemen arkasındaki sayfa `{{talim-kose|3}}` ve `{{alt|4|kose-arka}}`; yarım sayfa düzeni `{{talim-basamak|3|cirak|kalfa}}`. Katlamayı kâğıtta dene: `python3 yerel-ortak/talim.py <ünite> 3` tek yapraklık deneme dosyası yapar; arkalı önlü, uzun kenardan çevirerek, %100 ölçekte basılır.

`meta.json > akce_toplam` yeni toplama göre değişir; unvan eşikleri aynı oranda kaydırılır.

## 2. 3B sayfası

Kırmızı–camgöbeği gözlükle bakılan tam sayfa. Hazır örneği "1 mol ne kadar yer tutar?": demir, su ve tuz küpleri **gerçek boydadır**, öğrenci cetvelle ölçer.

- Ünite başına bir sayfa, renkli. Gözlük şablonu kitapta bir kez basılır. Bonus sayfadır, akçe vermez.
- Her 3B resmin yanında küçük düz resmi durur: gözlüğü olmayan ve siyah beyaz çalışan öğrenci bilgiyi oradan alır.
- Sayfanın bir işi olsun: ölç, say, karşılaştır. Süs için 3B yapılmaz.
- Kartlar: `uc` (resim, yazı, isteğe bağlı tablo), `kilit`, `dikkat`, `unutma` (toplam 3–4), `dene` (kısa sorular, cevabı ters yazılı).
- Metindeki sayı `"denetim": [["28 cm", "mol_kenari('gaz')"]]` ile hesaba bağlanır. `"gercek": true` olan resimde küpün boyu basılan resimden ölçülür.
- **Köşesi dolu sayfa:** arkasında talim varsa `"kose": "arka"` (sol alt 64 × 64 mm önceki sayfanın cevaplarıdır), kendi köşesi katlanıyorsa `"kose": "on"`. Üstte 191 mm, köşenin yanında 129 × 51 mm yer kalır; dar alana giren kartlar `"alt"` listesine yazılır (3 kısa soru ya da iki hap + 2 soru).
- **Yeni sahne:** motorda molekül ve kristal kurucuları hazırdır (`ch4`, `nh3`, `h2o`, `co2`, `bf3`, `nacl`, `elmas`, `grafit`, `buz`, `gaz_kutusu`, `hidrasyon:Na` …); listesi `yerel-ortak/cizim/uc_boyut.py` içindeki `KATALOG`. Başka sahne, ünitenin `uretec/sahneler_unite.py` dosyasında `uc_cisim.Cisim` döndüren bir fonksiyondur; `mol_uclu` ve `mol_gaz` örnek alınır.
- İki göz resmi arasındaki kayma en çok 3 mm'dir; denetim ölçer. Gözlükle ancak kâğıtta denenir.

## 3. Çark

İki kâğıt disk, ortasından çatal çiviyle birleşir. **Ön yüz element çarkı** (Z 1–20: elementi tepeye getir; dizilimi, yaygın iyonu, periyodu ve grubu pencereden oku). **Arka yüz mol çarkı** (n = m/M: kütle ile mol kütlesini hizala, kırmızı ok molü gösterir).

| Kitap | Ön yüz | Arka yüz |
|---|---|---|
| 9 | katman dizilimi (2·8·1) | sade: ad, sınıf, iyon kuralı (mol 9'da yok) |
| 10, TYT | katman dizilimi | mol çarkı |
| AYT | orbital dizilimi ([Ne] 3s² 3p⁴) | mol çarkı |

- Kitapta bir yapraktır, **sonuna** konur, arkalı önlü basılır (uzun kenardan çevirerek).
- Çarkı kullandıran en az bir soru, ilgili durağın taliminde olur.
- Sayfanın üst şeridi `{{hud|…}}` değil `{{cark-hud|…}}` ile yazılır.
- Kesmeden denemek için: `python3 ../../yerel-ortak/cark.py <ünite.pdf> <ön yüzün PDF sırası> <hedef klasör>` diskleri PDF'ten keser, birleştirir, döndürür; resimlerde pencere ile yazının hizasına bakılır.

## 4. Sınav Radarı (çıkmış soru sayımı)

Kutudaki sayı ÖSYM'nin 2018–2026 kitapçıklarından gelir: "TYT'de **2 soru**" ve dokuz yıl kutucuğu. Tablolar, yöntem, kutuya ne yazılacağı ve yeni yılın eklenmesi: `cikmis-sorular.md`.

- `{{radar|10.1.2|Soruda <b>molekül</b> mü, <b>atom</b> mu isteniyor?}}`: kod ünite (10.1), konu (10.1.2) ya da kazanım (10.1.2.1) olabilir; `10.1.2+10.1.4` birlikte sayar. Üçüncü alan `uzat` olursa kutu kalan yeri doldurur.
- Hazır ünitedeki elle yazılmış kutuda yalnız `<span class="siklik">…</span>` yerine `{{radar-sayi|9.2.1}}` koymak yeter.
- Hangi konudan kaç soru çıktığına planlarken bak: `python3 $S/kitap-eki/radar.py 10.1`.

## 5. Mini sınav

| Kitap | Soru | Süre | Sayfa | Dayanak (2026-YKS kılavuzu) |
|---|---|---|---|---|
| 9, 10, TYT | 7 | 10 dakika | 2: 1–4, 5–7 + sonuç | TYT: 120 soru, 165 dakika; kimya 7 |
| AYT | 13 | 30 dakika | 4: 1–4, 5–8, 9–12, 13 + sonuç | AYT: sayısal aday 180 dakikada iki test, 80 soru çözer; kimya 13 |

Son sayfada işaretleme kutuları, net hesabı (doğru − yanlış ÷ 4), "yanlışın hangi duraktan" tablosu ve ters yazılı anahtar vardır. Hepsi `mini_sinav.json` dosyasından çıkar. Akçe vermez; ölçüsü nettir.

```json
{"ust": "Van Gölü Turu · ünite sonu", "baslik": "Mini <em>sınav</em>", "kod": "10.1",
 "ipucu": "Önce <b>mole git</b>, sonra istenen birime dön.", "sayfalar": {"14": [1, 2, 3, 4], "15": [5, 6, 7]},
 "sorular": [
  {"durak": 3, "soru": "36 g su kaç moldür? <span class=\"sabit\">(H = 1, O = 16 g/mol)</span>",
   "siklar": {"A": {"metin": "0,5", "hesap": "mk('H2O') / 36", "neden": "Ters böldün: 18 ÷ 36 = 0,5."},
              "B": {"metin": "2", "hesap": "36 / mk('H2O')", "dogru": true}, "C": {"…": "…"}},
   "cozum": "36 ÷ 18 = 2 mol"},
  {"durak": 1, "soru": "1 mol {CO2} ile ilgili,", "son": "yargılarından hangileri doğrudur?",
   "yargilar": [{"metin": "3 mol atom içerir.", "dogru": true, "hesap": "yakin(atom('CO2'), 3)"}, {"…": "…"}],
   "siklar": {"A": {"kume": ["I"], "neden": "III’ü atladın: …"}, "B": {"kume": ["I", "III"]}, "…": "…"},
   "cozum": "…"}]}
```

Yazarken (✓ = betik denetler):

- ✓ Her duraktan en az bir soru; durakların sayfası sınavdan önce.
- ✓ Beş şık, tek doğru. Her yanlış şıkkın hesabı ve nedeni var, sayılar küçükten büyüğe.
- ✓ Cevap harfleri dengeli: bir harf TYT'de en çok 3, üst üste en çok 2 kez.
- ✓ Yargılı soru sayısı gerçek orana yakın: TYT'de 7 soruda 2–3 (betik 1–4'e izin verir).
- ✓ Normal şartlarda gaz hacmi soran soruda "gaz ideal kabul edilecektir" notu var; 22,4 L sorunun içinde verilmez ve başka bir soru onu ele vermez.
- ✓ Kısaltma açılır: "Avogadro sayısı = 6,02·10^23".
- Sabitler sınavdaki gibi sorunun içinde, ayraçta yazar. Konu etiketi yazılmaz: hangi durağın sorusu olduğunu öğrenci sınavdan sonra tablodan görür.
- Şık işlem yapmadan elenmesin. 22 g'lık karışımda "32 g" şıkkı boştur.
- Uzun sözlü şıklarda `"dizilis": "tek"` (alt alta) ya da `"iki"`; "hangisinin kütlesi en büyüktür" türünde `"sec": "en büyük"`.
- 4 kart sığar; kart taşarsa kökü kısalt, resmi küçült. Yazıyı küçültme.

## Hazır ünitelerde ne eklenir

3B konuları kitap dalındaki `kitap/gelistirme/uc-boyut/README.md` 8. bölümden alındı.

| Ünite | Durak | Talim düzeni | 3B sayfasının konusu |
|---|---|---|---|
| 9/01 Günlük Hayatta Kimya | 5 | tam sayfa | seçilmedi |
| 9/02 Kimyasal Güvenlik | 5 | tam sayfa | seçilmedi |
| 9/03 Atom ve Yapısı | 6 | yarım sayfa | var (s. 8–9: orbitaller, alfa tanecikleri) |
| 9/04 Periyodik Tablo | 5 | tam sayfa | tablonun üstünde yükselen sütunlar: atom yarıçapı |
| 9/05 Periyodik Özellikler | 6 | tam sayfa | aynı tabloda iyonlaşma enerjisi, elektronegatiflik |
| 10/01 Kimyasal Değişimler | 6 | tam sayfa | tepkimeden önce ve sonra moleküller: CH₄ + 2O₂ |
| 10/02 Mol Kavramı | 5 | tam sayfa | 1 mol ne kadar yer tutar: su, tuz, demir, gaz |
| 10/03 Stokiyometri | 6 | tam sayfa | sınırlayıcı bileşen kutusu |
| 10/04 Gazlar | 5 | tam sayfa | gaz kutusu, yarı hacim |
| 10/05 Çözünme ve Çözünürlük | 6 | tam sayfa | tuzun köşesinden kopan iyon, su kabuğu |
| 10/06 Derişim Birimleri | 5 | tam sayfa | derişik ve seyreltik kutular |

Toplam 60 durak. 9/03 için 6 × 6, ötekiler için 54 × 8 soru: 468 yeni soru. Bu yüzden ünite ünite ilerlenir.
