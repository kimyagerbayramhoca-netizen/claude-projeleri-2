# Kapsam: TYT ve AYT kimya konuları

**Doğrulama durumu (29 Aralık 2026):** Konu listesi ve soru sayıları resmî kaynaktan doğrulandı.

- **Konular:** adaylar MEB'in sınava esas kazanım belgesinden sorumludur: [2027 belgesi](https://ttkb.meb.gov.tr/dosyalar/duyurular/ekler/tytaytveydtsinav.pdf) (17 Aralık 2026, 556 sayfa; kimya s. 177'den başlar) ve [2026 belgesi](https://ttkb.meb.gov.tr/meb_iys_dosyalar/2025_11/26164023_2026_yks.pdf). İkisinin kimya bölümü karşılaştırıldı, aynı: 2027 sınavı da eski programa (9.1–9.5, 10.1–10.4) göredir.
- **Soru sayıları:** [2026-YKS Başvuru Kılavuzu](https://dokuman.osym.gov.tr/pdfdokuman/2026/YKS/basvuru_kilavuz06022026.pdf), Tablo 1A ve 1B. 2027 kılavuzu henüz bulunamadı; çıkınca tabloyu karşılaştır.
- **Süre ve puan:** aynı kılavuz. TYT 165 dakika, AYT 180 dakika. Ham puan, doğru sayısından yanlış sayısının dörtte biri çıkarılarak bulunur.
- **Sınıf dağılımı:** belge sınıf yazar, oturum yazmaz; dağılım kitapçıklar sayılarak bulundu (2018–2026). Programdaki 61 TYT sorusunun hepsi 9 ve 10. sınıf, 114 AYT sorusunun 113'ü 11 ve 12. sınıf konusudur. Konu konu tablo: `cikmis-sorular.md`.

Belge büyüktür (29 MB) ve yavaş iner; indirmeyi arka planda başlat, kesilirse `curl -C -` ile sürdür.

## Sınav yapısı

| | TYT | AYT |
|---|---|---|
| Kimya sorusu | 7 (Fen 20 soru: Fizik 7, Kimya 7, Biyoloji 6) | 13 (Fen 40 soru: Fizik 14, Kimya 13, Biyoloji 13) |
| Şık | 5 (A–E) | 5 (A–E) |
| Süre | 165 dakika, 120 soru | 180 dakika; sayısal aday iki testten 80 soru çözer |
| Yanlışın etkisi | 4 yanlış 1 doğruyu götürür | aynı |
| Konuların sınıfı (sayımla) | 9 ve 10. sınıf | 11 ve 12. sınıf |

Program geçişi: 2027 sınavı eski programa göredir (yukarıdaki belge). Türkiye Yüzyılı Maarif Modeli'nin sınava hangi yıl gireceği o yılın belgesinden öğrenilir; depodaki 9 ve 10. sınıf üniteleri belgeyle birebir örtüşmez (örnek: 9/03'teki orbital ve 10/04'teki gaz yasaları belgede 11. sınıf konusudur). TYT'ye çevirirken belgeyle karşılaştır, fazlasını çıkar, eksiğini ekle.

## TYT konuları ve depodaki karşılıkları

Numaralar MEB kazanım belgesinin ünite numaralarıdır. Eşleme ünite başlıklarına göredir; içerik yalnız 10/02 (Mol Kavramı) için satır satır karşılaştırıldı. Bir üniteye başlarken belgedeki açıklamaları aç: neye girileceği ve neye girilmeyeceği orada yazar (örnek: redoks denkleştirmesine TYT'de girilmez). Üniteler `kitap/9-sinif*` ve `kitap/10-sinif*` klasörlerindedir.

| TYT konusu | Depodaki ünite | Eksik ya da denetlenecek |
|---|---|---|
| 9.1 Kimya Bilimi | 9/01, 9/02 | Element ve bileşik adları, güvenlik işaretleri, laboratuvar malzemeleri |
| 9.2 Atom ve Periyodik Sistem | 9/03, 9/04, 9/05 | – |
| 9.3 Kimyasal Türler Arası Etkileşimler | 9/06, 9/07, 9/08 | – |
| 9.4 Maddenin Hâlleri | 9/09, 9/10, 10/04 | Hâl değişim grafikleri, buhar basıncı, plazma |
| 9.5 Doğa ve Kimya | yok | Yazılacak: su, çevre |
| 10.1 Temel Kanunlar ve Hesaplamalar | 10/01, 10/02, 10/03 | Kütlenin korunumu, sabit ve katlı oranlar. **10/02'de yok, TYT'ye eklenir:** normal şartlarda gaz hacmi (10.1.4.1), mol kavramının tarih içindeki değişimi ve "bağıl atom kütlesi" terimi (10.1.2.1) |
| 10.2 Karışımlar | 10/05, 10/06 | Ayırma yöntemleri; ppm tanıtılır, hesabı yapılmaz |
| 10.3 Asitler, Bazlar, Tuzlar | yok | Yazılacak |
| 10.4 Kimya Her Yerde | 9/01 kısmen | Temizlik, polimer, ilaç, gıda |

## AYT konuları

| AYT konusu | Depoda | Durum |
|---|---|---|
| Modern Atom Teorisi | 9/03 (orbital, dizilim) | Genişletilecek |
| Gazlar | 10/04 | Genişletilecek |
| Sıvı Çözeltiler ve Çözünürlük | 10/05, 10/06 | Genişletilecek |
| Tepkimelerde Enerji · Hız · Denge | yok | Yazılacak |
| Kimya ve Elektrik | yok | Yazılacak |
| Karbon Kimyasına Giriş · Organik Bileşikler | yok | Yazılacak |
| Enerji Kaynakları ve Bilimsel Gelişmeler | yok | Yazılacak |

## Konu seçerken

1. Depoda hazır üniteye dayanan konudan başla (örnek: Atom ve Yapısı). İçerik doğrulanmış olduğu için ilk örnek hızlı çıkar.
2. TYT'de beş sorunun biri, AYT'de iki sorunun biri işlem ister (13/63 ve 58/117). Anlatımın derinliğini buna göre ayarla.
3. Konuya ayıracağın yere sayımla karar ver: `python3 $S/kitap-eki/radar.py 10.1`. Az çıkan konu kitaptan çıkmaz, kısa yazılır (9.5'ten hiç, 10.4'ten bir soru çıktı; ikisi de programdadır). Soru metni kopyalanmaz.
