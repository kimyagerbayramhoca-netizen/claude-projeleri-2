# Konu anlatımının ekleri: Talim, 3B, çark, Sınav Radarı, mini sınav (9, 10, TYT, AYT)

Kullanıcı 29 Aralık 2026'da altı öneriden ilk beşini **bütün kitaplar** için seçti, sonra "skille bunları ekle" dedi. Karekodlu video istenmedi; yeniden önerme.

İçindekiler: [Talim](#1-talim) · [3B sayfası](#2-3b-sayfası) · [Çark](#3-çark) · [Sınav Radarı](#4-sınav-radarı-çıkmış-soru-sayımı) · [Mini sınav](#5-mini-sınav) · [Harita sayfaları](#6-harita-sayfaları) · [Hazır ünitelerde ne eklenir](#hazır-ünitelerde-ne-eklenir-9-ve-10-sınıf)

| # | Ek | Nerede | Sayfa | Modül | Soruların ve yazıların dosyası | Yer tutucu |
|---|---|---|---|---|---|---|
| 1 | **Talim** | her durağın sağ sayfası | 1 | `talim.py` | `uretec/talim.json` | `talim`, `talim-kose` |
| 2 | **3B sayfası** | ünitede bir | 1 | `uc_sayfa.py`, `uc_cisim.py` | `uretec/uc_sayfa.json` | `uc-sayfa` |
| 3 | **Çark** (kes, çevir) | kitapta bir yaprak | 2 | `cark.py` | yok, veri modülde | `cark-on`, `cark-arka`, `cark-hud` |
| 4 | **Sınav Radarı** (çıkmış soru sayımı) | konu sayfalarındaki kutu | – | `radar.py`, `cikmis_sorular.json` | yok, sayım hazır | `radar`, `radar-sayi` |
| 5 | **Mini sınav** | ünite sonu | 2 (AYT 4) | `mini_sinav.py` | `uretec/mini_sinav.json` | `mini-sinav` |
| 6 | **Boş ve dolu harita** | ünite sonu, arka arkaya iki sayfa | 2 | `harita.py` | `uretec/harita.json` | `harita` |
| | Notlar sayfası | mini sınavı sola, çarkı sağa düşürmek için | 1 | `sayfa_duzeni.py` | yok | `notlar` |

Beşi de hazır ve denendi (`deneme-sonuclari.md`). İlk örnek: TYT Mol Kavramı; sayfaları ve soruları Drive'dadır, depoda değildir. Modüller `kitap-eki/` içindedir. Json alanlarının tam listesi her modülün başındaki açıklamada yazar; json yazmadan önce ilk 60 satırını oku.

**Kod kuralı.** Yeni özellik `stil.css`, `kur_ortak.py` ya da `render.js` içine yazılmaz; `kitap-eki/` altında ayrı modül olur. Modülü çağırmayan ünitenin çıktısı değişmez.

**Onay kuralı.** Hazır 11 üniteye uygulamak ayrı onay ister ve 9/03 deneme baskısının kâğıt sonucunu bekler (köşe katlama, 3B gözlük). Yeni yazılan sayfalar (TYT, AYT, 9/06–9/10) baştan bu düzenle yapılır.

**Depo kuralı.** Depo herkese açıktır. Soruların, cevapların ve sayfa metninin durduğu dosyalar (`talim.json`, `mini_sinav.json`, `uc_sayfa.json`, `sablon.html`) buraya konmaz; yalnız araç konur.

**Üniteye koymak tek komuttur** (`scripts/ek_kur.py`): sayfaları yerleştirir, soruları ÖRNEK olarak açar. Sayfa sırası, numaralar, akçe, denetim ve nüshalar: `uniteye-ekleme.md`. Bu dosya eklerin **kendi kurallarıdır**.

**Soru yazmanın ortak kuralları başka yerdedir.** Kısa yazım (`{H2O}`, `10^23`), hesaba ve söze bağlama (`"hesap"`, `"dayanak"`), çeldirici, çözüm uzunluğu, `"taslak"` satırı: `soru-yazimi.md`. Yazmaya başlamadan önce onu, 2028 kitaplarında ayrıca `plan.py TYT 9.4` durak kartını oku.

## 1. Talim

Dört sayfalık durakta (sık çıkan ya da yeni konu) üç sayfa anlatım ve örnek vardır, Talim yine son sağ sayfadadır ve yine 8 sorudur.

Üç basamak, 8 soru. Adlar Ahilik sırasından gelir; Üstad adı zor sorular sayfasında kalır. Akçe yalnız TYT ve AYT'de yazılır (toplam 50); 9 ve 10'da sayfa bonustur, `"akce": 0`.

| Basamak | Soru | Akçe | Ne ister |
|---|---|---|---|
| Çırak | 3 | 5 | Tek adım: doğru mu yanlış mı, tablo tamamlama, kısa cevap |
| Kalfa | 3 | 5 | İki adım: hesap, geriye gitme, sıralama |
| Usta | 2 | 10 | Beş şıklı sınav sorusu; 9, 10 ve TYT'de TYT düzeyi, AYT'de AYT düzeyi (`"alt"` alanı) |

- Bütün sorular sol sayfada öğretilenle çözülür. Her sorunun sol sayfada bir dönüş adresi vardır; ifadeleri iki ayrı kutuya dayanan soru iki adreste geçebilir (`"donus"`: `"baslik"` o sayfadaki bir başlığın aynısıdır); adres bulunamıyorsa soru o durağa ait değildir.
- İlk soru sol sayfadaki örneğin aynısı olmaz. Bir çözüm hem ileri hem geri sorulur.
- Soruların istediği sabit ya da atom kütleleri sayfanın başında yazar (`"sabit"`).
- **Çözüm alanı** soruya göre: yazılmazsa en az 10 mm; tek satırlık işlemde `"alan": "tek"` (7 mm); hesap istemeyen sözlü soruda `"alan": "yok"`. Sayfa sığmıyorsa önce buna bak, yazıyı küçültme.
- **Eksi sayı** (AYT, entalpi) olduğu gibi yazılır: "4 · (−394) + 2272 = 696". Betik eksi sonucu ve "≈" ile yuvarlanan işlemi de yeniden hesaplar.
- Her yanlış şık gerçek bir hatadan doğar: hesabı `"hesap"`, nedeni `"neden"` alanına yazılır, betik ikisini de denetler.
- Neden cümlesi kısadır, bir satır yaklaşık 45 karakterdir. Kutuda iki sütunda yedişer satır vardır: 10 nedenin en çok 4'ü iki satır olabilir.
- Neden cümlesi o şıktaki **bütün** hatayı söyler. Yargılı soruda yanlış değerlendirilen her yargı anılır: "I yanlış, II doğru: 5 · 0,1 = 0,5 mol." Hepsi tek bir yanılgıdan doğuyorsa o yanılgının hesabı `"sanki"` alanına yazılır; betik, o hesabın tam bu şıkka vardığını denetler.
- Sıralama sorusunda verilerin yalnız birine bakmak doğru sırayı vermez. Öğrenci molleri hiç kullanmadan, yalnız molekülün atom sayısına bakarak doğruyu buluyorsa sayıları değiştir. Betik bunu da denetler.
- Köşedeki cevap, sol sayfada gösterilen yöntemin verdiği biçimde yazılır (2 · 6,02 = 12,04·10²³); öğrenci kendi sonucunu tanısın.
- Köşedeki cevap kısa olur (sekizinci satırda yalnız bir harf sığar). Bu yüzden testler sona konur.

**Hangi ünitede hangi düzen**

| Ünite | Düzen | Cevaplar |
|---|---|---|
| TYT, AYT | Son sağ sayfa tam sayfa (`talim`); öncesi anlatım | Köşe. Arkadaki sol sayfanın sol alt 64 × 64 mm'si boş bırakılır (`talim-kose`). `ek_kur.py` önce `"ters"` ile kurar; köşeye çevrilişi `uniteye-ekleme.md` içinde |
| Yeni yazılacak 9/06–9/10 | Sol anlatım, sağ tam sayfa (`talim`) | Köşe. `ek_kur.py` önce `"ters"` ile kurar; köşeye çevrilişi `uniteye-ekleme.md` içinde |
| Tek sayfalık duraklar (9/03 dışındaki 10 hazır ünite) | Durak sol sayfaya geçer, talim karşısına girer; ünite durak sayısı kadar uzar | `"cevap": "ters"` (aynı sayfada ters yazılı kutu). Arkadaki sayfanın sol altındaki kart kaldırılabiliyorsa köşe |
| 9/03 (sağ sayfaları dolu) | Yarım sayfa (`talim-basamak`): 6 soru, 30 akçe; "Kendini dene" ve "Hızlı görev" yerine | Köşe zaten var: tek cevap yerine liste (`talim-kose`) |

Şablonda: soru sayfası `{{talim|3}}` ve `{{alt|3|kose-on}}`; hemen arkasındaki sayfa `{{talim-kose|3}}` ve `{{alt|4|kose-arka}}`; yarım sayfa düzeni `{{talim-basamak|3|cirak|kalfa}}`. Katlamayı kâğıtta dene: `python3 yerel-ortak/talim.py <ünite> 3` tek yapraklık deneme dosyası yapar; arkalı önlü, uzun kenardan çevirerek, %100 ölçekte basılır.

## 2. 3B sayfası

Kırmızı–camgöbeği gözlükle bakılan tam sayfa. Hazır örneği "1 mol ne kadar yer tutar?": demir, su ve tuz küpleri **gerçek boydadır**, öğrenci cetvelle ölçer.

- Ünite başına bir sayfa, renkli. Gözlük şablonu kitapta bir kez basılır. Bonus sayfadır, akçe vermez.
- Her 3B resmin yanında küçük düz resmi durur: gözlüğü olmayan ve siyah beyaz çalışan öğrenci bilgiyi oradan alır.
- Sayfanın bir işi olsun: ölç, say, karşılaştır. Süs için 3B yapılmaz. Sayılacak şeyin sayısı aynı sayfada yazmaz.
- Sayfa dolu dursun: 3–4 resim ya da daha büyük `"en"`, `"yuk"`. Satırların arasında 8 mm'den çok boşluk kalırsa `ek_olc.js` yazar.
- Kartlar: `uc` (resim, yazı, isteğe bağlı tablo), `kilit`, `dikkat`, `unutma` (toplam 3–4), `dene` (kısa sorular, cevabı ters yazılı).
- Metindeki sayı `"denetim": [["28 cm", "mol_kenari('gaz')"]]` ile hesaba bağlanır. `"gercek": true` olan resimde küpün boyu basılan resimden ölçülür.
- **Köşesi dolu sayfa:** arkasında talim varsa `"kose": "arka"` (sol alt 64 × 64 mm önceki sayfanın cevaplarıdır), kendi köşesi katlanıyorsa `"kose": "on"`. Üstte 191 mm, köşenin yanında 129 × 51 mm yer kalır; dar alana giren kartlar `"alt"` listesine yazılır (3 kısa soru ya da iki hap + 2 soru).
- **Yeni sahne:** resmin **adı** katalogdaysa başka bir şey yazılmaz (`ch4`, `nh3`, `h2o`, `co2`, `bf3`, `nacl`, `elmas`, `grafit`, `buz`, `gaz`, `kup`, `hid-na`, `hid-cl`; listesi `yerel-ortak/cizim/uc_boyut.py` içindeki `KATALOG`). Kendi adını verirsen `"yapi"` alanına kurucusu yazılır (`gaz_kutusu`, `hidrasyon:Na`, `mol_uclu` …). Başka sahne, ünitenin `uretec/sahneler_unite.py` dosyasında `uc_cisim.Cisim` döndüren bir fonksiyondur; `mol_uclu` ve `mol_gaz` örnek alınır.
- İki göz resmi arasındaki kayma en çok 3 mm'dir; denetim ölçer. Gözlükle ancak kâğıtta denenir.

## 3. Çark

İki kâğıt disk, ortasından çatal çiviyle birleşir. **Ön yüz element çarkı** (Z 1–20: elementi tepeye getir; dizilimi, yaygın iyonu, periyodu ve grubu pencereden oku). **Arka yüz mol çarkı** (n = m/M: kütle ile mol kütlesini hizala, kırmızı ok molü gösterir).

| Kitap | Ön yüz | Arka yüz |
|---|---|---|
| 9 | katman dizilimi (2·8·1) | sade: ad, sınıf, iyon kuralı (mol 9'da yok) |
| 10, TYT | katman dizilimi | mol çarkı |
| AYT | orbital dizilimi ([Ne] 3s² 3p⁴) | mol çarkı |

- Kitapta bir yapraktır, **sonuna** konur, arkalı önlü basılır (uzun kenardan çevirerek).
- Talim varsa, çarkı kullandıran en az bir soru ilgili durağın taliminde olur.
- Sayfanın üst şeridi `{{hud|…}}` değil `{{cark-hud|…}}` ile yazılır.
- Kesmeden denemek için: `python3 $K/kitap/yerel-ortak/cark.py <ünite.pdf> <ön yüzün PDF sırası> <hedef klasör>` diskleri PDF'ten keser, birleştirir, döndürür; resimlerde pencere ile yazının hizasına bakılır.

## 4. Sınav Radarı (çıkmış soru sayımı)

Kutudaki sayı ÖSYM'nin 2018–2026 kitapçıklarından gelir: "TYT'de **2 soru**" ve dokuz yıl kutucuğu. Tablolar, yöntem, kutuya ne yazılacağı ve yeni yılın eklenmesi: `cikmis-sorular.md`.

- **TYT ve AYT:** kod planın durağıdır: `{{radar|T9.4|Soruda <b>molekül</b> mü, <b>atom</b> mu isteniyor?}}`. Ünitenin tamamı `T9`, birden çok durak `T9.3+T9.4`, AYT `A6.3`, köprü `A0.3`. İki sınavda çıkanları birlikte sayar, hangisinde çıktığını yazar.
- **9 ve 10. sınıf:** kod eski programın ünitesi (10.1), konusu (10.1.2) ya da kazanımıdır (10.1.2.1); `10.1.2+10.1.4` birlikte sayar. İki programın kodları karışmasın: `kapsam.md`, "Kod uyarısı".
- Koyu yıl kutusu: soru bugün de aynı bilgiyle çözülür. Açık kutu: sorduğu bilgi programdan çıktı.
- Üçüncü alan `uzat` olursa kutu kalan yeri doldurur.
- Hazır ünitedeki elle yazılmış kutuda yalnız `<span class="siklik">…</span>` yerine `{{radar-sayi|9.2.1}}` koymak yeter.
- Hangi konudan kaç soru çıktığına planlarken bak: `python3 $S/kitap-eki/radar.py T9.4` ya da `10.1`.

## 5. Mini sınav

| Kitap | Soru | Süre | Sayfa | Dayanak (2026-YKS kılavuzu) |
|---|---|---|---|---|
| 9, 10, TYT | 7 | 10 dakika | 2: 1–4, 5–7 + sonuç | TYT: 120 soru, 165 dakika; kimya 7 |
| AYT | 13 | 30 dakika | 4: 1–4, 5–8, 9–12, 13 + sonuç | AYT: sayısal aday 180 dakikada iki test, 80 soru çözer; kimya 13 |

Son sayfada işaretleme kutuları, net hesabı (doğru − yanlış ÷ 4), "yanlışın hangi duraktan" tablosu ve ters yazılı anahtar vardır. Hepsi `mini_sinav.json` dosyasından çıkar. Akçe vermez; ölçüsü nettir.

AYT'de son sayfaya tek soru düşer. Boşluğu `"defter": 4` ile "Yanlış defterim" doldurur: öğrenci yanlış sorusunu yazar, nedenini işaretler (bilgi, işlem, dikkat), doğrusunu tek cümleyle kurar. Sayı, satır sayısıdır; alan yazılmazsa tablo basılmaz.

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
- ✓ Normal şartlarda gaz hacmi yalnız 9 ve 10. sınıfta sorulur (molar hacim yeni programda yok, TYT ve AYT'de sorulmaz). O soruda "gaz ideal kabul edilecektir" notu var; 22,4 L sorunun içinde verilmez ve başka bir soru onu ele vermez.
- ✓ Kısaltma açılır: "Avogadro sayısı = 6,02·10^23".
- ✓ `"kod"` kitabın sınavına uyar: TYT ve AYT kitabında planın ünitesi (`"T9"`, `"A6"`), 9 ve 10. sınıfta eski program kodudur (`"10.1"`; gaz yasaları 11.2'dir, kutu AYT'yi sayar).
- ✓ Yargılı şıklar hep aynı sırada: önce tekler, sonra ikililer (I ve II, I ve III, II ve III), sonra üçü.
- Sabitler sınavdaki gibi sorunun içinde, ayraçta yazar. Konu etiketi yazılmaz: hangi durağın sorusu olduğunu öğrenci sınavdan sonra tablodan görür.
- Şık işlem yapmadan elenmesin. 22 g'lık karışımda "32 g" şıkkı boştur.
- Uzun sözlü şıklarda `"dizilis": "tek"` (alt alta) ya da `"iki"`; "hangisinin kütlesi en büyüktür" türünde `"sec": "en büyük"`.
- 4 kart sığar; kart taşarsa kökü kısalt, resmi küçült. Yazıyı küçültme.

## 6. Harita sayfaları

Konu özeti akıl haritasıdır. Öğrenci önce boşunu kapalı kitapla doldurur, sonra sayfayı çevirip dolusuyla denetler; bu yüzden boş harita sağ sayfada, dolusu hemen arkasındadır.

- İkisi de `uretec/harita.json` dosyasından çizilir: `{{harita|bos}}`, `{{harita|dolu}}`; en ve boy verilebilir (`{{harita|dolu|186|140}}`, mm). Kutusu `<div class="harita-kutu">…</div>`.
- Soru bankasındaki aynı ünite bu haritayı açılışında hatırlatma haritası olarak kullanır; `sb_kur.py` dosyayı kendisi kopyalar. Bir haritayı iki kez yazma.
- Boş haritada bir boşluğun cevabı başka yerde açık yazıyorsa kurucu `UYARI` verir (yalnız sayı ve bağıntılarda).
- Yazım kuralları ve json biçimi: `gorsel-ve-akil-haritasi.md`.

## Hazır ünitelerde ne eklenir (9 ve 10. sınıf)

3B konuları kitap dalındaki `kitap/gelistirme/uc-boyut/README.md` 8. bölümden alındı. Radar kodu mini sınavın ilk sayfasındaki kutudadır; `ek_kur.py` kendisi yazar.

| Ünite | Durak | Talim düzeni | 3B sayfasının konusu | Radar kodu |
|---|---|---|---|---|
| 9/01 Günlük Hayatta Kimya | 5 | tam sayfa | seçilmedi | 9.1 |
| 9/02 Kimyasal Güvenlik | 5 | tam sayfa | seçilmedi | 9.1.4 |
| 9/03 Atom ve Yapısı | 6 | yarım sayfa | var (s. 8–9: orbitaller, alfa tanecikleri) | 9.2.1+9.2.2 |
| 9/04 Periyodik Tablo | 5 | tam sayfa | tablonun üstünde yükselen sütunlar: atom yarıçapı | 9.2.3 |
| 9/05 Periyodik Özellikler | 6 | tam sayfa | aynı tabloda iyonlaşma enerjisi, elektronegatiflik | 9.2.3 |
| 10/01 Kimyasal Değişimler | 6 | tam sayfa | tepkimeden önce ve sonra moleküller: CH₄ + 2O₂ | 10.1.3+10.3.2 |
| 10/02 Mol Kavramı | 5 | tam sayfa | 1 mol ne kadar yer tutar: su, tuz, demir, gaz | 10.1.2 |
| 10/03 Stokiyometri | 6 | tam sayfa | sınırlayıcı bileşen kutusu | 10.1.4 |
| 10/04 Gazlar | 5 | tam sayfa | gaz kutusu, yarı hacim | 11.2 (AYT) |
| 10/05 Çözünme ve Çözünürlük | 6 | tam sayfa | tuzun köşesinden kopan iyon, su kabuğu | 10.2.1 |
| 10/06 Derişim Birimleri | 5 | tam sayfa | derişik ve seyreltik kutular | 10.2.1 |

Toplam 60 durak. 9/03 için 6 × 6, ötekiler için 54 × 8 soru: 468 yeni soru. Bu yüzden ünite ünite ilerlenir.
