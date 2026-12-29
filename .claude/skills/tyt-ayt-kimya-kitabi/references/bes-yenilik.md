# Beş yenilik: dört kitapta ortak düzen (9, 10, TYT, AYT)

Kullanıcı 29 Aralık 2026'da altı öneriden ilk beşini **bütün kitaplar** için seçti. Karekodlu video istenmedi; yeniden önerme.

| # | Özellik | Nerede | Kod | Durum |
|---|---|---|---|---|
| 1 | **Talim**: karşı sayfada alıştırma | her durağın sağ sayfası | `kitap-eki/talim.py`, `talim_olc.js` | Hazır. İlk örnek: TYT Mol Kavramı, 1. durak |
| 2 | **3B sayfası** | ünite başına bir | kitap dalı: `cizim/uc_boyut.py` | Motor hazır; ilk sayfa "1 mol ne kadar yer tutar?" sırada |
| 3 | **Çark** (kes, çevir) | kitap başına bir yaprak | kitap dalı: `kitap/gelistirme/yeni-fikirler/uretec/usturlap.py` | Çizimi hazır, `kitap-eki/` altına alınacak |
| 4 | **Çıkmış soru sayımı** | Sınav Radarı kutuları | `kitap-eki/` altında tek veri dosyası | Başlanmadı |
| 5 | **Mini sınav** | ünite sonu | `kitap-eki/` altında | Başlanmadı |

**Kod kuralı.** Yeni özellik `stil.css`, `kur_ortak.py` ya da `render.js` içine yazılmaz. `kitap-eki/` altında ayrı modül olur; kitap dalının çalışma kopyasında `kitap/yerel-ortak/` içine kopyalanır. Modülü çağırmayan ünitenin çıktısı değişmez.

**Onay kuralı.** Hazır 11 üniteye uygulamak ayrı onay ister ve 9/03 deneme baskısının kâğıt sonucunu bekler (köşe katlama, 3B gözlük). Yeni yazılan sayfalar (TYT, AYT, 9/06–9/10) baştan bu düzenle yapılır.

**Depo kuralı.** Depo herkese açıktır. Soruların, cevapların ve sayfa metninin durduğu dosyalar (`talim.json`, `sablon.html` …) buraya konmaz; yalnız araç konur.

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
| Yeni yazılanlar (TYT, AYT, 9/06–9/10) | Sol anlatım, sağ tam sayfa: `{{talim|3}}` | Köşe. Arkadaki sol sayfanın sol alt 64 × 64 mm'si boş bırakılır: `{{talim-kose|3}}` |
| Tek sayfalık duraklar (9/03 dışındaki 10 hazır ünite) | Durak sol sayfaya geçer, talim karşısına eklenir; ünite durak sayısı kadar uzar | Arkadaki sayfanın sol altındaki kart kaldırılabiliyorsa köşe; kaldırılamıyorsa `"cevap": "ters"` (aynı sayfada ters yazılı kutu) |
| 9/03 (sağ sayfaları dolu) | Yarım sayfa: `{{talim-basamak|3|cirak|kalfa}}`, 6 soru, 30 akçe; "Kendini dene" ve "Hızlı görev" yerine | Köşe zaten var: tek cevap yerine liste, `{{talim-kose|3}}` |

**Yapılışı**

1. `kitap-eki/talim.py` ve `talim_olc.js` dosyalarını kitap dalındaki `kitap/yerel-ortak/` içine kopyala.
2. Ünitenin `uretec/kur.py` dosyasına `import talim` ve `talim.bagla(u)`, şablonun `<head>` bölümüne `{{talim-stil}}` ekle.
3. Soruları `uretec/talim.json` dosyasına yaz (alanlar `talim.py` başında). Sayfa, köşe, öğretmen nüshası ve denetim aynı dosyadan çıkar; cevap elle ikinci kez yazılmaz.
4. `uretec/dogrula.py` içine `talim.denetle(__file__, html)` ekle.
5. Kur, sonra dört denetim: `render.js` (taşma), `node talim_olc.js unite.html` (üst üste binen kutular; `render.js` bunu görmez), `dogrula.py`, gözle bakış. Sonra soruları cevap anahtarını görmeyen bir danışman ajana çözdür: betikler sorunun kolay yoldan çözüldüğünü, eksik nedeni ve belirsiz kökü göremez.
6. Katlamayı kâğıtta dene: `python3 yerel-ortak/talim.py <ünite> 3` tek yapraklık deneme dosyası yapar; arkalı önlü, uzun kenardan çevirerek basılır.

`meta.json > akce_toplam` yeni toplama göre değişir; unvan eşikleri aynı oranda kaydırılır.

## 2. 3B sayfası

- Ünite başına bir sayfa, renkli. Gözlük şablonu kitapta bir kez basılır.
- Her 3B resmin yanında küçük düz resmi durur: gözlüğü olmayan ve siyah beyaz çalışan öğrenci bilgiyi oradan alır.
- Derinlik ölçüleri `uc_boyut.py` içindeki sınırlarda kalır (iki göz resmi arasında en çok 3 mm).

## 3. Çark

- Kitap başına bir kesme yaprağı: 9'da element çarkı (Z 1–20); 10 ve TYT'de ön yüz element, arka yüz mol (n = m/M); AYT'de mol çarkı.
- Çarkı kullandıran en az bir soru, ilgili durağın taliminde olur.

## 4. Çıkmış soru sayımı

- Kaynak yalnız ÖSYM'nin yayımladığı kitapçıklardır. Soru metni, sayıları ve şıkları alınmaz; yıl, sınav, soru numarası, konu ve kazanım numarası yazılır.
- Konu numaraları `kapsam.md` tablosundakilerdir. Bir yıl ancak soruları tek tek okununca sayıma girer; bulunamayan yıl "bakılmadı" yazılır.
- Sınav Radarı'na "son … yılda … soru" diye yazılır. Sayım bitmeden "sık sorulur" yazılmaz.

## 5. Mini sınav

| Kitap | Soru | Süre | Dayanak (2026-YKS kılavuzu) |
|---|---|---|---|
| 9, 10, TYT | 7 | 10 dakika | TYT: 120 soru, 165 dakika; kimya 7 |
| AYT | 13 | 30 dakika | AYT: sayısal aday 180 dakikada iki test, 80 soru çözer; kimya 13 |

- Net hesabı sayfada gösterilir: doğru − yanlış ÷ 4.
- Cevap anahtarı yanlış yapana hangi durağa döneceğini söyler. Sorular ünitenin bütün duraklarına dağılır.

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
