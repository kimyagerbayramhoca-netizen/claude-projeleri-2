# Şerhu'l-Mevâkıf tercümesinin incelenmesi

SKILL.md'deki matn-şerh ve kelâm/cedel metinlerine dair kuralların dayanağı. Mevâkıf şerhi iç içe iki metindir: Îcî'nin matnı ile Cürcânî'nin şerhi aynı cümlenin içinde yer yer kelime kelime örülür. Metin ağır bir cedel diliyle yazılmıştır (nakz, hill, men', mülâzeme, mukaddem/tâlî). Tercümenin güçlü ve zayıf yanları da bu iki katmanda görülür.

**İncelenen eser:** Adudüddîn el-Îcî (ö. 756/1355), *el-Mevâkıf*, ve Seyyid Şerîf el-Cürcânî (ö. 816/1413), *Şerhu'l-Mevâkıf*. Türkçesi: Ömer Türker, *Mevâkıf Şerhi*, Türkiye Yazma Eserler Kurumu Başkanlığı Yayınları 45 (Dinî İlimler 5), 3 cilt. Baskılar 2015, 2021 ve 2025; incelenen PDF'ler 3. baskıdır. Kitap iki dillidir: çift sayfada Türkçe, karşıdaki tek sayfada Arapça. Paragraflar `[n]` ile iki yüzde aynı numarayla verilir.

**Yöntem:** Kullanıcının verdiği üç cilt PDF'i `pdftotext` ile çıkarıldı. Türkçe sayfalar ayrıldı, sayımlar grep ile yapıldı. Eser Şâmile'de bulunmadığı için Arapça yalnızca TYEK'in karşı sayfasından, sayfa görüntüsüyle okundu. Yedi pasaj bir Sonnet ajanı tarafından cümle cümle karşılaştırıldı. "Kesin" denen bulguların hepsi Opus tarafından Arapça sayfa görüntüsünde yeniden okunarak doğrulandı. Telifli metin depoya konmadı; aşağıdaki alıntılar inceleme için kısa tutuldu.

## Tercüme mantığı (özet)

**Az müdahale, metne güven.** Okur kelâm ve felsefe bilen okurdur. Şerh zaten matnı açtığı için mütercim ayrıca açıklamaz ve parantezi neredeyse hiç kullanmaz. Sadakatin birimi kelimenin aidiyetidir: cümle Türkçede yeniden kurulur, ama her kelime Arapçadaki sahibinin rengini taşır (matn kırmızı, şerh siyah). Terim politikası iki katmanlıdır: felsefe ve mantıkta çağdaş Türkçe ("bilgi", "zorunlu", "önbitişen"), kelâm ve cedelde Arapça terim (nakz, hill). Notlar az ve amaçlıdır: çeviri kararının gerekçesi ve nüsha düzeltmesi. **Bedeli:** Eklemeler görünmez kalır (kişi adları matnın içinde). Önsözdeki terim notu vaadi uygulanmamıştır. Hatalar uzun tanım ve tasnif cümlelerinin olumsuzluk ve dallarında toplanır. Dört tercümeyle karşılaştırma: `dort-tercume-karsilastirmasi.md`.

## 1. Künye ve mütercimin ilkeleri (c1 önsöz)

1. Esas metinler: Bulak 1266 (mücerret) ve Kahire 1325/1907 (Hasan Çelebî ve Siyâlkûtî hâşiyeleriyle) baskıları.
2. Yazmalar: Damad İbrahim Paşa 801 ve Yusuf Ağa 4714. Yusuf Ağa nüshası h. 807 tarihlidir ve müellif hattı olabilir.
3. Terimler "orijinal haliyle" kullanılmış. Mütercim metnin kendini açımlamasına güvenir: şerh zaten matnı açıklar, tercüme ayrıca açıklama yapmaz.
4. "Okumayı ağırlaştıran parantezler" atılmıştır. Matn kırmızı, şerh siyah basılır. Arapçada da aynı renk düzeni vardır.
5. Vaat: "Metinde kullanılan cedel terimlerinin tanımlarını … *Ta'rîfât*'tan tercüme ederek dipnotlarda verdik." Bu vaat uygulamada yerine gelmemiştir (§ 4).
6. "Mutlak ilim" kararı: başlıktaki *el-ilmü'l-mutlak* "mutlak bilgi" değil, yalnızca "bilgi" diye çevrilmiş; gerekçesi c1 not 10'da. İyi uygulama. Ancak gövdede ([102]-[108]) aynı terim "mutlak bilgi" olarak geçer ve bunun için not yoktur.

## 2. Sayımlar (Türkçe sayfalar, yaklaşık)

| Öğe | Sayı | Ne gösteriyor |
|---|---|---|
| Kitap sonu NOTLAR | 46 + 45 + 402 = 493 | Notlar her cildin sonunda; sayfa altında değil. |
| c3 notlarında âyet künyesi | ~346-366 / 402 | c3 notlarının neredeyse tamamı âyet yeri. |
| Hadis kaynağı notu | 1 (c3 not 189, Buhârî) | Metinde onlarca hadis geçer (dolunay hadisi, "الأئمة من قريش", Huneyn recezi); tahrîc yok. |
| *Ta'rîfât* adı geçen not | 0 | Önsözdeki vaat uygulanmamış. Kaynaksız kısa terim notları var (c1 ~14, c2 ~5, c3 ~0). |
| Nüsha/baskı notu | c2 ~16, c3 ~10 | "Tercümeye esas alınan baskıda yanlışlıkla … yazılmış; doğrusu …", Yusuf Ağa 4714 varak numarasıyla. İyi uygulama. |
| Yuvarlak parantez | ~673 | Çoğu (s.a.) / (a.s.). Fasl'da ~7.500. Önsözdeki "parantezleri attık" ilkesi uygulanmış. |
| Köşeli parantez | ~387 | Çoğu mütercim başlığı: Arapçada başlığı olmayan maksatlara "[Bir Cevher-i Ferd Altı Cevherle Çevrilidir]" gibi. Kural tutarlı ama önsözde açıklanmamış. |
| münâkaza / nakz / muâraza | 6 / 130 / 89 | Cedel terimleri metinde Arapçasıyla duruyor, notta tanımlanmıyor. |
| "deriz ki" / "denirse" / "derse" / "Cevap:" | 168 / 109 / 167 / 156 | Cedel kalıpları sabit karşılıklarla verilmiş. |
| "Şayet" / "yani" | 362 / 1.724 | "yani" çoğunlukla Cürcânî'nin أي açımı. |
| "Îcî" / "Cürcânî" / "Yazar" | 113 / 174 / ~54 | المصنف bir "Yazar" bir "Îcî". "Yazar" şârihi de çağrıştırır. |
| "bilgi" / "ilim" | 1.705 / 281 | علم → "bilgi" kararı tutarlı. |
| mahiyet / cevher / araz | 1.275 / 1.049 / 1.313 | Kelâm terimleri korunmuş. |
| Tutarsız âyet atfı (sûre adı ≠ numara) | 9 | "el-Enfâl 6/52" (En'âm), "el-Kehf 17/57", "el-Mâide 4/93" (Nisâ), "el-İnfitâr 85/14", "en-Necm 55/31", "es-Secde 75/10", "eş-Şûrâ 26/20" (Şuarâ), c3 not 34 "Âl-i İmran 2/6" (Kamer 54/14), not 35 "Âl-i İmran 2/8" (Tâhâ 20/39). `scripts/sure_kontrol.py` bulur. |

## 3. Örnek karşılaştırmalar (Arapça: TYEK karşı sayfası)

### 3.1 Matn/şerh renk ayrımı (yedi pasajın hepsi)

Bu tercümenin en güçlü yanı. Renk, Türkçe söz dizimini değil, **Arapçadaki kelimenin kimliğini** izliyor. Kelime sırası değişse de şerh ibaresi siyah kalıyor; başlığın içinde bile:

- c3 [334]: منه (matn) بل منهما (şerh) → "ondan [kırmızı] hatta ikisinden [siyah]".
- c2 [1111] başlık: المقصد الرابع في حجة [kırmızı] جمهور [siyah] المتكلمين [kırmızı] على مذهبهم [siyah] → "Kelâmcıların [kırmızı] Çoğunluğunun Kendi Görüşleri Hakkındaki [siyah] Delili [kırmızı]".
- c1 [120]: ولا مشاحة [kırmızı] أي لا مضايقة ولا منازعة [siyah] في الاصطلاح [kırmızı] → Türkçede de iki yana dağıtılmış.

Küçük sapmalar: c3 [1325]'te bir matn cümlesi ("mefsedetleri ortaya çıkarır") tamamen siyah basılmış; c3 [427]'de fiil fazladan kırmızı.

**Zaaf:** Renk bilgiyi taşıyan tek işarettir. Renksiz bir baskıda ya da e-kitapta, Türkçe tırnağın içinde toplanan matn ve şerh sözü tümüyle Îcî'nin sözü gibi okunur.

### 3.2 Olumsuzluğun yer değiştirmesi: basît cisim, c2 [1109], S.768/769

> نعم إذا جعل المبحوث هو الجسم المفرد وهو الذي لا يتركّب من أجزاء هي أجسام

→ "Evet, söz konusu edilen şey, cisim olmayan parçalardan bileşen şey anlamında müfred cisim olursa"

- **Hata:** Arapçada olumsuzluk yüklemdedir ("cisim **olan** parçalardan bileşmeyen"). Türkçede parçaya geçmiş ("cisim **olmayan** parçalardan bileşen"). Okur müfred cismi heyûlâ ve sûret gibi cisim olmayan parçalardan bileşik sanır. Tanım tersine dönmüş.

### 3.3 Atlama: sivrisinek ve okyanus, c2 [1113], S.770/771

> وأما بطلان اللازم فلأنه … يوجب أن يكون شقّ البعوض بإبرته للبحر المحيط إعداماً لذلك البحر وإيجاداً لبحرين آخرين

→ "Gereken, iğne ucuyla denizi yarmanın o denizi yok edip iki başka deniz meydana getirmek oluşunu gerektirir."

- **Atlama:** البعوض (sivrisinek) ve المحيط (kuşatan okyanus) düşmüş. Delilin gücü en küçük canlının iğnesiyle en büyük denizin ikiye bölünmesindedir. "İğne ucuyla" kimin eylemi olduğu da belirsizleşmiş.
- **Terim:** اللازم bu cümlede "Gereken", c3 [432]'de "bu sonuç". التالي ise "ardbitişen". Aynı terim üç ayrı kılıkta.

### 3.4 Kelâm terimi: icâb ≠ zorlama, c3 [427], S.244/245

> وقالت المعتزلة أي أكثرهم: هي واقعة بقدرة العبد وحدها على سبيل الاستقلال بلا إيجاب بل باختيار

→ "… tek başına kulun kudretiyle herhangi bir zorlama olmaksızın, ihtiyarla gerçekleşir"

- **Hata:** إيجاب burada fiilin kudretten zorunlu olarak sudûrudur (icâb, mûcib bi'z-zât). "Zorlama" ise ikrah ya da cebr demektir; cebr-ihtiyâr tartışmasında okuru yanlış kavrama götürür. İki paragraf sonra ([429]) aynı kavram على سبيل الوجوب "zorunluluk" diye doğru verilmiş.

### 3.5 Olumsuzluk düşmesi: tasnif cümlesi, c3 [430], S.246/247

> وذلك إما مع اتحاد المتعلقين … أو دونه أي دون الاتحاد وحينئذٍ فإما مع كون إحداهما متعلقة للأخرى أو لا

→ "… iki kudretin nesnesi birdir ya da bir değildir. Nesnenin bir oluşu, ya iki kudretten birinin diğerine bağlı oluşuyla birliktedir ya da değildir."

- **Hata:** Bağımlılık ayrımı "birlik **bulunmadığı** hâl" içindir (دونه … وحينئذٍ). Türkçede "nesnenin bir oluşu" denmiş. Aynı paragrafın sonunda Türkçe, Kâdî'nin görüşünde "iki kudretin nesnesinin bir olmadığı"nın varsayıldığını doğru söyler; böylece metin kendi içinde çelişir.
- **Dizgi:** "yüce Allah'ın Allah'ın kudretinden", "mezheplerin zaptının yapmaktır".
- **Kalıp:** فإن قيل … قلنا → "dersen ben şöyle derim". Edilgen "denirse" ve çoğul "deriz" kalıbı, c1'deki فإن قلت … قلت kalıbıyla aynılaşmış.

### 3.6 Matn içinde işaretsiz ad açma, c3 [428]-[430], S.244-247

> فقال الأستاذ … وقال القاضي … كمذهب الأستاذ منّا والنجار

→ "Üstâd Ebû İshâk el-İsferâînî … Kâdî Ebû Bekir Bâkıllânî … bizden Üstad Ebû İshak el-İsferâînî'nin ve Mu'tezile'den Neccâr'ın"

- **Zaaf:** Tespitler kelâm geleneğine uygun ve doğru. Ama ad Arapçada yoktur, işaret ve not yoktur, üstelik **kırmızı (matn) rengin içinde** durur. Okur adları Îcî'nin yazdığını sanır. Aynı örüntü: الجبائيان → "Ebû Ali el-Cübbâî ve Ebû Haşim el-Cübbâî" (c3 [1328]); ثم إنه أيّد → "Sonra Îcî" (c1 [162]); القاضي الأرموي → "Kâdî Sirâcüddîn Urmevî" (c1 [163]); "طائفة" → "Bir grup kelâmcı" (c3 [428]).
- **İmla:** Aynı iki sayfada "Üstâd Ebû İshâk el-Isferâînî" ve "Üstad Ebû İshak el-İsferâînî".

### 3.7 Cedel terimi ve kip: tenezzül, c1 [118], S.168/169

> وإنما عرّفه به بعد تنزّله عن كونه ضرورياً

→ "Râzî yalnızca bilginin zorunlu olduğundan vazgeçecek olsa bilgiyi böyle tarif etmiştir."

- **Hata:** تنزّل cedelde iddiadan tartışma gereği geri inmektir (tenezzül, taviz). Râzî bilginin zarûrî olduğu görüşünü terk etmemiştir. Arapça olmuş bir şeyi anlatır ("ancak tenezzül ettikten sonra tarif etti"), Türkçe ise farazî bir şart kurmuştur. Hem kip hem terim kaymış.

### 3.8 Rü'yet ve imâmet: mezhebî dil ve hadis, c3 [329]-[335], [1320]-[1330]

- **İyi:** Fırka adları ve mezhebî cümleler aynen: "هذا ما تفرّد به أهل السنة" → "Bu, sadece Ehl-i Sünnetin savunduğu bir görüştür"; "ومنعه الخوارج وبعض المعتزلة" → "Hâricîler ve bir kısım Mu'tezile bu şartı reddetmiştir". Sertleştirme ya da yumuşatma yok. تعالى "yüce Allah", سبحانه "eksikliklerden münezzeh olan Allah" diye ayrı tutulmuş.
- **Kayma:** المنكرين (rü'yeti inkâr eden müslüman fırkalar) → "inkârcılar"; المنتسبين إلى الملة → "din mensupları". İkisi de muhatabı İslâm dışına iter.
- **Alıntı işareti:** إذ النساء «ناقصات عقل ودين» → "zira kadınlar akıl ve dince eksiktir". Arapçadaki tırnak ve hadis alıntısı niteliği düşmüş; Îcî'nin kendi hükmü gibi okunuyor. "السمع والطاعة ولو عبداً حبشياً" işaretsiz olarak hadisin tam metniyle tamamlanmış.
- **Dil katmanı:** ذو رأي وبصارة → "inisiyatif sahibi"; شعائر الإسلام → "İslâm sembolleri"; الاصطلاحات → "terminoloji". Bunlar çağdaş ve yabancı kelimeler; c1'de aynı formül ولا مشاحة في الاصطلاح "ıstılahta kısıtlama yani sıkıntı ve tartışma yoktur", c2'de "Terminolojide zorlama olmaz".
- **Ad:** يوم السقيفة → "Benû Sakîfe günü". Olay Sakîfetü Benî Sâide'dir; "Benû Sakîfe" Sakîf kabilesini çağrıştırır.

## 4. Notlar

- **Güçlü:** Çeviri tercihini gerekçelendiren terim notları: not 10 (mutlak ilim → bilgi), 11 (mârifet bilgiyle karşılanmadı), 39-40 (muvâtaât → "tam örtüşme", "kara-olma"), 44 ("lâ yezâl" → "ebed"). Not 46'da zirâ' "metre" diye çevrilmiş; gerekçe: teselsül örneğinde ölçü tartışmanın özü değil, anlatımı kolaylaştırıyor. c2 ve c3'te nüsha notları Yusuf Ağa 4714'ün varak numarasıyla veriliyor. Notların tonu tarafsız ve teknik.
- **Vaat ile uygulama farkı:** Önsöz cedel terimlerinin tanımlarının *Ta'rîfât*'tan notlarda verildiğini söylüyor; 493 notun hiçbirinde *Ta'rîfât* adı geçmiyor. nakz (130 kez), hill, men', muâraza (89) için ilk geçtikleri yerde not yok. Denetlenen tek kısa tanım notu (c1 not 21, takyîdî mürekkep) *Ta'rîfât*'la içerikçe uyumlu ama birebir tercüme değil ve kaynaksız. (2015 ve 2021 baskılarında durumun farklı olup olmadığı bilinmiyor.)
- **Hadis tahrîci yok:** c3'te yalnız 1 hadis kaynağı notu var.
- **Âyet atfı:** 9 atıfta sûre adı ile numarası uyuşmuyor (§ 2).
- **Çağrısız eklemeler notla bildirilmiyor:** kişi adı açma, kitap adı genişletme (الأبكار والنهاية → *Ebkâru'l-Efkâr* ve *Nihâyetü'l-Ukûl*), hadis tamamlama.

## 5. Hata ve zaaf tablosu

| # | Yer | Arapça | Tercüme | Tür | Ders |
|---|---|---|---|---|---|
| 1 | c2 [1109] | لا يتركّب من أجزاء هي أجسام | "cisim olmayan parçalardan bileşen" | Olumsuzluk kayması | Olumsuzluğun kapsamı Arapçayla yan yana denetlenir |
| 2 | c3 [430] | أو دونه … وحينئذٍ فإما | "Nesnenin bir oluşu" | Olumsuzluk düşmesi | Tasnif cümlesinde dal dal eşleştirme |
| 3 | c3 [427] | بلا إيجاب بل باختيار | "zorlama olmaksızın" | Kelâm terimi | İcâb ≠ ikrah/cebr |
| 4 | c1 [118] | بعد تنزّله عن كونه ضرورياً | "vazgeçecek olsa" | Cedel terimi, kip | Tenezzül = taviz; olmuş iş farazî yapılmaz |
| 5 | c2 [1113] | شقّ البعوض بإبرته للبحر المحيط | "iğne ucuyla denizi" | Atlama | Misalin unsurları düşmez |
| 6 | c3 [428]-[430], [1328]; c1 [162]-[163] | الأستاذ، القاضي، الجبائيان، ثم إنه، الأرموي | Ad açılmış, matn renginde, işaretsiz | İşaretsiz ekleme | Ad açma köşeli parantezle ya da notla |
| 7 | c3 [1326] | «ناقصات عقل ودين» | Tırnaksız düz hüküm | Alıntı işareti | Hadis alıntısı alıntı olarak kalır |
| 8 | c3 [329]-[330] | المنكرين، المنتسبين إلى الملة | "inkârcılar", "din mensupları" | Mezhebî ton | Müslüman fırka İslâm dışına itilmez |
| 9 | c3 [1324], [1322]; c2 [865] | ذو رأي وبصارة، شعائر، الاصطلاحات | "inisiyatif", "sembol", "terminoloji" | Dil katmanı | Yerleşik ıstılah kullanılır |
| 10 | c1, c2, c3 | اللازم، المصنف، جمهور، ولا مشاحة في الاصطلاح | "Gereken"/"sonuç"; "Yazar"/"Îcî"; "cumhur"/"çoğunluk"; iki ayrı cümle | Terim tutarsızlığı | Tek karşılık sözlüğü |
| 11 | c3 [1329] | يوم السقيفة | "Benû Sakîfe günü" | Ad | Yer/olay adı tam |
| 12 | önsöz + notlar | — | *Ta'rîfât* tanım notu 0 | Vaat-uygulama | Önsözdeki usul denetlenir |
| 13 | notlar | — | "eş-Şûrâ 26/20", "el-Kehf 17/57" vb. 9 atıf | Atıf | `sure_kontrol.py` |
| 14 | c3 [1325], [427] | — | Matn siyah / fiil fazla kırmızı | Renk | Renk sınırı kelime kelime |
| 15 | dizgi | — | "yapma duruma", "Allah'ın Allah'ın", "zaptının yapmaktır", "kulların filleri", "Cevher-i Fert", c2 S.768 çökmüş satır | Redaksiyon | Son okuma turu |

## 6. Güçlü yanlar (korunacaklar)

1. **Matn/şerh renginin Arapça kelimeyi izlemesi:** Cümle Türkçe söz diziminde yeniden kurulsa bile her kelime Arapçadaki aidiyetinin rengini taşır. Renkli baskı yapılamıyorsa aynı ilke başka bir işaretle (kalın/düz, farklı yazı tipi) uygulanır.
2. **Cürcânî'nin أي açımının "yani" ile sabit verilmesi:** Okur şerhin matnı nerede açtığını görür.
3. **Terim ayrımı:** الجزء الذي لا يتجزأ → "bölünmeyen parça", الجوهر الفرد → "cevher-i ferd"; تمييز'in iki yönü "ayrışma" / "ayrıştırma"; الملازمة → "gereklilik ilişkisi" ciltler arasında aynı.
4. **Gerekçeli terim notları:** "mutlak ilim → bilgi", "mârifet", zirâ' → "metre" kararları notta açıklanmış.
5. **Nüsha notları:** Esas baskıdaki yanlış, müellif hattı olabilecek yazmanın varak numarasıyla düzeltilip notta söylenmiş.
6. **Mezhebî dilin olduğu gibi aktarılması:** Ehl-i Sünnet, Mu'tezile, Hâricî, filozof görüşleri yorumsuz.
7. **Parantez tasarrufu:** Önsözdeki ilke uygulanmış; okur parantez yığınına boğulmuyor. Bedeli: eklemeler hiç işaretlenmiyor (§ 3.6). Doğru denge, parantezi az ama tutarlı kullanmaktır.
