# Derleme kitap: bir konu, birçok kaynak

Kitap tek bir eserin tercümesi değil de konu konu birçok eserden toplanıyorsa bu usul uygulanır: mukayeseli fıkıh ya da akaid, mezhepler tarihi, siyer, ahlâk, vaaz kitabı. Tek eser için SKILL.md § Klasik eser tercümesi yeter. Nakiller burada da `klasik-tercume` ile tercüme edilir, `agir-metin.md` § Kontrol noktaları ile sınanır. Kaynak ise metnin içinde köşeli ayraçta değil, kutunun altında ya da dipnotta verilir.

Usulün iki direği vardır: **fihrist onaylanmadan metin yazılmaz** ve **her sayfa bitmiş verilir**.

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
| Deliller | Âyet ve hadis kutuları. Altında yalnız hangi soruya baktığı söylenir; nasıl anlaşıldığı görüş sahiplerine bırakılır |
| Görüşler | Fihristteki sırayla. Her birinde: sahibini tanıtan bir cümle, kendi sözü (Arapçası ve tercümesi), hangi delile nasıl dayandığı. Karşı görüş de kendi kitabından ve yerilmeden verilir |
| Mukayese | Birleştikleri yer, ayrıldıkları yer (tablo), ayrılığın sebebi |
| Yorum | Yalnız kullanıcı isterse; imzalı, nakilden ayrı bir kutuda |
| Özet | Beş altı cümle; yeni bilgi girmez |

Görüşlerin sırası bir ölçüye bağlanır (vefat tarihi gibi) ve kitabın başında söylenir; sıra üstünlük bildirmez. Ayrılığın sebebi de bir nakildir, kimin söylediği yazılır. İbn Rüşd'ün mukayeseli fıkıh kitabı da bu yoldadır: ittifak ve ihtilaf edilen meseleleri delilleriyle verir, ihtilafın sebeplerini gösterir (*Bidâyetü'l-müctehid*, I, 9). Konuda karşılığı olmayan kısım atlanır, dolgu yazılmaz.

## 3. Nakil ve denge

- **Görüş, sahibinin kendi kitabından alınır.** Başkasının nakli ikinci sırada kalır ve cümlede söylenir: "Şehristânî, Eş'arî'nin … dediğini nakleder."
- **Bulunamayan görüş için "nakil bulamadık" denir.** Sonraki âlimin sözü mezhep imamına mal edilmez.
- **İki kaynak çatışırsa ikisi de yazılır.** Olmayan bir ihtilaf da varmış gibi gösterilmez.
- **Kaynağın kaydı düşmez:** şart, istisna, "umarım", "bir açıklamaya göre". En çok özette, tabloda ve haritada düşer. Kaynakta olmayan "her", "bütün", "hiçbiri" de eklenmez.
- **Dipnot, kaynağı olduğu sözün hemen ardında durur.** Başka şey söyleyen ikinci kaynak aynı nota sığdırılmaz; okuyucu onu aynı görüşte sanır.
- **Tasnif ve tablo bizimse sayfada söylenir.** Kuralı koyan âlimin adı metinde geçer; kural kitabın kendi hükmü gibi yazılmaz.
- **Denge korunur:** Örnekler tek taraftan seçilmez, mukayesede tercih yapılmaz. Bir topluluğa muhalifinin verdiği ad, onun kendi adı gibi yazılmaz.
- **Tercüme bizimdir.** Yayımlanmış Türkçe tercümeden ve muhakkikin notundan metin alınmaz.

## 4. Sayfa sayfa çalışma

Parça bir sayfadır. Yazısı, tablosu, dipnotu ve sayfa düzeni bitmiş verilir; düzen sona bırakılmaz.

**Kurulum.** Yazım sürerken açılış, besmele ve içindekiler sayfaları kapalı durur (künyede `acilis_sayfasi`, `besmele_sayfasi`, `icindekiler: hayır`), `uzman_onayi: gerekli` yazılır. Metnin önüne `== ÖN KISIM ==` ve `# Bu Kitap Hakkında` konur: TASLAK kutusu oraya düşer, onaydan sonra kalkınca yazılmış sayfalar kaymaz.

Bölüme başlarken, metinden önce, `notlar/bolumN-plan.md` açılır. İçinde şunlar durur:

- **Kaynak tablosu:** satırı konu, sütunu görüş; kutuda kitap ve sayfa. Boş kutu, o konuda nakil bulunamadığını yazmaya başlamadan gösterir.
- **Sayfa tablosu:** sayfa, konu, büyük öge, kaynak, durum.
- Sonraki sayfalara kalan notlar, başka bölüme bırakılan konular.

Her sayfada sıra aynıdır:

1. **Kaynağı aç.** Arapça cümle, yeri ve linki önce deftere, metin sonra yazılır. Ana metnin defteri `denetim/kaynak-defteri.yaml`'dır; kitap klasörünün kökündeki defter yalnız izahtaki parantezli atıflar içindir.
2. **Yaz.** Âlim ilk anışta bir iki kelimeyle tanıtılır, vefat tarihi yanında verilir (`yazim-kilavuzu.md` § Noktalama ve tipografi).
3. **Diz ve bak.** `yap kitap.md --bicim pdf`, sonra `pdftoppm -r 200 -f N -l N -png cikti/<ad>.pdf sayfa` (N, PDF'teki sıradır). Resmi aç ve okuyucu gibi oku.
4. **Denetle.** `denetle`, sonra `mukabele`. `✗` ve `–` kalmaz, `?` kaynağından okunur.
5. **Gönder ve dur.** Yalnız o sayfanın resmi ya da PDF'i gider. Sıradaki sayfayı tek cümleyle söyle. Kullanıcı "durmadan devam et" derse yalnız bu durak kalkar, öbür dört adım her sayfada yapılır.

Bitmiş sayfada en çok bir büyük öge (tablo, harita, uzun alıntı; kısa âyet ve hadis kutusu sayılmaz) bulunur, tablo sayfaya bölünmez, sayfanın sonunda başlık ya da tek satır kalmaz. Karşılıklı iki sayfa birlikte düşünülür.

Ara başlık bitince sayfaları, metni yazmamış bir denetçi kaynaklarıyla karşılaştırır (`agir-metin.md` § Denetim ajanı istemi). İlk derlemenin denetimlerinde en çok şu dördü çıktı, istemde ayrıca sorulur: kaynağın söylemediği ek, düşen kayıt, anılmayan görüş, kaydı kaybolmuş tablo kutusu. Bulgu, kaynağından doğrulanmadan uygulanmaz.

**Kayıt.** Kullanıcının düzeltmesi `IS.md`'nin "Bu işe özel kurallar" kısmına, sayfanın durumu plana, nakil deftere aynı gün yazılır. Yeni oturum kitaba bu üç dosyayla devam eder.
