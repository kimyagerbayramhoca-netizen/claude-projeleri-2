---
name: klasik-tercume
description: "Klasik Arapça eserlerin (tefsir, hadis şerhi, fıkıh, usûl, kelâm, nahiv, belâgat; matn, şerh, hâşiye) Türkçeye tercüme usulü. Kaynağı Türkiye Yazma Eserler Kurumu'nun Keşşâf Tefsiri tercümesinin (6 cilt, 2016-2020) incelemesidir. Bu incelemeden sınanmış kurallar çıkarıldı: sabit kalıpların Türkçe karşılıkları, köşeli/yuvarlak parantez düzeni, terimlerin korunması ve klasik sözlüklerle sınanması, şahit şiir, kıraat ve i'rab örneklerinin gösterimi, âyet meali, kişi ve hadis gösterimi, '/ ed.' ve '/ çev.' dipnotları, mezhebî ve polemik ifadelerin yumuşatılmadan aktarılması. Ayrıca bu tercümede görülen hatalardan çıkarılmış bir kontrol listesi vardır. Kullanıcı Arapça bir metni (Şâmile'den yapıştırılan ham metin dahil) 'çevir', 'tercüme et', 'Türkçeye aktar', 'mealini çıkar' dediğinde kullan; bir tercümeyi kontrol etmek, düzeltmek, redakte etmek ya da tercüme notu yazmak istediğinde de kullan. islami-kitap skill'inin iki dilli ve ağır metin hattında tercümenin kendisini bu skill yönetir."
---

# Klasik Arapça → Türkçe tercüme usulü (Keşşâf modeli)

Bu skill tercümenin **nasıl yazılacağını** söyler: kalıplar, parantezler, terimler, notlar. Kitabın dizgisi ve iki dilli basımı `islami-kitap` skill'indedir (`::: paralel`, `{lugat:}`, `{ar:}`, `{tereddut:}`). Ağır metnin kademeleri `islami-kitap/references/agir-metin.md`'dedir: tahlil, lafzî tercüme, Türkçeleştirme, şerhle sınama, tarama, bağımsız denetim. Üçü birlikte kullanılır. Bu skill o kademelerin "Türkçeleştir" ve "dipnotla" adımlarını ayrıntılandırır.

Kaynak: Zemahşerî, *el-Keşşâf* tercümesi (TYEK, Metin-Çeviri, editör Murat Sülün, 18 mütercim). İncelemenin bulguları ve örnekleri sayfa numaralarıyla `references/kessaf-incelemesi.md`'dedir. Kalıp ve terim tablosu `references/kalip-ve-terim-tablosu.md`'dedir. Terimlerin makine denetimi için `islami-kitap/assets/sozluk/tefsir.yaml` hazırlandı. Künyede `sozluk: [tefsir, belagat]` gibi seçilir.

## Ne zaman, hangi dosya

| İş | Oku |
|---|---|
| Her tercüme işi | Bu dosya, sonra `references/kalip-ve-terim-tablosu.md` |
| Tercüme bitince, Türkçesini sınarken | `references/turkce-sinamasi.md` (küçük kelimeler, zamirler, cümle) |
| Tefsir, i'rab, kıraat, şahit şiir içeren metin | Ayrıca `references/kessaf-incelemesi.md` § Örnek karşılaştırmalar |
| Kitap olarak basılacak tercüme | `islami-kitap` SKILL.md § Klasik eser tercümesi |
| Akaid, kelâm, fıkıh, usûl, mantık, belâgat metni | Ayrıca `islami-kitap/references/agir-metin.md` |
| Başkasının tercümesini kontrol | Bu dosya § Kontrol listesi, `kessaf-incelemesi.md` § Görülen hatalar |
| Kelimenin ya da terimin karşılığına karar vermek, Lügatçe tanımı yazmak | `references/sozluk-kaynaklari.md` |
| Şâmile'den yapıştırılmış ham metin; kitap değil, tek bir metnin tercümesi | Bu dosya § 8 |

## 1. Temel ilkeler

1. **Hiçbir şey atlanmaz.** Editörün ilk ilkesi şudur: "Keşşâf metnindeki her şey Türkçeye aktarılmıştır." Tekrar, dua, sert ifade, rivayet zinciri, şiir de bu kurala girer. Özetleme ancak kullanıcı isterse yapılır, o zaman da "özet" diye açıkça yazılır.
2. **Anlam birimi Türkçenin söz dizimiyle kurulur.** Keşşâf mütercimleri Arapça cümleyi bölüp sırasını değiştirir. Sebep-sonuç sırası Türkçede doğal olana çevrilir (Bakara 7, [184]). Ama paragraf, Arapçadaki paragrafla **eşli** kalır. Paragraflar `[n]` ile numaralanır ve iki yüzde aynı numarayı taşır. Keşşâf'ta tercüme ayrıca Türkçe meale göre sıralanmıştır. Bu, Arapçayla karşılaştırmayı zorlaştırır. Bizde lemma sırası Arapçayı izler; meal sırası farklıysa bunu dipnotta söyle.
3. **Müellifin sesi korunur, mütercimin sesi ayrılır.** Metne giren her ekleme işaretlenir (§ 2). Mütercimin ve editörün bilgisi dipnota gider: `/ çev.` mütercimin, `/ ed.` editörün notudur.
4. **Mezhebî görüş yumuşatılmaz.** Mu'tezilî te'vil (Bakara 7'de hatmın mecaz olduğu), sert nitelemeler (Mücbire, Haşviyye, "semer vurulmuş eşekler" beyti, A'râf 143) aynen çevrilir. Kime işaret ettiği köşeli parantezle ya da dipnotla açılır. Karşı görüş gerekiyorsa **dipnotta, kaynağıyla** verilir (İbnü'l-Münîr, *el-İntisâf*; Tîbî, *Fütûhu'l-gayb*). Mütercim taraf tutmaz. Hüküm cümlesi yazmaz ("bu görüş bâtıldır" denmez), bağlamı anlatır ("Müfessir burada … Mu'tezile'yi kastetmektedir").
5. **Hâşiyeyle tercüme edilir.** Keşşâf tercümesinde metin kurulurken de çevrilirken de Tîbî'nin *Fütûhu'l-gayb* hâşiyesi kullanılmıştır. Köşeli açıklamaların çoğu ona dayanır. Ama adı cilt başına ancak 5-15 notta anılır ("(Tıybî'den) / ed."); eklemelerin çoğu atıfsızdır. Bunu taklit etme: dayandığın şerhi `tercume-notlari.md`'ye Şâmile linkiyle yaz (agir-metin.md § 5).
6. **Küçük kelime ve zamir anlam taşır.** `إنما` ve `لا … إلا` "ancak / yalnız"sız kalmaz ve "ancak" sınırladığı öğenin önünde durur. `كل / بعض / أكثر`, `يجب / ينبغي / يجوز`, `قد` + muzâri ve her olumsuzluk Türkçede görünür. Kime döndüğü belli olmayan zamirin mercii köşeli ayraçla yazılır; dipnot zamirle başlamaz. Örnekler ve sınama sırası: `references/turkce-sinamasi.md`.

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
- `عن رسول الله ﷺ: من قرأ سورة كذا…` (sûre sonu fazilet hadisi) → aynen çevrilir. Kaynağı köşelide verilir; zayıf ya da uydurma olduğu bilinen rivayete dipnot düşülür. Keşşâf tercümesi bu hadislerin hiçbirine zayıflık notu koymamıştır (c6'da ~60 kez); biz koyarız, hükmü hadis âliminin eserinden (Zeylaî, *Tahrîcu'l-ehâdîs*; İbn Hacer, *el-Kâfi'ş-şâf*) naklen.

## 4. Terimler

- **Anlam sözlükten alınır, hafızadan değil.** Kök ve klasik anlam için *Lisânü'l-Arab* ile Râgıb'ın *el-Müfredât*'ı, terim için Cürcânî'nin *et-Ta'rîfât*'ı ile Tehânevî'nin *Keşşâf*'ı, Türkçesi için Mütercim Âsım'ın *Kâmûs Tercümesi* ile DİA esas alınır. Kelimeye bugünkü günlük Arapçadaki anlamı verilmez. Kitapların Şâmile kimlikleri, *Kâmûs Tercümesi*'nde arama aracı ve kaynaklar ayrılınca ne yapılacağı `references/sozluk-kaynaklari.md`'dedir.
- **Nahiv, sarf, belâgat, kıraat terimleri Türkçeleştirilmez.** Keşşâf'ta "özne" ya da "yüklem" hiç geçmez. Şu terimler aynen kalır: hazf, takdir, taalluk, mübtedâ, haber, hâl, temyiz, bedel, sıfat, mef'ûlün bih / leh / fîh, ism-i fâil, izafet, nekre, ma'rife, merfû', mansûb, mecrûr, isti'âre, temsîl, tahyîl, kinâye, iltifat, müşâkele, tağlîb. Okuyucunun bilmeyebileceği terimin ilk geçişinde kısa açıklama yuvarlak paranteze girer: "müşâkele (lafız benzerliği)". Sonra yalnız terim kullanılır. Türkçe fiil kullanılabilir: "öne alınmıştır", "hazfedilmiştir", "atfedilmiştir".
- **Bir terim kitap boyunca tek karşılıkla verilir.** Keşşâf'ta `ضمير الشأن` 2-4. ciltlerde "durum zamiri", 2., 3. ve 5. ciltlerde "şan zamiri", 6. ciltte "durum (şan) zamiri" ve "zamir-i şe'n" olarak geçer: aynı terim için dört karşılık. `kitap.py tahlil` bu tutarsızlığı yakalar. Kitabın kendi tercihleri `sozluk.yaml`'a yazılır.
- **Harf adları büyük harfle yazılır:** Bâ, Lâm, Elif, Hemze, Kâf, Vav, Fâ, Nûn ("izafet Lâm'ı", "atıf Vav'ı").
- **Terim olmayan yerde terim kullanma.** `حقيقة` her yerde "hakikat" değildir. `خبر` her yerde "haber" (yüklem) değildir; "rivayet" de olabilir. Sözlükte bu türler `belirsiz: true` işaretlidir.

## 5. Âyet, hadis, kişi, şiir

- **Tefsir edilen âyet (lemma):** numaralı ve kalın meal satırı olarak verilir, açıklama ardından `[n]` paragraflarında gelir. **Meal, tefsirin okumasına uygun yapılır.** İhlâs 1'de Zemahşerî *hüve*'yi zamîr-i şe'n sayar, meal de "De ki: Şu; Allah, tektir." olur. Âyet mealleri Keşşâf'ta tek elden, editör tarafından yapılmıştır; üslup birliği böyle sağlanmıştır. Meal tercümenin geri kalanından ayrı bir kararla yapılır, bunu notlara yaz. `islami-kitap`'ta âyetin Arapçası `::: ayet` ile otomatik gelir. Meal tefsire göre yapılacaksa kutuya kendin yaz. Meal tefsirin mezhebî te'viline göre kurulduysa (Keşşâf, Kıyâme 75/23: "(Alacakları mükâfatı bekleyerek) Rablerine bakmaktadır") bunu ilk geçişte dipnotla söyle; okuyucu mealin lafzî olmadığını bilmeli.
- **İstişhâd âyeti:** meali tırnakta, yeri köşelide verilir: "Ben, asla kullara zulmedici değilimdir." [Kāf 50/29]. Tartışma lafız üzerindeyse âyetin o parçası Arapçasıyla da verilir.
- **Hadis:** kaynağı metin içinde köşelide verilir: [Buhârî, "Tefsîr", 59; Müslim, "Fedâil", 40]. Keşşâf'ta Kütüb-i Tis'a'da bulunamayana 1. ciltte [KT.b] konmuş, 2. ciltten sonra bundan vazgeçilmiştir (tr2 S.16 notu). Bizde bulunamayan hadis işaretsiz bırakılmaz. Ya kaynağı yazılır ya da dipnotta "tespit edilemedi" denir (islami-kitap § İçerik kuralları). Müellif rivayetin sıhhatinden şüphe ediyorsa ("sahihse…") bu cümle aynen çevrilir.
- **Kişi:** meşhur adıyla ve ilk anışta vefat tarihiyle yazılır: Hasan-ı Basrî (ö. 110/728) (yazım kılavuzundaki biçim; Keşşâf "[v.110/728]" yazar). Keşşâf bunu her anışta tekrarlar ve okumayı yorar. Bizde bölümde ilk anış yeter. Nakleden ile söyleyen ayrılır: "Halil b. Ahmed'in bir Araptan naklettiği söz". Saygı ifadeleri `islami-kitap`'taki kısaltmalarla yazılır ({sav}, {ra}, {rh}…). Keşşâf'ta "(s.a.)", "Aleyhisselâm", "(a.s.)" ve "Rahimehullāh" mütercime göre değişir. Bizde biçim künyeden tek elden gelir.
- **Şahit şiir:** Keşşâf'ın Türkçe yüzünde beytin yalnız anlamı vardır, okuyucu Arapçasına karşı sayfadan bakar. Tek sütunlu çıktıda (Word, EPUB, web) delil böyle kaybolur. Bizde istişhâd noktası lafızdaysa o kelime `{ar:…}` ya da transkripsiyonla bırakılır (agir-metin.md § Şevâhid). Diğer kurallar Keşşâf'taki gibidir:
  - beyit girintili ve iki satır yazılır;
  - müellif tek mısra getirdiyse eksik mısra köşelide tamamlanır: `[Sabaha kadar kalmaya karar verdim ben!]`;
  - şair biliniyorsa adı verilir;
  - şiir müellifinse dipnotta söylenir ("Zemahşerî'nin kendisi. / çev.");
  - istişhâd noktası bir cümleyle açıklanır: "Şair burada *lem era* ifadesini hazfetmiştir".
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

## 7. Kontrol listesi (teslimden önce)

Keşşâf tercümesinde görülen hata türlerinden çıkarılmıştır (ayrıntı ve sayfalar `kessaf-incelemesi.md` § Görülen hatalar):

1. **Eş yazımlı kelime:** "عصابة" "sarık, baş bağı" anlamındayken "topluluk" diye çevrilmiş (Bakara 7, [183]). Vezin ya da örnek listesindeki kelimeler bağlama göre tek tek sınanır.
2. **Metin çıkarımı artığı tercüme hatası sanılmasın:** PDF'ten `pdftotext` ile alınan metinde kalın yazılar iki kez çıkabilir (Keşşâf 1. cilt, s. 68-70: "derim derim" yalnız çıkarılan metinde var, basılı sayfada yok). Hata bildirmeden önce sayfanın görüntüsüne bak (Read, `pages`).
3. **İmla birliği:** Buhârî/Buhārî, mansub/mansūb, Musa/Mûsâ, İbn Abbas/İbn Abbâs, Ğâfir/Gâfir aynı ciltte karışmıştır. `kitap.py denetle` yazım birliğini listeler; tek sistem seçilir.
4. **İşaret birliği:** köşeli ve yuvarlak parantez § 2'deki işe mi yarıyor? Ekleme yuvarlak paranteze kaçmış mı?
5. **Atlanmış cümle yok:** her `[n]` paragrafındaki cümle sayısı Arapçayla kabaca karşılaştırılır. Dua ve tekrarlar da sayılır.
6. **Kalıp birliği:** § 3'teki kalıplar her yerde aynı karşılıkla mı verilmiş?
7. **Terim birliği ve dayanağı:** `kitap.py tahlil` → ✗ ve "Terim tutarlılığı" satırları. Karşılıklar ve Lügatçe tanımları § 4'teki sözlüklerden birine ya da metnin kendi tanımına dayanıyor mu, dayanağı yazılı mı?
8. **Müellife yükleme:** köşeli eklemeler müellifin söylemediği bir görüşü ona söyletiyor mu? Her ekleme şerhte karşılığını bulmalı.
9. **Mezhebî ifade:** yumuşatılmış ya da sertleştirilmiş yer var mı? Kime işaret ettiği açık mı?
10. **Hadis ve kişi:** her hadisin kaynağı ya da "tespit edilemedi" notu, her kişinin ilk anışında vefat tarihi var mı?
11. **Şiir:** istişhâd noktası Türkçe yüzde görülebiliyor mu?
12. **Meal:** tefsirin te'viline göre kurulmuş meal (Kıyâme 75/23) ilk geçişte notla işaretli mi? Sûre sonu fazilet hadislerinin hükmü notta mı?
13. **Dizgi artığı:** parantezler eşleşiyor mu ("(Sād 38/7]", 5. cilt [1390]); dipnotlarda redaksiyon kalıntısı kalmış mı ("(savunan Mutezile mi? …)", 6. cilt S.1466)? Notlar ayrıca, son okumada tek tek okunur.
14. **Küçük kelimeler ve zamirler:** `kitap.py tahlil` → "Mekanik karşılaştırma" bölümünde ✗ kalmadı mı, her ? Arapçasıyla okundu mu? Salât, sayı, âyet yeri, hasr, olumsuzluk, belirsiz zamir (`references/turkce-sinamasi.md`).
15. **Bağımsız denetim:** tercümeyi yapmamış tek bir ajan (agir-metin.md § Denetim ajanı istemi). İstemde bu listeyi de ver.

Tercüme kullanıcıya teslim edilecek, satılacak ya da yayımlanacaksa `teslim-kontrolu` kapısından geçer. Uzman onayı kuralları `islami-kitap`'taki gibidir: Claude onay yazmaz.

## 8. Yapıştırılmış ham metin ve tek metin tercümesi

Şâmile'den ya da başka yerden yapıştırılan metin önce ayıklanır, sonra çevrilir:

1. **Sayfa işaretleri** (`[1/245]`, `(ج 2 / ص 14)`) atılmaz, tercümede aynı yere `[c. 1, s. 245]` biçiminde konur. Basılacak kitapta metnin içinde durmaz; kutunun kaynağına ve `tercume-notlari.md`'ye yazılır.
2. **Muhakkikin sözü müellifin sözünden ayrılır:** dipnot rakamları, nüsha farkları ("في (ب): …"), tahrîc cümleleri, köşeli başlıklar. Sınır belli değilse sayfayı Şâmile'de aç; dipnot çizgisinin altı muhakkikindir. Anlamı değiştiren nüsha farkı nota, sahibi söylenerek alınır. Satılacak ya da yayımlanacak kitapta muhakkik notu aynen çevrilmez (telif); tahrîc asıl kaynaktan yeniden yapılır.
3. **Âyet ve hadis bulunur.** Âyetin yeri Kur'ân araçlarından, hadisin yeri Şâmile'den alınır, § 5'teki biçimde yazılır. Bulunamayan yer tahmin edilmez, "tespit edilemedi" denir.
4. **Harekesiz yerler karara bağlanır.** Fiil ma'lûm mu, meçhul mü; şeddeli mi; zamir kime dönüyor? Anlamı değiştiren karar gerekçesiyle nota yazılır.

**Çıktı.** Kitap değil de tek bir metnin tercümesi isteniyorsa ve kullanıcı başka bir biçim söylemediyse cevap dört bölümdür:

| Bölüm | İçinde ne var |
|---|---|
| Künye ve bağlam | Eser, müellif ve vefat tarihi, metnin konusu; tek cümle. Metinden anlaşılmıyorsa Şâmile'de aranır, bulunamazsa böyle söylenir |
| Istılah sözlüğü | Terim (okunuşuyla), seçilen karşılık, kısa açıklama; dayandığı sözlük |
| Tercüme | Atlamadan ve özetlemeden. Önemli terimin ilk geçişinde aslı parantezde: "açık kıyas (el-kıyâsü'l-celî)" |
| Notlar | Anlamı değiştiren i'rab ve okuyuş kararları, nüsha farkları, sözü geçen kişiler ve fırkalar |

Yazılacak şeyi olmayan bölüm konmaz. Basılacak kitapta düzeni `islami-kitap` belirler: sözlük Lügatçeye, notlar dipnota gider.
