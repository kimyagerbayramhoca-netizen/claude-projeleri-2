# Betiklerin son deneme sonuçları

Hangi betik neyle denendi, ne çıktı, ne denenmedi. En yenisi: [ÖSYM şablonları](#ösym-şablonları-180-sorunun-okunması-30-aralık-2026); ondan önce [İlk üniteler: TYT 1 ve AYT 1](#ilk-üniteler-tyt-1-ve-ayt-1-30-aralık-2026). Aşağıdaki ilk bölümler baskı betiklerinin denemesidir.

29 Aralık 2026 tarihinde, 26 sayfalık gerçek bir ünitenin taşmalı PDF’i, örnek kapak ve örnek akıl haritasıyla denendi. Bu dosya deneme çıktısından üretildi.

| Sonuç | Deneme |
|---|---|
| GEÇTİ | Araç kurulumu |
| GEÇTİ | Ön kontrol, RGB nüsha (26 sayfa) |
| GEÇTİ | CMYK çevirme, 26 sayfalık ünite |
| GEÇTİ | Ön kontrol, CMYK nüsha |
| GEÇTİ | Sırt ve forma hesabı (186 sayfa → 192, 10,2 mm) |
| GEÇTİ | Kapak yaprağı |
| GEÇTİ | Kapak CMYK ve ön kontrol |
| GEÇTİ | Akıl haritası |
| GEÇTİ | Akıl haritası CMYK |
| GEÇTİ | RGB ve CMYK sayfa karşılaştırması (en büyük ortalama fark 1.2/255) |

## CMYK nüshanın ön kontrolü

```
ÖN KONTROL · 03-cmyk.pdf · hedef CMYK · 0 hata, 5 uyarı
  UYARI  Sayfa sayısı 26: 4 katı değil, 2 sayfa eklenmeli
  UYARI  12 puntodan küçük 12715 yazı parçası 3 ya da 4 mürekkeple basılacak (s. 1, 2, 3, 4, 5, 6, 7, 8…): rengi sadeleştir
  UYARI  En küçük yazı 1.5 punto (s. 3); 1476 parça 6 puntonun altında
  UYARI  Kesim çizgisine değen 2 sözcük: s.17 “HÜLASA”, s.17 “·KATLA”
  UYARI  Kesime 4 mm’den yakın 279 sözcük: s.1 “KİMYA”, s.1 “ROTASI”, s.1 “9”
  BİLGİ  Kesim 210×297 mm · en az taşma 3.2 mm (istenen 3)
  BİLGİ  12 font gömülü, Type 3 yok
  BİLGİ  36 görsel · en düşük 298 ppi
  BİLGİ  RGB kalan öge: yok
  BİLGİ  PDF/X-4 etiketi var (bağımsız doğrulayıcıyla sınanmadı)
  BİLGİ  Toplam mürekkep en çok %288 (s. 19), sınır %300
```

## Çevirme özeti

```
CMYK hazır: 26 sayfa · profil FOGRA39L_coated.icc · 15.3 MB · 8 sn
  renk 58908 · siyaha alınan yazı 2642 · renk geçişi 1568 · görsel 116 · yaklaşık çevrilen geçiş 15 · farklı renk 471
```

## Kapağın ön kontrolü

```
ÖN KONTROL · kapak-cmyk.pdf · hedef CMYK · 0 hata, 0 uyarı
  BİLGİ  Sayfa sayısı 1
  BİLGİ  Kesim 430.2×297 mm · en az taşma 3.0 mm (istenen 3)
  BİLGİ  4 font gömülü, Type 3 yok
  BİLGİ  RGB kalan öge: yok
  BİLGİ  PDF/X-4 etiketi var (bağımsız doğrulayıcıyla sınanmadı)
  BİLGİ  Toplam mürekkep en çok %194 (s. 1), sınır %300
  BİLGİ  En küçük yazı 9 punto (s. 1)
```

## Denenmeyenler

- Kâğıt üzerinde baskı ve renk provası
- Bağımsız PDF/X-4 doğrulayıcısı
- `--profil`, 210×297 dışındaki iç sayfa boylarında gerçek içerik
- Akıl haritasında `alt` düğümleri ve dışarıdan SVG merkez şekli

## Göz kontrolü ve düzeltmeler (29 Aralık 2026)

İlk denemenin göz kontrolünde çıkan kusurlar düzeltildi; aynı 26 sayfalık ünite, örnek harita ve örnek kapakla yeniden denendi.

| Kusur | Düzeltmeden sonra ölçülen |
|---|---|
| 3B sayfada camgöbeği soluk gri-mavi | Camgöbeği piksellerde M ve Y %0 (önce %11–21 ve %27–33); kırmızıda C %0 |
| Açık mavi kart gri, küçük lacivert yazı siyah basılıyor | Kart açık mavi; 302 yazı parçası siyah + camgöbeği |
| Haritada üst üste sayılar değiyor, "2." satır sonunda kalıyor, "+1 ;" ayrılıyor | Sayılar arası en az 0,44 mm; sıra sayısı sözcüğüyle birlikte; noktalama kutuya bitişik |
| "Sınavda dikkat" kutuları elle yazmaya dar | En az 21 × 5,2 mm |
| Boşluklu haritanın yönergesi kâğıt kenarında, başlık çizgiye değiyor | Yönerge 8 mm içeride; çizgi aşağıda |
| Örnek harita kendi cevabını veriyor | Boşluklar değişti |
| Kapakta kesik altıgen, kenarda kıymık, sırtta alt yazı baskın, ortada büyük boşluk | Dördü de giderildi; uzun ad kendiliğinden küçülür, yine sığmazsa kod 2 |

Yeniden denenenler: harita dolu, boşluklu, `--basliksiz`, `--en 195 --boy 275`, 4 ve 7 dal (hepsi kod 0, Type 3 yok); kapak 210×297 ve 165×235, kısa, uzun ve sığmayan ad. Dolu ve boşluklu haritanın kutuları aynı yerde.
Bilinen: 3B çizimlerdeki koyu gri, düzeltmeden sonra biraz daha açık basılır. Kâğıtta gözlükle denenmedi.

## Uçtan uca deneme, sade sayfa (29 Aralık 2026, 1. sayfada durdu)

Kullanıcı sade tasarımı geri çevirdi; aşağıdaki sayfa kitaba girmez, araçlar kullanılabilir durumda.

Skill, ilk kez kullanan biri gibi izlenerek Mol Kavramı'ndan 4 sayfa yapılıyor: 2 anlatım, 1 akıl haritası, 1 soru. Sayfalar depoya konmaz.

| Sayfa | Sonuç |
|---|---|
| 1. anlatım (tanecik sayısı ve mol) | Sayfa denetimi 0 hata, 0 uyarı · 18 sayı ve çizim denetimi doğru · CMYK ön kontrol 0 hata, 0 uyarı · kesim 209,99 × 297,01 mm ölçüldü |

Denemede çıkan ve düzeltilen eksikler:

| Eksik | Çözüm |
|---|---|
| Konu anlatımı sayfasını dizen araç yoktu; 7. adım yalnız kitap dalındaki `render.js`'i gösteriyordu | `sayfa_yap.py`, `assets/sayfa.css`, `assets/sayfa-iskelet.html` |
| Ön kontrol küçük renkli yazıyı sayıyor ama hangisi olduğunu söylemiyordu | `sayfa_yap.py` yazıyı ve puntosunu söyler |
| Açık pembe ve camgöbeği kart zeminleri baskıda griye kaçıyordu | En çok iki mürekkep, oranı profilden. Açık zeminlerin ortalama renk farkı (ΔE) Mol sayfasında 2,6'dan 0,9'a, haritada 2,8'den 1,2'ye, 26 sayfalık ünitede 2,4'ten 1,6'ya indi |
| Betikler bilim ve anlatım kusurunu göremez. Bağımsız okuma buldu: mezürde okuma noktası, dizideki atom rengi, örnekte yalnız bölme yönü, alıştırmada zor sayı | Sayfa düzeltildi; kuralları `sayfa-tarifleri.md` ve `gorsel-ve-akil-haritasi.md` dosyalarına yazıldı |
| İki yönlü okun boyu her sayfada elle veriliyordu | `.ok` ve `.ok.geri` aralığı kendisi doldurur |

`sayfa_yap.py` ayrıca bilerek bozulan girdilerle sınandı: sığmayan içerik, kutusundan taşan, üst üste binen ve kesime yakın yazı, eksik resim, fontta olmayan işaret, emoji (hepsi kod 2); sağ ve sol sayfa birlikte, 165×235 mm boy ve 1. hamur kâğıt profili de denendi.

## Talim sayfası (29 Aralık 2026)

`kitap-eki/talim.py`, TYT Mol Kavramı 1. durakta gerçek sayfa olarak denendi. Sayfa ve sorular depoda değil.

| Deneme | Sonuç |
|---|---|
| TYT 1. durak, sayfa 2–3 | Taşma yok, üst üste binme yok, 96 denetim doğru; öğretmen, siyah beyaz ve baskı nüshaları temiz; Type 3 yok; CMYK ön kontrol 0 hata, 4 uyarı, en çok mürekkep %294 |
| 9. sınıf (`cini-toprak`) ve 10. sınıf (`gol-rasathane`) renkleri | Temiz |
| Gerçek 9/03 ünitesinin içinde: tam sayfa, yarım sayfa, cevap köşesi s. 4'te | Temiz (yalnız teknik deneme, ünite değişmedi) |
| `"cevap": "ters"` düzeni | Temiz |
| Bilerek bozulan 15 soru dosyası (yanlış cevap, iki doğru şık, yanlış işlem, eksik neden, sığmayan cevap, işlem yapmadan bulunan sıra …) ve uzatılmış metin | Hepsi hata kodu verdi |
| Bağımsız okuma: danışman ajan sekiz soruyu anahtarı görmeden çözdü | Sekiz cevap da aynı, bilim hatası yok. İki önemli kusur: sıralama molleri kullanmadan çözülüyordu; iki yanlış şıkkın nedeni eksikti. Dokuz küçük düzeltme. Hepsi yapıldı; önemli ikisi artık betikte denetleniyor |
| Katlanan köşenin arka rengi | Kesim çizgisinin 2,8 mm dışında da var (baskı dosyasından ölçüldü) |
| Köşe katlaması | Ekranda benzetildi: liste düz okunuyor. **Kâğıtta denenmedi** |

Ortak kodda görülen iki eksik, modülün içinde giderildi: `render.js` üst üste binen kutuları görmüyor (`ek_olc.js` görüyor); köşe rengi kesim payına uzanmıyordu.

## 3B sayfası, çark, Sınav Radarı, mini sınav (29 Aralık 2026)

Dört ek, TYT Mol Kavramı ünitesinde gerçek sayfa olarak denendi (yedi sayfa: 2, 3, 12, 14, 15, 17, 18). Sayfalar ve sorular depoda değil.

| Deneme | Sonuç |
|---|---|
| TYT ünitesi, bütün nüshalar (`nushalar.sh`) | Taşma yok, yerleşim temiz, denetimler doğru, Type 3 yok; CMYK 0 hata, 4 uyarı |
| Mini sınav 9 ve 10. sınıfta; AYT düzeninde (13 yer doldurma soru, 4 sayfa) | Temiz: 111, 111 ve 188 denetim |
| Çark 9, 10, TYT, AYT | Temiz. Diskler PDF'ten kesilip ekranda döndürüldü: pencerelerdeki yazı ve okun gösterdiği sayı doğru |
| 3B sayfası: köşesiz ve iki köşeli düzen | Temiz; küplerin boyu basılan resimden ölçüldü (fark en çok 0,3 mm) |
| Radar: sıfır soruluk konu, bir ünite, iki konu birlikte, AYT konusu, elle kurulmuş eski kutu | Sekiz kutunun sayısı ham veriden yeniden sayıldı, hepsi doğru |
| Çıkmış soru verisi | 180 sorunun hepsi iki okuyucu tarafından okundu; belgedeki tablolar veriyle karşılaştırıldı, fark yok |
| Bilerek bozma: 43 deneme (iki doğru şık, yanlış işlem, sığmayan yazı, eksik yıl, kayan ölçek, sızan ezber bilgisi …) | 43'ü de yakalandı |
| Yerleşim betiği, 11 hazır ünite (öğrenci ve öğretmen) | Yanlış alarm yok. Bir gerçek kusur buldu: 9/03 s. 12'de iki kart üst üste (sonra düzeltildi) |
| `kitap_dali.sh` | Bir ünite 2 saniyede açıldı (36 MB). 11 ünitenin hepsi o kopyada kuruldu, kendi denetimleri doğru |
| Danışman ajan yedi soruyu anahtarı görmeden çözdü | Yedi cevap da aynı. Sekiz öneri uygulandı; üçü (ideal gaz notu, açılmamış kısaltma, başka sorunun ele verdiği sayı) artık betikte |
| Göz kontrolü (14 sayfa) | Öğretmen nüshasının kırmızı şeridi bir yazının üstüne biniyordu; düzeltildi, betiğe eklendi |

## Ekleri üniteye koyma: `ek_kur.py` (29 Aralık 2026)

Ek sayfalar önce iki gerçek ünitede elle kondu (9/04 mini sınav ve çark, 10/05 Talim ve 3B sayfası; kitap dalı değiştirilmedi, denemeler geçici kopyada). Elle yapılan altı adım hataya açık çıktı; `ek_kur.py` bu yüzden yazıldı.

| Deneme | Sonuç |
|---|---|
| Tek komutla Talim + 3B + mini sınav + çark, 11 hazır ünite (üç eski kusuru giderilmiş hâliyle) | 11'i de temiz: taşma yok, yerleşim temiz, ünite başına 471–821 denetim doğru |
| Aynısı, `yeni_unite.py` ile açılan 4, 5 ve 6 duraklı boş üniteler | Temiz: 447, 502, 557 denetim |
| Örnek sorular silinmeden; `"taslak"` satırı silinip tek bir ÖRNEK sözü unutulduğunda | Denetim hata veriyor; yanlışlıkla basılamaz |
| Köşe durumları: ikinci kez çalıştırma, var olan soru dosyası, yanlış klasör, yanlış seçenek, yanlış konu kodu | Beşinde de hiçbir dosya değişmeden anlaşılır iletiyle durdu |
| Yalnız bazı ekler (`--yok 3b`, `--yok talim`, `--yok mini`, yalnız `--cark`) ve AYT düzeni (13 soru, 4 sayfa) | Temiz: 569, 327, 464, 208 ve 691 denetim |
| Gerçek sorularla 9/04 ve 10/05: öğrenci, öğretmen, siyah beyaz, matbaa nüshaları | Temiz: 295 ve 235 denetim, Type 3 yok, ön kontrol 0 hata |
| TYT Mol Kavramı ünitesi, bütün nüshalar | Temiz: 253 denetim |
| Bilerek bozma: 15 + 43 + 28 deneme | 86'sı da yakalandı |
| Danışman ajan 9/04 mini sınavını ve 10/05 Talim'ini anahtarı görmeden çözdü | 15 cevabın hepsi aynı; 9 sözlü bilginin işareti doğru. Altı ifade düzeltildi, kuralları `soru-yazimi.md` içinde |
| Skill'i ilk kez gören yardımcı ajan yalnız belgeyi izleyerek 10/06'ya beş eki koydu, 15 deneme sorusu yazdı | Kurulum çalıştı; dokuz yerde takıldı, dokuzu da giderildi (aşağıdaki son dört satır). O 15 soru danışmana gösterilmedi, kullanılmaz |
| Göz kontrolü, 14 sayfa (yardımcı ajan) | 9. sınıf çarkının arka yüzünde iki kusur: süsler kutunun üstüne biniyordu, dördüncü sorunun iki ayrı cevabı vardı. İkisi de düzeltildi; süs payı artık betikte (4,7 mm) |

Denemede çıkan ve düzeltilen eksikler:

| Eksik | Çözüm |
|---|---|
| Araya giren sayfa bütün numaraları kaydırıyor; göndermeler, harita ve katlanan köşe bozuluyordu | Numara kimliktir, basılan numara sıradan hesaplanır (`sayfa_duzeni.py`); sağda ve solda kalması gereken sayfalar denetlenir |
| Hesaplanamayan söz için "1 == 1" yazılabiliyordu | Boş hesap hatadır; sözlü bilgi sayfadaki cümleye bağlanır (`"dayanak"`) |
| Uzun yer adında üst şeridin sağ ucu kesiliyor (kitapta 65 sayfada vardı, düzeltildi) | `sayfa_duzeni.serit`: sığmayan sayfada rota adı yazılmaz |
| 3B sayfası yarı boş kalabiliyordu | `ek_olc.js` satır arası 8 mm'yi geçince yazar |
| 9 ve 10. sınıfta gaz yasaları gibi AYT konusunun kodu geri çevriliyordu | İki sınavın kodu da kabul edilir; TYT ve AYT kitabında edilmez |
| Yazarken denetim uzun bir komut zinciriydi | `nushalar.sh` hedef klasör verilmeden çalışınca yalnız öğrenci nüshasını birkaç saniyede kurar ve denetler |
| İletiler hangi sayfayı anlattığını ve ne yapılacağını söylemiyordu | Basılan numara ve kimlik birlikte yazılır; `uniteye-ekleme.md` içinde ileti tablosu |
| Yarım kalan ÖRNEK metin gözden kaçabiliyordu | Tek bir ÖRNEK sözü kalsa da denetim hata verir |
| Neden cümlelerinin ne kadar uzun olabileceği yazmıyordu | Ölçü belgede ve iletide: iki sütunda yedişer satır, satır yaklaşık 45 karakter |
| "Erimek" sözlükte suda çözünmeyi de karşılıyor; "K tuzu" potasyum sanılıyor; bir soru ötekinin cevabını şıkkında veriyor | Sorular düzeltildi, kural yazıldı |

## Hazır ünitelerdeki eski kusurların düzeltilmesi (29 Aralık 2026)

Üst şerit (11 ünite), 9/03 s. 12 ve radar kutuları, 10/05 s. 2 çizimi; sonra 9/05 ve 10/05 mühürlerindeki yol adı ile 9/03'teki balon uçları. Hepsi kitap dalına kaydedildi.

| Deneme | Sonuç |
|---|---|
| 11 ünite yeniden kuruldu, çizildi, ölçüldü (öğrenci ve öğretmen) | 0 hata, taşma yok, yerleşim temiz, Type 3 yok |
| 180 sayfa eski hâliyle karşılaştırıldı | Fark yalnız beklenen yerlerde: 99 sayfada üst şerit, 9/03'te beş sayfa, 10/05'te bir çizim; ayrıca ortak rozet yazıları (Kasım'daki yazı tipi düzeltmesi üniteler yeniden kurulunca geçti) |
| Yalnız kaydedilen dosyalarla temiz kopya | 11 `unite.html` bayt bayt, 11 PDF piksel piksel aynı çıktı |
| Göz kontrolü (iki yardımcı ajan): 99 şerit, altı sayfa | Yeni kusur yok; daha önce görülmemiş iki eski kusur bulundu (mühür adı, balon ucu) |
| Bu ikisi düzeltildi; 9/03, 9/05 ve 10/05 yeniden kuruldu | 331, 254 ve 174 denetim doğru. Fark yalnız 16 mühürde ve 9/03'te üç harfte; temiz kopyada aynı çıktı. Beş ek bu üç üniteye yeniden kuruldu, temiz |
| 11 ünitenin bütün balonlarında ok ucu uçlu ve uçsuz görüntüyle karşılaştırıldı | Harfe değen balon kalmadı |

**Denenmedi:** kâğıtta gözlük, kesme ve katlama; çarkın çatal çiviyle birleşmesi; AYT'de gerçek içerik.

## Soru bankası hattı ve plan (30 Aralık 2026)

Gerçek sorularla TYT 9 (Mol Kavramı) denendi: Test 9.4'ün on iki sorusu, bağlam testinin sekiz sorusu, hatırlatma haritası. Bütün kitabın hacmi örnek sorularla denendi. Sorular ve sayfalar depoda değil.

| Deneme | Sonuç |
|---|---|
| Plan denetimi (`plan.py --denetle`): 93 öğrenme çıktısı, 101 durak, 180 çıkmış soru, dört kitabın sayfaları | Temiz: 121 soru tam, 54 kısmen karşılık buldu, 5'inin konusu programda yok |
| Bütün soru bankaları örnek sorularla: TYT 14, AYT 12 ünite, iki sınavın denemeleri ve kitap sonu | Hepsi temiz; ünitelerde TYT 14 246, AYT 11 935 denetim. 26 ünite dört koldan 15 saniyede kuruldu |
| TYT 9, gerçek sorular | 378 denetim; yalnız örnek duran beş test beklenen hatayı veriyor. Taşma yok, yerleşim temiz |
| Dört nüsha (`nushalar.sh`), ünite ve kitap sonu | Temiz: Type 3 yok, CMYK ön kontrol 0 hata |
| Çözüm sayfasının hacmi | Çözüm başına ortalama 23,4 mm; bir sayfaya 33 çözüm sığıyor, plan 30 sayıyor |
| Radar kutusu yeni kodlarla (durak, ünite, birden çok durak, köprü, AYT), renkli ve siyah beyaz | Dokuz kutu doğru |
| Danışman ajan yirmi soruyu anahtarı görmeden çözdü | Yirmi cevap da aynı. On yedi maddelik eleştirisi işlendi; değişen sorular dört turda yeniden çözdürüldü (4, 3, 1 ve 1 soru), hepsi aynı. Yanlış yoldan doğru şıkka varan dört soru ve şıkları hesapsız elenen "kesinlikle" sorusu böyle bulundu |
| Göz kontrolü (yardımcı ajan, 16 sayfa: öğrenci, öğretmen, siyah beyaz, anahtar, çözüm) | Anahtar, işaretler ve çözümler aynı 20 harf. Üç küçük kusur bulundu, düzeltildi (aşağıdaki tablo) |
| Skill'i ilk kez gören yardımcı ajan yalnız belgeyi izleyerek TYT 11'i açtı, bir durak testi (on iki soru) yazdı | Test ilk denetimden hatasız geçti; on üç yerde takıldı, on üçü de kodda ya da belgede giderildi. O sorular danışmana gösterilmedi, kullanılmaz |
| Dayanak araması: konu anlatımı yokken ve yapay bir sayfayla varken | Yokken kaç sözün aranamadığını yazar; varken sayfada duran söz geçer, olmayan söz hata verir |
| Yön sözü denetimi ("yukarıdaki tablo", "aşağıdaki grafik") | 16 örnekte doğru; gerçek ve örnek sorularda yanlış alarm yok |
| Konu anlatımı iskeleti plan sırasında: TYT 9 (hazır ünitenin kopyası) ve TYT 7 (boş iskelet) | TYT 9 iki kez, ikincisi yalnız belge izlenerek kuruldu: 18 sayfa, 142–159, Talim'ler sağda; taşma yok, yerleşim temiz. TYT 7: 23 sayfa, temiz |
| Değişen modüllerle 9/03, 10/02 ve TYT Mol Kavramı yeniden kuruldu | Denetimleri doğru, sayfalar eskisiyle aynı; tek fark TYT'de "22 400" sayısının artık satır sonunda bölünmemesi |

Denemede çıkan ve düzeltilen eksikler:

| Eksik | Çözüm |
|---|---|
| "10 800 ÷ 50 = 216" gibi binlik boşluklu sayı "800 ÷ 50" okunuyor, doğru işlem hata veriyordu | Boşluk hesaptan önce silinir, sayfada bölünmez boşluk olarak basılır |
| Soru bankasındaki sözlü bilginin dayanağı hiç aranmıyordu | Konu anlatımının o ünitesinde aranır; ünite yoksa bu açıkça yazılır |
| Yüzlerce satırlık günlükte hangi testin bittiği belli değildi | Sonda `TESTLER` satırı: her test için temiz, ÖRNEK ya da hata sayısı |
| Kök "yukarıdaki tablo" derken tablo aşağıda basılabiliyordu | Yön sözü görselin yerine uymazsa hata |
| Örnek hatırlatma haritası dört dalla geliyordu, kural en az beş | Örnek harita beş dallı |
| Boş haritada silinen cevap başka kutuda açıkça yazabiliyordu | Sayı ve bağıntılar aranır, kurucu `UYARI` yazar |
| Programın hesap istemediği durakta "işlemli soru" ne demek, belli değildi | Durak kartı ve `soru-yazimi.md` yazar: orantı, iki değerin farkı ya da katı, birim çevirme |
| Dört soruda yanlış yol doğru şıkka varıyordu | Sorular değişti, kural yazıldı. Betikle arama denendi, bırakıldı: çok adımlı on sorunun dördünde yanlış alarm verdi. Bağımsız çözen dener |
| "Her zaman doğru" denen yargıda bütün olasılıklar hesaplanamıyor, `"hesap"` içindeki yazım yanlışı ham Python iletisiyle duruyordu | `all`, `any`, `range` eklendi; ileti hangi ifadenin hesaplanamadığını yazar |
| Siyah beyaz nüshada grafiğin ok uçları solgundu | Ok ucu ve nokta koyu kalır |
| Açılışta sıra numaraları birbirine değiyor, "1 ay" satır sonunda bölünüyordu | Satır arası açıldı, sayı birimiyle birlikte |

O gün denenmeyenlerden sarmal test, AYT içeriği, konu anlatımının iki yeni sayfası ve gerçek sayfada dayanak araması ilk ünitelerde denendi (aşağıda).

## İlk üniteler: TYT 1 ve AYT 1 (30 Aralık 2026)

İki sınavın ilk ünitesi, iki kitapta birden, gerçek içerikle baştan sona yapıldı. Sayfalar ve sorular depoda değil.

| Kitapçık | Sayfa | Soru | Betikteki denetim |
|---|---|---|---|
| TYT 1 konu anlatımı | 16 | 39 (32 Talim, 7 mini sınav) | 380 |
| TYT 1 soru bankası | 14, çözümü 4 | 68 | 804 |
| AYT 1 konu anlatımı | 20 | 45 (32 Talim, 13 mini sınav) | 602 |
| AYT 1 soru bankası | 18, çözümü 4 | 78 | 1441 |

| Deneme | Sonuç |
|---|---|
| Öğrenci, öğretmen, siyah beyaz ve matbaa nüshaları | Dördü de temiz: taşma ve üst üste binme yok, Type 3 yok, CMYK ön kontrol 0 hata |
| Bağımsız çözüm (danışman ajan, anahtarı görmeden) | Soru bankalarının 146 sorusu ilk turda, düzeltilen 67 soru ikinci turda aynı çıktı. AYT konu anlatımının 45 sorusu da aynı. TYT konu anlatımında danışman 24 sorunun cevap satırını gördü, o tur sayılmadı |
| Son kör çözüm: düzeltilen ve körlüğü bozulan sorular, `danisman_paketi.js` ile | 68 sorunun 68'i anahtarla aynı, ağır kusur yok. Ders kitabına ya da birbirine benzeyen sekiz soru bundan sonra yenilendi |
| İkinci kör çözüm: değişen 55 soru, yeni bir danışmanla | 54'ü anahtarla aynı. Biri çözülemedi: dayandığı tablo, pakete konmayan karşı sayfadaydı; o soru değişmemişti, ilk turda aynı çıkmıştı. Değişen 12 söz grubunun 11'i kaynaklarla doğrulandı, birinin anlatımı düzeltildi (sayının neye göre olduğu yazmıyordu) |
| Üçüncü kör çözüm: sözü en son değişen 12 madde, yeni bir danışmanla | 12'si de anahtarla aynı. Dört küçük kusur düzeltildi: iki belirsiz söz, birden çok cevabı olan bir "hangisi", yanlış biçimde çizilmiş bir kasırga |
| Özgünlük taraması (`ozgunluk.py`) | 308 soru ve metin, 1981 kaynak parçasıyla karşılaştırıldı: birebir söz dizisi yok; bakılacak dört satırın üçü rastlantı, biri kendi iki sıralama sorumuzun ortak kökü |
| Taramanın kaynakları | TYT ve AYT 2018–2026, MSÜ 2018–2026 (yayımlanan bölümü), MEB 9 ve 11. sınıf ders kitapları, MEB soru yazım kılavuzu, program metni. YGS ve LYS'ye kullanıcının kuralı gereği bakılmaz |
| Göz kontrolü (yardımcı ajan, 86 sayfa görüntüsü; bulgular tek tek doğrulandı) | Renkli nüshalarda taşma ve üst üste binme görülmedi. 26 bulgunun 22'si düzeltildi: çoğu siyah beyazda soluk işaret ve çizimde küçük yazıydı. Kalan 4'ü kusur sayılmadı |
| Gerileme: 25 soru bankası ünitesi (TYT 1–14, AYT 1–11) örnek sorularla, üç hazır konu anlatımı eksiz ve ekli | Bir gerçek kusur: TYT 6'nın uzun adı ikinci satıra iniyor, harita kutusundan 8,5 mm taşıyordu. Ötekiler temiz |

Denemede çıkan ve düzeltilen eksikler:

| Eksik | Çözüm |
|---|---|
| Cevap danışmana iki kez sızdı (sayfa kaynağındaki cevap satırı, ters yazılı "Çeldirici röntgeni") | `danisman_paketi.js`: cevapsız metin, cevap yerleri kapatılmış sayfalar; cevaba benzeyen yazı kalırsa çıkış kodu 2 |
| Bilmeden yazılan bir soru, 2019 MSÜ'de çıkmış bir soruya çok benziyordu; betik göremedi, danışman gördü | Soru atıldı, yerine bambaşkası yazıldı. Betik söze bakar, fikre bakmaz: çözene "tanıdık soru var mı?" diye sorulur |
| Bağlam testinde dört şık aynı kalıptaydı, doğru şık başka kalıpta; Talim'de doğru şık tek uzun şıktı. Danışman cevabı biçimden sezdi | İki çeldiricinin kalıbı değişti, doğru şık ötekilerin boyuna indi; kural `soru-yazimi.md`'de |
| Soru bankası açılışındaki hatırlatma haritası, konu anlatımındaki harita düzeltilince eski kaldı (silinen bir bilgi orada duruyordu) | Betik iki haritayı karşılaştırır, fark varsa `bak` satırı yazar |
| Öncüllü soruların çoğunda I doğru, tam iki öncül doğruydu; öğrenci kalıbı sezip bilmeden bulabiliyordu | `desen_dengeli`: soru bankasında dengesiz desen hata, konu anlatımında bilgi |
| Bağlam sorusunun doğru şıkkı metinde değil, konu anlatımındaydı; metin okunmadan çözülüyordu | `"dayanak": ["metin", "söz"]`: söz, bağlam metninde aranır |
| "Buna göre," ile I. öncülün arasına çizim giriyordu | Çizim "Buna göre," sözünün üstüne basılır |
| Sözlü soruda gereksiz büyük çalışma yeri | `"alan": "tek"` ya da `"yok"` |
| Uzun ünite adı soru bankası açılışında iki satır oluyor, haritanın yerini yiyordu | 30 harften uzun ad 16 punto, tek satır |
| Siyah beyazda piktogramların içi ve ok uçları neredeyse görünmüyordu: dolgular açılıyor, bunlar dolguyla çiziliyor | `ghs-ic`, `isaret-ic`, `ok-uc` sınıfları koyu basılır |
| "Mavi ok", "kırmızı cam sol gözde" gibi sözler ve birkaç kartın rengi siyah beyaz nüshada kalıyordu | Renge bağlı söz iki hâliyle yazılır (`uc-renkli`, `uc-gri`); `gri_bak.js` kalanları `bak` satırında yazar |
| Kalın sözlerin sarı zemininde ince koyu çizgi çıkıyordu (PDF'te, bazı okuyucularda) | Saydam geçiş yerine boyu kısaltılmış düz renk |
| Dolaptaki şişelerin piktogramı 7 mm basılıyor, yanıcı ile yakıcı ayırt edilemiyordu | Resim genişledi, piktogram 10 mm oldu; ölçü `gorsel-ve-akil-haritasi.md`'de |
| "ZnO / −351" ve "ΔH° =" satır sonunda ikiye bölünüyordu | Ad ile değeri, işlemin başı bölünmez boşlukla bağlanır |
| Akıl haritasında dalın simgesi konusuyla ilgisizdi (etiket dalında beher) | Altı yeni simge: etiket, işaret, gözlük, kavanoz, grafik, oluşum |
| AYT mini sınavının son sayfası yarı boştu | `"defter"`: "Yanlış defterim" tablosu |
| Öğretmen nüshasında kırmızı cevaplar tablo satırını 0,9 mm uzatıyor; öğrenci nüshasında sığan Talim orada 0,1 mm bindi | `nushalar.sh` hızlı koşuda öğretmen yerleşimini de ölçer |

**Denenmedi:** kâğıtta baskı, katlama ve gözlük; bağımsız PDF/X-4 doğrulayıcısı; gerçek sorularla deneme sınavı; Köprü ünitesi. Sınıfta, öğrenciyle de denenmedi.

## ÖSYM şablonları: 180 sorunun okunması (30 Aralık 2026)

2018–2026 TYT ve AYT'nin 180 kimya sorusu tek tek okunup kodlandı (şık biçimi, verilen bilgi, istenen iş, adım, zorluk, düğüm, en güçlü yanlış şık, şablon). Kodlar `kitap-eki/osym_kodlari.json`, sonuç `osym-sablonlari.md`. Kataloğu ve özgün örnekleri gizli depo tutar (`kimya-rotasi/osym-katalog/`, 23 sayfa).

| Deneme | Sonuç |
|---|---|
| İki bağımsız okuma, aynı kodu verme oranı | Biçim %92, şablon %79, adım %73, zorluk %62 (fark hiçbir soruda birden çok değil), en güçlü yanlış şık %58, düğüm %50. Biçim ve şablonda ayrılanlar yeniden okunup karara bağlandı |
| Hangi sayıya ne kadar güvenilir | Biçim ve şablon sayısı kesin gibi kullanılır; düğüm ve yanlış şık sayısı ancak aralık olarak |
| Öncüllü soru sayısı, eski sayımla | Aynı: 23/63 ve 32/117 |
| Hesap isteyen soru sayısı, eski sayımla | Yakın: 13 ile 14, 58 ile 62; fark orbital sayma ve grafik okuma gibi sınırdaki sorulardan |
| İlk iki ünitemizin 182 çoktan seçmeli sorusu aynı kodlarla | TYT 1'de kısa seçme sorusu %43 (sınavda %11), beş yargı %10 (%19); AYT 1'de sayı sorusu %54 (%39), beş yargı %6 (%19). Yeni düzene çevrilirken dağılım düzeltilecek |
| Katalogdaki örnekler: hesap, özgünlük, bağımsız çözüm, göz | Hesaplar kodda. Özgünlük taramasında birebir söz dizisi yok. Dört tur anahtarsız çözümde cevapların hepsi anahtarla aynı çıktı; iki soruda yanlış yol da doğru şıkka vardığı için sayılar değişti |
| 182 sorunun şablon numarası (`"sablon"`), `sablon_say.py` | Numara yazılınca basılan sayfalar değişmedi (dört `unite.html` bayt bayt aynı). Araç dokuz bozuk örnekle sınandı, dokuzunda da beklenen sonucu verdi. TYT 1'de beş yargı 8 soru eksik, kısa seçme ve eşleştirme 11 fazla; AYT 1'de beş yargı 13 eksik, sayı 13 fazla |

Çıkan dersler:

| Yanlış | Doğrusu |
|---|---|
| "Buna göre" sözü önce 81 soruda sayıldı | Sayan desen "sıcaklığına göre" gibi başka sözleri de alıyordu; doğrusu 76. Metinden sayılan her şey birkaç örnekle elle doğrulanır |
| "Bir gramın ısısını karşılaştırmak" diye yazılan kök, yakıtların birer gram yakıldığını düşündürdü; ikinci bir şık savunulur oldu | "Gram başına verdikleri ısı" ve "her yakıttan bir miktar alıp" |
| Örneklerin beşinde yanlış yargı hep III'teydi | İskeletteki sıra örnektir, yanlış yargının yeri değiştirilir |
| Bir şık, bilmeden 2020'nin bir şıkkıyla neredeyse aynı yazılmıştı | Tarama yakaladı. Yeni soru biter bitmez taranır |
| Sıvı iyot "iletmez" diye verilmişti; gerçekte az da olsa iletir | Moleküler katı örneği naftalin oldu |
| Seyreltme örneğinde 0,5 · 0,4 ve 100 ÷ 500, çözünürlük örneğinde 40 + 30 da doğru cevabı veriyordu | Kural vardı, denenmemişti: verilen sayılar ikişer ikişer toplanır, çıkarılır, çarpılır, bölünür; doğru cevap çıkıyorsa sayı değişir |
| Şablon numaraları önce `uretec/` içindeki json'lara yazıldı, bir sonraki kurmada silindi | Kitabın soruları tek yerde yazılıyorsa (`sorular/`) her alan oraya yazılır; json üretilen dosyadır |

**Denenmedi:** ÖSYM'nin resmî cevap anahtarıyla karşılaştırma, bir öğretmenin kodlaması, öteki dersler.
