# Betiklerin son deneme sonuçları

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
- `--kagit hamur`, `--profil`, 210×297 dışındaki iç sayfa boyları
- Akıl haritasında `alt` düğümleri ve dışarıdan SVG merkez şekli
- Skill’in yeni bir oturumda baştan sona kullanılması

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
