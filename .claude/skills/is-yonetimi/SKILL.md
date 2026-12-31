---
name: is-yonetimi
description: Her işi kendi klasöründe ve kendi IS.md dosyasıyla yürütür. "Yeni iş aç", "şu iş için klasör aç", "işe devam edelim", "işlerim neler", "işi kapat/beklemeye al", ya da kullanıcı yeni bir proje, müşteri işi, belge, tasarım veya analiz başlattığında kullan. Ayrıca bir işin adı geçtiğinde önce o işin IS.md dosyasını okumak için kullan.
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
- **Google Drive kopyası (kapalı: `CLAUDE.md`):** Kullanıcı 30 Aralık 2026'da depolama sorunu yüzünden durdurdu; bu adımı atla. Yeniden isterse: Bu oturumda Google Drive bağlantısı varsa, değişen `IS.md` ve yeni çıktıları Drive'daki **Claude İşler** klasörüne (klasör kimliği `1f599_8qDcm5Ne0u5-KSIRIvaEmXOmVLH`) aynı klasör düzeniyle yükle. Drive bağlayıcısı var olan dosyanın içeriğini değiştiremez: yenisini yükle, sonra aynı klasördeki eski aynı adlı dosyayı (search_files ile bul) çöpe at; böylece kopya çoğalmaz. `isler/README.md` dizinini de güncelle. Asıl kaynak depodur; Drive telefondan okumak içindir.

### Durum değişikliği
`python3 .claude/skills/is-yonetimi/scripts/is.py durum <klasör-adı> <aktif|beklemede|tamamlandi>`
Beklemeye alınan işte, dönüldüğünde neye ihtiyaç olacağını (eksik dosya, kullanıcıdan beklenen) **Sıradaki adımlar**a mutlaka yaz.

## Kalite çıtası (her iş için)
- **Teslimden önce `teslim-kontrolu` kapısı zorunludur** (`python3 -I .claude/skills/teslim-kontrolu/scripts/teslim_kontrol.py --is isler/<iş>`). KALDI varken teslim yok. Yazılım işlerinde baştan sona `yazilim-isi` akışını izle.
- **Satılan işte** başlamadan önce teklif, teslimde teslim tutanağı `teklif-ve-teslim` skill'iyle hazırlanır; teklif no, tarih ve durum IS.md'deki `## Ticari bilgiler` tablosuna yazılır. Tutar, müşteri adı ve kişisel veri IS.md'ye yazılmaz; teklif açılınca iş klasörüne `.gitignore` yazılır ve `ciktilar/`, `kaynaklar/` depoya girmez (depo herkese açık).
- Teslimden önce çıktıyı kendin kontrol et: sayıları, iddiaları, dosyaların açıldığını doğrula. Doğrulayamadığını açıkça yaz.
- Teslim dosyaları `ciktilar/` altında, müşteriye gidecek isimle (Türkçe karakter ve boşluk olmadan) durur.
- Kullanıcıya çıktıyı dosya olarak gönder (telefondan açılabilsin); kısa bir özetle birlikte.
- İş başka bir skill'e uyuyorsa (örn. `genis-ozet-aciklamali-metin`, `seo-audit`, `financial-analyst`) o skill'i kullan ve IS.md'ye hangi skill'in kullanıldığını yaz.
