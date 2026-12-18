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
| 2026-12-18 | Örnek bölüm kapsamı III, 31–36 (1. bab + 2. babın tevâtür kısmı) | Üslup ve sayfa düzeni onayı için yeterli, iki bab türünü de gösteriyor |
| 2026-12-18 | "عليه السلام" Türkçede {sav}; neşir düzeltilmez, şüpheli yerler tereddüt notuyla | Skill kuralı; "Bu Kitap Hakkında"da açıklandı |

## İlerleme günlüğü
| Tarih | Ne yapıldı | Model |
|---|---|---|
| 2026-12-18 | İş açıldı; Şâmile'de eser (no 676) bulundu, haber bahsinin sınırları tespit edildi (3/31–3/214); klasör `.gitignore`'u yazıldı | Opus (ana oturum) |
| 2026-12-18 | İş kişisel kullanım olarak yeniden düzenlendi: ticari bölüm ve teklif adımları kaldırıldı, `.gitignore` yalnız derleme çıktılarını dışlayacak şekilde değişti | Opus (ana oturum) |
| 2026-12-18 | `kitap/cilt1` açıldı. Örnek bölüm yazıldı (`kitap.md`): III, 31–36 Arapça (Şâmile 665–668) + tercüme + 2 izah + 5 dipnot + 6 tereddüt. `kaynak-defteri.yaml` (8 kayıt, hepsi Şâmile'de açılıp okundu), `sozluk.yaml`, `tercume-notlari.md`. `denetle`: kesin hata yok. `tahlil`: karşılıksız terim 0. PDF 32 sayfa + kapak derlendi, sayfalar görsel olarak incelendi (âyet kelime aralıkları doğru; sözlükteki ashâbımız yinelemesi giderildi) | Opus (ana oturum) |
| 2026-12-18 | Bağımsız tercüme denetimi: 16 bulgu; 14'ü kabul, 1'i kısmen, 1'i Şâmile'ye dönülerek reddedildi (ayrıntı `kitap/cilt1/tercume-notlari.md`). Düzeltmeler işlendi, PDF ve kapak yeniden derlendi | opus-danisman ajanı (denetim) + Opus (değerlendirme) |

## Sıradaki adımlar
1. Kullanıcının örnek bölüm (PDF + kapak) hakkındaki görüşünü al: üslup, sayfa düzeni, izah yoğunluğu, uzman durumu.
2. Onaydan sonra 2. babın devamı: III, 36'daki "قال عيسى: وأما الخبر الذي يعلم كذبه" (Şâmile 668 sonu) ifadesinden başla; `shamela_open_many` kitap 676, sayfa 668 → 811. Her parça: tahlil, tercüme, izah, kaynak defteri.
3. 1. cildi III, 112'ye (Şâmile ~735) kadar götür; sonra `kitap.py yeni kitap/cilt2` (künye 1. ciltten kopyalanır, alt başlık "II. Cilt").
4. Her oturum sonunda buraya hangi sayfaya kadar gelindiğini yaz.

**Gelinen yer:** III, 36 (Şâmile 668), "قال عيسى: وأما الخبر الذي يعلم كذبه" öncesi.

## Açık sorular
- Kitaba bakacak bir uzman var mı? Yoksa `uzman_onayi: yok` yapılıp TASLAK filigranı kaldırılsın mı?
- Bitiş için hedef tarih var mı?

## Elle kontroller
<!-- teslim-kontrolu raporundaki ELLE satırları buraya eklenir; yalnız gerçekten yapılan kontrol [x] olur. -->
