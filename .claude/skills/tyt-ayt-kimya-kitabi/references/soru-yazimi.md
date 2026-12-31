# Soru ve çözüm yazımı (iki kitapta ortak)

Talim, mini sınav, durak testi, bağlam testi, sarmal test ve deneme için geçerlidir. **Hangi soruyu** kuracağın `osym-sablonlari.md` içindedir (kullanıcının isteği: TYT ve AYT soruları ÖSYM'nin soru sorma mantığıyla hazırlanır); burası o sorunun **nasıl** yazılacağını söyler. ✓ işaretli kuralı betik denetler (birkaçını yalnız soru bankasında); ötekiler sana, bağımsız çözene ve göz kontrolüne kalır.

İçindekiler: [Önce sınıra bak](#önce-sınıra-bak) · [Biçim](#biçim) · [Seviye ve karışım](#seviye-ve-karışım) · [Çeldirici](#çeldirici) · [Bağlamlı soru](#bağlamlı-soru) · [Çözüm metni](#çözüm-metni) · [Kısa yazım](#kısa-yazım) · [Her bilgi bir şeye bağlanır](#her-bilgi-bir-şeye-bağlanır) · [Sık düşülen yerler](#sık-düşülen-yerler) · [Doğrulama](#doğrulama) · [Telif](#telif)

## Önce sınıra bak

`python3 $S/scripts/plan.py TYT 9.4` durak kartını verir. Kartın "hesap" satırı programın ne istediğini söyler. Programın istemediği hesabı soran soru zor değil, haksızdır.

| Kartta | Ne sorulur |
|---|---|
| `var`, `temel` | İşlemli soru sorulur; `temel` ise tek adım, küçük sayı |
| `nitel` | Grafik, sıralama, orantı. Formülle sayı buldurulmaz |
| `yasak` | Program "hesaplamaya girilmez" diyor (gaz yasaları, ideal gaz, Faraday). Tablo ve grafikten orantı kurulur |
| `-` | Sözel konu |

- `nitel` ve `yasak` durakta da kart birkaç "işlemli" soru ister. Orada işlem oran kurmaktır, bağıntıda sayı yerine koyma değildir: "Sıcaklığı değişmeyen gazın hacmi 3 L'den 1 L'ye iniyor. Basınç kaç katına çıkar?", "Tabloya göre iki sıvının kaynama noktaları arasında kaç derece fark vardır?"
- Kartta "ön bilgi sayılan" yazan bilgi soruda kullanılır, ama soru **yalnız** onu ölçmez.
- ✓ Programdan çıkmış bilgi (kuantum sayıları, molalite, Nernst, Hess, tampon, amfoter …) ancak testin tek `"ek"` sorusunda geçer. Bu soru, bugünkü sınavda çıkmış olduğu için konur.
- Molar hacim (22,4 L) yeni programda geçmez; "normal şartlar" yalnız anahtar kavram olarak anılır. Gaz hesabına da girilmez.

## Biçim

- ✓ Beş şık (A–E), yalnız bir doğru. Sayısal şıklar küçükten büyüğe.
- ✓ Olumsuz kök altı çizilir: `<u>yanlıştır</u>`. Çift olumsuz yazılmaz ("olmadığı söylenemez").
- ✓ "Hepsi", "hiçbiri", "A ve B" şıkkı yoktur.
- ✓ Öncüllü soruda şıklar önce tekler, sonra ikililer (I ve II, I ve III, II ve III), sonra üçü. Her öncül tek başına doğru ya da yanlıştır.
- Öncüller birbirini dışlamaz ve biri ötekinin başka söylenişi olmaz; öğrenci birini bilince ikisini elememeli. Üçü de okunur okunmaz doğru görünen soru bir şey ölçmez.
- ✓ Öncüllerin doğruluğu kalıba girmez: ünitedeki öncüllü soruların en az dörtte birinde, en çok dörtte üçünde I doğrudur; II ve III için de öyle. Yazarken "I doğru, III yanlış" kendiliğinden birikir, öğrenci de okumadan şık eler. Çaresi kolaydır: birkaç soruda öncüllerin yerini değiştir.
- Eş anlamlı iki şık olmaz: biri doğruysa öteki de doğrudur.
- Sözlü şıklar yaklaşık aynı uzunluktadır; doğru şıkkın uzunluğu ipucu olur. Kalıbı da ipucudur: dört şık "… etkisi poşetinkinden azdır" diye biter, doğru şık başka türlü biterse cevap okunmadan sezilir. Şıkların en az ikisi doğru şıkkın kalıbına yakın olsun.
- Gerekli atom kütleleri ve sabitler soruda (`"sabit"`), Talim'de sayfanın başında yazar.
- ✓ Doğru harfler dengeli dağılır; aynı harf üst üste ikiden çok gelmez.
- ✓ Kısaltma açılır: "Avogadro sayısı = 6,02·10²³". Normal şartlarda gaz hacmi soruluyorsa "gaz ideal kabul edilecektir" notu konur.
- Bilinmeyen madde X, Y, Z olur; K potasyumla, C karbonla, L litreyle karışır.
- Bir testte tek yazım kullanılır: grup adı ya hep 7A ya hep 17. grup.
- ✓ Soruların biri ötekinin cevabını ele vermez: bir sorunun cevabı aynı testte başka bir sorunun metninde yazmaz (betik üç ve üstü rakamlı sayılara bakar). Ezberden istenen sayı başka sorunun şıkkında da geçmez.
- ✓ Terim ile birim uyar: mol kütlesi g/mol, atom kütlesi akb. "Atom kütlesi kaç g/mol" yazılmaz.

## Seviye ve karışım

| Seviye | Ölçtüğü | Örnek yapı |
|---|---|---|
| Çırak (●) | Tanıma, tek adım | Tanım, sembol, doğrudan bağıntı |
| Kalfa (●●) | İki adım, geriye gitme | Tablo okuma, karşılaştırma, bilinmeyeni bulma |
| Usta (●●●) | Yorum | Kısa bir olay, tablo ya da grafikten sonuç çıkarma |

Bütün kitaplarda bu üç ad kullanılır. Üstad, yalnız 9 ve 10. sınıf kitaplarının zor sorular sayfasındadır.

- ✓ Durak testi: TYT 12 soru (4 Çırak, 5 Kalfa, 3 Usta), AYT 10 soru (3, 4, 3). Öncüllü ve işlemli sayısı konuya göre değişir, hedefi durak kartı yazar (± 1).
- ✓ Tek işlemle biten soru Usta değildir; en az iki adım ister (betik `BİLGİ` yazar). Üç küçük bölme de tek başına Usta etmez: adımlar birbirine bağlanmalı.
- Testin soruları birbirine benzemez: aynı işlem iki kez sorulacaksa biri ileri, öteki geri gider. Aynı günlük olay iki soruda geçmez.

Sınavın kendi oranı (2018–2026). Mini sınav ve denemeler buna yakın kurulur:

| | Öncüllü (I, II, III) | Beş yargı | Seçme, eşleştirme, sıralama | Şıkları sayı ya da bağıntı | Hesap isteyen |
|---|---|---|---|---|---|
| TYT | 23/63 (son beş yıl 13/35) | 12 (7) | 26 (14) | 2 (1) | 13–14 (10) |
| AYT | 32/117 (son beş yıl 20/65) | 22 (10) | 17 (11) | 46 (24) | 58–62 (34–38) |

İlk dört sütun soruyu biçimine göre böler. "Hesap isteyen" ayrı bakıştır: TYT'de hesap çoğu kez şıkta değil öncülde ya da sıralamada durur. Aralık, iki ayrı okumadan gelir; orbital saymak ya da grafikten değer okumak birinde hesap sayıldı, ötekinde sayılmadı. Bir teste düşen pay `osym-sablonlari.md` "Test reçetesi" tablosundadır.

## Çeldirici

Her yanlış şık gerçek bir öğrenci hatasından doğar; ÖSYM'nin on bir hata türü ve şıkkın o hatadan nasıl çıkarıldığı `osym-sablonlari.md` "Yanlış şık üretme" tablosundadır. Nedeni `"neden"` alanına yazılır, öğrenciye "sen" diye seslenir: "Ters böldün", "Atomu değil molekülü saydın". Nedeni yazılamayan şık rastgeledir, değiştir.

- ✓ Yanlış şıkkın sayısı o hatanın hesabından çıkar (`"hesap"`). Verilen sayılar öyle seçilir ki her yanılgı da düzgün bir sayı versin; doğru cevap yuvarlak, ötekiler küsuratlıysa öğrenci işlem yapmadan bulur.
- ✓ Öncüllü soruda neden, o şıkta yanlış değerlendirilen **bütün** yargıları anar: "I yanlış, II doğru: …". Hepsi tek yanılgıdan doğuyorsa `"sanki": ["yanılgıyla I'in hesabı", …]` yazılır; betik o hesabın tam bu şıkka vardığını denetler.
- İşlem yapmadan elenen şık boştur: 22 g'lık karışımda "32 g oksijen" olamaz. Cevabın yeri kabaca belliyse uzaktaki şıklar da boştur: karışımın ortalama mol kütlesi iki maddeninkinin arasındadır, dışında kalan sayı hesapsız elenir. Öncül de öyledir: "1 L kanda 1 molden az glikoz vardır" hesapsız görülür, hiçbir şey ölçmez.
- **Yanlış yol doğru şıkka varmasın.** Soruyu bir de yanlış çöz: verilenleri topla, birbirine böl, düz ortalama al, tablodaki başka satırla orantı kur. Biri doğru şıkkı ya da ona çok yakın bir sayıyı veriyorsa sayıları değiştir. Yirmi soruluk denemede dört kez çıktı: birinde 90 + 180 tam cevaptı, birinde kütleyi ortalama bir mol kütlesine bölmek (630 ÷ 64,3) cevabın kendisini, 9,8'i verdi. Sonucu bir **aralık** olan soruda (oranı belli olmayan karışım) "hangisi olabilir?" diye sor: bir şık aralığın içinde, ötekiler tam uçlarında ve dışında olsun, içerideki sayıyı hiçbir kestirme vermesin. "Hangisi kesinlikle doğrudur?" diye sorma; tek değer yazan şıklar hesapsız elenir. Sıralama sorusunda sayı değil **sıra** hesaplanır: hiç bölmeyen, son değeri bölen ve ters bölen öğrencinin kurduğu sıralar şıklarda ayrı ayrı durur, hiçbiri doğru sıra olmaz (yakıt sorusunda son sıcaklığı kütleye bölmek de doğru sırayı veriyordu). Betik bunu kendiliğinden aramaz: yanlış yolları soruyla birlikte `assert` olarak yaz; bağımsız çözen ayrıca dener.
- `"celdirici"`, en çok seçileceğini düşündüğün yanlış şıktır; soru bankasında nedeni çözümün altına basılır.
- **Öncüllü soruda en doğal hatanın şıkkı bulunsun.** Doğru cevap "I ve III" ve en çok II'de yanılınıyorsa "I, II ve III" şıklarda olmalı. Yoksa öğrenci aradığını bulamaz, hatasını şıklardan anlayıp geri döner.

## Bağlamlı soru

MEB'in 2028 için yayımladığı soru yazım kılavuzunun (Mart 2026) istediği, kendi cümlemizle:

- Bağlam okunmadan çözülen soru yeniden kurulur. ✓ Sorunun `"dayanir"` sözü bağlamda aynen geçer. Bunun tersi de kusurdur: cevap metinde hazır duruyorsa kimya değil okuma ölçülür.
- Bir bağlama iki ile beş soru bağlanır, bizde dört. Sorular birbirinden bağımsızdır: "önceki soruda bulduğunuz" denmez, bir sorunun kökü ya da şıkkı öncekinin cevabını söylemez. Dört soru bitince yalnız bunun için bir kez daha oku.
- Bağlam üç beş cümledir; çözüme yaramayan ayrıntı ve süs resim konmaz. Tablo ya da grafik, metnin söylemediği bir veriyi verir.
- Bilgi bağlama yazılır, soru cümlesi yalnız sorar. "Sizce", "hangisi daha önemlidir" gibi kişiye göre değişen söz yoktur.
- Olay öğrencinin görebileceği, herkese tanıdık bir olaydır; bir kesimin bildiği özel alan (borsa, pahalı spor) seçilmez. Kimseyi küçük düşürmez, marka anmaz.
- Metindeki söz şıkta aynen geçmez; öğrenci eşleştirerek bulur.
- Sayılar gerçeğe uyar: kan şekeri, maden suyu etiketi, egzoz salımı kaynaktan doğrulanır. Birim de öyle: kan şekeri mg/dL ya da mmol/L ile verilir. Doğrulanamayan değer kullanılmaz.
- Soru, bağlamda anlatılanla çelişmez. Bağlamda kişi kahvaltı ettiyse "kahvaltı etmeden ölçülürse" denmez; olmamış bir durum sorulacaksa açıkça "… içtiği varsayılıyor" diye kurulur.
- Bağlam ve bütün soruları aynı sayfadadır (yerleşim kendiliğinden yapar).

## Çözüm metni

- Yol gösterir, yalnız sonucu yazmaz: ne bulunur, hangi işlemle, sonuç. ✓ Yazılan her "… = …" yeniden hesaplanır, sonuncusu doğru şıkka varır.
- Öncüllü soruda her yargı tek tek söylenir: "… (I doğru). … (II yanlış). …" Soru bankasında bu yüzden ayrıca çeldirici satırı basılmaz.
- **Uzunluk:** tek adımlı soruda en çok 160, öncüllü soruda en çok 230 harf; nedende en çok 90 harf. Soru bankasının çözüm sayfaları sayfaya 30 çözüm sığacak diye planlandı; uzun çözüm kitaba sayfa ekler.
- Talim'deki ters yazılı nedenlerin ölçüsü ayrıdır: `bes-yenilik.md`.

## Kısa yazım

Json dosyalarındaki bütün metinlerde geçer:

| Yaz | Sayfada | Yaz | Sayfada |
|---|---|---|---|
| `{H2O}`, `{Ca(OH)2}` | H₂O, Ca(OH)₂ | `^63Cu` | ⁶³Cu |
| `6,02·10^23` | 6,02·10²³ | `Ca^{2+}`, `Cl^{−}` | Ca²⁺, Cl⁻ (yükte süslü ayraç şart) |
| `N_A`, `n_{gaz}` | alt simge | `<b>…</b>`, `<u>…</u>` | kalın, altı çizili |

- Ondalık virgülle, çarpma `·`, bölme `÷`, eksi `−` ile yazılır.
- Şablondaki `{{…}}` içinde `{ }` ve `|` kullanılamaz: formülü `H<sub>2</sub>O` diye yaz. Soru bankasında sorunun `"sabit"` alanı da kısa yazımdan geçmez: `10<sup>23</sup>`.
- Talim, 3B sayfası ve mini sınavda altı çizili söz `<span class="cizgi-alti">…</span>` ile yazılır.

## Her bilgi bir şeye bağlanır

- **Sayı → `"hesap"`:** Python ifadesi. `NA`, `M["Fe"]`, `mk("CO2")` (mol kütlesi), `atom("CO2")` (atom sayısı), `formul("CO2")["O"]`, `yakin(a, b)`; periyodik tablo için `Z("Fe")`, `periyot("Fe")`, `grup("Fe")` (1–18), `grupAB("Fe")` ("8B"), `sinif("Si")` ("yarı metal"); "hangisi olabilir?" sorusunda her şık aralıkta mı diye sınanır: `0 < 320.5 - 5*64 < 5`; "her zaman doğru" denen yargıda bütün olasılıklar denenir: `all(320 < 64*b + 65*(5-b) < 325 for b in (0.1, 1, 2, 3, 4, 4.9))`; 3B sayfasında `say("hid-na", "O")` resimdeki atomları sayar.
- **Söz → `"dayanak"`:** hesaplanamayan bilgide, konu anlatımında aynen geçen ve bilginin **doğrusunu** söyleyen bir söz. Konu anlatımında `[2, "Çok olan çözücü"]` (2, sayfanın kimliği), soru bankasında yalnız söz: `"Çok olan çözücü"` (betik o ünitede arar, sayfasını kendisi yazar). Cevabı sorunun ya da bağlamın kendi metninde duran soruda ("haberdeki hangi cümle rapora uymaz?") `["metin", "metindeki söz"]` yazılır; konu anlatımından zorlama söz aranmaz. Konu anlatımının ünitesi daha yazılmadıysa söz oraya girecek cümledir: doğru, tam ve tek başına anlaşılır yaz. Denetim bunları `ELLE` diye listeler; sözün bilgiyi gerçekten kanıtladığını danışman ajan denetler.
- ✓ `"1 == 1"`, `"True"` gibi hiçbir şey hesaplamayan ifade hatadır.
- ✓ `"taslak": true` duran dosya örnek sorudur. Soruların bitince bu satırı sil; tek bir ÖRNEK sözü kalsa da hata verir.

## Sık düşülen yerler

Denemelerde çıkan, betiğin göremediği kusurlar:

- **Günlük dil:** TDK'de "erimek" suda çözünmeyi de karşılar; "Şeker çayda erir" ancak "Kimya diliyle doğru mu?" diye sorulursa yanlıştır.
- **Molekül mü, atom mu:** "tane" ve "mol" sözünün neyi saydığı soruda yazar: "tane su molekülü", "mol oksijen atomu".
- **İyonik katıda molekül yoktur:** NaCl için "molekül" değil "formül birimi" ya da "iyon" denir.
- **Zorlama Türkçe:** "10 km'dekinin içinde" gibi sözü ağızdan çıkacak gibi yeniden kur.
- **Gerçek olmayan miktar:** sayı hayattaki yerine uymalı. Bir bardak su yaklaşık 10 mol, bir yetişkinin kanı yaklaşık 5 L'dir.
- **Yazılmamış kabul:** çözüm için gereken her varsayım metinde durur. İki bilinmeyenli karışımda "yalnız bakır ve çinko", kandaki glikozda "hiç harcanmadan", "kana eşit dağıldığı" yazmazsa soru çözülemez.
- **Verilenden çıkmayan ayrıntı:** etiket "çocukların erişemeyeceği yer" derken yargı "kilitli dolaba konmalıdır" derse yüksek raf da olacağından yargı tartışılır. Yargıdaki her söz verilenden kesin çıkmalı ya da kesin çürümeli: "lavabonun altındaki kilitsiz dolapta durmamalıdır".
- **Sayının ölçüsü:** bir rapordan sayı alınırken neye göre karşılaştırıldığı da alınır. "Pamuklu torba en az 131 kez kullanılmalı" sayısı *aynı alışverişi taşımaya* göreydi; metinde yalnız "torba başına" yazınca bilgi yanlış oluyordu.
- **"Hangisi" tek cevap aratır:** birden çok madde geçiyorsa kök "hangileri" der. "Bu kapıdan hangisi geçer?" sorusunda iki denklem geçiyordu; ilkini bulan durur.
- **Açık uçlu "neden?":** neye dayanılacağı yazılmazsa günlük bilgiyle verilen cevap da savunulur. "Kutu neden ılıktır?" sorusuna "hastanın soluğu zaten ılık" diyen de haklıydı; "… denklemle açıkla" denince tek yol kaldı.
- **Hangi ortalama:** "ortalaması" sözü tek başına düz ortalamayı söyler. Atom kütlesi doğadaki oranlara göre ortalamadır; şıkta ve çözümde böyle yazılır.
- **"İçerir" sözü:** 180 g su "10 tane molekül" de içerir, çünkü daha çoğunu içerir. Kesin sayı isteniyorsa "10 molekülden oluşur", "toplam 3 mol … içerir" denir.
- **Sağlık öğüdü:** "yara temizlemede kullanılır" gibi bir söz öğüt yerine geçer ve bugünkü önerilere uymayabilir. Maddenin ne olduğu söylenir, ne işe yarayacağı öğütlenmez.
- **Yapay kurgu:** hiçbir usta metali molle yazmaz. Kurgu inandırıcı değilse veri yalın verilir: "Her parça için ayrılan metalin mol sayısı ve kütlesi tabloda verilmiştir."
- **Yer ve meslek bilgisi:** bir zanaatın nasıl yapıldığını kaynaktan doğrulayamıyorsan zanaatı adıyla anma, nötr bir yer seç. Gerçek bir kurum ya da ürün için doğrulanmamış şey yazılmaz; "hayalî bir otobüs hattı" denir.
- **Cevabı söyleyen ayrıntı:** kişinin unvanı ("biyokimyacı"), nesnenin rengi, yalnız bir şıkta geçen terim. Kökü kapatıp yalnız şıkları oku: biri ötekilerden ayrılıyorsa değiştir.
- **Üçüncü kez aynı yanılgı:** bir yanılgı ünitede en çok iki kez baş çeldirici olur; üçüncüde öğrenci konuyu değil kalıbı bilir.
- **Kural kökte duruyorsa** soru Çırak'tır. Usta'nın iyi bir kalıbı olayın adımını sormaktır: "Alev şişeye atladıktan **sonra** yangının büyümesini hangi önlem engellerdi?" Doğru önlemi bilmek yetmez, olayın hangi anında işe yaradığını da bulmak gerekir.
- **"Olabilir" sorusu:** tek şık mümkün kalmalı; ötekilerin neden olamayacağı verilenlerden çıkmalı.
- **Ünlü kişi ile çalıştığı dalı eşleştiren soru** çıkmış soru olmaya en yatkın sorudur. İlk ünitede böyle yazdığımız bir soru, 2019 MSÜ'de çıkmış soruya çok benziyordu; atıldı. Program kişinin adını istiyorsa onu konu anlatımında ve bir öncülde an.

**Güvenlik soruları**

- Kural kişiye ve yere göre değişiyorsa metinde verilir: temizlik maddesi evde yüksekte ve kilitli durur, laboratuvarda aşındırıcı alt rafa konur. İkisi bir soruda karışırsa iki doğru çıkar.
- Numara ve kurum soruluyorsa tek kurum savunulabilir olmalı. Doğal gaz kokusunda 112 de 187 de savunulur; olay değiştirilir.

**Tepkime ısısı soruları**

- Bağ enerjisi sorusunda "tablodaki ortalama bağ enerjilerine göre" ve maddelerin gaz olduğu yazar; tablodan çıkan ΔH gerçek değere yakın olmalı.
- Sayısal ΔH şıklarında aynı sayının artısı ile eksisi yalnız bir kez geçiyorsa cevap o ikiliden biridir. İkinci bir ikili koy; bazı sorularda cevap artı olsun.
- 0 °C'deki su 0 °C'deki havaya ısı vermez: ısı, sıcaklık farkı varsa akar. Donma olayında havanın sıcaklığını sıfırın altında ver.
- "Isı maddede saklı kalır" denmez: ısı aktarılan enerjidir. "Ürünlerin entalpisi daha yüksektir" yazılır.
- İki bileşik için "aynı atomlardan oluşan" değil "formülü aynı olan" denir (metan ile etan da aynı atomlardan oluşur).
- "En kararlı hâl" ya da oluşum denklemi soruluyorsa bütün maddelerin hâli yazılır: H<sub>2</sub>(g), Zn(k).
- Hess adı programda yoktur. Döngü sorusunda "başlangıca dönülür" diye yazılır, öğrenci toplamın sıfır olduğunu buradan bulur.
- Sınavın gösterimi kitaptakinden farklıysa (ΔH°<sub>ol</sub>) konu anlatımında bir kez anılır.

## Doğrulama

1. **Betik:** `nushalar.sh`. Cevabı hesaplar, öteki dört şıkkın yanlışlığını, nedenleri, sırayı ve işlemleri denetler. İki doğru şık en sık görülen hatadır.
2. **Bağımsız çözüm:** soruları anahtarı görmeyen bir danışman ajana (`opus-danisman`) çözdür. Cevapsız metni ve cevapları kapatılmış sayfaları `node $S/scripts/danisman_paketi.js <klasör> <ünite>[:13,15]` hazırlar; yalnız bunları ver. Talim sayfası karşısındaki anlatım sayfasıyla birlikte verilir: sorular oradaki tabloya dayanabilir. Ham `unite.html` verilmez: cevap köşesi ve ters yazılı neden kutusu dosyanın içinde yazar. Çözen bir cevabı gördüyse o sorular başka bir ajana yeniden çözdürülür. Seviye tablosunu da ver ve şunları iste, yalnız sorunlu maddeleri yazsın:
   - cevap dizisi, her soruda tek doğru şık;
   - iki anlama gelen söz, yazılmamış kabul, bağlamla çelişen soru;
   - işlem yapmadan elenen şık;
   - yanlış yolla doğru sayıya varma (sayıları kodla denesin: toplam, oran, düz ortalama);
   - seviye: Usta denen soru gerçekten birbirine bağlı iki adım istiyor mu;
   - günlük değerlerin ve birimlerin gerçeğe uyması, zorlama Türkçe;
   - bildiği bir ÖSYM ya da yayınevi sorusuna benzeyen var mı.
   Raporun haklı bulduğun maddesi düzeltilir ve o soru **yeni açılan** bir ajana çözdürülür; eskisi doğru cevabı artık bilir. Haksız bulduğun maddeyi de gerekçesiyle yaz.
3. **Kaynak:** kimyasal gerçekleri (yük, değerlik, kaynama noktası, günlük değerler) kaynaktan doğrula. Emin olunmayan değer kullanılmaz.
4. **Tek veri:** öğretmen nüshasındaki işaret, anahtar ve çözüm aynı json'dan çıkar; elle ikinci kez yazılmaz.

## Telif

ÖSYM, MEB ve yayınevi soruları telif hakkıyla korunur. Metin, sayı seti, şekil ve şık dizisi kopyalanmaz; sayıları değiştirip aynı soruyu yazmak da kopyadır. Öğrenme çıktısından yola çıkıp kendi olayını kur. Kullanıcının isteği de budur: "örnekler ve sorular özgün olmalı, sakın iktibas yapma, kendin türet".

**Özgün soru nasıl çıkar?** Önce olayı seç, sonra bilgiyi: "1 mol X'in ısısı" yerine "leblebiyle ısınan su", "kuru buzlu aşı kutusu", "iki kombi". Olayın verisi kaynaktan doğrulanır, sayısı sadeleştirilir. Aynı olay iki kitapta ve iki testte yinelenmez; kullanılan olayların listesi gizli depodadır (`kitap-kaynaklari`, `kimya-rotasi/veri/kullanilan-olaylar.md`). **Olayı yazmadan önce** MEB'in o sınıftaki kitabında ve ÖSYM metinlerinde ara: ilk ünitelerde özgün sanılan iki fikir (arı kovanında yanan glikoz, uzay aracında CO₂ tutan lityum hidroksit) ders kitabında çıktı, yazılmadan elendi. Sonradan görülen benzerlikte sayıyı değiştirmek yetmez, olay da değişir. Arada biçimi de değiştir: hata avı, tepkime kartları, "bu tabloyla sınanamaz", kulüp kapısı, dedektif.

**Tara.** Ünite bitince cümleler kitapçıklarla karşılaştırılır (birkaç saniye):

```bash
python3 $S/scripts/ozgunluk.py $K/kitap/tyt-yerel/01-kimya-hayattir $K/kitap/tyt-soru/01-kimya-hayattir --kaynak <metin klasörü>
```

Metin klasörünü sen hazırlarsın: ÖSYM kitapçıkları (`cikmis-sorular.md` "Resmî adresler") ve MEB'in soru yazım kılavuzu indirilir, `pdftotext` ile çevrilir (iki sütunlu kitapçıkta `-layout` satırları karıştırır). TYT ve AYT yetmez: MSÜ de aynı konulardan sorar, MEB'in o sınıftaki ders kitabı da taramaya girer (ilk ünitelerde benzeyen dört sorunun üçü ders kitabıyla ortaktı). **YGS ve LYS'ye bakılmaz** (kullanıcının kuralı). Kitapçıklar siteden tek tek istenir; site geri çevirirse zorlanmaz, neyin tarandığı ve neyin taranamadığı teslimde yazılır. Metinler telifli olduğu için depoya konmaz. `KUSUR` satırı birebir söz dizisidir, soru değiştirilir; `bak` satırını kendin yargıla. Betik cümleye bakar, fikre bakmaz: bağımsız çözene ayrıca "tanıdık gelen soru var mı?" diye sor.

Bu depo herkese açıktır: yazdığın sorular (json dosyaları, PDF) buraya konmaz. Yerleri gizli depodur (`kimyagerbayramhoca-netizen/kitap-kaynaklari`, `kimya-rotasi/`); oturumda yoksa `add_repo` ile eklenir, kuralları oradaki `CLAUDE.md`'dedir. PDF'ler kullanıcıya sohbetten gönderilir. Yazı tipi, görsel ya da ortak kod eklenince gizli depo boş klasöre indirilip kitap oradan kurulur ve **basılan sayfalar** karşılaştırılır: ilk pakette iki yazı tipi eksikti, html aynı kaldığı için fark edilmemişti.
