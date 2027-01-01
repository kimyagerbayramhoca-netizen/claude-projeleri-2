# ÖSYM ölçüsünde sayfa: dizgi, tablo, grafik, üç boyutlu çizim, baskı boyu

Kullanıcının isteği (30 Aralık 2026): yazı, punto, satır aralığı, tablo, renk ve çizgi ÖSYM ölçüsünde; Arial ailesi 9 punto; çizimler güncel üç boyutlu ve CMYK; sayfa 21 × 27 cm, kesim payı 5 mm. **Durumu:** kullanıcı örnek karşılıklı sayfayı onayladı (30 Aralık 2026; gizli depo, `kimya-rotasi/ornek-21x27/`). Yeni sayfalar bu belgeye göre kurulur. Hazır iki ünite hâlâ A4'tür; soruları ÖSYM şablonlarına göre elden geçirilirken bu düzene çevrilecek.

## Ölçüler

2018–2026 TYT ve AYT'nin 18 resmî kitapçığından betikle ölçüldü. Ölçen betikler ve ayrıntılı kart: gizli depo, `kimya-rotasi/osym-olcu/OLCU.md`.

| Öge | Ölçü |
|---|---|
| Yazı | Arial ailesi, 9 pt, siyah (yalnız K); sola yaslı, hecelemesiz |
| Satır aralığı | ÖSYM'de 10,2–10,5 pt, kalın kök 11 pt; alt simgeli satırdan sonra 12–13,4 pt. Bizde 10,5 ve 11,25 pt, simgeliden sonra 13 pt |
| Alt ve üst simge | 8 pt, 3 pt aşağıda ya da yukarıda |
| Soru no | kalın, sağa yaslı; metin numaranın başından 16,8 pt içeride |
| Taban çizgisinden taban çizgisine | metin → kök 19 · kök → öncül 16 · öncül → öncül 13 · öncül → kökün devamı 16 · kök → not 13,5 · kök → şık 16 · şık → şık 22 (iki satırlık şıktan sonra 20) pt |
| Öncül | numara 9,9 pt, metin 22,65 pt içeride; "Buna göre" kalın ve **virgülsüz** (2024–2026 AYT ve 2025–2026 TYT Fen sayfalarında 49 kullanımın 47'si), öncüller ince, "ifadelerinden hangileri doğrudur?" kalın |
| Şık | harf ince; metin 12,06 pt içeride; beşi yan yana 47 pt adım; ABC 0 / 77 / 154 pt, altında D 35, E 130 pt |
| Tablo | bütün çizgiler 1,0 pt siyah; başlık zemini `#FFF5DB`, başlık ince yazı; satır 20 pt, iki satırlık 31 pt; ortalı (bizde 20,25 ve 30,75) |
| Grafik | eksen 1,0 pt, dolu ok ucu; eğri 1,3 pt kırmızı, ikinci eğri mavi; kesikli yardımcı çizgi 0,7 pt; yazı 9 pt |
| Olumsuz söz | kök kalın, söz altı çizili (0,9 pt) |
| Sayfa çizgileri | bant 1,02 pt, sütun ve alt çizgi 1,53 pt. ÖSYM bu çizgilerin rengini her yıl değiştirir; bizde kitabın renginin açık tonu (AYT kobalt, TYT kehribar) |
| Yoğunluk | sayfada 4 soru; sorunun altında 45–95 pt işlem yeri |

**Bütün ölçüler 0,75 pt'nin (1 px) katıdır.** Chromium satırı tam piksele oturtur; 10,35 pt yazılırsa satırlar bir 10,5 bir 9,75 pt aralıkla dizilir ve göz bunu seçer. Yeni ölçü eklerken de buna uy.

## Sayfa

- Kesim 210 × 270 mm, taşma 5 mm, kâğıt 234 × 294 mm; kesim izi taşmanın 1 mm dışında başlar.
- Dizgi alanı 182 mm: iki sütun (metin 79 mm = 224 pt), ara 12 mm. Cilt tarafında 16 mm, dışta 12 mm boşluk; tek ve çift sayfa aynalıdır.
- Üst bant 9–17,6 mm: solda "KİMYA ROTASI · AYT KİMYA", sağda ünite ve test adı. Altlık 256 mm'den başlar: solda seviye ya da konu yönlendirmesi, ortada sayfa numarası, sağda Doğru / Yanlış / Net.
- Ünite sekmesi dış kenarda, kesim çizgisini 5 mm aşar; yazısı kesimden 4 mm içeridedir.
- Soru alanına süs, balon, yuvarlak şık ve seviye işareti konmaz. ÖSYM'nin adı, logosu ve filigranı kullanılmaz; sayfa resmî belge gibi gösterilmez.

## Yazı tipi

Gerçek Arial (2.82) kullanılır. Microsoft'un ücretsiz dağıttığı özgün paket (`arial32.exe`) ve sözleşmesi gizli depoda, `kitap/fontlar/arial/` içindedir. Dört yüzü `araclar/arial_kur.sh` çıkarır ve parmak izini denetler; `bas.sh` bunu kendiliğinden çağırır. Sözleşmenin dedikleri: sınırsız kurulur, PDF'e alt küme olarak gömülür; dosyalar değiştirilmez, yeniden adlandırılmaz ve **parayla dağıtılmaz**. Bu yüzden TTF dosyası kitapla, zip'le ya da açık depoyla verilmez; matbaaya yalnız yazısı gömülü PDF gider. Paket yalnız projeye kurulur, sisteme değil: eski ünitelerin yedek yazı tipi değişmesin.

Arial bulunamazsa harf genişlikleri aynı olan Liberation Sans devreye girer (satırlar en çok 1 pt oynar) ve `bas.sh` hata verir.

## Üç boyutlu çizim

**1 Ocak 2027'den beri yeni görsel Adobe'de üretilir:** ölçüyü Python hesaplar, Illustrator çizer, Photoshop bitirir (gizli depo, `kimya-rotasi/sablonlar/gorsel/`, kullanım gizli deponun `CLAUDE.md` dosyasında). TYT 1 ve AYT 1'in sayfa içi çizimleri de oradan gelir. Aşağıdakiler eski Blender çizimleri içindir, tarihçe olarak durur.

"Güncel 3B" gerçek sahne çekimiydi (Blender, Cycles), sonra ince koyu dış çizgi eklenirdi. Gözlükle bakılan kırmızı-camgöbeği sayfa (`uc_sayfa.py`) ayrı bir şeydir. Dosyalar gizli depoda: `kimya-rotasi/cizim3b/`.

- Yeni sahne: `iki_kap.py`, `kalorimetre.py` ya da `molekul.py` örnek alınır; ortak parçalar `ortak3b.py` içindedir (cam, sıvı, beher, sayısal termometre, küre, çubuk, dönel cisim).
- Yazı resme girmez. Sahne, etiket yerlerini `png/<ad>.json` dosyasına yazar; yazı ve gösterme çizgisi sayfada üstüne konur.
- Baskı boyunda en az 300 dpi (örnektekiler 358–423). Önce küçük boyda dene (`en` 400 px, örnek 24–32), beğenince baskı boyunda çek: üç çizim 4 çekirdekle 4,5 dakika sürdü.
- Kesitte (önü açık kap) sıvı için `sivi_ince()` kullan; `sivi()` kıran sıvıdır, kesitte simsiyah çıkar.
- Yer gölgesi nesnenin üstüne binmesin: kapalı nesnede `cek(…, golge_ic=0)`, camda varsayılan `.35` (gölge camdan görünür), havada duran molekül modelinde `golge=0`.
- Etiket çizgisi parçanın **içinde** biter, sınır çizgisinde ya da başka bir parçanın hemen yanında değil; başka bir parçanın üstünden geçmez. Her parçanın noktası sahnede `noktalar=` ile verilir, sayfada oranla yer tahmin edilmez.
- Gölgenin kenarı saf beyaza inmelidir (`kenar.py`), yoksa baskıda resmin dikdörtgeni belli olur.
- Parlak yeşil ve camgöbeği CMYK'da biraz söner; gerçek baskı rengi matbaanın provasından görülür.

## Kurmak ve denetlemek

```bash
bash /home/user/kitap-kaynaklari/kimya-rotasi/ornek-21x27/bas.sh      # kur → ölç → PDF → CMYK → ön kontrol (3 saniye)
```

Denetim şunlara bakar: her cevap ve çeldirici koddan yeniden hesaplanır, aynı değer iki şıkta olamaz; yazı 9 ve 8 punto dışına çıkamaz; metin sütundan taşamaz; şekil yazıları çakışamaz; baskıda RGB öge kalmaz, taşma 5 mm, resimler en az 300 dpi, siyah yazı tek mürekkeptir.
