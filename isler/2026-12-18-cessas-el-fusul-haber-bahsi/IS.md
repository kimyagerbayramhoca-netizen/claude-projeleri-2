---
baslik: Cessâs, el-Fusûl fi’l-usûl: haber bahsi tercümesi ve baskısı
durum: aktif
baslangic: 2026-12-18
guncelleme: 2026-12-18
etiketler: kitap,tercume,usul,kisisel
---

# Cessâs, el-Fusûl fi’l-usûl: haber bahsi tercümesi ve baskısı

## Amaç
Ebû Bekir er-Râzî el-Cessâs'ın (ö. 370/981) *el-Fusûl fi'l-usûl* adlı eserinin yalnız **haber/rivayet (hadis usulü) bahsini** Arapçasıyla birlikte Türkçeye tercüme edip, kullanıcının **kendi kullanımı için** (satış değil) **baskıya hazır iki dilli kitap** (sol sayfa Türkçe, sağ sayfa Arapça) olarak teslim etmek.

## Teslim edilecekler
- [ ] Arapça metin: Şâmile neşrinden harfi harfine, bab bab (`kitap/` içindeki kaynak dosyalarda)
- [ ] Türkçe tercüme (ağır metin yöntemi) + `tercume-notlari.md` + tahlil raporu
- [ ] Baskıya hazır PDF (orta boy, amerikan cilt, kesim paylı, gömülü yazı tipi)
- [ ] Dış kapak PDF'i (sırt kalınlığı sayfa sayısından)
- [ ] Son kalite kontrolü (`kitap.py denetle` + `tahlil`; isteğe bağlı `teslim-kontrolu`)

## Bu işe özel kurallar
- **Kapsam yalnız haber bahsi:** 3. cilt s. 31 "Bâbü'l-kelâm fi'l-ahbâr" ile başlar, s. 214'te biter (s. 215 "Ef'âlü'n-Nebî" babı kapsam dışı). Öncesi ve sonrası (nesih, şerâi', ef'âl, icmâ…) çevrilmez.
- `islami-kitap` skill'i, **Klasik eser tercümesi (Şâmile hattı)** + **ağır metin** yöntemi (`references/agir-metin.md`; usûl). Künyede `sozluk: [usul, kelam]` (skill'de hadis sözlüğü yok) + kitaba özel `kitap/cilt1/sozluk.yaml`.
- Arapça metin tek neşirden, harfi harfine; düzeltme/tamamlama yok. Neşrin sayfası her birimin kaynağında.
- **İki cilt:** 1. cilt 3/31–3/112 (haberin kısımları, mütevâtir, haber-i vâhidin mûcebi); 2. cilt 3/113–3/214 (haber-i vâhidin kabul şartları, mürsel, ziyadeler, rivayet yolları, râvinin muhalefeti). Bölme yeri ilk dizgiden sonra sayfa dengesine göre kesinleşir.
- **İzah katmanı var:** her iki dilli bölümün ardına `::: izah` (Ne yapıyor? / Akış / Kilit kavramlar / Neden önemli?); görüşler sahibine nispet, kaynaksız okuma "bize göre".
- Boy: **orta**, cilt: **amerikan**. Biçim: yalnız baskıya hazır PDF + dış kapak (Word/EPUB/sesli/web istenmedi).
- **Kişisel iş, satış yok:** teklif ve teslim tutanağı hazırlanmaz. Kaynak dosyalar (`kitap/*.md`, `tercume-notlari.md`, raporlar) depoda tutulur; derlenen PDF'ler (`kitap/*/cikti/`) ve `.onbellek/` büyük olduğu için depoya girmez, kullanıcıya dosya olarak gönderilir ve Drive'a yüklenir. Arapça metin klasik eser olduğundan kamu malıdır.
- Künyede: "Türkçe tercüme yapay zekâ yardımıyla hazırlanmıştır; yayımlanmadan önce bir uzman tarafından gözden geçirilmelidir." Bitişte uzman kontrolü gerektiği açıkça söylenir.

## Bağlam ve kaynaklar
- Şâmile: *el-Fusûl fi'l-usûl*, kitap no 676 (4 cilt; Kuveyt Evkaf neşri sayfalamasıyla). Haber bahsi: [3/31, sayfa 665](https://shamela.ws/book/676/665) → [3/214, sayfa 811](https://shamela.ws/book/676/811). Sonraki bab: [3/215 Ef'âlü'n-Nebî](https://shamela.ws/book/676/812).
- Tespit edilen bablardan bazıları: Bâbü'l-kelâm fi'l-ahbâr ve ihtilâfi'n-nâs fî usûli'l-ahbâr (3/31) · Zikru vücûhi'l-ahbâr ve merâtibihâ (İsâ b. Ebân'dan, 3/35) · Mûcebü ahbâri'l-âhâd (3/63) · Kabûlü şerâiti ahbâri'l-âhâd (3/113) · el-Haberü'l-mürsel (3/145) · Ziyâdâtü elfâzi'l-hadîs (3/177) · (rivayet yolları/icâze-kitâbet, 3/193 civarı) · Râvinin/selefin hadise muhalefeti (3/208 civarı). Tam bab listesi metin alınırken çıkarılacak.
- Hacim tahmini: ~184 Arapça sayfa (Şâmile'de 147 sayfa kaydı); yaklaşık 50-55 bin Arapça kelime. İki dilli orta boyda kabaca 550-650 sayfa (tahmin; ilk babın dizgisinden sonra kesinleşir).

## Kararlar
| Tarih | Karar | Neden |
|---|---|---|
| 2026-12-18 | Kapsam: 3/31 "Bâbü'l-kelâm fi'l-ahbâr" – 3/214 (Ef'âl babından önce) | Kullanıcı yalnız haber/rivayet kısmını istedi; eserde bu bahis bu sayfalar arasında |
| 2026-12-18 | Orta boy, amerikan cilt; yalnız PDF + kapak | Kullanıcının seçimi |
| 2026-12-18 | İş satış değil, kullanıcının kendisi için; teklif/tutanak yok, kaynaklar depoda | Kullanıcı açıkça belirtti (ilk cevaptaki "müşteriye teslim" ve "vakıf" seçimleri geçersiz) |
| 2026-12-18 | İzah katmanı eklenecek; iki cilt | Kullanıcının seçimi |
| 2026-12-18 | Künye boş: yalnız başlık, yazar, "Deneme Baskısı", yıl, telif ve yapay zekâ notu | Kullanıcının isteği |
| 2026-12-18 | `uzman_onayi: gerekli` (çıktılar TASLAK filigranlı) | Uzman bilgisi yok; güvenli varsayılan. Kullanıcıya soruldu |
| 2026-12-18 | Örnek bölüm onaylandı. Çalışma sırası: önce Arapça metnin tamamı, sonra tercüme, en son izah. TASLAK filigranı kaldırıldı (`uzman_onayi: yok`) | Kullanıcının isteği |
| 2026-12-18 | Tereddüt notları okuyucuya görünen dipnotlara çevrildi | Uzman bakmayacağı için okuyucu şüpheli okumaları görmeli (`denetle` önerisi) |
| 2026-12-18 | Arapça metin Şâmile'den betikle çekilir (`araclar/samile_cek.py`), bloklar `araclar/blok.py` ile kurulur | Harfi harfine aktarım; elle kopyalama hatası olmasın |
| 2026-12-18 | Örnek bölüm kapsamı III, 31–36 (1. bab + 2. babın tevâtür kısmı) | Üslup ve sayfa düzeni onayı için yeterli, iki bab türünü de gösteriyor |
| 2026-12-18 | "عليه السلام" Türkçede {sav}; neşir düzeltilmez, şüpheli yerler tereddüt notuyla | Skill kuralı; "Bu Kitap Hakkında"da açıklandı |

## İlerleme günlüğü
| Tarih | Ne yapıldı | Model |
|---|---|---|
| 2026-12-18 | İş açıldı; Şâmile'de eser (no 676) bulundu, haber bahsinin sınırları tespit edildi (3/31–3/214); klasör `.gitignore`'u yazıldı | Opus (ana oturum) |
| 2026-12-18 | İş kişisel kullanım olarak yeniden düzenlendi: ticari bölüm ve teklif adımları kaldırıldı, `.gitignore` yalnız derleme çıktılarını dışlayacak şekilde değişti | Opus (ana oturum) |
| 2026-12-18 | `kitap/cilt1` açıldı. Örnek bölüm yazıldı (`kitap.md`): III, 31–36 Arapça (Şâmile 665–668) + tercüme + 2 izah + 5 dipnot + 6 tereddüt. `kaynak-defteri.yaml` (8 kayıt, hepsi Şâmile'de açılıp okundu), `sozluk.yaml`, `tercume-notlari.md`. `denetle`: kesin hata yok. `tahlil`: karşılıksız terim 0. PDF 32 sayfa + kapak derlendi, sayfalar görsel olarak incelendi (âyet kelime aralıkları doğru; sözlükteki ashâbımız yinelemesi giderildi) | Opus (ana oturum) |
| 2026-12-18 | Arapça metnin tamamı çekildi: `kitap/cilt1/arapca-metin.md` (III, 31–109), `kitap/cilt2/arapca-metin.md` (III, 113–211); örnek bölümle karşılaştırıldı, fark yok. Tercüme III, 36–48'e kadar ilerledi (`kitap/cilt1/ceviri/03…08`), kitaba beş paralel blok eklendi; okuma notları dipnotta (15); `blok.py`'ye âyet dönüşümü eklendi; PDF 58 sayfa | Opus (ana oturum) |
| 2026-12-18 | Bağımsız tercüme denetimi: 16 bulgu; 14'ü kabul, 1'i kısmen, 1'i Şâmile'ye dönülerek reddedildi (ayrıntı `kitap/cilt1/tercume-notlari.md`). Düzeltmeler işlendi, PDF ve kapak yeniden derlendi | opus-danisman ajanı (denetim) + Opus (değerlendirme) |
| 2026-12-18 | Tercüme III, 48–59'a ilerledi: `ceviri/09…14` (tevâtürün istidlâlle bilinen kısmı, sayı meselesi, tek kişinin haberi zarûrî bilgi vermez, gönül yatışması, ihtilaflı haberi reddedenler, masumun sözü). Altı paralel blok eklendi, okuma dipnotları 16–26; 2. bab bitti. `sozluk.yaml`'a yeni terim ve tercihler işlendi; yazım birliği (âdil, ilzâm, selâm) düzeltildi. `denetle`: kesin hata yok; `tahlil`: kalan ✗'ler bilinen yanlış alarm. PDF 112 sayfa + kapak, son sayfalar görsel olarak incelendi | Opus (ana oturum) |

## Sıradaki adımlar
Sıra (kullanıcı kararı): **Arapça metin (tamam) → tercüme (sürüyor) → izah.**
1. Tercümeye III, 63'teki 3. babla devam: "[باب القول في بيان موجب أخبار الآحاد وما في معناه]" (Şâmile 692, `kitap/cilt1/arapca-metin.md` 321. satır); kitap.md'ye `# ÜÇÜNCÜ BAB | …` başlığı ekle. Sonra III, 75 "[باب الكلام في قول أخبار الآحاد في أمور الديانات]" (456. satır) → `# DÖRDÜNCÜ BAB`. Yöntem: Türkçeyi `kitap/cilt1/ceviri/NN-ad.md`'ye yaz (1. satır başlangıç ifadesi, 2. satır bitiş ifadesi, varsa `ayet: s:a@k1-k2` satırları, boş satır, paragraflar), `python3 -I araclar/blok.py kitap/cilt1/arapca-metin.md <dosya> "<TR başlık> | <AR başlık> | Cessâs, *el-Fusûl fi'l-usûl*, III, x–y (Şâmile neşri, kitap nr. 676)"` ile bloğu kur, kitap.md'de `== SON KISIM ==` önüne ekle. Şüpheli okumalar `[^okumaN]` dipnotu (sıradaki: okuma27). Âyetler `{ayet:s:a@k1-k2}`.
2. Her parçadan sonra `denetle` + `tahlil`; ✗ satırları ya düzelt ya `sozluk.yaml`'a işle.
3. 1. cilt III, 109'da biter; sonra `kitap.py yeni kitap/cilt2`, aynı yöntemle III, 113–211.
4. Tercüme bitince izahlar (her paralel bloğun ardına), sonra son kontrol ve baskı PDF'leri.

**Gelinen yer:** III, 59 (Şâmile 691), 2. babın sonu: "…فَأَغْنَى عَنْ إعَادَتِهِ." Sıradaki: III, 63, 3. bab. Cilt 1'de kalan: III, 63–109 (arapca-metin.md 321. satırdan sonu).

## Açık sorular
- Bitiş için hedef tarih var mı?

## Elle kontroller
<!-- teslim-kontrolu raporundaki ELLE satırları buraya eklenir; yalnız gerçekten yapılan kontrol [x] olur. -->
