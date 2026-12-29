---
baslik: Cessâs, el-Fusûl fi’l-usûl: haber bahsi tercümesi ve baskısı
durum: aktif
baslangic: 2026-12-18
guncelleme: 2026-12-29
etiketler: kitap,tercume,usul,kisisel
---

# Cessâs, el-Fusûl fi’l-usûl: haber bahsi tercümesi ve baskısı

## Amaç
Ebû Bekir er-Râzî el-Cessâs'ın (ö. 370/981) *el-Fusûl fi'l-usûl* adlı eserinin yalnız **haber/rivayet (hadis usulü) bahsini** Arapçasıyla birlikte Türkçeye tercüme edip, kullanıcının **kendi kullanımı için** (satış değil) **baskıya hazır iki dilli kitap** (sol sayfa Arapça, sağ sayfa Türkçe) olarak teslim etmek.

## Teslim edilecekler
- [ ] Arapça metin: Şâmile neşrinden harfi harfine, bab bab (`kitap/` içindeki kaynak dosyalarda)
- [ ] Türkçe tercüme (ağır metin yöntemi) + `tercume-notlari.md` + tahlil raporu
- [ ] Baskıya hazır PDF (17 × 24 cm, sert kapaklı cilt; kesim paylı, gömülü yazı tipi)
- [ ] Sert kapak ve şömiz (kâğıt ceket) PDF'i, iki sayfa (mukavva, oluk, katlama ve kulak paylı; sırt kalınlığı sayfa sayısından)
- [ ] Son kalite kontrolü (`kitap.py denetle` + `tahlil`; isteğe bağlı `teslim-kontrolu`)

## Bu işe özel kurallar
- **Kapsam yalnız haber bahsi:** 3. cilt s. 31 "Bâbü'l-kelâm fi'l-ahbâr" ile başlar, s. 214'te biter (s. 215 "Ef'âlü'n-Nebî" babı kapsam dışı). Öncesi ve sonrası (nesih, şerâi', ef'âl, icmâ…) çevrilmez.
- `islami-kitap` skill'i, **Klasik eser tercümesi (Şâmile hattı)** + **ağır metin** yöntemi (`references/agir-metin.md`; usûl). Künyede `sozluk: [usul, kelam]` (skill'de hadis sözlüğü yok) + kitaba özel `kitap/cilt1/sozluk.yaml`.
- Arapça metin tek neşirden, harfi harfine; tamamlama yok. **Tek istisna:** Şâmile nüshası basılı neşirden ayrılıyorsa basılı neşre göre düzeltilir (`kitap.md` ve `arapca-metin.md` birlikte; anlamı etkileyen düzeltme dipnotta). Baskıda da şüpheli olan okuma metinde aynen kalır, dipnotla gösterilir. Neşrin sayfası her birimin kaynağında.
- **İki cilt:** 1. cilt III, 31–109 (haberin kısımları, mütevâtir, haber-i vâhidin mûcebi ve kabulü); 2. cilt III, 113–211 (haber-i vâhidin kabul şartları, mürsel, ziyadeler, rivayet yolları, râvinin muhalefeti). Şâmile'de III, 110–112 ve 212–214 numaralı sayfa yok; metin kesintisiz.
- **İzah katmanı var:** her iki dilli bölümün ardına `::: izah` (Ne yapıyor? / Akış / Kilit kavramlar / Neden önemli?); görüşler sahibine nispet, kaynaksız okuma "bize göre".
- **İzahlar geniş ve her konu başlığının sonunda** (kullanıcı, 2026-12-24: "İzah kısmını geniş tut ve konu başlığının sonuna koy devam et"). Her `::: paralel` bloğunun hemen ardına kendi izahı gelir; ölçü `ornek-cikti/mustasfa/` izahları (kaynaklı "Neden önemli?", gerekirse tablo). Atıflar `kaynak-defteri.yaml`'a Şâmile linki ve Arapça alıntıyla girer. Yazılmış bloklara da sonradan eklenir.
- **Önce aç, kendin dene, hata varsa düzelt, sonra getir** (kullanıcı, 2026-12-29). Her parçada `yap kitap.md --bicim pdf --kapak`, sonra `kitap.py dene kitap.md`; yazdığı resimler Read ile açılır, yeni sayfalar dizilmiş hâlinden baştan sona okunur. Hata düzeltilmeden ve yeniden bakılmadan sayfa gösterilmez. Kuralın tamamı: `is-yonetimi` § "Getirmeden önce".
- Boy: **17 × 24 cm**, cilt: **sert kapaklı** (kullanıcı, 2026-12-29; önceki "orta boy, amerikan cilt" geçersiz). Künyede `boyut: ders`, `cilt: sert`, `kenar: "20.4 24 22 20"`; yazı alanı 128 mm. İki cilt de bu ayarla açılır. Sayfa sayısı kendiliğinden 16'nın katına tamamlanır, sona boş sayfa eklenir.
- Biçim: yalnız baskıya hazır PDF + dış kapak (Word/EPUB/sesli/web istenmedi).
- **Kişisel iş, satış yok:** teklif ve teslim tutanağı hazırlanmaz. Kaynak dosyalar (`kitap/*.md`, `tercume-notlari.md`, raporlar) depoda tutulur; derlenen PDF'ler (`kitap/*/cikti/`) ve `.onbellek/` büyük olduğu için depoya girmez, kullanıcıya dosya olarak gönderilir ve Drive'a yüklenir. Arapça metin klasik eser olduğundan kamu malıdır.
- Künyede: "Türkçe tercüme yapay zekâ yardımıyla hazırlanmıştır; yayımlanmadan önce bir uzman tarafından gözden geçirilmelidir." Bitişte uzman kontrolü gerektiği açıkça söylenir.

## Bağlam ve kaynaklar
- Şâmile: *el-Fusûl fi'l-usûl*, kitap no 676 (4 cilt; Kuveyt Evkaf neşri sayfalamasıyla). Haber bahsi: [3/31, sayfa 665](https://shamela.ws/book/676/665) → [3/214, sayfa 811](https://shamela.ws/book/676/811). Sonraki bab: [3/215 Ef'âlü'n-Nebî](https://shamela.ws/book/676/812).
- **Basılı neşrin taraması (2026-12-29'da bulundu):** [İnternet Arşivi, `hanafi_01_20150718_1543`](https://archive.org/details/hanafi_01_20150718_1543), 3. cilt `03.pdf` (thk. Uceyl Câsim en-Neşemî, 2. baskı, 1414/1994; PDF sayfası = basılı sayfa). Şâmile aynı baskıyı kopyalar; baskı harekesizdir, harekeler Şâmile'nindir. Baskının altındaki nüsha farkları ve muhakkik notları Şâmile'de yoktur. Tarama depoya konmaz ve dağıtılmaz, yalnız bağlantısı yazılır.
- Tespit edilen bablardan bazıları: Bâbü'l-kelâm fi'l-ahbâr ve ihtilâfi'n-nâs fî usûli'l-ahbâr (3/31) · Zikru vücûhi'l-ahbâr ve merâtibihâ (İsâ b. Ebân'dan, 3/35) · Mûcebü ahbâri'l-âhâd (3/63) · Kabûlü şerâiti ahbâri'l-âhâd (3/113) · el-Haberü'l-mürsel (3/145) · Ziyâdâtü elfâzi'l-hadîs (3/177) · (rivayet yolları/icâze-kitâbet, 3/193 civarı) · Râvinin/selefin hadise muhalefeti (3/208 civarı). Tam bab listesi metin alınırken çıkarılacak.
- Hacim (yalnız Arapça kelimeler): 1. cilt 18.093, 2. cilt 14.943 kelime. 17 × 24 boyda 1. cilt III, 102'ye kadar 432 sayfa (sondaki boş sayfalar formayı tamamlar); kalan yedi blokla 500 sayfa dolayında bitmesi beklenir. 2. ciltin sayfa sayısı blokların büyüklüğüne bağlıdır (tahmin 400–650).

## Kararlar
| Tarih | Karar | Neden |
|---|---|---|
| 2026-12-18 | Kapsam: 3/31 "Bâbü'l-kelâm fi'l-ahbâr" – 3/214 (Ef'âl babından önce) | Kullanıcı yalnız haber/rivayet kısmını istedi; eserde bu bahis bu sayfalar arasında |
| 2026-12-18 | Orta boy, amerikan cilt; yalnız PDF + kapak | Kullanıcının seçimi (boy ve cilt 2026-12-29'da değişti) |
| 2026-12-18 | İş satış değil, kullanıcının kendisi için; teklif/tutanak yok, kaynaklar depoda | Kullanıcı açıkça belirtti (ilk cevaptaki "müşteriye teslim" ve "vakıf" seçimleri geçersiz) |
| 2026-12-18 | İzah katmanı eklenecek; iki cilt | Kullanıcının seçimi |
| 2026-12-18 | Künye boş: yalnız başlık, yazar, "Deneme Baskısı", yıl, telif ve yapay zekâ notu | Kullanıcının isteği |
| 2026-12-18 | `uzman_onayi: gerekli` (çıktılar TASLAK filigranlı) | Uzman bilgisi yok; güvenli varsayılan. Kullanıcıya soruldu |
| 2026-12-18 | Örnek bölüm onaylandı. Çalışma sırası: önce Arapça metnin tamamı, sonra tercüme, en son izah. TASLAK filigranı kaldırıldı (`uzman_onayi: yok`) | Kullanıcının isteği |
| 2026-12-18 | Tereddüt notları okuyucuya görünen dipnotlara çevrildi | Uzman bakmayacağı için okuyucu şüpheli okumaları görmeli (`denetle` önerisi) |
| 2026-12-18 | Arapça metin Şâmile'den betikle çekilir (`araclar/samile_cek.py`), bloklar `araclar/blok.py` ile kurulur | Harfi harfine aktarım; elle kopyalama hatası olmasın |
| 2026-12-18 | Örnek bölüm kapsamı III, 31–36 (1. bab + 2. babın tevâtür kısmı) | Üslup ve sayfa düzeni onayı için yeterli, iki bab türünü de gösteriyor |
| 2026-12-18 | "عليه السلام" Türkçede {sav}; neşir düzeltilmez, şüpheli yerler tereddüt notuyla | Skill kuralı; "Bu Kitap Hakkında"da açıklandı |
| 2026-12-19 | Yenilenen `klasik-tercume` skill'i uygulandı: köşeli = ekleme, yuvarlak = terim/aslı; hadis kaynağı metin içinde `[Eser, no.]`; kişilere babdaki ilk anışta `(ö. h/m)`; az dipnot (yalnız okuma ve zorunlu bilgi) | Kullanıcı: "Skill yenilendi ona göre devam et". Ayrıntı `kitap/cilt1/tercume-notlari.md` |
| 2026-12-19 | Arapçada tarziye yoksa Türkçeye {ra} eklenmez | Metne sadakat; neşirde III, 79'a kadar sahâbî adlarında tarziye yok |
| 2026-12-24 | İzahlar tercüme bittikten sonra toplu değil, her konu başlığının (iki dilli bloğun) sonunda ve geniş yazılır | Kullanıcı talimatı |
| 2026-12-24 | Sayfa düzeni: sol sayfa Arapça, sağ sayfa Türkçe (künyede `paralel_sira: ar-tr`; `islami-kitap` aracına bu seçenek eklendi, varsayılan değişmedi) | Kullanıcı: "Önce Arapça metin sonra ön çeviri gelsin" (sayfa düzeni olarak teyit etti) |
| 2026-12-24 | Âyet delilin konusuysa meal müellifin okuyuşuna göre kurulur (ör. Tevbe 9/122: "[Peygamber'in yanına] çıkmalı değil miydi?") | Hazır meal, müellifin istidlâlini anlaşılmaz kılıyordu |
| 2026-12-24 | Her okuma düzeltmesi ve muhakkik parantezi dipnotla gösterilir; belirsiz okumada metin korunur | Bağımsız denetim dipnotsuz onarımlar buldu |
| 2026-12-24 | Tercümede النبي → "Peygamber {sav}" (2026-12-26'dan beri izahlarda da "Hz." yok; yalnız "Hz. Muhammed") | Metne sadakat ve birlik |
| 2026-12-24 | Bundan sonra her yeni blok, tercümeden hemen sonra (izahından önce) bağımsız denetime verilir | Hatalar sona birikmesin; kullanıcının "devamlı böyle hatalar mı oluşacak" kaygısı |
| 2026-12-25 | GitHub'daki üçüncü taraf skill'ler kurulmaz; işe yarayan yöntemler kendi cümlelerimizle, kaynağı ve lisansı yazılarak skill'lerimize eklenir | Depo herkese açık (lisans) ve indirilen betikler güvenilmez (güvenlik). 17 depo okundu; tablo: `klasik-tercume/references/turkce-sinamasi.md` |
| 2026-12-25 | Belirsiz zamirin mercii seçilmeden önce müellifin öteki eserlerindeki aynı delile bakılır; öteki ihtimal dipnotta söylenir | Berîre hadisinde zamir önce yanlış açılmıştı (III, 71) |
| 2026-12-25 | Atıf yapılan her eser aynı gün kaynakçaya eklenir; `denetle` eksikleri sayar | Kaynakçada 6 eser vardı, kitapta 48 esere atıf yapılıyordu |
| 2026-12-25 | Kapakta ISBN kutusu yok (`barkod_yeri: hayır`) | Kitap satılmayacak |
| 2026-12-25 | Kavramın kısa tanımı izah maddesinin ilk cümlesinde de yazılır; bir kavram sözlükte tek maddede toplanır | `{lugat:…}` işareti sayfada yalnız kelimeyi gösteriyordu, okuyucu tanımı göremiyordu |
| 2026-12-26 | Şüpheli yerde önce müellifin aynı sözü başka yerde nasıl kurduğuna bakılır; sonraki müelliflerin paraleli yalnız dipnotta ihtimal olarak yazılır | III, 37'deki bozuk taksim cümlesi III, 63 ile çözüldü |
| 2026-12-26 | Az örnekten ya da tek müelliften genelleme yapılmaz; müellifin adı yazılır, kendi yorumumuz "bize göre" ile işaretlenir | Beşinci denetimin en sık bulgusu buydu |
| 2026-12-26 | Beş satıra kadar olan tablo sayfa sonunda bölünmez; sözlük tanımları "-ma/-me" ya da isimle biter | Okunurluk ve biçim birliği; kural `islami-kitap` belgelerinde |
| 2026-12-29 | Şâmile nüshası basılı neşirden ayrılıyorsa basılı neşir esas alınır; hareke için "Neşirde" değil "Şâmile nüshasında" denir | Basılı neşrin taraması bulundu; baskı harekesiz, Şâmile'de birkaç yazım hatası var |
| 2026-12-29 | Boy 17 × 24 cm, sert kapaklı cilt | Kullanıcının isteği ("cilt boy olsun"; sorulunca "Sert kapaklı cilt, 17 × 24"). Kenar ölçüsünü Opus seçti: aracın kendi kenarında satır 81 harfe çıkıyor ve altı izahın son sayfasında 6–8 satır kalıyordu; seçilen kenarda satır 78 harf, izahlar çift sayfada bitiyor |
| 2026-12-29 | İçindekiler'e konu başlıkları (`icindekiler_konular: evet`) ve şömiz (`somiz: evet`) | Kullanıcının onayı ("Olur"). İzah başlıkları İçindekiler'e girmez. Kulak yazılarını Opus yazdı: ön kulak kitabı, arka kulak müellifi tanıtır; kaynakları `tercume-notlari.md`'de. Ayarlar iki cilt için de geçerli |

## İlerleme günlüğü
| Tarih | Ne yapıldı | Model |
|---|---|---|
| 2026-12-18 | İş açıldı; Şâmile'de eser (no 676) bulundu, haber bahsinin sınırları tespit edildi (3/31–3/214); klasör `.gitignore`'u yazıldı | Opus (ana oturum) |
| 2026-12-18 | İş kişisel kullanım olarak yeniden düzenlendi: ticari bölüm ve teklif adımları kaldırıldı, `.gitignore` yalnız derleme çıktılarını dışlayacak şekilde değişti | Opus (ana oturum) |
| 2026-12-18 | `kitap/cilt1` açıldı. Örnek bölüm yazıldı (`kitap.md`): III, 31–36 Arapça (Şâmile 665–668) + tercüme + 2 izah + 5 dipnot + 6 tereddüt. `kaynak-defteri.yaml` (8 kayıt, hepsi Şâmile'de açılıp okundu), `sozluk.yaml`, `tercume-notlari.md`. `denetle`: kesin hata yok. `tahlil`: karşılıksız terim 0. PDF 32 sayfa + kapak derlendi, sayfalar görsel olarak incelendi (âyet kelime aralıkları doğru; sözlükteki ashâbımız yinelemesi giderildi) | Opus (ana oturum) |
| 2026-12-18 | Arapça metnin tamamı çekildi: `kitap/cilt1/arapca-metin.md` (III, 31–109), `kitap/cilt2/arapca-metin.md` (III, 113–211); örnek bölümle karşılaştırıldı, fark yok. Tercüme III, 36–48'e kadar ilerledi (`kitap/cilt1/ceviri/03…08`), kitaba beş paralel blok eklendi; okuma notları dipnotta (15); `blok.py`'ye âyet dönüşümü eklendi; PDF 58 sayfa | Opus (ana oturum) |
| 2026-12-18 | Bağımsız tercüme denetimi: 16 bulgu; 14'ü kabul, 1'i kısmen, 1'i Şâmile'ye dönülerek reddedildi (ayrıntı `kitap/cilt1/tercume-notlari.md`). Düzeltmeler işlendi, PDF ve kapak yeniden derlendi | opus-danisman ajanı (denetim) + Opus (değerlendirme) |
| 2026-12-18 | Tercüme III, 48–59'a ilerledi: `ceviri/09…14` (tevâtürün istidlâlle bilinen kısmı, sayı meselesi, tek kişinin haberi zarûrî bilgi vermez, gönül yatışması, ihtilaflı haberi reddedenler, masumun sözü). Altı paralel blok eklendi, okuma dipnotları 16–26; 2. bab bitti. `sozluk.yaml`'a yeni terim ve tercihler işlendi; yazım birliği (âdil, ilzâm, selâm) düzeltildi. `denetle`: kesin hata yok; `tahlil`: kalan ✗'ler bilinen yanlış alarm. PDF 112 sayfa + kapak, son sayfalar görsel olarak incelendi | Opus (ana oturum) |
| 2026-12-19 | 3. bab tamamlandı (III, 63–71: `ceviri/15…17`, okuma 27–30); 4. bab başladı (III, 75–92: `ceviri/18…27`, okuma 31–44; âyet, sünnet, icmâ ve nazar delilleri, reddedenlerin delilleri ve ilk cevaplar). Skill güncellemesi bütün bloklara işlendi (parantez dönüşümü, yazım birliği, "Bu Kitap Hakkında"ya işaret sistemi). Hadis tahrîci (iki tablo, 25 hadis) ve vefat tarihleri (30'u aşkın kişi) Şâmile'den çıkarıldı, kontrol edilip metne işlendi. `denetle`: kesin hata yok; `tahlil`: kalan ✗'ler yanlış alarm | Opus (ana oturum); tahrîc tablosu: sonnet-yardimci |
| 2026-12-24 | Tercüme III, 92–100'e ilerledi: `ceviri/28…33` (Hz. Peygamber'in haberi ile âhâd farkı; tâife, edâ emri ve âmiller itirazları; kıble haberi ve küçük yaştaki sahâbînin rivayeti; sahâbe haberlerine diğer itirazlar), okuma dipnotları 45–51. Hadis tahrîci ve 7 kişinin vefat tarihi Şâmile'den (Sahîhayn, Ahmed, Takrîb) doğrulandı. Kullanıcı talimatıyla izah yöntemi değişti: her bloğun ardına geniş izah. İlk iki geniş izah yazıldı (`kitap/cilt1/izah/32…`, `33…`; Hatîb *el-Kifâye*, *el-Fakîh ve'l-mütefakkıh*, Zerkeşî *el-Bahru'l-muhît*'ten 7 yeni defter kaydı). `denetle`: kesin hata yok; `tahlil`: izahta müellife nispet temiz. PDF 232 sayfa + kapak, izah sayfaları görsel olarak incelendi | Opus (ana oturum); sonnet-yardimci haftalık sınırda olduğu için kullanılamadı |
| 2026-12-24 | Bloklar 3–14 için geniş izahlar yazıldı ve kitaba eklendi (`kitap/cilt1/izah/03…14-*.md`); her biri Şâmile'den doğrulanan kaynaklarla (Serahsî, Pezdevî/Buhârî, Gazâlî, Bâkıllânî, Debûsî, Semerkandî, Fenârî, Sem'ânî, Rehûnî, İsnevî, İbnü's-Sübkî, Âmidî, Adud, Ebû Ya'lâ, Râzî, Cüveynî, Bâbertî, Tûfî, Ebyârî, Kûrânî, Zencânî) ve `kaynak-defteri.yaml` kayıtlarıyla. Yazım birliği (câiz, istidlâl, ilzâm) düzeltildi; blok 14'te kaynaktan gelen paragraf bölünmesi ("حاجة عامة") iki dilde ve kaynak dosyalarda giderildi. denetle 0 uyarı; PDF 286 sayfa, boş sayfa yok; kapak yenilendi. | Opus (ana oturum) |
| 2026-12-24 | Blok 15 izahı. Sayfa düzeni çevrildi (sol Arapça, sağ Türkçe; `islami-kitap`'a `paralel_sira` seçeneği). Taslak iyileştirme 1–2: terim birliği (خبر الواحد → haber-i vâhid, علة → illet; ayrıntı `tercume-notlari.md`) ve yazım birliği (bâtıl, aklî, ilzâm…). Örnek bağımsız denetim (bloklar 3, 10, 16, 21, 27) opus-danisman'a verildi | Opus (ana oturum) + opus-danisman |
| 2026-12-24 | Taslak iyileştirme 3–4 bitti: birinci ciltte yazılmış 32 bloğun tamamı bağımsız denetimden geçti. Kalan 27 bloğun raporlarından 127 değişiklik ve 17 yeni okuma dipnotu (52–68) işlendi; uzun cümleler bölündü (ayrıntı `kitap/cilt1/tercume-notlari.md`). Arka kapak ve ön yazıdaki sayfa düzeni cümlesi düzeltildi. Araçta kapanış tırnağı ve dipnot satır aralığı hataları giderildi. `denetle` 0 uyarı; PDF 292 sayfa + kapak | dört opus-danisman (denetim) + Opus (doğrulama, uygulama) |
| 2026-12-25 | GitHub taraması (17 depo okundu, hiçbiri kurulmadı); `klasik-tercume` ve `islami-kitap`'a Türkçe sınaması, dört geçişli denetim ve kaynak doğrulama kuralları eklendi. Arapça ile Türkçeyi sayarak karşılaştıran denetim yazıldı ve ölçüldü. İki tur bağımsız denetimle birlikte 130 kadar düzeltme; hadis numaraları doğrulandı (dördü bu geçişte yeniden açılmadı), eksik iki numara bulundu. Blok 16'nın izahı yazıldı (23 yeni defter kaydı, toplam 81). Kaynakça 6 eserden 52'ye çıktı; araca kaynakça kontrolü eklendi. `denetle` 0 uyarı; `tahlil` ✗ 0, ? 0; Arapça kaynakla aynı (15.243 kelime, 63 âyet). PDF 300 sayfa + kapak. Ayrıntı: `kitap/cilt1/tercume-notlari.md` son bölüm | opus-danisman (denetim) + Opus (doğrulama, uygulama, izah, araç) |
| 2026-12-25 | Blok 17–30'un geniş izahları yazıldı (`kitap/cilt1/izah/17…30-*.md`), blok 1 ve 2'nin izahları genişletildi; okuma dipnotları 71–87. Kilit kavramların tanımları sayfaya alındı (82 madde). Dördüncü bağımsız denetim izah 17–32'yi okudu: 95 bulgu, 199 düzeltme. Araçta Arapça ibarenin ve tırnakların yönü, dipnotun yazı yönü, tablo bölünmesi düzeltildi; kapakta ISBN kutusu isteğe bağlı oldu | üç opus-danisman (denetim) + Opus (izah, doğrulama, uygulama, araç) |
| 2026-12-26 | Blok 31–32'nin izahları baştan yazıldı. Beşinci bağımsız denetim izah 1–16, 31 ve 32'yi okudu: 151 bulgu, 289 düzeltme; ayrıca kendi okumamızdan 72 ve son bakıştan 10 düzeltme. III, 37'deki eksik ibare III, 63'e göre tamamlandı; okuma dipnotları 88–97. Kaynak defterindeki 381 kaydın alıntıları açılan kaynak sayfalarıyla karşılaştırıldı; bütün hadis numaraları metinleriyle doğrulandı. Kaynakça 85 eser. Sözlük ve dizin sırası (İ/I) düzeltildi. `denetle` 0 uyarı; `tahlil` ✗ 0, ? 0; Arapça kaynakla aynı (15.243 kelime, 63 âyet). PDF 398 sayfa + kapak (sırt 18 mm). Ayrıntı: `kitap/cilt1/tercume-notlari.md` son bölüm | dört opus-danisman (denetim) + Opus (doğrulama, uygulama, araç) |
| 2026-12-29 | Basılı neşrin taraması bulundu. III, 31–100'ün Şâmile metni baskının makine okumasıyla karşılaştırıldı, ayrılan yerlere sayfa görüntüsünden bakıldı; 101–109'da yalnız şüpheli okumalara ve hemzelere bakıldı. 16 yer baskıya göre düzeltildi; anlamı değiştirenler III, 38, 42, 48, 52, 67, 95 ve 100. "Neşirde…" diyen dipnotların alıntıları baskıda arandı; on dipnotta hareke ifadesi düzeltildi. III, 46'daki şüpheli kelime muhakkik notuyla çözüldü ("وَجَرَيَانُ الْعَادَةِ"). Blok 33'ün tercümesi yazıldı (III, 100–101, `ceviri/34-…`, okuma dipnotları 98–99); okuma 100–104 eski bloklara eklendi. Bağımsız denetim: anlamı bozan hata yok, 11 öneri işlendi. Dizgide yan yana iki dipnot işareti artık "5,6" diye ayrılıyor (`islami-kitap`). `denetle` 0 uyarı; Arapça kaynakla fark yok; PDF 402 sayfa. Ayrıntı `kitap/cilt1/tercume-notlari.md` son bölümde | opus-danisman (denetim) + Opus (karşılaştırma, tercüme, doğrulama) |
| 2026-12-29 | Blok 33'ün geniş izahı yazıldı (`izah/34-…`, PDF 392–397, 23 yeni kaynak kaydı). Bağımsız denetim 19 bulgu verdi; hepsi asıl sayfada doğrulanıp işlendi. Kullanıcının kuralı skill'lere eklendi: önce aç, kendin dene, hata varsa düzelt, sonra getir (`is-yonetimi`, `islami-kitap`; yeni komut `kitap.py dene`). Kural ilk kez bu izahta uygulandı: 7. sayfaya taşan beş satır getirilmeden düzeltildi, altı sayfa dizilmiş hâlinden okundu. `sozluk.yaml`'a `izah_bicimleri` eklendi; `tahlil`'in izah nispetindeki yanlış alarmlar 24'ten 10'a indi, kalan 10 satıra bakıldı (hepsi açıklama kelimesi). Skill sınamaları 20/20; `denetle` 0 uyarı; Arapça kaynakla fark yok (15.478 kelime, 64 âyet). PDF 408 sayfa + kapak (sırt 18,5 mm) | opus-danisman (denetim), iki sonnet-yardimci (skill denemesi) + Opus (yazım, doğrulama, araç) |
| 2026-12-29 | Blok 34'ün tercümesi yazıldı (III, 101, `ceviri/35-…`, PDF 398–401, okuma dipnotu 105). Baskının sayfası ve dört muhakkik notu görüntüden okundu; asıl nüshadaki "غير" kelimesinin çıkarıldığı bu notlardan anlaşıldı. Bağımsız denetim ciddi hata bulmadı; 2 orta, 7 küçük bulgu ve dipnot için üç öneri verdi. Dayanakları metinde doğrulandı (III, 70, 153, 173) ve hepsi işlendi. Değişen sayfalar dizilmiş hâlinden okundu. `denetle` 0 uyarı; `tahlil` ✗ 0, ? 0; Arapça kaynakla fark yok (15.704 kelime, 64 âyet). PDF 412 sayfa + kapak (sırt 18,6 mm) | opus-danisman (denetim) + Opus (tercüme, doğrulama) |
| 2026-12-29 | Blok 34'ün geniş izahı yazıldı (`izah/35-…`, PDF 398–403, 21 yeni kaynak kaydı, toplam 425). Bağımsız denetim ciddi hata bulmadı; 13 orta, 6 küçük bulgu verdi. Hepsi asıl sayfalarda doğrulandı, 16. izahta zaten duran bir kayıt dışında hepsi işlendi; mürsel paragrafı bir öncekiyle birleştirildi. Kitap kullanıcının isteğiyle 17 × 24 cm sert kapaklı cilde çevrildi (yazı alanı 122 → 128 mm); bütün izahların son sayfası yeni boyda yeniden sayıldı, kapak yeniden çizildi. `denetle` 0 uyarı; `tahlil` ✗ 0, ? 0; Arapça kaynakla fark yok (15.704 kelime, 64 âyet). PDF 416 sayfa + sert kapak (sırt 25,2 mm) | opus-danisman (denetim) + Opus (yazım, doğrulama, dizgi) |
| 2026-12-29 | İçindekiler'e konu başlıkları eklendi (iki sayfaya çıktı; başlıkların sayfa numaraları betikle karşılaştırıldı). Şömiz hazırlandı (542 × 246 mm, kulaklar 80 mm); denerken araçta iki kusur bulunup düzeltildi: kulak yazıları ve sırt yönü künyeden okunmuyordu, yüz ölçüsü oluğu saymıyordu. `kitap.py dene` artık şömizin varlığını, ölçüsünü ve taşan yazıyı da denetliyor. Skill sınamaları 23/23 | Opus (ana oturum) |
| 2026-12-29 | Blok 35'in tercümesi yazıldı (III, 101–102, `ceviri/36-…`, PDF 404–407, okuma dipnotları 106–107, bir kaynak kaydı, toplam 426). Baskının iki sayfası ve muhakkik notları görüntüden okundu. Bağımsız denetim anlamı bozan hata bulmadı; 2 orta, 4 küçük bulgu verdi, dayanakları asıl sayfalarda doğrulandı ve hepsi işlendi (hilâl cümlesi yeniden kuruldu, iki dipnot tamamlandı). `denetle` 0 uyarı; `tahlil` ✗ 0, ? 0; Arapça kaynakla fark yok (15.935 kelime, 64 âyet). PDF 432 sayfa + sert kapak ve şömiz (sırt 25,9 mm) | opus-danisman (denetim) + Opus (tercüme, doğrulama) |

## Sıradaki adımlar
İş parça parça yürür: Her turda bir parça yapılır, gösterilir ve durulur; kullanıcı "devam" deyince sıradakine geçilir. Bir bloğun tercümesi bir parça, izahı ayrı bir parçadır.

- Tercüme parçası: tercüme → `tahlil` → bağımsız denetim (opus-danisman) → düzeltme → kitaba ekleme → dizgi → `dene` → sayfaları açıp okuma → gösterme.
- İzah parçası: kaynakları açıp okuma → izah → defter kayıtları → `denetle` → bağımsız denetim → düzeltme → dizgi → `dene` → sayfaları açıp okuma → gösterme.

- **Her yeni blokta önce basılı neşrin sayfası ve altındaki muhakkik notları görüntüden okunur** (tarama bağlantısı "Bağlam ve kaynaklar"da).

1. **Sıradaki parça: blok 35'in geniş izahı** (III, 101–102, `izah/36-…`): Peygamber {sav} Zülyedeyn'in sözüyle neden yetinmedi; topluluğun bilmesi gereken haberi tek kişinin vermesi; cuma ve hilâl örnekleri. Kaynakların yerleri `tercume-notlari.md` son tabloda; izah 21 ve 22'de işlenenler tekrarlanmaz.
2. **1. ciltte kalan metin: III, 102–109.** Sıradaki tercüme dosyası `ceviri/37-…`, sıradaki okuma dipnotu `okuma108`. Bir blok aslın aşağı yukarı bir sayfasıdır; 38 ve 40 uzun gelirse ikiye bölünür.

| Blok | Yer | Konu | Kelime | Şüpheli okuma (→ düşünülen); **B:** basılı neşirde |
|---|---|---|---|---|
| **33** | III, 100–101 | Hucurât 49/6 ve Velîd b. Ukbe ile delil; cevap; "belki şimdi fâsık olmuştur" itirazı | 248 | **Tercümesi ve izahı bitti.** "أَنَّهُمَا" baskıya göre "أَنَّهُمْ" yapıldı; öteki okumalar okuma 98–99'da ve notlarda |
| **34** | III, 101 | Haberi şahitliğe kıyas; cevap: Şahitlik haberin aslı değildir | 228 | **Tercümesi ve izahı bitti.** "أَنَّ الشَّهَادَاتِ كَذَلِكَ حُكْمُهَا" "çünkü" diye okundu; asıl nüshadaki "غير" okuma 105'te |
| **35** | III, 101–102 | Zülyedeyn kıssası; âhâd haberin kabul şartları; cuma ve hilâl örnekleri | 242 | **Tercümesi bitti, izahı sırada.** "حَتَّى" / "عَسَى" okuma 106'da, "أَنْ لَا يَحْضُرَ" okuma 107'de |
| 36 | III, 102–103 | Ahidnâme ve iktâlarda iki şahit; Peygamber'in hüküm mektupları | 189 | "مِنْ اثْنَيْنِ" önünde "أَكْثَرَ" düşmüş olabilir. **B:** aynı |
| 37 | III, 103–105 | Halifelerin uygulamalarıyla delil: nine, izin isteme, cenin, Fâtıma bt. Kays, Hakem, Berva', kunut sureleri, Hişâm b. Hakîm | 272 | "فِي الْحَبْسِ" (→ الْجَنِينِ); "الْعِلَّةُ مُوجِبَةٌ" (→ مَوْجُودَةٌ). **B:** ikisi de aynı |
| 38 | III, 105–106 | Toplu cevap: Bu haberleri âhâd olduğu için değil, illetleri sebebiyle reddettiler | 346 | "كَأَنْ يَكُونَ" Şâmile'nin hatasıydı, metinde baskıya göre "كَانَ يَكُونُ" yapıldı; III, 106 başında yinelenen cümle |
| 39 | III, 106–107 | Ebû Bekir ve Muğîre'nin nine haberi (Îsâ b. Ebân'ın açıklaması); Bilâl'in haberiyle hükmün bozulması | 216 | "وَإِلَّا قَدْ ضَعُفَ" (**B:** aynı); "إنْ تَأْتِنِي" metinde baskıya göre "أَنْ تَأْتِنِي" yapıldı (→ ائْتِنِي de okunabilir) |
| 40 | III, 107 | Ömer'in izin isteme haberini reddi (umûm-ı belvâ); cenin haberi ve Hamel b. Mâlik | 294 | "رِوَايَةِ الْهِلَالِ" (→ رُؤْيَةِ); "فِي الْجَدِّ" ve "فِي الْخَبَرِ" (→ الْجَنِينِ). **B:** ilk ikisi aynı, üçüncüye bakılacak |
| 41 | III, 108 | Fâtıma bt. Kays haberi ve Kitap'a aykırılık [Talâk 65/6] | 209 | "بَعَثَ النَّبِيُّ … يَقُولُ" (→ سَمِعْتُ); "مَنْصُوصٌ عَلَيْنَا". **B:** ikisi de aynı |
| 42 | III, 108–109 | Hakem b. Ebi'l-Âs, Berva' bt. Vâşık, kıraatler; 1. cildin sonu | 191 | "الْحَكَمِ بْنِ الْعَاصِ" (III, 108) / "أَبِي الْعَاصِ" (III, 103). **B:** aynı |

3. **Yöntem (her izah):** `izah/NN-ad.md` (Ne yapıyor? / Akış / Kilit kavramlar / gerekirse tablo / Neden önemli? / "Sıradaki kısım" notu) → kitap.md'de bloğun hemen ardına → her atıf `kaynak-defteri.yaml`'a Şâmile linki ve Arapça alıntıyla → yeni eser aynı gün `# Kaynakça`'ya → `denetle` + `tahlil` → `yap --bicim pdf --kapak` → `dene`; "N. sayfası boş kaldı" ya da "birkaç satırda kalan sayfa" çıkarsa izah kaynaklı içerikle uzatılır ya da kısaltılır (izah çift sayfa tutmalı).
4. **Muhakkik notları (ayrı parça):** III, 31–100'ün sayfa altındaki nüsha notlarını okuyup okuma dipnotlarıyla karşılaştırmak. İlk örnek III, 46'daki şüpheli kelimeyi çözdü. Şimdi ya da cilt sonunda yapılabilir.
5. 1. cilt bitince: PDF ve kapak yeniden, sayfa sayısı ve sırt kesinleşir; `klasik-tercume` § 7 kontrol listesi.
6. Sonra 2. cilt (`kitap.py yeni kitap/cilt2`, III, 113–211), aynı yöntemle.
7. Bitişte uzman kontrolü önerilir. Baskıyla karşılaştırma makine okumasına dayanır; makinenin Şâmile ile aynı yanlışı okuduğu bir harf gözden kaçmış olabilir.
8. İsteğe bağlı: az dolu izah sonlarını (6 ve 29; yedişer satır) kaynaklı içerikle doldurmak.

**Gelinen yer:** Tercüme III, 102'nin ortası (4. bab, blok 35). 35 bloğun hepsi bağımsız denetimden geçti; ilk 34'ünün geniş izahı var. PDF 432 sayfa (2026-12-29, 17 × 24 cm). `dene`nin bıraktığı uyarılar bilinçlidir: iki izahın son sayfası yedişer satır (PDF 81, 351); beş satırdan uzun dört tablo iki sayfaya bölünüyor (PDF 174–175, 187–188, 199–200, 275–276), başlık satırı ikinci sayfada tekrar ediyor.

## Açık sorular
- Bitiş için hedef tarih var mı?
- Kullanıcının bilgisayarındaki `yetenekler` klasörü taranacaktı; bu oturumdan o klasöre erişilemiyor. Klasörün zip'i gelirse ya da bağlantı açılırsa taranacak.
- Baskıda da şüpheli olan okumalar (dipnotlarda gösterildi) ancak yazma nüshaya bakılarak kesinleşir.
- Bişr el-Merîsî'nin vefat yılı kaynaklarda farklı (218, 219, 228); metinde 218/833 yazılı. Dahhâk b. Süfyân ile Hamel b. Mâlik'in vefat yılı bulunamadı.
- Matbaa 32'lik forma isterse künyeye `forma: 32` yazılır. Mücellit başka ölçü verirse sırt, oluk, katlama payı ve mukavva `sirt_ek`, `oluk`, `katlama_payi`, `mukavva` ile eşitlenir.
- Kapağın ve şömizin ölçüsü yaygın formülle hesaplandı, dış kaynakla teyit edilemedi; baskıdan önce mücellidin şablonuyla karşılaştırılır.

## Elle kontroller
<!-- teslim-kontrolu raporundaki ELLE satırları buraya eklenir; yalnız gerçekten yapılan kontrol [x] olur. -->
