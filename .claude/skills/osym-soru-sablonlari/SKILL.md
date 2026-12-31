---
name: osym-soru-sablonlari
description: >-
  Kimya dışındaki TYT, AYT ve YDT derslerinin (fizik, biyoloji, matematik, geometri, Türkçe, edebiyat, tarih, coğrafya, felsefe, psikoloji, sosyoloji, mantık, din kültürü, İngilizce, Arapça) konu anlatımı planı ve ÖSYM'nin 2018–2026 sorularından çıkarılmış soru şablonları. Hangi ünite ve durak, programın sınırı, konudan kaç soru çıktığı, hangi kalıpta sorulduğu, yanlış şıkların hangi hatadan doğduğu, test reçetesi buradan bulunur. Kullanıcı bu derslerden soru, test, deneme, yeni nesil ya da ÖSYM tarzı soru, soru bankası, konu anlatımı, ünite planı ya da kitap istediğinde; "bu konudan kaç soru çıktı", "bu konu yeni programda var mı", "hangi şablonla sorayım", "fizik kitabına başla", "taslağı yenile", "2028 konu listesi çıktı" gibi sözlerde skill'in adını anmasa da bunu kullan. Kimya için tyt-ayt-kimya-kitabi skill'i kullanılır.
---

# ÖSYM soru şablonları ve konu planı: kimya dışındaki dersler

On dersin taslağı hazırdır: her ders için **konu anlatımının planı** ve **soru şablonları**. Konu metni ve soru daha yazılmadı; yazım aşaması kullanıcının isteğiyle, ders ders başlar. İşin geçmişi ve kararları: `isler/2026-12-30-osym-soru-sablonlari-butun-dersler/IS.md`.

Belgeler satılacak kitapların kaynağı olduğu için bu depoda değil, gizli depodadır. Bu dosya onları nasıl kullanacağını anlatır.

## Belgeye ulaş

Gizli depo `kimyagerbayramhoca-netizen/kitap-kaynaklari`, klasör `ders-taslaklari/`. Oturumda yoksa `add_repo` ile (push yetkisiyle) ekle, önce oradaki `CLAUDE.md`'yi oku. Kayıt doğrudan `main` dalına yapılır, PR açılmaz.

```bash
T=/home/user/kitap-kaynaklari/ders-taslaklari     # depo nereye klonlandıysa
python3 $T/ortak/oku.py fizik                     # dersin üniteleri ve belgenin bölümleri
python3 $T/ortak/oku.py fizik kaldırma            # konunun ünitesi: plan, ünite kartı, şablonlar, kullanılmış olaylar, denetim listesi
python3 $T/ortak/oku.py fizik TYT 4               # ünite numarasıyla
python3 $T/ortak/oku.py fizik --sablon 4 8        # şablon kartları
python3 $T/ortak/oku.py fizik --bolum reçete      # adında bu söz geçen bölüm
```

Belgenin tamamı (`<ders>/BELGE.md`) uzundur; onu yalnız bir dersi baştan planlarken oku, tek konu için `oku.py` yeter. "18-3", 2018'in 3. sorusu demektir.

## Dersler

| Ders (klasör) | Soru | Ünite | Durak | Şablon | Planlanan anlatım sayfası / test |
|---|---|---|---|---|---|
| `fizik` | 189 | 21 | 78 | 16 | TYT 146 / 59 · AYT 224 / 83 |
| `biyoloji` | 171 | 21 | 78 | 14 | TYT 154 / 69 · AYT 214 / 86 |
| `matematik` (geometri içinde) | 720 | 28 | 108 | 18 | TYT 326 / 153 · AYT 256 / 95 |
| `turkce-edebiyat` | 576 | 33 | 94 | 24 | TYT 268 / 116 · AYT 304 / 100 |
| `tarih` | 234 | 20 | 92 | 17 | TYT 188 / 93 · AYT 232 / 90 |
| `cografya` | 198 | 19 | 79 | 17 | TYT 182 / 79 · AYT 184 / 75 |
| `felsefe` (psikoloji, sosyoloji, mantık içinde) | 252 | 25 | 101 | 18 | TYT 168 / 77 · AYT 310 / 120 |
| `din` | 99 | 20 | 90 | 15 | TYT 174 / 84 · AYT 170 / 69 |
| `ingilizce` (YDT) | 720 | 23 | 96 | 18 | 442 / 224 |
| `arapca` (YDT) | 720 | 24 | 104 | 22 | 454 / 219 |

Kimya burada yoktur: 180 sorusu ve 17 şablonu `tyt-ayt-kimya-kitabi` skill'indedir.

## Soru yazarken

1. **Konuyu aç:** `oku.py <ders> <konu>`. Ünite kartındaki "Sınır" (yabancı dilde "Program") satırı bağlar; programda olmayan şey sorulmaz.
2. **Şablonu seç:** konunun satırındaki şablonlardan biri. Sayı, o kalıbın kaç kez sorulduğudur. Hiç sorulmamış konuda "öneri" yazar.
3. **Önce planı yaz:** her soru için tek satır: konu, şablon, düğüm, seviye, beş şıkkın dördünün hangi hatadan doğduğu. Testin dengesi "Test reçetesi ve denetim" bölümündedir.
4. **Soruyu iskeletten kur.** Olay, sayı ve cümle bizimdir. Listelenen ÖSYM olayı yinelenmez, bizim bir olayımız da iki soruda geçmez.
5. **Denetle:** `oku.py` çıktısının sonundaki liste. Sayılar kodla yeniden hesaplanır. Soru, anahtarı görmeyen ayrı bir ajana çözdürülür. Özgünlük taraması kimya skill'indeki `scripts/ozgunluk.py` ile aynı yöntemdir: ardışık altı sözcük kaynakta varsa cümle değişir.

Şık, kök, çözüm ve dil için genel kurallar: kimya skill'inde `references/soru-yazimi.md` (kimyanın hesap sınırları öteki derste geçmez).

## Konu anlatırken

Ünite kartı sırayı verir: açılış sorusu, anlatım sırası, bağıntı, sınır, yanılgılar, ana çizim, akıl haritasının dalları. "Bir ünitenin ve bir durağın sayfaları" bölümü sayfa düzenini gösterir. Sayfa sayıları plandır, yazarken değişir.

Baskı ölçüsü bütün derslerde kullanıcının kararıdır: 21 × 27 cm, 5 mm kesim payı, Arial 9 punto, ÖSYM'ninki gibi dizgi, CMYK ve güncel üç boyutlu çizim. Ölçüler kimya skill'inde `references/osym-dizgi.md`, sayfa parçaları gizli depoda `kimya-rotasi/ornek-21x27/`.

Bir dersin yazımına başlarken önce tek örnek (bir durak anlatımı ya da bir test) gösterilir; kalanı onaydan sonra yazılır.

## Değişmeyen kurallar

- **YGS ve LYS'ye bakılmaz**; yalnız 2018 ve sonrası.
- **Şablon alınır, metin alınmaz.** ÖSYM, MEB ve yayınevinin cümlesi, olayı, sayı takımı ve şıkkı kullanılmaz. Kitapçık metni hiçbir depoya konmaz.
- **Ezberden yazılmaz:** âyet, hadis, Arapça metin, edebî alıntı, tarih, kişi, yer ve istatistik kaynaktan doğrulanır; doğrulanamayan değiştirilir.
- Din dersinde yansız dil kullanılır; Peygamber, melek ve sahabe çizilmez. Hangi mealin basılacağı ve izni yazımdan önce kararlaştırılır.
- Satıştan önce `teslim-kontrolu` kapısı ve dersin öğretmeninin okuması gerekir.

## Taslağı yenilemek

- **2028 konu listesi yayımlanınca** her dersin `unite.py` dosyasına yeniden bakılır. Kitap yeri (9–10. sınıf TYT, 11–12. sınıf AYT) bizim varsayımımızdır; hangi konunun buna bağlı olduğu `IS.md`'nin "Doğrulanacaklar" kısmında yazar.
- **Yeni yılın soruları gelince** `ortak/arac/` betikleri kitapçıktan soruları ayırır, okuyucu kodlar, `ortak/uyum.py` resmî anahtarla karşılaştırıp `kodlar.json` dosyasını yeniler.
- Metin `icerik.py`'de, plan `unite.py`'dedir. `bash $T/ortak/bas.sh <ders>` PDF'i basar, sayfaları ölçer, `BELGE.md`'yi yeniler. Sayılar kodlardan hesaplanır, elle yazılmaz.

## Neye güvenmeli?

- **Sağlam:** soru sayısı, cevap harfi, kökün biçimi (kitapçıktan ve resmî anahtardan sayıldı). Konu ve şablonda iki okuma büyük ölçüde aynıdır (kappa 0,71–1,00).
- **Yorum:** düğüm, yanlış şık türü, adım ve zorluk. Dersin "Yöntem ve sınırlar" bölümündeki uyum tablosu ne kadar güvenileceğini gösterir.
- **Eksik:** taslakları dersin öğretmeni okumadı. Arapçada hangi sınıfın hangi programla sınava gireceği doğrulanamadı.
