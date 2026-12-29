---
baslik: TYT AYT kimya konu anlatımı kitapları
durum: aktif
baslangic: 2026-12-29
guncelleme: 2026-12-29
etiketler: kitap,kimya,skill
---

# TYT AYT kimya konu anlatımı kitapları

## Amaç
TYT ve AYT için baskıya hazır, profesyonel kimya konu anlatımı kitapları. Konu özetleri akıl haritası olur (dolu ve boşluklu). Kitabı üreten araç `tyt-ayt-kimya-kitabi` skill'idir. Aynı aile: 9 ve 10. sınıf "Kimya Rotası" ders kitabı.

## Teslim edilecekler
- [x] Skill: iş akışı, akıl haritası, CMYK baskı zinciri, ön kontrol, sırt ve kapak betikleri
- [x] İlk göz kontrolünde çıkan kusurların düzeltilmesi
- [ ] TYT Mol Kavramı, Kimya Rotası tasarımıyla (Van Gölü Turu): 1. durak bitti (solda "Neden mol?", sağda Talim); kalan duraklar ve akıl haritası özeti sırada
- [x] Beş yeniliğin bütün kitaplara uyan ortak düzeni (Talim, 3B sayfası, çark, Sınav Radarı, mini sınav): skill'e eklendi ve denendi; üniteye tek komutla konuyor (`scripts/ek_kur.py`, `references/uniteye-ekleme.md`)
- [x] Hazır 11 ünitedeki üç eski kusurun düzeltilmesi (üst şerit; 9/03; 10/05 s. 2), kitap dalına kaydedildi (e700844)
- [x] Sonradan bulunan iki küçük kusur (9/05 ve 10/05 mühür adı; 9/03'te harf kapatan balon uçları), kitap dalına kaydedildi (86fdf98)
- [ ] Aynı beş yeniliğin hazır 11 üniteye uygulanması (ayrı onay ister)
- [ ] Tek konuluk gerçek örnek (kullanıcı onayından sonra)
- [ ] TYT ve AYT kitapları (ayrı onay ister)

## Ticari bilgiler
| Belge | No | Tarih | Durum |
|---|---|---|---|

## Bu işe özel kurallar
- **Temel, daha önce çalışılan Kimya Rotası kitabıdır.** Sayfalar onun tasarımıyla (yöresel sahne, tur haritası, karakterler) ve depoda işlenmiş üniteden başlanarak yapılır; sıfırdan sade sayfa yapılmaz. Kullanıcı 29 Aralık 2026'da sade Mol Kavramı sayfasını "daha önce çalıştığımız bu değil" diyerek geri çevirdi. İlk isteği de "bunu daha da geliştirelim" idi.
- Kitabı yazmak, ünite dalgası, birleşik kitap ve ünite sayfalarının ortak kodunu (`kitap/yerel-ortak`) değiştirmek ayrı ayrı kullanıcı onayı ister.
- Yayınevi ve ÖSYM metninden cümle, soru ya da sayı seti alınmaz. Her sayı ve cevap kodla yeniden hesaplanır; her soruda tek doğru şık olur.
- Yer, tarih ve sınav bilgisi doğrulanmadan yazılmaz. Cami, kilise ve manastır oyun sahnesi yapılmaz, logo kullanılmaz.
- İçerik dışarıdaki tasarım hizmetlerine gönderilmez.
- Model adı bu işin dosyalarına ve kayıt mesajlarına yazılmaz (kullanıcının kitap dalındaki kuralı).
- Kitap dalındaki otomatik özetleme sınırı 100 binde kalır (kullanıcı kararı); yeniden sorulmaz.
- Kısa ve sade yaz; PDF ve önizlemeleri sohbete gönder.
- **Beş yenilik bütün kitaplarda kullanılır** (9, 10, TYT, AYT): Talim sayfası, 3B sayfası, çark, çıkmış soru sayımı, mini sınav. Karekodlu video istenmedi. Soru kuralları ve ünite tablosu: skill içinde `references/bes-yenilik.md`; üniteye koyma: `references/uniteye-ekleme.md`.
- Yeni yazılan her durak iki sayfadır: solda anlatım, sağda Talim. Cevaplar sağ alt köşe katlanınca görünür, yanlış cevapların nedeni ters yazılıdır. Hazır ünitede Talim araya girer, cevaplar aynı sayfada ters yazılır.
- Yeni özelliğin kodu skill'deki `kitap-eki/` klasöründe ayrı modül olarak durur; ünite sayfalarının ortak dosyaları değişmez. Soru içeriği depoya konmaz.

## Bağlam ve kaynaklar
- **Kitap ayrı daldadır:** `claude/max-file-upload-limit-62wc8f`. Yaklaşık 630 MB, ana dalla ortak geçmişi yok, birleştirilmez. Durum: o daldaki `kitap/PROJE-DURUMU.md`, ayrıntı: `kitap/PROJE-AYRINTI.md`.
- **Skill'in güncel sürümü `claude/upbeat-rubin-zlk1sh` dalındadır** (19 numaralı taslak istek; birleşince ana hatta): `.claude/skills/tyt-ayt-kimya-kitabi` (yazı tipleri `fontlar/` içinde, SIL OFL lisansı). Kitap dalındaki kopya geridedir (91f0a5f: yalnız harita dizgisi ve baskı rengi var; kutu, örnek harita, kapak ve yazı tipleri yok). O daldaki `kitap/SKILL-DEVIR.md` listesinden 6A, 6B, 7A ve 7B bitti; kalan 5, 8 ve 1.
- Kitap dalını açmak için skill'deki `scripts/kitap_dali.sh <klasör> <ünite>` (birkaç saniye, yalnız gereken dosyalar). Yazarken hızlı denetim: `scripts/nushalar.sh <ünite klasörü>`; bütün nüshalar ve denetimler: sonuna `<hedef>` eklenir.
- Ünite durumu (yeni tasarım): tamam 10/01–10/06, 9/03, 9/04, 9/05; göz kontrolü eksik 9/01, 9/02; başlanmadı 9/06–9/10. AYT (11 ve 12. sınıf) ünitesi yok.
- Deneme sonuçları: skill içinde `references/deneme-sonuclari.md`.
- Sınav kapsamı resmî belgeden doğrulandı (2027 kazanım belgesi, 2026 kılavuzu): adresler ve ünite karşılaştırması skill içinde `references/kapsam.md`.
- TYT sayfalarının PDF'i ve kaynağı (metin, çizim, doğrulama kodu) depoya konmaz; Drive'da "Claude İşler" altındaki iş klasöründe, `TYT Mol Kavramı (Van Gölü Turu)` içindedir. Kaynak `tyt-02-mol-kavrami-kaynak.zip`: kitap dalının çalışma kopyasında `kitap/tyt-yerel/02-mol-kavrami/` içine açılır; `python3 uretec/kur.py` sayfayı kurar, `bash uretec/olc.sh` taşmayı ölçer, `python3 uretec/dogrula.py` sayıları denetler (sınandı, aynı sayfa çıkıyor). Geri çevrilen sade sayfa `Mol Kavramı denemesi` klasöründe duruyor.

## Kararlar
| Tarih | Karar | Neden |
|---|---|---|
| 2026-12-29 | Konu özetleri akıl haritası olur | Kullanıcı isteği |
| 2026-12-29 | Skill ana hatta alındı, kitap kendi dalında kaldı | Skill her oturumda yüklensin; kitap dalı çok büyük ve geçmişi ayrı |
| 2026-12-29 | Dolu haritada cevap kutunun ortasında, ince çerçeveli | Sağa yaslı cevap eğreti duruyordu |
| 2026-12-29 | GEÇERSİZ: deneme sayfalarında oyun ögesi yok, sade tasarım | Benim varsayımımdı, kullanıcı geri çevirdi |
| 2026-12-29 | Atom renkleri 9 ve 10. sınıf kitabının tablosundan alınır (helyum açık turkuaz, mavi yalnız azot) | Dizide aynı atom hep aynı renkte görünsün |
| 2026-12-29 | GEÇERSİZ: yeni sayfaları skill'deki `sayfa_yap.py` dizer | Sayfalar kitap dalındaki ortak kodla (`kitap/yerel-ortak`) kurulur; o kodu değiştirmek ayrı onay ister |
| 2026-12-29 | TYT Mol Kavramı, 10. sınıfın Van Gölü Turu ünitesinden aynı tasarımla geliştirilir | Kullanıcı seçti |
| 2026-12-29 | TYT sayfaları ayrı klasörde (`kitap/tyt-yerel/02-mol-kavrami`) tek tek eklenir; 10. sınıf ünitesine ve ortak koda dokunulmaz | Asıl kitap bozulmasın, her sayfa ayrı onaylansın |
| 2026-12-29 | "Neden mol?" sayfasından sayı ekseni, "Desteler" tablosu, "Kıyıdan" kutusu ve eski hızlı görev çıktı; formül köprüsü, "1 mol, ama neyin molü?", iki yönlü çözümlü görev ve TYT tarzı soru girdi | Sınavda istenen beceri bunlar ve hepsi tek sayfaya sığmalı |
| 2026-12-29 | Sayfaya "sık sorulur" gibi sıklık işareti konmaz | Çıkma sıklığı resmî kaynaktan doğrulanmadı |
| 2026-12-29 | "Desteyle sayar" yazılmaz; deste hep "kimyacının destesi: 6,02·10²³ tanecik" diye anlatılır | Okulda deste 10 demektir; öğrenci onar onar saymak sanabilir |
| 2026-12-29 | Örnek ve sorular TYT kapsamına göre 2027 kazanım belgesiyle karşılaştırılır | 10. sınıf ünitesi belgeyle birebir örtüşmüyor |
| 2026-12-29 | Altı öneriden 1–5 bütün kitaplara uygulanacak, 6 (karekodlu video) yok | Kullanıcı seçti: "6 hariç bütün kitaplara uyarlayacak şekilde ayarla" |
| 2026-12-29 | Önce ortak düzen ve TYT örneği yapılır; hazır 11 üniteye (60 durak, 468 yeni soru) uygulama ayrı onay ister ve 9/03 deneme baskısının kâğıt sonucunu bekler | Büyük iş; katlama ve gözlük kâğıtta denenmedi |
| 2026-12-29 | Karşı sayfanın adı "Talim", basamakları Çırak, Kalfa, Usta; 8 soru, 50 akçe | Kitabın diline uyar; Üstad adı zor sorular sayfasında kalır |
| 2026-12-29 | Cevap köşesi açılamayan sayfada cevaplar aynı sayfada ters yazılır | Hazır ünitelerin sol sayfaları dolu; her düzene uysun |
| 2026-12-29 | TYT ünitesinin akçe toplamı 1600 (durak başına 100 + 50) | Onaylı yeni düzenin toplamı |
| 2026-12-29 | Dört ek tek seferde yapıldı, arada durulmadı | Kullanıcı: "skille bunları ekle, kendin dene, hata varsa düzelt, sonra bana getir" |
| 2026-12-29 | Sınav Radarı'nda "sık sorulur ●●●" yerine gerçek sayı ve dokuz yıl kutucuğu yazar; ipucuna sıklık sözü yazılmaz | Sayım yapıldı (2018–2026, 180 soru); hangi yıl çıktığını göstermek daha dürüst |
| 2026-12-29 | Çıkmış soru verisinde yalnız yıl, numara, konu ve biçim durur; soru metni yok | Telif; depo herkese açık |
| 2026-12-29 | Mini sınav gerçek sınavın ölçüsünde: TYT 7 soru 10 dakika, AYT 13 soru 30 dakika. Akçe vermez, ölçüsü nettir | 2026-YKS kılavuzu; ünite akçe toplamları değişmesin |
| 2026-12-29 | Çark yaprağı kitabın sonuna konur, ön yüz sağ sayfada | Yaprak kesilir |
| 2026-12-29 | 3B küpler gerçek boyda basılır, öğrenci cetvelle ölçer | Sayfanın bir işi olsun |
| 2026-12-29 | Araya sayfa girerken sayfa numarası kimlik sayılır, basılan numara sıradan hesaplanır | Göndermeler, harita ve katlanan köşe bozulmasın |
| 2026-12-29 | 9 ve 10. sınıfta Talim bonustur (akçe vermez); TYT ve AYT'de 50 akçe durağın payından gelir | Ünitelerin akçe toplamı ve unvan eşikleri değişmesin |
| 2026-12-29 | Hazır 11 ünitedeki üç eski kusur düzeltilip kitap dalına kaydedildi | Kullanıcı onayladı ("Tamam"); onay yalnız bu üçünü kapsar |
| 2026-12-29 | Mühür adı ve balon ucu kusurları da düzeltilip kitap dalına kaydedildi; 9/03 s. 4'teki aynı kusur (bir harfin noktası) aynı satırla giderildi | Kullanıcı seçti: "İki kusuru da düzelt" |
| 2026-12-29 | Kitap dalında `onizleme/` görüntüleri yenilenmedi, güncel olan PDF'lerdir | 170 dosya, 181 MB; her oturum depoyu bütünüyle indiriyor |
| 2026-12-29 | Ek sayfaları tek komut koyar (`ek_kur.py`), sorular "taslak" işaretli örnek olarak açılır | Elle altı adım hataya açıktı; örnek soru yanlışlıkla basılmasın |

## İlerleme günlüğü
| Tarih | Ne yapıldı | Model |
|---|---|---|
| 2026-12-29 | Skill yazıldı ve ilk kez denendi (kitap dalı, af8b81d) | önceki oturum |
| 2026-12-29 | Göz kontrolünde çıkan kusurlar düzeltildi: 3B ve açık mavi baskı rengi, harita dizgisi, boşluk kutuları, örnek harita, kapak. Skill ana hatta alındı | ana oturum; renk ve dizgi yamalarının ilk hâli önceki oturumdan |
| 2026-12-29 | Uçtan uca denemenin 1. sayfası: "Göremediğin tanecikleri nasıl sayarsın?" (tanecik sayısı ve mol). Skill'de eksik olan sayfa dizgi aracı yazıldı, açık kart zeminlerinin baskıda griye kaçması düzeltildi. Bağımsız okumadan sonra mezür çizimi, helyum rengi, örneğin sağlaması ve alıştırmanın sayısı düzeltildi | ana oturum; bağımsız okuma danışman ajandan |
| 2026-12-29 | Kullanıcı sade sayfayı geri çevirdi. Depodaki 10. sınıf Mol Kavramı ünitesi (Van Gölü Turu, 15 sayfa) aynı konuyu zaten işliyor; ona bakılmadan sıfırdan yazılması hataydı | ana oturum |
| 2026-12-29 | TYT "Neden mol?" sayfası Kimya Rotası tasarımıyla yapıldı (Van Gölü Turu, 1. durak). Bağımsız okumada bilim hatası çıkmadı; anlatımdan 9, çizimden 4 düzeltme uygulandı. 34 denetim doğru, taşma yok, matbaa dosyasında 0 hata. Nüshalar: A4, öğretmen, siyah beyaz, CMYK | ana oturum; bağımsız okuma danışman ajandan |
| 2026-12-29 | 2027 sınavının resmî kazanım belgesi ve 2026 kılavuzu bulundu, kimya kapsamı doğrulandı (iki yılın kimya bölümü aynı). Skill'in `references/kapsam.md` sayfası düzeltildi | ana oturum |
| 2026-12-29 | Talim sayfası bitti: ortak kod (`kitap-eki/talim.py`, `ek_olc.js`) ve TYT 1. durağın karşı sayfası (8 soru). Bağımsız okuma sekiz cevabı da doğruladı; iki önemli, dokuz küçük kusur düzeltildi (sıralama sorusu molleri kullanmadan çözülüyordu, iki yanlış şıkkın nedeni eksikti). İkisi artık betikte denetleniyor. 96 denetim doğru, taşma yok, matbaa dosyasında 0 hata. Kâğıtta katlama denenmedi | ana oturum; bağımsız okuma danışman ajandan, son göz kontrolü yardımcı ajandan |
| 2026-12-29 | Kalan dört ek skill'e girdi: 3B sayfası, çark yaprağı, Sınav Radarı (2018–2026 kitapçıklarından 180 sorunun sayımı) ve mini sınav. TYT Mol Kavramı ünitesinde gerçek sayfa olarak kuruldu (7 sayfa, 253 denetim, dört nüsha temiz). Danışman yedi soruyu anahtarı görmeden aynı çözdü | ana oturum; ikinci sayım okuyucusu ve göz kontrolü yardımcı ajandan, soru denetimi danışman ajandan |
| 2026-12-29 | Ekler 9/04 ve 10/05'te gerçek sorularla denendi (geçici kopyada; kitap dalı değişmedi). Çıkan kusurlardan sonra tek komutluk kurulum yazıldı (`ek_kur.py`); 11 hazır ünite, üç boş ünite ve AYT düzeninde denendi. Danışman 15 soruyu anahtarsız çözdü, hepsi aynı; altı ifade düzeltildi | ana oturum; iki deneme yardımcı ajandan, soru denetimi danışman ajandan |
| 2026-12-29 | Skill baştan denendi: onu ilk kez gören bir yardımcı ajan yalnız belgeyi izleyerek 10/06'ya ekleri koydu, dokuz yerde takıldı; dokuzu da giderildi (kısa denetim komutu, ileti tablosu, yarım kalan ÖRNEK uyarısı). 14 sayfalık göz kontrolünde 9. sınıf çarkının arka yüzündeki iki kusur düzeltildi. Son kodla bütün denemeler yinelendi: 11 hazır ünite, üç boş ünite, 86 bilerek bozma (hepsi yakalandı), TYT, 9/04 ve 10/05'in dört nüshası temiz | ana oturum; üçüncü deneme ve göz kontrolü yardımcı ajandan |
| 2026-12-29 | Hazır 11 ünitedeki üç eski kusur giderildi ve kitap dalına kaydedildi. Üst şerit: 99 sayfada rota adı düştü, yer adı kaldı. 9/03: s. 12'deki kartlar ayrıldı, dört radar kutusu gerçek sayıma bağlandı (331 denetim). 10/05 s. 2: kristalde 4 + 4 iyon, ayrılınca aynı sekiz iyon (173 denetim). 11 ünitenin ve 9/03 deneme baskısının PDF'leri yenilendi. `ek_kur.py` düzeltilmiş ünitelere uyarlandı ve 11'inde yeniden denendi, hepsi temiz | ana oturum; 99 şerit ve altı sayfanın göz kontrolü yardımcı ajandan |
| 2026-12-29 | 9/05 ve 10/05'te 16 mührün altına doğru yol adı yazıldı ("MADEN YOLU II", "PAMUKKALE–AFYON"); 9/03 s. 2 ve s. 4'te üç balonun ok ucu harf kapatmıyor. Fark yalnız bu yerlerde, denetimler doğru (254, 174, 331). Üç ünitenin ve 9/03 deneme baskısının PDF'leri yenilendi. `ek_kur.py` mühür adı yazılmamış üniteyi uyarıyor | ana oturum |

## Sıradaki adımlar
Beş yenilik bitti ve skill'de. TYT Mol Kavramı ünitesinin kalanı, her turda bir sayfa:
1. 2. durak "Atomun kütlesi" (mol kavramının tarihi ve "bağıl atom kütlesi" terimi eklenir) ve karşısına Talim.
2. 3. durak "Mol ile tanecik", 4. durak "Mol ile kütle", 5. durak "Karışımlar"; her birinin Talim'i. 4. durağın Talim'inde **çarkı kullandıran bir soru** olur. 5. durağın Talim'i yazılınca (s. 11) 3B sayfası köşeli düzene geçer (`"kose": "arka"`).
3. Akıl haritası özeti (dolu ve boşluklu).
4. Açılış sayfası: `meta.json`'da `"sinif": "TYT"` iken `{{rota-haritasi}}` ortak kodda hata verir; panorama kullan ya da `kur.py` içinde çöz.

Ayrı onay ister:
5. Hazır 11 üniteye uygulama (tablo: `references/bes-yenilik.md`; her ünite `ek_kur.py` ile başlar, 468 yeni soru yazılır). Önce 9/03 deneme baskısının kâğıt sonucu.
6. `kitap-eki/` dosyalarının kitap dalına da kaydedilmesi (dokuzdan üçü orada: `sayfa_duzeni.py`, `radar.py`, `cikmis_sorular.json`).

## Açık sorular
- Hedef sınav yılı (2027 varsayıldı); kitap boyu, kâğıt, cilt; matbaanın istediği dosya.
- Akçe puanları TYT/AYT kitabında da kalacak mı? Üst şeritteki "Kimya Rotası TYT" adı uygun mu?
- TYT sayfalarının kaynağı kitap dalına mı konacak (kayıt izni gerekir), Drive'da mı kalacak?
- Akıl haritası konu başına mı, ünite başına mı?
- Kitap adı ve yazar.
- 9/03 deneme baskısının kâğıt sonucu (3B gözlük, katlama).
- **10/05'te iki söz birbirine ters düşüyor (danışman notu):** "sulu çözeltide çözücü sudur" ile "çok olan çözücüdür" 80 derece kolonyada çatışır, hangisinin önce geldiği yazılmalı. Hidratasyonun dar anlamı (yalnız 3. adım) bir kez belirtilmeli.
- Mini sınavın, 3B sayfasının ve çark yaprağının ünitedeki kesin sayfa numaraları (şimdilik 14–15, 12, 17–18).
- **Mühürde uzun ad (9/01, 9/03, 10/01; dokunulmadı):** alttaki yol adının uçları ortadaki "YANLIŞ" ya da "DOĞRU" yazısına hafifçe değiyor, büyütünce belli oluyor. 10/05'teki gibi dar harf aralığıyla düzelir; o üniteler ekler için yeniden kurulurken yapılabilir.
- Ünite sayfalarında bilinen kusurlar (ortak kod, onay ister): 9/03 s. 17'de üst bant deseni sağda taşma payına uzanmıyor ve "HÜLASA · KATLA" yazısı yukarıda; s. 8'de "HAP BİLGİ" kapsülünün ilk satırı üst kenara yapışık; s. 3'te 1,5 puntoluk yazı var. Katlanan köşelerin rengi kesim payına uzanmıyor (Talim sayfalarında düzeltildi). "Tuzak!" şeridindeki üçgenin ünlemi beyaz üstüne beyaz, görünmüyor (`stil.css` içinde `.tuzak-ust b svg`; TYT sayfasında düzeltildi, öteki ünitelerde duruyor). Sayfa numarası sol sayfalarda da sağda, yani sırta yakın kalıyor; dış kenara alınması sorulacak.

## Elle kontroller
