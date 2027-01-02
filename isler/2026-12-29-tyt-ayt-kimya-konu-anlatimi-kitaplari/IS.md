---
baslik: YKS kimya seti (TYT ve AYT konu anlatımı ve soru bankaları)
durum: aktif
baslangic: 2026-12-29
guncelleme: 2027-01-01
etiketler: kitap,kimya,skill
---

# YKS kimya seti: TYT ve AYT konu anlatımı ve soru bankaları

## Amaç
TYT ve AYT için baskıya hazır, profesyonel dört kimya kitabı: iki konu anlatımı, iki soru bankası. Konu özetleri akıl haritası olur (dolu ve boşluklu). Kitapları üreten araç `tyt-ayt-kimya-kitabi` skill'idir. Aynı aile: 9 ve 10. sınıf "Kimya Rotası" ders kitabı.

## Teslim edilecekler
- [x] Skill: iş akışı, akıl haritası, CMYK baskı zinciri, ön kontrol, sırt ve kapak betikleri
- [x] İlk göz kontrolünde çıkan kusurların düzeltilmesi
- [ ] TYT Mol Kavramı, Kimya Rotası tasarımıyla (Van Gölü Turu): 1. durak bitti (solda "Neden mol?", sağda Talim); kalan duraklar ve akıl haritası özeti sırada
- [x] Beş yeniliğin bütün kitaplara uyan ortak düzeni (Talim, 3B sayfası, çark, Sınav Radarı, mini sınav): skill'e eklendi ve denendi; üniteye tek komutla konuyor (`scripts/ek_kur.py`, `references/uniteye-ekleme.md`)
- [x] Hazır 11 ünitedeki üç eski kusurun düzeltilmesi (üst şerit; 9/03; 10/05 s. 2), kitap dalına kaydedildi (e700844)
- [x] Sonradan bulunan iki küçük kusur (9/05 ve 10/05 mühür adı; 9/03'te harf kapatan balon uçları), kitap dalına kaydedildi (86fdf98)
- [x] Dört kitabın genel taslağı (2028 YKS, yeni program): 8 sayfalık PDF, kullanıcı onayladı
- [x] Skill'in iki hatlı olması: konu anlatımı ve soru bankası. Yeni programın 93 çıktısı, hesap sınırları, 180 çıkmış sorunun yeri ve dört kitabın sayfa planı içinde; tek komutla ünite açar, sayfayı dizer, denetler. Gerçek sorularla denendi (Test 9.4 ve bağlam testi, 20 soru)
- [x] **İlk üniteler, iki kitapta birden** (kullanıcı 30 Aralık 2026'da seçti): TYT 1 Kimya Hayattır (konu anlatımı 16 sayfa, soru bankası 14 sayfa, 68 soru) ve AYT 1 Tepkimelerde Enerji (20 + 18 sayfa, 78 soru). Dört nüshası temiz; **kullanıcının değerlendirmesi bekleniyor**
- [x] Yeni baskı düzeninin örneği (21 × 27 cm, 5 mm pay, ÖSYM dizgisi, Arial 9 punto, üç boyutlu CMYK çizim): AYT 1'den karşılıklı iki sayfa, sekiz yeni soru; **kullanıcı onayladı** (30 Aralık 2026: "Düzen tamam, devam")
- [x] ÖSYM soru mantığı ve soru yazım şablonları, **kimya**: 23 sayfalık PDF (180 soru, on kural, on iki düğüm, on bir yanlış şık yolu, 17 şablon, konuya göre şablon, test reçetesi) ve skill belgesi `references/osym-sablonlari.md`
- [x] Sorularda `sablon` alanı (hazır 182 çoktan seçmeli soruda da yazılı) ve kitap dağılımının betikle denetlenmesi: `scripts/sablon_say.py`; gizli depoda `kur.sh` kendiliğinden çalıştırır
- Öteki derslerin şablonları ayrı iştir: `isler/2026-12-30-osym-soru-sablonlari-butun-dersler`
- [ ] İki ünitenin uzman nüshası (21 × 27 cm, InDesign): TYT 1 konu anlatımı ve soru bankası, AYT 1 konu anlatımı yazıldı; AYT 1 soru bankası, yeni şablona geçiş, denetim ve uzman dosyası kaldı
- [ ] Şablon seçenekleri: 1. bölüm (20 sayfa) ve 2. bölüm (18 kapak, 8 harita sayfası) hazır; kullanıcının seçimi ve matematik yazımı kaldı
- [ ] Mol Kavramı ünitesi, iki kitapta birden (18 + 16 sayfa): ilk ünitelerin değerlendirmesinden sonraya kaldı
- [ ] Aynı beş yeniliğin hazır 11 üniteye uygulanması (ayrı onay ister)
- [ ] Tek konuluk gerçek örnek (kullanıcı onayından sonra)
- [ ] TYT ve AYT kitapları (ayrı onay ister)

## Ticari bilgiler
| Belge | No | Tarih | Durum |
|---|---|---|---|

## Bu işe özel kurallar
- **Temel, daha önce çalışılan Kimya Rotası kitabıdır.** Sayfalar onun tasarımıyla (yöresel sahne, tur haritası, karakterler) ve depoda işlenmiş üniteden başlanarak yapılır; sıfırdan sade sayfa yapılmaz. Kullanıcı 29 Aralık 2026'da sade Mol Kavramı sayfasını "daha önce çalıştığımız bu değil" diyerek geri çevirdi. İlk isteği de "bunu daha da geliştirelim" idi.
- Kitabı yazmak, ünite dalgası, birleşik kitap ve ünite sayfalarının ortak kodunu (`kitap/yerel-ortak`) değiştirmek ayrı ayrı kullanıcı onayı ister.
- **Örnekler ve sorular özgündür; hiçbir kaynaktan iktibas yapılmaz, hepsi kendimizce türetilir ve yaratıcı olur** (kullanıcı, 30 Aralık 2026: "örnekler ve sorular özgün olmalı sakın iktibas yapma kendin türet sınırlarını zorla"). Ünite bitince özgünlük taraması yapılır.
- **YGS ve LYS'ye bakılmaz** (kullanıcı, 30 Aralık 2026: "YGS ve LYS onlara bakma, kural olarak belirle"). Ne kaynak olarak, ne çıkmış soru sayımında, ne özgünlük taramasında kullanılır; ajanlara verilen göreve de yazılır.
- Yayınevi ve ÖSYM metninden cümle, soru ya da sayı seti alınmaz. Her sayı ve cevap kodla yeniden hesaplanır; her soruda tek doğru şık olur.
- Yer, tarih ve sınav bilgisi doğrulanmadan yazılmaz. Cami, kilise ve manastır oyun sahnesi yapılmaz, logo kullanılmaz.
- İçerik dışarıdaki tasarım hizmetlerine gönderilmez.
- Model adı bu işin dosyalarına ve kayıt mesajlarına yazılmaz (kullanıcının kitap dalındaki kuralı).
- Kitap dalındaki otomatik özetleme sınırı 100 binde kalır (kullanıcı kararı); yeniden sorulmaz.
- Kısa ve sade yaz; PDF ve önizlemeleri sohbete gönder.
- **Yazma işi en son** (kullanıcı, 30 Aralık 2026: "şuan sadede taslak oluşturuyorsun yazmaişi en son"). Önce bütün derslerin soru taslağı çıkarılır (`isler/2026-12-30-osym-soru-sablonlari-butun-dersler`); yeni soru, yeni ünite ve iki ünitenin yeni düzene çevrilmesi ondan sonradır.
- **Sorular ÖSYM mantığıyla yazılır** (kullanıcı, 30 Aralık 2026): 2018–2026 sorularından soru sorma mantığı ve yazım şablonları çıkarılır, TYT ve AYT soruları bu şablonlarla kurulur. Şablon alınır, soru metni alınmaz.
- **Dizgi ÖSYM ölçüsündedir** (kullanıcı, 30 Aralık 2026): yazı tipi **Arial, 9 punto**; satır aralığı, tablo, renk ve çizgi ÖSYM kitapçıklarından ölçülen değerlere uyar.
- **Çizimler üç boyutlu görünür ve CMYK'dır** (kullanıcı, 30 Aralık 2026).
- **Baskı boyu 21 × 27 cm, kesim payı 5 mm** (kullanıcı, 30 Aralık 2026). Bundan önceki sayfalar A4 ve 3 mm paylıdır; yenileri bu ölçüyle kurulur, eskileri örnek onaylanınca çevrilir.
- **Drive'a yükleme yapılmaz** (kullanıcı, 30 Aralık 2026: depolama sorunu). Dosyalar sohbete gönderilir; Drive'daki `IS.md` kopyası o günde kaldı, günceli depodakidir.
- **Beş yenilik bütün kitaplarda kullanılır** (9, 10, TYT, AYT): Talim sayfası, 3B sayfası, çark, çıkmış soru sayımı, mini sınav. Karekodlu video istenmedi. Soru kuralları ve ünite tablosu: skill içinde `references/bes-yenilik.md`; üniteye koyma: `references/uniteye-ekleme.md`.
- Yeni yazılan durak iki sayfadır: solda anlatım, sağda Talim. Sık çıkan ya da yeni konunun durağı dört sayfadır: üç sayfa anlatım ve örnek, sonra Talim (hangisi olduğu `plan.py` kartında yazar). Cevaplar sağ alt köşe katlanınca görünür (yalnız 9 ve 10. sınıfın hazır üniteleri; TYT ve AYT kitaplarında katlama 31 Aralık 2026'da kalktı), yanlış cevapların nedeni ters yazılıdır. Hazır ünitede Talim araya girer, cevaplar aynı sayfada ters yazılır.
- Yeni özelliğin kodu skill'deki `kitap-eki/` klasöründe ayrı modül olarak durur; ünite sayfalarının ortak dosyaları değişmez. Soru içeriği depoya konmaz.
- **Kullanıcının on maddesi (31 Aralık 2026), TYT ve AYT kitaplarının hepsinde geçerli:**
  1. Sütunlu soruda I, II, III altındaki çizgi uzun ve hep aynı boydadır (ÖSYM'den ölçüldü: üç sütunda 53 pt ortalı, iki sütunda 66 pt sola dayalı).
  2. Dizgi, çizim ve sayfa şablonları InDesign, Illustrator ve Photoshop dosyası olarak teslim edilir.
  3. Konu anlatımı, soru bankası, genel deneme, branş denemesi, bölüm ve ünite kapaklarının şablonları birbirinden ayrıdır; her biri için seçenek sunulur, kullanıcı seçmeden bütün sayfalara uygulanmaz.
  4. Kesir, kök, türev ve integral DizgiMath ile yazılır (1 Ocak 2027'ye kadar MathMagic'ti).
  5. Güvenlik işaretleri resmî biçimiyle konur (GHS ve ISO 7010 vektörleri; elde çizilmez).
  6. Aynı nesne kitabın her yerinde aynı görünür: aynı şişe ailesi, aynı ışık, aynı renk.
  7. Konu anlatımı sayfası sıkışık olmaz; içerik azaltılmaz, sayfa artırılır.
  8. Cevap için sayfa katlanmaz; yanıtlar o sayfadaki soruların altında durur.
  9. Konu anlatımının görselleri üç boyutlu ve gerçek görünüşlüdür.
  10. Akıl haritası ve infografik için de seçenek sunulur.
- **Uzman nüshası (31 Aralık 2026):** şimdilik yalnız TYT 1 ve AYT 1, konu anlatımı ve soru bankası. Kitap ileride lisanslanacak; uzman onayından sonra öteki ünite ve derslere geçilir.
- **Doğruluk kurallarının bu işe uyarlanışı** (`dogruluk` skill'inden taşındı, 30 Aralık 2026):
  - "Emin olunmayan değer kullanılmaz" (`tyt-ayt-kimya-kitabi`, soru yazımı) `[GENEL BİLGİ]` işaretinden sıkıdır ve geçerlidir. Kitap sayfasına işaret girmez.
  - Yük, değerlik, kaynama noktası gibi değerler kaynaktan doğrulanır; hesap kodla yapılır (Kural 13).
  - Bağımsız denetim skill'inkidir: sayfalar bir ajana okutulur, sorular cevap anahtarını görmeyen ajana çözdürülür. D7 yerine bunlar geçer.
  - Onay kapıları değişmez: tek konu, ünite, öteki üniteler, birleşik kitap, ortak kod.
  - "Yanıt yoksa varsayılanla ilerle" kuralı sürer; varsayım teslim mesajında söylenir.

## Bağlam ve kaynaklar
- **Kitap ayrı daldadır:** `claude/max-file-upload-limit-62wc8f`. Yaklaşık 630 MB, ana dalla ortak geçmişi yok, birleştirilmez. Durum: o daldaki `kitap/PROJE-DURUMU.md`, ayrıntı: `kitap/PROJE-AYRINTI.md`.
- **Skill'in güncel sürümü `claude/upbeat-rubin-zlk1sh` dalındadır** (19 numaralı taslak istek; birleşince ana hatta): `.claude/skills/tyt-ayt-kimya-kitabi` (yazı tipleri `fontlar/` içinde, SIL OFL lisansı). Kitap dalındaki kopya geridedir (91f0a5f: yalnız harita dizgisi ve baskı rengi var; kutu, örnek harita, kapak ve yazı tipleri yok). O daldaki `kitap/SKILL-DEVIR.md` listesinden 6A, 6B, 7A ve 7B bitti; kalan 5, 8 ve 1.
- Kitap dalını açmak için skill'deki `scripts/kitap_dali.sh <klasör> <ünite>` (birkaç saniye, yalnız gereken dosyalar). Yazarken hızlı denetim: `scripts/nushalar.sh <ünite klasörü>`; bütün nüshalar ve denetimler: sonuna `<hedef>` eklenir.
- Ünite durumu (yeni tasarım): tamam 10/01–10/06, 9/03, 9/04, 9/05; göz kontrolü eksik 9/01, 9/02; başlanmadı 9/06–9/10. AYT (11 ve 12. sınıf) ünitesi yok.
- **Yeni program (2028 için):** [Kimya Dersi Öğretim Programı](https://tymm.meb.gov.tr/assets/pdf/kimya-dersi_20260819_143012_862.pdf), 113 sayfa, 93 öğrenme çıktısı. MEB'in 2028 açıklaması: [15 Aralık 2025 haberi](https://www.meb.gov.tr/yks-ve-lgsde-yeni-mufredata-uyumlu-soru-modeli-2028de-hayata-gececek/haber/39265/tr).
- **Yeni soru biçimi:** [Bağlam Temelli Çoktan Seçmeli Soru Yazım Kılavuzu](https://tymm.meb.gov.tr/upload/kilavuz/coktan-secmeli-soru-yazim-kilavuzu.pdf) (MEB, Mart 2026, 123 sayfa). Bir bağlama (metin, tablo, grafik, deney) 2–5 soru bağlanır; kimya örneği (s. 112–113) dört soru, konusu atom teorileri. Bağlam okunmadan çözülen soru yeniden kurulur; sorular birbirine ipucu vermez; bağlam ile soruları aynı görüş alanında durur; "hepsi/hiçbiri" şıkkı yazılmaz; şıklar benzer uzunluktadır; olumsuz kökte olumsuz söz belirgin yazılır. Örneklerinde öncüllü (I, II, III) soru yok. Kontrol listesi s. 18–19, sık hatalar s. 21–23. Kuralları skill'in `references/soru-yazimi.md` belgesine işlendi; cümle alınmaz.
- **Genel taslağın dosyaları** Drive'daki iş klasöründe, `Genel taslak (2028 YKS)` içinde: `YKS kimya seti - genel taslak.pdf` ve `YKS genel taslak - kaynak dosyalar.zip`. Zip'te plan verisi (`veri.py`: üniteler, duraklar, 93 öğrenme çıktısı, 180 sorunun yeri ve sınıfı, kurallar), hesap (`hesap.py`, `plan.json`) ve sayfa kaynağı var; kurma komutu `OKU.txt` içinde. **Planın yaşayan hâli artık skill'dedir** (`plan/plan_veri.py`, `scripts/plan.py`); zip taslağın basıldığı gündür. Kural ya da konu listesi değişince skill'deki veri değiştirilir, `plan.py` sayfa ve test sayılarını yeniden hesaplar.
- **Planın toplamı:** 25 ünite, 101 durak (ve AYT'de 4 köprü durağı), 1088 sayfa, 3179 soru.

  | Kitap | Sayfa | İçerik |
  |---|---|---|
  | TYT konu anlatımı | 272 | 14 ünite, 56 durak, 546 soru |
  | TYT soru bankası | 288 | 96 test ve 10 deneme, 1166 soru |
  | AYT konu anlatımı | 256 | 11 ünite ve köprü, 45 durak, 535 soru |
  | AYT soru bankası | 272 | 85 test ve 8 deneme, 932 soru |

- Deneme sonuçları: skill içinde `references/deneme-sonuclari.md`.
- **Kitabın kaynakları gizli depodadır:** `kimyagerbayramhoca-netizen/kitap-kaynaklari`, `kimya-rotasi/` klasörü (kullanıcı 30 Aralık 2026'da açtı). İki ilk ünitenin sayfaları, soru dosyaları, ortak kod, dört yazı tipi ailesi, veri notları, denetim raporları, TYT Mol Kavramı ve genel taslak oradadır; ne nerede, hangi komutla kurulur: deponun `README.md` ve `CLAUDE.md` dosyaları. Çalışma orada yapılır, kayıt doğrudan `main` dalına. Boş klasöre yeniden indirilip denendi: dört kitapçık bayt bayt aynı html'i verdi, 3227 denetim doğru çıktı; daha önce sekiz PDF'in bütün sayfaları gönderilenlerle piksel piksel karşılaştırılmıştı (fark yok). Sohbetten gönderilen `ilk-uniteler-kaynak-paketi.zip`'te Amiri ve Reem Kufi eksikti; ona gerek kalmadı. Kullanılan günlük olayların listesi `veri/kullanilan-olaylar.md`: sonraki ünitelerde aynı olay yinelenmez.
- Drive'da duranlar (yeni yükleme yok): iş klasöründe `İlk üniteler (değerlendirme)` (altı PDF ve eski `ilk-uniteler-kaynak-1.zip`), genel taslak, TYT Mol Kavramı.
- Sınav kapsamı resmî belgelerden: 2028 için yeni program, 2027 için kazanım belgesi, sınav ölçüleri için 2026 kılavuzu. Adresler, neyin değiştiği ve iki yılın farkı skill içinde `references/kapsam.md`.
- TYT Mol Kavramı'nın kaynağı (metin, çizim, doğrulama kodu) gizli depoda `kimya-rotasi/bekleyen/tyt-09-mol-kavrami/` içindedir, PDF'i Drive'daki iş klasöründe `TYT Mol Kavramı (Van Gölü Turu)` içinde durur. Kurmak için klasör `kitap/tyt-yerel/` altına alınır; `python3 uretec/kur.py` sayfayı kurar, `bash uretec/olc.sh` taşmayı ölçer, `python3 uretec/dogrula.py` sayıları denetler (sınandı, aynı sayfa çıkıyor). Geri çevrilen sade sayfa `Mol Kavramı denemesi` klasöründe duruyor.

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
| 2026-12-29 | Set dört kitap: TYT ve AYT için konu anlatımı ve soru bankası. Önce genel taslak, sonra skill | Kullanıcı isteği; "şu an sadece" sözü öteki işleri bekletir |
| 2026-12-29 | Taslak 2028 YKS'ye, yani yeni programa göre kuruldu | MEB yeni programa uygun soruları 2028'e bağladı; 2027'ye altı aydan az var; hazır üniteler yeni programın 9 ve 10. sınıfı |
| 2026-12-29 | 9 ve 10. sınıf TYT'ye, 11 ve 12. sınıf AYT'ye denk sayıldı | Resmî 2028 listesi yok; bugünkü sınavda sorular böyle dağılıyor. Liste çıkınca yeniden bakılır |
| 2026-12-29 | Durak numarası iki kitapta aynıdır: 9.4 konu anlatımında durak, soru bankasında "Test 9.4" | Öğrenci hangi testi açacağını aramasın |
| 2026-12-29 | Çıkmış sorular yeni programa göre üçe ayrılır: programın işlediği bilgiyle çözülen 1, konusu duran ama istediği bilgi ya da hesap artık işlenmeyen yarım, konusu kalkan 0 sayılır (180 soruda 121, 54, 5) | Eski biçimi soran sorular sayfayı şişirmesin, konu da yok sayılmasın |
| 2026-12-29 | Dokuz yıllık toplamı 4 ve üstü olan durak 4 sayfa, öteki 2 sayfa. Durak testi toplam 3'ün altındaysa 1, 3'ten 6'ya kadar 2, 6 ve üstünde 3 | Basit, açıklanabilir ve hesaplanabilir kural |
| 2026-12-29 | Yeni konulara (sürdürülebilir kimya; TYT 14, AYT 11) pay ders saatinden verilir: durağı 4 sayfa, 2 test | Çıkmış sorusu olamaz ama programda payı yedide bir; soru sayısına bakan kural onları aç bırakıyordu |
| 2026-12-29 | AYT kitaplarının başına 4 duraklık "Köprü" ünitesi konur | 117 AYT sorusunun 35'i yeni programda 9 ve 10. sınıfa indi |
| 2026-12-29 | Her ünite çift numaralı (sol) sayfada başlar; kitabın başı bu yüzden 9 sayfadır | Anlatım ile Talim, testin iki yüzü karşı karşıya gelsin |
| 2026-12-29 | Soru bankasının test sayfaları sınav gibi sade; oyun ögeleri ünite açılışında | Sınav alışkanlığı, ucuz baskı |
| 2026-12-29 | Durak testleri bugünkü sınavın karışımına, bağlam testi MEB'in 2026 kılavuzuna göre yazılır: her sayfada bir bağlam ve ona bağlı 4 soru | 2028'in örnek soruları yok; iki biçimi birden çalıştırmak öğrenciyi korur |
| 2026-12-29 | Durak testinin son üç (Usta) sorusu kısa bağlamlı olur; denemelerin yarısı bugünkü sınav gibi, yarısı bağlamlıdır. Soru bankasının yaklaşık üçte biri bağlamlı olur | MEB örneklerini yayımlayana kadar iki biçim birden çalışılsın |
| 2026-12-29 | Programın hesap istemediği konuda (gaz yasaları, elektroliz) soru grafik ve orantıyla kurulur; programdan çıkan bilgi (kuantum sayıları gibi) testte en çok bir "ek" soruda geçer | Program sınırı aşılmasın, sınavda çıkma olasılığı da boş bırakılmasın |
| 2026-12-29 | Çözümler, en çok seçilecek yanlış şıkkın nedenini de yazar; sayfaya TYT'de 30, AYT'de 24 çözüm sayılır | Deneme dizgisinde ölçüldü (36 ve 34); pay bırakıldı |
| 2026-12-29 | Ek sayfaları tek komut koyar (`ek_kur.py`), sorular "taslak" işaretli örnek olarak açılır | Elle altı adım hataya açıktı; örnek soru yanlışlıkla basılmasın |
| 2026-12-29 | Genel taslak (2028 YKS) onaylandı, skill yazımına geçildi | Kullanıcı: "Skill yazımına geç" |
| 2026-12-30 | Soru bankasının sayfasını betik dizer: soruların boyu ölçülür, sütunlara dağıtılır, anahtar ve çözümler kitabın sonunda aynı dosyadan toplanır | 181 testi elle dizmek hem yavaş hem hataya açık |
| 2026-12-30 | Plan verisi (konu, sayfa, soru sayısı, çıkmış sorunun yeri) skill'e girdi; soru metni, sayfa ve PDF girmez | Depo herkese açık |
| 2026-12-30 | Köprü durağı, hatırlattığı TYT ünitelerinin çıkmış soru sayısını ve hesap sınırını taşır; sayfa ve test hesabına girmez | Kartı boş görünüyordu |
| 2026-12-30 | TYT ve AYT konu anlatımı da hazır ünitenin kopyasından ve `ek_kur.py` ile kurulur, sonra sayfalar plan sırasına alınır; ayrı kurma betiği yazılmadı | Denendi, 142–159. sayfalar doğru çıktı. İki yeni sayfanın tasarımı örnek ünitede belli olacak |
| 2026-12-30 | Soru bankasındaki sözlü bilginin dayanağı konu anlatımı kitabında aranır; o ünite yazılmadıysa söz oraya girecek cümledir ve danışman denetler | Söz havada kalmasın, iki kitap birbirini tutsun |
| 2026-12-30 | Sayfa sırası ve akıl haritası sayısı onaylı taslaktaki gibidir: ünite başına bir boş ve bir dolu harita, 3B sayfası duraklardan sonra, mini sınav ünitenin sonunda, çark kitabın sonunda | Genel taslağı kullanıcı onayladı; "Açık sorular"daki iki madde böylece kapandı |
| 2026-12-30 | "Yanlış yolla doğru şıkka varma" betikle aranmaz, soruları anahtarsız çözen ajana verilir | Betik on sorunun dördünde yanlış alarm verdi |
| 2026-12-30 | İlk örnek Mol Kavramı değil, iki kitabın ilk üniteleri: TYT 1 Kimya Hayattır ve AYT 1 Tepkimelerde Enerji. Dört kitapçık durmadan yapılır, bittikçe gösterilir | Kullanıcı istedi. "İlk ünite" AYT'de Köprü değil 1. ünite sayıldı: Köprü TYT tekrarıdır |
| 2026-12-30 | AYT 1'in yolu **Likya Yolu** (Antalya–Fethiye): Kemer/Phaselis koyu (denizden çıkınca üşümek), Çıralı–Yanartaş (kayadan çıkan gazın alevi), Elmalı (bağ bozumu, bağ enerjisi), Babadağ–Ölüdeniz (deniz seviyesi sıfır, oluşum entalpisi sıfırı) | Yer ile konu birbirini anlatsın; bu yol öteki ünitelerde kullanılmadı |
| 2026-12-30 | TYT 1, hazır 9/01 ve 9/02'nin sahnelerini kullanır (İznik, Cumalıkızık, Safranbolu, Batı Karadeniz); metin, örnek ve sorular baştan yazılır | Kullanıcı TYT Mol Kavramı'nda da bu yolu seçmişti; özgünlük isteği içeriği kapsar |
| 2026-12-30 | Bir günlük olay sette bir kez kullanılır; olay kaynağından doğrulanmadan yazılmaz. Uydurma ölçüm, haber ve etiketin kurgu olduğu belli olur | Kullanıcı özgünlük istedi; öğrenci aynı hikâyeyi iki kitapta görmesin, yanlış bilgi öğrenmesin |
| 2026-12-30 | Dokuz soru atıldı, yerlerine başka olaylı sorular yazıldı; AYT s. 30'daki "kapı"nın üç denklemi de değişti | Bilmeden, MEB kitabındaki bir etkinliğe ya da çıkmış bir soruya benzemişlerdi. Söz taraması bunu göremez; danışman gördü. Artık olay seçilmeden önce ders kitabında aranır |
| 2026-12-30 | Özgünlük taraması şunlarla yapılır: TYT ve AYT 2018–2026, MSÜ 2018–2026 (yayımlanan bölümü), MEB 9 ve 11. sınıf ders kitapları, MEB kılavuzu, program | YGS ve LYS'ye bakılmaz (kullanıcı). Ders kitabı eklendi: benzeyen soruların çoğu onunla ortaktı |
| 2026-12-30 | Danışmana giden paket betikle hazırlanır (`danisman_paketi.js`): cevaplar metinden silinir, sayfada kapatılır | Cevap iki kez sızdı; o tur kör sayılmadı, sorular yeniden çözdürüldü |
| 2026-12-30 | Öncüllü sorularda doğru öncülün yeri dengelenir; soru bankasında denge yoksa betik hata verir | "I ve III" kalıbı, bilmeyene de doğru şıkkı buldurabiliyordu |
| 2026-12-30 | Yeni iki sayfanın ("Hazır mısın?", bağlam örneği) tarifi skill'e girdi, şablonu girmedi | Kullanıcı daha değerlendirmedi |
| 2026-12-30 | AYT konu anlatımında "Hess" adı geçmez; "denklemi çevir, katla" denir | Yeni programda ve ders kitabında bu ad yok |
| 2026-12-30 | Programda geçmeyen laboratuvar malzemesi adlarından (beher, mezür, pipet) TYT 1'de soru yok | Programın 9.1.1 ve 9.1.2 metninde bu adlar geçmiyor |
| 2026-12-30 | Asit yanığında yalnız "15–20 dakika akan su" yazılır; karbonat, buz ve yoğurt yazılmaz | MEB'in ilk yardım sunumu böyle diyor. MEB 9. sınıf kitabı (s. 37) bol sudan sonra zayıf baz çözeltisi ve kimyasal yanıkta buz da öneriyor; soru bankasındaki çözüme "ders kitabında da zayıf baz, bol sudan sonra gelir" notu kondu |
| 2026-12-30 | Siyah beyazda soluk kalan piktogram ile ok ucu ve sarı vurgudaki ince çizgi, ek modülün stilinde düzeltildi; ortak `stil.css` ve `fotokopi.py` değişmedi | Ortak kod ayrı onay ister; yeni ünitelere kendiliğinden geçer. Hazır 11 ünitede iki kusur da duruyor (Açık sorular) |
| 2026-12-30 | Drive'a yükleme durdu; kural `CLAUDE.md`'ye ve ilgili skill'lere yazıldı | Kullanıcı: depolama sorunu var. Kimya işinin Drive'daki 30 dosyası 51 MB; hiçbiri silinmedi |
| 2026-12-30 | AYT mini sınavının son sayfasındaki boşluğu "Yanlış defterim" tablosu doldurur (soru, bilgi, işlem, dikkat, doğrusu) | Tek soru kalan sayfa yarı boştu; öğrencinin yanlışını sınıflaması işe yarar |
| 2026-12-30 | Satılacak kitapların kaynakları gizli depoda tutulur (`kitap-kaynaklari`), kayıt doğrudan ana dalına | Kullanıcı: "Gizli depo aç"; açık depoya satılacak içerik konmaz, Drive kapandı |
| 2026-12-30 | Yeni dizgi önce karşılıklı iki örnek sayfayla gösterilir, iki ünite onaydan sonra çevrilir | Bütün sayfalar yeniden dizilecek; ölçü yanlış anlaşılmışsa iki sayfada anlaşılsın |
| 2026-12-30 | "Güncel 3D" gerçek sahne çekimi diye yorumlandı (Blender); üstüne ÖSYM'deki gibi ince koyu dış çizgi, etiketler Arial 9 punto | ÖSYM'nin çizimi düz ve eski; kullanıcı güncel üç boyutlu istedi |
| 2026-12-30 | Gerçek Arial kuruldu: Microsoft'un ücretsiz dağıttığı özgün paket gizli depoda, `araclar/arial_kur.sh` çıkarır | Kullanıcı: "bunları sen bul ve kur". Sözleşme sınırsız kurmaya ve PDF'e gömmeye izin veriyor, yazı tipi dosyasının parayla dağıtılmasını yasaklıyor |
| 2026-12-30 | ÖSYM'nin 180 kimya sorusu 17 şablona ve dört aileye ayrıldı: öncüllü (1–5), beş yargı (6–7), seçme, eşleştirme, sıralama (8–12), sayı (13–17) | İki bağımsız okuma: biçimde %92, şablonda %79 aynı kod; ayrılanlar yeniden okunup karara bağlandı |
| 2026-12-30 | Biçim ve şablon sayıları kesin, düğüm ve yanlış şık sayıları aralık olarak yazılır | İki okuma bunlarda ancak yarı yarıya anlaştı (%50 ve %58) |
| 2026-12-30 | Test reçetesi (öncüllü, beş yargı, seçme, sayı) tek testte değil kitabın bütününde tutturulur; AYT'nin sayı sütunu ÖSYM'nin 2028 listesi çıkınca yenilenir | Her konu her şablona uymaz; AYT'de şıkları sayı olan 46 sorunun 20'si yeni programda hesabı yapılmayan konulardan |
| 2026-12-30 | Katalogdaki örnek sorular satılacak kitaba olduğu gibi girmez; iskeletteki yargı sırası da örnektir | Aynı soru iki yerde görünmesin; yanlış yargı hep III'e düşmesin |
| 2026-12-30 | Illustrator ve InDesign'a geçilmedi; sayfa kodla dizilir, çizim Blender'la çekilir | Kullanıcı sordu. Bu ortamda ikisi de yok (bağlı Adobe hesabında Express, Acrobat ve fotoğraf araçları var); ölçüler koddan aynen çıkıyor. Matbaa açık dosya isterse yeniden bakılır |
| 2026-12-30 | Bant ve sütun çizgisi kitabın renginin açık tonunda, kalınlığı ÖSYM'ninki; soru alanında Kimya Rotası süsü yok, kimlik bantta, altlıkta ve kenar sekmesinde | ÖSYM bu rengi her yıl değiştiriyor, kalınlığı değiştirmiyor |
| 2026-12-31 | InDesign'a geçildi (30 Aralık kararı değişti): sayfa HTML'de dizilir, ölçüleri InDesign dosyasına (IDML) yazılır, baskı PDF'i InDesign'dan alınır | Kullanıcı istedi. HTML ön izlemesi hızlı, IDML düzenlenebilir |
| 2026-12-31 | Fotoğraf gibi görseller yapay zekâyla değil Blender'da gerçek malzeme ve tek stüdyo ışığıyla çekilir | Aynı nesne her sayfada aynı kalır, telif sorunu çıkmaz |
| 2026-12-31 | Genel denemede yanıtlar sayfa altında (A) ya da son sayfada (B): ikisi seçenek olarak sunuldu | Kullanıcının 8. maddesi sayfa altını istiyor; sınav gibi çözmek isteyene B |
| 2027-01-01 | Matematik yazımı MathMagic yerine DizgiMath ile yapılır (kullanıcı: "matematik için dizgimat rogrmını indiriyorum onu kullanacaksın"). Kurulu sürüm 2.0.13, Dizgi Atölyesi. Formüller kaynakta LaTeX olarak tutulur | Program dosyalarında okunan: InDesign CS6–2027 bağlantısı, satır içine taban çizgisine hizalı koyma, .tex / .mmf / .eps açma, EPS / AI / PDF / SVG kaydetme, siyah K100. InDesign'la daha denenmedi |
| 2027-01-01 | Bütün kitap işleri kurulu Adobe programlarıyla yapılır (kullanıcı: "bütün kitap işlerini artım bu programlarla çalış"): sayfa InDesign 2027, çizim ve kapak Illustrator 2027, fotoğraf Photoshop 2027, formül DizgiMath. Bakılan ve teslim edilen dosya InDesign çıktısıdır; tarayıcı yalnız ölçüm aracıdır. CorelDRAW kullanılmaz | Dosyalar düzenlenebilir kalır, baskı PDF'i (X-4, FOGRA39, 5 mm pay) doğrudan InDesign'dan çıkar |
| 2027-01-01 | Soruları yanıt anahtarını görmeden ChatGPT ve Claude birlikte çözer (kullanıcı: "Soruları yanıt anahtarını ChatGPT ve Claude birlikte  çözsün"). ChatGPT'ye yalnız soru metni gider; anahtar, çözüm, sayfa ve PDF gitmez. Ücretsiz modellere soru gitmez | Anahtardaki yanlış ve iki türlü anlaşılan ifade, sayfa dizilmeden bulunur. Claude'un denetçi olmaması kuralının bu işe özgü istisnasıdır |
| 2027-01-01 | Kitapta "yanıt" değil "cevap" yazılır (kullanıcı: "yanıt olmasın cevap olsun"). Sayfa kurulurken denetlenir | Kullanıcı tercihi; 134 yer değişti |
| 2027-01-01 | Çizim ve görsellerin tamamı Adobe'de üretilir (kullanıcı: "vektörel ve görsellerin hepsini adobe programlarında hallet"): Illustrator çizer, Photoshop bitirir; Blender bırakıldı | Görseller düzenlenebilir vektör kalır, her boyda keskin basılır, başka program gerekmez |
| 2027-01-01 | Konu anlatımında örnek sorunun altında çözüm boşluğu bırakılır (kullanıcı: "örnek sorularının altında çözüm boşluğu bırak"). Basılı çözüm boşluğun altından başlar | Öğrenci önce kendisi çözer; şablonların üçünde de var, iki kitaba yeni şablona geçerken uygulanır |
| 2027-01-02 | Testlerde (soru bankası, genel deneme, branş denemesi) işlem alanı olmaz; çözüm alanı yalnız konu anlatımının örnek sorularındadır (kullanıcı: "işlem alanları konu anlatımında örnek sorularında olacak teslerde değil") | Soru bankası C şablonu "işlem alanlı"yken "sekmeli test" oldu: sayfada 6 soru, cevabın altında sorunun konusu |
| 2027-01-02 | Deneme sınavında cevap bulunmaz; her denemenin A ve B kitapçık türü vardır, iki türün anahtarı ve çözümler ayrı çözüm kitapçığının içindedir (kullanıcı: "denemelerde cevap anahtarlarını sil A ve B kitapçık türü cevap anahtarı ve deneme soruları çözüm kitapçığı oluştur ve cevap anahtaları ayrı olmasın içine koy") | Deneme gerçek sınav gibi uygulanır. B türünde yalnız sıra değişir, hiçbir soru iki türde aynı numarada değildir; soru bankasında cevaplar sayfada kalır |
| 2027-01-02 | Cevap kâğıdı tek sayfadır ve TYT ile AYT için ortaktır; düzeni kullanıcının gönderdiği örnek deneme formundandır (kullanıcı: "denemelerin cevap kağıdı standart değil içeriğini düzenle") | Satır sayıları 2026-YKS Kılavuzu'ndan (Şekil 4). ÖSYM'nin ve yayınevlerinin adı, logosu ve cümleleri konmadı; optik okuyucuda daha denenmedi |
| 2027-01-02 | Soru bankasına D (kenar notlu test) ve E (özetli test), branş denemesine 3 (zorluk göstergeli) seçenekleri eklendi (kullanıcı, üç örnek PDF göndererek: "deneme ,soru bankaları için fikir vesi için sana bunları gönderiyorum incele") | Örneklerden yalnız düzen fikri alındı, soru ve metin alınmadı |
| 2027-01-02 | Ürün kapları gerçek ürün gibi üç boyutlu çizilir, molekülde bağ kenarı belli bir çubuktur (kullanıcı: "116 sayfada bidon görselleri olmamış orjinal  3d görüntü demiştik", "3d moleküller olmamış atamlşar arası bağ gölge gibi olmuş") | Ders çizimi sadeleştirmeyi kaldırır, ama nesne olduğu gibi görünmelidir |
| 2027-01-01 | Her görsel sayfadaki boyunda en az 300 dpi; çözünürlük hiçbir adımda düşürülmez; çizimler 600 dpi üretilir (kullanıcı: "büyütüldüğünde bozılmasın"); toplam mürekkep %300'ü geçmez (kullanıcı: "dpi sakın düşürme", "matbada sorun çıkmasın", "en az 300dpi olsun") | Baskıda bulanık görsel ve kurumayan mürekkep olmasın; altına düşen görsel üretimi durdurur |
| 2027-01-01 | DizgiMath hesabına bağlanma kullanıcı isteğiyle bırakıldı (kullanıcı: "digimat bağlamakalsın"). Matematik yazımı, kullanıcı açınca denenecek | Deneme süresi bağlanınca başlıyor; kimya sayfalarında kesir ve kök şimdilik gerekmiyor |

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
| 2026-12-29 | Dört kitabın genel taslağı yapıldı (8 sayfa): 25 ünite, 101 durak, 1088 sayfa, 3179 soru. Resmî yeni programın 93 öğrenme çıktısı duraklara, son dokuz yılın 180 sorusu yeni programa yerleştirildi; piyasadaki dokuz kitabın sayfa sayısı satış sayfalarından okundu. İçerik denetiminin 15 bulgusu işlendi: sorular üç sınıfa ayrılıp yeniden yerleştirildi, yeni konulara ders saati payı verildi. Hesap ve PDF'teki sayılar betikte denetleniyor; kaynak paketi temiz klasörde yeniden kuruldu, aynı metin çıktı. PDF sohbete ve Drive'a kondu | ana oturum; içerik denetimi danışman ajandan, görünüş ve dil denetimi yardımcı ajandan |
| 2026-12-30 | Ana dal bu dala alındı, çakışma çıkmadı. `dogruluk` skill'indeki `suren-isler.md` dosyasından bu işin bölümü buraya taşındı (kurallar ve "Doğrulanacaklar"). 185 test geçti, plan denetimi ve hazır TYT ünitesi temiz | ana oturum |
| 2026-12-30 | Skill iki hatlı oldu: konu anlatımı ve soru bankası. Yeni programın 93 öğrenme çıktısı, hesap sınırları, dört kitabın planı ve soru kuralları içinde. Soru bankasının ünitesini, denemelerini ve kitap sonunu tek komut açıyor, sayfayı diziyor, denetliyor. Denemeler: TYT 9'dan 20 gerçek soru (danışman anahtarı görmeden aynı çözdü, eleştirdiği sorular düzeltilip yeniden çözdürüldü), iki soru bankasının 26 ünitesi örnek sorularla, skill'i ilk kez gören bir yardımcı ajanın yalnız belgeyle açtığı ünite, konu anlatımı iskeletinin plan sırasında kurulması. Yedi örnek sayfa ve soru dosyaları Drive'a kondu | ana oturum; bağımsız çözüm danışman ajandan, taze göz denemesi ve göz kontrolü yardımcı ajandan |
| 2026-12-30 | **İlk üniteler bitti:** TYT 1 ve AYT 1'in konu anlatımı ve soru bankası (68 sayfa, 8 sayfa çözüm, 230 soru). Hepsi kendimizce türetildi, günlük olaylar kaynaktan doğrulandı. Dört nüsha temiz; betikte 3227 denetim doğru. Bağımsız çözüm: soruların hepsi anahtarsız çözdürüldü. Sonradan değişen 55 sorunun 54'ü yeniden aynı çıktı (birinin tablosu pakette yoktu); sözü en son değişen 12 madde bir kez daha çözdürüldü, 12'si de aynı çıktı, bulunan dört küçük kusur (üç söz, bir çizim) düzeltildi. Özgünlük taramasında birebir söz dizisi çıkmadı. 86 sayfa görüntüsündeki göz kontrolünün 26 bulgusundan 22'si düzeltildi, 4'ü kusur sayılmadı. Bu işten çıkan kurallar ve üç betik (`ozgunluk.py`, `danisman_paketi.js`, `gri_bak.js`) skill'e yazıldı; 25 soru bankası ünitesi ve üç hazır ünite yeniden denendi, bir kusur (TYT 6'nın uzun adı) düzeltildi | ana oturum; soruları çözen danışman ajan, kaynak taraması ve göz kontrolü yardımcı ajan |
| 2026-12-30 | Gizli depo kuruldu: 326 dosya yerleştirildi, eksik iki yazı tipi ailesi (Amiri, Reem Kufi) eklendi. Boş klasöre yeniden indirilip denendi, dört kitapçık aynen çıktı | ana oturum |
| 2026-12-30 | ÖSYM dizgisi 18 kitapçıktan ölçüldü (2018–2026 TYT ve AYT): yazı Arial 9 punto, satır aralığı 10,35 punto; şık, öncül, tablo, grafik ve çizgi ölçüleri skill'de `references/osym-dizgi.md`. Örnek karşılıklı sayfa yapıldı: sekiz yeni soru, üç Blender çizimi, iki grafik, üç tablo. Her cevap ve çeldirici koddan hesaplandı; özgünlük taramasında birebir söz dizisi çıkmadı; matbaa dosyasında 0 hata. Sekiz soru iki kez, ayrı danışmanlara anahtarsız çözdürüldü: cevaplar iki kez de aynı. Düzeltilenler: 5. sorunun verisi (yanlış yol da doğru şıkka varıyordu), 6. sorunun şıkları, beş ifade, kalorimetrenin gölgesi ve etiketleri, satır aralığındaki dalgalanma. En son değişen iki soru bir kez daha çözdürüldü, aynı çıktı. Gizli depo boş klasörden kuruldu, sayfalar aynen çıktı. Kâğıt baskı ve renkli prova yapılmadı | ana oturum; iki bağımsız çözüm danışman ajandan, son iki soru yardımcı ajandan |
| 2026-12-30 | **ÖSYM soru mantığı, kimya bitti.** 180 soru (TYT 63, AYT 117) iki kez, birbirinden habersiz kodlandı; 17 şablon, on kural, on iki düğüm, on bir yanlış şık yolu, konuya göre şablon ve test reçetesi çıktı: 23 sayfalık PDF ve `references/osym-sablonlari.md`. On bir yeni örnek ve altı kısa soru dört tur anahtarsız çözdürüldü, cevapların hepsi aynı; iki sorunun sayıları, yanlış yol da doğru şıkka vardığı için değişti. Özgünlük taramasında birebir söz dizisi yok. Hazır 182 çoktan seçmeli soruya şablon numarası yazıldı, dağılımı `sablon_say.py` denetliyor (bilerek bozulan dokuz örnekle sınandı); dört kitapçık yeniden kuruldu, sayfalar değişmedi. Resmî cevap anahtarından doğru cevabın yeri sayıldı. Gerçek Arial kuruldu (Microsoft'un paketi, gizli depoda). Yapılmadı: kodlarken bulunan cevapların anahtarla karşılaştırılması, öğretmen okuması | ana oturum; ikinci kodlama, göz kontrolü ve son çözüm yardımcı ajandan, ilk üç çözüm danışman ajandan |
| 2026-12-31 | **Uzman nüshası:** TYT 1 konu anlatımı (24 sayfa ve çözümler) ve soru bankası (58 soru) 21 × 27 cm düzende bitti; AYT 1 konu anlatımı (29 sayfa) yazıldı. Bağımsız soru çözümü ve özgünlük taraması bunlarda daha yapılmadı | ana oturum |
| 2026-12-31 | **Şablon seçenekleri, 1. bölüm:** 20 sayfa (konu anlatımı A, B, C; soru bankası A, B, C; genel deneme A, B; branş denemesi A, B) ve seçim sayfası. Resmî işaretler sorulara da girdi, sekiz fotoğraf gibi 3B sahne çekildi. InDesign dosyaları (IDML) yazıldı; iç bağları denetlendi ama **InDesign'da açılıp sınanmadı**: Adobe'nin bulut hizmeti istek sınırında. Kullanıcı programları kendi bilgisayarına kuracak | ana oturum |
| 2027-01-01 | **İş kullanıcının bilgisayarına taşındı** ("vs kode devam edemiyormuyuz"). İki depo oraya indirildi; şablon betikleri Windows'ta da çalışıyor, 21 sayfa ve üç InDesign dosyası orada üretildi, sayfalar gözle denetlendi. InDesign daha kurulmadı. Betik denetiminde 7 bulgu: 6'sı düzeltildi, 1'i elendi; kapanış turu ve Linux denemesi yapılmadı | ana oturum; kod denetimi dış denetçiden |
| 2027-01-01 | **Dosyalar InDesign'da sınandı.** Adobe'nin bulut hizmeti (InDesign 22.0) üç dosyayı açtı ve 20 sayfanın PDF'ini verdi. İlk basımda çıkan kusurlar düzeltildi: başa eklenen boş sayfalar, köke yapışan ya da üst üste binen şıklar, kaybolan tablo çizgileri, 1–2 punto aşağı kayan tablo yazıları, grafikte yanlış yazı tipi, kayan işlem alanı. Son basımda sayfa sayısı ve bütün kelimeler ön izlemeyle aynı, 20 sayfaya gözle bakıldı; bir cümle başka yerden bölünüyor (branş denemesi B, 3. soru). Karşılaştırma betiği gizli depoda: `kimya-rotasi/sablonlar/karsilastir.py`. Yeni sayfa üretilmedi | ana oturum (bulut) |
| 2027-01-01 | **Adobe hattı kuruldu.** Üç programın imzası geçerli, üçü de betikle çalışıyor. 1. bölümün 20 sayfası InDesign'da açıldı; yalnız orada görünen kusurlar düzeltildi: I, II, III altındaki ve tablolardaki kayıp çizgiler, baştaki boş sayfalar, kayan şıklar, yabancı yazı tipi, taşmasız PDF, kenar yazısının 30 punto kayması, başka kelimeden bölünen iki satır. Bulutta aynı gün yapılan düzeltmelerle birleştirildi; `karsilastir.py` artık her basışta çalışıyor. 46 çizim Illustrator'dan, 13 fotoğraf Photoshop'tan geçti. Ön kontrolde hata yok | ana oturum; kod denetimi dış denetçiden |
| 2027-01-01 | **Anahtarsız çözüm bitti:** 123 çoktan seçmeli soru (TYT 1 konu anlatımı ve soru bankası, AYT 1 konu anlatımı). Claude 123, ChatGPT 122 soruda anahtarla aynı; ayrılan tek sorunun kökü iki türlü anlaşılıyordu. On dört sorunun ifadesi düzeltildi, ikisi de yeniden çözdü: hepsi aynı. Yanlış anahtar çıkmadı. Kayıt gizli depoda: `kimya-rotasi/denetim/bagimsiz-cozum-3.md` | ana oturum; çözenler ChatGPT ve Claude |
| 2027-01-01 | **Şablon seçenekleri, 2. bölüm:** üç kapak ailesi (fotoğraf, element karosu, petek; her birinde konu anlatımı, soru bankası, genel deneme, branş denemesi, bölüm, ünite) ve dört akıl haritası (ışınsal, yol, karo, sahne; dolu ve boş). Hepsi InDesign, Illustrator ve Photoshop'tan geçti. Denemede çıkan kusurlar düzeltildi: satır sonunda kısalan boşluk çizgileri, üst üste binen altıgen uçları, yanlış yerden kırpılan çekim, soru bankasında eksik çizilen yakıcı işareti. Birinci bölüm değişen sorularla yeniden basıldı | ana oturum; kod denetimi dış denetçilerden |
| 2027-01-01 | **Görsellerin tamamı Adobe'ye geçti:** kapak, ünite ve eşya görselleri ile kitabın sayfa içi çizimleri (59 görsel) Illustrator'da yeniden çizildi, zeminli olanlar Photoshop'ta bitti; düzenlenebilir `.ai` saklanıyor. Kitapta "yanıt" yerine "cevap" yazıldı (134 yer). Konu anlatımı şablonlarında örnek sorunun altına çözüm boşluğu kondu. Denetimde bulunan kimya ve fizik kusurları düzeltildi (elektroliz hacim oranı, camda iyon sayısı, kloroetan ve su açısı, grafit kayması, buzun su üstündeki payı, 3B gözlükte göz yönü) | ana oturum; kod denetimi dış denetçiden |
| 2027-01-01 | **Baskı kalitesi hatta yazıldı** (kullanıcı: "dpi sakın düşürme", "matbada sorun çıkmasın", "en az 300dpi olsun"). 300 dpi altındaki görsel üretimi durdurur; InDesign görseli küçültmez; çizime gömülü görsellerde %339'a çıkan mürekkep %285'e iner; 12 puntodan küçük renkli yazı en çok iki mürekkeple basılır; kusurlu belge baskı dosyasının yerine geçmez; ön kontrol sınırı aşan alanı mm² olarak ölçer. Şablonların iki bölümü yeniden basıldı | ana oturum; kod denetimi dış denetçiden |
| 2027-01-01 | **Örnek kitapçıklar hazır** (kullanıcı: "hepsini örneğini yap getir değelendirme yapılacak"). Her seçeneğin kapağı, TYT ve AYT örnek sayfaları bir kitapçıkta: konu anlatımı 3, soru bankası 3, genel deneme 2, branş denemesi 2, kapaklar, akıl haritaları; yanında tek sayfalık puan formu. 40 yeni sayfa yazıldı, üç yeni örnek soru anahtarsız çözümde aynı çıktı. 62 görsel 600 dpi yeniden çizildi. 121 sayfalık 13 dosya InDesign'dan çıktı, 86 ayrı sayfanın hepsine bakıldı; ön kontrolde 0 hata. InDesign PDF'leri Acrobat'ın PDF/X-4 (FOGRA39) ve tabaka ofset (GWG 2015) denetiminden 0 hatayla geçti. Kıl payı satır sonlarını baskıdan önce yakalayan `sinir.py` ve Acrobat denetimi `adobe/onay.sh` eklendi | ana oturum; kod denetimi dış denetçiden |
| 2027-01-02 | **Değerlendirmeden gelen iki düzeltme:** sirke şişesinin mantarı ağza oturdu (kullanıcı: "sirke şisesini azındaki tıpa olmamış"); testlerden işlem alanı kalktı (kullanıcı: "işlem alanları konu anlatımında örnek sorularında olacak teslerde değil"). Soru bankası C "sekmeli test" oldu: sayfada 6 soru, cevabın altında konusu. `sinir.py` harf çiftlerinin sıkışmasını da sayıyor | ana oturum; kod denetimi dış denetçilerden |
| 2027-01-02 | **Bütün örnekler tek PDF** (kullanıcı: "yaptığın işi bana birleştirilmiş pdf olarak getir"): `cikti/ornek/tum-ornekler.pdf`, 121 sayfa, yer imli, görseller küçültülmedi. Birleştirme denetimi konu anlatımı B kitapçığında eski sirke tıpasını buldu (önceki düzeltmede atlanmıştı); kitapçık yenilendi, `tek.py` artık eski kitapçıkta duruyor | ana oturum; kod denetimi dış denetçilerden |
| 2027-01-02 | **Düzeltme turu:** denemelerden cevaplar kalktı; A ve B kitapçık türü ve çözüm kitapçığı geldi (8 sınav, 16 anahtar, 63 çözüm sayfadan okunarak sınandı). Cevap kâğıdı kullanıcının gönderdiği örnek formun düzeninde tek sayfa. AYT ünite kapağı baştan gözden geçirildi; şişeler, bidon ve moleküller yeniden çizildi. Soru bankası D ve E, branş denemesi 3 eklendi. InDesign baskısında çıkan dört kusur düzeltildi (en önemlisi: "2220 / 3" geçen uzun metin bölünemiyor, kutudan taşıyordu). `tum-ornekler.pdf` 159 sayfa oldu; 18 baskı dosyası ön kontrolde hatasız | ana oturum; kod denetimi dış denetçiden |

## Sıradaki adımlar
**Şu an (2 Ocak 2027): 18 örnek kitapçık teslim edildi (`cikti/ornek/`), kullanıcının düzeltmeleri uygulandı; değerlendirip seçecek** (konu anlatımı A, B, C; soru bankası A, B, C, D, E; genel deneme 1, 2; branş denemesi 1, 2, 3; kapak A, B, C; akıl haritası 1, 2, 3, 4). Sıradaki parçalar:
- (1) Kullanıcı seçer; TYT 1 ve AYT 1 seçilen şablona geçirilir, sonra AYT 1 soru bankası (66 soru) yazılır. Örnek soruların altına çözüm boşluğu konur. Kitaptaki haritaların boşluk çizgisi alt çizgi karakteriyle yazılır (`infografik.py`, `cizgi`): InDesign bölünmez boşluğu satır sonunda kısaltıyor.
- (2) AYT 1 soru bankasının anahtarsız çözümü (`anahtarsiz.py`, `karsilastir_yanit.py`).
- (2b) Kitaptaki işaretli şık tabloları şablona çevrilmiyor (`secenek/parca.py`, `cevir`); kitaba geçerken eklenecek ("yandaki işaret" soruları artık çevriliyor).
- (2c) Eski düzen sayfalarındaki `acilis_ayt` görselinin alt gölgesi kesik, `karisma` ve `havuz` ürünleri eski görünüşlü: yeni şablona geçerken yenilenecek. Cevap kâğıdı optik okuyucuda denenmedi.
- (3) Kitaba geçerken doğrudan yerleştirilen saydam çizimler (PNG) de CMYK'ye ve mürekkep sınırına sokulur; şimdi bu yalnız şablonlarda yapılıyor. (DizgiMath'a bağlanma kullanıcı isteğiyle bırakıldı.)
- (3b) Çizimlerdeki siyah yazı ve ince çizgiler üst baskıya (overprint) alınır (`adobe/cizim.jsx`): Acrobat uyarıyor; beyaz zeminde etkisi yok, renkli zeminde beyaz kenar riskini kaldırır.
- (4) Denetim (hesap, özgünlük, dil, ölçü, baskı ön kontrolü) ve uzman dosyası.

Kaynaklar gizli depoda: `kimya-rotasi/uzman-nushasi/` (içerik), `kimya-rotasi/sablonlar/` (yeni dizgi, seçenekler, çizimler), `kimya-rotasi/denetim/geri-bildirim-1.md` (plan).

Aşağıdaki maddeler 31 Aralık'tan öncedir; 0 (b) ve 1, uzman nüshasıyla yeniden kuruluyor.

0. **Yeni düzen (kullanıcı, 30 Aralık 2026):** örnek sayfa onaylandı, kimyanın şablon kataloğu bitti. Kalan parçalar, sırasını kullanıcı seçer:
   - (a) ~~Öteki derslerin taslağı~~ bitti (31 Aralık 2026): `isler/2026-12-30-osym-soru-sablonlari-butun-dersler`, kullanımı `osym-soru-sablonlari` skill'inde. Yazım sırası kimyada: (b) kullanıcının onayını bekliyor.
   - (b) Konu anlatımı sayfasının 21 × 27 cm örneği (onay), `stil.css`, `render.js`, `nushalar.sh`, `baskiya_hazirla.py`, `on_kontrol.py` ve `plan.py`'nin yeni boya uyarlanması, sonra iki ünitenin çevrilmesi. Sorular aynı anda şablona göre elden geçer: TYT 1'de kısa seçme sorusu çok (%43, sınavda %11), beş yargı az (%10, sınavda %19); AYT 1'de sayı sorusu çok (%54, sınavda %39), beş yargı az (%6, sınavda %19). Öncüllü sorularımızda tek doğru öncül de az (53 sorunun 12'si, sınavda 55'in 22'si). Dağılımı `sablon_say.py` gösterir.
1. **Değerlendirme (kullanıcıda):** dört kitapçığa birlikte bakılır. Kullanıcının düzeltmeleri önce bu iki üniteye, kural olanlar "Bu işe özel kurallar"a ve skill'e işlenir.
2. Değerlendirmeden sonra sıradaki ünite (Mol Kavramı: konu anlatımı s. 142–159, soru bankası s. 132–147; ya da 2. üniteler). Ünite dalgası ve birleşik kitap ayrı onay ister.

Mol Kavramı ünitesine notlar:
- Açılışın sağı ("Hazır mısın?", Sınav Radarı, durakların test numaraları) ve bağlam örneği ilk ünitelerde çizildi; tarifleri skill'in `references/sayfa-tarifleri.md` belgesinde.
- Hazır sorular: Test 9.4 (12 soru), Bağlam 9 (8 soru) ve hatırlatma haritası gizli depoda, `kimya-rotasi/bekleyen/tyt-09-mol-kavrami/soru-bankasi` klasöründe. Kalan: Test 9.1, 9.2, 9.3, 9.5, sarmal, konu anlatımının Talim'leri ve mini sınavı.
- İki bilinmeyenli karışım (Bağlam 9, 5 ve 6. soru) konu anlatımının 5. durağında çözümlü örnek ister.
- Hazır sayfalar eski programa göre yazılmıştı, yeni sınıra göre elden geçecek: mini sınavın 6. sorusu 22,4 L ister (molar hacim yeni programda yok, değişecek), 3. sorusu izotop ortalaması sorar (9.2 kartıyla karşılaştırılacak). 3B sayfasındaki "1 mol gaz 22,4 L" küpü yalnız büyüklüğü göstermek için mi kalsın, çıksın mı, örnekte karara bağlanır.

Bekleyen TYT Mol Kavramı sayfaları (1. adımın içinde yapılır; 1. durak ile Talim'i, 3B sayfası, mini sınav ve çark hazır):
- 9.2 "Atomun kütlesi" (mol kavramının tarihi ve "bağıl atom kütlesi" terimi eklenir), 9.3 "Mol ile tanecik", 9.4 "Mol ile kütle", 9.5 "Karışım problemleri"; her birinin karşısına Talim. 9.4'ün Talim'inde **çarkı kullandıran bir soru** olur. 9.5'in Talim'i yazılınca 3B sayfası köşeli düzene geçer (`"kose": "arka"`).
- Boş ve dolu harita, bağlam örneği.
- Açılış sayfası: `meta.json`'da `"sinif": "TYT"` iken `{{rota-haritasi}}` hata verir; yol `{{sahne|…}}` ile çizilir.

Ayrı onay ister:
- Hazır 11 üniteye uygulama (tablo: `references/bes-yenilik.md`; her ünite `ek_kur.py` ile başlar, 468 yeni soru yazılır). Önce 9/03 deneme baskısının kâğıt sonucu.
- `kitap-eki/` dosyalarının kitap dalına da kaydedilmesi (dokuzdan üçü orada: `sayfa_duzeni.py`, `radar.py`, `cikmis_sorular.json`).

## Açık sorular
- **İlk ünitelerin değerlendirmesinde sorulacaklar:** soruların zorluğu ve çözümlerin uzunluğu uygun mu; açılışın sağ sayfası ("Hazır mısın?") ve bağlam örneği böyle kalsın mı; Talim'deki ters yazılı "Çeldirici röntgeni" cevabı eleyerek buldurabiliyor, kalsın mı; TYT 1'in sahneleri 9. sınıf kitabıyla ortak, değişsin mi; AYT'nin kobalt rengi uygun mu; AYT mini sınavının sonundaki "Yanlış defterim" tablosu işe yarar mı?
- **Hazır 11 ünitede de duran iki kusur** (ortak kod, onay ister): sarı vurgulu sözlerde bazı PDF okuyucularda ince koyu çizgi; siyah beyaz nüshada piktogramların içi ve ok uçları soluk. Düzeltmeleri skill'deki `kitap-eki/talim.py` içinde `DUZELTME` adıyla hazır.
- Kâğıt, cilt; matbaanın istediği dosya. (Kitap boyu belli oldu: 21 × 27 cm, 5 mm pay.)
- **Yeni düzende testte kaç soru olsun?** ÖSYM aralığıyla sayfaya 4 soru sığıyor: 8 soruluk test 2 sayfa. Testler 10 soruda kalırsa soru bankalarının her biri yaklaşık 40–50 sayfa kalınlaşır (tahmin, tek örnekten).
- Soru bankasında çözümler kitabın sonunda mı, ayrı kitapçıkta mı? (Taslakta kitabın sonunda.)
- Akçe puanları TYT/AYT kitabında da kalacak mı? Üst şeritteki "Kimya Rotası TYT" adı uygun mu?
- ~~Kaynaklar nerede saklanacak?~~ Kapandı: gizli depo (30 Aralık 2026). Yer hesabı: ilk iki ünitenin ölçüsüyle dört kitabın kaynakları yaklaşık 25 MB, PDF'lerin bir takımı yaklaşık 500 MB tutar; GitHub depoyu 1 GB'ın altında tutmayı öneriyor (üst öneri 10 GB) ve 100 MB'tan büyük dosyayı kabul etmiyor ([sınırlar](https://docs.github.com/en/repositories/creating-and-managing-repositories/repository-limits), [büyük dosyalar](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github), [planlar](https://docs.github.com/en/get-started/learning-about-github/githubs-plans)). Depo eski sürümleri de sakladığı için kaynaklar her değişiklikte, PDF'ler yalnız onaylanan son hâliyle konur.
- Kitap adı ve yazar.
- **Mühürde uzun ad (9/01, 9/03, 10/01; dokunulmadı):** alttaki yol adının uçları ortadaki "YANLIŞ" ya da "DOĞRU" yazısına hafifçe değiyor, büyütünce belli oluyor. 10/05'teki gibi dar harf aralığıyla düzelir; o üniteler ekler için yeniden kurulurken yapılabilir.
- Ünite sayfalarında bilinen kusurlar (ortak kod, onay ister): 9/03 s. 17'de üst bant deseni sağda taşma payına uzanmıyor ve "HÜLASA · KATLA" yazısı yukarıda; s. 8'de "HAP BİLGİ" kapsülünün ilk satırı üst kenara yapışık; s. 3'te 1,5 puntoluk yazı var. Katlanan köşelerin rengi kesim payına uzanmıyor (Talim sayfalarında düzeltildi). "Tuzak!" şeridindeki üçgenin ünlemi beyaz üstüne beyaz, görünmüyor (`stil.css` içinde `.tuzak-ust b svg`; TYT sayfasında düzeltildi, öteki ünitelerde duruyor). Sayfa numarası sol sayfalarda da sağda, yani sırta yakın kalıyor; dış kenara alınması sorulacak.

## Doğrulanacaklar
<!-- kaynaktan ya da araçla bakılacak bilgiler: - [ ] ne, nereden; bakılınca [x] ve nasıl doğrulandığı -->
- [x] InDesign dosyaları (IDML) InDesign 2027'de açıldı, PDF'i ön izlemeyle yan yana karşılaştırıldı (1 Ocak 2027): 20 sayfada taşan, kayan, kopuk bağ ve RGB renk 0
- [ ] Küçük turuncu yazı 3 mürekkeple basılıyor (`on_kontrol.py` uyarısı; kartela 0-60-100-22): siyahsız iki mürekkepli karşılığı kâğıtta denenip kartelaya yazılacak
- [x] Tam sayfa dolap fotoğrafındaki %323 mürekkep ve 150–190 dpi'lik görseller giderildi (1 Ocak 2027): bütün görseller 600 dpi çiziliyor, toplam mürekkep %300'ün altında. Matbaanın kendi sınırı yine sorulacak
- [ ] ISO 7010 işaretlerinin tek tek lisansı: paket MIT, çizimlerin kaynağı Wikimedia Commons; her işaretin Commons sayfasına bakılıp lisans dökümüne yazılacak
- [ ] ÖSYM'nin 2028 TYT ve AYT konu listesi 29 Aralık 2026'da yoktu. 9–10 → TYT, 11–12 → AYT eşlemesi varsayımdır; liste çıkınca plan yeniden hesaplanır
- [x] `references/kapsam.md` 2027 sınavının kazanım belgesine, yani eski programa göreydi. 30 Aralık 2026'da MEB'in yeni program metninden yeniden yazıldı; 93 öğrenme çıktısı `plan/program.json` içinde, planla eşleşmesini `plan.py --denetle` denetliyor
- [x] 114 (zehir danışma hattı; TYT 1'de iki yerde geçiyor) 7 gün 24 saat açık: Bursa İl Sağlık Müdürü'nün 31 Ekim 2026 tarihli mantar uyarısı (https://www.bursahakimiyet.com.tr/bursa/bursa-da-mantar-tuketenlere-hayati-uyari-ilk-2-ve-6-saate-dikkat-1741568). Haberden okundu; baskı sırasında Sağlık Bakanlığı sayfasından bir kez daha bakılır
- [ ] 2019 TYT 14. sorunun "Evdeki kimyasallar" durağına sayılması bizim okumamızdır; ÖSYM'nin 2028 konu listesi çıkınca yeniden bakılır
- [ ] 10/05: "sulu çözeltide çözücü sudur" ile "çok olan çözücüdür" 80 derece kolonyada çatışıyor; hangisinin önce geldiği kaynakla yazılır. Hidratasyonun dar anlamı (yalnız 3. adım) da bir kez belirtilir
- [ ] Katlama ve 3B gözlük kâğıtta denenmedi (9/03 deneme baskısı bekleniyor); denenmeden "çalışıyor" denmez
- [x] PDF/X-4 bağımsız doğrulandı (1 Ocak 2027): Acrobat Pro ön denetimi, PDF/X-4 (Coated FOGRA39) ve Sheetfed offset CMYK (GWG 2015) profilleri, InDesign çıktısında 0 hata (`sablonlar/adobe/onay.sh`). Matbaanın kendi ön kontrolü yine istenir

## Elle kontroller
