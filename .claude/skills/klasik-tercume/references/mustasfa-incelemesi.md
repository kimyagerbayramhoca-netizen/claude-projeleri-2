# Müstasfâ tercümesinin incelenmesi

SKILL.md'deki usûl, kelâm ve mantık metinlerine dair kuralların ikinci dayanağı (birincisi `kessaf-incelemesi.md`). Keşşâf bir tefsirdir: kalıp, i'rab, kıraat ve şiir öğretir. Müstasfâ bir usûl kitabıdır: itiraz-cevap düzeni, müellifin kendi sesi, ihtimal kipleri, terim politikası ve tek mütercimin tutarlılığı burada görülür.

**İncelenen eser:** Gazâlî, *el-Mustasfâ min ilmi'l-usûl*, Türkçesi: H. Yunus Apaydın, *el-Mustasfâ: İslâm Hukukunda Deliller ve Yorum Metodolojisi*, Rey Yayıncılık (Klasik İslâm Düşüncesi 1), Kayseri 1994, 2 cilt. Takdim: Hayrettin Karaman.

**Yöntem:** Kullanıcının verdiği iki OCR metni (djvu txt; yalnız Türkçe; OCR "c/e" karıştırır, şapkalı harfleri düşürür, hadislerin Arapçasını bozar) tarandı. Cilt 1 ve 2 birer Sonnet ajanına sayıldı; sayılar grep ile yeniden kontrol edildi (büyük-küçük harf duyarsız). Üç pasaj Arapçayla satır satır karşılaştırıldı: Arapça Şâmile'deki neşirden (book 5459, Dâru'l-kütübi'l-ilmiyye; Apaydın Bulak 1322 neşrini esas almıştır, iki neşir arasındaki küçük farklar kontrol edilmedi). Giriş kısmı ayrıca depodaki kendi tercümemizle (`ornek-cikti/mustasfa/`) karşılaştırıldı. Telifli metin depoya konmadı.

## Tercüme mantığı (özet)

Tek mütercim, **cümle birimiyle** ve bilerek ağır: "kolay anlaşılır eksik tercüme yerine nispeten zor anlaşılır doğru tercüme". Okur hukuk metodolojisi okurudur. Kenarda Bulak sayfası verilir. Terimler "terim (Türkçe)" çiftiyle korunur, açıklama kitabın sonundaki Kavramlar Sözlüğü'ne bırakılır. Eklemeler azdır ama işaretsizdir. **Bedeli:** Yer yer öztürkçe karşılık uydurulur ("iç-itken"). Müellifin tercihi öznesiz kalır, ihtimal kipi kesinleşir, dua cümleleri atılır. Dört tercümeyle karşılaştırma: `dort-tercume-karsilastirmasi.md`.

## 1. Mütercimin ilkeleri (önsöz ve "Tercümede izlenen metod")

1. Esas metin: Bulak 1322-1324, *Fevâtihu'r-rahamût* ile birlikte. Kenarda Arapça baskının cilt ve sayfası verilir: "(I, 284)". Okur her yerde aslına dönebilir.
2. "Kolay anlaşılır eksik tercüme yerine nispeten zor anlaşılır doğru tercüme." Teknik kitabın ağır üslubu yadırganmamalı.
3. Terimler ya "terim (Türkçe karşılık)" ya "Türkçe karşılık (terim)" biçiminde. Şer', Sem', Şâri' gibi bazı kelimeler bilerek korunmuş.
4. Karşılığı bulunamayan kelimeler açıkça söylenmiş: *şübhe* (Gazâlî ve Cüveynî'de "yetersiz delil, gerekçe"), *meslek*, *teabbüd*. Bağlama göre farklı karşılıklarla ya da olduğu gibi verilmiş.
5. Müellifin başlıksız "mesele"lerine konu cümlesi parantez içinde eklenmiş: "Mesele: (Nimet Verene Şükretmek Aklen Zorunlu mudur?)".
6. Âyetlerin yeri verilmiş, Arapçası verilmemiş. Hadislerin hemen tamamı tahric edilmiş, Arapçası dipnotta. Sahabe sözleri tahric edilememiş ("zaman darlığı ve biraz da tembellik": açık sözlü bir kayıt).
7. Usûl terimleri kitap içinde açıklandığı için ikinci kez açıklanmamış; gerekli fıkhî terimler açıklanmış. 2. cildin sonunda Kavramlar Sözlüğü (~225 madde) ve indeksler (terim, şahıs, yer, fırka, kitap, âyet, hadis).
8. Kişi ve fırkalar dipnotla tanıtılmış; sahabe ve mezhep imamları hariç.
9. "Radıyallahu anh", "Rahimehullah" gibi dua cümleleri çoğunlukla atılmış; "Resûlullah / Nebî sallallahu aleyhi ve sellem" kısaca "Hz. Peygamber" olmuş.
10. Mütercim tercümenin "hatasız olup olmadığının ancak erbabının tenkitleriyle anlaşılabileceğini" söyler ve hata bildirmeyi okura "bilimsel aynî vâcip" sayar.

## 2. Sayımlar (OCR yüzünden yaklaşık; büyük-küçük harf duyarsız)

| İfade | Cilt 1 | Cilt 2 | Ne gösteriyor |
|---|---|---|---|
| "Denirse ki" (فإن قيل) | 156 | 146 | İtiraz kalıbı sabit, çoğunlukla ayrı satırda, tırnaksız |
| "Deriz ki" (قلنا) | 223 | 177 | Cevap kalıbı sabit |
| "Cevap:" | ~25 | 66 | İç içe itirazlarda etiket |
| "söylenebilir" | az | 19 | Bazı itirazlar düz cümleye çevrilmiş |
| "Bize göre" | 30 | 45 | Müellifin sesi |
| "tercihe şayan" | az | 18 | Öznesiz tercih: kimin görüşü belli değil |
| "Bilesin ki" (اعلم) | 22 | 14 | Hitap çoğunlukla korunmuş, kimi yerde atılmış |
| "Hz. Peygamber" | ~328 | 487 | Salavat yok; (s.a.v.) 0 |
| "Kadı" (Bâkıllânî) | ~47 | ~67 | Yargıç "kadı" ile aynı yazılıyor; açılımı yalnız bir dipnotta ve indekste |
| Köşeli parantez | 0 | 0 | Mütercim eklemesinin ayrı işareti yok |
| "Mesele:" başlığı | ~77 | 85 | Çoğunda parantezli konu cümlesi |

Terim çoğulluğu (örnekler): *bâis* için "iç-itken", "içsevkedici", "iç yönlendirici" (Kavramlar Sözlüğü: "Etken, içitken, iç sevkedici, yönlendirici sebep"); *tevkîf* için "üstbildirim" ve "bildirme"; *araz* için "araz" ve "ilinek"; *mukaddime* için "mukaddime", "öncül", "önerme"; *netice* ile "sonuç" aynı sayfada. Vâcib/vacib/vacip (cilt 1: 187/119/163). *İstismâr* ("meyve devşirme", hüküm çıkarma) ve *nazm* için "nazım": ikisi de çağdaş Türkçede yanlış çağrışım taşır.

## 3. Örnek karşılaştırmalar

### 3.1 Giriş: fıkhın tarifi ([Şâmile 5459/5](https://shamela.ws/book/5459/5), [/6](https://shamela.ws/book/5459/6))

> اعْلَمْ أَنَّكَ لَا تَفْهَمُ مَعْنَى أُصُولِ الْفِقْهِ مَا لَمْ تَعْرِفْ أَوَّلًا مَعْنَى الْفِقْهِ … وَلَا يَخْفَى عَلَيْكَ أَنَّ لِلْأَفْعَالِ أَحْكَامًا عَقْلِيَّةً أَيْ مُدْرَكَةً بِالْعَقْلِ كَكَوْنِهَا أَعْرَاضًا وَقَائِمَةً بِالْمَحَلِّ وَمُخَالِفَةً لِلْجَوْهَرِ وَكَوْنِهَا أَكْوَانًا حَرَكَةً وَسُكُونًا وَأَمْثَالِهَا

Apaydın:

> Fıkıh usûlünün manasını anlayabilmek için önce fıkh'ın manasını bilmek gerekir. … Fiillerin birtakım "aklî" yani akılla idrak edilebilen hükümleri de vardır. Mesela fiilin araz olması, yer kaplaması, hareket ve sükûn gibi oluşlar olması gibi hükümler böyledir.

Bizim tercümemiz (`ornek-cikti/mustasfa/`):

> Bil ki önce fıkhın anlamını bilmedikçe usûl-i fıkhın anlamını anlayamazsın. … Şu da sana gizli değildir ki fiillerin aklî, yani akılla idrak edilen hükümleri vardır: araz olmaları, bir mahalle (kendilerini taşıyan bir şeye) kâim olmaları, cevherden farklı olmaları, kevn, yani hareket ve sükûn olmaları ve benzerleri gibi.

Tahlil:
- **Hitap düşmüş:** اعلم ve لا يخفى عليك atılmış, cümle kişisizleşmiş. Kitabın başka yerlerinde "Bilesin ki" 36 kez korunduğu için bu bir tutarsızlık. Hitap, Gazâlî'nin ders veren sesidir; korunur.
- **Kelâmî terim hatası:** قائمة بالمحل "yer kaplaması" diye çevrilmiş. Kelâmda yer kaplamak (tehayyüz) cevherin vasfıdır; araz yer kaplamaz, bir mahalde (cevherde) bulunur. Çeviri araz-cevher ayrımını ters çeviriyor.
- **Atlanmış öğe:** ومخالفة للجوهر (cevherden farklı olmaları) Türkçede yok. (Bulak neşrinde bulunup bulunmadığı kontrol edilmedi.)

### 3.2 Giriş: ilimlerin taksimi ([5459/6-7](https://shamela.ws/book/5459/6))

> ثُمَّ يَقْسِمُ الْعَرَضَ إلَى مَا تُشْتَرَطُ فِيهِ الْحَيَاةُ مِنْ الْعِلْمِ وَالْإِرَادَةِ وَالْقُدْرَةِ وَالْكَلَامِ وَالسَّمْعِ وَالْبَصَرِ وَإِلَى مَا يَسْتَغْنِي عَنْهَا كَاللَّوْنِ وَالرِّيحِ وَالطَّعْمِ

Apaydın: "Daha sonra arazı, kendisinde hayat, ilim, irâde, kudret, işitme ve görmenin şart olduğu araz ve renk, koku ve tad gibi, bu şartlara ihtiyacı olmayan araz şeklinde ikiye ayırır."

Tahlil: من beyânî ("ilim, irade… gibi") okunmamış. İlim, irade, kudret şart olan şeyler değil, hayatın şart olduğu arazların örnekleridir. Türkçe hepsini "şart" yapıyor. Ayrıca الكلام (kelâm) listede yok. **Ders:** من'nin beyân mı teb'îz mi olduğu, kelâm ve mantık metinlerinde anlamı kurar; tahlil kademesinde not edilir (agir-metin.md § Kademeler 2).

Aynı yerde iyi bir karar: مما يستقل العقل بدركه (neşirde olumsuzluk düşmüş) Apaydın'da da bizde de "aklın tek başına idrak edemeyeceği" diye düzeltilmiş. Fark: biz düzeltmeyi dipnotta gerekçesiyle gösterdik, Apaydın sessizce düzeltti. Metin tashihi notsuz yapılmaz.

Bir de: فإن قيل: فليكن من شرط الأصولي … قلنا "Bu noktadan hareketle usulcü … kelam ilmini tahsil etmiş olmalarının şart olduğu … söylenebilir. Buna cevab olarak deriz ki" diye çevrilmiş. İtiraz, hasmın sözü olmaktan çıkıp yazarın düz cümlesi olmuş. Kitabın geri kalanında 300'ü aşkın yerde "Denirse ki: … Deriz ki:" kalıbı kullanıldığından bu da tutarsızlık.

### 3.3 Maslahat ve tetarrus ([5459/172-175](https://shamela.ws/book/5459/172))

Güçlü yanlar:
- "Denirse ki: … Sizin bu konudaki görüşünüz nedir? / Deriz ki: …" ayrı satırlarda, diyalog gibi dizilmiş. İç içe itirazlarda okur kaybolmuyor.
- رجم بالظن ve حكم بالوهم → "karanlığa taş atmak ve kuruntuya göre hüküm vermek": deyim karşılığıyla.
- فيجوز أن يقول قائل → "Burada birinin çıkıp şöyle demesi mümkündür" ve söz tırnakta: ihtimal kipi korunmuş.
- لا يبعد أن يؤدي إليه اجتهاد مجتهد → "müctehidin … bu sonuca ulaşması da yadırganacak bir şey değildir": doğru.
- Hadis ("Ben, Allah'tan başka Tanrı yoktur deyinceye kadar insanlarla savaşmakla emrolundum") dipnotta Arapçası ve tahriciyle: "Buhârî, Zekât …; Müslim, Îmân, 32-36/I, 51-53". (Not: lâ ilâhe illallah'ı "Tanrı" ile çevirmek tartışmalıdır; bizde "ilâh".)

Zaaflar:
- وانقدح اعتبارها باعتبار ثلاثة أوصاف → "Bu maslahatın dikkate alınacağı hususu ise, üç vasfın dikkate alınması sebebiyledir." انقدح "akla yatkın göründü, zihinde belirdi" demektir; Gazâlî bu meseleyi hemen ardından "ictihad mahallidir" diye açık bırakır. Türkçe kesin hüküm kuruyor. **Ders:** ihtimal ve tereddüt kipleri (انقدح، لا يبعد، يحتمل، فيه نظر، لعل) Türkçede aynı ağırlıkla verilir; sözlükte `kaliplar.yaml`.
- ومقصود الشرع من الخلق خمسة → "beş noktada toplanabilir": kesin sayım "toplanabilir"e dönmüş.
- وتتقاعد أيضا عن رتبة الحاجات (tahsînât hâcât mertebesinin altındadır) atlanmış.
- Arapçadaki القسم الثاني, الرتبة الثانية gibi sıralar Türkçede "a) b) c)" ve "Örnek:" başlıklarıyla verilmiş; bu eklemeler işaretsiz.

## 4. Görülen hatalar ve zaaflar

| # | Hata / zaaf | Yer | Bizdeki karşılığı (SKILL.md) |
|---|---|---|---|
| 1 | Kelâmî terimin yanlış karşılığı: قائمة بالمحل → "yer kaplaması" | c1, giriş | Terim kelâm sözlüğüyle sınanır; araz/cevher, kâim/mütehayyiz ayrımı |
| 2 | من beyâniyye okunmamış, liste yapısı bozulmuş | c1, giriş | Tahlil kademesinde من, ما, الواو'nun görevi |
| 3 | Atlanmış öğeler (مخالفة للجوهر، الكلام، تتقاعد عن رتبة الحاجات) | c1 | Cümle sayımı; atlanan her şey ya çevrilir ya notla açıklanır |
| 4 | İhtimal kipinin kesin hükme dönmesi (انقدح) | c1, tetarrus | İhtimal kipleri tablosu |
| 5 | İtirazın düz cümleye çevrilmesi ("söylenebilir") | c1 giriş; c2'de 19 | فإن قيل … قلنا her yerde aynı kalıp |
| 6 | Öznesiz tercih ("tercihe şayan olan görüş") | c2'de 18 | Müellifin görüşü "bize göre / tercih ettiğimiz" ile görünür |
| 7 | Kısa ad açılmamış: "Kadı" = Bâkıllânî (yargıç "kadı" ile karışır); "Kaderiler" | iki cilt | İlk geçişte köşelide: "Kādî [Ebû Bekir el-Bâkıllânî]" |
| 8 | Aynı terime iki üç karşılık (bâis, tevkîf, araz/ilinek, öncül/mukaddime) | iki cilt | Sözlük; `tahlil` tutarlılık satırı |
| 9 | Öztürkçe uydurma karşılıklar: "iç-itken", "üstbildirim", "ilinek" | c2 | Terim korunur, ilk geçişte açıklanır; yeni kelime uydurulmaz |
| 10 | Yanlış çağrışımlı karşılık: "istismar metodu", "nazım" | iki cilt | Çağrışımı kontrol et: istismâr → "hüküm devşirme (istismâr)", nazm → "nazm (sözün dizilişi)" |
| 11 | Mütercim eklemelerinin işareti yok (köşeli 0); ekleme, açıklama ve "/" alternatifi karışık | iki cilt | `[ ]` yalnız ekleme |
| 12 | Salavat ve dua cümleleri atılmış | iki cilt | Atlanmaz; kısaltmayla korunur ({sav} {ra} {rh}) |
| 13 | Metin tashihi notsuz (مما يستقل العقل) | c1 | Tashih dipnotta gerekçesiyle |
| 14 | Numaralı dipnotlar 2. cildin ortasında bitiyor (kıyas, ictihad, taklid notsuz) | c2 | Not yoğunluğu işin başında kararlaştırılır ve sonuna kadar uygulanır |
| 15 | İmla ikilileri: vâcib/vacip, sebeb/sebep, Kitâb/Kitap, nehiy/nehy, kutub/kutup, usûl/usul | iki cilt | Üslup sayfası |

## 5. Korunacak uygulamalar

- **Tek mütercim:** Keşşâf'taki ciltler arası kaymanın büyüğü burada yok; kalıplar iki ciltte aynı.
- **İtiraz-cevap dizgisi:** "Denirse ki:" ve "Deriz ki:" ayrı satırda, kalın. İç içe itirazda "Cevap:" etiketi. Uzun münazaralarda okuru taşır.
- **Aslın sayfası kenarda:** "(I, 284)". Bizde iki dilli olmayan tercümede de neşrin sayfası `[s. 284]` ya da kenar notuyla verilir.
- **Başlıksız meselelere konu cümlesi:** okur için çok yararlı; bizde köşeli parantezle (mütercim başlığı olduğu belli olsun).
- **Karşılığı zor kelimeyi önsözde açıkça söylemek** (şübhe, teabbüd, meslek) ve bağlama göre değişen karşılıkları tercüme notlarında göstermek.
- **Kavramlar Sözlüğü ve indeksler:** usûl kitabında terim indeksi okurun en çok kullandığı araçtır. `islami-kitap`'taki Lügatçe (`{lugat:}`) bunu karşılar.
- **Hadis dipnotunda Arapça metin + tahric**, bulunamayanda "bu lafızla bulunamadı" notu.
- **Deyim karşılığı** (رجم بالظن → "karanlığa taş atmak"): lafzı öldürmeden Türkçe söyleyiş.
- **Kelâmî tartışmada mütercim tarafsız:** Mu'tezile'nin husün-kubuh ve şükr-i mün'im görüşleri isimle ve notsuz aktarılmış; Gazâlî'nin Eş'arî sesi ("bize göre") aynen korunmuş.

## 6. İki incelemenin birlikte öğrettiği

| Konu | Keşşâf (çok elli, tefsir) | Müstasfâ (tek elli, usûl) | Karar |
|---|---|---|---|
| Kalıp tutarlılığı | Ciltler boyunca sabit | Sabit, ama giriş gibi yerlerde kırılıyor | Kalıp tablosu baştan; ilk sayfalarda da uygula |
| Terim | Korunuyor, açıklama parantezde | Korunuyor; yer yer öztürkçe karşılık uyduruluyor | Terim korunur; uydurma karşılık yok |
| Tek terim tek karşılık | ضمير الشأن 4 karşılık | bâis 3, tevkîf 2 | Sözlük + `tahlil` |
| Mütercim eklemesi | Köşeli (sonra kayıyor) | İşaretsiz | `[ ]` yalnız ekleme |
| Müellifin sesi | Mu'tezilî ses aynen | Eş'arî ses aynen; ama "tercihe şayan" öznesiz | Ses aynen; kime ait olduğu görünür |
| İhtimal kipi | (incelemede öne çıkmadı) | انقدح kesinleşmiş | Kip tablosu |
| Saygı ifadeleri | Mütercime göre değişiyor | Atılmış | Kısaltmayla, künyeden tek elden |
| Dipnot | 22'den 604'e | 102 numaraya kadar, sonra yok | Yoğunluk baştan kararlaştırılır |
| Aslın sayfası | Karşı sayfada Arapça | Kenarda Bulak sayfası | İki dilli değilse neşrin sayfası verilir |
| Kişi kısa adı | Vefat tarihiyle, her anışta | "Kadı" açılmamış | İlk anışta tam ad ve vefat tarihi |
