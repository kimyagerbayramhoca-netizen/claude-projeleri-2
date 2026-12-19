# el-Fasl tercümesinin incelenmesi

SKILL.md'deki fırak/reddiye metinlerine dair kuralların dayanağı. Fasl çok sesli bir reddiyedir: itirazcı konuşur, İbn Hazm cevap verir, araya Tevrat ve İncil alıntıları girer, fırkaların görüşleri listelenir, dil serttir. Tercümenin güçlü ve zayıf yanları bu dört katmanda görülür.

**İncelenen eser:** İbn Hazm (ö. 456/1064), *el-Fasl fi'l-milel ve'l-ehvâ' ve'n-nihal*. Türkçesi: Halil İbrahim Bulut, *el-Fasl: Dinler ve Mezhepler Tarihi*, Türkiye Yazma Eserler Kurumu Başkanlığı Yayınları 84 (Dinî İlimler 14), İstanbul 2017, 3 cilt. Kitap iki dillidir: çift sayfada Türkçe, karşıdaki tek sayfada Arapça. Paragraflar `[n]` ile iki yüzde aynı numarayla verilir.

**Yöntem:** Kullanıcının verdiği üç cilt PDF'i `pdftotext` ile çıkarıldı. Türkçe sayfalar ayrıldı, sayımlar grep ile yapıldı. Yedi pasaj bir Sonnet ajanı tarafından Arapçayla (karşı sayfa görüntüsü + Şâmile book 6521) cümle cümle karşılaştırıldı. "Kesin" denen bulguların hepsi Opus tarafından Şâmile'de yeniden okunarak doğrulandı. Telifli metin depoya konmadı; aşağıdaki alıntılar inceleme için kısa tutuldu.

## Tercüme mantığı (özet)

**Çok müdahale, okura rehberlik.** Okur genel okurdur ve eser dinler tarihi açısından sunulur. Uzun cümle sadeleştirilir. Yoğun yuvarlak parantez (~7.500) muhatabı, terimin aslını ve kısa açıklamaları metnin içinde verir. Notlar bir bilgi deposudur: DİA, Kitab-ı Mukaddes yeri, hadis tahrîci, emin olunmayan tarihte `[?]`. Tevrat alıntıları İbn Hazm'ın Arapçasından çevrilir. **Bedeli:** Sadeleştirirken pekiştiriciler, kapanış kalıpları ve listedeki adlar düşer. Cedel terimleri gündelik kelime gibi okunur. Parantez açılımı bazen yanlış kişiye gider ve mütercimin kendi notuyla çelişir. Dört tercümeyle karşılaştırma: `dort-tercume-karsilastirmasi.md`.

## 1. Künye ve hazırlayanın ilkeleri (c1 önsöz)

1. Esas baskı Mısır 1317. İbrâhim Nasr ve Abdurrahman Umeyre (Beyrut 1996) ile Sami Enver Cahin (Kahire 2010) neşirlerinden de yararlanılmış.
2. Yazmalar: Reîsülküttâb 555 (en çok buna dayanılmış), Bağdatlı Vehbi 824, Carullah 1267. Arapça metin TYEK uzmanlarınca hazırlanmış.
3. Kitab-ı Mukaddes'teki özel isimlerin imlası yazmalardan kontrol edilmiş.
4. Önsöz İbn Hazm'ın "ağdalı" dilini ve "sert mizaçlı, sivri dilli" üslubunu vurgular.
5. Önsözde Batılıların eseri "bilinçli olarak" tercüme etmediği iddiası var: hazırlayanın değerlendirmesi, kaynağı gösterilmemiş. (Bkz. § 4, not tarafsızlığı.)
6. Alt başlık "Dinler ve Mezhepler Tarihi" çağdaş bir disiplin adıdır; eserin adı değildir.

## 2. Sayımlar (Türkçe sayfalar, yaklaşık)

| Öğe | Sayı | Ne gösteriyor |
|---|---|---|
| "Ebû Muhammed şöyle dedi" (قال أبو محمد) | ~1.474 | Sabit kalıp. 192 yerde "(Allah ondan razı olsun)" ekli. Ayrıca tek tük "(r.a.)", "-Allah ondan razı olsun-", "(Allah ona rahmet eylesin)" ve "raı" dizgi hatası var. Arapçadaki رضي الله عنه bazı yerlerde düşmüş ([678]). |
| Yuvarlak parantez | ~7.500 | Çok yoğun: terim (burhan), muhatap "(müslümanlar)", "(hıristiyanlar)", Arapça kelime, uzun açıklama. Hepsi aynı işaretle. |
| Köşeli parantez (paragraf no hariç) | ~1.240 | Bugünkü Kitab-ı Mukaddes imlası "Îsev [Esav]", "Simun [Petrus]"; yer adı "Kalikala [Erzurum]"; eksiltili cümle tamamlama. |
| `[?]` | 58 | Notlarda emin olunamayan vefat tarihleri işaretli: iyi uygulama. |
| Kitap sonu NOTLAR | 439 + 670 + 431 = 1.540 | Notlar her cildin sonunda; sayfa altında değil. |
| Notlarda DİA atfı | 240 | Kişi ve fırka notları ağırlıkla DİA'ya dayanır. |
| Notlarda Kitab-ı Mukaddes yeri (Tekvin, Çıkış, Matta…) | ~470 | Tevrat/İncil alıntıları bugünkü metinle "Krş." diye karşılaştırılmış (özellikle c1). |
| Notlarda hadis kaynağı (Buhârî, Müslim) | ~130 | Hadisler tahrîc edilmiş. |
| "(Mütercim)" imzalı not | 6 (hepsi c1) | 4'ü nüsha/baskı tercihi (ör. "Beyrut 1996 neşrinin tercihini esas aldık"), 2'si yorum. |
| Tutarsız âyet atfı (sûre adı ≠ numara) | 10 | "Tevbe 7/40", "Enfâl 6/23" (3 kez), "İnsân 72/3" (2), "Cin 27/28" (2), "Necm 43/14", "Ğâşiye 86/11". `scripts/sure_kontrol.py` bulur. |

Sert sözler sayıca bol: "ahmak" ~190, "yalancı" ~170, "rezil" ~80. Arapçadaki tonu genel olarak koruyor (§ 3.5).

## 3. Örnek karşılaştırmalar (Arapça: Şâmile 6521 ve TYEK karşı sayfası)

### 3.1 Muhatap karışması: Hıristiyanlara dair kelâm, c1 [353]-[357], S.300-301 ([Şâmile 1/55](https://shamela.ws/book/6521/47))

İtirazcı (yahudi, hıristiyan, mülhid) müslümanlara "bize söyleyin" der; bütün "siz" zamirleri müslümanlardır. Mütercim her cümleye "sizler (müslümanlar)" ekleyerek bunu iyi göstermiş, sonra bir cümlede bozmuş:

> وإن قلتم كان الفرض عليكم الإنكار لصلبه

→ "Eğer sizler (müslümanlar) Îsâ'nın çarmıha gerilmesini inkâr etmek size (yahudi ve hıristiyanlara) farzdır." derseniz"

- **Hata:** عليكم aynı muhataptır (müslümanlar). Konuşan itirazcı kendine "size" diyemez. Mütercimin kendi notu (65) da konuşanın yahudi/hıristiyan olduğunu söylüyor: metin notla çelişiyor. Tırnağın açılışı bir önceki paragraftaki soru cümlesine konmuş.
- **Hata:** فلعل كافتكم أيضا متلبس عليها ("belki sizin topluluğunuz da aldatılmıştır") → "sizin topluluğunuz da buna teşebbüs etmiştir". Edilgen "aldatılmış" etken "teşebbüs etmiş" olmuş, anlam ters.
- **Atlama:** وفي هذا ما فيه ("bunda olan olur", ilzâmı kapatan kalıp) iki yerde de, ووقعتم de çevrilmemiş.
- **Ekleme:** اشتبه عليهم için parantez içinde Arapçada olmayan bir kıyas cümlesi kurulmuş ve itirazcının ağzına konmuş.

**Ders:** Çok sesli metinde her zamirin kime gittiği Arapçadan tek tek tespit edilir. Muhatabı parantezle açmak iyi uygulamadır, ama aynı paragrafta aynı zamire iki farklı açılım verilmez ve açılım mütercimin kendi notuyla çelişmez.

### 3.2 Tevrat alıntısı: Kâbil'in kısası, c1 [679], S.488 ([Şâmile 1/97](https://shamela.ws/book/6521/89))

> كل من قتل قابيل نفاديه إلى سبعة … وأنه لم يقد به … لأنه وعده أن يفديه إلى السبعة ولم يفده

→ "Kâbil'le savaşıp mücadele eden herkes, yedi nesle varıncaya kadar önder kılınacaktır" … "Allah, Kâbil'in yedi nesil yaşayacağını ve kimsenin ona dokunmayacağını vaad etmişti."

- **Hata:** قتل "öldürmek"tir, "savaşıp mücadele etmek" değil. نفاديه "önder kılınacak" diye çevrilmiş; doğrusu "fidye/kısas" kökünden "yedi katına kadar onun bedelini öderiz/öcünü alırız". İbn Hazm'ın itirazı (Lâmek Kâbil'i öldürdü, kısas olmadı) bu yüzden okunamıyor. وأنه لم يقد به düşmüş.
- **Çelişki:** Mütercimin aynı yerdeki notu (196) bugünkü Tekvin 4:15'i doğru veriyor ("Seni kim öldürürse ondan yedi kez öç alınacak"). Metin ile not birbirini tutmuyor.

**Güçlü yan (aynı bölüm):** Tevrat alıntıları bugünkü Türkçe Kitab-ı Mukaddes'ten alınmamış, İbn Hazm'ın Arapçasından çevrilmiş. Bugünkü metin notta "Krş." ya da "Günümüz Tevrat'ında şöyle denilmektedir" diye verilmiş (not 180, 186, 195-200). [657]'de polemiğin dayandığı kelime farkı Arapçasıyla metne konmuş: "(ke-sûratinâ) … (ke-şebehinâ)". Bu, İbn Hazm'ın argümanını okura görünür kılar. Bugünkü metin kullanılsaydı (ör. "Pîşon/Gîhon", "insan kızları") argüman anlamsızlaşırdı.

**Zaaf:** Özel isim sistemi yarım: "Îsev [Esav]", "Sille [Silla]" (müellif imlası + bugünkü imla) yanında "Ada" doğrudan bugünkü imlayla. Aynı pasajda "Aden/Adn", "Kâbîn/Kâbin". Aynı yerde الله bir "Allah" bir "Tanrı".

### 3.3 Fırka listesi: iman tanımı, c2 [1386], S.738 ([Şâmile 3/106](https://shamela.ws/book/6521/407))

> وذهب سائر الفقهاء وأصحاب الحديث والمعتزلة والشيعة وجميع الخوارج إلى أن الإيمان …

→ "Diğer fakihler, Ehl-i hadis, Mu'tezile ve Hâricîlerin çoğunluğu ise imanın … olduğu görüşünü kabul etmiştir."

- **Hata:** الشيعة tamamen düşmüş; جميع الخوارج ("bütün Hâricîler") "Hâricîlerin çoğunluğu" olmuş. Şâmile ve TYEK Arapçası aynı; nüsha farkı yok.

**Ders:** Fırak eserinde "kim bu görüştedir" listesi eserin bilgi yüküdür. Listedeki her ad ve her nicelik sözü (كل، جميع، سائر، طوائف من، بعض) tek tek sayılıp karşılanır.

### 3.4 Kişi ve özne kayması: kulların fiilleri, c2 [711]-[716], S.374-376 ([Şâmile 3/32](https://shamela.ws/book/6521/333))

- ويتوعدهم على التقصير في ذلك بالضرب: hasta, ayağını kesecek yardımcılarını iş yarım kalırsa dövmekle tehdit eder. Türkçe "dövmekle … tehdit etse bile bu işi bırakma isteğine iltifat etmemelerini": tehdidin yönü ters.
- مضطرا مختارا مكرها: örneğin bütün noktası kişinin aynı anda hem muzdar, hem muhtar, hem mükreh olması. Türkçede "muhtar" düşmüş, "mükreh" ikiye bölünmüş. أكلة (kangren) "hastalıklı tırnak" olmuş.
- رجلا من كبار المعتزلة وهو عباد بن سلمان تلميذ هشام: "Mu'tezile'nin önde gelenlerinden" Abbâd'ın sıfatıdır. Türkçede Hişam'a geçmiş. سلمان notsuz "Süleyman" yapılmış.
- لا يجوز أن يقال إن الله تعالى خلق من الناس ولا الجن ولا الملائكة سعيدا (Abbâd'ın görüşüne göre "Allah insanlardan, cinlerden, meleklerden hiçbir mutlu kul yarattı" denemez) → "Allah cinleri ve melekleri değil, insanları said olarak yaratmıştır şeklinde denilmesi caiz değildir": ilzâm anlaşılmaz hale gelmiş.

### 3.5 Sert dil ve başlıklar, c3 [648]-[649], [724]-[728] ([Şâmile 4/146](https://shamela.ws/book/6521/593))

- **İyi:** İbn Hazm'ın sert nitelemeleri genel olarak yumuşatılmamış: القول الفاحش الملعون → "lanetli çirkin görüş", ضلال وباطل → "sapıklık ve batıl".
- **Başlık:** "Şîa'nın Rezilliklerinin Açıklanması" başlığı Arapçada vardır: ذكر شنع الشيعة, ذكر شنع المعتزلة. Kelime شنع'dir (çirkin, kınanacak görüşler), فضائح değil. "Rezillik" ahlâkî alçaklık çağrıştırır ve daha serttir. Aynı bölümde شنع bir yerde "büyük çirkinliklere/günahlara" diye verilmiş: "günah" yanlış.
- **Hata:** لعمري لقد طرد أصل المعتزلة (İbn Hazm: "Ömrüme andolsun, o Mu'tezile'nin ilkesini sonuna kadar tutarlı uygulamıştır") → "O, Mu'tezile'nin temel görüşünü bile geçmiştir". طرد (ıttırâd) kelâmda bir ilkeyi istisnasız uygulamaktır. Anlam neredeyse ters, لعمري düşmüş.
- **Atlama örüntüsü:** ألبتة, أصلا, مجرد gibi pekiştiriciler pek çok yerde düşmüş: لا يقدر ألبتة, تعجيز مجرد. Olumsuz cümlede ألبتة "elbette" diye çevrilmiş ([717]). Sonuç: İbn Hazm'ın kesinlik vurgusu hafifliyor.
- **Başlık:** الكلام في الأحوال مع الأشعرية ("Ahvâl konusunda Eş'arîlerle tartışma") → "Eş'arîler ve Onlara Uyanlara Göre Haller (Ahvâl) Konusu". مع "göre" olunca bölüm bir Eş'arî anlatımı gibi görünüyor. Oysa bölüm bir reddiye.

### 3.6 Ru'yet, c2 [459]-[465], S.242-244 ([Şâmile 3/2](https://shamela.ws/book/6521/303))

- **İyi:** Kilit terim Arapçasıyla korunmuş: "Eyvah yakalandık. (mudrakûn)". İbn Hazm'ın idrâk ile ru'yet ayrımı bu kelimeye dayanır.
- **Atlama:** Mücâhid'e atfedilen görüşten sonra gelen وعذره في ذلك أن الخبر لم يبلغ إليه ("bu konudaki haber ona ulaşmamıştı; mazereti budur") düşmüş. Bu cümle müellifin bir âlimi savunmasıdır; düşünce yalnız suçlama kalır.
- **Sayı:** اعترض بعض المعتزلة وهو أبو علي الجبائي (itiraz eden tek kişi: Cübbâî) → "Cübbâî de dâhil olmak üzere Mu'tezile'den bazı kimseler".
- **Cedel terimi:** سوء وضع (delilin yanlış kurgulanması) → "onu zelil eden bir kötülük".
- **Sessiz düzeltme:** Arapçada الحسن بن محمد النجار, Türkçede notsuz "Hüseyin b. Muhammed en-Neccâr".

## 4. Notlar

- **Güçlü:** Kişi, fırka ve yer notları kısa, kaynaklı (DİA, Yâkût) ve çoğunlukla tarafsız ("İbn Hazm … eleştirmektedir"). Hadisler tahrîc edilmiş. Tevrat/İncil yeri verilmiş. Emin olunmayan tarih `[?]` ile işaretlenmiş.
- **Zaaf:** Notlar kitap sonunda; okur sürekli cilt sonuna gider. Az da olsa değer yüklü ifadeler var (ör. Ebû Bekr er-Râzî için "cüretkâr görüşleri", "dönemin hoşgörü ortamı"). Not 66 (Fısıh) kaynaksız ve İbn Hazm'ın söylediği yerle ilgisiz bir ansiklopedi parçası.
- **Nüsha notu azlığı:** "(Mütercim)" imzalı 4 nüsha notu iyi örnek ("Beyrut 1996 neşrinin tercihini esas aldık"). Ama Şâmile ile ayrılan başka yerler (ابن عون / برغوث; Hasan / Hüseyin; سلمان / Süleyman) notsuz düzeltilmiş ya da notsuz bırakılmış.
- **Âyet atfı:** 10 atıfta sûre adı ile numarası uyuşmuyor (§ 2).

## 5. Hata ve zaaf tablosu

| # | Yer | Arapça | Tercüme | Tür | Ders |
|---|---|---|---|---|---|
| 1 | c1 [356] | كان الفرض عليكم | "size (yahudi ve hıristiyanlara)" | Muhatap | Zamir mercii Arapçadan; not ile metin uyumu |
| 2 | c1 [354] | متلبس عليها | "teşebbüs etmiştir" | Etken/edilgen | Edilgen yapı korunur |
| 3 | c1 [355]-[356] | وفي هذا ما فيه، ووقعتم | yok | Atlama | Kapanış kalıpları çevrilir |
| 4 | c1 [679] | كل من قتل قابيل نفاديه | "savaşıp mücadele eden … önder kılınacaktır" | Anlam, notla çelişki | Alıntı Arapçadan; not ile metin aynı şeyi söyler |
| 5 | c2 [1386] | والشيعة وجميع الخوارج | Şîa yok; "Hâricîlerin çoğunluğu" | Liste/nicelik | Görüş sahipleri tek tek sayılır |
| 6 | c2 [711] | ويتوعدهم على التقصير | "tehdit etse bile" | Anlam ters | Şart ve tehdidin yönü |
| 7 | c2 [714] | رجلا من كبار المعتزلة وهو عباد | sıfat Hişam'a | Kişi kayması | Sıfatın kime gittiği |
| 8 | c2 [716] | خلق من الناس ولا الجن ولا الملائكة سعيدا | "cinleri ve melekleri değil, insanları" | Anlam | İlzâm cümlesi |
| 9 | c2 [461] | وعذره … أن الخبر لم يبلغه | yok | Atlama | Müellifin savunma cümlesi düşmez |
| 10 | c2 [465] | بعض المعتزلة وهو الجبائي | "bazı kimseler" | Sayı | Tek kişi tek kalır |
| 11 | c2 [462] | سوء وضع | "zelil eden bir kötülük" | Cedel terimi | Cedel terimi terimle karşılanır |
| 12 | c3 [724] | لعمري لقد طرد أصل المعتزلة | "temel görüşünü bile geçmiştir" | Kelâm terimi, atlama | Iṭṭırâd = tutarlı uygulama |
| 13 | c3 başlık | ذكر شنع … | "Rezillikleri" | Ton | Başlık müellifin kelimesine sadık |
| 14 | c3 başlık | الكلام في الأحوال مع الأشعرية | "Eş'arîlere göre" | Başlık | مع = "ile tartışma" |
| 15 | çeşitli | ألبتة، أصلا، مجرد | düşmüş; ألبتة → "elbette" | Pekiştirici | Kesinlik sözleri korunur |
| 16 | c2 [461], [714] | الحسن، سلمان | "Hüseyin", "Süleyman" | Sessiz düzeltme | Ad düzeltmesi notla |
| 17 | notlar | — | "Tevbe 7/40", "Enfâl 6/23" vb. 10 atıf | Atıf | `sure_kontrol.py` |
| 18 | dizgi | — | "hissettiğindebağırmalarına", "insanlarısaid", "zhurunun" | Redaksiyon | Son okuma turu |

## 6. Güçlü yanlar (korunacaklar)

1. **İki dilli baskı ve paragraf numarası:** Okur her paragrafın Arapçasına karşı sayfadan ulaşır.
2. **Kitab-ı Mukaddes alıntısı müellifin Arapçasından:** Polemiğin dayandığı metin korunur. Bugünkü metin notta "Krş." ya da "Günümüz Tevrat'ında" diye verilir. Kelime farkına dayanan itirazda Arapça kelime metne konur.
3. **Muhatabın parantezle açılması:** "sizler (müslümanlar)" düzeni, doğru uygulandığında çok sesli metni okunur kılar.
4. **Terimin Arapçasıyla korunması:** "(mudrakûn)", "(kuvve)", "(muhdes)", "(ahvâl)".
5. **Sert dil yumuşatılmamış:** Müellifin tonu okura ulaşıyor. Yalnız pekiştiricilerin düşmesi tonu yer yer hafifletiyor.
6. **Emin olunmayanın işaretlenmesi:** Vefat tarihlerinde `[?]`.
7. **Nüsha tercihini söyleyen imzalı not:** "Beyrut 1996 neşrinin tercihini esas aldık (Mütercim)".
