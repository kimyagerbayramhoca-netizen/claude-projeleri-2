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
- [ ] TYT Mol Kavramı, Kimya Rotası tasarımıyla (Van Gölü Turu): 1. sayfa "Neden mol?" yapıldı; kalan duraklar, soru sayfası ve akıl haritası özeti sırada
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

## Bağlam ve kaynaklar
- **Kitap ayrı daldadır:** `claude/max-file-upload-limit-62wc8f`. Yaklaşık 540 MB, ana dalla ortak geçmişi yok, birleştirilmez. Durum: o daldaki `kitap/PROJE-DURUMU.md`, ayrıntı: `kitap/PROJE-AYRINTI.md`.
- **Skill'in güncel sürümü ana hattadır:** `.claude/skills/tyt-ayt-kimya-kitabi` (yazı tipleri `fontlar/` içinde, SIL OFL lisansı). Kitap dalındaki kopya geridedir (91f0a5f: yalnız harita dizgisi ve baskı rengi var; kutu, örnek harita, kapak ve yazı tipleri yok). O daldaki `kitap/SKILL-DEVIR.md` listesinden 6A, 6B, 7A ve 7B bitti; kalan 5, 8 ve 1.
- Kitap dalını açmak için: ayrı klasöre `git worktree add --no-checkout`, seyrek çekim, yalnız gereken ünite. Baskı PDF'i: `node kitap/yerel-ortak/render.js <ünitenin tam yolu> --baski`.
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

## İlerleme günlüğü
| Tarih | Ne yapıldı | Model |
|---|---|---|
| 2026-12-29 | Skill yazıldı ve ilk kez denendi (kitap dalı, af8b81d) | önceki oturum |
| 2026-12-29 | Göz kontrolünde çıkan kusurlar düzeltildi: 3B ve açık mavi baskı rengi, harita dizgisi, boşluk kutuları, örnek harita, kapak. Skill ana hatta alındı | ana oturum; renk ve dizgi yamalarının ilk hâli önceki oturumdan |
| 2026-12-29 | Uçtan uca denemenin 1. sayfası: "Göremediğin tanecikleri nasıl sayarsın?" (tanecik sayısı ve mol). Skill'de eksik olan sayfa dizgi aracı yazıldı, açık kart zeminlerinin baskıda griye kaçması düzeltildi. Bağımsız okumadan sonra mezür çizimi, helyum rengi, örneğin sağlaması ve alıştırmanın sayısı düzeltildi | ana oturum; bağımsız okuma danışman ajandan |
| 2026-12-29 | Kullanıcı sade sayfayı geri çevirdi. Depodaki 10. sınıf Mol Kavramı ünitesi (Van Gölü Turu, 15 sayfa) aynı konuyu zaten işliyor; ona bakılmadan sıfırdan yazılması hataydı | ana oturum |
| 2026-12-29 | TYT "Neden mol?" sayfası Kimya Rotası tasarımıyla yapıldı (Van Gölü Turu, 1. durak). Bağımsız okumada bilim hatası çıkmadı; anlatımdan 9, çizimden 4 düzeltme uygulandı. 34 denetim doğru, taşma yok, matbaa dosyasında 0 hata. Nüshalar: A4, öğretmen, siyah beyaz, CMYK | ana oturum; bağımsız okuma danışman ajandan |
| 2026-12-29 | 2027 sınavının resmî kazanım belgesi ve 2026 kılavuzu bulundu, kimya kapsamı doğrulandı (iki yılın kimya bölümü aynı). Skill'in `references/kapsam.md` sayfası düzeltildi | ana oturum |

## Sıradaki adımlar
1. Kullanıcının "Neden mol?" sayfasına düzeltmesi varsa uygula; kural olan düzeltmeyi yukarıya yaz.
2. "Devam" deyince ünitenin öteki durakları aynı yolla, her turda bir sayfa: Atomun kütlesi, Mol ile tanecik, Mol ile kütle, Karışım problemleri. Sonra akıl haritası özeti (dolu ve boşluklu) ve soru sayfası.
3. TYT kapsamında olup 10. sınıf ünitesinde olmayanlar eklenir: normal şartlarda gaz hacmi (ayrı sayfa), mol kavramının tarih içindeki değişimi ve "bağıl atom kütlesi" terimi (Atomun kütlesi sayfasına).
4. Skill'in sayfa bölümünü düzelt: `SKILL.md`, `references/sayfa-tarifleri.md`. Sade kalıp (`sayfa_yap.py`, `sayfa.css`) varsayılan olmaktan çıkar, tasarım Kimya Rotası olur. PR açıklaması da güncellenir.
5. Künye kurallarını, yanlış cevabın etkisini ve 2027-YKS kılavuzunu (çıkınca) resmî kaynaktan doğrula.
6. Açılış sayfası yapılırken: `meta.json`'da `"sinif": "TYT"` iken `{{rota-haritasi}}` ortak kodda hata verir; panorama kullan ya da `kur.py` içinde çöz.

## Öneriler (29 Aralık 2026'da soruldu, seçim bekliyor)
1. Her durağa karşı sayfa: solda anlatım, sağda 6–8 alıştırma (kolaydan TYT düzeyine). Köşeyi katla ile cevap, Çeldirici Röntgeni ile yanlış şıkların nedeni. İlk önerim bu; kat kuralına da uyar (köşesi katlanan sayfa sağda olur).
2. "1 mol ne kadar yer tutar?" 3B sayfası: su 18 mL, demir 7 mL, gaz 22,4 L. Eksik olan gaz hacmi konusunu da karşılar; 22,4 L küpü `kitap/gelistirme/uc-boyut` içinde hazır.
3. Mol çarkı ("Mol ile kütle" durağına): örneği `kitap/gelistirme/yeni-fikirler` içinde hazır.
4. Çıkmış soru tablosu: ÖSYM kitapçıklarından yıla ve konuya göre sayım; Sınav Radarı'na gerçek sıklık yazılır.
5. Ünite sonunda 7 soruluk, süreli mini TYT (sınavdaki kimya sorusu sayısı kadar).
6. Karekodlu video çözüm (çekimi kullanıcı yapar).

## Açık sorular
- Hedef sınav yılı (2027 varsayıldı); kitap boyu, kâğıt, cilt; matbaanın istediği dosya.
- Akçe puanları TYT/AYT kitabında da kalacak mı? Üst şeritteki "Kimya Rotası TYT" adı uygun mu?
- TYT sayfalarının kaynağı kitap dalına mı konacak (kayıt izni gerekir), Drive'da mı kalacak?
- Akıl haritası konu başına mı, ünite başına mı?
- Kitap adı ve yazar.
- 9/03 deneme baskısının kâğıt sonucu (3B gözlük, katlama).
- Ünite sayfalarında bilinen kusurlar (ortak kod, onay ister): 9/03 s. 17'de üst bant deseni sağda taşma payına uzanmıyor ve "HÜLASA · KATLA" yazısı yukarıda; s. 8'de "HAP BİLGİ" kapsülünün ilk satırı üst kenara yapışık; s. 3'te 1,5 puntoluk yazı var.

## Elle kontroller
