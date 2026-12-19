# Kalıp ve terim tablosu

Sütunlar: Arapça kalıp ya da terim; Keşşâf tercümesindeki karşılığı ve sıklığı (Türkçe yüzde satır sayısı, cilt aralığı); **bizim kararımız**. Karar sütunu bir kitapta değiştirilecekse, değişiklik kitabın `sozluk.yaml`'ına ve "Bu kitap hakkında" kısmına yazılır.

Makine denetimi: terimler `islami-kitap/assets/sozluk/tefsir.yaml`, kalıplar `kaliplar.yaml`, belâgat `belagat.yaml`. `kitap.py tahlil` iki yüzü karşılaştırıp karşılıksız ve tutarsız terimleri raporlar.

## 1. Söz kalıpları

| Arapça | Keşşâf'taki karşılık (sıklık) | Bizim kararımız |
|---|---|---|
| فإن قلت … قلت | Şayet "…?" dersen, şöyle derim: (374-517/cilt) | Aynen. Soru tırnakta, soru işaretiyle. "Şayet" ve "dersen, şöyle derim:" dizgide kalın olabilir |
| فإن قيل … قلنا (şerhlerde) | (Keşşâf'ta seyrek) | "Denilirse ki: "…" Deriz ki: …" |
| قيل | … da söylenmiştir (200-290/cilt); denilmiştir (80-120); bir görüşe göre (20-25) | Tefsirde nakil: "… olduğu da söylenmiştir". Fıkıh/şerhte zayıflık bildiriyorsa "bir görüşe göre" + gerekiyorsa not (agir-metin.md § Tercih kalıplarının ağırlığı) |
| وقيل … وقيل … | "… da söylenmiştir. … olduğu da söylenmiştir." | Aynı. Üçten çok görüş sıralanıyorsa `[i] [ii] [iii]` eklenebilir |
| قُرئ / وقرئ | … şeklinde (de) okunmuştur (217 → 562/cilt) | Aynen. Okunuş italik transkripsiyon; tartışma harf üzerindeyse Arap harfiyle de |
| وقرأ فلان | Falan … şeklinde okumuştur | Aynen; kıraat imamının vefat tarihi ilk anışta |
| روي / ورُوي | Rivayete göre (130-150/cilt); rivayet edilmiştir; nakledilmiştir | "Rivayete göre …" / "… rivayet edilmiştir". Kaynak köşelide |
| وعن فلان | Falandan rivayet edildiğine göre | Aynen |
| عن النبي ﷺ / عن رسول الله ﷺ | Peygamber'den (s.a.) nakledilmiştir ki; (c6'da tek kalıp) | "Resûlullah'tan {sav} rivayet edildiğine göre: "…"". Saygı işareti yazım kılavuzuna göre |
| من قرأ سورة كذا … (sûre sonu) | "Her kim … sûresini okursa …" (c6 ~60); kaynak çoğunlukla, zayıflık notu hiç yok | Aynen çevrilir; kaynak köşelide; hükmü bir hadis âliminden naklen dipnotta (Zeylaî, İbn Hacer) |
| والمعنى | Mâna şöyledir: | "Mâna şudur: …" |
| يعني / أي | yani (çok sık) | "yani" ; tefsîrî açıklama ise iki nokta |
| كأنه قيل | sanki "…" denilmiştir | Aynen |
| ونظيره / ومثله | Bunun benzeri …; Tıpkı … gibi | "Bunun benzeri …" |
| ومنه قوله (şiir) | Şair şöyle demiştir: / X şöyle demiştir: | Şair biliniyorsa adıyla: "İmruülkays şöyle demiştir:"; bilinmiyorsa "Şair şöyle demiştir:" |
| كقولك | … demen gibi | Aynen ("Tıpkı *hüve Zeydün muntalıkun* [Durum şu ki, Zeyd yola koyuldu] demen gibi") |
| والوجه / والأوجه | (en uygun olan) | "En doğrusu …"; tercih kalıbı (kaliplar.yaml الاوجه) |
| ويجوز أن يكون … وأن يكون | … olması da mümkündür; [i] [ii] | "… olması da caizdir"; vecihler `[i] [ii]` |
| على أن … | … olmak üzere | Aynen (i'rab: "mübtedâ olmak üzere merfû'") |
| وهو مذهب فلان | Bu, Falanın görüşüdür | Aynen |
| عند أصحابنا (Zemahşerî'de: Mu'tezile) | çeşitli | "bizim âlimlerimize göre [Mu'tezile]": kimin kastedildiği ilk geçişte köşelide |
| أهل العدل والتوحيد | Ehl-i Adl ve't-Tevhid [yani Mu'tezile] | Aynen, ilk geçişte köşeli açıklama |
| المجبرة / الحشوية / المشبهة / النوابت | Mücbire, Haşviyye, Müşebbihe (aynen); "Sonradan bitmeler" + not (c3 [800]); bir yerde köşelide genel tanım (c3 [398]) | Aynen; kimin kastedildiği dipnotta (rü'yet bahsinde Ehl-i Sünnet), köşelide sözlük tanımı yok; hüküm cümlesi yok |
| حكاه سيبويه / حكى | "Bu görüşü Sîbeveyhi nakletmiştir" (c3 [923]) | "Sîbeveyhi [bu sözü Araplardan] nakletmiştir": söz nakli, görüş değil |
| أورده / مما يورده | "… uydurmalarıdır" (c3 [928]) | "… aktardığı / getirdiği"; sertleştirme yok |
| بحديث مرقوع | "(merkū') hadis yamamışlardır" + söz oyunu notu (c3 [398]) | Aynen + not: söz oyunu ve hadisin gerçek yeri (Müslim) |
| والعجب من … | "… enteresandır!" (c2 [370]) | "… şaşılacak şeydir!" |
| صاحب الجمل | "Şu cümlelerin sahibi" (c2 [1667]) | Şerhe göre (Tîbî: *el-Cümel* adlı kitabın yazarı ya da "akıl sahibi"); dipnotla |
| فورد على ما كانوا يعتقدون | "habt kelimesi insanların inandıkları şeyler hakkında kullanılmıştır" (c1 [1401]) | "[Âyet] onların inandıkları şeye göre vârid olmuştur" |
| وليس بذاك | "Ancak bu doğru değildir" (c4 [446]) | "Bu pek isabetli değildir" (ölçülü ret) |
| زعمات العرب | "Arapların asılsız iddiaları" (c1 [1401]) | "Arapların zanları / iddiaları" |
| موصولة / مصدرية (ما) | "bağlaç" / "mastar edatı" (c5 [1272]) | "mevsûl" / "masdariyye (masdar Mâ'sı)" |
| الإلزام | "bağlayıcılık" (c5 [1272]); aynı ciltte "ilzam tarikiyle" de | "ilzam" (hasmı kendi sözüyle bağlama) |
| أهل الحق | "Ehl-i Adl ve't-Tevhid" (c5 [1425]) | "hak ehli"; Mu'tezile'yi kastediyorsa dipnotta |
| تعالى الله عن ذلك | Allah bundan münezzehtir | Aynen |

## 2. Nahiv ve sarf terimleri

Hepsi Türkçeleştirilmeden kullanılır. İlk geçişte, okurun bilmeyeceği terim için yuvarlak parantezde kısa açıklama.

| Arapça | Keşşâf'taki biçim(ler) | Bizim biçimimiz | Not |
|---|---|---|---|
| حذف / محذوف | hazf, hazfedilmiştir (~100/cilt) | hazf, hazfedilmiş, mahzûf | |
| تقدير | takdir, "… takdirindedir" (106-223/cilt) | takdir | kader anlamıyla karışmasın |
| تعلّق / متعلَّق | taalluk, ta'alluk, ilişkili | taalluk, müteallak | ilk geçişte "[bağlı olduğu fiil]" |
| مبتدأ / خبر | mübteda, mübtedâ; haber | mübtedâ, haber | "özne/yüklem" kullanılmaz (Öğmüş "mübtedâ (özne)" yazmış; ilk geçişte kabul) |
| حال | hâl | hâl | |
| تمييز | temyiz, "ayırt etme (temyiz)" | temyiz | |
| بدل | bedel | bedel | |
| عطف / معطوف | atıf, ma'tûf, ma'tūf | atıf, ma'tûf | |
| مفعول به / له / فيه / مطلق | mef'ûlün bih/leh/fîh | mef'ûlün bih / mef'ûlün leh / mef'ûlün fîh / mef'ûl-i mutlak | |
| اسم فاعل / اسم مفعول | ism-i fâil / ism-i mef'ûl | aynı | |
| مصدر | masdar / mastar (54/55, c6) | masdar | ikili en sık burada |
| صيغة | sıyga (c5) / sîga (c6) | sîga | |
| إضافة | izafet, tamlama | izafet | "izafet Lâm'ı" |
| نكرة / معرفة | nekre / ma'rife | nekre / ma'rife | |
| مرفوع / منصوب / مجرور | merfû' / mansub, mansūb / mecrûr | merfû' / mansûb / mecrûr | |
| إعراب / محل | i'râb konumu | i'râb, i'râbdaki yeri | "Şayet "هو'nin i'râb konumu nedir?" dersen" |
| تأكيد | tekid, te'kid, pekiştirme | tekid | |
| اعتراض | ara cümle | ara cümle (cümle-i mu'tarıza) | Türkçede `- … -` |
| استئناف | yeni cümle, istînâf | istînâf ("yeni bir cümle") | |
| ضمير الشأن | durum zamiri / şan zamiri / durum (şan) zamiri / zamir-i şe'n | zamîr-i şe'n, ilk geçişte "[durum zamiri]" | dört karşılık, en tipik tutarsızlık |
| صلة / موصول | sıla, mevsûl | sıla, mevsûl | |
| تقديم وتأخير | "öne alınmıştır", takdim | "öne alınmıştır"; terim gerekiyorsa takdim-te'hîr | |
| الحصر / التخصيص | tahsis, "sadece" | tahsis (hasr) | Kıyâme 75/23 |

## 3. Belâgat terimleri (ayrıntı belagat.yaml'da)

| Arapça | Keşşâf'taki biçim | Bizim biçimimiz |
|---|---|---|
| استعارة | isti'âre | isti'âre |
| تمثيل | temsil, temsîl | temsîl |
| تخييل | canlandırma (tahyîl), tasvir | tahyîl, ilk geçişte "[canlandırma]" |
| كناية | kinaye, kinâye | kinâye |
| التفات | iltifat | iltifat |
| مجاز | mecaz | mecaz |
| مشاكلة | müşâkele (lafız benzerliği) | müşâkele |
| تغليب | tağlîb | tağlîb |
| مبالغة | mübalağa | mübâlağa |
| تعريض | tariz | ta'rîz |
| طباق / مقابلة | (seyrek) | tıbâk / mukābele |

## 4. Kıraat ve Kur'ân ilimleri

| Arapça | Keşşâf'taki biçim | Bizim biçimimiz |
|---|---|---|
| قراءة | kıraat, okuyuş | kıraat |
| شاذّ | şâz | şâz kıraat |
| مكية / مدنية | Mekke'de nâzil olmuştur; Medine'de nâzil | "Mekkî'dir" / "Medenî'dir"; "… olduğu da söylenmiştir" ile ihtilaf |
| آياتها كذا | … âyettir | "… âyettir" |
| نزلت بعد … | … sûresinden sonra nâzil olmuştur | aynen |
| سبب النزول | iniş sebebi, nüzul sebebi | sebeb-i nüzûl |

## 5. Kişiler, saygı, imla

| Konu | Keşşâf (ciltlere göre) | Bizim kararımız |
|---|---|---|
| Peygamber | (s.a.) (c6'da 558); uzun salavat yok | yazim-kilavuzu: {sav} |
| Peygamberler | (a.s.), Aleyhisselâm | {as} |
| Sahabe | (r.a.) | {ra} |
| Müçtehit imamlar | Rahimehullāh (yalnız fıkıh ihtilafında) | {rh}, ilk anışta |
| Allah | Allah Teâlâ (c5 0,63 → c6 0,20/sayfa) | Arapçada تعالى varsa "Allah Teâlâ", yoksa "Allah" |
| Hz. | Hazret-i (c5) → Hz. (c6) | "Hz." |
| Vefat tarihi | [v. 68/688] (c1-c5) / (v. 68/688) (c6), her anışta; bir yerde yanlış (Allâf'a Vâsıl'ın tarihi, c2 [1667]) | (ö. 68/688) ilk anışta; DİA usulü (yazim-kilavuzu); eklenen her tarih DİA'dan sınanır |
| Âyet atfı | [Hûd 11/41] | [Hûd 11/41] |
| Hadis kaynağı | [Beyhakī, Şu'abu'l-îmân, IV, 24]; [Tirmizî, "Fedâilu'l-Kur'ân", 11] | aynı biçim; bulunamazsa [kaynağı tespit edilemedi] |
| Uzatma işareti | â î û ve ā ū (isti'lâ harflerinden sonra, tutarsız) | yazim-kilavuzu ne diyorsa; kitap içinde tek |
| Sûre adı | Ğâfir / Gāfir, Kıyâme / Kıyâmet | DİA biçimi, kitap içinde tek |

## 6. Usûl ve kelâm kalıpları (Müstasfâ tercümesine göre)

Sıklıklar Apaydın tercümesinin OCR metninden, cilt 1 / cilt 2 (yaklaşık).

| Arapça | Müstasfâ'daki karşılık (sıklık) | Bizim kararımız |
|---|---|---|
| فإن قيل | Denirse ki: (156 / 146), ayrı satırda, tırnaksız; yer yer "… söylenebilir" (c2: 19) | "Denirse ki:" her yerde; düz cümleye çevrilmez |
| قلنا | Deriz ki: (223 / 177); "Cevap:" (~25 / 66) | "Deriz ki:"; iç içe zincirde gerekirse `[1.]` `[2.]` |
| فإن قال قائل | (Denirse ki) | "Biri şöyle derse:" |
| لا يقال … لأنا نقول | (seyrek) | "Denmesin ki: … Çünkü deriz ki: …" |
| فماذا ترون / فما قولكم | Sizin bu konudaki görüşünüz nedir? | Aynen |
| يجوز أن يقول قائل | Birinin çıkıp şöyle demesi mümkündür: "…" | Aynen, söz tırnakta |
| اعلم | Bilesin ki (22 / 14); girişte atılmış | "Bil ki" / "Bilesin ki"; atılmaz |
| ولا يخفى عليك | (girişte atılmış) | "Şu da sana gizli değildir ki" |
| أعني | kastediyorum / kastediyoruz (9 / 23), yani | "kastediyorum" (müellif tek kişi konuşuyorsa) |
| المختار / والمختار عندنا | bize göre (30 / 45); tercihe şayan olan (öznesiz, c2: 18); doğrusu (~22 / 17) | "bizim tercih ettiğimiz"; öznesiz bırakılmaz |
| الصحيح | sahih olan, en sahih, doğrusu | "doğrusu"; الأصح "en doğrusu" (kaliplar.yaml) |
| انقدح | "dikkate alınır" (kesinleşmiş) | "akla yatkın görünür / zihinde belirir" |
| لا يبعد | yadırganmaz, yadırganacak bir şey değildir | Aynen |
| فيه نظر | (tartışmalıdır) | "bu tartışmalıdır"; gerekçe şârihten dipnotta |
| قال القاضي | Kadı (açılımsız) | "Kādî [Bâkıllânî]" ilk geçişte |
| قال الشافعي رحمه الله | Şâfiî (dua cümlesiz) | "Şâfiî {rh}" |
| رجم بالظن | karanlığa taş atmak | Deyim karşılığı serbest; lafzı gerekirse köşelide |
| مسألة (başlıksız) | Mesele: (konu cümlesi) | Mesele [konu cümlesi] |

## 7. Usûl terimleri (Müstasfâ'daki biçim ve bizim biçimimiz)

| Arapça | Müstasfâ'daki biçim(ler) | Bizim biçimimiz | Not |
|---|---|---|---|
| حكم / أحكام | hüküm | hüküm | |
| خطاب الشرع | Şer'in hitabı | şer'in hitabı | |
| الشارع / الشرع / السمع | Şâri' / Şer' / Sem' (bilerek korunmuş) | Şâri', şer', sem' | ilk geçişte açıklama |
| عام / خاص | umûm, âmm / hâss, husus | âmm / hâs; umûm | |
| تخصيص | tahsis | tahsîs | |
| مجمل / مبين | mücmel / mübeyyen | aynı | |
| منطوق / مفهوم | mantûk / mefhûm | aynı | |
| فحوى الخطاب | fahvâ | fahva'l-hitâb (mefhûm-ı muvâfakat) | |
| دليل الخطاب | (mefhûm-ı muhâlefet) | delîlü'l-hitâb | |
| اقتضاء | iktizâ | iktizâ | |
| مناط | menât | menât | |
| تحقيق / تنقيح / تخريج المناط | aynı | tahkîku'l-menât / tenkîhu'l-menât / tahrîcu'l-menât | |
| مناسب / ملائم / غريب | münâsib / mülâim / garîb (açıklamasız) | aynı; ilk geçişte açıklama | garîb sıradan anlamda da geçer |
| باعث | iç-itken, içsevkedici, iç yönlendirici | bâis | üç karşılık: uydurma, tek karşılık değil |
| توقيف | üstbildirim, bildirme | tevkîf | |
| عرض / جوهر | araz, ilinek / cevher | araz / cevher | "ilinek" kullanılmaz |
| قائم بالمحل | "yer kaplayan" (hatalı) | bir mahalde bulunan (kâim bi'l-mahal) | tehayyüz cevherin vasfıdır |
| الاستثمار / المستثمر | istismar metodu / müstesmir | istismâr (hükmü delilden devşirme) / müstesmir | "istismar" çağrışımı |
| النظم | nazım | nazm (sözün dizilişi) | "nazım" şiir çağrıştırır |
| حد | tanım (had) | tanım (hadd); mantık bölümünde hadd | |
| مقدمة / نتيجة | mukaddime, öncül, önerme / netice, sonuç | mukaddime / netice (tek karşılık) | mantık bölümünde |
| قضية | kaziyye (önerme) | kaziyye | |
| المصلحة المرسلة / الاستصلاح | maslahat-ı mürsele / istıslah | aynı | |
| الضروريات / الحاجيات / التحسينيات | zarûretler / ihtiyaçlar / güzelleştirme (tahsin) ve süsleme (tezyin) | zarûrât / hâcât / tahsînât | |
| تصويب / مصيب / المصوبة | tasvib, musîb, Musavvibe (Tasvipçi grup) | tasvîb, musîb, musavvibe | |
| شبهة | şüphe, muhaliflerin delilleri/gerekçeleri | bağlama göre; karar notta | belirsiz |
| تعبد | teabbüd, mükellef tutmak, emretmek | bağlama göre; karar notta | belirsiz |

## 8. Kelâm, cedel ve fırak kalıpları (Şerhu'l-Mevâkıf ve el-Fasl tercümelerine göre)

Sıklıklar TYEK baskılarının Türkçe sayfalarından (yaklaşık). Ayrıntı `mevakif-incelemesi.md` ve `fasl-incelemesi.md`; terimler `islami-kitap/assets/sozluk/kelam.yaml`.

| Arapça | Tercümedeki karşılık | Bizim kararımız |
|---|---|---|
| قال أبو محمد (Fasl) | "Ebû Muhammed şöyle dedi" (~1.474); 192 yerde "(Allah ondan razı olsun)" ekli | Aynen ve sabit; Arapçada رضي الله عنه varsa {ra}, yoksa eklenmez |
| فإن قلتم … قلنا (Fasl) | "Eğer sizler (müslümanlar) … derseniz" | "Eğer '…' derseniz, deriz ki:"; muhatap açılımı köşelide ve paragraf boyunca aynı |
| فإن قلت … قلت (Mevâkıf) | "dersen ben … şöyle derim" | Aynen (§ 3) |
| فإن قيل … قلنا (Mevâkıf) | yer yer "dersen ben şöyle derim" | "Denirse ki: … Deriz ki: …"; فإن قلت kalıbıyla aynılaştırılmaz |
| لا يقال | "Şöyle denemez" | "Denmesin ki: …" ya da "Şöyle denemez:"; kitap boyunca biri |
| أي … (şerhte) | "yani …" (~1.724), şerh renginde | "yani"; şerh işaretinde |
| المصنف | "Yazar" (~54) / "Îcî" (~113) | "Musannif" ya da müellifin adı; kitap boyunca biri. "Yazar" şârihi de çağrıştırır |
| الأستاذ، القاضي، الشيخ، الإمام | ad açılmış, işaretsiz, matn renginde | İlk geçişte köşelide: "Üstâd [Ebû İshâk el-İsferâyînî]" |
| جمهور | "cumhur" / "çoğunluk" | Tek karşılık |
| ولا مشاحة في الاصطلاح | c1 "ıstılahta kısıtlama … yoktur", c2 "Terminolojide zorlama olmaz" | "Istılahta münakaşa olmaz"; tek karşılık |
| اللازم / التالي / الملازمة | "Gereken", "bu sonuç" / "ardbitişen" / "gereklilik ilişkisi" | lâzım / tâlî / mülâzeme; ilk geçişte açıklama |
| المقدم / التالي (şartlı önerme) | "önbitişen / ardbitişen" | mukaddem / tâlî; Türkçeleştirme politikası künyede |
| النقض، الحل، المنع | "nakz", "hill", "reddediyoruz" | nakz, hall, men' ("kabul etmiyoruz"); ilk geçişte tanım |
| بلا إيجاب بل باختيار | "zorlama olmaksızın, ihtiyarla" | "icâb olmaksızın (zorunlu sudûr değil), ihtiyârla" |
| بعد تنزّله عن … | "vazgeçecek olsa" | "… [görüşünden] tenezzül ettikten (tartışma gereği taviz verdikten) sonra" |
| لعمري لقد طرد أصل … | "temel görüşünü bile geçmiştir" | "Ömrüme andolsun, … ilkesini sonuna kadar götürmüştür (ıttırâd)" |
| هذا سوء وضع | "zelil eden bir kötülük" | "Bu, delilin yanlış kurgulanmasıdır (sû'-i vaz')" |
| ذكر شنع … | "… Rezilliklerinin Açıklanması" | "… Kınanacak Görüşlerinin Zikri" |
| الكلام في … مع الأشعرية | "Eş'arîlere Göre …" | "… Konusunda Eş'arîlerle Tartışma" |
| وفي هذا ما فيه | (atlanmış) | "Bunda olan olur / Bunun ne demek olduğu açık" |
| ألبتة (olumsuzda) | "elbette" ya da atlanmış | "asla, hiçbir şekilde" |
| المنكرين (rü'yet bahsi) | "inkârcılar" | "[rü'yeti] inkâr edenler" |
| المنتسبين إلى الملة | "din mensupları" | "millete mensup olanlar / müslümanlar" |
| الجزء الذي لا يتجزأ / الجوهر الفرد | "bölünmeyen parça" / "cevher-i ferd" | Aynı ayrım korunur (iyi uygulama) |
| العلم المطلق | başlıkta "bilgi" (not 10), gövdede "mutlak bilgi" | Karar notta; iki kullanım da notla |
