# kitap.md söz dizimi

`kitap.md` iki parçadır: `---` satırları arasında **künye** (YAML), ardından **metin**. Örnek dosya (`kitap.py yeni`) her öğeyi kullanır; şüphede ona bak.

## İçindekiler

1. Künye alanları
2. Kısımlar ve başlıklar
3. Paragraf, Arapça satır, ayraç, sayfa sonu
4. Kutular (âyet, hadis, söz, kavram, dua, şiir, alıntı, not, uyarı, ortala, arapça, iki dilli metin, izah, harita)
5. Dipnotlar
6. Satır içi biçimler
7. Liste, tablo, resim, alıntı
8. Sık yapılan hatalar

## 1. Künye alanları

Boş bırakılan alan basılmaz. Metin içeren değerleri tırnak içine al.

| Alan | Anlamı |
|---|---|
| `baslik`, `alt_baslik` | Kitap adı ve alt başlık (iç kapak, üst başlık, dış kapak) |
| `yazar`, `hazirlayan`, `cevirmen`, `editor`, `tashih`, `kapak_tasarim`, `sayfa_duzeni` | Künye sayfası katkı satırları |
| `yayinevi`, `dizi`, `yayin_no`, `sertifika`, `matbaa`, `matbaa_sertifika`, `isbn`, `baski`, `sehir`, `yil`, `adres`, `iletisim` | Künye sayfası; `isbn` geçerliyse dış kapağa barkod çizilir |
| `barkod_yeri` | ISBN boşken arka kapağa barkod için kesikli yer kutusu konsun mu (evet). Satılmayacak kitapta `hayır`: kutu hiç basılmaz |
| `telif` | Telif metni; boşsa yayınevi/yazar adıyla standart metin yazılır |
| `kunye_ek` | Künyeye eklenecek satır(lar): `- "Bandrol uygulamasına …"` |
| `ithaf` | İthaf sayfası (sağ sayfa, italik, sağa yaslı) |
| `besmele_sayfasi`, `icindekiler` | evet / hayır (açılış sayfası varken besmele sayfası basılmaz) |
| `acilis_sayfasi`, `acilis_yeri`, `acilis_dosyasi` | Açılış sayfası (besmele, niyet hadisi, dualar): evet/hayır; `ilk` (iç kapaktan önce) ya da `kunye_sonrasi`; kitaba özel dosya |
| `boyut` | Kitap boyu: `cep`, `roman`, `a5`, `orta`, `buyuk` … ya da `14x20` (bkz. baski-rehberi.md) |
| `cilt` | `amerikan`, `iplik`, `sert`, `tel`, `spiral` |
| `kenar` | Elle kenar boşluğu, mm: `"18 20 19 14"` (üst alt iç dış). Boşsa boy ve cilde göre hesaplanır |
| `punto`, `satir_araligi` | Metin puntosu (boşsa boydan) ve satır aralığı (1.42) |
| `yazi_tipi`, `word_yazi_tipi` | Metin yazı tipi (Gentium Book Plus; yoksa Gentium Plus / Libertine / Noto Serif) |
| `arapca_yazi_tipi` | Arapça metnin yazı tipi: `Amiri` (varsayılan) ya da `Scheherazade New` (daha açık ve yuvarlak nesih; ikisi de skill'le gelir). Bilgisayarda kurulu başka bir yazı tipinin adı da yazılabilir. Âyetler Mushaf hattıyla, süs ve âyet ayraçları Amiri ile kalır. Scheherazade New biraz daha büyük ve açık aralıklı dizilir, bu yüzden sayfa sayısı değişebilir |
| `renk`, `vurgu_rengi` | `siyah` (tek renk iç baskı, varsayılan) ya da `renkli` + başlık/çerçeve rengi |
| `tasma`, `kesim_isareti` | Kesim payı mm (3) ve kesim işaretleri |
| `forma` | 0 = cilt türüne göre; 16 / 32 yazılırsa sayfa sayısı o katına tamamlanır |
| `bolum_sag_sayfa` | Bölümler sağ (tek) sayfadan başlasın (evet) |
| `dipnot_numara` | `bolum` (her bölümde 1'den), `surekli` (bütün kitapta tek dizi), `sayfa` (her sayfada 1'den; EPUB ve TXT'de sayfa olmadığı için her bölümde 1'den) |
| `dipnot_ayni_sayfada` | `evet` → sayfa altına sığmayan not sonraki sayfaya kaymaz, işaretinin bulunduğu satır da notla birlikte sonraki sayfaya iner (PDF). Tek başına sayfanın %60'ından uzun olan not yine kayar. Seyrek dipnotlu kitapta fark etmez; sık dipnotlu kitapta sayfa altı boşluğu biraz artar, kitap yüzde bir kadar uzayabilir (uzun notu çok olan küçük boy kitap daha fazla). Yazılmazsa yalnız `dipnot_numara: sayfa` olan kitapta açıktır: orada kayan not, kaydığı sayfadaki aynı numaralı notla karışırdı |
| `kaynak_yeri` | Kutu kaynakları `dipnot`'a mı (varsayılan) yoksa kutunun altına mı (`kutu`) |
| `meal` | Meali yazılmayan âyete otomatik meal: `diyanet`, `elmalili`, `vakfi` (Diyanet Vakfı), `ates` (Süleyman Ateş), `yildirim` (Suat Yıldırım), `golpinarli`, `bulac`, `ozturk`, `yuksel`, `yok`. Adla da yazılabilir: `"Süleyman Ateş"` |
| `okunus` | `evet` → her âyet kutusuna Arapçanın altına Türkçe okunuş (çeviriyazı, Muhammet Abay) eklenir; künyeye kaynağı yazılır |
| `ayet_karekod` | `evet` → her âyet kutusunun altına tilâvet kare kodu (quran.com, o âyetler); EPUB'da bağlantı, TXT'de adres |
| `lugatce`, `lugatce_baslik` | `{lugat:…}` işaretlerinden kitap sonuna Lügatçe (evet; başlık "Lügatçe") |
| `sozluk` | Ağır metin tercümesinde `tahlil` komutunun yükleyeceği terim sözlükleri: `[kelam, fikih, usul, mantik, belagat]` içinden seçilir (`kaliplar` her zaman yüklenir). Boşsa hepsi. Kitap klasöründeki `sozluk.yaml` ortak sözlüğün önüne geçer; biçimi `references/agir-metin.md`'de |
| `uzman_onayi` | `gerekli` yazılırsa ana metin uzman onayı bekler: iki dilli kutusu olan bölümde her iki dilli kutu ve her izah, öbür bölümlerde `#` bölümün tamamı (izahı da içinde), bölüm yoksa bütün metin. Onaysız kısım varken bütün çıktılara TASLAK işareti basılır (`kitap.py onay`; ayrıntı `references/agir-metin.md` § Kontrol noktaları). Uzman yoksa `yok` yazılır: TASLAK işareti basılmaz, künyede uzmanın gözden geçirmediğini söyleyen cümle yoksa standart beyan otomatik eklenir |
| `muellif_kisa` | İzahta müellifi anan kısa ad (ör. `Gazâlî`); boşsa yazarın son kelimesi. `tahlil`'in müellife nispet taraması kullanır |
| `yazim` | Sûre adları: `diyanet` (Âl-i İmrân 3/7) ya da `sade` (Al-i Imran 3/7) |
| `saygi_bicimi` | `{sav}` vb.: `kisaltma` (s.a.v.), `acik` (sallallâhu aleyhi ve sellem), `arapca` (ﷺ) |
| `dizin` | `hayır` yazılırsa `{{…}}` işaretleri olsa da dizin basılmaz |
| `ust_baslik` | Sayfa üstündeki kitap/bölüm adı (evet) |
| Kapak: `arka_kapak`, `kapak_rengi`, `kapak_yazi_rengi`, `kapak_resmi`, `sirt_yonu` (`yukaridan`/`asagidan`) | Dış kapak tasarımı |
| Desen: `kapak_desen` (`yildiz` hâtem · `sekizgen` · `gecme` daire geçme · `yok`), `kapak_desen_alani` (`kenar`: yalnız çerçeve dışı bant · `tam`), `kapak_desen_boyu` (karo, mm: 16), `kapak_desen_koyuluk` (0.16) | Kapak zeminine geometrik İslâmî desen (kapak rengiyle, yazı rengi çizgilerle); EPUB kapağına da yansır |
| Kâğıt: `kagit_gramaj`, `kagit_hacim`, `sirt_ek` | Sırt hesabı |
| Kitapçık: `kitapcik_kagit` (`a4` · `letter` · `a3`), `kitapcik_deste` (0 = tek deste; ör. 8 → her 8 yaprakta bir ayrı katlanan deste) | `yap … --kitapcik` ile evde basılacak kitapçık. Sayfalar kâğıdın yarısına ölçeklenir; kesim payı ve işaretleri bu dosyada olmaz |
| Sert kapak: `mukavva`, `katlama_payi`, `oluk`, `somiz`, `somiz_kulak`, `somiz_on_kulak`, `somiz_arka_kulak` | Mukavva kaplama ve şömiz |

## 2. Kısımlar ve başlıklar

```
== ÖN KISIM ==        Önsöz, takdim, kısaltmalar (Romen sayfa numarası)
== ANA METİN ==       Bölümler (sayfa 1'den başlar)
== SON KISIM ==       Sonuç, kaynakça, ekler
```

Kısım işareti yoksa her şey ana metindir.

```
# Önsöz                                  bölüm (yeni sağ sayfa, içindekilerde)
# BİRİNCİ BÖLÜM | Niyetin Anlamı         etiketli bölüm: etiket üstte küçük harflerle
## Hadislerde Niyet                      alt başlık (içindekilerde)
### Fıkıhçılara göre                     ara başlık (içindekilerde yok)
## Kısaltmalar {-}                       {-} ile biten başlık içindekilere girmez
```

Etiket düz yazıdır: dipnotu ve satır içi işaretleri `|` işaretinden sonraki başlığa yaz, etikete yazılırsa denetim kesin hata verir. `{{…|…}}` ve `{lugat:…|…}` gibi bir işaretin içindeki `|` başlığı bölmez; yazının kendisinde `|` gerekiyorsa `\|` yaz. Kutu başlığında ve tabloda da böyledir.

## 3. Paragraf, Arapça satır, ayraç, sayfa sonu

- Paragraflar boş satırla ayrılır; paragraf içindeki satır sonları birleştirilir.
- Harflerinin çoğu Arapça olan satır kendiliğinden ortalı, sağdan sola Arapça paragraf olur.
- `* * *` ayraç; `[sayfa]` sayfa sonu; `[bos-sayfa]` boş sayfa; `[besmele]` ortada besmele.
- `<!-- … -->` açıklama: basılmaz.

## 4. Kutular

Kutu `::: tür argümanlar` ile açılır, tek başına `:::` satırıyla kapanır. Argümanlar `|` ile ayrılır. Kutunun içinde Arapça satırlar ve Türkçe satırlar kendiliğinden ayrılır; boş satır yeni paragraf başlatır.

**Âyet** (Arapça ve meal otomatik):
```
::: ayet 98:5
:::

::: ayet 2:255-257 | Elmalılı meali
"Allah, O'ndan başka ilâh yoktur…"      ← kitabın kendi meali; yazılırsa otomatik meal eklenmez
:::

::: ayet 67:2@5-8                        ← yalnız 5-8. kelimeler
:::
```
Kutuya `| okunuş` yazılırsa (ör. `::: ayet 1:1-7 | diyanet | okunuş`) yalnız o kutuya Türkçe okunuş gelir; künyede `okunus: evet` ise bütün âyet kutularına gelir. Okunuş yalnız tam âyete eklenir (`@` kelime aralığına eklenmez).

Kutuya yalnız meal adı (`| elmalili`, `| diyanet`, `| Süleyman Ateş`) yazılırsa o kutuya künyedekinden farklı olarak bu meal otomatik gelir. Bazı meallerde (Diyanet) birkaç âyet tek cümlede çevrilmiştir; seçilen aralık bu cümlenin ortasında bitiyorsa denetim uyarır: meali elle yaz ya da âyet âyet çeviren meali seç.

Arapçayı kutuya yazma; yazarsan Mushaf metniyle karşılaştırılır. Kaynak (Beyyine 98/5) dipnota ya da kutu altına kendiliğinden düşer. Tek âyette âyet numarası halkası gösterilmez.

**Hadis** (kaynak zorunlu):
```
::: hadis Buhârî, "Bed'ü'l-vahy", 1
إِنَّمَا الْأَعْمَالُ بِالنِّيَّاتِ …
"Ameller ancak niyetlere göredir…"
:::
```

**Söz** (söyleyen | kaynak):
```
::: soz Abdullah b. Mübârek | İbn Receb, Câmiu'l-ulûm ve'l-hikem, I, 71
رُبَّ عَمَلٍ صَغِيرٍ …
"Nice küçük amel vardır ki…"
:::
```

**Dua** (başlık | kaynak), `Okunuşu:` ve `Anlamı:` satırları etiketlenir:
```
::: dua Hidâyet ve Takvâ Duası | Müslim, "Zikir", 72
اللَّهُمَّ إِنِّي أَسْأَلُكَ الْهُدَى …
Okunuşu: Allâhümme innî es'elüke'l-hüdâ …
Anlamı: Allahım! Senden hidâyet …
:::
```

**Şiir** (şair ya da kaynak); `||` beytin iki mısraını yan yana dizer; boş satır kıta arası:
```
::: siir Yunus Emre
Gelin tanış olalım || İşi kolay kılalım
Sevelim sevilelim || Dünya kimseye kalmaz
:::
```

**Paralel** (iki dilli: Türkçe başlık | Arapça başlık | kaynak). Önce Arapça, `---` satırı, sonra Türkçe:
```
::: paralel 3. Hadis | الحديث الثالث | Nevevî, *el-Erbaûn*, nr. 3 (Şâmile neşri, s. 52)
«عن أبي عبد الرحمن عبد الله بن عمر …» .

رواه البخاري ومسلم.
---
Ebû Abdirrahmân Abdullah b. Ömer {rama} şöyle dedi: …

Buhârî ve Müslim rivayet etmiştir.
:::
```
PDF'te Türkçe sol (çift) sayfaya, Arapça karşısındaki sağ (tek) sayfaya dizilir; art arda gelen kısa kutular aynı açılımı paylaşır. Bir yüz sayfaya sığmazsa ve iki dilde paragraf sayısı eşitse kutu paragraf çiftlerinden bölünür; eşit değilse `not:` satırı uyarır. `---` yoksa Arapça ve Türkçe paragraflar harflerine göre ayrılır. Eşanlamlar: `iki_dilli`, `tercume`, `metin_tercume`. Kaynak dipnota düşer ve `kaynaklar` raporuna girer. Word'de iki sütunlu tablo (Türkçe solda), EPUB ve TXT'de önce Arapça sonra Türkçe.

**İzah** (başlık). Bir kutu değil, **bölge** işaretidir. Açılış `::: izah Başlık`, kapanış tek başına `:::` satırıdır. Aradaki her şey olağan biçimde dizilir: `###` alt başlık, paragraf, liste, tablo, resim ve iç kutular (`::: not …` gibi):
```
::: izah Usûl-i Fıkhın Tarifi
### Ne yapıyor?
Gazâlî önce ilmin adını tarif eder, sonra …

### Kilit kavramlar
- **{lugat:Hitâb|Şâri'in mükellefe yönelttiği söz}:** Şâri'in …

![Dört kutup](sema/dort_kutup.png){100}

::: not Sıradaki kısım
Gazâlî bu ilmin öteki ilimler arasındaki yerini anlatacak.
:::
:::
```
Tek sütunda, sol kenarı çizgili ve küçük puntoyla dizilir. Başında "İZAH" etiketi bulunur. Eser metninden böylece ayrılır. Eşanlamları `serh` ve `aciklama`. Word'de çizgili başlık satırıyla, TXT'de `~` çizgileriyle gösterilir. Sesli kitapta "Açıklama: …" ve "Açıklamanın sonu" diye anons edilir.

İzahtaki kaynak atıfları `(*Eser*, cilt, sayfa)` ya da `(Yazar, *Eser*, cilt, sayfa)` biçiminde yazılır. Kitap klasöründe `kaynak-defteri.yaml` varsa her atıf orada kayıtlı olmalıdır (bk. `references/agir-metin.md` § Kontrol noktaları). Birçok eserden derlenen kitapta izahın kaynağı dipnotla verilir ve `denetim/kaynak-defteri.yaml`'a yazılır, şablonu da başkadır (`references/derleme-kitap.md` § 3).

Şu durumlar kesin hatadır: kapanmamış izah, iç içe izah ve izahın içinde `::: paralel`. İzah açıkken bir `#` bölüm başlığı gelirse izah orada kapatılır ve hata verilir. İzahın hemen ardından paralel gelirse paralel yine sol sayfadan başlar. İzah tek sayıda sayfa tutarsa araya boş bir sayfa girer. `yap` bunu satır numarası ve sayfasıyla `not:` olarak bildirir. İzahı bir sayfa kısaltmak ya da uzatmak boşluğu kapatır.

**Harita** (açıklama | boy): akıl haritası. Kutunun içindeki listeden çizilir, resim dosyası istemez:
```
::: harita Konunun haritası | sayfa
Abdestte Niyet Şart mı?                      ← merkez; yazılmazsa bölümün başlığı
1. Deliller                                  ← dal; numara istenmezse '- Deliller'
   - Âyet: yıkamayı emreder, niyeti anmaz    ← madde (girintili)
2. Görüşler
   - Hanefîler: niyet sünnettir
:::
```
Merkezin altında iki düzey olur: dal ve madde. Harita yazı alanına kendiliğinden sığar, kitabın yazı tipiyle ve en çok metnin puntosuyla basılır. Boyu üç türlü verilir:

- **Yazılmazsa** harita gerektiği kadar yer tutar. Sayfanın kalanına sığmazsa sonraki sayfaya geçer; `yap` bunu ve oraya sığacağı boyu `not:` olarak bildirir.
- **`120mm`** yazılırsa o boya göre çizilir: yer çoksa aralar açılır (en çok üç katına), yer azsa yazı küçülür.
- **`sayfa`** yazılırsa harita sayfada tek başına durur.

Yazı metnin puntosunun %86'sından küçük kalırsa `yap` bunu da bildirir: maddeler kısaltılır ya da harita ikiye bölünür.

Dipnot, `{lugat:…}`, `{{…}}` ve `{ayet:…}` haritaya yazılmaz, metindeki karşılığında durur. İzahın içinde ve açılış sayfasında harita olmaz. Dalların en az yarısı bölümün `##` başlıklarıyla aynı adı taşıyorsa `denetle` adı değişen, atlanan ve sırası kayan dalı bildirir. Word'e aynı çizim resim olarak girer (alt metninde listesiyle); EPUB ve web'de kutulu, TXT'de girintili liste olur. Sesli kitap haritayı okumaz.

**Kavram** (terim), **not**, **uyari** (başlık isteğe bağlı) zeminli kutu; **alinti** (kaynak) girintili; **ortala** ortalı metin; **arapca** yalnız Arapça blok.

## 5. Dipnotlar

```
… rivayet edilmiştir.[^omer] …

[^omer]: İbn Receb, İmam Ahmed'den nakleder: …
    Devam satırı (4 boşluk girinti).

    إِنَّ الْعَمَلَ إِذَا كَانَ خَالِصًا …      ← Arapça dipnot paragrafı (sağdan sola)
    "Amel hâlis olur da…" Bk. İbn Receb, *Câmiu'l-ulûm*, I, 72.
```

- Kimlik (`omer`) serbesttir; numarayı betik verir.
- Tanım belgede herhangi bir yerde olabilir; bir dipnot bir kez çağrılır (aynı kaynağa ikinci kez atıf için yeni dipnot aç: `[^omer2]: İbn Receb, *Câmiu'l-ulûm*, I, 73.`).
- Kutu kaynakları (`kaynak_yeri: dipnot`) kendiliğinden dipnot olur; ayrıca yazma.

## 6. Satır içi biçimler

| Yazılış | Sonuç |
|---|---|
| `**kalın**`, `*italik*` | kalın, italik |
| `{ayet:2:255}` | Âyetin tamamı, satır içinde ﴿ … ﴾, Mushaf hattıyla |
| `{ayet:67:2@5-8}` | Âyetin 5-8. kelimeleri |
| `{ayet:2:255\|اللَّهُ لَآ إِلَٰهَ إِلَّا هُوَ}` | Elle verilen parça (Mushaf metninde var mı diye denetlenir) |
| `{ar:بسم الله}` | Satır içi Arapça (Amiri). Düz yazılan Arapça da kendiliğinden tanınır; ibare, içindeki parantez, köşeli ayraç ve üç noktayla tek parça dizilir |
| `{kuran:…}` | Atıfsız Kur'ân ibaresi (denetlenmez; mümkünse `{ayet:…}` kullan) |
| `{{İhlâs}}`, `{{ihlâsı\|İhlâs}}` | Dizine girer (görünen \| dizin anahtarı) |
| `{sav}` `{as}` `{ra}` `{rha}` `{ram}` `{rama}` `{rh}` `{cc}` | (s.a.v.) (a.s.) (r.a.) (r.anhâ) (r.anhüm) (r.anhümâ) (rh.a.) (c.c.) — biçimi künyeden |
| `{lugat:ubûdiyet\|kulluk, Allah'a kul olma}` | Metinde yalnız "ubûdiyet" görünür; kelime ve anlamı kitap sonundaki **Lügatçe**'ye alfabetik girer. Aynı kelime sonra `{lugat:ubûdiyet}` diye anlamsız da işaretlenebilir. Madde başı büyük harfle basılır; "el-Fusûl" gibi harf-i tarifli ad olduğu gibi kalır |
| `{tereddut:not}` | Tercümanın şüphe notu: baskıda, e-kitapta ve seste **görünmez**; `tahlil` raporunda satır numarasıyla listelenir ve `denetle` sayısını söyler. Emin olunmayan her okumaya konur; uzman bakmadan kitap yayımlanmaz |
| `\*`, `\{`, `\[`, `\|` | İşaretin kendisi |

Düz tırnak ve kesme işareti (`"…"`, `Allah'ın`) kendiliğinden tipografik olur (“…”, Allah’ın); `...` → …, sayılar arası `-` → –.

## 7. Liste, tablo, resim, alıntı

```
- madde                         1. sıralı madde
  devam satırı (2 boşluk)        2. …

| İş | Niyetsiz | Niyetle |      ilk satır başlık; ikinci satır --- ayırıcı
|---|---|---|
| Yemek | Âdet | İbâdete güç |
| Uyku | Dinlenme | {lugat:ubûdiyet\|kulluk, Allah'a kul olma} |      hücrenin içindeki | işareti \| yazılır

![Süleymaniye Camii, avlu](resim/avlu.jpg){70%}      genişlik sayfa eninin yüzdesi

> Uzun alıntı satırları
> (alinti kutusuyla aynı)
```

SON KISIM'daki madde işaretsiz liste kaynakça biçiminde (asılı girinti) dizilir.

**Tablo sayfa sonuna gelirse.** Beş satıra kadar olan tablo bölünmez, bütünüyle sonraki sayfaya geçer. Daha uzun tablo bölünebilir: Başlık satırı yeni sayfada yinelenir, hiçbir sayfada tek satır kalmaz. Kısa tutulabilen tabloyu beş satırda tutmak en temiz sonucu verir.

**İç içe liste yazma.** Numaralı maddenin altında ikinci bir sıralama gerekiyorsa cümle içinde (a), (b), (c) diye ver; alt satıra girintili liste açma.

**Kare kod** (tek başına satır): `[karekod https://quran.com/36 | Yâsîn sûresini dinleyin]` → ortalı kare kod ve altında açıklama. Ses kaydı, web sayfası, video için. EPUB'da tıklanabilir bağlantı, TXT'de adres olarak çıkar.

## 8. Sık yapılan hatalar

- Kutuyu kapatan `:::` unutulursa sonraki her şey kutuya girer; denetim satır numarasını verir.
- Hadis kutusunda kaynak yok → kesin hata.
- Dipnot çağrısı var tanımı yok (ya da tersi) → hata / uyarı.
- `{ayet:2:286}` yerine `(Bakara 2/286)` yazmak: bu yalnız atıftır, Arapça basılmaz; istenen buysa doğru.
- Arapça ile Türkçeyi aynı satırda karıştırmak: satır içinde gerekiyorsa `{ar:…}` kullan.
