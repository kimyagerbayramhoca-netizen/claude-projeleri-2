# Soru bankası hattı (TYT ve AYT)

Sayfaları, süreleri ve test sayılarını plan verir; sen yalnız soruları yazarsın. Soruların boyunu betik tarayıcıda ölçer, sütunlara dağıtır, çözümleri kitabın sonunda toplar, her hesabı yeniden yapar. Sorunun **kendi** kuralları (seviye, çeldirici, bağlam, hesap sınırı, kısa yazım) `soru-yazimi.md` içindedir: yazmaya başlamadan önce ikisini de oku.

İçindekiler: [Kitabın düzeni](#kitabın-düzeni) · [Adımlar](#adımlar) · [Soru dosyası](#soru-dosyası) · [Bağlam, sarmal, deneme](#bağlam-sarmal-deneme) · [Sayfaya yerleşme](#sayfaya-yerleşme) · [İletiler](#iletiler) · [Kitabın sonu](#kitabın-sonu) · [Plan değişirse](#plan-değişirse)

## Kitabın düzeni

| Bölüm | Klasör (`kitap/` altında) | İçinde |
|---|---|---|
| Ünite | `tyt-soru/09-mol-kavrami` | Açılış 2 sayfa (akıl haritası · test planı ve net defteri) → durak testleri → bağlam testi → sarmal test. Her test karşılıklı iki sayfadır |
| Denemeler | `tyt-soru/90-denemeler` | TYT 10 deneme (7 soru, 1 sayfa) · AYT 8 deneme (13 soru, 2 sayfa) |
| Kitabın sonu | `tyt-soru/99-cozumler` | Cevap anahtarı 2 sayfa, sonra çözümler |

AYT'nin klasörü `ayt-soru/`, düzeni aynıdır.

- **Numara ortaktır:** konu anlatımının 9.4 durağı, soru bankasının Test 9.4'üdür. Çok çıkan durakta test 6.5A, 6.5B, 6.5C diye sürer.
- **Test sayfası sınav gibi sadedir:** beyaz zemin, siyah yazı, kitabın tek rengi (TYT kehribar, AYT kobalt). Karakterler yalnız ünite açılışındadır.
- **Altı öge kendiliğinden gelir:** numara · süre · seviye noktaları · üç tekrar kutusu (1 gün, 1 hafta, 1 ay) · "Yanlışın varsa aç: konu anlatımı kitabı s. 150" · net kutuları.

## Adımlar

```bash
S=/tam/yol/.claude/skills/tyt-ayt-kimya-kitabi     # bu skill; her yeni kabukta yeniden yaz
K=/tam/yol/kimya                                   # kitabın açılacağı klasör; bu deponun dışında
bash $S/scripts/kitap_dali.sh $K                   # 1. ortak kod iner, ekler kopyalanır
python3 $S/scripts/sb_kur.py $K TYT 9              # 2. ünite açılır, sorular ÖRNEK gelir
U=$K/kitap/tyt-soru/09-mol-kavrami
python3 $S/scripts/plan.py TYT 9.4                 # 3. durak kartı
#                                                    4. $U/uretec/testler/9-4.json dosyasını yaz
bash $S/scripts/nushalar.sh $U                     # 5. kur ve denetle (birkaç saniye)
node $S/scripts/danisman_paketi.js <paket klasörü> $U:140,141          # 6. cevapsız metin ve sayfalar
bash $S/scripts/nushalar.sh $U <hedef klasör>      # 7. teslimden önce: dört nüsha
```

**3. Durak kartını oku.** Kart programın neyi işlediğini, hangi hesabı istemediğini, bu durağa düşen çıkmış soruları ve testin karışımını yazar. Çıkmış sorunun kendisini de aç (adresler `cikmis-sorular.md`): yazacağın soru ona benzemesin. Konu anlatımının o durağı yazıldıysa onu da oku; soru orada öğretileni sorar.

**4. Önce on iki satırlık plan yap, sonra yaz.** Her soru için: seviye · öğrenme çıktısı · şablon numarası ve düğüm (`osym-sablonlari.md`) · düz mü öncüllü mü · işlemli mi · hangi yanılgıyı yakalıyor · doğru harf. Karışım, harf dengesi ve konu çeşitliliği burada kurulur; sonradan düzeltmek soruyu yeniden yazmaktır. ÖRNEK sorular gerçek yapıdadır: birini kopyalayıp doldurmak en kısa yoldur. Test bitince dosyadaki `"taslak": true` satırını sil.

**5. Denetle.** Çıktının `testler` satırı her testin durumunu yazar: `Test 9.3 ÖRNEK · Test 9.4 temiz · Bağlam 9 2 HATA`. Yazdığın test "temiz" ise o iş tamamdır; yazmadıkların için `sorular hâlâ ÖRNEK` satırı ve "düzeltilecek kusur var" sonucu beklenir. Bütün satırlar `günlükler:` diye verilen klasördeki `dogrula.log` içindedir. `ELLE` satırları hesaplanamayan sözlü bilgilerdir. Şablonların dağılımını `python3 $S/scripts/sablon_say.py $U` ayrıca yazar: hangi soru türü sınavdakinden az ya da çok (klasör yerine `$K/kitap` verilirse bütün kitap).

**6. Bağımsız çözüm.** Paketi cevabı görmeyen bir danışman ajana (`opus-danisman`) ver: `1-sorular.txt` ile `sayfa/` baştan, `2-dayanaklar.txt` ancak cevaplarını yazdıktan sonra açılır. Ünite klasörünü açmamasını söyle. Yalnız metin istersen: `python3 $K/kitap/yerel-ortak/soru_bankasi.py $U 9.4`. Ne isteneceği `soru-yazimi.md` "Doğrulama" bölümünde yazar. Cevabı seninkinden farklı çıkan soruda önce soruyu sorgula, ajanı değil.

**7. Göz.** Resimler `$U/onizleme/sNN.png`. NN = kitaptaki sayfa − ünitenin ilk sayfası + 1: TYT 9 kitapta 132'de başlar, Test 9.4 140. sayfadadır, resmi `s09.png` (140 − 132 + 1). Sayfaları 900 piksele küçültüp bir yardımcı ajana baktır (en çok 15 satır rapor). Betik yazının taştığını görür, sayfanın çirkin durduğunu görmez.

Sıra: durak testleri → bağlam testi → sarmal → harita → açılış sayfasına bakış. Açılıştaki **hatırlatma haritası** ünitenin akıl haritasıdır ve dolu basılır; `akil_haritasi.py` ayrıca çalıştırılmaz. Konu anlatımının `uretec/harita.json` dosyası varsa ünite açılırken kendiliğinden kopyalanır; o dosya sonradan değişirse yeniden kopyala (betik farkı `bak` satırında söyler). Yoksa dosya ÖRNEK gelir: üstüne yaz (5–7 dal, kurallar `gorsel-ve-akil-haritasi.md`), sonra konu anlatımı da onu kullansın.

## Soru dosyası

`uretec/testler/9-4.json` (test 6.5A için `6-5a.json`). İki örnek; ikisi de denetimden geçer:

```json
{"sorular": [
 {"basamak": "cirak", "konu": "10.1.5", "sablon": 13, "islem": true,
  "soru": "Bir bardaktaki suyun kütlesi 36 g’dır. Buna göre bardakta kaç mol su vardır?", "sabit": "H = 1, O = 16 g/mol",
  "siklar": {
   "A": {"metin": "0,5", "hesap": "mk('H2O') / 36", "neden": "Ters böldün: 18 ÷ 36 = 0,5."},
   "B": {"metin": "2", "hesap": "36 / mk('H2O')", "dogru": true},
   "C": {"metin": "3", "hesap": "atom('H2O')", "neden": "Bir moleküldeki atom sayısını yazdın."},
   "D": {"metin": "18", "hesap": "mk('H2O')", "neden": "Suyun mol kütlesini yazdın."},
   "E": {"metin": "36", "hesap": "36", "neden": "Kütleyi mol sayısı sandın."}},
  "celdirici": "A", "cozum": "Suyun mol kütlesi 2 · 1 + 16 = 18 g/mol. 36 ÷ 18 = 2 mol."},

 {"basamak": "kalfa", "konu": "10.1.5", "sablon": 3, "soru": "1 mol {CO2} ile ilgili,",
  "yargilar": [
   {"metin": "3 mol atom içerir.", "dogru": true, "hesap": "atom('CO2') == 3"},
   {"metin": "Kütlesi 28 g’dır.", "dogru": false, "hesap": "mk('CO2') == 28"},
   {"metin": "2 mol oksijen atomu içerir.", "dogru": true, "hesap": "formul('CO2')['O'] == 2"}],
  "sabit": "C = 12, O = 16 g/mol",
  "siklar": {
   "A": {"kume": ["I"], "neden": "III doğru: formüldeki 2, oksijen atomlarının sayısıdır."},
   "B": {"kume": ["III"], "neden": "I doğru: 1 karbon ve 2 oksijen, 3 mol atom eder."},
   "C": {"kume": ["I", "II"], "neden": "II yanlış, III doğru: tek oksijenle hesapladın, 12 + 16 = 28."},
   "D": {"kume": ["I", "III"], "dogru": true},
   "E": {"kume": ["I", "II", "III"], "neden": "II yanlış: 12 + 2 · 16 = 44 g."}},
  "celdirici": "C", "cozum": "1 molekülde 3 atom vardır (I doğru). Kütle: 12 + 2 · 16 = 44 g (II yanlış). Atomların 2’si oksijendir (III doğru)."}
]}
```

| Alan | Ne yazılır |
|---|---|
| `basamak` | `cirak`, `kalfa`, `usta`; test bu sırayla dizilir |
| `konu` | Öğrenme çıktısının kodu (durak kartında) |
| `sablon` | Kullanılan ÖSYM şablonunun numarası, 1–17 (`osym-sablonlari.md`): öncüllü soruda 1–5, beş yargıda 6–7, seçme, eşleştirme ve sıralamada 8–12, şıkları sayı olanda 13–17 |
| `islem` | Doğru şık ancak sayıyla işlem yapılarak bulunuyorsa `true` |
| `metin` | Kısa bağlam; Usta sorusunda metin, tablo, grafik ya da resimden biri zorunlu |
| `tablo` | `{"bas": ["Tartım", "Kütle (g)"], "satir": [["Boş", "120"], ["Dolu", "210"]], "not": "…"}` |
| `grafik` | Veriden çizilir: `{"tur": "egri" ya da "sutun", …}`; alanlar `kitap-eki/cizge.py` başında. Eksende sayı varsa başlangıca "0" kendiliğinden yazılır |
| `resim` | `<svg …>` ya da şablondaki gibi bir çizim çağrısı |
| `dayanak` | Yargıda ya da sözlü şıkta, hesaplanamayan bilgi için: konu anlatımından **düz söz** (`"dayanak": "buharlaşma her sıcaklıkta olur"`). Sayfa yazılmaz, betik bulur. Cevap sorunun ya da bağlamın kendi metnindeyse `["metin", "oradaki söz"]` |
| `soru` | Bilgi ve soru cümlesi; son soru cümlesi kendiliğinden kalın basılır |
| `yargilar`, `son` | Öncüllü soru. `son` yazılmazsa "yargılarından hangileri doğrudur?" |
| `sabit` | Sorunun sonunda ayraçta yazar. Üs burada `10<sup>23</sup>` diye yazılır |
| `siklar` | `metin` ya da `kume`; doğruda `"dogru": true`, yanlışlarda `neden`. Sayısal şıkta `hesap` |
| `sutunlar` | Şıklar tablo gibiyse `["Kütle (g)", "Atom (mol)"]`; şıkkın metni `"88 \| 22"` |
| `sec` | "En büyük", "en küçük" sorusunda `"en büyük"`; şıkların `hesap`ı karşılaştırılan nicelik olur |
| `celdirici` | En çok seçilecek yanlış şık; nedeni çözüm sayfasına basılır |
| `cozum` | Çözüm sayfasındaki metin; yargılıda her yargı "(I doğru)" diye söylenir |
| `ek` | Programdan çıkmış bilgi soruluyorsa adı; testte en çok bir soru, yanında "ek" yazar |

**Denklem ve çok satırlı çözüm.** Denklem ayrı satıra `<span class="denk sat">{CH4}(g) + 2{O2}(g) → {CO2}(g) + 2{H2O}(g)</span>`, satır içine `<span class="denk">…</span>` ile yazılır; ok işareti yalnız bu yazı tipinde vardır. Üçlü bağ "≡" diye yazılır (N≡N), betik onu çizer. Oluşum entalpisinin simgesi `ΔH<sub>f</sub>°`. "İlk hata hangi satırda?" sorusunda çözüm `<div class="cz-sat"><div><i>1.</i><span>…</span></div>…</div>` ile verilir; bu satırlarda `{…}` geçmez, `<sub>` yazılır.

**Kalın basılan cümle.** Soru metninin son cümlesi kalın basılır. Cümlenin içinde nokta (4., "vb.") ya da tırnaklı tam cümle varsa bölünür: sayıyı yazıyla yaz ("dördüncü grubun"), hipotezi ve haberi `metin`'e al.

**Görselin yeri.** Tablo, grafik ve resim metnin altına basılır; soru cümlesi görselden sonra gelir. `metin` yoksa görsel `soru`nun altında durur. Yargılı soruda bilgi cümlesinin altına, "Buna göre," sözünün üstüne girer (ÖSYM düzeni); bunun için `soru` "Bilgi cümlesi. Buna göre," biçiminde biter. Bu yüzden soruda "tabloda", "grafikte", "tabloya göre" yaz; "yukarıdaki", "aşağıdaki" deme. Yanlış yön sözünü betik yakalar.

`hesap`, `sanki`, `dayanak` ve kısa yazım: `soru-yazimi.md`. Alanların tam listesi modülün başında: `sed -n 1,45p $S/kitap-eki/soru_bankasi.py`.

## Bağlam, sarmal, deneme

**Bağlam testi** (`uretec/baglam.json`): iki bağlam, her birine dört soru; bağlam ve soruları aynı sayfadadır.

```json
{"baglamlar": [
  {"baslik": "Kısa başlık", "metin": "Üç beş cümle. Paragraf \n ile ayrılır.", "tablo": {"bas": ["…"], "satir": [["…"]]},
   "sabit": "bütün soruların kullandığı sabitler", "sorular": [{"dayanir": "metinden ya da tablodan aynen söz", "…": "…"}]}]}
```

`dayanir`, cevabın bağlamda dayandığı sözdür. Bağlamda aynen geçmezse denetim hata verir: soru metni okumadan çözülüyordur. Bir sorunun cevabı ötekinin metninde yazmaz.

**Sarmal test** (`uretec/sarmal.json`): eski ünitelerle karışıktır. Her soruda `"kaynak": "8.2"` (sorunun durağı) yazar; aranan bilgi durağın ilk sayfasında değilse `"ka": 11` de eklenir, dönüş şeridi o sayfayı gösterir; dağılım plandadır (TYT'de 6 soru bu üniteden, 4 öncekinden, 2 daha eskiden). Kitabın ilk ünitesinde eski ünite yoktur: test bütün ünitenin karışık tekrarı olur, adını betik "Ünitenin tamamından karışık" yazar.

**Deneme** (`sb_kur.py $K TYT deneme` → `uretec/denemeler/1.json …`): her sorunun durağını plan verir; denemeler birlikte bütün durakları tarar. Yarısını bugünkü sınav gibi, yarısını bağlamlı kur. Bağlamlı denemede soru listesinin içine `{"metin": "…", "sorular": [2 ya da 3 soru]}` girer; metin ilk sorusunun üstünde basılır.

Sarmalda ve denemede sorunun durağı testin altındaki tabloda yazar, yanında değil: ipucu olurdu.

## Sayfaya yerleşme

- Sorular sırayı bozmadan iki sayfanın dört sütununa dağıtılır; artan yer çalışma alanı olur, işlemli soruya iki kat düşer.
- Şıklar sığarsa tek satıra, sığmazsa üçerli, ikişerli, alt alta dizilir. Elle seçilmez.
- Bir TYT testinde yaklaşık yer: 12 soru, en çok 3–4 tablo ya da grafik. Sütun 88 mm'dir; grafik `"en": 74, "boy": 42` iyi durur.
- Sığmazsa yazı küçülmez: metni kısalt, şıkları tek satıra indir ya da grafiği küçült.

## İletiler

| İleti | Ne yapılır |
|---|---|
| `… sayfaya sığmıyor: en dolu sütunda 12 mm fazla` | Metni kısalt, şıkları tek satıra indir, resmi küçült |
| `işlemli, altında 6 mm çalışma yeri var (en az 10)` | O sütundaki sorulardan birini kısalt |
| `seviyeler sırayla …`, `öncüllü soru (hedef 3 ± 1)`, `işlemli soru (hedef …)` | Karışım plandan sapmış; bir soruyu öteki türe çevir |
| `cevap harfleri dengeli …` | Sayısal şık küçükten büyüğe durduğu için doğru harfi çeldiricilerin sayıları belirler: bir çeldiriciyi doğrunun öbür yanına geçir |
| `öncüller cevabı kalıpla ele vermiyor: 26 öncüllü soruda I 21, II 13, III 6 kez doğru` | Birkaç soruda öncüllerin yerini değiştir; `kume`, `neden` ve `cozum` da buna göre yenilenir |
| `neden, yanlış değerlendirilen yargıların hepsini anıyor ['I', 'III']` | Nedene bu yargıları da yaz; hepsi tek yanılgıysa `sanki` kullan |
| `çözümdeki işlem doğru şıkka varıyor (0,3)` | Çözümün son işlemi şıktaki sayıyı vermeli |
| `yeni programda olmayan söz yok ['molalite']` | Soruyu değiştir; gerekiyorsa testin tek `ek` sorusu yap |
| `bağlamdaki şu söze dayanıyor “…”` | Sözü bağlamdan aynen al; alınamıyorsa soru bağlama dayanmıyordur |
| `sorunun cevabı (270) başka bir sorunun metninde yazmıyor [3]` | 3. sorudaki o sayıyı değiştir |
| `hiçbir sorunun cevabı başka bir sorunun metninde yazmıyor 12. sorunun cevabı (…) 7. soruda` | İki sorudan birinin sayısını değiştir |
| `atom kütlesi g/mol ile sorulmuyor` | "X'in mol kütlesi kaç g/mol" diye sor |
| `“yukarıdaki tabloda” diyor ama görsel aşağıda basılıyor` | Yön sözünü sil, "tabloda" yaz |
| `dayanak sözü konu anlatımının 9. ünitesinde YOK` | Sözü o ünitenin sayfasından aynen al; orada yoksa soru anlatılmayan bir bilgiyi soruyordur |
| `BİLGİ … ünitesi daha yazılmadı, 20 dayanak sözü aranamadı` | Kusur değildir. Bu sözler konu anlatımına girecek cümlelerdir; doğruluğunu danışmana kaynakla denetlet. Ünite yazılınca `nushalar.sh`'yi yinele, betik sözleri gerçekten arar |
| `BİLGİ … Usta sorunun çözümünde tek işlem var` | Seviyeyi düşür ya da bir adım daha iste |
| `BİLGİ … sütun yarı boş` | Kusur değildir. İstersen bir soruya tablo ya da grafik ekle |
| `BİLGİ … doğru şık ötekilerden belirgin uzun` | Şıkları eşitle; uzunluk ipucu olur |
| `BİLGİ … soru çifti neredeyse aynı` | Yalnız sayısı değişmiş; birini yeniden kur |

## Kitabın sonu

```bash
python3 $S/scripts/sb_kur.py $K TYT son
bash $S/scripts/nushalar.sh $K/kitap/tyt-soru/99-cozumler
```

Anahtar ve çözümler, `tyt-soru/` içindeki yazılmış testlerden toplanır; burada yazılacak bir şey yoktur. Yazılmamış testleri `BİLGİ` satırı sayar. Bir soruyu düzeltince bu klasörü yeniden kur.

Çözüm sayfası üç sütundur, sayfaya 30 çözüm (AYT'de 24) sığacak diye hesaplandı. Gerçek yirmi TYT çözümüyle ölçülünce 33 sığdı; bu ancak çözümler kısa kalırsa tutar (uzunluk ölçüsü `soru-yazimi.md` içinde).

## Plan değişirse

Kural, durak ya da konu listesi `$S/plan/plan_veri.py` içinde değişir. Sonra `python3 $S/scripts/plan.py --denetle` ve açılmış her ünite için yeniden `sb_kur.py`: `unite.json` tazelenir, sayfa numaraları ve göndermeler kendiliğinden yenilenir, yazılmış sorulara dokunulmaz. Soru sayısı değiştiyse denetim eksik ya da fazla testi söyler.
