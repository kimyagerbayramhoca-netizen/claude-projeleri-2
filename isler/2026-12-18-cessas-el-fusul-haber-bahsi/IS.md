---
baslik: Cessâs, el-Fusûl fi’l-usûl: haber bahsi tercümesi ve baskısı
durum: aktif
baslangic: 2026-12-18
guncelleme: 2026-12-18
etiketler: kitap,tercume,usul,musteri
---

# Cessâs, el-Fusûl fi’l-usûl: haber bahsi tercümesi ve baskısı

## Amaç
Ebû Bekir er-Râzî el-Cessâs'ın (ö. 370/981) *el-Fusûl fi'l-usûl* adlı eserinin yalnız **haber/rivayet (hadis usulü) bahsini** Arapçasıyla birlikte Türkçeye tercüme edip, müşteriye **baskıya hazır iki dilli kitap** (sol sayfa Türkçe, sağ sayfa Arapça) olarak teslim etmek.

## Teslim edilecekler
- [ ] Teklif (T-2026-NNN), müşteri onayı
- [ ] Arapça metin: Şâmile neşrinden harfi harfine, bab bab (`notlar/` değil, depo dışı `kaynaklar/`)
- [ ] Türkçe tercüme (ağır metin yöntemi) + `tercume-notlari.md` + tahlil raporu
- [ ] Baskıya hazır PDF (orta boy, amerikan cilt, kesim paylı, gömülü yazı tipi)
- [ ] Dış kapak PDF'i (sırt kalınlığı sayfa sayısından)
- [ ] `teslim-kontrolu` kapısı geçti (çıkış 0)
- [ ] Teslim tutanağı

## Ticari bilgiler
<!-- Satılan işte doldurulur (teklif-ve-teslim skill'i). Yalnız no, tarih, durum. Tutar, müşteri adı ve kişisel veri yazılmaz (depo herkese açık). -->
| Belge | No | Tarih | Durum |
|---|---|---|---|

## Bu işe özel kurallar
- **Kapsam yalnız haber bahsi:** 3. cilt s. 31 "Bâbü'l-kelâm fi'l-ahbâr" ile başlar, s. 214'te biter (s. 215 "Ef'âlü'n-Nebî" babı kapsam dışı). Öncesi ve sonrası (nesih, şerâi', ef'âl, icmâ…) çevrilmez.
- `islami-kitap` skill'i, **Klasik eser tercümesi (Şâmile hattı)** + **ağır metin** yöntemi (`references/agir-metin.md`; usûl). Künyede `sozluk: [usul, hadis]` (skill'de hangileri varsa).
- Arapça metin tek neşirden, harfi harfine; düzeltme/tamamlama yok. Neşrin sayfası her birimin kaynağında.
- **İki cilt:** 1. cilt 3/31–3/112 (haberin kısımları, mütevâtir, haber-i vâhidin mûcebi); 2. cilt 3/113–3/214 (haber-i vâhidin kabul şartları, mürsel, ziyadeler, rivayet yolları, râvinin muhalefeti). Bölme yeri ilk dizgiden sonra sayfa dengesine göre kesinleşir.
- **İzah katmanı var:** her iki dilli bölümün ardına `::: izah` (Ne yapıyor? / Akış / Kilit kavramlar / Neden önemli?); görüşler sahibine nispet, kaynaksız okuma "bize göre".
- Boy: **orta**, cilt: **amerikan**. Biçim: yalnız baskıya hazır PDF + dış kapak (Word/EPUB/sesli/web istenmedi).
- Müşteriye satılan iş: `ciktilar/`, `kaynaklar/`, `teklif/`, `teslim/` depoya girmez (klasördeki `.gitignore`). IS.md'ye tutar ve müşteri adı yazılmaz; müşteri "Vakıf-M" diye anılır.
- Künyede: "Türkçe tercüme yapay zekâ yardımıyla hazırlanmıştır; yayımlanmadan önce bir uzman tarafından gözden geçirilmelidir." Teslimde uzman kontrolü gerektiği açıkça söylenir.

## Bağlam ve kaynaklar
- Şâmile: *el-Fusûl fi'l-usûl*, kitap no 676 (4 cilt; Kuveyt Evkaf neşri sayfalamasıyla). Haber bahsi: [3/31, sayfa 665](https://shamela.ws/book/676/665) → [3/214, sayfa 811](https://shamela.ws/book/676/811). Sonraki bab: [3/215 Ef'âlü'n-Nebî](https://shamela.ws/book/676/812).
- Tespit edilen bablardan bazıları: Bâbü'l-kelâm fi'l-ahbâr ve ihtilâfi'n-nâs fî usûli'l-ahbâr (3/31) · Zikru vücûhi'l-ahbâr ve merâtibihâ (İsâ b. Ebân'dan, 3/35) · Mûcebü ahbâri'l-âhâd (3/63) · Kabûlü şerâiti ahbâri'l-âhâd (3/113) · el-Haberü'l-mürsel (3/145) · Ziyâdâtü elfâzi'l-hadîs (3/177) · (rivayet yolları/icâze-kitâbet, 3/193 civarı) · Râvinin/selefin hadise muhalefeti (3/208 civarı). Tam bab listesi metin alınırken çıkarılacak.
- Hacim tahmini: ~184 Arapça sayfa (Şâmile'de 147 sayfa kaydı); yaklaşık 50-55 bin Arapça kelime. İki dilli orta boyda kabaca 550-650 sayfa (tahmin; ilk babın dizgisinden sonra kesinleşir).

## Kararlar
| Tarih | Karar | Neden |
|---|---|---|
| 2026-12-18 | Kapsam: 3/31 "Bâbü'l-kelâm fi'l-ahbâr" – 3/214 (Ef'âl babından önce) | Kullanıcı yalnız haber/rivayet kısmını istedi; eserde bu bahis bu sayfalar arasında |
| 2026-12-18 | Orta boy, amerikan cilt; yalnız PDF + kapak | Kullanıcının seçimi |
| 2026-12-18 | Müşteri vakıf; belge.py'de `tur: sirket` (özel hukuk tüzel kişisi) seçilecek, yetki maddesi konmayacak | belge.py'de vakıf türü yok; vakıf kamu kurumu değil, tacir olmayabilir (HMK 17) |
| 2026-12-18 | İzah katmanı eklenecek; iki cilt | Kullanıcının seçimi |

## İlerleme günlüğü
| Tarih | Ne yapıldı | Model |
|---|---|---|
| 2026-12-18 | İş açıldı; Şâmile'de eser (no 676) bulundu, haber bahsinin sınırları tespit edildi (3/31–3/214); klasör `.gitignore`'u yazıldı | Opus (ana oturum) |

## Sıradaki adımlar
1. Kullanıcıdan teklif bilgileri: ücret/fiyatlama, teslim tarihi, sağlayıcı (kullanıcının kendi) bilgileri.
2. `teklif-ve-teslim` ile teklif (önce `isler/_saglayici.json`), teslim kapısından geçir, kullanıcıya gönder.
3. Teklif onayından sonra: Arapça metni bab bab Şâmile'den al (`kaynaklar/`), ilk babı tercüme edip örnek sayfa dizgisini müşteriye göster (üslup onayı).

## Açık sorular
- Ücret ve ödeme planı; teslim tarihi.
- Kapakta/künyede yayıncı adı, ISBN, çevirmen/editör adı kim olacak?

## Elle kontroller
<!-- teslim-kontrolu raporundaki ELLE satırları buraya eklenir; yalnız gerçekten yapılan kontrol [x] olur. -->
