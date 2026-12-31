# Derleme kitap: bir konu, birçok kaynak

Kitap tek bir eserin tercümesi değil de konu konu birçok eserden toplanıyorsa bu usul uygulanır: mukayeseli fıkıh ya da akaid, mezhepler tarihi, siyer, ahlâk, vaaz kitabı. Tek eser için SKILL.md § Klasik eser tercümesi yeter. Nakiller burada da `klasik-tercume` ile tercüme edilir, `agir-metin.md` § Kontrol noktaları ile sınanır. Kaynak ise metnin içinde köşeli ayraçta değil, kutunun altında ya da dipnotta verilir.

Usulün iki direği vardır: **fihrist onaylanmadan metin yazılmaz** ve **her sayfa bitmiş verilir**. Bitmiş bir örnek konu (*Abdestte Niyet Şart mı?*, defteri ve planıyla) `assets/sablon/derleme/` klasöründedir.

## 1. Yazmadan önce

1. **Kapsam.** Okuyucu kim, hangi görüşler hangi sırayla, hangi dönem, Arapça metin konacak mı, yorum isteniyor mu? Söylenmeyen yerde makul olanı seç ve bir cümleyle bildir. Yalnız kitabı baştan değiştirecek noktayı sor.
2. **Fihrist.** Konular, sırası, her birinin tahmini sayfası ve her görüşün ana kitapları. Kitap olarak görüş sahibinin kendi eseri aranır: önce `shamela_find`, Şâmile'de yoksa archive.org'daki taraması. Bulunan kitap numarasıyla yazılır, bulunamayan listede açıkça işaretlenir.
3. **Dur.** Fihristi göster ve onay bekle. Örnek diye de metin yazma: sıra değişince yazılan sayfa boşa gider.
4. **Numune.** Önce konunun açılış sayfası, sonra bütün konu yazılır. Açılış sayfası bölüm başlığıyla, kitapta nasıl duracaksa öyle dizilir ve iskeletin sığan kadarını alır. Boyu, yazı tipini, atıf biçimini ve yazım tercihlerini burada sen seç ve söyle; kullanıcı gördüğünü değiştirir. Sonradan değişirse yazılmış bütün sayfalar yeniden dizilir. Sayfa tahmini de numuneden sonra yenilenir. Numune beğenilmeden ikinci konuya geçilmez.

## 2. Konunun iskeleti

Her konu aynı sırayla yürür, okuyucu aradığını hep aynı yerde bulur.

| Kısım | İçinde ne var |
|---|---|
| Mesele nedir? | Önce herkesin birleştiği nokta, sonra ayrılığı doğuran sorular. Kimin ne dediği görüşlere bırakılır |
| Harita | Konunun yolu tek sayfada, dalları konunun ara başlıkları (aşağıda) |
| Deliller | Âyet ve hadis kutuları. Altında yalnız hangi soruya baktığı söylenir; nasıl anlaşıldığı görüş sahiplerine bırakılır |
| Görüşler | Fihristteki sırayla. Her birinde: sahibini tanıtan bir cümle, kendi sözü (Arapçası ve tercümesi), hangi delile nasıl dayandığı. Karşı görüş de kendi kitabından ve yerilmeden verilir |
| Mukayese | Birleştikleri yer, ayrıldıkları yer (tablo), ayrılığın sebebi |
| İzah | Delillerin nasıl anlaşıldığı, kenarı çizgili bölgede (§ 3) |
| Yorum | Yalnız kullanıcı isterse; imzalı, nakilden ayrı (§ 3) |
| Özet | Beş altı cümle; yeni bilgi girmez (§ 3) |

Görüşlerin sırası bir ölçüye bağlanır (vefat tarihi gibi) ve kitabın başında söylenir; sıra üstünlük bildirmez. Ayrılığın sebebi de bir nakildir, kimin söylediği yazılır. İbn Rüşd'ün mukayeseli fıkıh kitabı da bu yoldadır: ittifak ve ihtilaf edilen meseleleri delilleriyle verir, ihtilafın sebeplerini gösterir (*Bidâyetü'l-müctehid*, I, 9). Konuda karşılığı olmayan kısım atlanır, dolgu yazılmaz.

**Harita** okuyucuya konunun yolunu baştan gösterir. `::: harita` kutusundaki listeden kendiliğinden çizilir (`kaynak-bicimi.md` § Kutular).

- Konunun ikinci sayfasında tek başına durur (`| sayfa`). Önündeki sayfa, yolu anlatan iki üç cümleyle biter.
- Dallar haritadan sonra gelen ara başlıklardır: aynı ad, aynı sıra. İzah da bir daldır; yorum ve özet girmez. Bir başlık değişirse haritada da değiştirilir, `denetle` unutulanı gösterir.
- Madde beş altı kelimedir ve metinde karşılığı vardır; haritada yeni bilgi verilmez. Kısaltınca kaynağın kaydı düşüyorsa madde soru olarak yazılır: "Teyemmüm: abdestten nasıl ayrılır?"
- Konuda bir harita yeter. Üç dört sayfalık konuda hiç konmaz.
- Zaman çizelgesi ve pano gibi çizimler bu kutunun işi değildir; `gorsel-studyo` skill'i varsa onunla yapılır, kitaba resim olarak girer. Hiçbir çizimde canlı figürü bulunmaz.

## 3. İzah, yorum, özet

Üç ses karışmaz: nakilde âlim konuşur, izahta delilin nasıl anlaşıldığı kaynağıyla anlatılır, yorumda kitabı hazırlayan konuşur.

**İzah** (`::: izah Başlık` … `:::`) konuyu ilk kez okuyan içindir. Şablonu sabittir (`agir-metin.md` § İzah katmanı'ndaki şablon tek eserin tercümesine aittir, burada kullanılmaz):

| `###` başlık | İçinde ne var |
|---|---|
| Ne aranıyor? | Düğüm üç dört cümlede: nerede birleşip nerede ayrılıyorlar, kimi hangi âlimden dinleyeceğiz |
| Delil delil | Deliller numaralı ve koyu, altında her taraf bir madde. **Önce delili getiren konuşur, sonra öbür taraf cevap verir.** Mukayese'de ayrılığın sebebi diye anılan nokta burada da bir delil olarak ele alınır |
| Bir bakışta | Satırı delil, sütunu görüş olan tablo; her kutuda sözün sahibi ayraç içinde |
| Kilit kavramlar | Tartışmanın üzerinde döndüğü iki üç terim: tanımı ve bu meselede ne işe yaradığı |
| Neden önemli? | Ayrılığın neyi değiştirdiği, neyi değiştirmediği; bu da kaynağıyla |

- Kaynak burada da dipnotta verilir ve ana metnin defterine yazılır; izah için ayrı defter açılmaz.
- Kanaat girmez. "Daha güçlü", "daha doğru" gibi hükümler ancak söyleyenin adıyla yazılır.
- Bir tarafın cevabı bulunamadıysa uydurulmaz, bulunamadığı söylenir.
- Yeri ve uzunluğu numunede seçilir, bütün konularda aynı kalır. Örnekte Mukayese'den sonra tek izah vardır, yaklaşık 550 kelime. Kullanıcı geniş izahat isterse her görüşün sonuna ayrı izah konur; biri 1.000–1.500 kelimeyi bulur.

**Yorum** yalnız kullanıcı isterse yazılır.

- Başlığı sahibini söyler: `## Claude'un Yorumu`. Altında önce `::: not Bu bölüm nakil değildir` kutusu gelir: kim konuşuyor, âlim olmadığı, fetva vermediği, yanlışının kendisine ait olduğu.
- Birinci şahısla iki üç kısa paragraftır, her biri koyu bir cümleyle başlar: tarafların hangi soruya cevap verdiği, her birinin açıklaması gereken yer, emin olunmayan noktalar. Aranıp bulunamayan nakil burada bildirilir.
- Kullanıcı istemedikçe tercih yapılmaz. Yeni nakil girmez: âlime nispet edilen her söz, konunun içinde kaynağıyla geçmiş olmalıdır.
- `::: ortala` içinde imzayla biter (*Claude*). İmza yorumdan ayrı sayfaya düşerse metin kısaltılır.

**Özet** tek paragraftır, beş altı cümledir ve konunun sırasını izler: birleşilen nokta, görüşler, ayrılığın sebebi. Yeni bilgi, isim ya da kaynak girmez; görüşün kaydı burada da durur. Yazılınca her cümlesi metindeki yeriyle karşılaştırılır.

## 4. Nakil ve denge

- **Görüş, sahibinin kendi kitabından alınır.** Başkasının nakli ikinci sırada kalır ve cümlede söylenir: "Şehristânî, Eş'arî'nin … dediğini nakleder."
- **Bir âlimin sözü bütün mezhebe yüklenmez.** Delil "Cessâs'a göre" diye verilir, "Hanefîlere göre" diye değil. Sonraki âlimin sözü mezhep imamına mal edilmez.
- **Hüküm bildiren kelime sahibiyle yazılır.** "Şart", "farz", "sünnet" ayrı hükümlerdir; kaynaklar ayrı kelime kullanıyorsa ikisi de verilir.
- **Bulunamayan görüş için "nakil bulamadık" denir.** Kitapta söyleyeni yazılı olmayan söz de kimseye nispet edilmez, öyle olduğu söylenir.
- **İki kaynak çatışırsa ikisi de yazılır.** Olmayan bir ihtilaf da varmış gibi gösterilmez.
- **Kaynağın kaydı düşmez:** şart, istisna, "umarım", "bir açıklamaya göre". En çok özette, tabloda ve haritada düşer. Kaynakta olmayan "her", "bütün", "hiçbiri" de eklenmez.
- **Dipnot, kaynağı olduğu sözün hemen ardında durur.** Başka şey söyleyen ikinci kaynak aynı nota sığdırılmaz; okuyucu onu aynı görüşte sanır.
- **Tasnif ve tablo bizimse sayfada söylenir.** Kuralı koyan âlimin adı metinde geçer; kural kitabın kendi hükmü gibi yazılmaz. Metinde anılan her delil tabloda da durur, yazılmayanı okuyucu "yok" sanır.
- **Denge korunur:** Örnekler tek taraftan seçilmez, mukayesede tercih yapılmaz. Bir topluluğa muhalifinin verdiği ad, onun kendi adı gibi yazılmaz.
- **Tercüme bizimdir.** Yayımlanmış Türkçe tercümeden ve muhakkikin notundan metin alınmaz.

## 5. Kitabın başında söylenecekler

"Bu Kitap Hakkında" bir sayfadır ve okuyucuya altı şeyi söyler:

1. **Sıra:** konunun kısımları; görüşlerin hangi ölçüyle dizildiği ve sıranın üstünlük bildirmediği.
2. **Kaynak:** görüşün kendi kitabından alındığı, nakledenin anıldığı, sayfa numaralarının Kaynakça'daki baskılara ait olduğu.
3. **Tercüme ve işaretler:** tercümenin kime ait olduğu; köşeli ve yuvarlak ayraç; üç noktanın yalnız cümleden atlanan yeri gösterdiği; harekeyi kimin koyduğu, neyin düzeltildiği.
4. **Tarihler:** hicrî/milâdî yazılış.
5. **İzah ve yorum:** izahın nakle dayandığı, yorumun kime ait olduğu.
6. **Sınır:** kitabın görüşleri tanıttığı, fetva vermediği.

Bu sayfa kitabın gerçek hâlini anlatır. Kitap bitince yeniden okunur ve tutulmayan söz çıkarılır: "Her görüş kendi kitabından alındı" yazıyorsa gerçekten öyle midir?

## 6. Sayfa sayfa çalışma

Parça bir sayfadır. Yazısı, tablosu, dipnotu ve sayfa düzeni bitmiş verilir; düzen sona bırakılmaz.

**Kurulum.** `python3 -I "$K" yeni <klasör> --tur derleme` örnek konuyu dolu hâliyle kurar: `kitap.md`, `denetim/kaynak-defteri.yaml`, `notlar/bolum1-plan.md`. Kutuların, izahın ve yorumun yazılışına oradan bakılır; sonra örneğin metni, Kaynakça'sı, defter kayıtları ve planı silinip kendi konun yazılır. Künyesi yazıma hazırdır:

- Açılış, besmele ve içindekiler sayfaları kapalıdır; kitap bitince açılır.
- `uzman_onayi: gerekli` yazılıdır. TASLAK kutusu "Bu Kitap Hakkında" sayfasına düşer, onaydan sonra kalkınca yazılmış sayfalar kaymaz. Onay konu konu verilir; ardına yeni konu eklenince düşmez.
- `dipnot_ayni_sayfada: evet` notu işaretiyle aynı sayfada tutar. Sayfa altında boşluk kalırsa cümle kısaltılır.

Bölüme başlarken, metinden önce, `notlar/bolumN-plan.md` açılır. İçinde şunlar durur:

- **Kaynak tablosu:** satırı soru, sütunu görüş; kutuda kitap ve sayfa. Aranıp bulunamayana **yok** yazılır, bakılmayan kutu boş kalır. Eksik böylece yazmaya başlamadan görünür, bakılmamış yer de "bulunamadı" sanılmaz.
- **Sayfa tablosu:** sayfa, konu, büyük öge, kaynak, durum.
- Sonraki sayfalara kalan notlar, başka bölüme bırakılan konular.

Her sayfada sıra aynıdır:

1. **Kaynağı aç.** Arapça cümle, yeri ve linki önce deftere, metin sonra yazılır. Derlemede tek defter vardır: `denetim/kaynak-defteri.yaml`. İzahın kaynakları da oraya yazılır. Dipnotta ve kutunun altında yazılan her yerin orada kaydı olur, sayfa aralığının ("s. 12–14") iki ucunun da. Dipnotta eserin adı kısaltılabilir (*Tabakāt*), kutunun altına defterdeki adıyla yazılır.
2. **Yaz.** Âlim ilk anışta bir iki kelimeyle tanıtılır, vefat tarihi yanında verilir (`yazim-kilavuzu.md` § Noktalama ve tipografi). Tarihin dayanağı defterin sonundaki listeye yazılır.
3. **Diz ve bak.** `yap kitap.md --bicim pdf`, sonra `pdftoppm -r 200 -f N -l N -png cikti/<ad>.pdf sayfa` (N, PDF'teki sıradır). Resmi aç ve okuyucu gibi oku.
4. **Denetle.** `denetle`, sonra `mukabele`. `✗` ve `–` kalmaz, `?` kaynağından okunur. `denetle` şunları `•` ile bildirir, kayıt ya da metin düzeltilir: yazılıp da defterde kaydı olmayan yer, söyleyeni yazılmamış nakil, söyleyeni anıldığı yerde geçmeyen söz. Sınırı: kaydın o söz için tutulup tutulmadığına bakmaz, aynı sayfanın başka bir kaydı varsa susar; hadisin bab numarasını da sormaz. Onları ara başlık bitince denetçi okur.
5. **Gönder ve dur.** Yalnız o sayfanın resmi ya da PDF'i gider. Sıradaki sayfayı tek cümleyle söyle. Kullanıcı "durmadan devam et" derse yalnız bu durak kalkar, öbür dört adım her sayfada yapılır.

Bitmiş sayfada en çok bir büyük öge (tablo, harita, uzun alıntı; kısa âyet ve hadis kutusu sayılmaz) bulunur, tablo sayfaya bölünmez, sayfanın sonunda başlık ya da tek satır kalmaz. Karşılıklı iki sayfa birlikte düşünülür.

Ara başlık bitince sayfaları, metni yazmamış bir denetçi kaynaklarıyla karşılaştırır (`agir-metin.md` § Denetim ajanı istemi). Denetimlerde en çok şu beşi çıktı, istemde ayrıca sorulur: kaynağın söylemediği ek, düşen kayıt, anılmayan görüş ya da delil, kaydı kaybolmuş tablo kutusu, bütün mezhebe yüklenen tek âlim sözü. Bulgu, kaynağından doğrulanmadan uygulanmaz. Düzeltme satırları kaydırır: sayfalar yeniden dizilip okunur, `denetle` ve `mukabele` yeniden koşturulur, plandaki sayfa tablosu yenilenir.

**Kayıt.** Kullanıcının düzeltmesi `IS.md`'nin "Bu işe özel kurallar" kısmına, sayfanın durumu plana, nakil deftere aynı gün yazılır. Yeni oturum kitaba bu üç dosyayla devam eder.
