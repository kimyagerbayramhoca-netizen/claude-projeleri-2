# Sürüm kaydı — genis-ozet-aciklamali-metin

Sürüm numarası `.claude-plugin/plugin.json` ile `scripts/build.js` içindeki `VERSION` değerinde tutulur; build.js
ürettiği her Word belgesinin özel özelliklerine (`Skill = genis-ozet-aciklamali-metin <sürüm>`) bu sürümü yazar.

Testler (depo kökünden): `python3 -m unittest discover -s genis-ozet-aciklamali-metin/tests -v`

## 2.1.0 — 2026-12-17

Görünüm aynı kaldı; belgeler daha düzgün, iş akışı tek komut oldu.

- **PDF varsayılan teslim**: her belge Word ve PDF olarak verilir. PDF yazı tiplerini gömer; telefonda da aynı görünür.
- **hazirla.py**: tek komutla denetim → derleme → docx doğrulama → PDF → incelenecek sayfaların önizleme görüntüleri
  (bir bakışta hepsini gösteren `*-sayfalar.jpg` dahil) → teslim özeti. Kesin hata varsa derlemez.
- **check.py**
  - Kesin hatalar (`✗`: dipnot, açıklamasız paragraf, bozuk tablo, eksik zorunlu satır) incelenecek maddelerden (`•`)
    ayrıldı. Kesin hata varken çıkış kodu 2'dir.
  - Yeni **yazım birliği** denetimi: aynı kelimenin iki türlü yazılışını (Buhârî/Buhari, Kur'ân/Kuran, helâl/helal)
    ve kitabın yazımından ayrılan kelimeleri bulur; kitabın çoğunlukla kullandığı yazımı ve düzeltilecek satırları
    gösterir. Anlam ayıran çiftler (dinî/dini, hâlâ/hala, hâdise/hadise …) uyarı vermez.
- **Word belgesi**
  - Yazar alanı artık "Un-named" değil; başlık, konu ve açıklama dolu.
  - Metin dili Türkçe (Arapça için ar-SA): yazım denetimi ve tireleme doğru çalışır.
  - Dul/yetim satır denetimi açık.
  - Otomatik tipografi: “ ” ‘ ’ tırnaklar, …, sayı aralığında –. "Hz. Peygamber", "s. 48", "b. Cebel", "(s.a.v.)"
    satır sonunda bölünmez.
- **Âyet numaraları**
  - Ardışık âyetlerde numara âyet halkasının içinde görünür; eski yazımdaki `۝٢٥` çift halka yapmaz.
  - Âyet metni API'den geldiği gibi (numarasıyla) yazılır.
  - to_pdf.py, KFGQPC Hafs yazı tipi kurulu değilse onu bir kez indirip önbellekte saklar.
- docx paketi 9.x sürümüne bağlandı; uyumsuz sürümde anlaşılır hata verir.
- `references/ornek/`: bütün satır türlerini gösteren eksiksiz örnek içerik (metin, dipnot, özet).
- `tests/`: denetim, derleme, tipografi, âyet numarası ve tek komut akışı için testler.

## 2.0.0 — 2026-12-12

- Word derleyicisi SKILL.md'den `scripts/build.js` dosyasına taşındı.
  - İçerikteki `|` artık metin düşürmüyor: tek alanlı satırlar satırın tamamını alıyor, `\|` düz çizgi yazıyor.
  - Hatalı satır `dosya:satır` gösterip derlemeyi durduruyor.
- `scripts/check.py`: teslim öncesi denetim.
  - Tam metin: eksik cümle, dipnot sırası, açıklamasız paragraf, satır içi Arapça.
  - Özet: uzunluk oranı, kutusuz âyet, anılmayan atıf, kaynakta olmayan isim/sayı, biçim, kaynaklar listesi.
- `scripts/to_pdf.py`: PDF'e çevirme.
  - İçindekiler doldurulur, başlıklar yer imi olur.
  - Yedek yazı tipleri kullanılır.
  - İncelenecek sayfalar listelenir.
- SKILL.md
  - Tek dipnot numaralama kuralı.
  - Arapça yalnızca araçlardan alınır (quran.com QPC metni, hadis için Şâmile); asla uydurulmaz.
  - Taranmış PDF için OCR; uzun kitaplar için ilerleme dosyası.
  - İsteğe bağlı eklentiler: içindekiler, kitap sayfa numarası, akılda kalacaklar, tekrar soruları, terimler sözlüğü.
- Renk rehberi ve okuma kılavuzu yalnızca belgede kullanılan öğeleri gösteriyor; başlıklar gezinti bölmesinde.

## 1.0 — ilk kurulum

Kullanıcının kurulu skill'i: kilitli Geniş Özet ve Açıklamalı Tam Metin formatı, derleyici SKILL.md içinde.
