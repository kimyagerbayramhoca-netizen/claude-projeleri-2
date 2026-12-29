---
baslik: Akaid derlemesi: selef, Mâtürîdî, Eş'arî ve mukayese
durum: aktif
baslangic: 2026-12-25
guncelleme: 2026-12-29
etiketler: kitap,akaid,tercume,belge
---

# Akaid derlemesi: selef, Mâtürîdî, Eş'arî ve mukayese

## Amaç
Akaid konularını klasik kaynaklardan Arapça metin ve tercümeyle derleyen bir kitap. **Taslak bitti (v5). Numune konu (iman) baştan sona yazıldı. Kullanıcı kitabın profesyonel olmasını istedi; numune önce yayınevi ölçüsüne getiriliyor, sonra kitap parça parça yürür.**

## Teslim edilecekler
- [x] Şâmile'deki klasik akaid eserleri listesi (PDF, 252 kitap / 226 eser)
- [x] Kitap taslağı (PDF, v5, 6 sayfa; sonunda iman konusunun iskeleti)
- [ ] Mezhepler tarihi kısmı, akıl haritalarıyla
- [x] Numune konu: iman (13 parça ve Mu'tezile haritası; hoca okuması bekliyor)
- [ ] On dört konu, genel mukayese tablosu, imamlar ve eserleri, lügatçe, dizin

## Ticari bilgiler
Satılıp satılmayacağı belli değil. Satılacaksa önce teklif hazırlanır.

| Belge | No | Tarih | Durum |
|---|---|---|---|

## Bu işe özel kurallar
- **Parça parça çalışılır:** her turda en çok bir sayfa (ağır metinde bir paragraf) yazılır, gösterilir, "devam" beklenir.
- Her konunun sırası: Mesele nedir? → deliller (âyet ve hadis kutusu) → karşı görüşler → selef → Mâtürîdî → Eş'arî → mukayese → Claude'un yorumu → özet. Tekrar soruları konmaz. Selef ilk üç asırdır.
- On dört konudan önce Ehl-i sünnet'in birleştiği esaslar gelir (2–3 sayfa; Bağdâdî, *el-Fark*, 309 ve devamı, 6520/307; fer'î ihtilaf sapıklık ve fâsıklık gerektirmez: 310, 6520/308).
- Arapça metin harekeli basılır; kaynakta yoksa harekeyi Claude koyar ve bu kitabın başında yazılır.
- Selef kısmı dört mezhep imamıyla başlar (Ebû Hanîfe, Mâlik, Şâfiî, Ahmed; vefat sırasıyla). Nakil bulunmayan konuda "nakil bulamadık" denir, sonraki mezhep görüşü imama mal edilmez. Naklin durumu ve imamlar arasındaki fark yazılır.
- Arapça metin konur, tercümeyi Claude yapar (`klasik-tercume`, `islami-kitap`). Yayımlanmış Türkçe tercümelerden ve muhakkik notlarından metin alınmaz.
- "Claude'un yorumu" ayrı kutuda ve imzalıdır; nakiller kaynaklı, fetva ve tekfir yok. Kitabın başında Claude'un yapay zekâ olduğu yazılır. Mukayese tarafsızdır, tercih yalnız yorumda bulunur.
- Akıl haritaları Görsel Stüdyo ile, siyah-beyaz baskıya göre çizilir.
- Kitap dosyaları depoya konmaz, kullanıcıya doğrudan gönderilir.
- Bu işin kendi PR'ları (yalnız iş dosyası güncellemesi) çakışma ve hata yoksa sorulmadan birleştirilir.
- **Bir imamın kitabı elimizdeyse görüşü oradan alınır;** başkasının nakli ikinci sırada kalır. İkisi çatışırsa ikisi de yazılır (örnek: istisnâda Sübkî ile Mâtürîdî).
- Tabloda Arapça satırlar üst üste biniyor; Arapça ibare tabloya değil, listeye satır içi konur.
- Kısa söz kutuları sayfa sonunda bölünebilir (`ek.css`, `dizgi.py`; Drive'daki iş klasöründe). Üretim: `python3 dizgi.py <islami-kitap>/scripts/kitap.py yap kitap.md --bicim pdf`.
- Bir söz nakille geliyorsa nakleden metinde de söylenir (örnek: Teftâzânî'nin sözü, Remlî'nin naklinden).
- Olmayan ihtilaf varmış gibi gösterilmez (bkz. Sübkî satırı).
- Özet cümlesinde ve tabloda kaynağın kaydı düşürülmez (şart, "umarım", "belki", "yakîn ve tasdik"). İmanın denetiminde en çok çıkan hata buydu.
- Her konu bitince metni yazmamış bir denetçi kaynaklarla karşılaştırır; bulgular kaynak sayfasından doğrulanıp işlenir, konu ondan sonra gönderilir.
- Bir müellifin görüşü yazılmadan önce Şâmile'de olmayan ana kitabı da aranır (örnek: *el-Lüma'*).
- Arapçadaki tazim sözü Türkçede düşmez: `تعالى` "Allah Teâlâ", `سبحانه` "Allah Sübhânehû", `عز وجل` `{cc}`.
- Lügat tanımı bir isimle ya da "-ma/-me" ile biter, içine iki nokta konmaz.
- Her konu yazılınca `tahlil` çalıştırılır; ✗ düzeltilir, her "?" Arapçasıyla okunur, doğru olan kitabın `sozluk.yaml` dosyasındaki `karsilastirma_tamam` listesine yazılır.

**Yayın standardı** (kullanıcı: "Bu profesyonel bir kitap olacak"):
- Dil ilmî, cümle sade. Terim ilk geçtiği yerde açıklanır, lügatçeye girer.
- Her söz müellifin kendi kitabından ve basılı nüshanın sayfasıyla verilir. Şâmile'de yoksa archive.org'daki tarama gözle okunur; OCR metni kaynak sayılmaz.
- Eser adları transkripsiyonla yazılır (*el-Îmân*, *Kitâbü't-Tevhîd*), metindeki yaygın kelimeler Türkçe yazımıyla (iman, tevhid, akaid).
- "Claude'un yorumu" kalır, gerekçesiyle tercih eder, nakilden ayrı durur.
- Uzman onayı olmadan TASLAK işareti kaldırılmaz, kitap basılmaz.
- Boy 16 × 24 cm (`boyut: orta`), kenarlar üst 20,5, alt 25, iç 22, dış 16 mm. Yazı alanı 122 × 194,5 mm: sayfada 35 satır, satırda yaklaşık 65 harf. Kitap 400 sayfayı geçerse iç kenar dıştan alınarak açılır; yazı alanının eni değişmez, satırlar kaymaz.
- Yazı tipi: Türkçe "Kitap Serif" (Source Serif 4'e ḳ harfi eklenmiş hâli), 10,5 punto, satır aralığı 1,5; Arapça "Scheherazade New"; âyetler KFGQPC Hafs. İkisi de açık lisanslı (OFL). Dosyalar Drive'daki iş klasöründe `yazitipi.zip`; yeni makinede önce `python3 kur.py` çalıştırılır.
- Skill sürümü: kitap, depodaki `islami-kitap` ve `klasik-tercume` skill'leriyle dizilir (29 Aralık 2026'dan beri ana dalda; dipnot işareti, Arapçanın son satırı ve Arapça yazı tipi seçimi artık skill'in içinde).
- Yazı tipleri künyede seçilir: `yazi_tipi: "Kitap Serif"`, `arapca_yazi_tipi: "Scheherazade New"`. `ek.css` yalnız bu kitaba özel ayarları taşır: bölünebilen söz kutuları, Arapçanın tam satır genişliği, bölünmeyen tablolar, âyet boyu. `dizgi.py` bu dosyayı skill'e ekler; dizgi hep onunla yapılır.

## Bağlam ve kaynaklar
Numaralar Şâmile kitap/sayfa kimliğidir (`https://shamela.ws/book/K/S`).

- **Fihrist:** 1 akıl ve nakil · 2 Allah'ı bilmenin vücûbu · 3 tevhid ve zâtî sıfatlar · 4 fiilî sıfatlar ve tekvîn · 5 haberî sıfatlar · 6 kelâmullah · 7 rü'yetullah · 8 kader, irade, kesb · 9 hüsün ve kubuh · 10 iman · 11 büyük günah ve tekfir · 12 peygamberlik, mûcize, kerâmet · 13 âhiret · 14 sahâbe ve imâmet
- **Selef:** *el-Fıkhü'l-ebsat* 6387, *el-Fıkhü'l-ekber* 6388, Ahmed b. Hanbel 6418, Müzenî 6484, Tahâvî 574, Ebû Ubeyd 11316, İbn Ebî Şeybe 7767, Harb el-Kirmânî 121
- **Dört imam, kaynaklar:** F *el-Fıkhü'l-ekber* 6388 · İ İbn Abdülber, *el-İntikâ* 6733 · K Abdülazîz el-Buhârî, *Keşfü'l-esrâr*, IV, 234 (9062/1354) · T Kādî İyâz, *Tertîbü'l-medârik*, II (31215, sayfa kimliği = basılı + 222) · B Beyhakī, *Menâkıbü'ş-Şâfiî*, I (22797, kimlik = basılı + 42) · Z Zehebî, *el-Arş*, II, 293 (7350/645) · U Ahmed, *Usûlü's-sünne* 6418 · A Temîmîlerin Ahmed akîdesi (1049; 265–290 Rizkullah, 293–308 Ebü'l-Fazl; Ahmed'in kendi metni değil, "şöyle derdi" diye aktarım). Ayrıca Lâlekâî 9200 (Mâlik 1913, 943; Ahmed 1970), İbn Ebî Hâtim 1485

| Konu | Ebû Hanîfe | Mâlik | Şâfiî | Ahmed |
|---|---|---|---|---|
| 1 | İ 163–164 (dolaylı) | İ 34, T 39 | İ 80 | U 14–17 |
| 2 | K 234 | – | – | A 281 |
| 3 | F 16–18 | – | B 399–401, 403–406, Z 293 | A 270, 293, 295 |
| 4 | F 16–18 | – | – | A 269–270 |
| 5 | F 27 | T 39, 44 | Z 293 | A 265, 294, 296 |
| 6 | F 20–26 | İ 35, T 43–44 | İ 79, 82, B 407–411 | U 22 |
| 7 | F 53 | İ 36, T 42 | İ 79, 81–82, B 419–421 | U 19–23 |
| 8 | F 29–35, İ 163–165 | İ 34 | İ 80–81, B 412–418 | U 17–20, A 268–269, 300 |
| 9 | – | – | – | A 268, 300 |
| 10 | F 55, İ 165 | İ 33–36, T 42–43 | İ 81, B 387–397 | U 34, A 301–302 |
| 11 | F 43–49, İ 163 | T 49 | B 427–429 | U 35, 50–52, 60, A 266–267, 303 |
| 12 | F 37–39, 51 | – | B 422–426 | A 278, 302, 304, 306 |
| 13 | F 61–65 | – | B 416, 423 | U 25–32, 59, A 270–271, 303–304 |
| 14 | F 41–43, İ 163 | İ 35–36, T 45–46 | İ 82–83, B 432–434 | U 36–46, 54, A 272–274, 304 |

- Boş kutular (–) yazarken bir kez daha aranır, çıkmazsa "nakil bulamadık" denir.
- **Konu 2, Ebû Hanîfe'nin sözü** Hâkim eş-Şehîd'in *el-Müntekā*'sından, Ebû Yûsuf rivayetidir. Buhâra âlimleri "peygamber gönderildikten sonra" diye anlar (*Teysîrü't-Tahrîr*, II, 152, 6327/537). Ayrıca Zerkeşî, *el-Bahr*, I, 186 (21593/184).
- **İmanda imamlar arası fark:** F 55 (6388/27): ikrar ve tasdik; inanılacak şeyler bakımından artmaz ve eksilmez, yakîn ve tasdik bakımından artar ve eksilir (cümle eksiltilmeden aktarılır). Öbür üçü: söz ve amel, artar ve eksilir. Mâlik'ten iki rivayet daha: eksilmesinde durur (İ 33, T 43); "Biz müminiz deyip susun" (T 42). Beyhakī, Şâfiî'nin sözünü imanın kemâline hamleder (B 394).
- **Numune konu, iman (kitap/sayfa kimliği → basılı):**
  - Karşı görüşler: Eş'arî, *Makâlât* 37614: Hâricîler 86, Cehm 132 ve 279, Kerrâmiyye 141, Mu'tezile 266
  - Şâfiî: B 388 (22797/430), 393 (/435), Beyhakī'nin "kemâl" açıklaması 394 (/436)
  - Selef: Ebû Ubeyd 11316/36 → 38 (Evzâî, istisnâ), /43 → 45; Tahâvî 574/139–140 → 153–154
  - Mâtürîdî, *Kitâbü't-Tevhîd* 6365: 371–373 → 373–375 (kalp), 378 → 380 (tasdik, marifet değil), 383 (imanın yaratılması), 386–388 → 388–390 (istisnâyı terk), 391 → 393 (İslâm ve iman). Gaznevî 6371/172–178 → 250–258
  - Eş'arî: *el-İbâne* 8178/21 → 27; *Risâle* 11214/148 → 155; Bâkıllânî, *Temhîd* 6389/367 → 389; Şehristânî'nin nakli *el-Milel* I, 101 (11812/115)
  - **Çatışma 1:** Sübkî (III, 384, 6739/1058) Mâtürîdî'yi istisnâda Eş'arîlerle sayar; Mâtürîdî kendi metninde istisnâyı terk etmeyi asıl sayar (388). **Çatışma 2:** Eş'arî *el-İbâne* ve *Risâle*'de "söz ve amel" der, *el-Lüma'*da (s. 123) "Allah'ı tasdik" der; Şehristânî'nin nakli ikincisine uyar. Hangisinin sonra geldiği bilinmiyor
  - İstisnâ: Cüveynî, *el-İrşâd*, 400; Teftâzânî, *Şerhu'l-Akāid*, 102–103 ve *Şerhu'l-Makāsıd*, V, 214–216 (Şâfiî ve İbn Mes'ûd nakli 215); Kefevî'nin itirazı, *el-Külliyyât*, 216 (7037/202)
  - Deliller: Hucurât 49/14, Nahl 16/106 (Mâtürîdî 373, 375), Tevbe 9/124 (B 393), Bakara 2/143 (T 43); Cibrîl hadisi (*Risâle* 154–155), "yetmiş küsur şube" hadisi (A 301). Hadislerin kaynağı 2. parçada yazılacak
- **Şâmile'de olmayan dört eser, archive.org taraması** (`https://archive.org/details/…`): Eş'arî, *el-Lüma'* `ar116relig07` (1955 neşri; PDF sayfası = basılı + 1) · Cüveynî, *el-İrşâd* `al-irshad_ila_qawati_al-adilla` (Hâncî 1950, `AIIQAFUI_01.pdf`; PDF = basılı) · Teftâzânî, *Şerhu'l-Akāid* `sharh_nassafia` (PDF = basılı + 1) · Teftâzânî, *Şerhu'l-Makāsıd* `24092023190512` (beş cilt, "Taftazani (5)": PDF = basılı − 2). Öbür konularda da kullanılır.
- **Konu 12'nin karşı görüşleri:** Berâhime peygamberliği inkâr eder (*el-Milel*, III, 95–96, 11812/590–591; *el-Fasl*, I, 63, 6521/55; *Temhîd*, 126, 6389/104). Mu'tezile velînin kerâmetini inkâr eder (*el-Fark*, 334–335, 6520/332–333). Nazzâm, Kur'ân'ın nazmındaki i'câzı inkâr eder (*el-Fark*, 114, 6520/113).
- **Mâtürîdî:** *Kitâbü't-Tevhîd* 6365, *Te'vîlât* 95590, Gaznevî 6371, Ömer en-Nesefî *et-Teysîr* 2063
- **Eş'arî:** *el-İbâne* 8178, *Risâle ilâ ehli's-sagr* 11214, Bâkıllânî 6389, Cüveynî 6398, Gazzâlî 9217 ve 6397, Râzî 6372, Halîmî 18567
- **Fırkalar:** Şehristânî, *el-Milel* 11812: Mu'tezile 45–52, Cebriyye ve Cehmiyye 96–100, Sıfâtiyye ve selef 106–108, Müşebbihe ve Kerrâmiyye 120–129, Hâricîler 130–133, Mürcie 162–172 (Ebû Hanîfe bahsi 166), Şîa 173–176, tarih 27–31. Bu neşirde dizgi hataları var; alıntılanacak cümle sınanır. Eş'arî, *Makâlât* 37614: on sınıf 5, Hâricîler 86, Mürcie 132, Mu'tezile 155 ve beş esas 278, Cehm 279, ehl-i hadis 290–298. Bağdâdî 6520, İbn Hazm 6521
- **Orta yol haritası:** Tahâvî 574/154–155
- **Tarihler (Zehebî, *Siyer* 10906):** Ma'bed el-Cühenî 80'de asıldı, Halîfe'ye göre 90'dan önce öldü (3340); Vâsıl 80–131 (4236–4237, vefat "kîle" ile); Cehm (4276–4277); Mihne 218 (6532); Mütevekkil mihneyi kaldırdı (7520), 234 (7523); Eş'arî ö. 324 (9357). Mâtürîdî ö. 333: 1130/610. Sıffîn 37 (Fesevî, *el-Ma'rife ve't-târîh*, III, 313, 12403/1864). Cehm'in ölümü 128/745-46; *el-Milel*'de (I, 86) yalnız "Emevîlerin sonunda Merv'de öldürüldü" geçer.
- **Mâtürîdî–Eş'arî farkları:** Sübkî, *Tabakāt* 6739/1052–1061 (III, 378–387), on üç mesele. Lafzî yedi: istisnâ (10), saadet ve şekavet (8), kâfire nimet (8), vefattan sonra risâlet (12, Eş'arî'ye iftira der), irade ve rızâ (8), mukallidin imanı (2), kesb (8). Mânevî altı: itaat edene azap (9), marifetullahın vücûbu (2), fiilî sıfatların kıdemi (4), mushafta yazılan (6), güç yetirilemeyenin teklifi (9), peygamberden küçük günah (12). Parantezdeki sayı konu numarasıdır.
- **73 fırka hadisi:** Ebû Dâvûd 4596 (1726/6314), Tirmizî 2640 "hasen sahîh" (7895/4607), 2641 "müfesser, garîb" (7895/4608)

## Kararlar
| Tarih | Karar | Neden |
|---|---|---|
| 2026-12-25 | Derleme; sıra her konunun içinde selef, Mâtürîdî, Eş'arî, mukayese | Kullanıcının isteği |
| 2026-12-25 | Arapça metin ve kendi tercümemiz | Kullanıcının isteği |
| 2026-12-25 | Konu sonunda "Claude'un yorumu" | Kullanıcının isteği |
| 2026-12-25 | Mezhepler akıl haritalarıyla tanıtılır | Kullanıcının isteği: okuyucuya kolaylık |
| 2026-12-25 | Mezhepler tarihi kitabın başında ayrı kısım | Kullanıcının verdiği iki seçenekten Claude seçti; itiraz gelmedi |
| 2026-12-25 | Dört mezhep imamının görüşleri eklenir; yeri her konunun selef kısmının başı, sonda toplu tablo | Eklenmesi kullanıcının isteği; yeri Claude'un önerisi, kullanıcı "olur" dedi |
| 2026-12-25 | On dört konuluk fihrist; talebe için | Taslakta varsayılan olarak yazıldı, kullanıcı "olur" dedi |
| 2026-12-25 | Deliller kutusu, birleşilen esaslar, konu sonu özeti, harekeli metin, önce küçük numune, uzman okuması | Claude önerdi, kullanıcı "evet" dedi |
| 2026-12-25 | Bu iş ve sonraki işler parça parça, gerekirse sayfa ya da paragraf paragraf yapılır | Kullanıcının isteği; `CLAUDE.md`'ye de yazıldı |
| 2026-12-25 | Önce taslak, yazım onaydan sonra | Kullanıcının isteği |
| 2026-12-26 | Konu sonundaki tekrar soruları kaldırıldı, öbür konulara da konmaz | Kullanıcı: "soruları kaldır" |
| 2026-12-26 | Kitap yayınevi ölçüsünde hazırlanır; dil, uzunluk ve yorum kararları buna göre verilir | Kullanıcı: "Bu profesyonel bir kitap olacak ona göre haraket et" |
| 2026-12-26 | Bu işin PR'ları sorulmadan birleştirilir | Kullanıcı: "Birleştir ve daha sorma sen yap" |
| 2026-12-26 | İman konusu durmadan tamamlanıp topluca gösterilir | Kullanıcı: "Herşeyi görmek istiyorum ona göre değerlendirelim" |
| 2026-12-29 | Türkçe yazı Source Serif 4, Arapça yazı Scheherazade New | Kullanıcı dört örnekten seçti: "Arapça için 2 Latince yazı olarak 4 kullan" |
| 2026-12-29 | Kitap, `islami-kitap` skill'inin yeni sürümüyle yürür | Kullanıcı: "yeni kitap skill ile birleşebiliyormusun" |
| 2026-12-29 | Skill'in yeni sürümü ve bu kitabın üç dizgi düzeltmesi ana dala alınır | Kullanıcı: "olur"; yeni oturumlar eski sürümü kullanıyordu |
| 2026-12-29 | Dipnot sırası ve okunuş kutusu düzeltmesi ana dala alınır (PR #16) | Kullanıcı: "birleştir" |
| 2026-12-29 | Kitabın boyu 16 × 24 cm, yazı 10,5 punto | Claude ölçerek seçti, kullanıcıya eski boyla yan yana gösterildi: iman 36 yerine 30 sayfa, bölünen kutu 7 yerine 2, sonraki sayfaya kayan dipnot 9 yerine 2. Bedeli yaklaşık %13 daha çok kâğıt |
| 2026-12-26 | "Şube" hadisi Ebû Dâvûd nr. 4676 lafzıyla | Şâmile'deki Müslim metninde ibare düşük görünüyor |
| 2026-12-25 | Tahâvî (ö. 321) selef kısmında, Ebû Hanîfe ve iki talebesinden nakleden olarak | Metninin girişi böyle diyor |

## İlerleme günlüğü
| Tarih | Ne yapıldı | Model |
|---|---|---|
| 2026-12-25 | Şâmile sayımı ve klasik akaid eserleri listesi hazırlandı | ana oturum |
| 2026-12-25 | Mezhepler tarihi kaynakları toplandı, dört sayfalık taslak hazırlanıp gönderildi | ana oturum |
| 2026-12-25 | Dört mezhep imamı taslağa eklendi, hangi konuda sözleri olduğu tarandı (v2) | ana oturum |
| 2026-12-25 | Dört imam tablosu tamamlandı, konu 12'nin karşı görüşleri ve Sıffîn tarihi bulundu, taslak v3 gönderildi | ana oturum |
| 2026-12-25 | Altı öneri taslağa işlendi (v4), parça listesi çıkarıldı | ana oturum |
| 2026-12-26 | İman konusunun iskeleti hazırlandı, istisnâ satırı düzeltildi (v5) | ana oturum |
| 2026-12-26 | İmanın ilk parçası "Mesele nedir?" yazıldı ve dizildi (roman boy bir buçuk sayfa, üç dipnot); kitabın kaynak dosyası `kitap.md` Drive'daki iş klasöründe | ana oturum |
| 2026-12-26 | İmanın 2–13. parçaları ve Mu'tezile haritası yazılıp dizildi; Arapça parçalar kaynaklarla harf harf karşılaştırıldı | ana oturum |
| 2026-12-26 | Bağımsız denetim: 23 bulgu; doğrulanıp metne işlendi (en önemlisi Eş'arî'nin *el-Lüma'*daki tarifi) | Opus denetimi, düzeltme ana oturum |
| 2026-12-26 | İman konusunun tamamı (32 sayfa, kaynakça ve lügatçe) kullanıcıya gönderildi | ana oturum |
| 2026-12-26 | Aslı görülmeyen kitaplar basılı nüshaların taramasından okundu; *el-Lüma'* sayfası düzeltildi, Cüveynî'nin "tasdik artmaz" görüşü ve Teftâzânî'nin mezhep kaydı eklendi; tereddüt dörtten üçe indi | ana oturum |
| 2026-12-26 | Dört yazı tipi takımı aynı sayfada dizilip karşılaştırma gönderildi | ana oturum |
| 2026-12-29 | Seçilen yazı tipleri kitaba işlendi; birbirine değen hareke satırları, satır başına düşen dipnot numarası ve son satırda tek kalan Arapça kelime düzeltildi (iman 36, toplam 44 sayfa) | ana oturum |
| 2026-12-29 | Kitap yeni skill sürümüne geçirildi. Sayfa düzeni aynı kaldı. Yeni karşılaştırma sayılabilen fark bulmadı; dört ipucuna bakılırken Türkçede düşmüş dört tazim sözü ve bir hasr düzeltildi, iki lügat tanımı açıldı (`Iman_Tam_5.pdf`) | ana oturum |
| 2026-12-29 | Skill'in yeni sürümü üç dizgi düzeltmesiyle ana dala alındı. İman konusu bu sürümle birebir aynı çıkıyor (44 sayfa); altı başka kitapta 610 sayfanın yalnız üçü değişti, üçü de düzelen satır | ana oturum |
| 2026-12-29 | Skill düzeltmesi: e-kitap, web ve TXT'de dipnot numaraları okuma sırasına göre verilir, yan yana iki dipnotun arasına virgül konur; yalnız okunuşu olan kutuda kaynağın kaybolması giderildi. Bu kitabın PDF'i aynı kaldı (44 sayfada fark yok). Ana dala alındı (PR #16) | ana oturum |
| 2026-12-29 | İman konusu 16 × 24 cm dizildi, yedi boy ve punto seçeneği ölçüldü. Basılan metnin eskisiyle harfi harfine aynı olduğu doğrulandı (38 sayfa, iman 30) | ana oturum |

## Sıradaki adımlar
İman konusu, kullanıcının "Herşeyi görmek istiyorum" sözü üzerine durmadan tamamlandı. Kalan işler yine her turda bir parça yürür:

Numune konu, iman:
- [x] 1 Mesele nedir?
- [x] 2 Deliller
- [x] 3 Karşı görüşler
- [x] 4 Ebû Hanîfe
- [x] 5 Mâlik
- [x] 6 Şâfiî
- [x] 7 Ahmed
- [x] 8 Selefin öbür âlimleri
- [x] 9 Mâtürîdî
- [x] 10 Eş'arî
- [x] 11 Mukayese (Hanefî–Mâtürîdî kaynaklarının ihtilaf sayımına da bak; Sübkî Eş'arî'dir)
- [x] 12 Claude'un yorumu
- [x] 13 Özet

- [x] 14 Mu'tezile akıl haritası (tek harita)

Numuneyi yayınevi ölçüsüne getirme:
- [x] 1 Kaynaklar basılı nüshadan doğrulanır
- [x] 2 Yazı tipi seçimi
- [x] Yeni skill sürümüne geçiş; sürümün ve üç dizgi düzeltmesinin ana dala alınması
- [x] 3a Boy: 16 × 24 cm seçildi, iman bu boyda dizildi (`Iman_Tam_6.pdf`)
- [ ] 3a ek: Kullanıcı cilt boyu sordu. 17 × 24 cm sert kapak denendi, karar kullanıcıda. Ayarı `boyut: ders`, `cilt: sert`, `punto: 11`, `kenar: "17 19.2 24 18"`; yazı alanı 128 × 203,8 mm. Satırda 65 harf, sayfada 35 satır, iman yine 30 sayfa; sayfa sonları 16 × 24'tekiyle hemen hemen aynı
- [ ] 3b Sayfa sonları: altı boş kalan sayfalar (s. 1, 12, 13, 16, 18, 25), bölünen kutular (s. 17→18, 24→25), kutusundan ayrı kalan giriş cümleleri (s. 2, 8, 12, 13, 20), sonraki sayfaya kayan dipnotlar (s. 3 ve 9). Tek ayar yetmiyor, biri düzelince öbürü artıyor; boşluk kutu aralarına dağıtılarak sayfa altları hizalanacak. Ölçüm aracı: `olcu.py` (Drive'daki iş klasöründe)
- [ ] 3c Satır sonları: paragrafın son satırında tek kalan kelime ya da hece (25 yer); Arapça satırdan çağrılan Türkçe dipnotun ters dizilmesi; başlıktaki dipnot numarasının sayfa üstündeki başlığa geçmesi; "Lügatçe" başlığının "Kaynakça"dan yukarıda durması
- [ ] 4 Dil ve üslup okuması (`klasik-tercume/references/turkce-sinamasi.md`'ye göre)
- [ ] 5 Ön kısım: önsöz, kitabın usulü, kısaltmalar, yazım ve transkripsiyon
- [ ] 6 Hoca okuması

Ardından:
- [ ] Mezhepler tarihi ve kalan on üç konu, aynı usulle

## Açık sorular
- Satılacak mı, iç baskı renkli mi? (varsayılan: siyah-beyaz)
- Numuneyi hangi hoca okuyacak? Ona sorulacak üç tereddüt `tercume-notlari.md`'de (Drive'daki iş klasörü)
- Kitabın adı, hazırlayan adı

## Elle kontroller
