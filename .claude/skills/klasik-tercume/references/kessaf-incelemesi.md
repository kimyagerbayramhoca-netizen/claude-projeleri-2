# Keşşâf tercümesinin incelenmesi

SKILL.md'deki kuralların dayandığı gözlemler. Kural koyarken ya da bir tercih tartışılırken buraya bak; günlük tercümede SKILL.md yeter.

**İncelenen eser:** Zemahşerî, *el-Keşşâf 'an hakāiki ğavâmizi't-tenzîl* (Metin-Çeviri), ed. Murat Sülün, Türkiye Yazma Eserler Kurumu Başkanlığı Yayınları 70, Dinî İlimler Serisi 7, İstanbul 2016-2020, 6 cilt.

**Yöntem:** Altı cildin metni `pdftotext -layout` ile çıkarıldı. Türkçe satırlar cilt cilt sayıldı. Cilt 2-4 ve 5-6 birer Sonnet ajanına tarandırıldı; ajanların sayıları ve sayfa atıfları grep ile yeniden kontrol edildi. Arapça metin PDF'te bozuk çıktığı için Şâmile'deki neşirden alındı (book 23627: Keşşâf, *el-İntisâf* ve *el-Kâfi'ş-şâf* ile). Şüpheli yerlerde basılı sayfanın görüntüsüne bakıldı. Cilt 2 ve 3'ten seçilen yedi pasaj ayrıca Arapçayla cümle cümle karşılaştırıldı (§ 4.6); öteki dört ciltten on yedi pasaj da (§ 4.7). Telifli metin depoya konmadı; aşağıdaki alıntılar inceleme için kısa parçalardır.

## Tercüme mantığı (özet)

Ekip işi, **anlam birimiyle** tercüme. Okur tefsir okurudur: sûrenin meali başta verilir, açıklama ardından gelir ve Türkçe mealin sırasını izler. Arapça cümle bölünür, sıra değişir; paragraf numarası iki yüzde eşli kalır. Eklemeler köşelidedir ve çoğu Tîbî hâşiyesine dayanır, ama atıfsızdır. Nahiv ve belâgat terimleri korunur; kalıplar altı cilt boyunca sabittir. Notlar ilk ciltte az, son ciltte çoktur. **Bedeli:** On sekiz elin tutarlılığı ciltten cilde kayar (işaret, imla, terim). Hatalar somut adlarda, eş yazımlı kelimelerde, kipte ve hüküm cümlesinde toplanır. Dört tercümeyle karşılaştırma: `dort-tercume-karsilastirmasi.md`.

## 1. Künye ve ekip

| Cilt | Kapsam (yaklaşık) | Mütercimler |
|---|---|---|
| 1 | Fâtiha-Âl-i İmrân başı | Coşkun, Ö. Çelik, N. Çağıl, A. Bebek |
| 2 | Nisâ-A'râf | Hatip, Erdoğan, Çelik-Temizer, Coşkun, Ateş |
| 3 | Enfâl-Nahl | Coşkun, Bebek, Hatip, Sülün |
| 4 | İsrâ-Kasas | Coşkun, Çelik, Erdoğan, Gümüş, Bebek, Sülün-Çiçek, Çağıl |
| 5 | Ankebût-Câsiye | Alim, Yılmaz, Erdoğan, Bebek, Ateş, Çağıl, Temizer, Uzun |
| 6 | Ahkâf-Nâs | Çağıl, Hatip, Kaya, Çelik, Erdoğan, Uzun, Öztürk, Öğmüş; ayrıca "Son Okuma" ekibi |

Sayfa düzeni: çift sayfa Türkçe, tek sayfa Arapça. Paragraflar iki yüzde `[n]` ile eşli. Numara 6. ciltte cilt boyunca sürer ([3048]…). Satır numaraları 5'er 5'er verilir. Sûre başında âyetlerin meali numaralı satırlar halinde, kırmızı ve kalın basılır.

**Çok elden çıkmanın sonucu:** Ciltler arasında, hatta aynı ciltte bölümler arasında işaret, imla ve terim kayması var (§ 5). Bizde de birden çok mütercim ya da birden çok oturum varsa, işe başlamadan bir üslup sayfası (sözlük + işaret tablosu) yazılır. 6. ciltte "Son Okuma" ekibinin bunu kısmen yaptığı ölçülebiliyor: vefat tarihi köşeliden yuvarlağa geçmiş (292 → 2), "sıyga" "sîga" olmuş (42 → 1), "Hazret-i" yerini "Hz."ye bırakmış (469/6 → 205/272).

## 2. Editörün önsözündeki ilkeler (c1 s.14-15)

1. Metindeki her şey aktarılmıştır; hiçbir bölüm atlanmamıştır.
2. Âyet mealleri editöründür (üslup birliği tek elden).
3. Tercüme Arapçanın değil, Türkçe mealin sırasını izler.
4. Köşeli parantez mütercim ya da editör eklemesidir; çoğu Tîbî'nin *Fütûhu'l-gayb* hâşiyesine dayanır. Arapça metin kurulurken de Tîbî kullanılmıştır.
5. İstişhâd âyetleri mealiyle, gerekirse Arapçasıyla verilmiştir.
6. Şahit şiirlerin Arapçası Türkçe yüzde verilmemiştir (karşı sayfada vardır).
7. Kişiler meşhur adı ve vefat tarihiyle anılır.
8. Rivayetler ayrı bir çalışmanın konusudur; hadisler kontrol edilmiş, kaynağı tespit edilenler köşeli parantezle verilmiş, `[KT.b]` (kaynak tespit edilemedi) işareti konmuştur.
9. Dipnot yalnız çok gerekli yerlerde. Mezhebî farkları da gösteren geniş izahlar ileriye bırakılmıştır.

Bu ilkelerin uygulanışı (aşağıdaki sayımlar) kâğıttakinden farklı: 8 ve 9 ilk ciltten sonra değişmiş.

## 3. Sayımlar

Cilt başına satır sayıları (Türkçe yüz, grep):

| İfade | c1 | c2 | c3 | c4 | c5 | c6 | Ne gösteriyor |
|---|---|---|---|---|---|---|---|
| "/ ed." | 22 | 104 | 180 | 253 | 526 | 604 | Editör notu 27 kat artmış; "yalnız çok gerekli yerde" ilkesi terk edilmiş |
| "/ çev." | 18 | 13 | 16 | 35 | 57 | 105 | Mütercim notu mütercime göre; Çelik, Öğmüş, Öztürk'te ~0 |
| `KT.b` | 93 | 0 | 0 | 0 | 0 | 0 | Önsözdeki kural yalnız 1. ciltte uygulanmış |
| "okunmuştur" | 217 | 332 | 344 | 386 | 458 | 562 | Kıraat kalıbı sabit |
| "dersen" | 374-517 arası, her ciltte | | | | | | فإن قلت kalıbı sabit |
| "Mücbire" | 8 | 5 | 5 | 1 | 1 | 0 | Polemik ad aynen; sonlara doğru "Cebriyye" de giriyor |
| "Tıybî" / "Tîbî" | 0/6 | 8/1 | 13/1 | 5/1 | 6/1 | 9/2 | Hâşiye adı cilt başına 5-15 notta; eklemelerin çoğu atıfsız |
| "Gülnuş" | 1 | 2 | 1 | 1 | 2 | 3 | Yazma nüsha karşılaştırması notlarda |

ضمير الشأن'ın karşılıkları: c2 "durum zamiri" 2, "şan zamiri" 2; c3 1/2; c4 "durum zamiri" 2; c5 "şan zamiri" 3; c6 "durum (şan) zamiri" 1, "zamir-i şe'n" 1. Aynı terim dört biçimde.

قيل karşılıkları (c2/c3/c4): "… da söylenmiştir" 202/293/254, "denilmiştir" 106/118/79, "Bir görüşe göre" 20-25. "Rivayete göre" 134/132/151.

Saygı ifadeleri (c5/c6): (s.a.) 229/558, (s.a.v.) 0/0, (a.s.) 136/47, (r.a.) 54/68, "Rahimehullāh" 12/6 (yalnız fıkıh ihtilafında imamlar için), "Teâlâ" 388/152. Peygamber için uzun salavat hiç yok.

## 4. Örnek karşılaştırmalar

### 4.1 Fâtiha, Besmele [11]: açımlama ve sıra değişimi

Arapça ([Şâmile 23627/5](https://shamela.ws/book/23627/5)):

> قرّاء المدينة والبصرة والشأم وفقهاؤها على أنّ التسمية ليست بآية من الفاتحة ولا من غيرها من السور، وإنما كتبت للفصل والتبرك بالابتداء بها، كما بدأ بذكرها في كل أمر ذى بال، وهو مذهب أبى حنيفة رحمه اللَّه ومن تابعه، ولذلك لا يجهر بها عندهم في الصلاة. … وقالوا: قد أثبتها السلف في المصحف مع توصيتهم بتجريد القرآن، ولذلك لم يثبتوا (آمين) … وعن ابن عباس: «من تركها فقد ترك مائة وأربع عشرة آية من كتاب اللَّه تعالى»

Keşşâf tercümesi (c1, Coşkun ve ekibi):

> [11] Medine, Basra ve Şâm kıraat imamları ve fakihlerine göre; Besmele Fâtiha sûresinin bir âyeti olmadığı gibi diğer sûrelerden de bir âyet değildir. Her önemli işe başlanırken Besmele çekildiği gibi, bereketinden yararlanmak ve sûreleri birbirinden ayırmak için [sûrelerin başına da] Besmele yazılmıştır. Bu, Ebû Hanîfe Rahimehullāh [v.150/767] ve takipçilerinin görüşüdür. Bu sebeple, Hanefî mezhebinde namazda Fâtiha'nın başında Besmele sesli olarak okunmamaktadır. … İlk Müslümanlar Besmele'yi mushafa yazmışlardır. Oysa Kur'ân'dan olmayan hiçbir şeyi mushafa yazmamayı ilke edinmişlerdi; Âmîn! ifadesini de bundan dolayı mushafa yazmamışlardır. … İbn Abbâs (r.a.)'ın [v.68/688]; "Kim Besmele'yi terkederse Allah Teâlâ'nın kitabından 114 âyeti terketmiş olur." [Beyhakī, Şu'abu'l-îmân, IV, 24]

Tahlil:
- **Sıra:** للفصل والتبرك → "bereketinden yararlanmak ve sûreleri ayırmak için". Türkçede amaç sırası doğal olana çevrilmiş. Cümle de bölünmüş: Arapçada tek cümle olan "كتبت … كما بدأ" iki yan cümleye dağılmış.
- **Açımlama:** عندهم → "Hanefî mezhebinde"; السلف → "İlk Müslümanlar"; توصيتهم بتجريد القرآن → "Kur'ân'dan olmayan hiçbir şeyi mushafa yazmamayı ilke edinmişlerdi". Terim (tecrîd) düşmüş, yerine tanımı gelmiş. Bizde: tanım verilir, terim de `(tecrîd)` olarak yanında kalır.
- **Köşeli ekleme:** "[sûrelerin başına da]": Arapçada anlaşılan ama söylenmeyen yer. Doğru kullanım.
- **Kişi ve hadis:** vefat tarihi köşelide, kaynak köşelide. Editör notu 114/113 sayısının sorunlu olduğunu söylüyor (Besmele Tevbe'de yok). İçerik düzeltmesi dipnotta, metne dokunulmadan: doğru.

### 4.2 Bakara 7, hatm [184]-[185]: Mu'tezilî te'vil ve vecih numarası

Arapça ([23627/51](https://shamela.ws/book/23627/51), [/52](https://shamela.ws/book/23627/52)):

> فإن قلت: ما معنى الختم على القلوب والأسماع وتغشية الأبصار؟ قلت: لا ختم ولا تغشية ثمّ على الحقيقة، وإنما هو من باب المجاز. ويحتمل أن يكون من كلا نوعيه وهما الاستعارة والتمثيل. …
> فإن قلت: فلم أسند الختم إلى اللَّه تعالى وإسناده إليه يدل على المنع من قبول الحق والتوصل…

Keşşâf tercümesi (c1):

> [184] Şayet "Kalplere ve kulaklara mühür vurmak ve gözlere perde çekmek ne anlama gelir?" dersen, şöyle derim: Hakikatte mühür vurma ve perde çekme diye bir şey söz konusu değildir, aksine bu ifade bir mecaz türü olup mecazın her iki türünden de (isti'âre ve temsîl) olması mümkündür. [i] İsti'âre olduğu düşünülürse burada; onların kalplerinin ve kulaklarının sanki mühürle kapatılmış gibi olduğu… [ii] Âyetteki mühür ve perde çekme ifadelerinin temsil olduğu düşünülürse…
> [185] Şayet "Neden burada mühürleme fiili Allah'a isnat edilmiştir, oysa bu fiilin Allah'a isnat edilmesi, O'nun hakkı kabul etmekten, yolları ile hakka ulaşmaktan men ettiğine delâlet eder ki böyle bir şey çirkindir; Allah Teâlâ ise çirkin şeyleri yapmaktan münezzehtir…

Tahlil:
- **Kalıp:** فإن قلت…قلت → "Şayet "…?" dersen, şöyle derim:". Altı ciltte sabit. Tercümenin en güvenilir yeri.
- **Terim:** الاستعارة والتمثيل → "(isti'âre ve temsîl)": terim korunmuş, yuvarlak parantezde.
- **Vecih numarası:** Arapçada numara yok; mütercim `[i] [ii]` koymuş. Uzun vecih zincirinde okuru taşıyor. 6. ciltte `(i) (ii)`'ye dönmüş; biz köşeliyi sabit tutarız (ekleme olduğu için).
- **Mezhebî içerik:** Hatmın Allah'a isnadının mecaz olduğu, Allah'ın kulu haktan alıkoymaktan münezzeh olduğu aynen çevrilmiş, not yok. Doğru: tercüme müellifin sesini değiştirmez. Ama Sünnî okuyucunun karşı görüşü (İbnü'l-Münîr'in *İntisâf*'ı aynı neşirde, aynı sayfanın altında) hiç görmemesi eksik. Bizde: aynen çevir, ilk büyük kelâmî yerde dipnotla İntisâf'a işaret et.
- **Hata (c1 s.164, aynı bahsin devamı):** عصابة "sarık, baş bağı" anlamındayken "el-'isâbe / topluluk" çevrilmiş. Basılı sayfada da böyle (görüntüye bakıldı). Çok anlamlı kelimede bağlam kontrolü yapılmamış.

### 4.3 İhlâs 1 [3048]-[3049]: meal tefsire göre, i'rab tartışması

Arapça ([23627/2882](https://shamela.ws/book/23627/2882)):

> هُوَ ضمير الشأن، واللَّهُ أَحَدٌ هو الشأن، كقولك: هو زيد منطلق، كأنه قيل: الشأن هذا، وهو أنّ الله واحد لا ثانى له. فإن قلت: ما محل هو؟ قلت: الرفع على الابتداء والخبر الجملة. فإن قلت: فالجملة الواقعة خبرا لا بد فيها من راجع إلى المبتدإ، فأين الراجع؟ قلت: حكم هذه الجملة حكم المفرد في قولك «زيد غلامك» …

Keşşâf tercümesi (c6, Çağıl):

> 1. De ki: Şu; Allah, tektir.
> [3048] هو durum (şan) zamiridir; durum ise "Allah'ın tek" olduğudur. Tıpkı hüve Zeydün muntalıkun (Durum şu ki, Zeyd yola koyulmuştur.) demen gibi. Buna göre; "Durum şu ki, Allah tektir; asla bir ikincisi yoktur!" denmiş olmaktadır.
> [3049] Şayet "هو'nin i'râb konumu nedir?" dersen şöyle derim: Mübtedâ olmak üzere merfû' olup الله أحد cümlesi de haberdir. Şayet "Haber olarak yer alan cümlede mutlaka mübtedâya ait bir zamir bulunması gerektiğine göre, bu zamir nerede o zaman?" dersen şöyle derim: … senin Zeydün ğulâmuke (Zeyd senin delikanlındır.) sözündeki müfredin hükmüdür … bu yüzden, mutlaka ikisini birbirine bağlayan bir şey [zamir] olması gerekir.

Tahlil:
- **Meal tefsire bağlı:** "De ki: Şu; Allah, tektir." Zemahşerî *hüve*'yi zamîr-i şe'n saydığı için meal de öyle kurulmuş. Tefsirle meal çelişmiyor: doğru.
- **Lemma Arap harfiyle**, örnek cümle italik transkripsiyon + yuvarlak parantezde anlam: *hüve Zeydün muntalıkun* (Durum şu ki…). Bizim kuralımız da bu; yalnız anlamı köşeliye değil yuvarlağa koymuşlar (6. cilt alışkanlığı). Bizde anlam `[ ]` (ekleme), terim/asıl `( )`.
- **Terim:** "durum (şan) zamiri": iki karşılık birden; 2-5. ciltlerde başka biçimler (§ 3). Bizde tek karşılık: *zamîr-i şe'n*, ilk geçişte "[durum zamiri]".
- **Köşeli ekleme:** "[zamir]": Arapçadaki مما يصل بينهما'nın neyi kastettiği. Tîbî'deki açıklamaya uygun.
- Aynı sûrenin devamında editör notları içeriği düzeltiyor (İhlâs Kur'ân'ın tamamına değil üçte birine denk), kefâet ve *vâcibu'l-vücûd* terimlerini açıklıyor, Zemahşerî'nin "çirkinliklerin fâili olmayan Âdil-i Mutlak" ifadesinin Mu'tezile'nin adl ilkesi olduğunu tespit ediyor. Eksik mısra köşelide tamamlanmış; hadis [Tirmizî, "Fedâilu'l-Kur'ân", 11].

### 4.4 Kıyâme 75/22-23 (c6, Kaya): rü'yet

Meal: "23. (Alacakları mükâfatı bekleyerek) Rablerine bakmaktadır…" Tefsirde [2191]-[2192] aynen: mef'ûlün öne alınması tahsis ifade eder; "müminlerin sadece Allah'a bakıyor olması -tabii, O 'bakılabilen' bir şey ise- imkânsızdır"; "bakmak" "beklemek"e hamledilir. Tek dipnot nötr: "Yani nazar eyleminin başka herhangi bir şeye değil, sadece Allah'a yönelik olduğuna. / ed."

Tahlil: Tefsirin aynen çevrilmesi doğru. Ama **meal de Mu'tezilî te'vile göre kurulmuş** ve bunu söyleyen not yok. Okuyucu mealin lafzî olduğunu sanır. Bizde: meal tefsire uyabilir, ama ilk geçişte "Meal müellifin te'viline göre verilmiştir; lafzî karşılığı: 'Rablerine bakmaktadır.' Ehl-i Sünnet'in bu âyetle rü'yete delili için bk. İbnü'l-Münîr, *el-İntisâf*, … / çev." gibi bir not düşülür.

### 4.5 Notların yönü (c4-c6)

Editör notu türleri: kıraat (Hafs ile müellifin esas aldığı okuyuşun farkı), tarihî düzeltme ("Mûsâ Mısır'a hâkim olmamıştır"), ta'rîz tespiti ("Tarikat erbabına ve Ehl-i Sünnet'e tariz"), kelime açıklaması, iç atıf, yazma farkı ("Gülnuş Valide Sultan yazmasında (vr. 305b) … oradan düzeltildi"), başka tefsire atıf (Râzî, Mâtürîdî).

Polemik yerler aynen: "Teşbih edenlere gelince, Beyan ilmindeki nosyonlarının yetersizliği…" (c6, Kalem 68/42); "Cebriyye mezhebinin yüzeyselliğini…"; A'râf 143'teki "semer vurulmuş eşekler cemaatidirler" beyti ve dipnotu "Zemahşerî'nin kendisi. / çev."

Notların çoğu Zemahşerî'yi açıklayıcı, yer yer methedici ("…gerçek adı Ehl-i Adl ve't-Tevhid olan Mu'tezile'yi methetmektedir. / ed."; bir notta Zemahşerî'ye "Pîrimiz"). Sünnî yönde düzeltici not seyrek (Mâtürîdî'ye bir atıf; "Cebriyye, kısmen de Eş'ariyye"). "Ehl-i sünnet" ifadesi c5'te 1, c6'da 0 satırda.

Ders: mütercim ve editör tarafsız kalmalı. Ne yumuşatma ne övgü; bağlam ve karşı görüş kaynağıyla.

### 4.6 Cilt 2 ve 3: Arapçayla derin karşılaştırma (yedi pasaj)

Seçim ölçütü: mezhebî ve polemik yükü ağır, nahiv ya da belâgat tartışması içeren, şiir ve hadis barındıran yerler. Her pasajın Türkçesi (tr2/tr3, PDF metni) Şâmile neşriyle (book 23627, *el-İntisâf*, *el-Kâfi'ş-şâf* ve neşir notlarıyla birlikte) cümle cümle okundu; gerektiğinde Tîbî'ye (book 20891) bakıldı. Karşılaştırmayı ana oturum yaptı, ajan kullanılmadı.

**A) Nisâ 4/93, kasten mümin öldürme ve tövbe** (c2 [368]-[370], S.231-232; Arapça [553](https://shamela.ws/book/23627/553)-[554](https://shamela.ws/book/23627/554))
- Doğru: `التهديد والإيعاد والإبراق والإرعاد` "tehdit etme, uyarma, çakma ve gürleme"; `وناهيك بمحو الشرك دليلا` "Delil olarak, şirkin silinmesi sana yeter"; Süfyân'ın sözü ve "Bu [işi böylesine sıkı tutmaları] … sünnetine uymalarıyla açıklanabilir" köşelisi yerinde.
- İyi uygulama: `أشعبيتهم` "eş'abiyyetleri" diye bırakılmış, dipnotta kaynağıyla açılmış: "… Eş'ab … adlı kölesine izafetle ahmakça tamah için kullanılan bir tabir (Tıybî'den). / ed." Seyrek kelime korunur, açıklaması şerhe dayanır.
- Zaaf: `والعجب من قوم` "şu topluluk **enteresandır**!.." Polemik sertliği korunmuş ama çağdaş yabancı kelime metnin dilini düşürüyor; "şaşılacak şeydir" yeterdi. Dört hadisten ikisinin kaynağı var, ikisi işaretsiz. Aynı sayfada İbn Abbâs bir yerde "(r.a.)"lı, bir yerde değil; vefat tarihi iki kez.
- Kime işaret ettiği (tövbesiz affı umanlar, Mu'tezile'ye göre Mürcie ve Ehl-i Sünnet) notta söylenmemiş.

**B) Mâide 5/64, "Allah'ın eli bağlıdır"** (c2 [821]-[828], S.491-494; Arapça [657](https://shamela.ws/book/23627/657)-[658](https://shamela.ws/book/23627/658))
- **Terim kayması:** `غل اليد وبسطها مجاز عن البخل والجود` → "Birinin elinin 'bağlı / sıkı' veya 'açık' olması cimrilik ve cömertliğinden **kinayedir**." Zemahşerî burada "mecaz" der ve bütün pasajı "Beyan ilmi" üzerine kurar; sonraki cümlede tercüme de "mecaz anlamı" der. Sonraki belâgatçılar (Sekkâkî ve sonrası) bu türü kinâye sayar; ama müellifin terimi müellifin terimiyle çevrilir, ayrım gerekiyorsa not düşülür.
- İyi uygulama: "bağlı / sıkı" çift karşılığı, tartışma lafzî ile mecazî anlam arasında gidip geldiği için yerinde: [822]-[823]'te "kendi elleri bağlandı" hem beddua (mecaz) hem hakikat (esaret, kelepçe) diye iki vecihle açıklanır, Türkçede iki karşılığa da ihtiyaç var. `x / y` işareti tam bu tür yer içindir.
- İyi uygulama: Mâlik el-Eşter beytinin şartı ötekine bağlı olduğu için önceki mısra köşelide verilmiş: "[Dört bir yandan saldırmazsam şu Mu'âviye'ye, aynen cimriler gibi]". `ولم يتخلص من يد الطاعن` "taan edenlerin 'el'inden kurtulamazlar" söz oyunu tırnakla korunmuş.
- Küçük: `جَادَ الْحِمَى بَسْطُ الْيَدَيْنِ` beytinde özne olarak "bulut" köşelisiz eklenmiş.

**C) En'âm 6/103, "Gözler O'nu idrak edemez"** (c2 [1252], S.719; Arapça [753](https://shamela.ws/book/23627/753))
- Meal "Gözler O'nu algılayamaz"; tefsir `لا تتعلق به ولا تدركه` "Gözler Allah'a ilişemez, O'nu algılayamaz". Doğru.
- **Nüsha farkı, doğru tercih:** Şâmile'deki neşirde son cümle `وهذا من باب اللطف`; Türkçe "Bu âyette, leff [ü neşr-i müretteb] vardır." Âyetin yapısı (Latîf → birinci cümle, Habîr → ikinci cümle) leff ü neşri gösterir; mütercim doğru okuyuşu (`اللف`) seçmiş ve terimi köşeliyle tamamlamış. Ders: Şâmile metniyle tercüme ayrıldığında önce nüsha farkına bak (Tîbî, başka neşir); hata diye yazmadan önce. Bizde böyle bir tercih dipnotta söylenir.
- Tutarsızlık: aynı âyet A'râf 143 tefsirinde ([1668]) "gözler onu idrak edemez" diye geçer. Bir âyet kitap boyunca tek mealle anılır.

**D) A'râf 7/143, "Rabbi erinî"** (c2 [1663]-[1676], S.967-976; Arapça [852](https://shamela.ws/book/23627/852)-[855](https://shamela.ws/book/23627/855))
- **Anlam kaybı:** `وجل صاحب الجمل أن يجعل الله منظوراً إليه` → "**Şu cümlelerin sahibi** bile, Yüce Allah'ı böyle … tasavvur edemezken". Tîbî ([2968](https://shamela.ws/book/20891/2968)-[2969](https://shamela.ws/book/20891/2969)) ifadeyi iki türlü açıklar: (1) *el-Cümel* adlı, Mu'tezile usûlünü ve rü'yet inkârının delillerini toplayan bir kitabın sahibi; (2) Kerderî'den naklen "akıl sahibi", çünkü akıl onlara göre zarurî bilgi "cümle"leridir. İkisinde de anlam "sıradan bir akıl sahibi / bir kitap yazarı bile …, ya Vâsıl'dan … daha derin bilen [Mûsâ]" kıyasıdır. "Şu" işaret zamiri ifadeyi o anki cümlelere bağlayıp kıyası siliyor. Ders: kitap adı, lakap ya da ıstılah olabilecek kalıp (`صاحب الجمل`, `صاحب الكتاب`) düz çevrilmez; şerhe bakılır, karar dipnotta söylenir.
- **Yanlış tarih:** Mu'tezile şeyhleri sayılırken "Ebü'l-Hüzeyl el-'Allâf'tan [v. 131/748]" yazılmış; bu, aynı satırdaki Vâsıl b. Atâ'nın tarihidir (Allâf'ın ölümü kaynaklarda 226-235/840-850 arası). Arapçada tarih yok; hata mütercim eklemesinde. Eklenen her tarih ayrıca denetlenir.
- Polemik aynen: "kendilerini Müslüman diye, Ehl-i Sünnet ve'l-cemaat diye isimlendirenler", `فإنه من منصوبات أشياخهم` "büyüklerinin uydurduğu bir ifadedir", beyit "semer vurulmuş eşekler cemaatidirler". `والقول ما قال بعض العدلية` "Bu konuda söylenecek tek söz, Ehl-i Adl'e mensup bir şairin … dizelerinden ibarettir" deyimin (`القول ما قالت حذام`) gücünü koruyor.
- Dipnot 103 "Zemahşerî'nin kendisi. / çev." Metin "bir şair" derken not şairi müellif yapıyor; neşrin kendi notu da beyitleri "الزمخشري في أهل السنة" diye anar ([855](https://shamela.ws/book/23627/855) not 4). Bilgi doğru, ama **kaynaksız**; İbnü'l-Münîr'in aynı vezinde verdiği karşı beyitler (not 2) de anılmamış. Bizde: "Müellif burada kendi beyitlerini 'bir şair' diye anar (bk. neşrin şevâhid şerhi *Meşâhidü'l-insâf*, II, 156). İbnü'l-Münîr karşı beyitlerle cevap verir: *el-İntisâf*, aynı yer. / çev."
- Rivayet `يا ابن النساء الحيض` "Be hey hayızlının evlâdı!" (çoğul tekil olmuş) kaynaksız ve notsuz.

**E) Yûnus 10/26, "el-hüsnâ ve ziyâde"** (c3 [397]-[398], S.264; Arapça [1041](https://shamela.ws/book/23627/1041))
- Meal "daha güzeli vardır, hem de fazlasıyla" ziyâdeyi miktar zarfına çeviriyor; bu, müellifin "tefaddul" okumasına uygun ama rü'yet okumasını mealde kapatıyor. Mezhebî meal kuralı (§ 5) burada da geçerli: ilk geçişte not.
- **Polemik terimi sözlük tanımıyla açılmış:** "[Allah Teâlâ'yı yarattıklarına benzeten] Müşebbihe ile [insanların bir yaprak misali ilahî cebir altında olduğunu söyleyen] Mücbire". Köşeliler okura bu adları kenarda kalmış iki fırka sandırır. Neşrin notu açıktır: "يريد أهل السنة القائلين بجواز رؤيته تعالى" ([1041](https://shamela.ws/book/23627/1041) not 1). Doğrusu: Müşebbihe ve Mücbire aynen kalır, dipnot "Müellif bu adlarla rü'yeti kabul eden Ehl-i Sünnet'i kastediyor" der.
- İyi uygulama: `بحديث مرقوع` "(merkū') hadis yamamışlardır" ve dipnot: merfû'yu merkû'a çeviren söz oyunu açıklanmış. Ama notta "**güzel** bir kelime oyunu" deniyor (müellifin polemiğine övgü) ve asıl bilgi eksik: hadis Müslim'de (Suheyb'den) vardır; neşirdeki İbn Hacer notu bunu söyler ([1041](https://shamela.ws/book/23627/1041) not 4). Metindeki kaynak yalnız "[Tirmizî, "Tefsir", 10. Benzer lâfızlarla]".
- Saygı ifadesi: Arapçada `رضى الله عنه` Hz. Ali'den başka iki kişide daha var; Türkçede yalnız Ali (r.a.).

**F) Hûd 11/106-108, "illâ mâ şâe rabbük"** (c3 [798]-[800], S.491-493; Arapça [1129](https://shamela.ws/book/23627/1129)-[1130](https://shamela.ws/book/23627/1130))
- **İstişhâd noktası kayboluyor:** Zemahşerî `زفير` "nefes verme", `شهيق` "nefes alma" dedikten hemen sonra Şemmâh'ın `زَفِيرٌ وَيَتْلُوهُ شَهِيقٌ` mısraını getirir. Türkçe mısra "bir **hırlamadır**; peşinden ise **kükreme** gelir". Okur beyitte açıklanan iki kelimeyi tanıyamaz. Doğrusu: "bir nefes verme (*zefîr*), ardından nefes alma (*şehîk*)".
- Polemik aynen: "Mücbire'nin … iddiaları seni aldatmasın!", `النوابت` "Sonradan bitmeler" + not "Yani Ehl-i Hadis'in haşvîlerinden. / ed.", sahabeye ta'rîz "Abdullah b. Amr'ın iki kılıcındaki ve bunlarla Hazret-i Ali (r.a.) ile savaşmasındaki vebal, onu bu hadisi yürütmekten alıkoyacak derecededir!"
- **Editör notu müellifin sesini sürdürüyor:** not 2 "Allah bunlardan tevfikini esirgiyor demek ki! / ed." (metindeki `الخذلان` zaten çevrilmiş; not bilgi vermiyor, polemiğe katılıyor). Not 3 ta'rîzi açıklıyor ("… önce Hazret-i Ali (r.a.) Radıya'llāhu 'Anh ile savaşmasının hesabını versin …"; saygı ifadesi iki kez) ama bağlam yok: neşirdeki İbn Hacer notu rivayetin Bezzâr'da sika râvilerle ve "**yani muvahhidlerden**" kaydıyla geldiğini söyler ([1130](https://shamela.ws/book/23627/1130) not 1); Zemahşerî'nin hedef aldığı okuma tam da budur. Ta'rîz aynen çevrilir, not müellifi ne över ne kınar, rivayetin durumunu kaynağıyla verir.

**G) Yûsuf 12/24, "ve hemme bihâ"** (c3 [923]-[928], S.564-571; Arapça [1154](https://shamela.ws/book/23627/1154)-[1156](https://shamela.ws/book/23627/1156))
- Nahiv bahsi doğru ve tam: `لولا` cevabının öne alınamaması ("şart ifadesinin cümlenin başında olması gerekir … tek bir kelime gibidir … bir kısmı hazfedilebilir"), vakf ihtimali, `نعم ما قلت` "Ne güzel söyledin!"
- Şahit beyit: `هَمَمْتُ وَلَمْ أفْعَلْ` "**İstedim**; yapmadım …" Lemma açıklaması "yöneldi, karar verdi" iken beyitte "istedim" olmuş; delil ile açıklanan kelime ayrı karşılık taşıyor (F'deki gibi).
- `حكاه سيبويه` "Bu **görüşü** Sîbeveyhi nakletmiştir": Sîbeveyhi bir görüş değil, Araplardan bir söz (`لا أفعل ذلك ولا كيدا ولا هما`) nakleder. Aynı sözün karşılığı geçmiş zamanda verilmiş ("yaklaşmadım bile"), Arapça gelecek/geniş zamandır.
- `لولا`'nın yanındaki açıklama "(…miş olsaydı)" olumsuzluğu taşımıyor; *levlâ* "…olmasaydı"dır (meal doğru: "görmemiş olsaydı").
- **Yanlış kelime:** `بدت كف فيما بينهما ليس لها عضد ولا معصم، مكتوب فيها` → "aralarında bilek ya da kolu olmayan bir **omuz** görünüvermiş, omuzun üzerinde … yazılı imiş". `كف` el (avuç)dur.
- `مما يورده أهل الحشو والجبر` "Haşvîlerin ve Cebriyecilerin **uydurmalarıdır**": `أورد` "aktarmak, getirmek"tir; polemik bir derece sertleşmiş. "Ehl-i 'Adl ve't-Tevhid (Mu'tezile)": mütercim eklemesi yuvarlak parantezde. `تكة سراويله` "pantolonunun kemeri" (çağdaş kelime; "şalvarının uçkuru").
- İsrâilî rivayetler hiçbir şey atlanmadan çevrilmiş; Zemahşerî'nin reddi de tam. Ama bu rivayetleri "Haşviyye ve Cebriyye"ye (yani Ehl-i Sünnet'e) bağlayan cümleye not yok; Sünnî müfessirlerin de bunları reddettiği (İbnü'l-Münîr) okura söylenmeli.

**Genel tablo (c2-c3):** Atlama yok; polemik hiçbir yerde yumuşatılmamış; nahiv bahisleri doğru; köşeli eklemelerin çoğu Tîbî ile uyumlu. Hatalar üç yerde toplanıyor: (1) mütercimin eklediği bilgi (tarih, köşeli tanım, parantez türü), (2) şiirde istişhâd kelimesinin kaybı, (3) notların sesi: bilgi yerine müellifin polemiğine katılma ya da övgü; neşirde hazır duran bağlam notlarının (İbn Hacer, İbnü'l-Münîr, Tîbî) kullanılmaması.

### 4.7 Cilt 1, 4, 5, 6: Arapçayla derin karşılaştırma (on yedi pasaj)

Aynı yöntemle on yedi pasaj daha karşılaştırıldı: c1 Bakara 2/26, 2/255, 2/275, Âl-i İmrân 3/7; c4 Kehf 18/29, Tâhâ 20/5-7, Hac 22/52, Nûr 24/35; c5 Ahzâb 33/72, Sâffât 37/96, Sâd 38/21-25, Zümer 39/67; c6 Rahmân 55/27, Kalem 68/42, Mutaffifîn 83/15, Fecr 89/22, İnsân 76/30. İlk karşılaştırmayı her cilt için bir Sonnet ajanı yaptı (raporlar oturumun çalışma klasöründe); aşağıdaki **kalın** bulguların Arapçası ana oturumda Şâmile'den yeniden okunup Türkçe metinle karşılaştırıldı. Öteki maddeler ajan raporundan, Arapça alıntısıyla birlikte; "şüpheli" işaretliler alınmadı.

**Müellifin hükmünü taşıyan cümle kaydırılmış**
- **Bakara 2/275 [1401]** ([323](https://shamela.ws/book/23627/323)): `وتخبط الشيطان من زعمات العرب … والخبط الضرب على غير استواء كخبط العشواء، فورد على ما كانوا يعتقدون` → "… Habtu'l-'aşvâ' yalpalamak … **Daha sonra habt kelimesi insanların inandıkları şeyler hakkında kullanılmıştır.**" Zemahşerî "[âyet] onların inandığı şeye göre vârid oldu" der: bütün bahsin hükmü budur (âyet cin çarpmasını tasdik etmez, Arapların zannıyla konuşur). Türkçe cümle bunu kelime tarihine çevirmiş. Aynı yerde `زعمات` her iki geçişte "asılsız iddialar" (Arapçada "iddia, zan"; "asılsız" İntisâf'ın değerlendirmesine yakın), `عجائب` "**enteresan** şeyler".

**Nahiv terimi yanlış Türkçe kelimeyle**
- **Sâffât 37/96 [1272]** ([2117](https://shamela.ws/book/23627/2117)): bütün tartışma `ما`nın **mevsûle** mi **masdariyye** mi olduğu üzerinedir; `موصولة` beş yerde "**bağlaç**" diye çevrilmiş. Bağlaç (harf-i atf) başka bir şeydir; okur tartışmayı izleyemez. Aynı paragrafta `فإن قلت: اجعلها موصولة حتى لا يلزمني ما ألزمت` ("bana yüklediğin [sonuç] bana lazım gelmesin diye onu mevsûl say") → "sana göre bağlayıcı olanın bana göre bağlayıcı olmayacağı teziyle … bağlaç kılabilir"; `بل الإلزامان في عنقك` ("iki ilzam da boynunda") → "her iki bağlayıcılığın boyunduruğu". Terim Türkçeleştirilmez kuralının (§ 4) en pahalı ihlali.

**Somut ad, kurum, yer adı: yanlış ya da çağdaş**
- **Kehf 18/29 [80]** ([1418](https://shamela.ws/book/23627/1418)): `السرادق، وهو الحجرة التي تكون حول الفسطاط` (büyük çadırın çevresindeki perde/çit) → "şehirlerin çevresini kuşatan **surlara**, duvarlara"; `بيت مسردق: ذو سرادق` → "bahçe duvarları ile çevrili ev".
- **Hac 22/52 [982]** ([1612](https://shamela.ws/book/23627/1612)): `وهو في نادى قومه` → "kavminin eğleştiği yerde (**kulüp**)".
- **Nûr 24/35 [1315]** ([1689](https://shamela.ws/book/23627/1689)): `كالمشترى والزهرة والمرّيخ وسهيل` → "**Jüpiter, Venüs, Mars, Canopus**". Türkçede bu yıldızların geleneksel adları var: Müşterî, Zühre, Merih, Süheyl.
- **Kalem 68/42 [1800]** ([2660](https://shamela.ws/book/23627/2660)): `انقلبت شفته العليا` → "**ön** dudağı geri döndü" (üst dudak).
- Ajan raporlarından: c1 [415] atasözü listesinde `الذباب` (sinek) → "sivrisinek", `قراد` (kene) → "balıkçıl"; c1 [440] `أخبصة` (helva türü tatlılar) → "değişik etler", `أخذ بمال عليه` (borcu yüzünden tutulmuş) → "malını çaldığı için"; c5 [1449] `الفحولة` (damızlık erkek hayvanlar) → "yavruları", `اضرب عنك الهموم طارقها` (sana gece uğrayan kaygıları savuştur) → "sıkıntıların sana ulaşacağı yolları tıka".

**Zaman kipi**
- **Tâhâ 20/7 [446]** ([1500](https://shamela.ws/book/23627/1500)): `وأخفى منه وهو ما ستسره فيها` (henüz aklına gelmemiş, **ileride** içinde gizleyeceğin şey) → "onun içerisinde bile **gizlemiş olduklarını**". "Daha gizli"nin anlamı Allah'ın gelecekteki sırrı da bilmesidir; geçmiş zaman bunu siliyor. Aynı yerde `وليس بذاك` (pek isabetli değil) → "Ancak bu doğru değildir" (ölçülü ret kesinleşmiş).

**Rivayet karışmış**
- **Kalem 68/42 [1802]** ([2660](https://shamela.ws/book/23627/2660)): `وفي الحديث: وتبقى أصلابهم طبقا واحدا، أى فقارة واحدة` → "Hadiste de '**Münafıkların sırtı sanki baston yutmuşlar gibi kat kat olur!**' [Buhārî, "Tefsîr", 68] -yani tek bir omur hâline gelir-". Türkçe, iki paragraf önceki başka rivayeti (`طبقا طبقا كأن فيها سفافيد`) tekrar etmiş; ardından gelen "tek omur" açıklaması kendi metniyle çelişiyor. İki yerde de aynı Buhârî atfı var; oysa Buhârî'deki Ebû Saîd hadisinin lafzı ikinci rivayetinkidir ("tek tabaka"), ilki İbn Mes'ûd'dandır (neşir notuna göre Hâkim'de, mevkûf). `سفافيد` (kebap şişleri) "baston" olmuş.

**Müellifin kelimesine mezhep adı konmuş**
- **Sâd 38/21-25 [1425]** ([2146](https://shamela.ws/book/23627/2146)): `وروى أنه حدث بذلك عمر بن عبد العزيز وعنده رجل من أهل الحق` → "yanında **Ehl-i Adl ve't-Tevhid'den** biri varken". Arapçada "hak ehlinden bir adam" (ajan basılı Arapça yüzde de `أهل الحق` gördü). Mütercim Mu'tezile'nin kendine verdiği adı, köşelisiz ve notsuz, müellifin cümlesine koymuş. Bu, Yûnus 10/26'daki köşeli tanımın tersi yönde aynı hatadır: mezhep bilgisi metne mütercim eliyle giriyor.

**Şiir ve meal**
- Kalem 68/42 [1798]: İbn Rukayyât beytinde istişhâd kelimesi `خدام` (halhal; baldırın açılması) "paçalar" olmuş; neşir notu beyti Cerîr'e de nispet eder, kullanılmamış. c1 [419] beyitte Arapçada olmayan "sivrisinek" eklenmiş.
- Sâd 38/24: `فتن` mealde "ayartmak", tefsirde [1452] "sınamak"; nübüvvet bağlamında meal yanlış çağrışım yapıyor.
- Mutaffifîn 83/15 meali "(mahrum)" parantezi ile müellifin te'vilini (rü'yetten değil rahmetten perdelenme) meale taşımış, not yok.

**Neşir notları ve mezhebî bağlam (dört ciltte de)**
- c1: (ع) notları (Vâsıl ve "eşyâ" = Mu'tezile; `تخليد الفساق` Mu'tezile mezhebi) ve İbn Hacer'in hadis hükümleri (Hz. Ali rivayeti için "metrûk râviler, İbnü'l-Cevzî mevzû dedi") kullanılmamış; tek istisna Âyetü'l-kürsî'de "[yani Mu'tezile'nin…]" köşelisi.
- c4: Hac 22/52'de garânîk rivayeti Zemahşerî gibi hükümsüz aktarılmış; neşirdeki İbn Hacer tahrîci yok. Buna karşılık nebî-resûl ayrımına editör notu müellife itiraz ediyor ("bu tip kesin bir ayrım yapmanın biraz şüpheli olduğu"): not yönü tutarsız.
- c5: Sâffât 37/96'da `المجبرة` için neşir notu "يريد أهل السنة" der, Türkçede not yok; Zümer 39/67'de İbnü'l-Münîr'in "tahyîl değil temsil" itirazı yok.
- c6: Rahmân 55/27 (vech = zât), Mutaffifîn 83/15 (rü'yet inkârı), İnsân 76/30 (meşîetin "zorlayarak dileme" diye te'vili) te'villeri notsuz; İntisâf ve (ع) notları hiç kullanılmamış.

**İyi uygulamalar**
- c1 dipnot 19: müşâkele ile mukābele ayrımı açıklanmış; şiirin Zemahşerî'ye ait olduğu notla söylenmiş; `[tahyîl]`, `[cevher-i ferd]` köşelileri; Âl-i İmrân 3/7 meali Zemahşerî'nin vakf tercihine göre kurulmuş.
- c4: Tâhâ 20/5'te `كناية` "kinaye" diye korunmuş (Mâide 5/64'teki kaymanın aksine); Mu'tezilî te'viller yumuşatılmamış; Kehf'te eksik mısra köşelide tamamlanmış.
- c5: Sâd'da Zemahşerî'nin ismet savunması (Hz. Ali'nin "yüz altmış değnek" sözü, Ömer b. Abdülaziz'in cevabı) sertliğiyle verilmiş; fıkıh notları (/ ed.) yerinde; Zümer'de `tahyîl` köşelide korunmuş.
- c6: kıraat farkları için editör notları; Müşebbihe ve ta'tîl notları (Kalem [1799] dn. 2, 5).

**Genel tablo (beş cilt birlikte):** c2-c3'te görülen üç hata kümesi (mütercim eklemesi, şiirde istişhâd kaybı, notların sesi) bütün ciltlerde var. Bunlara iki küme eklendi: (4) somut ad ve kurumların yanlış ya da çağdaş karşılığı (sur, kulüp, Jüpiter, balıkçıl, yavru), (5) müellifin hükmünü taşıyan kısa cümlenin kayması (فورد على ما كانوا يعتقدون, ما ستسره, ليس بذاك). Neşirdeki hazır notlar (İntisâf, Kâfi'ş-şâf, (ع)) beş ciltte de neredeyse hiç kullanılmamış.

## 5. Görülen hatalar ve zaaflar

Her madde SKILL.md'deki kontrol listesinde bir karşılık buldu.

| # | Hata / zaaf | Yer | Bizdeki karşılığı |
|---|---|---|---|
| 1 | Çok anlamlı kelimede yanlış anlam: عصابة "baş bağı" yerine "topluluk" | c1 s.164 | Kontrol listesi: çok anlamlı kelimeyi sözlükte (Lane, Hans) ve hâşiyede doğrula |
| 2 | Aynı terim dört karşılıkla (ضمير الشأن) | c2-c6 | Sözlük `tefsir.yaml`; tek karşılık, `tahlil` tutarsızlığı yakalar |
| 3 | İmla ikilileri: Buhārî/Buhârî, mansūb/mansub, Musa/Mûsâ, İbn Abbas/İbn Abbâs, Ğâfir/Gāfir, masdar/mastar (54/55), Kur'ân/Kur'an, tevbe/tövbe, Tıybî/Tîbî | her cilt | Üslup sayfası; `yazim-kilavuzu.md` |
| 4 | İşaret kayması: vefat tarihi c5 `[v. …]` 292, c6 `(v. …)` 444; vecih `[i]` ~ `(i)`; anlam köşelide ~ yuvarlakta | c5-c6 | Tek işaret tablosu (SKILL.md § 2) |
| 5 | Vefat tarihi her anışta tekrar | her cilt | Yalnız ilk anışta |
| 6 | `[KT.b]` yalnız 1. ciltte; sonra kaynağı bulunamayan hadis işaretsiz | c2-c6 | "[kaynağı tespit edilemedi]" her seferinde |
| 7 | Sûre sonu fazilet hadislerine (c6'da ~60) zayıflık/uydurma notu yok | c5-c6 | Hadis âliminin hükmüyle dipnot |
| 8 | Not yoğunluğu 22'den 604'e; ilke yazıyla değişmemiş | c1→c6 | Dipnot yoğunluğu işin başında kararlaştırılır, `tercume-notlari.md`'ye yazılır |
| 9 | "/ ed." ile "/ çev." ayrımının ölçütü belirsiz | her cilt | Tür tablosu (SKILL.md § 6) |
| 10 | Hâşiye (Tîbî) eklemelerin çoğunda atıfsız | her cilt | Kaynak `tercume-notlari.md`'de, gerekirse notta |
| 11 | Mezhebî meal notsuz (Kıyâme 75/23) | c6 | İlk geçişte not |
| 12 | Redaksiyon kalıntısı basılmış: "(savunan Mutezile mi? O hâlde "İslâm'ı savunan," …)" | c6 S.1466 dipnot | Son okumada not kutularını ayrı tara |
| 13 | Parantez eşleşmesi bozuk: "(Sād 38/7]" | c5 S.800, [1390] | Makine kontrolü: parantez dengesi |
| 14 | Lemma sırası meali izliyor; Arapçayla karşılaştırma zor | her cilt | Lemma sırası Arapçayı izler |
| 15 | Şiirde istişhâd noktası çoğu yerde açıklanmamış, Arapça Türkçe yüzde yok | her cilt | `{ar:}` ile şahit kelime Türkçe yüzde |
| 16 | Müellifin terimi sonraki dönemin terimiyle değişmiş: مجاز → "kinaye" | c2 [821] | Kontrol listesi: müellifin terimi; ayrım notta |
| 17 | Kitap adı ya da ıstılah düz çevrilmiş: صاحب الجمل → "Şu cümlelerin sahibi" | c2 [1667] | Lakap, kitap adı, ıstılah şüphesinde şerhe bak (Tîbî) |
| 18 | Mütercimin eklediği vefat tarihi yanlış: Allâf'a Vâsıl'ın tarihi [v. 131/748] | c2 [1667] | Eklenen her tarih ayrıca denetlenir |
| 19 | Polemik ad köşelide sözlük tanımıyla açılmış (Müşebbihe, Mücbire); kastedilen Ehl-i Sünnet söylenmemiş | c3 [398] | Kime işaret ettiği dipnotta, neşir notuna dayanarak |
| 20 | Müellifin uydurma dediği hadisin Müslim'de olduğu söylenmemiş; notta söz oyununa "güzel" övgüsü | c3 [398] dn. 1 | Hadisin yeri ve hükmü notta; not müellifi övmez |
| 21 | Editör notu polemiğe katılıyor ("Allah bunlardan tevfikini esirgiyor demek ki!"); ta'rîzin bağlamı (Bezzâr, "muvahhidlerden" kaydı) verilmemiş | c3 [800] dn. 2-3 | Not bilgi verir; rivayetin durumu kaynağıyla |
| 22 | Şahit beyitte açıklanan kelime başka karşılıkla: zefîr/şehîk → "hırlama/kükreme"; hememtü → "istedim" | c3 [798], [923] | Şahit kelime beyitte de aynı karşılık + transkripsiyon |
| 23 | Yanlış kelime: كف → "omuz" | c3 [928] | Somut ad (uzuv, eşya) sözlükle sınanır |
| 24 | Aktarma fiili sertleştirilmiş (يورده → "uydurmalarıdır"); حكاه "görüşü nakletti" | c3 [923], [928] | Nakil fiilleri (حكى، أورد، روى) tek karşılıkla |
| 25 | Aynı âyet iki mealle: "algılayamaz" / "idrak edemez" (En'âm 6/103) | c2 [1252], [1668] | Âyet meali kitap boyunca tek; iç atıfta da aynı |
| 26 | Çağdaş ve yabancı kelime: "enteresandır" (العجب), "pantolon" (سراويل) | c2 [370], c3 [928] | Üslup sayfasında kaçınılacak kelimeler |
| 27 | Polemik beyte "Zemahşerî'nin kendisi" notu kaynaksız; karşı beyitler (İntisâf) anılmamış | c2 S.975 dn. 103 | Atıf notu da kaynak gösterir |
| 28 | Müellifin hükmünü taşıyan kısa cümle kaymış: فورد على ما كانوا يعتقدون → "habt kelimesi … inandıkları şeyler hakkında kullanılmıştır" | c1 [1401] | Kontrol listesi: her paragrafın hüküm cümlesi Arapçayla karşılaştırılır |
| 29 | Nahiv terimi yanlış Türkçe kelimeyle: موصولة → "bağlaç" (5 kez), الإلزامان → "bağlayıcılık" | c5 [1272] | Terim Türkçeleştirilmez (§ 4) |
| 30 | Somut ad ve kurum: سرادق → "sur", نادي → "kulüp", المشترى… → "Jüpiter, Venüs…", شفته العليا → "ön dudak", قراد → "balıkçıl", الفحولة → "yavrular" | c1, c4, c5, c6 | Somut ad sözlükle; çağdaş kurum ve Batılı adlar girmez |
| 31 | Zaman kipi: ما ستسره → "gizlemiş oldukları"; ölçülü ret (ليس بذاك) kesinleşmiş | c4 [446] | Kip ve tercih ağırlığı korunur |
| 32 | Rivayet karışmış: ikinci hadisin yerine ilki tekrar edilmiş, açıklama metinle çelişiyor; Buhârî atfı lafızla örtüşmüyor | c6 [1802] | Aynı pasajdaki rivayetler ve atıfları tek tek eşlenir |
| 33 | Müellifin sözüne mezhep adı konmuş: رجل من أهل الحق → "Ehl-i Adl ve't-Tevhid'den biri" | c5 [1425] | Mezhep bilgisi metne değil dipnota |
| 34 | "Enteresan" (عجائب, العجب) birden çok ciltte | c1 [1401], c2 [370] | Üslup sayfasında kaçınılacak kelimeler |
| 35 | Neşir notları (İntisâf, Kâfi'ş-şâf, (ع)) beş ciltte de neredeyse hiç kullanılmamış; garânîk rivayeti hükümsüz | c1-c6 | § 6: önce neşrin notları |

**Uyarı, çıkarım artığı:** pdftotext kalın yazıyı kimi yerde iki kez çıkarır. c1 s.70'te metin dosyasında görülen "şöyle derim derim:" basılı sayfada yoktur. Bir tercümeyi PDF metninden denetlerken, hata diye yazmadan önce sayfanın görüntüsüne bak.

## 6. Mütercim farkları

- **Bebek:** hikâyeci, akıcı; Arap harfi az; "Hazret-i" (1,96/sayfa).
- **Çağıl:** bol yuvarlak parantezli Türkçe karşılık, `[i][ii]`, "/ çev." notu en çok onda (Nebe'-Nâs 59). Aynı ciltte iki yazım: Mücâdile-Tahrîm'de "Hazret-i", Nebe'-Nâs'ta "Hz.".
- **Temizer:** mealde ilâhî isimleri parantezle verir ("… (Vehhâb, Azîz)").
- **Ateş:** uzun, Arapça-Latin karışık cümleler.
- **Erdoğan, Kaya:** not yoğun ("/ ed." ~1,5/sayfa).
- **Öğmüş:** "mübtedâ (özne)" gibi Türkçe dilbilgisi karşılığı; anlamı yuvarlak parantezde.
- **Coşkun (A'râf):** "Musa" (şapkasız).

Ders: kişisel üslup okurun gözünde "farklı kitap" etkisi yapar. Çok elli işte ilk 10 sayfa ortak okunur, üslup sayfası oradan çıkarılır.

## 7. Güçlü yanlar (korunacaklar)

- Hiçbir şey atlanmamış; Arapçayla paragraf eşliği tam.
- Sabit kalıplar altı ciltte tutarlı: "Şayet … dersen, şöyle derim:", "… şeklinde de okunmuştur", "… olduğu da söylenmiştir", "Rivayete göre", "Mâna şöyledir:".
- Nahiv ve belâgat terimleri Türkçeleştirilmemiş; ilk geçişte parantezle açıklanmış ("canlandırma (tahyîl)").
- Mezhebî ve polemik ifadeler yumuşatılmamış.
- Âyet atfı `[Sûre n/m]`, hadis kaynağı `[Tirmizî, "Bab", no]` köşelide, metni kesmeden.
- Meal tek elden; tefsirin okumasına uyuyor.
- Seyrek kelime korunup şerhe dayanan notla açılmış ("eş'abiyyet", Tıybî'den; c2 [370]); söz oyunu notla gösterilmiş (merfû'/merkû', c3 [398]).
- Neşirler ayrıldığında doğru okuyuş seçilmiş (اللف / اللطف, c2 [1252]); eksik şart mısraı köşelide tamamlanmış (Eşter beyti, c2 [822]).
- Nahiv bahisleri (levlâ cevabının öne alınamaması, vakf) eksiksiz ve doğru (c3 [925]-[927]).
- Yazma nüsha farkları notlarda gösterilmiş.
