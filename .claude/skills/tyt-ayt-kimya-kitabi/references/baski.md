# Baskıya hazırlık

## Zincir

1. Taşmalı RGB PDF: yeni sayfada `sayfa_yap.py`, 9 ve 10. sınıf ünitelerinde `render.js … --baski` (kesim 210×297, her yanda en az 3 mm taşma, kesim izleri).
2. `baskiya_hazirla.py`: CMYK, siyah yazı, mürekkep sınırı, PDF/X-4 etiketi.
3. `on_kontrol.py`: ölçüm. HATA varsa kaynağa dön, düzelt, yeniden üret.
   Beyaz zeminli tek sayfa (örneğin yalnız akıl haritası) için `--tasma 0` ver; yoksa taşma yok diye HATA yazar.
4. Gözle kontrol: RGB ve CMYK sayfaları yan yana karşılaştır.

## `baskiya_hazirla.py` ne yapar

- Rengi ICC profiliyle çevirir: kuşe için FOGRA39, 1. hamur için FOGRA47 (Ubuntu `colord-data` paketi). Matbaa kendi profilini verirse `--profil`.
- Gri ve siyahı yalnız siyah kalıba alır. 14 puntodan küçük koyu yazıyı da %100 siyah yapar; böylece kalıp kayması yazıyı bulanıklaştırmaz. Belirgin lacivert küçük yazı siyah + camgöbeği basılır, siyaha dönmez.
- Görseller sayfadaki boyunda en az 300 dpi olur, hiçbir adımda küçültülmez (kullanıcı, 1 Ocak 2027: "en az 300dpi olsun"); `on_kontrol.py` altındakini HATA sayar.
- Toplam mürekkebi `--murekkep` sınırına indirir (varsayılan %300). Fazla mürekkep kurumaz, arka sayfaya geçer.
- `--sabit E30613=0,100,100,0` bir rengi elle belirler. Saf kırmızı ve camgöbeği zaten sabittir (gözlüklü 3B sayfalar için).
- Görüntü olarak gömülü 3B gözlük çizimi kendiliğinden tanınır (her pikselde G = B, hem kırmızı hem camgöbeği var): camgöbeği yalnız C, kırmızı yalnız M+Y, iki gözde de koyu olan yer K. Çıktıdaki "3B görsel" sayısı 3B sayfalardaki çizim sayısıyla aynı olmalı.
- Kanal farkı 6/255'i geçmeyen çizim ve yazı rengi gri sayılır, yalnız K olur.
- Açık kart zeminleri (bütün kanallar 215 ve üstü) en çok iki mürekkeple basılır. Profil bunlara gereksiz üçüncü mürekkep katar ve renk griye kaçar; betik kâğıtta en yakın rengi veren karışımı profille arar, profilinki daha yakınsa ona dokunmaz.
- Geniş siyah zemin soluk basılırsa `--sabit 000000=60,40,40,100` ver; küçük yazı yine yalnız siyah kalır.
- Bağlantıları siler, çünkü PDF/X kesim alanında bağlantı kabul etmez. Ekranda okunacak nüsha için RGB dosyayı kullan.
- Koni biçimli geçişler (`conic-gradient`) yaklaşık çevrilir; önemli yerde kullanma.

## Kavramlar, sade dille

- **Taşma:** Zeminin kesim çizgisinden dışarı uzaması. Olmazsa kenarda beyaz çizgi kalır.
- **Güvenli alan:** Yazının kesimden en az 5 mm içeride durması.
- **Cilt payı:** Sayfanın sırta bakan kenarındaki fazladan boşluk. Tutkal ciltte 12–15 mm iyi bir başlangıçtır; kalın kitapta matbaaya sor.
- **Forma:** Bir tabakaya basılan sayfa grubu, çoğunlukla 16 sayfa. Sayfa sayısı forma katı değilse boş sayfa çıkar.
- **Sırt:** Yaprak sayısı × kâğıt kalınlığı + kapak. `sirt_forma.py` hesaplar; kesin kalınlığı matbaa verir.
- **Montaj:** Sayfaları tabakaya dizmek matbaanın işidir. Tek tek, sıralı sayfa gönder.

## Matbaaya sorulacaklar

1. Hangi PDF standardını ve renk profilini istiyorsunuz?
2. Kâğıdın cinsi, gramajı ve kalınlığı (mikron) nedir?
3. Forma kaç sayfa? Cilt türü ne, cilt payı kaç mm olmalı?
4. Taşma 3 mm yeterli mi, kesim izi ister misiniz?
5. Toplam mürekkep sınırınız kaç?
6. Renkli prova verir misiniz?

## Bilinen sınırlar

- PDF/X-4 uyumu, Acrobat Pro kurulu bilgisayarda Acrobat ön denetimiyle sınanır: profil 5 "Convert to PDF/X-4 (Coated FOGRA39)" düzeltmesiz çalıştırılır, ardından "Sheetfed offset (CMYK) (GWG 2015)". Birleştirilen PDF'te belge kimliği, sürüm ve tarih bilgisi yeniden yazılmalıdır; yazılmazsa 8 hata verir (1 Ocak 2027). `baskiya_hazirla.py` çıktısı bununla henüz sınanmadı; matbaanın ön kontrolü yine gerekir.
- Kâğıt üzerinde renk denemesi yapılmadı.
- Üst baskı (overprint) ayarı eklenmez; siyah yazı için matbaanın yazılımı çoğunlukla kendisi ekler.
