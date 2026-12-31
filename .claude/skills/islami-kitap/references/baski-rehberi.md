# Baskı rehberi: boy, cilt, kâğıt, kapak, matbaaya teslim

## Kitap boyları

Ölçüler kesim (son) ölçüsüdür, en × boy. Künyede adıyla (`boyut: roman`) ya da ölçüyle (`boyut: 14x20`, `boyut: 140x200mm`) yazılır.

| Ad | cm | Ne için | Punto (kendiliğinden) |
|---|---|---|---|
| `mini` | 10 × 14 | Dua/cüz kitapçığı, cep risâlesi | 9.5 |
| `cep` | 11 × 17 | Dua, zikir, evrâd, kısa risâle | 10 |
| `kucuk` | 12.5 × 19.5 | İlmihal özeti, hikâye, gençlik | 10 |
| `roman` | 13.5 × 21 | Telif/tercüme kitapların çoğu (varsayılan) | 10.5 |
| `genis` | 14 × 21 | Daha geniş satırlı okuma kitabı | 10.5 |
| `a5` | 14.8 × 21 | Kurum/dernek yayını, ders notu | 10.5 |
| `15x23` | 15 × 23 | Ders kitabı, şerh | 10.5 |
| `orta` | 16 × 24 | İlmî eser, tefsir/hadis şerhi, tez | 11 |
| `ders` | 17 × 24 | Ders/akademik | 11 |
| `b5` | 17.6 × 25 | Ansiklopedik eser | 11 |
| `buyuk` | 19.5 × 27.5 | Albüm, hat/mimari, büyük ilmihal | 11.5 |
| `kare` | 20 × 20 | Çocuk kitabı | 11.5 |
| `a4` | 21 × 29.7 | Çalışma kitabı | 11.5 |

Arapça metni bol kitaplarda (şerh, metin-tercüme) bir boy büyüğünü seçmek Arapça satırların sıkışmasını önler.

## Cilt türleri

| `cilt:` | Ne | İç kenar (cilt payı) | Sayfa katı | Kapak |
|---|---|---|---|---|
| `amerikan` | Karton kapak, tutkallı sırt | en × %13.5 | 2 | arka + sırt + ön, kesim payıyla |
| `iplik` | İplik dikişli, karton kapak | en × %12.5 | 16 | aynı |
| `sert` | Mukavva ciltli (bez/deri/kuşe kaplama), iplik dikişli | en × %12.5 | 16 | mukavva kaplama ölçüsü; şömiz isteğe bağlı |
| `tel` | Tel dikiş (ortadan zımba) | en × %11 | 4 | arka + ön, sırtsız |
| `spiral` | Spiral | en × %10 + 8 mm | 2 | ön ve arka ayrı sayfa |

Seçim:

- **48 sayfadan az**: tel dikiş (amerikan ciltte sırt incelir, yazı sığmaz).
- **48–480 sayfa**: amerikan cilt; kitap çok okunacaksa (ders, ilmihal) iplik dikiş.
- **480 sayfadan çok** ya da kalıcı eser, hediye baskı, mushaf boyu şerh: iplik dikiş ya da sert kapak.
- Tel dikiş 64 sayfayı geçmez (70 g kâğıtta); geçerse denetim uyarır.

## Kenar boşlukları

Boşsa boydan hesaplanır: üst %8.5, alt %10 (sayfa boyunun), dış %10, iç (cilt payı) cilt türüne göre (yukarıdaki tablo). Kalın amerikan ciltte (400+ sayfa) iç kenarı 2–3 mm artırmak iyi olur: `kenar: "18 21 21 14"` (üst alt iç dış, mm).

## Kâğıt ve sırt

Sırt = ⌈sayfa ÷ 2⌉ × gramaj × hacim ÷ 1000 mm (+ karton kapak payı 0.6 mm, + `sirt_ek`).

| Kâğıt | `kagit_gramaj` | `kagit_hacim` |
|---|---|---|
| 1. hamur | 60–90 | 1.0–1.25 |
| Enso / kitap kâğıdı (krem) | 60–80 | 1.5–2.0 |
| İthal şamua | 60–80 | 1.6–2.0 |
| İnce İncil kâğıdı (kalın şerhler) | 40–50 | 1.0 |

Matbaa kâğıdın kesin sırt ölçüsünü verirse `sirt_ek` ile eşitle (ör. hesap 14.2, matbaa 15 diyor → `sirt_ek: 0.8`). Sırt 6 mm'den inceyse sırta yazı konmaz.

## Sert kapak ölçüsü

Yaygın formül (mücellit farklı ölçü verirse alanlarla eşitle):

- Mukavva: en + 1 mm, boy + 6 mm (her yönden ~3 mm taşma)
- Sırt mukavvası: blok kalınlığı + 2 × `mukavva` (2.5) + 2 mm
- Oluk (menteşe boşluğu): `oluk` 7 mm, her iki yanda
- Katlama payı: `katlama_payi` 15 mm, dört kenarda (mukavvanın arkasına kıvrılır)
- Kaplama açık ölçüsü = 2 × katlama + 2 × mukavva eni + 2 × oluk + sırt mukavvası

Şömiz (`somiz: evet`): kulak + arka + sırt + ön + kulak, 3 mm kesim payıyla; kulak eni `somiz_kulak` (80 mm). Yüz eni = mukavva + oluğun kapalı kitapta görünen kısmı (`oluk` − `mukavva`) + ön kenarı saran 2 mm; sırt = sırt mukavvası + 2 mm. Basımevlerinin payları birbirinden farklıdır: baskıdan önce mücellidin şablonuyla karşılaştır. Ön kulağa `somiz_on_kulak` (yoksa arka kapak yazısı), arka kulağa `somiz_arka_kulak` (yoksa yazar adı) basılır. Arka kapak ve kulak yazılarında boş satır paragrafı ayırır; `**kalın**` ve `*italik*` kullanılabilir (künyede `alan: |` ile çok satırlı yazılır). Ön kulağa kitabı, arka kulağa müellifi tanıtan kısa bir yazı koy; arka kapak yazısını kulakta tekrarlama.

## Forma

Matbaa 16 (bazen 32) sayfalık formalarla basar. `forma: 0` iken cilt türünün gerektirdiği kat uygulanır; matbaa isterse `forma: 16` yaz, sona boş sayfa eklenir. Boş sayfalar sona eklenir; istenirse kaynakçadan sonra "Notlar" sayfası olarak bırakılabilir.

## Renk

- `renk: siyah` (varsayılan): iç baskı tek renk; başlık ve çerçeveler siyah/gri.
- `renk: renkli`: başlık ve çerçeveler `vurgu_rengi` ile; iç baskı 4 renk ya da 2 renk (siyah + vurgu) olmalı, matbaaya söyle.
- Dış kapak her zaman renkli (CMYK'ya matbaa çevirir; kesin renk için matbaadan prova iste).

## Matbaaya teslim listesi

1. `cikti/<ad>.pdf` (iç sayfalar): kesim payı 3 mm, kesim işaretleri, bütün yazı tipleri gömülü (betik denetler).
2. `cikti/<ad>_kapak.pdf`: açık kapak; sırt ölçüsünü matbaanın kâğıdıyla teyit et.
3. Söylenecekler: boy, cilt türü, sayfa sayısı, kâğıt (gramaj, cins), iç baskı rengi, kapak selefonu (mat/parlak), adet.
4. Künye sayfasında: ISBN, yayıncı sertifika no, matbaa adı ve sertifika no, baskı yılı ve yeri (Türkiye'de basılı yayınlarda künye bilgileri yasal zorunluluktur).
5. ISBN ve bandrol işleri yayıncınındır (ISBN: Kütüphaneler ve Yayımlar Genel Müdürlüğü). Barkod yalnız geçerli ISBN için çizilir.
6. Bu skill mushaf basmak için değildir (mushaf basımı Diyanet İşleri Başkanlığı Mushafları İnceleme ve Kıraat Kurulunun iznine bağlıdır). Âyet alıntılayan kitaplarda âyetler Medine Mushafı metninden alınır.

## Word dosyası

Word kopyası aynı boy, kenar ve bölüm düzenindedir; matbaa Word isterse bunu verin, ama baskı kalıbı için PDF esastır (Word sürümüne göre satır kırılımı değişebilir). Açılışta "alanlar güncellensin mi?" sorusuna **Evet**: içindekiler ve dizin Word'ün sayfa numaralarıyla yenilenir.
