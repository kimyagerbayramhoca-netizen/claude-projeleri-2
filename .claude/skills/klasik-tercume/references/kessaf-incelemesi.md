# Keşşâf tercümesinin incelenmesi

SKILL.md'deki kuralların dayandığı gözlemler. Kural koyarken ya da bir tercih tartışılırken buraya bak; günlük tercümede SKILL.md yeter.

**İncelenen eser:** Zemahşerî, *el-Keşşâf 'an hakāiki ğavâmizi't-tenzîl* (Metin-Çeviri), ed. Murat Sülün, Türkiye Yazma Eserler Kurumu Başkanlığı Yayınları 70, Dinî İlimler Serisi 7, İstanbul 2016-2020, 6 cilt.

**Yöntem:** Altı cildin metni `pdftotext -layout` ile çıkarıldı. Türkçe satırlar cilt cilt sayıldı. Cilt 2-4 ve 5-6 birer Sonnet ajanına tarandırıldı; ajanların sayıları ve sayfa atıfları grep ile yeniden kontrol edildi. Arapça metin PDF'te bozuk çıktığı için Şâmile'deki neşirden alındı (book 23627: Keşşâf, *el-İntisâf* ve *el-Kâfi'ş-şâf* ile). Şüpheli yerlerde basılı sayfanın görüntüsüne bakıldı. Telifli metin depoya konmadı; aşağıdaki alıntılar inceleme için kısa parçalardır.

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
- Yazma nüsha farkları notlarda gösterilmiş.
