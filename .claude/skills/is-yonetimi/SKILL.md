---
name: is-yonetimi
description: Her işi kendi klasöründe ve kendi IS.md dosyasıyla yürütür. "Yeni iş aç", "şu iş için klasör aç", "işe devam edelim", "işlerim neler", "işi kapat/beklemeye al", ya da kullanıcı yeni bir proje, müşteri işi, belge, tasarım veya analiz başlattığında kullan. Ayrıca bir işin adı geçtiğinde önce o işin IS.md dosyasını okumak için ve kullanıcıya bir çıktı göstermeden önce kullan: önce aç, kendin dene, hata varsa düzelt, sonra getir.
---

# İş yönetimi

Kullanıcı profesyonel işlerini bu depoda yürütüyor. Her iş `isler/<YYYY-AA-GG>-<kisa-ad>/` klasöründe durur. O işin bütün bağlamı klasördeki `IS.md` dosyasındadır: amaç, teslimler, işe özel kurallar, kaynaklar, kararlar, ilerleme günlüğü, sıradaki adımlar. Oturumlar arasında hafıza `IS.md`'dir; konuşma geçmişi değil.

Betik: `python3 .claude/skills/is-yonetimi/scripts/is.py` (depo kökünden çalıştır).

## Klasör düzeni

```
isler/
  README.md              ← bütün işlerin dizini (betik üretir, elle düzenleme)
  _sablon/IS.md          ← yeni işlerin şablonu
  2026-12-18-ornek-is/
    IS.md                ← işe özel talimat ve hafıza (her zaman var)
    kaynaklar/           ← kullanıcının verdiği girdiler (gerekince açılır)
    ciktilar/            ← teslim edilen dosyalar (gerekince açılır)
    notlar/              ← ara çalışmalar, taslaklar (gerekince açılır)
```

Alt klasörleri boş açma; ilk dosya gelince aç. Büyük ikili dosyaları (onlarca MB zip, video) depoya koyma; IS.md'ye nerede olduklarını yaz.

## İş akışları

### Yeni iş
1. Kullanıcının isteğinden kısa ve açık bir başlık çıkar (örnek: "Ahmet Bey web sitesi SEO denetimi").
2. `python3 .claude/skills/is-yonetimi/scripts/is.py yeni "<başlık>" --etiket <alan1,alan2>`
3. Açılan `IS.md`'yi doldur: **Amaç**, **Teslim edilecekler**, **Bu işe özel kurallar**, **Bağlam ve kaynaklar**. Kullanıcının söylemediği bir şeyi kural diye yazma; kullanıcının yanıtlayacağı bilinmeyeni **Açık sorular**'a, kaynaktan bakılacak bilgiyi **Doğrulanacaklar**'a yaz.
4. Gerçekten belirsiz ve işi değiştirecek bir nokta varsa kullanıcıya en fazla 1-3 kısa soru sor; yoksa işe başla.

### İşe devam
1. İş adı geçtiyse ya da kullanıcı "devam" dediyse: `python3 .claude/skills/is-yonetimi/scripts/is.py liste --durum aktif` ile bul, sonra o işin `IS.md`'sini baştan sona **oku**.
2. "Bu işe özel kurallar" bölümü, genel alışkanlıklarından önce gelir.
3. "Sıradaki adımlar"dan devam et.

### Her çalışma oturumunun sonunda (atlama)
- **İlerleme günlüğü**ne satır ekle: tarih, ne yapıldı (somut, dosya adlarıyla), hangi model/ajan.
- Alınan kararları **Kararlar** tablosuna gerekçesiyle yaz.
- **Teslim edilecekler** kutucuklarını güncelle; **Sıradaki adımlar**ı yeniden yaz.
- Künyede `guncelleme:` tarihini bugüne çek, sonra `python3 .claude/skills/is-yonetimi/scripts/is.py dizin`.
- Değişiklikleri commit et ve dalına push et.
- **Google Drive kopyası:** Bu oturumda Google Drive bağlantısı varsa, değişen `IS.md` ve yeni çıktıları Drive'daki **Claude İşler** klasörüne (klasör kimliği `1f599_8qDcm5Ne0u5-KSIRIvaEmXOmVLH`) aynı klasör düzeniyle yükle. Drive bağlayıcısı var olan dosyanın içeriğini değiştiremez: yenisini yükle, sonra aynı klasördeki eski aynı adlı dosyayı (search_files ile bul) çöpe at; böylece kopya çoğalmaz. `isler/README.md` dizinini de güncelle. Asıl kaynak depodur; Drive telefondan okumak içindir.

### Durum değişikliği
`python3 .claude/skills/is-yonetimi/scripts/is.py durum <klasör-adı> <aktif|beklemede|tamamlandi>`
Beklemeye alınan işte, dönüldüğünde neye ihtiyaç olacağını (eksik dosya, kullanıcıdan beklenen) **Sıradaki adımlar**a mutlaka yaz.

## Getirmeden önce: aç, dene, düzelt

Kullanıcının kuralı: **"Önce aç, kendin dene, hata varsa düzelt, sonra bana getir."** Kullanıcı çoğu zaman telefondan bakar; bozuk bir çıktıyı düzeltecek durumda değildir. Hatayı ilk gören o olmamalı. Kural gösterilen her şey için geçerlidir: teslim, ara parça, tek sayfa, skill ya da betik değişikliği.

1. **Aç.** Kaynağa değil, bitmiş çıktıya bak. Çıktı son değişiklikten sonra üretilmiş olmalı; eski dosyaya bakıp "düzgün" demek en sık düşülen hatadır.
2. **Dene.** Kullanıcı bununla ne yapacaksa onu sen yap (aşağıdaki tablo). Komutun hatasız bitmesi deneme sayılmaz.
3. **Düzelt.** Hatayı kaynağında düzelt, benzerlerini de ara, çıktıyı yeniden üret ve değişen yeri yeniden aç. Temiz çıkana kadar 1-3'ü tekrarla. "Şu hata var, düzelteyim mi?" diye sorma; yalnız karar kullanıcınınsa ya da düzeltme istenen işin dışına taşıyorsa sor.
4. **Getir.** Dosyayı gönder. Neyi açıp denediğini ve neyi düzelttiğini birer cümleyle söyle. Deneyemediğin bir şey varsa açıkça yaz.

| Çıktı | Nasıl açılır | Ne denenir |
|---|---|---|
| Kitap | `islami-kitap`: `kitap.py dene kitap.md`, sonra yazdığı resimler | betiğin satırları; değişen sayfalar okuyucu gibi okunur |
| PDF | değişen sayfaları `pdftoppm -r 80 -png` ile resme çevir, Read ile bak | taşan yazı, boş sayfa, bölünen tablo, sayfa sayısı, bağlantılar |
| Word, Excel, sunum | `soffice --headless --convert-to pdf`, sonra PDF gibi | içindekiler ve alanlar dolu mu; `#REF!` gibi formül hatası; toplamlar tutuyor mu |
| Web sayfası, uygulama | Chromium'da (Playwright) telefon ve masaüstü boyunda; ekran görüntüsüne bak | düğmeler, form, arama; konsol hatası; telefonda yana kayma |
| Program, betik, bot | temiz bir klasörde, kullanıcıya yazdığın komutla | gerçek girdi, boş ve hatalı girdi, Türkçe harfler; testler |
| Skill, talimat | yeni kuralı gerçek bir işte baştan sona uygula | komutlar yazıldığı gibi çalışıyor mu; bozuk örneği yakalıyor mu |
| Metin, tercüme | son hâlini baştan sona oku | alıntı, sayı ve atıf kaynağında doğrulanmış mı |
| Görsel | Read ile aç | yazım, kesilen kenar, ölçü |
| Ses, video | `ffprobe`; videodan birkaç kare çıkarıp bak | süre, bölüm işaretleri; sesi dinleyemediğini söyle |
| Bağlantı, yüklenen dosya | adresi ya da dosyayı yeniden aç | doğru dosya mı, boyutu tutuyor mu, kullanıcı açabilir mi |

Müşteriye ya da satışa giden işte bundan sonra `teslim-kontrolu` kapısı da çalışır; bu dört adım onun yerine geçmez.

## Kalite çıtası (her iş için)
- **Teslimden önce `teslim-kontrolu` kapısı zorunludur** (`python3 -I .claude/skills/teslim-kontrolu/scripts/teslim_kontrol.py --is isler/<iş>`). KALDI varken teslim yok. Yazılım işlerinde baştan sona `yazilim-isi` akışını izle.
- **Satılan işte** başlamadan önce teklif, teslimde teslim tutanağı `teklif-ve-teslim` skill'iyle hazırlanır; teklif no, tarih ve durum IS.md'deki `## Ticari bilgiler` tablosuna yazılır. Tutar, müşteri adı ve kişisel veri IS.md'ye yazılmaz; teklif açılınca iş klasörüne `.gitignore` yazılır ve `ciktilar/`, `kaynaklar/` depoya girmez (depo herkese açık).
- Her çıktı § "Getirmeden önce"deki dört adımdan geçer. Sayılar ve iddialar kaynağından doğrulanır; doğrulanamayan açıkça yazılır.
- Teslim dosyaları `ciktilar/` altında, müşteriye gidecek isimle (Türkçe karakter ve boşluk olmadan) durur.
- Kullanıcıya çıktıyı dosya olarak gönder (telefondan açılabilsin); kısa bir özetle birlikte.
- İş başka bir skill'e uyuyorsa (örn. `genis-ozet-aciklamali-metin`, `seo-audit`, `financial-analyst`) o skill'i kullan ve IS.md'ye hangi skill'in kullanıldığını yaz.
