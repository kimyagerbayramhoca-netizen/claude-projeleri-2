---
name: klasik-tercume
description: "Klasik Arapça eserlerin (tefsir, hadis şerhi, fıkıh, usûl, kelâm, nahiv, belâgat; matn, şerh, hâşiye) Türkçeye tercüme usulü. İki yayımlanmış tercümenin incelemesinden çıkarıldı: TYEK Keşşâf Tefsiri (6 cilt) ve Yunus Apaydın'ın Gazâlî, el-Mustasfâ tercümesi (2 cilt). Kapsam: sabit kalıplar, parantez düzeni, terimlerin korunması, şahit şiir, kıraat ve i'rab, âyet meali, kişi ve hadis gösterimi, dipnot türleri, mezhebî ifadenin yumuşatılmaması, itiraz-cevap düzeni, müellifin sesi, ihtimal kipleri ve hatalardan çıkarılmış kontrol listesi. Kullanıcı Arapça bir metni 'çevir', 'tercüme et', 'Türkçeye aktar', 'mealini çıkar' dediğinde ya da bir tercümeyi kontrol etmek, düzeltmek, redakte etmek, tercüme notu yazmak istediğinde kullan. islami-kitap'ın iki dilli ve ağır metin hattında tercümenin kendisini bu skill yönetir."
---

# Klasik Arapça → Türkçe tercüme usulü

Bu skill tercümenin **nasıl yazılacağını** söyler: kalıplar, parantezler, terimler, notlar. Kitabın dizgisi ve iki dilli basımı `islami-kitap` skill'indedir (`::: paralel`, `{lugat:}`, `{ar:}`, `{tereddut:}`). Ağır metnin kademeleri `islami-kitap/references/agir-metin.md`'dedir: tahlil, lafzî tercüme, Türkçeleştirme, şerhle sınama, tarama, bağımsız denetim. Üçü birlikte kullanılır. Bu skill o kademelerin "Türkçeleştir" ve "dipnotla" adımlarını ayrıntılandırır.

Kaynaklar: (1) Zemahşerî, *el-Keşşâf* tercümesi (TYEK, Metin-Çeviri, editör Murat Sülün, 18 mütercim): tefsir, i'rab, kıraat, şiir; bulgular `references/kessaf-incelemesi.md`. (2) Gazâlî, *el-Mustasfâ* tercümesi (Yunus Apaydın, Rey Yayıncılık 1994, tek mütercim): usûl, kelâm, mantık; itiraz-cevap, müellifin sesi, terim politikası; bulgular `references/mustasfa-incelemesi.md`. Kalıp ve terim tablosu `references/kalip-ve-terim-tablosu.md`'dedir. Terimlerin makine denetimi için `islami-kitap/assets/sozluk/tefsir.yaml` hazırlandı, `usul.yaml` ve `kaliplar.yaml` Müstasfâ'dan çıkan terim ve kiplerle genişletildi. Künyede `sozluk: [tefsir, belagat]` ya da `sozluk: [usul, mantik, kelam]` gibi seçilir.

## Ne zaman, hangi dosya

| İş | Oku |
|---|---|
| Her tercüme işi | Bu dosya, sonra `references/kalip-ve-terim-tablosu.md` |
| Tefsir, i'rab, kıraat, şahit şiir içeren metin | Ayrıca `references/kessaf-incelemesi.md` § Örnek karşılaştırmalar |
| Kitap olarak basılacak tercüme | `islami-kitap` SKILL.md § Klasik eser tercümesi |
| Akaid, kelâm, fıkıh, usûl, mantık, belâgat metni | Ayrıca `islami-kitap/references/agir-metin.md` ve `references/mustasfa-incelemesi.md` |
| Başkasının tercümesini kontrol | Bu dosya § Kontrol listesi, iki incelemenin § Görülen hatalar tabloları |

## 1. Temel ilkeler

1. **Hiçbir şey atlanmaz.** Editörün ilk ilkesi şudur: "Keşşâf metnindeki her şey Türkçeye aktarılmıştır." Tekrar, dua, sert ifade, rivayet zinciri, şiir de bu kurala girer. Özetleme ancak kullanıcı isterse yapılır, o zaman da "özet" diye açıkça yazılır.
2. **Anlam birimi Türkçenin söz dizimiyle kurulur.** Keşşâf mütercimleri Arapça cümleyi bölüp sırasını değiştirir. Sebep-sonuç sırası Türkçede doğal olana çevrilir (Bakara 7, [184]). Ama paragraf, Arapçadaki paragrafla **eşli** kalır. Paragraflar `[n]` ile numaralanır ve iki yüzde aynı numarayı taşır. Keşşâf'ta tercüme ayrıca Türkçe meale göre sıralanmıştır. Bu, Arapçayla karşılaştırmayı zorlaştırır. Bizde lemma sırası Arapçayı izler; meal sırası farklıysa bunu dipnotta söyle.
3. **Müellifin sesi korunur, mütercimin sesi ayrılır.** Metne giren her ekleme işaretlenir (§ 2). Mütercimin ve editörün bilgisi dipnota gider: `/ çev.` mütercimin, `/ ed.` editörün notudur.
4. **Mezhebî görüş yumuşatılmaz, metne de eklenmez.** Müellifin "hak ehlinden bir adam" (`رجل من أهل الحق`) dediği yere "Ehl-i Adl ve't-Tevhid'den biri" yazılmaz (Keşşâf, Sâd 38/21-25); mezhep bilgisi gerekiyorsa dipnota. Mu'tezilî te'vil (Bakara 7'de hatmın mecaz olduğu), sert nitelemeler (Mücbire, Haşviyye, "semer vurulmuş eşekler" beyti, A'râf 143) aynen çevrilir. Kime işaret ettiği dipnotta açılır. Köşelide sözlük tanımı verilmez: Keşşâf'ta "[Allah Teâlâ'yı yarattıklarına benzeten] Müşebbihe ile [… ilahî cebir altında olduğunu söyleyen] Mücbire" (Yûnus 10/26) okura kenarda kalmış iki fırka sandırır; müellif bu adlarla rü'yeti kabul eden Ehl-i Sünnet'i kasteder, neşrin notu da bunu söyler. Sahabeye ta'rîz de (Hûd 11/107: Abdullah b. Amr'ın "iki kılıcı") aynen çevrilir. Karşı görüş gerekiyorsa **dipnotta, kaynağıyla** verilir (İbnü'l-Münîr, *el-İntisâf*; Tîbî, *Fütûhu'l-gayb*). Mütercim taraf tutmaz. Hüküm cümlesi yazmaz ("bu görüş bâtıldır" denmez), bağlamı anlatır ("Müfessir burada … Mu'tezile'yi kastetmektedir"). Müellifi övmez de ("güzel bir kelime oyunu", "Allah bunlardan tevfikini esirgiyor demek ki! / ed." türü notlar yazılmaz).
5. **Hâşiyeyle tercüme edilir.** Keşşâf tercümesinde metin kurulurken de çevrilirken de Tîbî'nin *Fütûhu'l-gayb* hâşiyesi kullanılmıştır. Köşeli açıklamaların çoğu ona dayanır. Ama adı cilt başına ancak 5-15 notta anılır ("(Tıybî'den) / ed."); eklemelerin çoğu atıfsızdır. Bunu taklit etme: dayandığın şerhi `tercume-notlari.md`'ye Şâmile linkiyle yaz (agir-metin.md § 5).
6. **Metin tashihi notsuz yapılmaz.** Neşirde düşmüş bir edat ya da dizgi hatası anlamı bozuyorsa düzeltilerek çevrilir, ama düzeltme dipnotta gerekçesiyle gösterilir. Müstasfâ'da "mimmâ yestakıllü'l-aklu" (olumsuzluk düşmüş) Apaydın'da sessizce düzeltilmiş; bizim denememizde (`ornek-cikti/mustasfa/`) dipnotla.
7. **Esas neşir ve sayfası verilir.** İki dilli değilse her paragrafın ya da sayfanın neşirdeki yeri kenarda ya da köşelide gösterilir: Apaydın "(I, 284)" diye Bulak sayfasını verir. Okur her yerde aslına dönebilmeli.

## 2. İşaret sistemi (tek sistem seç, künyede beyan et)

Keşşâf'ta ciltten cilde ve mütercimden mütercime işaret düzeni kaymıştır. 1. ciltte anlam köşeli parantezde verilir: `sâle bi-hi'l-vâdî [Vadi sel olup onu götürdü]`. 6. ciltte aynı iş yuvarlak parantezle yapılır: `hüve Zeydün muntalıkun (Durum şu ki, Zeyd yola koyulmuştur.)`. Eklemeler de 6. ciltte yer yer yuvarlak paranteze girer: "Fasih Arapça(da makul olan)". Okuyucu neyin müellife ait olduğunu bu yüzden her yerde ayırt edemez. **Bizde tek sistem vardır.** Kitabın "Bu kitap hakkında" kısmında da yazılır.

| İşaret | Ne için | Örnek |
|---|---|---|
| `[ … ]` | Arapçada olmayan, anlamı tamamlamak için mütercimin eklediği söz: takdir edilen öğe, zamir mercii, kısa bağlam | "Bu sebeple, [sûrelerin başına da] Besmele yazılmıştır." |
| `[i] [ii]`, `[İkinci olarak]` | Müellifin "ve yecûzu …", "ev …" ile sıraladığı vecihleri numaralamak | Bakara 7: `[i] İsti'âre olduğu düşünülürse … [ii] Temsil olduğu düşünülürse …` |
| `( … )` | Metindeki kelimenin terim adı, aslı ya da tek kelimelik eşi | "mecazın her iki türü (isti'âre ve temsîl)" |
| *italik* + `[anlam]` | Örnek olarak getirilen Arapça söz, deyim, okunuş. Transkripsiyonla yazılır, anlam köşelide verilir | *ke-mâ tedînu tüdân* [Ne ekersen onu biçersin] |
| `[Mot-a-mot: …]` / `[Lafzen: …]` | Serbest karşılık verildiyse kelimesi kelimesine anlam | Fâtiha [45] |
| `- … -` | Arapçadaki ara söz (cümle-i mu'tarıza), Türkçede de araya girer | "o -Allah izzetini daim eylesin- huzurunda" |
| `x / y` | Bir kelimenin iki karşılığı, terim ve Türkçesi | "ümmü'l-Kur'ân / Kur'ân'ın özü", "Kenz / Hazine". Seyrek kullan |

Keşşâf dizgisinde köşeli parantez içindeki eklemeler **bir punto küçük** dizilmiştir. Kalıp kelimeleri ("Şayet", "dersen, şöyle derim:") ise **kalındır**. Okuyucu müellifin sözünü göz ucuyla ayırır. Word ya da PDF hazırlarken bu iki uygulama izlenebilir.

`islami-kitap`'ta yazarken: Arapça kelime `{ar:…}`, terim `{lugat:terim|anlam}`, emin olmadığın yer `{tereddut:…}`.

## 3. Sabit kalıplar

Keşşâf mütercimleri aşağıdaki kalıpları 18 mütercim ve 6 cilt boyunca **aynı** karşılıkla verir. "Şayet … dersen, şöyle derim" kalıbı her ciltte 300-500 kez geçer. Tutarlılık okuyucuya metnin yapısını gösterir. Bu yüzden kitap boyunca tek karşılıkta kal. Tam liste `references/kalip-ve-terim-tablosu.md`'dedir:

- `فإن قلت … قلت` → **Şayet "…?" dersen, şöyle derim: …** (Soru tırnak içinde, soru işaretiyle.)
- `قيل` → **denilmiştir / … da söylenmiştir / bir görüşe göre**. Zayıflık bildiriyorsa bunu koru (agir-metin.md § Tercih kalıplarının ağırlığı).
- `قُرئ` / `وقرأ فلان` → **… şeklinde (de) okunmuştur** / **Falan … şeklinde okumuştur.** Okunuş transkripsiyonla yazılır; gerekiyorsa Arap harfiyle de verilir.
- `رُوي` → **rivayet edilir / rivayete göre**. `وعن فلان` → **Falandan (rivayet edildiğine göre)**.
- `والمعنى` / `يعني` / `أي` → **yani / mâna şudur / demektir**.
- `كأنه قيل` → **sanki "…" denilmiştir**.
- `ونظيره` / `ومنه قوله` → **benzeri … / şairin şu sözü de bu kabildendir:**
- Nakil fiilleri tek karşılıkla ve aynı ağırlıkla: `حكى` → **nakletmiştir** (Sîbeveyhi Araplardan bir *söz* nakleder, "görüş" değil); `أورد` → **getirir, aktarır** ("uydurur" değil; Yûsuf 12/24'te "Haşvîlerin … uydurmalarıdır" polemiği bir derece sertleştirmiş); `زعم` → **iddia etmiştir**.
- `عن رسول الله ﷺ: من قرأ سورة كذا…` (sûre sonu fazilet hadisi) → aynen çevrilir. Kaynağı köşelide verilir; zayıf ya da uydurma olduğu bilinen rivayete dipnot düşülür. Keşşâf tercümesi bu hadislerin hiçbirine zayıflık notu koymamıştır (c6'da ~60 kez); biz koyarız, hükmü hadis âliminin eserinden (Zeylaî, *Tahrîcu'l-ehâdîs*; İbn Hacer, *el-Kâfi'ş-şâf*) naklen.

### 3.1 Usûl, kelâm ve şerh metninde (Müstasfâ'dan)

- `فإن قيل … قلنا` → **Denirse ki: … / Deriz ki: …** (ya da *Denilirse: … Deriz ki: …*; kitap boyunca biri). İkisi de ayrı satırda başlar (kalın olabilir); itiraz uzunsa tırnaksız blok. Müstasfâ tercümesi bu kalıbı iki ciltte 300'ü aşkın kez aynı verir; ama girişte bir itirazı "… söylenebilir. Buna cevap olarak deriz ki" diye düz cümleye çevirmiştir. İtiraz her yerde hasmın sözü olarak kalır.
- İç içe itirazlar: `فإن قيل … قلنا … فإن قيل …` zincirinde ikinci ve sonraki cevaplar da "Deriz ki:" ile; gerekirse `[1.]` `[2.]` diye numaralanır. "Sizin bu konudaki görüşünüz nedir?" (فماذا ترون) gibi soru kalıpları aynen.
- `اعلم` → **Bil ki / Bilesin ki**; `ولا يخفى عليك` → **Şu da sana gizli değildir ki**; `أعني` → **kastediyorum / yani**; `قد عرفت` → **öğrendin**. Hitap ve birinci şahıs müellifin ders veren sesidir, atılmaz. (Müstasfâ'nın girişinde atılmış, kitabın kalanında 36 kez korunmuş.)
- **Müellifin görüşü görünür olmalı:** `المختار`, `والمختار عندنا`, `الصحيح عندنا` → **bizim tercih ettiğimiz / bize göre doğrusu**. Öznesiz "tercihe şayan olan görüş" yazılmaz (Müstasfâ 2. ciltte 18 kez); okur görüşün Gazâlî'nin mi başkasının mı olduğunu ayırt edemez.
- **İhtimal kipleri aynı ağırlıkla:** `انقدح` → **akla yatkın görünür / zihinde belirir**; `لا يبعد` → **uzak değildir / yadırganmaz**; `يحتمل` → **ihtimali vardır**; `يجوز أن يقول قائل` → **birinin şöyle demesi mümkündür**. Müstasfâ'da `وانقدح اعتبارها باعتبار ثلاثة أوصاف` "dikkate alınacağı hususu üç vasfın dikkate alınması sebebiyledir" diye kesin hükme dönmüş; Gazâlî ise meseleyi hemen ardından "ictihad mahalli" diye açık bırakır.
- **Kısa adlar açılır:** Gazâlî'nin "el-Kādî"si Bâkıllânî'dir; Müstasfâ tercümesinde yalnız "Kadı" (yargıç kadıyla aynı yazılış) ve açılımı tek bir dipnotta. İlk geçişte köşelide açılır: "Kādî [Ebû Bekir el-Bâkıllânî (ö. 403/1013)]". "el-Üstâz" (İsferâyînî), "eş-Şeyh" (Eş'arî), "İmâmü'l-Haremeyn" de böyle.
- Başlıksız `مسألة`'ya konu cümlesi eklenebilir (Müstasfâ'nın iyi uygulaması); mütercim başlığı olduğu için köşelide: "Mesele [Nimet verene şükür aklen vâcib midir?]".

## 4. Terimler

- **Nahiv, sarf, belâgat, kıraat terimleri Türkçeleştirilmez.** Keşşâf'ta "özne" ya da "yüklem" hiç geçmez. Şu terimler aynen kalır: hazf, takdir, taalluk, mübtedâ, haber, hâl, temyiz, bedel, sıfat, mef'ûlün bih / leh / fîh, ism-i fâil, izafet, nekre, ma'rife, merfû', mansûb, mecrûr, isti'âre, temsîl, tahyîl, kinâye, iltifat, müşâkele, tağlîb. Okuyucunun bilmeyebileceği terimin ilk geçişinde kısa açıklama yuvarlak paranteze girer: "müşâkele (lafız benzerliği)". Sonra yalnız terim kullanılır. Türkçe fiil kullanılabilir: "öne alınmıştır", "hazfedilmiştir", "atfedilmiştir".
- **Bir terim kitap boyunca tek karşılıkla verilir.** Keşşâf'ta `ضمير الشأن` 2-4. ciltlerde "durum zamiri", 2., 3. ve 5. ciltlerde "şan zamiri", 6. ciltte "durum (şan) zamiri" ve "zamir-i şe'n" olarak geçer: aynı terim için dört karşılık. `kitap.py tahlil` bu tutarsızlığı yakalar. Kitabın kendi tercihleri `sozluk.yaml`'a yazılır.
- **Yeni Türkçe kelime uydurulmaz, çağrışım kontrol edilir.** Müstasfâ tercümesinde *bâis* için "iç-itken", "içsevkedici", "iç yönlendirici"; *tevkîf* için "üstbildirim" ve "bildirme"; *araz* için "ilinek" geçer. *İstismâr* ("hüküm devşirme") "istismar metodu", *nazm* (sözün dizilişi) "nazım" olmuştur; ikisi de çağdaş Türkçede yanlış çağrışım taşır. Terim korunur, ilk geçişte açıklanır: "istismâr (hükmü delilden devşirme)".
- **Bağlama göre değişen kelime** (terim değil, terim gibi duran) sözlükte `belirsiz: true` ile birden çok karşılıkla tutulur, her karar `tercume-notlari.md`'ye yazılır. Apaydın'ın önsözde saydığı üç örnek: *şübhe* (Gazâlî'de "karşı tarafın yetersiz delili": "muhaliflerin gerekçeleri" ya da "şüpheleri"), *teabbüd* ("mükellef tutmak, emretmek" ya da aynen), *meslek* ("yol, yöntem").
- **Kelâm ve mantık terimi alanın sözlüğüyle sınanır.** Müstasfâ'da `قائمة بالمحل` (arazın bir mahalde bulunması) "yer kaplaması" diye çevrilmiş; yer kaplamak (tehayyüz) cevherin vasfıdır, cümle araz-cevher ayrımını tersine çevirir. `كلام`, `مقدمة`, `نتيجة` gibi kelimeler mantık bölümünde terim, başka yerde sıradan kelimedir.
- **Edatın görevi anlamı kurar.** `من` beyân mı teb'îz mi? Müstasfâ'da `ما تشترط فيه الحياة من العلم والإرادة…` beyân okunmamış, ilim ve irade "şart" sanılmıştır. Tahlil kademesinde (agir-metin.md) `من`, `ما`, `أو`, `الواو` not edilir.
- **Harf adları büyük harfle yazılır:** Bâ, Lâm, Elif, Hemze, Kâf, Vav, Fâ, Nûn ("izafet Lâm'ı", "atıf Vav'ı").
- **Müellifin terimi müellifin terimiyle çevrilir.** Zemahşerî Mâide 5/64'te `غل اليد وبسطها مجاز عن البخل والجود` der ve bütün bahsi "beyan ilmi"ne bağlar; Keşşâf tercümesi "kinayedir" demiştir. Sonraki belâgat bu türü kinâye sayar; ayrım gerekiyorsa dipnotta söylenir, metinde müellifin kelimesi kalır.
- **Kitap adı, lakap ya da ıstılah olabilecek kalıp düz çevrilmez.** `وجل صاحب الجمل` (A'râf 7/143) Keşşâf'ta "Şu cümlelerin sahibi bile" olmuştur; Tîbî bunu *el-Cümel* adlı bir Mu'tezile kitabının yazarı ya da "akıl sahibi" diye açıklar. Şerhe bakılır, karar dipnotta söylenir.
- **Somut ad sözlükle sınanır:** `كف` "el, avuç"tur; Keşşâf'ta (Yûsuf 12/24) "omuz" olmuştur. Keşşâf'ın beş cildinde aynı tür hata: `سرادق` (çadır çiti) "sur", `قراد` (kene) "balıkçıl", `الفحولة` (damızlık) "yavrular", `شفته العليا` "ön dudak". Uzuv, giysi, eşya, hayvan, yapı adlarında çağdaş karşılık ya da Batılı ad da seçilmez: `سراويل` "pantolon" değil "şalvar"; `نادي القوم` "kulüp" değil "meclis"; `المشترى، الزهرة، المريخ، سهيل` "Jüpiter, Venüs, Mars, Canopus" değil Müşterî, Zühre, Merih, Süheyl.
- **Nahiv terimi Türkçe bir dilbilgisi kelimesiyle değiştirilmez:** Sâffât 37/96'da bütün tartışma `ما`nın mevsûle mi masdariyye mi olduğu üzerinedir; Keşşâf tercümesi `موصولة`yı beş kez "bağlaç" diye çevirmiş, tartışma okunmaz hâle gelmiştir. "Mevsûl (ism-i mevsûl)".
- **Terim olmayan yerde terim kullanma.** `حقيقة` her yerde "hakikat" değildir. `خبر` her yerde "haber" (yüklem) değildir; "rivayet" de olabilir. Sözlükte bu türler `belirsiz: true` işaretlidir.

## 5. Âyet, hadis, kişi, şiir

- **Tefsir edilen âyet (lemma):** numaralı ve kalın meal satırı olarak verilir, açıklama ardından `[n]` paragraflarında gelir. **Meal, tefsirin okumasına uygun yapılır.** İhlâs 1'de Zemahşerî *hüve*'yi zamîr-i şe'n sayar, meal de "De ki: Şu; Allah, tektir." olur. Âyet mealleri Keşşâf'ta tek elden, editör tarafından yapılmıştır; üslup birliği böyle sağlanmıştır. Meal tercümenin geri kalanından ayrı bir kararla yapılır, bunu notlara yaz. `islami-kitap`'ta âyetin Arapçası `::: ayet` ile otomatik gelir. Meal tefsire göre yapılacaksa kutuya kendin yaz. Meal tefsirin mezhebî te'viline göre kurulduysa (Keşşâf, Kıyâme 75/23: "(Alacakları mükâfatı bekleyerek) Rablerine bakmaktadır") bunu ilk geçişte dipnotla söyle; okuyucu mealin lafzî olmadığını bilmeli (Yûnus 10/26'da "hem de fazlasıyla" ziyâdeyi tefaddule bağlar, rü'yet okumasını kapatır). **Bir âyet kitap boyunca tek mealle anılır;** iç atıfta da (Keşşâf'ta En'âm 6/103 bir yerde "algılayamaz", A'râf tefsirinde "idrak edemez").
- **İstişhâd âyeti:** meali tırnakta, yeri köşelide verilir: "Ben, asla kullara zulmedici değilimdir." [Kāf 50/29]. Tartışma lafız üzerindeyse âyetin o parçası Arapçasıyla da verilir.
- **Hadis:** kaynağı metin içinde köşelide verilir: [Buhârî, "Tefsîr", 59; Müslim, "Fedâil", 40]. Keşşâf'ta Kütüb-i Tis'a'da bulunamayana 1. ciltte [KT.b] konmuş, 2. ciltten sonra bundan vazgeçilmiştir (tr2 S.16 notu). Bizde bulunamayan hadis işaretsiz bırakılmaz. Ya kaynağı yazılır ya da dipnotta "tespit edilemedi" denir (islami-kitap § İçerik kuralları). Müellif rivayetin sıhhatinden şüphe ediyorsa ("sahihse…") bu cümle aynen çevrilir. Müellif bir hadisi uydurma sayıyor ama hadis muteber kaynaktaysa (Yûnus 10/26: `بحديث مرقوع`, hadis Müslim'de Suheyb'den) bu dipnotta yeriyle söylenir; neşirdeki İbn Hacer notu (*el-Kâfi'ş-şâf*) çoğu zaman hazırdır.
- **Kişi:** meşhur adıyla ve ilk anışta vefat tarihiyle yazılır (kısa adlar ve lakaplar için § 3.1): Hasan-ı Basrî (ö. 110/728) (yazım kılavuzundaki biçim; Keşşâf "[v.110/728]" yazar). Keşşâf bunu her anışta tekrarlar ve okumayı yorar. Bizde bölümde ilk anış yeter. Nakleden ile söyleyen ayrılır: "Halil b. Ahmed'in bir Araptan naklettiği söz". Saygı ifadeleri `islami-kitap`'taki kısaltmalarla yazılır ({sav}, {ra}, {rh}…). Keşşâf'ta "(s.a.)", "Aleyhisselâm", "(a.s.)" ve "Rahimehullāh" mütercime göre değişir. Müstasfâ tercümesi bu dua cümlelerini çoğunlukla atmış, "Resûlullah ﷺ"ı "Hz. Peygamber" yapmıştır. Bizde atılmaz; biçim künyeden tek elden gelir.
- **Şahit şiir:** Keşşâf'ın Türkçe yüzünde beytin yalnız anlamı vardır, okuyucu Arapçasına karşı sayfadan bakar. Tek sütunlu çıktıda (Word, EPUB, web) delil böyle kaybolur. Bizde istişhâd noktası lafızdaysa o kelime `{ar:…}` ya da transkripsiyonla bırakılır (agir-metin.md § Şevâhid). Diğer kurallar Keşşâf'taki gibidir:
  - beyit girintili ve iki satır yazılır;
  - müellif tek mısra getirdiyse eksik mısra köşelide tamamlanır: `[Sabaha kadar kalmaya karar verdim ben!]`;
  - şair biliniyorsa adı verilir;
  - şiir müellifinse dipnotta söylenir ("Zemahşerî'nin kendisi. / çev.");
  - istişhâd noktası bir cümleyle açıklanır: "Şair burada *lem era* ifadesini hazfetmiştir";
  - müellifin açıkladığı kelime beyitte **aynı karşılıkla** ve transkripsiyonla geçer. Keşşâf'ta Hûd 11/106'da *zefîr* "nefes verme", *şehîk* "nefes alma" diye açıklanır, Şemmâh'ın beytinde ise "hırlama … kükreme" olur; Yûsuf 12/24'te *hemme* "yöneldi, karar verdi" iken beyitte *hememtü* "istedim" olur. Okur delili göremez;
  - şiir müellifinse ve müellif bunu gizliyorsa ("bir şair", `بعض العدلية`) not kaynağıyla yazılır, karşı şiir varsa (İbnü'l-Münîr) o da anılır.
- **Kıraat:** okuyan imam adıyla (ve vefat tarihiyle) yazılır. Okunuş transkripsiyonla, gerekirse Arap harfiyle verilir. Müellifin esas aldığı okuyuş Hafs rivayetinden farklıysa editör notu düşülür: "Âsım'ın râvisi Hafs'tan naklen genelde okunan budur; müfessirin esas aldığı ise … / ed."

## 6. Dipnotlar

| İmza | Kimin | Ne için (Keşşâf'taki örneklerden) |
|---|---|---|
| `/ çev.` | Mütercim | Atıfın kime olduğu ("Zemahşerî'nin kendisi"), müellifin işaret ettiği yer ("Sûrenin bitiminde rivayet edeceği hadisi kastediyor"), şiirin aslı (tenvinli okunuş), çeviri tercihi |
| `/ ed.` | Editör / redaktör | Kıraat farkı (Hafs ile müellifin okuyuşu), tarihî düzeltme ("Mûsâ Mısır'a hâkim olmamıştır"), içerik düzeltmesi ("Bütün Kur'ân'a değil, 1/3'üne"), mezhebî bağlam ("Ehl-i Adl ve't-Tevhid olan Mu'tezile'yi methetmektedir"), ta'rîz tespiti ("Tarikat erbabına ve Ehl-i Sünnet'e tariz"), terim açıklaması (kefâet, vâcibu'l-vücûd), yazma nüsha farkı, iç atıf ("Bkz. … hk.") |

Kurallar:
- Dipnot bilgi verir, hüküm vermez. Keşşâf editörünün "Halku'l-Kur'ân meselesindeki tartışmaları hatırlayalım" türü imalı notları yerine bağlamı açıkça ve kaynağıyla yaz.
- Keşşâf'ta "/ ed." notu 1. ciltte 22, 6. ciltte 604 kezdir. Not yoğunluğu kitap boyunca değişmemeli. Hangi tür yerlere not düşüleceğine işin başında karar ver ve `tercume-notlari.md`'ye yaz.
- Notta da nakleden ile söyleyen ayrılır, kaynak (eser, cilt, sayfa, Şâmile linki) yazılır.
- **Önce neşrin kendi notlarına bak.** Şâmile'deki Keşşâf neşrinde İbnü'l-Münîr (*el-İntisâf*), İbn Hacer (*el-Kâfi'ş-şâf*), şevâhid şerhi ve "(ع)" imzalı açıklamalar sayfa altında durur: kimin kastedildiği, hadisin yeri, beytin sahibi çoğu zaman oradadır. Keşşâf tercümesi bunları altı ciltte de neredeyse hiç kullanmamıştır (incelenen 24 pasajda birkaç istisna).
- Not müellifin polemiğini sürdürmez, övmez, kınamaz. Ta'rîz notu ta'rîzi açıklar ve rivayetin durumunu verir (Hûd 11/107: Bezzâr'daki rivayet "yani muvahhidlerden" kaydıyla gelir).

## 7. Kontrol listesi (teslimden önce)

Keşşâf ve Müstasfâ tercümelerinde görülen hata türlerinden çıkarılmıştır (ayrıntı ve sayfalar iki incelemenin § Görülen hatalar tablolarında):

1. **Eş yazımlı kelime:** "عصابة" "sarık, baş bağı" anlamındayken "topluluk" diye çevrilmiş (Bakara 7, [183]). Vezin ya da örnek listesindeki kelimeler bağlama göre tek tek sınanır.
2. **Metin çıkarımı artığı tercüme hatası sanılmasın:** PDF'ten `pdftotext` ile alınan metinde kalın yazılar iki kez çıkabilir (Keşşâf 1. cilt, s. 68-70: "derim derim" yalnız çıkarılan metinde var, basılı sayfada yok). Hata bildirmeden önce sayfanın görüntüsüne bak (Read, `pages`).
3. **İmla birliği:** Buhârî/Buhārî, mansub/mansūb, Musa/Mûsâ, İbn Abbas/İbn Abbâs, Ğâfir/Gâfir aynı ciltte karışmıştır. `kitap.py denetle` yazım birliğini listeler; tek sistem seçilir.
4. **İşaret birliği:** köşeli ve yuvarlak parantez § 2'deki işe mi yarıyor? Ekleme yuvarlak paranteze kaçmış mı?
5. **Atlanmış cümle yok:** her `[n]` paragrafındaki cümle sayısı Arapçayla kabaca karşılaştırılır. Dua ve tekrarlar da sayılır.
6. **Kalıp birliği:** § 3'teki kalıplar her yerde aynı karşılıkla mı verilmiş?
7. **Terim birliği:** `kitap.py tahlil` → ✗ ve "Terim tutarlılığı" satırları.
8. **Hüküm cümlesi:** her paragrafta müellifin vardığı hükmü taşıyan kısa cümle (`فورد على ما كانوا يعتقدون`, `وليس بذاك`, `والصحيح`) Arapçayla ayrıca karşılaştırıldı mı? Keşşâf'ta Bakara 2/275'te "âyet onların inancına göre vârid oldu" hükmü bir kelime tarihine dönmüş. Zaman ve kip (`ما ستسره` "ileride gizleyeceğin", Tâhâ 20/7'de geçmiş zaman olmuş) korunmuş mu? Aynı pasajda birden çok rivayet varsa her biri kendi atfıyla mı (Kalem 68/42'de ikinci hadisin yerine ilki tekrar edilmiş)?
9. **Müellife yükleme:** köşeli eklemeler müellifin söylemediği bir görüşü ona söyletiyor mu? Her ekleme şerhte karşılığını bulmalı.
10. **Mezhebî ifade:** yumuşatılmış ya da sertleştirilmiş yer var mı? Kime işaret ettiği dipnotta açık mı (köşelide sözlük tanımı değil)? Notların sesi tarafsız mı?
11. **Hadis ve kişi:** her hadisin kaynağı ya da "tespit edilemedi" notu, her kişinin ilk anışında vefat tarihi var mı?
12. **Şiir:** istişhâd noktası Türkçe yüzde görülebiliyor mu? Açıklanan kelime beyitte aynı karşılıkla mı geçiyor?
13. **Usûl ve kelâm:** "Denirse ki / Deriz ki" her yerde mi (düz cümleye dönen itiraz var mı)? Müellifin tercihi öznesiz kalmış mı? `انقدح`, `لا يبعد`, `يحتمل` kesin hükme dönmüş mü? "Kadı", "Üstâz", "Şeyh" gibi kısa adlar açılmış mı? Kelâm terimi (araz, cevher, mahal, tehayyüz) alan sözlüğüyle uyuşuyor mu? Uydurma ya da yanlış çağrışımlı karşılık (istismar, nazım, ilinek) var mı?
14. **Meal:** tefsirin te'viline göre kurulmuş meal (Kıyâme 75/23) ilk geçişte notla işaretli mi? Sûre sonu fazilet hadislerinin hükmü notta mı?
15. **Dizgi artığı:** parantezler eşleşiyor mu ("(Sād 38/7]", 5. cilt [1390]); dipnotlarda redaksiyon kalıntısı kalmış mı ("(savunan Mutezile mi? …)", 6. cilt S.1466)? Notlar ayrıca, son okumada tek tek okunur.
16. **Metin tashihi ve atlama:** neşirdeki düzeltilen her yer dipnotta gerekçeli mi? Atlanan öğe var mı (Müstasfâ girişinde `مخالفة للجوهر`, araz örneklerinde `الكلام`, mertebeler bahsinde `تتقاعد عن رتبة الحاجات`)?
17. **Mütercim eklemeleri:** eklenen vefat tarihi, köşeli tanım, iç atıf ayrıca sınandı mı? (Keşşâf'ta Ebü'l-Hüzeyl el-Allâf'a aynı satırdaki Vâsıl'ın tarihi [v. 131/748] verilmiş.) Ekleme köşeli yerine yuvarlak paranteze kaçmış mı ("Ehl-i 'Adl ve't-Tevhid (Mu'tezile)")?
18. **Neşirle ayrılık:** çeviri Şâmile metninden ayrılıyorsa önce nüsha farkı mı diye bakıldı mı (En'âm 6/103: Şâmile `اللطف`, tercüme doğru olarak `اللف` "leff")? Tercih dipnotta mı?
19. **Dil katmanı:** çağdaş ya da yabancı kelime ("enteresan", "pantolon", "kulüp", "Jüpiter", "nosyon") metnin dilini düşürüyor mu? `والعجب` "şaşılacak şeydir", `عجائب` "acayip şeyler". Keşşâf'ta "enteresan" birden çok ciltte geçer; kitabın üslup sayfasına kaçınılacak kelimeler listesi yazılır.
20. **Bağımsız denetim:** tercümeyi yapmamış tek bir ajan (agir-metin.md § Denetim ajanı istemi). İstemde bu listeyi de ver.

Tercüme kullanıcıya teslim edilecek, satılacak ya da yayımlanacaksa `teslim-kontrolu` kapısından geçer. Uzman onayı kuralları `islami-kitap`'taki gibidir: Claude onay yazmaz.
