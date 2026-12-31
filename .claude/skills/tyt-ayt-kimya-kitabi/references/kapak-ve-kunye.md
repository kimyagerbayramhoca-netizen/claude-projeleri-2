# Kapak ve künye

**Doğrulama durumu:** Künye ve mevzuat maddeleri genel bilgiyle yazıldı, resmî kaynaktan henüz doğrulanmadı. Baskıdan önce mevzuat.gov.tr ve ISBN Türkiye sayfasından denetle, yayınevi ve matbaayla teyit et.

## Kapak

1. Sayfa sayısı kesinleşince `sirt_forma.py` ile sırtı hesapla. Sayfa sayısı değişirse kapak yeniden üretilir.
2. `assets/kapak-ornek.json` dosyasını kopyala, metinleri değiştir, `kapak_yap.py` ile üret, `baskiya_hazirla.py`'den geçir.
3. Denetle: ön kapakta ad, sınav, yazar · sırtta ad (sırt 5 mm'den dar ise boş) · arkada kısa tanıtım, barkod alanı.
4. `--taslak` barkod alanına not yazar; matbaaya giden dosyada kullanma.

Kapakta "en çok satan", "ÖSYM uyumlu", "onaylı" gibi kanıtlanamayan ifade kullanma. ÖSYM, MEB ve okul logosu koyma.

## Künye sayfası (doğrulanacak liste)

Kitabın 2. sayfasına yazılır. Bilinmeyeni uydurma, köşeli ayraçla boş bırak:

- Kitabın adı, sınavı, basım sayısı ve yılı
- Yazar, varsa editör, dizgi ve kapak tasarımı
- ISBN
- Yayıncının adı, adresi, yayıncı sertifika numarası
- Matbaanın adı, adresi, matbaa sertifika numarası, basım yeri ve tarihi
- Telif uyarısı: "Bu kitabın tamamı ya da bir bölümü izinsiz çoğaltılamaz."
- Yazı tiplerinin ve görsellerin kaynakları, gerekiyorsa lisansları

## Kullanıcıya hatırlat

- ISBN ve bandrol yayıncı ya da kendi adına yayımlayan yazar tarafından alınır; satılacak kitapta zorunluluğu baskıdan önce sorulur.
- Yalnız kendi öğrencilerine dağıtılacak ücretsiz ders notunda farklı kurallar geçerli olabilir; okul idaresine ve matbaaya sor.
