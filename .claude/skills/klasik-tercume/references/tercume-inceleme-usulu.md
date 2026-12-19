# Yayımlanmış bir tercümeyi inceleme usulü

Kullanıcı bir tercümenin PDF'ini ya da metnini verip "incele, çeviri mantığını anla, Arapçayla karşılaştır, skill'e kaydet" dediğinde bu adımlar izlenir. Keşşâf, Müstasfâ, Şerhu'l-Mevâkıf ve el-Fasl incelemeleri böyle yapıldı; çıktıları `*-incelemesi.md` dosyalarıdır. İş `is-yonetimi` ile kendi klasöründe yürür.

## 1. Hazırlık

1. **İş klasörü** aç (`is.py yeni "… tercümesinin incelenmesi" --etiket tercume,skill,<alan>`).
2. **Metni çıkar:** iki dilli baskıda `python3 -I scripts/iki_dilli_ayir.py KITAP.pdf <scratchpad>/<kod> --ad c1`. Her cilt için ayrı. Tek dilli OCR metni (djvu txt) doğrudan kullanılır. Çıktılar telifli metindir: scratchpad'de kalır, depoya girmez.
3. **Arapçanın kaynağı:**
   - Eser Şâmile'de varsa (`shamela_find`, `book_queries` ile eserin adı) book numarasını not et. Bilinenler: Keşşâf 23627 (*el-İntisâf* ve *el-Kâfi'ş-şâf* ile), Müstasfâ 5459, el-Fasl 6521, Cürcânî *Ta'rîfât* 7312.
   - İki dilli baskıda karşı sayfa: PDF sayfasını Read aracıyla `pages` vererek görüntü olarak oku. `pdftotext` Arapçayı bozar, metin dosyasından Arapça okunmaz.
   - Şerhu'l-Mevâkıf Şâmile'de yok; yalnız karşı sayfa.
   - Karşı sayfa ile Şâmile ayrılırsa bu bir nüsha farkıdır, hata sayılmaz. Not edilir.

## 2. Önsöz ve künye: vaat listesi

Mütercimin ya da editörün önsözündeki her usul kararını madde madde yaz: esas neşir ve yazmalar, işaret sistemi, terim politikası, not politikası, âyet ve hadis gösterimi, saygı ifadeleri. Bu liste incelemenin § 1'idir ve sonra **uygulamayla karşılaştırılır** (Mevâkıf önsözü *Ta'rîfât* tanımlarını vaat etti, 493 notta hiç yoktu).

## 3. Sayımlar (grep, Türkçe sayfalarda)

Her incelemede aynı tablo doldurulur. Sayılar yaklaşıktır; tablo "yaklaşık" diye işaretlenir.

- Sabit kalıplar: فإن قيل/قلنا, فإن قلت/قلت karşılıkları, "yani", eserin kendi kalıbı ("Ebû Muhammed şöyle dedi").
- İşaretler: yuvarlak ve köşeli parantez (paragraf numaraları hariç), `[?]`, tireli ara söz.
- Notlar: toplam, türlerine göre (âyet künyesi, hadis kaynağı, kişi/fırka, terim, çeviri kararı, nüsha, bilgi), imzalar (çev., ed., Mütercim), kaynak türleri (DİA, Kitab-ı Mukaddes, Şâmile).
- Terim çiftleri ve dalgalanma: aynı Arapça terime verilen karşılıklar (örn. "bilgi"/"ilim", "Yazar"/"Îcî").
- Saygı ifadeleri: eklenmiş mi, atılmış mı.
- Âyet atıfları: `python3 scripts/sure_kontrol.py <notlar>.txt`. Notlar metinde de varsa birleşik dosyada iki kez sayılır; notları ayrı dosyaya al.

## 4. Pasaj seçimi

Eser başına 7 pasaj, her biri 2-4 sayfa. Türleri dengeli seç:

1. Bir **tanım** ya da taksim (olumsuzluk ve dal yoğun),
2. Bir **cedel** bölümü (itiraz-cevap, nakz, men'),
3. Bir **liste** (fırka, görüş sahipleri, şartlar),
4. Bir **polemik** ya da mezhebî yer (rü'yet, kesb, imâmet gibi tartışmalı konular),
5. Bir **alıntı** yoğun yer (âyet, hadis, şiir, Tevrat),
6. Bir **nakil** yoğun yer (kısa adlar, "denildi ki"),
7. **Notlar** ve mütercimin önsöz kararlarının uygulandığı yer.

Arapça metin elde varsa `python3 -I scripts/riskli_cumle.py <arapca>.txt --ozet` ile en yoğun paragraflara bak; pasajları oradan seç.

## 5. Karşılaştırma (ajana verilir)

Karşılaştırmayı `sonnet-yardimci` ajanına ver (eser başına bir ajan, paralel). Yönergeyi scratchpad'e yaz; ajan bu konuşmayı görmez. Yönergede şunlar olur:

- **Eser bilgisi:** künye, iki dilli düzen (hangi sayfa Türkçe), paragraf numarası, renk düzeni.
- **Kaynaklar:** Türkçe metin dosyası (grep/sed ile oku), Arapça sayfa görüntüsü (Read + `pages`; küçük yer için `pdftoppm -r 160` ile büyüt), Şâmile book numarası ve araç adları (`ToolSearch` ile şema yükleme cümlesi), sözlük için *Ta'rîfât* 7312.
- **Bakılacaklar:** (1) atlama ve ekleme, işaretin işlevi; (2) anlam hatası: zamir, kip, olumsuzluk, şart; (3) terim ve cedel kalıbı; (4) matn/şerh ayrımı ve ad açma; (5) polemik ve mezhebî ifade, başlıklar; (6) Kitab-ı Mukaddes ve özel isim; (7) âyet ve hadis; (8) notlar; (9) saygı ifadeleri; (10) dil katmanı; (11) iyi uygulamalar. Ayrıca `riskli_cumle.py` kategorileri.
- **Kanıt kuralı:** Her bulgu Arapça kısa alıntı + Türkçe kısa alıntı + yer (cilt, paragraf, sayfa). "kesin" ya da "şüpheli". Hata iddiasından önce Türkçe basılı sayfanın görüntüsüne de bakılır (`pdftotext` kalın yazıyı iki kez çıkarabilir).
- **Rapor:** Her pasaj bitince dosyaya eklenir (kesilirse iş kaybolmaz). Biçim: Doğru/iyi, Hata, Zaaf, Terim/parantez, Not. Sonunda "en önemli 5 bulgu", "genel kurala dönüşebilecek gözlemler", bakılan sayfalar.
- **Yetki:** Ajan depo dosyalarına dokunmaz, commit atmaz.

Ajan kullanım sınırına takılırsa `SendMessage` ile devam ettirilir; rapor dosyası kaldığı yeri gösterir.

## 6. Doğrulama (Opus)

- Raporun her "kesin" bulgusunu Arapçasından kendin oku: Şâmile'de ya da karşı sayfa görüntüsünde. Türkçeyi metin dosyasından ya da sayfa görüntüsünden doğrula.
- Ajanın iddiası tutmuyorsa çıkar ve IS.md'ye yaz (Fasl ajanının "Diğer fakihler kayboldu" iddiası yanlıştı).
- "Şüpheli" bulgular doğrulanmadıkça hata tablosuna girmez; gerekirse "zaaf" olarak, yumuşak dille.
- Sayıları grep ile yeniden say; ajanın sayısını aynen aktarma.

## 7. Yazım

**İnceleme dosyası** `references/<eser>-incelemesi.md`. Şablon:

1. Giriş: eserin türü ve bu incelemenin skill'e ne kattığı (iki üç cümle). Künye, yöntem.
2. **Tercüme mantığı:** mütercimin okuru, sadakat birimi, işaret, terim, not politikası ve bunun bedeli (bkz. `dort-tercume-karsilastirmasi.md` § 2).
3. § 1 künye ve önsöz ilkeleri (vaat listesi).
4. § 2 sayımlar tablosu.
5. § 3 örnek karşılaştırmalar: başlıkta yer ve Şâmile linki; Arapça alıntı → Türkçe alıntı; **Hata / Atlama / Zaaf / İyi** maddeleri; varsa **Ders**.
6. § 4 notlar.
7. § 5 hata ve zaaf tablosu: `# | Yer | Arapça | Tercüme | Tür | Ders`.
8. § 6 güçlü yanlar (korunacaklar).

**Telif:** Alıntılar kısa (birer cümle). Tercümenin geniş parçaları depoya girmez.

**Skill'e işleme:**
- Genel kural SKILL.md'ye girer (yeni bir alan çıktıysa § 3.x alt bölümü), kontrol listesine madde eklenir.
- Kalıplar `kalip-ve-terim-tablosu.md`'ye yeni bölüm; terimler `islami-kitap/assets/sozluk/<alan>.yaml`'a (TASLAK, `''` ile kaçan apostrof, `yaml.safe_load` ile doğrula).
- `dort-tercume-karsilastirmasi.md` (beşinci eser gelirse adı genişletilir): yan yana tabloya sütun, hata haritasına satır.
- SKILL.md description'ı 1024 karakteri aşmaz.

## 8. Kapanış

1. Testler: `kitap.py tahlil ornek-cikti/agir-metin/kitap.md` ve `ornek-cikti/mustasfa/kitap.md` (sonuçlar önceki işlerle aynı olmalı), `sure_kontrol.py` ve `riskli_cumle.py` örnek çıktılarda. Sonra `git checkout ornek-cikti/` (rapor gürültüsü).
2. IS.md: amaç, teslim edilenler, kararlar, ilerleme günlüğü (hangi model ne yaptı), açık sorular; `is.py dizin`.
3. Commit, push, IS.md'yi Drive'a yükle; inceleme dosyalarını kullanıcıya gönder; Türkçe özet: bulgular, eklenen kurallar, model dağılımı.
