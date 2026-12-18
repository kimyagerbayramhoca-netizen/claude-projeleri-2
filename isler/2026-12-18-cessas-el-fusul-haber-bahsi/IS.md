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
- `islami-kitap` skill'i, **Klasik eser tercümesi (Şâmile hattı)** + **ağır metin** yöntemi (`references/agir-metin.md`; usûl). Künyede `sozluk: [usul, hadis]` (skill'de hangileri varsa).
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

## İlerleme günlüğü
| Tarih | Ne yapıldı | Model |
|---|---|---|
| 2026-12-18 | İş açıldı; Şâmile'de eser (no 676) bulundu, haber bahsinin sınırları tespit edildi (3/31–3/214); klasör `.gitignore`'u yazıldı | Opus (ana oturum) |
| 2026-12-18 | İş kişisel kullanım olarak yeniden düzenlendi: ticari bölüm ve teklif adımları kaldırıldı, `.gitignore` yalnız derleme çıktılarını dışlayacak şekilde değişti | Opus (ana oturum) |

## Sıradaki adımlar
1. `kitap.py kontrol`, sonra `kitap.py yeni kitap/cilt1` ve `kitap/cilt2`; künye (orta boy, amerikan, `sozluk`, `kunye_ek`, iki dilli ayarlar).
2. `references/agir-metin.md`'yi oku; 1. babın (3/31–3/34) Arapçasını Şâmile'den harfi harfine al, tahlil + tercüme + izah yap, `denetle` ve `yap --onizleme` ile örnek sayfaları kullanıcıya göster (üslup onayı).
3. Onaydan sonra bab bab devam; her oturum sonunda IS.md'ye hangi sayfaya kadar gelindiğini yaz.

## Açık sorular
- Künye: yayıncı adı, ISBN (varsa), çevirmen/editör adı ne yazılacak? (Bilinmezse boş kalır.)
- Bitiş için hedef tarih var mı?

## Elle kontroller
<!-- teslim-kontrolu raporundaki ELLE satırları buraya eklenir; yalnız gerçekten yapılan kontrol [x] olur. -->
