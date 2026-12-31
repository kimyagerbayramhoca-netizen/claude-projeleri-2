# ÖSYM soru mantığı ve 17 şablon

Soru yazılacaksa `soru-yazimi.md` ile birlikte okunur: bu belge **hangi soruyu** kuracağını, öteki **nasıl yazacağını** söyler. Dayanağı 2018–2026 TYT ve AYT’nin 180 kimya sorusudur (63 + 117).

- Kodlar: `$S/kitap-eki/osym_kodlari.json` (soru metni yoktur, yalnız yıl, numara ve kod).
- Basılı katalog ve her şablonun özgün örneği: gizli depo `kitap-kaynaklari`, `kimya-rotasi/osym-katalog/` (`bash bas.sh`).
- Bu dosyayı oradaki `belge.py` yazar; elle düzeltme. Kural, düğüm ve öneriler bizim çıkarımımızdır, ÖSYM’nin açıklaması değildir.
- **Alınan yalnız iskelettir.** ÖSYM’nin cümlesi, olayı, sayı takımı ve şıkkı alınmaz; soru bitince `ozgunluk.py` ile taranır. YGS ve LYS’ye bakılmaz.

İçindekiler: [Soru yazarken sıra](#soru-yazarken-sıra) · [On kural](#on-kural) · [17 şablon](#17-şablon) · [Düğümler](#düğümler) · [Yanlış şık üretme](#yanlış-şık-üretme) · [Kök ve öncül kalıpları](#kök-ve-öncül-kalıpları) · [Konu ve şablon](#konu-ve-şablon) · [Test reçetesi](#test-reçetesi) · [Programdan çıkan hesaplar](#programdan-çıkan-hesaplar)

## Soru yazarken sıra

1. Durak kartını oku (`plan.py TYT 9.4`): hesap sınırı şablonu da sınırlar. `nitel` ve `yasak` durakta 13–16 kullanılmaz.
2. "Konu ve şablon" tablosundan şablonu seç; bir testte aynı şablon en çok üç kez geçsin.
3. Düğümü tek cümleyle yaz: öğrenci neyi gözden kaçıracak? Düz bilgi sorusu (düğümsüz) testte en çok bir iki tanedir.
4. İskeleti doldur, sonra yanlış şıkları "Yanlış şık üretme" tablosundan çıkar; her birinin hesabını soruya yaz. İskeletteki yargı sırası örnektir: yanlış yargı her soruda III'e düşerse öğrenci kalıbı sezer, yerini değiştir.
5. Kullandığın şablonun numarasını soruya yaz: `"sablon": 9`. Test bitince `python3 $S/scripts/sablon_say.py <ünite ya da kitap klasörü>` dağılımı sınavınkiyle yan yana koyar; numarası olmayan ya da biçimine uymayan soru hatadır. Hedef tek testte değil kitabın bütününde tutar.

## On kural

1. **Bir soruya bir düğüm koy.** Soruların 131’i bir ya da iki adımda biter (TYT %84, AYT %67). *Bizde:* Yazmadan önce tek cümleyle söyle: “Bu soruda öğrenci neyi gözden kaçırır?” İki cevap çıkıyorsa iki soru yaz.
2. **Önce durum, sonra iş.** Durum ince yazıyla anlatılır, yapılacak iş koyu kökte tek cümleyle istenir. “Buna göre” sözü 76 soruda bu iki parçayı bağlar. *Bizde:* Kökte yeni bilgi verme; kökü okuyan ne yapacağını bilsin.
3. **Verdiğin her şey kullanılsın.** Gereksiz bilgi seyrektir: 5 soruda bilerek konmuş, onlarda da iş zaten gerekeni ayırmaktır (“hesap için hangisi gerekir?”). *Bizde:* Her veriyi tek tek kapat; soru yine çözülüyorsa o veriyi çıkar.
4. **Varsayımı parantezde yaz.** “İdeal gaz”, “tamamen iyonlaşır”, “ısı kaybı ihmal edilir” gibi koşullar kökten sonra parantez içinde verilir (28 soru). *Bizde:* İtiraz gelebilecek her yere bir varsayım cümlesi koy.
5. **Yanlış şıkkı hatadan üret.** İşaret, katsayı, birim, unutulan adım: her biri ayrı bir şıktır. Şıkların hiçbiri boşa konmaz. *Bizde:* Her yanlış şıkkın yanına onu seçen öğrencinin hatasını yaz; yazamıyorsan şıkkı değiştir.
6. **Kimi zaman sonuçtan geriye sor.** Sonuç verilir, neden ya da başlangıç sorulur: “Akış hızları eşitse sıcaklıklar için ne söylenir?” (iki okumaya göre 4–9 soru). *Bizde:* Bilinen bir soruyu ters çevir; en ucuz zorlaştırma yoludur.
7. **Adı söyleme, ipucunu ver.** Madde X, Y, Z olur; kimliği özelliğinden bulunur (iki okumaya göre 8–12 soruda düğüm budur). *Bizde:* İpuçlarından her biri şıkların bir bölümünü elesin, hiçbiri tek başına yetmesin.
8. **Sınırı söyleme.** Doygunluk, sınırlayıcı bileşen, dipte kalan madde kökte anılmaz (hepsi TYT’de, 4 soru). Fark etmeyen öğrenci temiz bir yanlış sonuca varır. *Bizde:* Sınırı görmeyenin sonucunu mutlaka şıklara koy.
9. **Olumsuz kökü seyrek kullan.** 180 sorunun 11’inde “yanlıştır” ya da “değişmez” sorulmuş (%6); sözün altı 11 sorunun hepsinde çizili. *Bizde:* On soruluk testte en çok bir olumsuz kök.
10. **Şıkları düzenli diz.** Okunabilen 30 sayısal sorunun hepsinde şıklar sıralı: 22’si küçükten büyüğe, 8’i büyükten küçüğe. Karışık dizilen yok. *Bizde:* Sayıları küçükten büyüğe, öncül kümelerini tekliden çokluya diz.

## 17 şablon

Sayılar TYT / AYT soru sayısıdır. İskelette / satır başını gösterir.

### Öncüllü sorular

Şıklar “Yalnız I, I ve II …” biçimindedir.

**1. Kavram yoklaması** (5 / 3) · üç yargı, veri yok
- Ölçer: Kavramı tanımıyla, nedeniyle ve etkileriyle birlikte bilip bilmediğini.
- İskelet: [Kavram] ile ilgili / I. [tanımı ya da kaynağı] / II. [bir etkenle nasıl değiştiği] / III. [bilinen bir yanılgı] / ifadelerinden hangileri doğrudur?
- Kurarken: Üç yargı kavramın üç ayrı yüzüne baksın; biri ötekinin cevabını ele vermesin. Yanlış yargı gerçek bir yanılgı olsun; doğru cümlenin ters çevrilmişi hemen sezilir.
- Çırak: iki yargı tanımdan · Kalfa: bir yargı neden–sonuç · Usta: yargıda koşul sözü: “aynı sıcaklıkta”

**2. Veriden üç yargı** (9 / 17) · deney, tablo, grafik ya da denklem + üç yargı
- Ölçer: Veriyi okuyup kavrama bağlamayı.
- İskelet: [Deney, tablo, grafik ya da denklem] / Buna göre / I. [veriden doğrudan okunan] / II. [bir adım çıkarılan] / III. [ters ilişkiye ya da başka kavrama bağlanan] / ifadelerinden hangileri doğrudur?
- Kurarken: Veriyi kapatınca cevaplanabilen yargı varsa onu değiştir. Yargılar kolaydan zora dizilsin; öğrencileri ayıran üçüncüsü olsun.
- Çırak: üç yargı da doğrudan okunur · Kalfa: biri çıkarım ister · Usta: sonuç verilir, nedeni yargı olur

**3. Üç yargı, üç ayrı hesap** (2 / 6) · her yargı kendi başına hesaplanır
- Ölçer: Aynı durumda hangi bağıntının ne için kullanıldığını bilmeyi.
- İskelet: [Sayısal durum ya da denklem] / Buna göre / I. [birinci bağıntı: sayı] / II. [ikinci bağıntı: sayı] / III. [üçüncü bağıntı ya da karşılaştırma] / ifadelerinden hangileri doğrudur?
- Kurarken: Bir yargının sonucu ötekinde kullanılmasın; öğrenci birini yapamasa da öbürlerini denesin. Yanlış yargının sayısı da bir hatanın sonucu olsun, rastgele yazılmasın.
- Çırak: iki hesap, bir kavram · Kalfa: üç hesap, sayılar sade · Usta: yargılardan biri ters tepkime ya da oran ister

**4. Öncülde madde, olay ya da işlem** (6 / 4) · “hangilerinde”, “hangileri artırır”
- Ölçer: Tanımı tek tek örneklere uygulamayı.
- İskelet: [Sistem ya da özellik] / I. [madde / olay / işlem] / II. [madde / olay / işlem] / III. [madde / olay / işlem] / Yukarıdakilerden hangileri [özelliği taşır / sonucu artırır]?
- Kurarken: Üç öncülün biri açık örnek, biri ilk bakışta uymayan örnek, biri tuzak olsun. Olumsuz etkileyen ile hiç etkilemeyeni ayırdığı bir işlem koy (kataliz, katı eklemek, asal gaz eklemek).
- Çırak: üçü de bilinen örnek · Kalfa: biri tanımın sınırında · Usta: işlem aynı anda iki şeyi değiştirir

**5. Hangi bilgi gerekir, hangi işlem ayırt eder?** (2 / 2) · hesabı değil planı sorar
- Ölçer: Çözüm yolunu ya da deneyi planlamayı.
- İskelet: [Amaç ve düzenek] / Bunun için / I. [gerekli nicelik] / II. [gerekli nicelik] / III. [doğru ama işe yaramayan bilgi] / niceliklerinden hangileri bilinmelidir?
- Kurarken: Hesap yaptırma, sayı verme; yalnız neyin gerektiğini sor. İşe yaramayan bilgi doğru ve konuyla ilgili olsun; yanlış bilgi koymak soruyu kolaylaştırır.
- Çırak: bir gereksiz bilgi · Kalfa: eşit tutulan nicelik gizli verilir · Usta: iki yoldan biri yetersizdir

### Beş yargı

Beş şık da tam cümledir; biri doğru ya da biri yanlıştır.

**6. Tek maddeye beş yargı** (9 / 9) · atom, molekül, bileşik, işaret
- Ölçer: Bir madde hakkındaki dağınık bilgileri bir araya getirmeyi.
- İskelet: [Atom, molekül, bileşik ya da işaret] ile ilgili aşağıdaki ifadelerden hangisi doğrudur (yanlıştır)? / A) [yeri] B) [sayısı] C) [davranışı] D) [sınıfı] E) [bir karşılaştırma]
- Kurarken: Beş şık beş ayrı özelliğe baksın; iki şık birbirinin tersi olursa cevap ikisinden biridir. Şıkların uzunluğu birbirine yakın olsun; en uzun şık doğru sanılır.
- Çırak: bilgi soran beş şık · Kalfa: iki şık sayım ya da çıkarım ister · Usta: maddenin adı verilmez, ipucu verilir

**7. Deneye, şekle, grafiğe beş yargı** (3 / 13) · pil, titrasyon, enerji ve denge grafiği
- Ölçer: Düzeneği ya da grafiği bütün olarak okumayı.
- İskelet: [Düzenek ya da grafik] + [tek ipucu] / Buna göre aşağıdakilerden hangisi doğrudur? / A–E) [aynı ipucundan çözülen beş yargı]
- Kurarken: Tek ipucu bütün şıkları çözsün: hangi elektrodun kütlesi azalıyor, hangi eğri daha dik. Yanlış şıkların en az ikisi aynı ters ilişkiden doğsun; işin yönünü karıştıran öğrenci birinde kalsın.
- Çırak: ipucu açıkça yazılı · Kalfa: ipucu şekilde ya da eksende · Usta: iki değişken birlikte değişir

### Seçme

Şıklar ad, formül, madde, eş ya da sıradır.

**8. Addan formüle, tanımdan ada** (5 / 4) · ad, formül, tanım ve yapı arasında geçiş
- Ölçer: Kimyanın dilini iki yöne de kullanmayı.
- İskelet: [Ad / tanım / yapı formülü] / … aşağıdakilerden hangisidir? / A–E) [en çok karışan beş komşu]
- Kurarken: Yanlış şıklar komşu bilgiden gelsin: benzer ad, eksik ön ek, bir numara kayması. Tek başına ezberle çözülmesin; bir kural da kullandırsın (yük denkliği, zincir seçimi).
- Çırak: tanımdan ada · Kalfa: addan formüle, yük denkliğiyle · Usta: tariften yapıya, yapıdan ada

**9. Koşula uyanı bul** (0 / 5) · beş aday, bir koşul
- Ölçer: Bir ölçütü beş örneğe tek tek uygulamayı.
- İskelet: Aşağıdaki [madde / denklem / değişim]lerden hangisi [koşulu] sağlar (sağlamaz)?
- Kurarken: Beş aday da koşulla gerçekten sınansın; bakınca elenen aday koyma. İki aday, koşulun yalnız yarısını sayan öğrenciyi yakalasın.
- Çırak: ölçüt tek bilgi · Kalfa: ölçüt sayım ya da kısa hesap · Usta: iki ölçüt birlikte

**10. Eşleştirme** (7 / 3) · öge ile özelliği yan yana
- Ölçer: Birden çok sınıflamayı aynı anda doğru yapmayı.
- İskelet: Aşağıdakilerin hangisinde [öge] ile [özelliği] doğru (yanlış) eşleştirilmiştir? / ya da: [üç ögenin] sırasıyla karşılığı hangisidir?
- Kurarken: Satır biçiminde dört doğru, bir yanlış satır yaz. Üçlü dizilişte her yanlış şık en az bir ögeyi doğru versin; yoksa tek ögeyi bilen soruyu çözer.
- Çırak: iki sınıf, beş satır · Kalfa: üç öge, üç sınıf · Usta: ögelerden biri iki sınıfın sınırında

**11. Sıralama** (8 / 2) · üç sistemi bir niceliğe göre dizme
- Ölçer: Karşılaştırırken bütün değişkenleri hesaba katmayı.
- İskelet: [Üç sistem ve verileri] / Buna göre [nicelik] arasındaki ilişki aşağıdakilerin hangisinde doğru verilmiştir? / A) X > Y > Z … E) Z > Y > X
- Kurarken: Tek bir sayıya bakan öğrencinin kurduğu sıra şıklarda bulunsun; o sırayı da hesapla. Doğru sıra, verilen sayıların görünen sırasıyla aynı olmasın.
- Çırak: tek eğilim · Kalfa: iki veriden oran · Usta: biri doygun ya da eşitlik var: X = Y > Z

**12. Gizli madde** (5 / 2) · ipuçlarından kimlik; kökü “hangisi olabilir?”
- Ölçer: Özellikten maddeye geri gitmeyi.
- İskelet: X: [ipucu] Y: [ipucu] (Z: [ipucu]) / Buna göre X, Y (ve Z) aşağıdakilerden hangisi olabilir? / A–E) [madde çiftleri ya da üçlüleri]
- Kurarken: Her yanlış şık ipuçlarından birine uysun, birini bozsun. Kökte “olabilir” de; ipuçlarına uyan başka madde de vardır.
- Çırak: iki madde, iki ipucu · Kalfa: üç madde, tablo · Usta: ipucu tepkimeden ya da orandan çıkar

### Sayı ve bağıntı

Şıklar sayı ya da harfli bağıntıdır.

**13. Tek bağıntılı hesap** (0 / 12) · bir bağıntı ya da bir sayım
- Ölçer: Doğru bağıntıyı seçip yerine koymayı.
- İskelet: [İki ya da üç nicelik] / Buna göre [istenen nicelik] kaçtır?
- Kurarken: Sayılar akıldan bölünecek kadar sade olsun; zorluk sayıda değil, bağıntıda. Dört yanlış şıkkın her biri ayrı bir yanlış yoldan hesaplansın.
- Çırak: yerine koy · Kalfa: bir birim çevir · Usta: harfli yaz: “kaç katı”, “a cinsinden”

**14. Zincir hesap** (0 / 25) · ara sonuç yazmadan bitmeyen soru
- Ölçer: Adımları sırayla ve eksiksiz yürütmeyi.
- İskelet: [Birinci durum] → [işlem: seyreltme, karıştırma, tepkime] → [ikinci durum] / Buna göre [istenen] kaçtır?
- Kurarken: Ara sonuç şıklarda bulunsun. Son adım küçük olsun ve unutulabilsin: iyon sayısı, yarım mol, mL ile L.
- Çırak: iki adım · Kalfa: üç adım · Usta: başlangıç değil sonuç verilir, geriye gidilir

**15. Sınırlı hesap** (2 / 1) · doygunluk, sınırlayıcı bileşen, dipte kalan
- Ölçer: Hesaptan önce sınırı fark etmeyi.
- İskelet: [İki miktar ya da bir çözünürlük değeri] / Buna göre [oluşan / çözünen / kalan] miktar kaçtır?
- Kurarken: Sınırı görmeyen öğrencinin sonucu mutlaka şıklarda olsun. “Artan”, “sınırlayıcı” gibi sözleri kökte söyleme; fark etmek öğrencinin işidir.
- Çırak: sınır açıkça yazılı · Kalfa: sınır veriden bulunur · Usta: üç ayrı karışımda üç kez aranır

**16. Tepkimeden tepkimeye** (0 / 7) · entalpi ve denge sabiti
- Ölçer: Tepkimeyi ters çevirince ve katsayısını değiştirince ne olduğunu bilmeyi.
- İskelet: [Tepkimeler, oluşum entalpileri ya da bağ enerjileri] / Buna göre [hedef tepkime]nin entalpi değişimi kaç kJ’dir?
- Kurarken: Hedefte iki değişiklik birden olsun: yön ve katsayı. Ters işaretli sonuç ile katsayısı unutulmuş sonuç şıklarda bulunsun.
- Çırak: tablodan yerine koy · Kalfa: bir madde için geriye git · Usta: hedefi 0,5 mol ya da gram için sor

**17. Deney tablosundan bağıntı** (0 / 2) · hız bağıntısı
- Ölçer: Değişkenleri ayırıp etkilerini tek tek bulmayı.
- İskelet: [Üç deney: derişimler ve başlangıç hızları] / Buna göre hız bağıntısı aşağıdakilerden hangisidir?
- Kurarken: İlk iki deneyde yalnız bir derişim değişsin. Denklemin katsayıları bulunan üslerden farklı olsun; katsayıyı üs sananın bağıntısı şıklarda dursun.
- Çırak: her deneyde tek değişken · Kalfa: bir maddenin üssü sıfır · Usta: k’nin değeri ya da birimi de sorulur

**2. şablonda** verinin türüne göre üç yargının görevi:

| Veri | Görevler | Soru |
|---|---|---|
| Deney, düzenek ya da şekil | I. gözlenen sonuç · II. bu sonucun nedeni · III. koşul değişseydi ne olurdu | 11 |
| Formül ya da tanecik modeli | I. adı ya da sınıfı · II. bir sayım (bağ, elektron, nötron) · III. davranışı (tepkime, kaynama noktası, izomer) | 6 |
| Tepkime denklemi | I. türü, işareti ya da yükseltgenen · II. katsayıdan çıkan oran · III. koşul değişince ne olur | 4 |
| Tablo ya da grafik | I. doğrudan okunan değer · II. iki değerin karşılaştırılması · III. eğilimin nedeni ya da devamı | 3 |
| Birkaç sayı | I. tek maddenin hâli ya da büyüklüğü · II. iki maddenin karşılaştırılması · III. başka koşuldaki durum | 2 |

**7. şablonda** düzeneğe göre beş yargının görevi:

| Düzenek | Görevler | Soru |
|---|---|---|
| Pil düzeneği | anot hangisi · elektronun yönü · kütlesi artan elektrot · iyonların göçü · pilin gerilimi | 6 |
| Denklem ve miktarlar | biten madde · oluşan miktar · artan madde · toplam mol · bir etkiyle değişen nicelik | 4 |
| Enerji ya da denge grafiği | hangi eğri neyi gösterir · ileri ve geri aktifleşme enerjisi · ΔH’ın işareti · katalizörün etkisi · dengeye varılan an | 3 |
| Titrasyon | başlangıçtaki pH · eşdeğerlik noktası · o ana dek harcanan hacim · bilinmeyen derişim · çözeltide çok bulunan iyon | 2 |
| Kısa deney anlatımı | ne gözlenir · hangi iyon oluşur · belirtecin rengi · tepkimenin türü · oluşan maddenin adı | 1 |

**14. şablonda** zincirin türleri:

| Tür | Ara sonuçlar | Yeni programda | Soru |
|---|---|---|---|
| Karıştırma, seyreltme | mol → toplam hacim → molarite → iyon sayısı | var | 3 |
| Derişim çevirme | yüzde ve yoğunluk → kütle → mol → molarite | molarite var, yüzde geçmiyor | 2 |
| pH, Ka, denge sabiti | derişim → iyonlaşan miktar → pH ya da sabit | var, basınçla yazılanı yok | 3 |
| Mol ve denklem | kütle → mol → katsayı → kütle | var | 2 |
| Ortalama hız | derişim farkı ÷ süre → öteki maddeye geçiş | var | 1 |
| Molalite, koligatif | mol → molalite → sıcaklık farkı | hesabı yok, yorumu var | 5 |
| Gazlar | mol → oran → basınç, hacim, mol kütlesi | hesabı yok, oranı var | 3 |
| Elektrolizde kütle | akım ve süre → elektron molü → kütle | hesabı yok | 3 |
| Nernst | standart gerilim → derişim oranı → gerilim | yok | 3 |

## Düğümler

Zor soruda öğrencinin takıldığı tek yer. Soruyu zorlaştırmak için metni uzatma, bir düğüm ekle. Sayılar iki bağımsız okumanın aralığıdır.

| Düğüm | Ne demek | Nasıl eklenir | TYT | AYT |
|---|---|---|---|---|
| Katsayı, yön, tanecik sayısı | Denklemin katsayısı, ters çevirme, 1 mol tuzdan çıkan iyon sayısı. | Hedefi 1 mol değil 0,5 mol ya da tersi için sor. | 2–4 | 17–25 |
| Ters ilişki | Biri artarken öteki azalır: uçuculuk–kaynama noktası, hacim–basınç, yarıçap–iyonlaşma enerjisi. | İlişkiyi söyleme; iki maddeyi karşılaştır, sonucu sor. | 6 | 6–11 |
| Oran ve birim | mL–L, g–kg, “100 g su” ile “100 g çözelti” ayrımı, kaç katı. | Sayı yerine harf ver; cevabı oran olarak iste. | 4–5 | 5–13 |
| Karışan kavramlar | İzotop–izoton, nitrat–nitrür, uçucu–yanıcı gibi yan yana duran iki ad. | Doğru tanımı ver, adını sor; komşu ad şıkta olsun. | 3–14 | 7–22 |
| Gizli kimlik | Önce maddenin ne olduğu bulunur, sonra soru başlar. | İpucu sayısını azaltma; ipuçlarını ayrı konulardan seç. | 3–7 | 5 |
| Uzun zincir | Üç ya da daha çok bağlı adım; ara sonuç kâğıda yazılmadan bitmez. | Adım ekle ama sayıları küçült. | 2 | 9–11 |
| Koşul sözü, olumsuz kök | “Aynı sıcaklıkta”, “aynı sıvıysa”, “yalnız”, “yanlıştır”. | Yargıya bir koşul ekle; koşul değişince doğruluk da değişsin. | 4 | 4–9 |
| Ters soru | Sonuç verilir; neden, başlangıç ya da koşul sorulur. | Bilinen soruda verilenle isteneni yer değiştir. | 1–4 | 3–5 |
| Veri okuma | Tablo, grafik ya da şekil doğru okunmadan ilk adım atılmaz. | Eksendeki niceliği değiştir; aynı eğri başka şey anlatsın. | 1–2 | 5–11 |
| İstisna, ezber bilgisi | Kuralın dışında kalan (helyum, krom), yaygın ad, özel tepkime. | Seyrek kullan; bir testte en çok bir. | 6–9 | 3–5 |
| Her yargı ayrı iş | Üç yargı üç ayrı bağıntı ya da üç ayrı konu ister. | Yargıları aynı durumun üç yüzünden seç. | 1–2 | 6–7 |
| Gizli sınır | Doygunluk, sınırlayıcı bileşen, dipte kalan. | Sınırı veriden buldur; “artan” deme. | 4 | 0 |

## Yanlış şık üretme

| Hata | Şık nasıl üretilir | Örnek |
|---|---|---|
| Ters ilişki, ters oran | İlişkiyi ters kur; oranı ters al; işareti değiştir. | Hedef −746 kJ iken şıkta +746 |
| Katsayıyı ya da tanecik sayısını unutma | Denklemin katsayısını, iyon sayısını 1 say. | 0,12 M Ca2+ yanında Br− için de 0,12 |
| Adım atlama | Ara sonucu olduğu gibi şıkka yaz. | 1 mol için bulunan ısı, 2 mol sorulmuşken şıkta |
| Yalnız bir sayıya bakma | Tek veriye göre kurulan sıra ya da sonuç. | Kütleyi hesaba katmadan yalnız sıcaklık artışına göre sıra |
| Sınırı görmeme | Doygunluk ya da sınırlayıcı yokmuş gibi hesapla. | 50 g suya konan 40 g tuzun hepsini çözen: 90 g |
| Bir ipucuna uyma | İpuçlarından yalnız birini sağlayan madde. | “Katı hâlde iletmez” doğru, “sıvı hâlde iletmez” yanlış |
| Yarım bilgi | Öncüllerden birini kaçıran ya da birini fazla alan küme. | NH4NO3 içinde metal yok diye iyonik bağ saymayan |
| Benzer kavram | Adı ya da tanımı komşu olan bilgi. | Nitrür yerine nitrit, nitrat |
| Bir eksik, bir fazla | Sayımı bir kaydır: bağ, elektron, zincir numarası. | Dolu p orbitallerinde son katmanı saymayan: 4 yerine 3 |
| Yaygın yanılgı | Günlük dilden gelen kanı. | “Uzun yanan çok ısı verir” |
| Doğru ama işe yaramayan bilgi | Soruyu çözmeyen doğru cümle. | Yanma süresi: doğru ölçülür ama karşılaştırmada gerekmez |

Sayısal soruda bu yolların sonucu kodla hesaplanır: beşi de birbirinden ayrı çıkmalı, hiçbir yanlış yol doğru cevabı vermemeli.

## Kök ve öncül kalıpları

| Kök | TYT | AYT |
|---|---|---|
| Buna göre … ifadelerinden hangileri doğrudur? | 17 | 26 |
| Buna göre aşağıdaki ifadelerden hangisi doğrudur? · … aşağıdakilerin hangisinde doğru verilmiştir? | 21 | 20 |
| Buna göre … kaçtır? · … kaç moldür, kaç gramdır, kaç kJ’dir? | 2 | 37 |
| … aşağıdakilerden hangisidir? · … hangisi olabilir? | 14 | 21 |
| … işlemlerinden hangileri … artırır? · … hangilerinin bilinmesi gerekir? | 6 | 6 |
| … aşağıdaki ifadelerden hangisi yanlıştır? | 3 | 7 |

Öncüllü 55 soruda en sık şık kümeleri: I · II · I ve III · II ve III · I, II ve III (13); I · II · III · I ve II · II ve III (10); I · III · I ve II · II ve III · I, II ve III (7); I · II · I ve II · I ve III · II ve III (7); I · II · III · I ve III · II ve III (5); II · III · I ve II · I ve III · II ve III (4). “I, II ve III” şıkkı 25 soruda var, yalnız 4’ünde doğru. Tekler önce, ikililer sonra gelir.

**Doğru cevabın yeri** (resmî anahtar): öncüllü soruda doğru öncül sayısı iki (29 soru), bir (22) ya da üç (4); I. öncül 33, II. öncül 29, III. öncül 30 soruda doğru. Yazarken üçünü de dengeli dağıt, “I, II ve III”ü çoğunlukla yanlış şık olarak kullan. Bütün sorularda doğru harf: A 36, B 37, C 39, D 39, E 29.

“Buna göre” sözünden sonra virgül konmaz (2024–2026: 24 sorunun yalnız 2’sinde var). Mol kütlesi parantezli nota yazılır. Olumsuz sözün altı çizilir.

## Konu ve şablon

“Çıkan”: o konudan o şablonla iki sınavda birlikte kaç soru çıktı; ünite yeni programdaki yeridir, bu yüzden T ünitelerinde AYT soruları da vardır. “Öneri” bizimdir, ilk yazılan en uygunu.

| Ünite | Çıkan şablonlar (soru) | Öneri | Not |
|---|---|---|---|
| T1 Kimya Hayattır | 8 (2), 6 (1), 10 (1) | 8, 10, 6, 4, 2 | Dal, işaret ve etiket: ad–anlam eşleştirmesi; bağlamlı soruda 2. |
| T2 Atom ve Yapısı | 6 (4), 2 (2), 3 (2), 13 (2), 1 (1), 4 (1), 12 (1) | 6, 2, 4, 1, 12 | Atom modeli ve tanecik sayısı. Kuantum sayıları yeni programda yok. |
| T3 Periyodik Tablo ve Özellikler | 6 (5), 11 (2) | 6, 11, 12, 2 | Eğilimler sıralamayla, yer bulma beş yargıyla. |
| T4 Kimyasal Bağlar | 10 (3), 4 (1), 6 (1), 8 (1) | 10, 4, 6, 8 | Bağ türü eşleştirmesi, Lewis’ten formüle. |
| T5 Adlandırma | 8 (2), 10 (1) | 8, 10, 4 | Ad ↔ formül iki yönlü sorulsun. |
| T6 Moleküller Arası Etkileşim, Katılar | 12 (2), 1 (1) | 12, 1, 11, 2 | Gizli madde burada en doğal hâlini alır. |
| T7 Sıvılar | 2 (6), 1 (2) | 2, 1, 11, 7 | ÖSYM hep üç yargılı sordu; ters soruya elverişli. |
| T8 Kimyasal Değişimler | 4 (1), 7 (1), 12 (1) | 4, 7, 12, 10 | Fiziksel mi, kimyasal mı: öncülde olay. |
| T9 Mol Kavramı | 11 (2) | 11, 3, 14, 13 | Farklı birimlerle verilen üç kap, mol sırası. |
| T10 Denklem ve Hesap | 7 (1), 11 (1), 14 (1), 15 (1) | 15, 9, 11, 7 | Sınırlayıcı bileşen söylenmeden sorulur. |
| T11 Gazlar | 13 (5), 14 (3), 3 (2), 12 (1) | 2, 11, 7, 3 | Yeni programda gaz hesabı yok; oran ve yorum sor. |
| T12 Çözünme ve Çözünürlük | 4 (1), 10 (1), 15 (1) | 4, 9, 15, 2 | Dipte kalan ve doygunluk: sınırlı hesap. |
| T13 Derişim | 14 (10), 11 (3), 2 (2), 3 (2), 9 (1), 13 (1), 15 (1) | 14, 11, 15, 3, 2 | En çok soru çıkan konu; molarite ve seyreltme. |
| T14 Sürdürülebilir Kimya | – | 2, 4, 10, 7 | Yeni konu, çıkmış sorusu yok; öneri bizimdir. |
| A1 Tepkimelerde Enerji | 16 (6), 2 (1), 4 (1) | 16, 2, 7, 3, 5 | 2019’dan beri her yıl bir soru; yön ve katsayı. |
| A2 Tepkimelerde Hız | 2 (3), 7 (2), 17 (2), 13 (1), 14 (1) | 17, 2, 7, 13 | Tablo, grafik ve ortalama hız. |
| A3 Kimyasal Denge | 7 (3), 4 (1), 9 (1), 14 (1), 16 (1) | 7, 4, 2, 14, 9 | Dengeye üç işlem: hangisi etkiler? |
| A4 Asitler ve Bazlar | 7 (3), 5 (2), 14 (2), 2 (1), 6 (1), 13 (1) | 7, 14, 5, 6, 2 | Titrasyon eğrisi beş yargıyla; hangi bilgi gerekir. |
| A5 Çözünürlük Dengesi | 2 (1), 4 (1), 11 (1) | 2, 4, 11, 14 | Ortak iyonla sıralama. |
| A6 Redoks ve Galvanik Hücre | 7 (6), 2 (3), 14 (3), 12 (2), 3 (1), 5 (1), 9 (1), 10 (1), 11 (1) | 7, 2, 12, 11, 4 | Pil şekli + tek ipucu + beş yargı. Nernst hesabı yeni programda yok. |
| A7 Elektroliz ve Korozyon | 14 (3), 2 (2), 3 (1) | 2, 7, 4, 5 | Yeni programda akım–kütle hesabı yok; yorum sor. |
| A8 Organik Kimyaya Giriş | 6 (3), 1 (2), 10 (2), 9 (1), 13 (1), 14 (1) | 6, 10, 2, 9 | Bağ ve hibritleşme sayımı. |
| A9 Hidrokarbonlar | 2 (3), 8 (3), 4 (2), 6 (2) | 8, 2, 6, 4, 12 | Ad ↔ yapı, izomerlik. |
| A10 Fonksiyonel Gruplar | 2 (2), 1 (1), 8 (1), 9 (1), 10 (1) | 2, 8, 9, 10, 12 | Grup tanıma, aynı formüllü iki madde. |
| A11 Sürdürülebilir Kimya | – | 2, 4, 10, 7 | Yeni konu, çıkmış sorusu yok; öneri bizimdir. |

## Test reçetesi

| Test | TYT öncüllü | beş yargı | seçme* | sayı | AYT öncüllü | beş yargı | seçme* | sayı |
|---|---|---|---|---|---|---|---|---|
| 8 soru | 3 | 2 | 3 | 0 | 2 | 2 | 1 | 3 |
| 10 soru | 4 | 2 | 4 | 0 | 3 | 2 | 1 | 4 |
| 12 soru | 5 | 2 | 5 | 0 | 3 | 2 | 2 | 5 |

\* Seçme, eşleştirme ve sıralama birlikte. Olumsuz kök testte en çok bir.

Sınavın bütün oranları:

| Şık biçimi | TYT (63) | AYT (117) |
|---|---|---|
| Öncüllü (I, II, III) | 23 (%37) | 32 (%27) |
| Sayı ya da bağıntı | 2 (%3) | 46 (%39) |
| Beş yargıdan biri | 12 (%19) | 22 (%19) |
| Eşleştirme | 11 (%17) | 5 (%4) |
| Sıralama | 8 (%13) | 2 (%2) |
| Seçme (ad, formül, madde) | 7 (%11) | 10 (%9) |

Deneme sırası: TYT atom → bağ ve etkileşim → sıvılar → mol, denklem → çözelti → asit–baz ya da metal; AYT atom → gazlar → çözelti → entalpi → hız → denge, asit–baz → pil, elektroliz → organik.

İlk iki ünitemizin ölçüsü: TYT 1’de kısa seçme sorusu %43, AYT 1’de sayı sorusu %54. Yeni düzene çevrilirken beş yargı, öncülde olay ve eşleştirme artacak.

## Programdan çıkan hesaplar

AYT’de şıkları sayı olan 46 sorunun 20’si, yeni programda hesabı yapılmayan konulardandı: gaz denklemi, molalite, Nernst, elektrolizde kütle, basınçla denge sabiti. Bunların iskeleti alınır, hesabı alınmaz. ÖSYM’nin 2028 listesi açıklanınca reçetenin AYT sayı sütunu yeniden hesaplanır [ÇIKARIM].
