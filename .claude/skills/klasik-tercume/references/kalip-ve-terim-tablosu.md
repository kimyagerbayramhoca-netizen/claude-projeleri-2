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
| المجبرة / الحشوية / المشبهة | Mücbire, Haşviyye, Müşebbihe (aynen) | Aynen; kimin kastedildiği köşelide ya da dipnotta; hüküm cümlesi yok |
| تعالى الله عن ذلك | Allah bundan münezzehtir | Aynen |
| ف / ثم | (sayılmadı) | ف: sebep ve sonuçta "bunun üzerine", "bu yüzden", "öyleyse"; sıralamada "ardından". Şartın cevabındaki ف ayrıca çevrilmez. ثم: "sonra"; zaman değil söz sırasıysa "ayrıca", "üstelik" |
| بل | (sayılmadı) | Önceki sözü kaldırıyorsa "hayır, …" ya da "aksine …"; onu ileri götürüyorsa "hatta …", "dahası …" |
| لكن / لكنّ | (sayılmadı) | "fakat", "ne var ki". "Ancak" yazılmaz, hasr sanılır (turkce-sinamasi.md § 1) |
| إذا / إن | (sayılmadı) | إذا: "-ince", "-dığında"; إن: "eğer … -sa". Müellif birinden ötekine geçtiyse fark Türkçede de görünür |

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
| Vefat tarihi | [v. 68/688] (c1-c5) / (v. 68/688) (c6), her anışta | (ö. 68/688) ilk anışta; DİA usulü (yazim-kilavuzu) |
| Âyet atfı | [Hûd 11/41] | [Hûd 11/41] |
| Hadis kaynağı | [Beyhakī, Şu'abu'l-îmân, IV, 24]; [Tirmizî, "Fedâilu'l-Kur'ân", 11] | aynı biçim; bulunamazsa [kaynağı tespit edilemedi] |
| Uzatma işareti | â î û ve ā ū (isti'lâ harflerinden sonra, tutarsız) | yazim-kilavuzu ne diyorsa; kitap içinde tek |
| Sûre adı | Ğâfir / Gāfir, Kıyâme / Kıyâmet | DİA biçimi, kitap içinde tek |
