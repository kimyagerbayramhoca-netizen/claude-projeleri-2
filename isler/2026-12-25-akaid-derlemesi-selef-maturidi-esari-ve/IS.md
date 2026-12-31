---
baslik: Akaid derlemesi: selef, Mâtürîdî, Eş'arî ve mukayese
durum: aktif
baslangic: 2026-12-25
guncelleme: 2026-12-31
etiketler: kitap,akaid,tercume,belge
---

# Akaid derlemesi: selef, Mâtürîdî, Eş'arî ve mukayese

## Amaç
Akaid konularını klasik kaynaklardan Arapça metin ve tercümeyle derleyen, geniş izahlı, iki ciltlik bir kitap: birinci cilt mezhepler tarihi, ikinci cilt akaid. **Numune konu (iman) baştan sona yazıldı, 17 × 24 cm cilt boya geçti, ilk izahı eklendi. Birinci cildin ilk bölümü sayfa sayfa yazılıyor; ilk sekiz sayfası hazır.**

## Teslim edilecekler
- [x] Şâmile'deki klasik akaid eserleri listesi (PDF, 252 kitap / 226 eser)
- [x] Kitap taslağı (PDF, v5, 6 sayfa; sonunda iman konusunun iskeleti)
- [ ] 1. cilt: Mezhepler Tarihi, her bölümde bir akıl haritası
- [x] Numune konu: iman (13 parça ve Mu'tezile haritası; hoca okuması bekliyor)
- [ ] 2. cilt: Akaid; on dört konu geniş izahla, genel mukayese tablosu, imamlar ve eserleri, lügatçe, dizin

## Ticari bilgiler
Satılıp satılmayacağı belli değil. Satılacaksa önce teklif hazırlanır.

| Belge | No | Tarih | Durum |
|---|---|---|---|

## Bu işe özel kurallar
- **Parça parça çalışılır:** her turda en çok bir sayfa (ağır metinde bir paragraf) yazılır, gösterilir, "devam" beklenir. Tasarım da sayfa sayfa yapılır: her parça yazısı, haritası ya da tablosu, dipnotu ve sayfa düzeni bitmiş hâliyle verilir, düzen toptan sona bırakılmaz. Süre kısıtı yok; acele edilmez, ayrıntı atlanmaz.
- **Geniş izahat:** her başlığın sonuna bir `::: izah` konur (1.000–1.500 kelime, dört–altı sayfa). Sırası: Ne aranıyor? → delil delil ya da söz söz açıklama → bir bakışta (tablo) → Kilit kavramlar → Neden önemli? Her cümle kaynaklıdır, kişisel yorum girmez; yorum yalnız "Claude'un yorumu" bölümündedir. Tasnif ve tablo bizimse bu söylenir. Kendi bölümü olan âlimin vefat tarihi izahta yazılmaz, ötekilerin ilk anışta yazılır.
- **İzah atıfları** `kitap.md`'de parantezle yazılır: `(Yazar, *Eser*, cilt, sayfa)`. Arapça cümlesi ve Şâmile linki kitap klasörünün kökündeki `kaynak-defteri.yaml`'a girer (Drive'daki adı `kaynak-defteri-izah.yaml`; ana metnin defteri `denetim/` altındadır). Hadis atfı köşeli yazılır ve `nr.` taşır. Basılırken `izahdn.py` bu atıfları dipnota çevirir; metin parantezle kesilmez.
- Her konunun sırası: Mesele nedir? → deliller (âyet ve hadis kutusu) → karşı görüşler → selef → Mâtürîdî → Eş'arî → mukayese → Claude'un yorumu → özet. Tekrar soruları konmaz. Selef ilk üç asırdır.
- Ehl-i sünnet'in birleştiği esaslar birinci cildin sonunda gelir (2–3 sayfa; Bağdâdî, *el-Fark*, 309 ve devamı, 6520/307; fer'î ihtilaf sapıklık ve fâsıklık gerektirmez: 310, 6520/308).
- Arapça metin harekeli basılır; kaynakta yoksa harekeyi Claude koyar ve bu kitabın başında yazılır.
- Selef kısmı dört mezhep imamıyla başlar (Ebû Hanîfe, Mâlik, Şâfiî, Ahmed; vefat sırasıyla). Nakil bulunmayan konuda "nakil bulamadık" denir, sonraki mezhep görüşü imama mal edilmez. Naklin durumu ve imamlar arasındaki fark yazılır.
- Arapça metin konur, tercümeyi Claude yapar (`klasik-tercume`, `islami-kitap`). Âyet mealleri de bizimdir: künyede `meal: yok` ve `kunye_ek` durur, her `::: ayet` kutusuna meal elle yazılır. Yayımlanmış Türkçe tercümelerden ve muhakkik notlarından metin alınmaz.
- **Kelimenin ve terimin anlamı sözlükten alınır, hafızadan değil** (kullanıcının kuralı; bütün tercüme ve kitap işlerinde geçerli). Kök ve klasik anlam: *Lisânü'l-Arab* ve Râgıb'ın *el-Müfredât*'ı. İlmî terim: Cürcânî'nin *et-Ta'rîfât*'ı ve Tehânevî'nin *Keşşâf*'ı. Türkçe karşılık: Mütercim Âsım'ın *Kâmûs Tercümesi* ve TDV İslâm Ansiklopedisi'ndeki yerleşik kullanım. Müellifin kendi tanımı varsa o önce gelir. Kitap kimlikleri, karar sırası ve *Kâmûs Tercümesi*'nde arama betiği `klasik-tercume/references/sozluk-kaynaklari.md`'dedir.
- Lügatçeye giren her tanımın dayanağı kaynak defterinin "Lügatçe'nin dayanakları" kısmına yazılır. Tanım, terimi kullanan tarafların ortak anlamını verir; bir tarafın görüşü tanım diye yazılmaz (örnek: adl, va'd, vaîd).
- "Claude'un yorumu" ayrı kutuda ve imzalıdır; nakiller kaynaklı, fetva ve tekfir yok. Kitabın başında Claude'un yapay zekâ olduğu yazılır. Mukayese tarafsızdır, tercih yalnız yorumda bulunur.
- Akıl haritaları Görsel Stüdyo ile, siyah-beyaz baskıya göre ve **kitabın kendi harita biçimiyle** çizilir: yazı Kitap Serif, kutu beyaz, çizgi ince ve tam siyah, dallar numaralı, ikon yok. Kaynağı 1. cildin `harita/` klasöründedir (`kur.sh`, `harita.css`, haritanın `.html` dosyası). `./uret.sh <gorsel-studyo> <ad>` haritayı `resim/` klasörüne iki biçimde koyar: Word ve e-kitap için PNG, baskı için vektör SVG (`dizgi.py` PDF'te SVG'yi seçer). Skill artık aynı görünüşte haritayı kitabın içindeki listeden kendisi çiziyor (`::: harita`). Kitaba dönülünce haritalar bu kutuya alınır; 2. sayfa bir kopyada `| 139mm` ile denendi, düzeni aynı çıktı, yazısı 9,4 punto oldu (kuralımız en az 9,5; dönünce ayarlanır). O zamana kadar eski yol durur.
- Haritaya kaynaksız madde konmaz; her maddenin dayanağı bölümün plan dosyasında yazılıdır. Harita gövde yazısının altında kalmasın diye maddeleri en az 9,5 punto olur.
- Sol sayfanın üst bilgisi cilt adı ("Mezhepler Tarihi"), sağ sayfanınki bölüm adıdır.
- **1. cildin bölümleri** kısa bir açılış sözüyle başlar (`::: soz`): Arapçası anlam satırlarına bölünür, her satırın tercümesi altta aynı sırada durur. Bölümün akıl haritası ikinci sayfadadır. Tablo ve harita sayfayı bölmez; bir sayfada en çok bir büyük öge bulunur. Karşılıklı sayfalar (2–3, 4–5 …) birlikte düşünülür.
- **Soru başlıkları:** haritadaki her soru bölümde aynı numarayla ara başlık olur (`## 1. Mezhep Nedir?`). Numara baskıda haritadaki siyah daireyle, Word ve e-kitapta düz "1." olarak çıkar; bunu `dizgi.py` yapar. Ana başlıkta ve `##` başlıkta her kelime büyük harfle başlar, `###` başlık ve harita maddeleri cümle gibi yazılır. `###` başlık haritadaki maddenin adıdır; düz ve koyu basılır (eğik yazı kitap adlarınındır).
- **Kısa Arapça alıntı** (en çok dört satır) anlam satırlarına bölünür; `kitap.md`'de satırlar arasına boş satır konur. Uzun alıntı düz akar. Satır içindeki harekeli Arapça kelime üst satıra değiyorsa kendi satırına alınır (`::: ortala`; yan yana iki kelime de böyle dizilir, büyük basılır).
- Âlim ilk anışta mezhebiyle ya da ilmiyle tanıtılır ("Mâlikî âlimi Hattâb"), vefat tarihi yanına yazılır.
- Kuralı koyan âlimin adı metinde söylenir; kural kitabın kendi hükmü gibi yazılmaz. Tablo yalnız örnek veriyorsa altında bu yazılır, ne kadar yaygın olduğu ileri sürülmez.
- Mezhep ya da fırka örnekleri tek taraftan seçilmez; bir sayfa bir mezhepten örnekle bitiyorsa yanına öbüründen de örnek konur.
- **Fırka adını kimin koyduğu söylenir.** Muhalifin verdiği ad, o topluluğun kendi adıymış gibi yazılmaz. "Ehl-i sünnet" sözünün geniş, dar ya da hadisçilere mahsus anlamından hangisinin kastedildiği her yerde belli olur.
- Yazım: ق ve غ harfinden sonraki uzun a `ā` ile yazılır (*Makālât*, *Tabakāt*, *el-İntikā*, Kādî); ك harfinden sonraki `â` kalır (zekât, inkâr, kâfir).
- Kitap dosyaları bu depoya konmaz (depo herkese açık), kullanıcıya doğrudan gönderilir. Bugünkü kaynakların kalıcı kopyası Drive'daki iş klasöründedir; 31 Aralık 2026'da boyları yereldekilerle karşılaştırıldı, eksik yok. Drive'a yeni yükleme yapılmaz (`CLAUDE.md`), oradaki `IS.md` de artık yenilenmez. Kitaba dönülünce kaynaklar gizli depoya (`kitap-kaynaklari`) alınır, yeni sayfalar oraya kaydedilir. Drive'daki eski dosyalar kullanıcı onaylamadan silinmez.
- Bu işin kendi PR'ları (yalnız iş dosyası güncellemesi) çakışma ve hata yoksa sorulmadan birleştirilir.
- **Bir imamın kitabı elimizdeyse görüşü oradan alınır;** başkasının nakli ikinci sırada kalır. İkisi çatışırsa ikisi de yazılır (örnek: istisnâda Sübkî ile Mâtürîdî).
- Tabloda Arapça satırlar üst üste biniyor; Arapça ibare tabloya değil, listeye satır içi konur. Tek istisna: müellifin kendi cümlesi, sütunun başında, adının altında durabilir (8. sayfa; ilk satırının hücreleri `{ar:` ile başlayan tabloyu `dizgi_yama.py` buna göre dizer). Tabloda kaynağın sayımı ile bizim düzenlememiz ayrılır, bu sayfada söylenir. Word'de tablo beş satıra kadarsa bölünmez; uzunsa bölünebilir, ama ilk üç ve son iki satırı ayrılmaz, sütun başlığı her sayfada yinelenir.
- Üretim: `python3 dizgi.py <islami-kitap>/scripts/kitap.py yap kitap.md --bicim pdf`. Yanında `ek.css`, `izahdn.py` ve `dizgi_yama.py` bulunur (hepsi Drive'daki iş klasöründe). 1. cildin kendi klasörü vardır (Drive'da `Cilt 1 - Mezhepler Tarihi`); orada `./yap.sh <ad>` dizer ve sayfaları resme çevirir. Satır sonları kötü düşen paragraf `satirdene.py` ile denenir: cümlenin birkaç yazılışı verilir, araç en az tireli ve kelime arası en dengeli olanı bulur.
- Arapça, kaynağıyla `harfkars.py kitap.txt kaynak.txt` ile harf harf karşılaştırılır (hareke ve noktalama sayılmaz).
- Kısa söz kutuları sayfa sonunda bölünebilir. "(ö. 37/657)", "s. 272", "Hz. Peygamber", "124. âyet", "Ehl-i sünnet"teki "Ehl-i", sayfa aralığı ("194–195"), cilt ile sayfa ("III, 527") ve "(r.anhümâ)" satır sonunda bölünmez; bunu `dizgi_yama.py` yapar. Tarih ve sayfa aralığı e-kitapta da bölünmez. Tablo hücresinde tarih bölünmez boşlukla yazılır, Lügatçe terimi `{lugat:terim\|tanım}` biçimindedir.
- Kaynak defteri her parçadan sonra `denetle` ile (yazılan her yerin kaydı var mı) ve `python3 <islami-kitap>/scripts/kitap.py mukabele kitap.md` ile sınanır: her Arapça alıntı linkindeki Şâmile sayfasında aranır, basılı sayfa numarası da karşılaştırılır. Kitapta basılan Arapça kutular ve satır içindeki ibareler de defterdeki sayfalarda aranır. `✗` ya da `–` kalmadan parça gönderilmez. `?` kalan yerin sayfası okunur; bilerek bırakılan fark, onu anan bir `denetim` notuyla (kelime Arapça, sayfa ya da cilt sayıyla), Şâmile'nin dizgi hatası `dizgi_hatasi` ile yazılır. Tek sayfayı okumak için `smsayfa.py kitap/sayfa` (Drive'da).
- Şâmile metni dizgi hatası taşıyabilir. Kitaba giren kısa alıntıda anlamı değiştirebilecek şüpheli kelime basılı nüshanın taramasından görülmeden basılmaz; düzeltme deftere `dizgi_hatasi: "yanlış = doğru"` diye yazılır (örnek: Şehristânî, I, 13).
- Word dosyası `python3 -I wordpunto.py cikti.docx` ile sınanır: LibreOffice geçersiz yazı boyunu göstermeden geçer, Word'de başlık bozulur.
- Her dizgiden sonra `python3 -I kayipnot.py cikti.pdf` çalıştırılır. WeasyPrint 70 sayfa sonunda bir dipnotu hiç basmayabiliyor; `dizgi_yama.py` bunu giderir, `kayipnot.py` sınar.
- Bir söz nakille geliyorsa nakleden metinde de söylenir (örnek: Teftâzânî'nin sözü, Remlî'nin naklinden).
- Olmayan ihtilaf varmış gibi gösterilmez (bkz. Sübkî satırı).
- Özet cümlesinde ve tabloda kaynağın kaydı düşürülmez (şart, "umarım", "belki", "yakîn ve tasdik"), kaynakta olmayan genelleme ("her", "bütün") eklenmez. İmanın denetiminde en çok çıkan hata buydu.
- Her konu (1. ciltte her ara başlık) bitince metni yazmamış bir denetçi kaynaklarla karşılaştırır; bulgular kaynak sayfasından doğrulanıp işlenir, konu ondan sonra gönderilir.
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
- Boy 17 × 24 cm (`boyut: ders`), sert kapak, iplik dikiş. Kenarlar üst 17, alt 19,2, iç 24, dış 18 mm. Yazı alanı 128 × 203,8 mm: sayfada 35 satır, satırda yaklaşık 65 harf.
- Taslaklar `cilt: amerikan` ile dizilir. `cilt: sert` sayfa sayısını 16'nın katına tamamlayıp sona boş sayfa ekler; künyeye yalnız matbaa dosyasında yazılır.
- Yazı tipi: Türkçe "Kitap Serif" (Source Serif 4'e ḳ harfi eklenmiş hâli), 11 punto, satır aralığı 1,5; Arapça "Scheherazade New"; âyetler KFGQPC Hafs. İkisi de açık lisanslı (OFL). Dosyalar Drive'daki iş klasöründe `yazitipi.zip`; yeni makinede önce `python3 kur.py` çalıştırılır.
- Skill sürümü: kitap, depodaki `islami-kitap` ve `klasik-tercume` skill'leriyle dizilir (29 Aralık 2026'dan beri ana dalda; dipnot işareti, Arapçanın son satırı ve Arapça yazı tipi seçimi artık skill'in içinde).
- Yazı tipleri künyede seçilir: `yazi_tipi: "Kitap Serif"`, `arapca_yazi_tipi: "Scheherazade New"`. `ek.css` yalnız bu kitaba özel ayarları taşır: bölünebilen söz kutuları, Arapçanın tam satır genişliği, bölünmeyen tablolar, âyet boyu. `dizgi.py` bu dosyayı skill'e ekler; dizgi hep onunla yapılır.

**Doğruluk** (kullanıcının doğruluk belgesinin bu işe uyarlanışı; ayrıntısı `dogruluk` skill'inde, çatışırsa yukarıdaki kurallar geçerlidir):
- Nakil ve tercüme kaynağa kilitlidir (Mod 1). İzah, tablo ve tasnif bizimdir (Mod 2) ve yukarıdaki kuralla kaynaklı yazılır.
- Belgenin "Claude kendi adına hüküm ya da tercih bildirmez" kuralının tercih kısmı "Claude'un yorumu" kutusunda uygulanmaz: o bölümü kullanıcı istedi. Hüküm (fetva, tekfir) orada da verilmez, kutunun dışında tercih bulunmaz.
- `[GENEL BİLGİ]`, `[ÇIKARIM]`, `[DOĞRULANAMADI]`, `[OKUNAMADI]` işaretleri kitaba girmez; emin olunmayan ya da taramada okunamayan yere `{tereddut:…}` konur.
- `harfkars.py` harekeyi saymaz, yani Claude'un koyduğu hareke makineyle sınanmış değildir. Okunuşu şüpheli kelimeye `{tereddut:…}` konur; ara başlık bitince bu durum notta söylenir.
- Kaynak yalnız hicrî yılı veriyorsa milâdî karşılığı kodla hesaplanır; çevrimin bizden olduğu kitabın usul yazısında söylenir.
- Sayfa sayfa gönderirken yalnız emin olunmayan nokta bir cümleyle söylenir. Doğruluk Notu ara başlık bitip bağımsız denetimi yapılınca yazılır ve o başlığın bütün sayfalarını kapsar.

## Doğrulanacaklar
Kapanan satıra nasıl doğrulandığı yazılır.
- [x] s. 8: üç sayım asıl sayfasından alındı ve basılı nüshaların taramasından gözle okundu. Eş'arî, *Makālât*, 5 (Ritter ve Abdülhamîd neşirleri); İbn Hazm, *el-Fasl*, II, 88–90 (Dârü'l-Cîl neşri, ayrıca 1317 baskısı); Şehristânî, *el-Milel*, I, 12–13 (Halebî ve Bedrân neşirleri). Cümleler Şâmile'dekiyle aynı çıktı
- [ ] İman: dipnotta ya da kutuda yazılıp kaynak defterinde kaydı olmayan 40 yer ve söyleyeni yazılmamış 8 nakil; 1. ciltte söyleyeni yazılmamış 10 nakil (eksik yer yok). Listeyi `denetle` verir. Kitaba dönülünce 9. sayfadan önce tamamlanır; linkler için önce `tercume-notlari.md`'ye bakılır
- [ ] s. 8: *el-Fasl*'ın IV. cüzü (146, 157) yalnız Şâmile metninden; basılı taraması bulununca bakılır. Tabloda "Hâricîler bahsinde" ve "Mürcie bahsinde" bu iki sayfaya dayanır
- [ ] s. 10: Buhârî nr. 391'in bâb numarası basılıdan
- [ ] s. 13: *er-Risâle* nr. 1316–1320'deki iki dizgi hatası basılıdan; Mâlik İ 35'in senedinde adı verilmeyen râvi var, metinde söylenir; Bettî'ye mektup asıl neşri görülmeden kullanılmaz
- [ ] s. 15: Bağdâdî'nin sekiz sınıfından ilk üçü Şâmile neşrinde düşmüş; taramadan (`1786Pdf`) okunur
- Bu dosyadaki Şâmile atıflarından rastgele beşi 29 Aralık 2026'da açıldı, beşi de tuttu: İbn Receb II, 120 · *el-Fıkhü'l-ekber* 55 · *el-Keşşâf*, Mukaddime 3 · *Keşfü'l-esrâr* IV, 234 · Ebû Dâvûd 4596. Ötekiler sırası gelince yazmadan önce açılır

## Bağlam ve kaynaklar
Numaralar Şâmile kitap/sayfa kimliğidir (`https://shamela.ws/book/K/S`).

- **Ciltler** (sayfa sayıları tahmin): 1. cilt Mezhepler Tarihi, 250–300 sayfa · 2. cilt Akaid, on dört konunun hepsi; sonunda genel mukayese tablosu, lügatçe, dizin. İzahatla bir konu 45–60 sayfa tutabilir, ikinci cilt 630–840 sayfayı bulur. Plan haritası Drive'da `cilt-plani.png`.
- **1. cildin fihristi** (her bölümde bir harita; kaynak sayfaları aşağıda, "Fırkalar", "Tarihler", "73 fırka hadisi" ve "Mâtürîdî–Eş'arî farkları" maddelerinde):
  - Giriş: 1 mezhep, fırka, Ehl-i sünnet ne demek · 2 yetmiş üç fırka hadisi · 3 kaynaklar ve nasıl okunmalı (Eş'arî, Bağdâdî, İbn Hazm, Şehristânî) · 4 zaman çizelgesi (h. 11–333)
  - İlk ayrılıklar: 5 ilk ihtilaflar · 6 Hâricîler · 7 Şîa · 8 Mürcie
  - Kelâm fırkaları: 9 Kaderiyye, Cebriyye, Cehmiyye · 10 Mu'tezile (beş esas, kolları, Mihne) · 11 Müşebbihe ve Kerrâmiyye
  - Ehl-i sünnet: 12 selef, ehl-i hadis ve dört imam · 13 Mâtürîdîlik · 14 Eş'arîlik · 15 Ehl-i sünnet'in birleştiği esaslar · 16 Mâtürîdî–Eş'arî farkları (on üç mesele, hangi konuda ele alındığı)
  - Sonda "kim, hangi soruda, nerede durur" haritası
- **1. cilt, 1. bölümün kaynakları** (Arapça metinler Drive'da `bolum1-kaynaklar.md`, sayfa planı `bolum1-plan.md`):
  - Mezhep: Zebîdî, *Tâcü'l-arûs*, II, 450 (7030/969) · Feyyûmî, *el-Misbâh*, I, 210–211 (12145/1069) · Hattâb, *Mevâhibü'l-celîl*, I, 24 (569/23) · Hamevî, *Gamzü uyûni'l-besâir*, I, 30 (21588/22) · Karâfî, *el-İhkâm*, 192 ve 194–195 (14218/191, 193–194) · Heytemî, *Tuhfetü'l-muhtâc*, I, 38 (9059/39) · Büceyrimî, *Tuhfetü'l-habîb*, I, 51 (21599/47; izah için) · itikadda kullanımı: İbn Sîde, *el-Muhkem*, IV, 295 (9757/1916) · Lâlekâî, I, 197–198, nr. 321 (9200/349) · Sübkî, *Muîdü'n-niam*, 62 (16728/60) · bir âlim iki mezhep: Hatîb, *Târîhu Bağdâd*, XII, 414 (736/6945); tablodaki dokuz âlimin kaynakları kaynak defterinde
  - Fırka: Râgıb, *el-Müfredât*, 632–634 (23636/614–616) · Cevherî, *es-Sıhâh*, IV, 1541–1542 (23235/3047–3050) · Taberî (Türkî neşri), XII, 83 ve V, 648, 663 (7798/8156, 3765, 3780) · İbn Fâris, *Mekāyîsü'l-luga*, IV, 493–494 (21710/2033–2034) · Zebîdî, XXVI, 290 (7030/13946) · fırkayı ne fırka yapar: Şehristânî, I, 12–13 (11812/10–11; Şâmile'deki "القاعدة" basılıda "القواعد"), Şâtıbî, III, 139–140 (36558/1103–1104), Bağdâdî, 6–7 ve 19 (6520/5–6, 18) · fıkıh ihtilafı tekfir gerektirmez: Şehristânî, II, 11–12 (11812/244–245) · sayım ölçüsü ve dört kaide: Şehristânî, I, 11–14 (11812/9–12) · karşıt ikililer ve Kaderiyye adı: I, 43 (11812/44–45) · ikililerin cevapları: I, 44–45, 85, 92–93, 114, 116, 139, 146 (11812/46–47, 96, 106–107, 130, 133, 162, 173) · İbn Hazm'ın beş fırkası ve umdeleri: *el-Fasl*, II, 88–90 (6521/245–247); Bekir ve İbn Küllâb: IV, 146, 157 (/593, 604) · Eş'arî'nin on sınıfı ve başlıkları: *Makālât*, 5, 283, 290 (37614) · Sübkî'nin İbn Hazm'a cevabı: *Tabakāt*, I, 90 (6739/86)
  - Ehl-i kıble: Buhârî, Salât, nr. 391 (1681/665; bâb numarası basılıdan doğrulanacak) · Tahâvî, 150 ve 152 (574/136, 138)
  - Kim ümmetten sayılır: Bağdâdî, *el-Fark*, 8–11 (6520/7–10); Ehl-i sünnet'in sekiz sınıfı 302–303 (6520/300–301; ilk üçü bu neşirde düşmüş) · Eş'arî'nin son sözü, *Siyer*, XV, 88 (10906/9359)
  - Bid'at, sünnet, cemâat: Şâtıbî, *el-İ'tisâm*, I, 47 (36558/155) ve III, 209–217 (36558/1173–1181) · İbn Receb, *Câmiu'l-ulûm*, II, 120 (4268/637)
  - Adın ilk izleri: İbn Sîrîn, Müslim, Mukaddime, I, 11 (711/39) · Mâlik, İ 35 (6733/28; senedinde adı verilmeyen râvi var) · Şâfiî, *er-Risâle*, nr. 1316–1320 (8180/560–561; iki dizgi hatası, basılıdan doğrulanacak) · Ebû Hanîfe'nin Bettî'ye mektubu Şâmile'de yok, asıl neşir görülmeden kullanılmaz
  - Adları kim koydu: Lâlekâî, III, 588 (9200/1029) · Şehristânî, I, 43 (11812/45) · Mu'tezile'nin kendine verdiği ad: Zemahşerî, *el-Keşşâf*, Mukaddime, 3 (23627/3) · geniş ve dar anlam: İbn Teymiyye, *Minhâc*, II, 221 (927/778) · kolları: Seffârînî, I, 73 (8353/73)
- **On dört konu:** 1 akıl ve nakil · 2 Allah'ı bilmenin vücûbu · 3 tevhid ve zâtî sıfatlar · 4 fiilî sıfatlar ve tekvîn · 5 haberî sıfatlar · 6 kelâmullah · 7 rü'yetullah · 8 kader, irade, kesb · 9 hüsün ve kubuh · 10 iman · 11 büyük günah ve tekfir · 12 peygamberlik, mûcize, kerâmet · 13 âhiret · 14 sahâbe ve imâmet
- **Selef:** *el-Fıkhü'l-ebsat* 6387, *el-Fıkhü'l-ekber* 6388, Ahmed b. Hanbel 6418, Müzenî 6484, Tahâvî 574, Ebû Ubeyd 11316, İbn Ebî Şeybe 7767, Harb el-Kirmânî 121
- **Dört imam, kaynaklar:** F *el-Fıkhü'l-ekber* 6388 · İ İbn Abdülber, *el-İntikā* 6733 · K Abdülazîz el-Buhârî, *Keşfü'l-esrâr*, IV, 234 (9062/1354) · T Kādî İyâz, *Tertîbü'l-medârik*, II (31215, sayfa kimliği = basılı + 222) · B Beyhakī, *Menâkıbü'ş-Şâfiî*, I (22797, kimlik = basılı + 42) · Z Zehebî, *el-Arş*, II, 293 (7350/645) · U Ahmed, *Usûlü's-sünne* 6418 · A Temîmîlerin Ahmed akîdesi (1049; 265–290 Rizkullah, 293–308 Ebü'l-Fazl; Ahmed'in kendi metni değil, "şöyle derdi" diye aktarım). Ayrıca Lâlekâî 9200 (Mâlik 1913, 943; Ahmed 1970), İbn Ebî Hâtim 1485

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
  - Karşı görüşler: Eş'arî, *Makālât* 37614: Hâricîler 86, Cehm 132 ve 279, Kerrâmiyye 141, Mu'tezile 266
  - Şâfiî: B 388 (22797/430), 393 (/435), Beyhakī'nin "kemâl" açıklaması 394 (/436)
  - Selef: Ebû Ubeyd 11316/36 → 38 (Evzâî, istisnâ), /43 → 45; Tahâvî 574/139–140 → 153–154
  - Mâtürîdî, *Kitâbü't-Tevhîd* 6365: 371–373 → 373–375 (kalp), 378 → 380 (tasdik, marifet değil), 383 (imanın yaratılması), 386–388 → 388–390 (istisnâyı terk), 391 → 393 (İslâm ve iman). Gaznevî 6371/172–178 → 250–258
  - Eş'arî: *el-İbâne* 8178/21 → 27; *Risâle* 11214/148 → 155; Bâkıllânî, *Temhîd* 6389/367 → 389; Şehristânî'nin nakli *el-Milel* I, 101 (11812/115)
  - **Çatışma 1:** Sübkî (III, 384, 6739/1058) Mâtürîdî'yi istisnâda Eş'arîlerle sayar; Mâtürîdî kendi metninde istisnâyı terk etmeyi asıl sayar (388). **Çatışma 2:** Eş'arî *el-İbâne* ve *Risâle*'de "söz ve amel" der, *el-Lüma'*da (s. 123) "Allah'ı tasdik" der; Şehristânî'nin nakli ikincisine uyar. Hangisinin sonra geldiği bilinmiyor
  - İstisnâ: Cüveynî, *el-İrşâd*, 400; Teftâzânî, *Şerhu'l-Akāid*, 102–103 ve *Şerhu'l-Makāsıd*, V, 214–216 (Şâfiî ve İbn Mes'ûd nakli 215); Kefevî'nin itirazı, *el-Külliyyât*, 216 (7037/202)
  - Deliller: Hucurât 49/14, Nahl 16/106 (Mâtürîdî 373, 375), Tevbe 9/124 (B 393), Bakara 2/143 (T 43); Cibrîl hadisi (*Risâle* 154–155), "yetmiş küsur şube" hadisi (A 301). Hadislerin kaynağı 2. parçada yazılacak
- **Şâmile'de olmayan dört eser, archive.org taraması** (`https://archive.org/details/…`): Eş'arî, *el-Lüma'* `ar116relig07` (1955 neşri; PDF sayfası = basılı + 1) · Cüveynî, *el-İrşâd* `al-irshad_ila_qawati_al-adilla` (Hâncî 1950, `AIIQAFUI_01.pdf`; PDF = basılı) · Teftâzânî, *Şerhu'l-Akāid* `sharh_nassafia` (PDF = basılı + 1) · Teftâzânî, *Şerhu'l-Makāsıd* `24092023190512` (beş cilt, "Taftazani (5)": PDF = basılı − 2). Öbür konularda da kullanılır.
- **Şâmile metnini basılıdan sınamak için taramalar:** Şehristânî, *el-Milel*, Halebî neşri `147128-1` (PDF = basılı) ve Bedrân neşri `Melal_Nehal_Badran` · Bağdâdî, *el-Fark*, Dârü'l-Âfâk neşri `1786Pdf` (PDF = basılı + 10) · Eş'arî, *Makālât*, Ritter neşri `3654Pdf` (PDF = basılı) ve Abdülhamîd neşri `31271Pdf` (PDF = basılı + 4) · İbn Hazm, *el-Fasl*, Dârü'l-Cîl neşri `fisalman` ve 1317 baskısı `kitabalfaslfialm01ibnhuoft` (Hâncî neşrindeki II, 88–90 burada II, 111–113; IV. cüz görülemedi)
- **Konu 12'nin karşı görüşleri:** Berâhime peygamberliği inkâr eder (*el-Milel*, III, 95–96, 11812/590–591; *el-Fasl*, I, 63, 6521/55; *Temhîd*, 126, 6389/104). Mu'tezile velînin kerâmetini inkâr eder (*el-Fark*, 334–335, 6520/332–333). Nazzâm, Kur'ân'ın nazmındaki i'câzı inkâr eder (*el-Fark*, 114, 6520/113).
- **Mâtürîdî:** *Kitâbü't-Tevhîd* 6365, *Te'vîlât* 95590, Gaznevî 6371, Ömer en-Nesefî *et-Teysîr* 2063
- **Eş'arî:** *el-İbâne* 8178, *Risâle ilâ ehli's-sagr* 11214, Bâkıllânî 6389, Cüveynî 6398, Gazzâlî 9217 ve 6397, Râzî 6372, Halîmî 18567
- **Fırkalar:** Şehristânî, *el-Milel* 11812: Mu'tezile 45–52, Cebriyye ve Cehmiyye 96–100, Sıfâtiyye ve selef 106–108, Müşebbihe ve Kerrâmiyye 120–129, Hâricîler 130–133, Mürcie 162–172 (Ebû Hanîfe bahsi 166, Mürcie sayılan âlimler 172), Şîa 173–176, tarih 27–31. Bu neşirde dizgi hataları var; alıntılanacak cümle sınanır. Eş'arî, *Makālât* 37614: on sınıf 5, Hâricîler 86, Mürcie 132, Mu'tezile 155 ve beş esas 278, Cehm 279, ehl-i hadis 290–298. Bağdâdî 6520, İbn Hazm 6521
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
| 2026-12-29 | Bu kitabın `dizgi_yama.py` dosyasında giderilen dört hata ortak `islami-kitap` skill'inde de giderilir: sayfa sonunda kaybolan dipnot (PR #28), tablo hücresindeki `{lugat:…\|…}` ters bölüsü, Lügatçede "va'd" gibi kelimelerin baş harfi, Word'de tablonun bölünmesi ve başlığı (son üçü PR #29). Yamadaki karşılıkları artık gerekmez; kalırsa çıktı değişmez | Kullanıcı: "Ana dala al", "Üç hatayı gider" |
| 2026-12-29 | Kitabın boyu 16 × 24 cm, yazı 10,5 punto | Claude ölçerek seçti, kullanıcıya eski boyla yan yana gösterildi: iman 36 yerine 30 sayfa, bölünen kutu 7 yerine 2, sonraki sayfaya kayan dipnot 9 yerine 2. Bedeli yaklaşık %13 daha çok kâğıt |
| 2026-12-29 | Cilt boy: 17 × 24 cm, sert kapak, 11 punto (16 × 24'ün yerine) | Kullanıcı "cilt boy olsa nasıl olur" diye sordu, örneği görüp "güzel olmuş" dedi; ölçüyü Claude seçti |
| 2026-12-29 | Kitaba geniş izahat eklenir | Kullanıcı: "geniş izahatta ekle" |
| 2026-12-29 | İlk cilt mezhepler tarihidir, kitap çok ciltli olur | Kullanıcı: "kitabın ilk cildine mezhepler tarihi olsun" |
| 2026-12-29 | İzahtaki kaynaklar da dipnotta basılır | Claude: ana metinde kaynaklar dipnotta; parantezler cümleyi kesiyordu |
| 2026-12-29 | Âyet mealleri de bu kitap için yapılır; künyedeki "Diyanet İşleri meali" satırı kaldırıldı | Claude: delil mealleri zaten bizimdi, künye yanlış bilgi veriyordu; yalnız Tevbe 9/124 Diyanet mealinden geliyordu |
| 2026-12-29 | Tasarım da sayfa sayfa yapılır, her sayfa bitmiş verilir | Kullanıcı: "Şimdi paragraf paragraf ya da sayfa sayfa tasarlamanı yap, yani parça parça; gözden bir şey kaçırma, uzun sürmesi sorun yok" |
| 2026-12-29 | 1. bölümün ekseni: görüş mezheptir, o görüşü benimseyen topluluk fırkadır | Claude; Şehristânî (I, 13) böyle tarif eder |
| 2026-12-29 | Bölüm Eş'arî'nin sözüyle açılır (*Makālât*, 1–2); akıl haritası ikinci sayfada | Claude: söz ayrılığı da birliği de haber verir; kullanıcı haritayı okuyucuya kolaylık için istedi |
| 2026-12-29 | TASLAK uyarısı bölüm başındaki boşluğa alındı | Claude: uyarı metni aşağı itmesin, sayfa düzeni baskıdakiyle aynı kalsın |
| 2026-12-29 | Kitap iki cilt: 1. cilt Mezhepler Tarihi, 2. cilt Akaid (on dört konunun hepsi) | Kullanıcı: "2.cilt akaid"; Claude'un üç ciltlik planı kalktı |
| 2026-12-29 | Haritadaki beş soru, 1. bölümün beş ara başlığıdır | Claude: okuyucu haritadan bölüme yürür |
| 2026-12-29 | Haritalar kitabın yazı tipiyle, ince siyah çizgiyle çizilir; baskıya vektör olarak girer | Claude: imandaki kalın siyah harita gövde yazısına ağır kalıyordu; vektör çizgi baskıda tırtıklanmaz |
| 2026-12-29 | Önce 1. cilt, sayfa sayfa; 1. bölüm bitince durulup baştan sona okunur | Claude önerdi, kullanıcı: "Devam et 1.cildi aşama aşama işle" |
| 2026-12-29 | Haritadaki numara ara başlıkta da basılır; kısa Arapça alıntı anlam satırlarıyla dizilir | Claude: okuyucu haritadan başlığa numarayla geçer; Arapça satır anlamın ortasında bölünmez |
| 2026-12-29 | 4. sayfada dokuz âlimlik çapraz tablo (fıkıh × itikad); sütun adı "Ehl-i hadis", Lügatçe "Eserî de denir" der | Claude: "Hanefî" ya da "Şâfiî" sözünün itikadı göstermediği tek bakışta görülür; tablodaki âlimlerin kendi kullandığı ad "ehl-i hadis"tir |
| 2026-12-29 | Fırka kelimesi önce sözlük ve Kur'ân'la açıklanır: topluluğu gösterir, hükmü bildirmez; yasaklanan furkadır (ayrılık) | Claude: okuyucu "fırka"yı baştan "sapkın topluluk" diye okumasın; terim kullanımı 6. sayfada |
| 2026-12-29 | Tevbe 9/122'nin yalnız ilk yarısı konur, meal "…" ile biter | Claude: kimin öğreneceğinde tefsirciler ayrılır; kelimeyi göstermek için gerekmez, izahta ele alınır |
| 2026-12-29 | 6. sayfanın sırası: Şehristânî'nin ölçüsü → "Mu'tezile mezhebi" ve "Mu'tezile fırkası" → dört fıkıh mezhebi de fırka mı → Şâtıbî | Claude: okuyucunun aklına ilk gelecek soru "Hanefîler de mi fırka?"dır; cevap geniş anlamıyla evet, hadiste yerilen anlamıyla hayır. Yetmiş üç fırka hadisi 2. bölümde ele alınır, burada yalnız adı geçer |
| 2026-12-29 | Kelime ve terimler klasik sözlüklerle sınanır (*Lisân*, Râgıb, Cürcânî, Tehânevî, *Kâmûs Tercümesi*, DİA) | Kullanıcı kaynakları tek tek saydı: "bunları skille ekle … bu iş ve diğer işlerde kullan" |
| 2026-12-29 | Hazır "mütercim protokolü" metninden yalnız işe yarayan kısımlar `klasik-tercume`'ye katıldı, ayrı skill yapılmadı | Kullanıcı: "bunlarda işine yarayanı kullan"; aynı işe iki skill çakışırdı |
| 2026-12-29 | "Örfî hakikat" anlamın değil kelimenin adıdır: 3. sayfadaki "[yerleşik anlam]", "[yerleşik ad]" oldu | Claude: Kefevî, *el-Külliyyât*, 361 (7037/347) |
| 2026-12-29 | 7. sayfada dört kaide tek tabloda; iki karşıt cevap yan yana, her kaideye bir ana soru. Soruların ve eşleştirmenin bizim olduğu, Eş'ariyye'nin de taraf sayıldığı, Kaderiyye adının tartışmalı olduğu ve Mâtürîdîler'in bu sayımda geçmediği söylenir | Claude: karşıtlık bir bakışta görünsün; taraf sayılmak hüküm bildirmesin |
| 2026-12-30 | 8. sayfada üç sayım tek tabloda; Eş'arî'nin on sınıfı kendi sırasıyla, yanında öbür iki kitaptaki yeri. Koyu yazı o müellifin ana fırkasıdır. Eşleştirmenin bizim olduğu, "on" deyip on bir ad saydığı ve Mâtürîdîler'in geçmediği dipnotta söylenir | Claude: sayı farkının nereden geldiği bir bakışta görünsün, kaynağın kaydı düşmesin |
| 2026-12-30 | Üç müellifin sayım cümlesi Arapçasıyla tablonun başında durur | Claude: 10, 5 ve 4'ün doğrudan delilidir; ayrı kutu sayfaya sığmıyordu |
| 2026-12-30 | İbn Hazm'ın Eş'arî'yi Mürcie'den sayması, Sübkî'nin itirazıyla birlikte verilir; Ebû Hanîfe'nin Mürcie'de anılması 8. bölüme kalır | Claude: tarafsızlık; ağır bir nispet açıklamasız verilmesin |
| 2026-12-30 | Kitap bekler, önce ortak `islami-kitap` skill'i geliştirilir. Skill değişikliği kullanıcı görmeden ana dala girmez | Kullanıcı kitaba şimdilik başlanmamasını, skill'in geliştirilmesini istedi; aynı skill'i öbür kitaplar da kullanıyor |
| 2026-12-30 | Derleme usulü ayrı dosyada durur; dört küçük parçası tek PR'da toplanır. Bu kitaba özel tercihler (yazı tipi, 17 × 24 cm, konu adları, yorumun sahibi) genel kural yapılmadı | Claude: usul başka konularda da işe yarasın; kullanıcıya dört kez değil bir kez onay sorulsun |
| 2026-12-30 | Yeni derleme boş iskeletle değil dolu bir örnek konuyla başlar: "Abdestte Niyet Şart mı?" | Claude: kural örneğinden daha kolay anlaşılır; boş iskelet ile örnek zamanla ayrışırdı |
| 2026-12-30 | Genel usulde izahın atıfları da dipnottadır ve tek defter tutulur; izahta her delilde önce onu getiren konuşur, sonra öbür taraf cevap verir. Bu kitabın izah düzeni (ayraçta atıf, iki defter) değişmez | Claude: yeni kitap bu kitabın özel ayarlarını taşımasın; son söz hep aynı tarafa düşmesin |
| 2026-12-30 | İki dilli kutusu olmayan bölüm, izahıyla birlikte tek onay birimidir; bu kitap da böyledir | Claude: yalnız izah onaylanınca TASLAK kalkıyordu; uzman ana metni okumadan kitap onaylı görünmesin |
| 2026-12-30 | Akıl haritası resim olarak eklenmez, kitabın içindeki listeden çizilir (`::: harita`); görünüşü bu kitabın haritasından alındı | Claude: eski yol ayrı program ve tarayıcı istiyordu, puntosu denemeyle bulunuyordu; şimdi yazı tipi ve boy künyeye uyuyor, haritanın dalı başlıktan ayrılırsa `denetle` söylüyor |
| 2026-12-31 | 2d ayrı PR ile gelir | PR 34, dördüncü parça yazılmadan ana dala alındı |
| 2026-12-31 | Dipnot denetimi yalnız `denetim/` defteri olan kitapta çalışır, hata değil uyarı verir; dipnotta kısa eser adı yeter | Claude: tek eserin tercümesinde dipnotların çoğu mütercim notudur, orada boşuna uyarı yağıyordu; bu kitabın dipnotları kısa adla yazıldı |
| 2026-12-31 | Kitabın kaynakları kitaba dönülünce gizli depoya alınır | Kullanıcı Drive'a yüklemeyi durdurdu. Claude: kitabın satılıp satılmayacağı belli değil, ama yeni sayfalara kalıcı bir yer gerekiyor |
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
| 2026-12-29 | Kitap 17 × 24 cm cilt boya geçirildi; üç ciltlik plan haritası çizilip gönderildi | ana oturum |
| 2026-12-29 | İlk izah yazıldı: "Beş Delil, İki Okuyuş" (iman, s. 4–9). İzahın kaynakları dipnota alındı; dizgi programının sayfa sonunda düşürdüğü bir dipnot ve satır sonunda bölünen kısaltmalar düzeltildi | ana oturum |
| 2026-12-29 | İzahın bağımsız denetimi: 25 bulgu, atıf ve sayfa hatası yok. Her bulgu kaynağından okunup metne işlendi (en önemlileri: Mâtürîdî'nin "iman ile İslâm dinde birdir" hükmü eklendi, İbnü's-Salâh'a eklenmiş "yalnız" sözü çıkarıldı) | denetim ayrı ajan, düzeltme ana oturum |
| 2026-12-29 | Tevbe 9/124 yeniden çevrildi, künyedeki meal satırı düzeltildi. İman konusu 44 sayfa olarak gönderildi (`Iman_Tam_7.pdf`; 131 dipnot, kayıp yok); Word ve e-kitap da hatasız çıkıyor | ana oturum |
| 2026-12-29 | 1. cildin ilk bölümü için otuza yakın eserin ilgili yerleri Şâmile'de okundu, bölüm 21 sayfa olarak planlandı. İlk sayfa (açılış) yazıldı, dizildi, Arapçası kaynağıyla harf harf karşılaştırıldı ve gönderildi | ana oturum |
| 2026-12-29 | 1. cildin 2. sayfası bitti: kısa giriş ve beş soruluk akıl haritası (beş soru, on dokuz madde; her maddenin kaynağı plan dosyasında). Baskı, Word ve telefon görüntüsüne bakıldı. Plan iki cilde çevrildi, yeni plan haritası gönderildi | ana oturum |
| 2026-12-29 | 1. cildin 3. sayfası bitti: "Mezhep Nedir?" (sözlük anlamı, Hattâb'ın tarifi Arapçasıyla, Karâfî'nin iki örneği, kavram kutusu; altı kaynak). Sayfaya sığması için metin kısaltıldı. 2. sayfadaki haritanın soruları başlıklarla aynı harf düzenine getirildi. Baskı, Word ve telefon görüntüsüne bakıldı; ortak dizgi betiği iman kitabında denendi, 44 sayfada fark yok | ana oturum |
| 2026-12-29 | 1. cildin 4. sayfası bitti: itikadda mezhep, Hatîb'in Kādî Abdülcebbâr hakkındaki sözü ve dokuz âlimlik çapraz tablo (on bir kaynak) | ana oturum |
| 2026-12-29 | 1. başlığın (s. 3–4) bağımsız denetimi: yanlış bilgi ya da yanlış nispet yok, 14 öneri. Her öneri kaynağından okunup işlendi (Karâfî'nin kuralı ona nispet edildi, vitir örneği düzeltildi, ictihad tanımına zan kaydı girdi, tablonun yalnız örnek olduğu söylendi, son paragrafa ikinci mezhepten örnek eklendi) | denetim ayrı ajan, düzeltme ana oturum |
| 2026-12-29 | 1. cildin 5. sayfası bitti: "Fırka Nedir, Nasıl Sayılır?" (sözlük anlamı, Tevbe 9/122, yasaklanan parçalanma, fırka ile furka). Kaynak defterindeki bütün alıntılar Şâmile sayfalarıyla makineyle karşılaştırıldı, uymayan yok; baskı, Word ve telefon görüntüsüne bakıldı. 4. ve 5. sayfa birlikte gönderildi | ana oturum |
| 2026-12-29 | 1. cildin 6. sayfası bitti: "Görüş mezhep, topluluk fırkadır" (Şehristânî'nin ölçüsü Arapçasıyla, Bağdâdî ve Şâtıbî). Şehristânî'nin cümlesindeki bir Şâmile dizgi hatası iki basılı neşirden düzeltildi; Lügatçeye "kelâm" eklendi. Kaynak defterinde uymayan alıntı yok (39 kayıt). Denetimde Word'ün ara başlık boyu hatalı çıktı, e-kitapta tarih bölünüyordu; ikisi de düzeltildi | ana oturum |
| 2026-12-29 | Sözlük kaynakları kuralı `klasik-tercume` skill'ine eklendi: kaynak listesi, karar sırası, *Kâmûs Tercümesi*'nde arama betiği. Kullanıcının verdiği hazır protokolden ham metin ayıklama, tek metin çıktısı ve bağlaç karşılıkları alındı. Ana dala girdi (PR #26) | ana oturum |
| 2026-12-29 | İlk yedi sayfanın Lügatçe tanımları bu sözlüklerle sınandı: "örfî hakikat" ve "hareke" düzeltildi, "Vaîdiyye" eklendi, dayanaklar kaynak defterine yazıldı | ana oturum |
| 2026-12-29 | 1. cildin 7. sayfası bitti: "Fırkaları ayıran dört ana konu" (dört satırlık tablo, üç dipnot). Kaynak defterindeki 64 kaydın hepsi kaynağıyla uyuşuyor; Şehristânî'nin iki cümlesindeki Şâmile dizgi hatası basılı neşirden düzeltildi. Denetimde Word tablosunun iki sayfaya bölündüğü görüldü, düzeltildi | ana oturum |
| 2026-12-29 | Doğruluk kuralları bu işe uyarlandı, "Doğrulanacaklar" listesi açıldı; kitabın metnine dokunulmadı | ana oturum |
| 2026-12-30 | 1. cildin 8. sayfası bitti: "Üç müellif, üç sayı: 10, 5, 4" (üç sütunlu, on satırlık tablo; başında üç müellifin Arapça cümlesi; üç dipnot). Üç sayım cümlesi basılı nüshaların taramasından gözle okundu, *el-Fasl*'ın IV. cüzü yalnız Şâmile'den. Kaynak defterinde 83 kayıt var, uymayan yok. Denemede art arda beş tireli satır, Word'de boş kalan sayfa ve telefonda ortalanmayan tercüme çıktı; üçü de düzeltildi. İlk yedi sayfa değişmedi | ana oturum |
| 2026-12-30 | Kitap kullanıcının sözüyle bekletildi, ortak `islami-kitap` skill'ine kaynak denetimi (`mukabele`) eklendi. Bu kitabın defterleri onunla sınandı: 1. ciltte 83, imanda 75 kayıttan uymayan yok; Şâmile'de bulunmayan beşi taramadan okunmuştu, makine onlara bakamadı. Denetim defterde gerçek eksik buldu ve tamamlandı: imanın kutularında anılıp kaydı tutulmamış üç kaynak (Ebû Dâvûd, nr. 4682; Eş'arî, *Makālât*, s. 138; Şehristânî, I, 141), eksik kesilmiş bir Beyhakî ve bir Bağdâdî alıntısı. Kitabın metnine dokunulmadı | ana oturum |
| 2026-12-30 | Skill'in 2. parçasının ilki (2a) yazıldı: derleme kitabın usulü (`derleme-kitap.md`). Usulü bilmeyen iki ajana aynı kitap isteği verilip eski ve yeni skill karşılaştırıldı; usulü okuyan ajan sayfa tahminli fihristi verip durdu, onaydan sonra tek sayfa yazıp durdu. Takıldığı sekiz yer tek tek sınandı, belge ona göre düzeltildi. Deneme bir kod açığı da gösterdi: `#` bölümü olmayan kitapta TASLAK işareti basılmıyordu; kapatıldı, 14 sınama eklendi. Kitabın metnine dokunulmadı | ana oturum; denemeler iki Sonnet ajanı |
| 2026-12-30 | Skill'in 2b parçası bitti: izahın, yorumun ve özetin biçimi, kitabın başında söylenecekler ve dolu örnek konu (dokuz sayfa, on beş kaynak). `kitap.py yeni <klasör> --tur derleme` yeni kitabı bu örnekle kurar. Örnek yazılırken onayda iki hata bulundu, giderildi: yalnız izah onaylanınca TASLAK kalkıyordu, onaylı konunun ardına yeni konu eklenince onay düşüyordu. Bağımsız denetimde ciddi bulgu çıkmadı; 8 orta, 17 küçük bulgu kaynağından sınanıp işlendi. Mukabelede 27 kayıt ve 6 kutu Şâmile'deki sayfasıyla aynı; basılı nüshalara bakılmadı. Bu kitabın metnine dokunulmadı | ana oturum; denetim ayrı ajan (`opus-danisman`) |
| 2026-12-30 | Skill'in 2c parçası bitti: akıl haritası kitabın içindeki listeden, kitabın yazı tipiyle çiziliyor (`::: harita`). PDF'e vektör, Word'e resim, e-kitaba ve web'e kutulu liste girer. Sayfaya sığmayan haritaya `yap` sığacağı boyu önerir, başlıklardan ayrılan dalı `denetle` söyler. Örnek konu haritayla on sayfa oldu. Bu kitabın 2. sayfası bir kopyada yeni yolla dizildi, düzeni aynı çıktı. Son denetimde iki dilli kutunun ardındaki haritaya yanlış öneri çıktığı görüldü, giderildi. 612 sınama geçiyor, 50'si haritanın; 6 numaralı PR ile birleşik hâlde 672. Bu kitabın metnine dokunulmadı | ana oturum |
| 2026-12-31 | Skill'in 2a, 2b ve 2c parçaları ana dala girdi (PR 34; kullanıcının hesabından birleştirildi). Birleşmiş ana dalda 612 sınamanın hepsi geçiyor. Drive'a yükleme durdurulduğu için kitabın oradaki kopyaları yereldekilerle karşılaştırıldı, eksik çıkmadı. Kitabın metnine dokunulmadı | ana oturum |
| 2026-12-31 | Skill'in 2d parçası bitti: `denetle` artık dipnotta ve kutunun altında yazılıp defterde kaydı olmayan yeri, söyleyeni yazılmamış nakli ve söyleyeni metinde anılmayan sözü bildiriyor. Ters sınamada örnek konu, 1. cilt ve imandaki 260 sayı tek tek bozuldu, 253'ü görüldü; kalan yedisi hadislerin bab numarasıdır. Tercüme kitaplarının (Mustasfâ, Cessâs) çıktısı değişmedi. 741 sınama geçiyor, 129'u yeni; 6 numaralı PR ile birleşik hâlde 801. Koda bağımsız bir denetçi bakmadı. Bu kitapta gerçek eksik çıktı: "Doğrulanacaklar"a yazıldı. Kitabın metnine dokunulmadı | ana oturum |

## Sıradaki adımlar
**Kitap kullanıcının sözüyle bekliyor:** 9. sayfaya kullanıcı söyleyince geçilir. O zamana kadar ortak `islami-kitap` skill'i geliştirilir, her turda bir parça:
- [x] 1 Kaynak denetimi (`kitap.py mukabele`): yazıldı, denendi, kullanıcının onayıyla ana dala alındı (PR 33)
- [ ] 2 Derleme kitap usulü (`islami-kitap/references/derleme-kitap.md`). Dört küçük parçası da yazıldı; ilk üçü 31 Aralık'ta ana dala girdi (PR 34). Dördüncüsü kendi taslak PR'ında kullanıcının onayını bekliyor:
  - [x] 2a Usulün gövdesi: yazmadan önce, konunun iskeleti, nakil ve denge, sayfa sayfa çalışma
  - [x] 2b İzahın, yorumun ve özetin biçimi; kitabın başında söylenecekler; yeni derlemenin başlayacağı küçük, kaynaklı bir örnek konu
  - [x] 2c Akıl haritası: kitabın içindeki listeden (`::: harita`) kitabın yazı tipiyle, siyah-beyaz çizilir; ayrı program istemez
  - [x] 2d Kaynak defteri dipnotlu kitapta da `denetle` ile sınanır: yazılan her yerin kaydı var mı, nakil söyleyenine nispet edilmiş mi
- [ ] 3 Satır düzeni: satır sonunda bölünmeyen tarih, sayfa ve "Ehl-i"; `satirdene.py` ile `wordpunto.py`. Başlamadan 6 numaralı PR'a bakılır: "(ö. 158/775)" gibi yerler orada artık bölünmüyor, aynı iş iki kez yapılmasın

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
- [x] 3a ek: Cilt boya geçildi: 17 × 24 cm, sert kapak, 11 punto (kullanıcı: "güzel olmuş")
- [ ] 3b İmanın sayfa sonları, sayfa sayfa: altı boş kalan 15 sayfa, bölünen 3 kutu, kutusundan ayrı kalan 7 giriş cümlesi. Kayan dipnot kalmadı (`dizgi_yama.py`). Taslak hâlindeki sayfa sonu düzenleyicisi: `sayfasonu.py` (yarım, çıktısı kullanılmaz). Ölçüm aracı: `olcu.py` (ikisi de Drive'daki iş klasöründe)
- [ ] 3c Satır sonları: paragrafın son satırında tek kalan kelime ya da hece (29 yer); başlıktaki dipnot numarasının sayfa üstündeki başlığa geçmesi
- [ ] 3d Mu'tezile haritası, kitabın yeni harita biçimiyle yeniden çizilir
- [ ] 4 Dil ve üslup okuması (`klasik-tercume/references/turkce-sinamasi.md`'ye göre)
- [ ] 5 Ön kısım: önsöz, kitabın usulü, kısaltmalar, yazım ve transkripsiyon
- [ ] 6 Hoca okuması
- [ ] İman yeniden dizilirken 1. cildin yenilikleri alınır: künyede `alt_baslik: "İkinci Cilt: Akaid"`, yeni `dizgi.py` ve `dizgi_yama.py`, kısa Arapça alıntının anlam satırları; düz ve koyu `###` başlık; Lügatçe'de "kelâm"; bütün Lügatçe tanımlarının sözlüklerle sınanması; Kaynakça'da Sübkî'nin künyesi "(2. baskı, Kahire: Dâru Hecer, 1413)", Şehristânî'ninki "thk. Abdülazîz Muhammed el-Vekîl (Kahire: Müessesetü'l-Halebî, 1387/1968)"

İmanın izahları (her turda biri; ilki örnektir, kalanı ikinci ciltte sırası gelince ya da kullanıcı isterse daha önce yazılır):
- [x] 1 İman nedir? — "Beş Delil, İki Okuyuş"
- [ ] 2 İman artar ve eksilir mi?
- [ ] 3 "İnşallah müminim" denir mi?
- [ ] 4 Karşı görüşler
- [ ] 5 Dört mezhep imamı
- [ ] 6 Selefin öbür âlimleri
- [ ] 7 Mâtürîdî
- [ ] 8 Eş'arî
- [ ] 9 Mukayese

1. cilt, Mezhepler Tarihi (her turda bir parça; bölüm uzunsa bölünür, sonunda haritası çizilir):
- [ ] 1 Mezhep, fırka, Ehl-i sünnet ne demek? (yaklaşık 21 sayfa, her sayfa bir parça)
  - [x] s. 1 Açılış: Eş'arî'nin sözü
  - [x] s. 2 Önce kelimeler: beş soruluk akıl haritası
  - [x] s. 3 Mezhep: gidilen yol, fıkıhtaki terim
  - [x] s. 4 Mezhep itikadda; bir âlim iki mezhep (tablo)
  - [x] 1. başlığın (s. 3–4) bağımsız denetimi
  - [x] s. 5 Fırka: sözlükte ve Kur'ân'da
  - [x] s. 6 Görüş mezhep, topluluk fırkadır
  - [x] s. 7 Fırkaları ayıran dört ana konu (tablo)
  - [x] s. 8 Üç müellif, üç sayı: 10, 5, 4 (tablo: Eş'arî, İbn Hazm, Şehristânî)
  - [ ] s. 9 Milel, nihal, makālât **(sıradaki parça)**; ardından 2. başlığın (s. 5–9) bağımsız denetimi
  - [ ] s. 10 Ehl-i kıble: kim bu ümmetten sayılır
  - [ ] s. 11 Bid'at ve bid'at ehli
  - [ ] s. 12 Sünnet ve cemâat (tablo: cemâatin beş anlamı)
  - [ ] s. 13 Adın ilk izleri: İbn Sîrîn ve dört imam
  - [ ] s. 14 Geniş ve dar anlam
  - [ ] s. 15 Ehl-i sünnet'e kimler girer, kolları; Mâtürîdî ve Eş'arî'nin kullanımı
  - [ ] s. 16 Bu adları kim koydu (tablo)
  - [ ] s. 17–20 Geniş izah
  - [ ] s. 21 Claude'un yorumu ve özet
  - [ ] Bölümün baştan sona okunması: önce bağımsız denetim, sonra (varsa) hoca
- [ ] 2 Yetmiş üç fırka hadisi
- [ ] 3 Kaynaklar ve nasıl okunmalı
- [ ] 4 Zaman çizelgesi (h. 11–333)
- [ ] 5 İlk ihtilaflar
- [ ] 6 Hâricîler
- [ ] 7 Şîa
- [ ] 8 Mürcie
- [ ] 9 Kaderiyye, Cebriyye, Cehmiyye
- [ ] 10 Mu'tezile
- [ ] 11 Müşebbihe ve Kerrâmiyye
- [ ] 12 Selef, ehl-i hadis ve dört imam
- [ ] 13 Mâtürîdîlik
- [ ] 14 Eş'arîlik
- [ ] 15 Ehl-i sünnet'in birleştiği esaslar
- [ ] 16 Mâtürîdî–Eş'arî farkları ve "kim, hangi soruda, nerede durur" haritası

Ardından:
- [ ] 2. cilt, Akaid: kalan on üç konu, aynı usulle

## Açık sorular
- Satılacak mı, iç baskı renkli mi? (varsayılan: siyah-beyaz)
- Numuneyi hangi hoca okuyacak? Ona sorulacak dört tereddüt `tercume-notlari.md`'de (Drive'daki iş klasörü)
- Kitabın adı, hazırlayan adı
- 2. cilt 630–840 sayfayı bulabilir. Tek kitap mı olsun, iki kitaba mı bölünsün? Yazı ilerleyince sorulur
- İzahların uzunluğu: ilk örnek (yaklaşık 1.450 kelime, beş buçuk sayfa) gönderildi, itiraz gelmedi; aynı ölçüyle sürüyor
- 1. bölüm bitip üslup oturunca parça bir sayfadan bir başlığa (3–5 sayfa) büyüsün mü? Önerildi; bölüm sonunda sorulur

## Elle kontroller
