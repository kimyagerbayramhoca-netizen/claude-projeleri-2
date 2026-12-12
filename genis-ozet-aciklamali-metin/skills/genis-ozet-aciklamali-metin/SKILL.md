---
name: "genis-ozet-aciklamali-metin"
description: "Kitap, bölüm ya da ders metninden kilitli formatta Word üretir: Geniş Özet (kitap özeti, detaylı özet, her zamanki gibi) ve Açıklamalı Tam Metin (paragraf altına örnekli açıklama)."
---

# Geniş Özet ve Açıklamalı Tam Metin

Kitap, bölüm veya ders metninden (docx, PDF, taranmış PDF, epub, djvu, txt) iki kilitli formatta Word belgesi üretir:

- **Geniş Özet**: "detaylı özetini çıkar, her zamanki gibi". Metin baştan sona maddeleştirilir; âyet, hadis, kavram ve sözler renkli kutularda, görüşler tablolarda verilir.
- **Açıklamalı Tam Metin**: "anlaşılır şekilde, örnekleyerek parantez içinde paragrafların altına ekle". Kitabın metni eksiksiz kalır; her paragrafın altına parantez içinde sade anlatım ve günlük hayattan örnek eklenir.

İkisi birlikte istenirse iki ayrı .docx teslim edilir. Görünüm kilitlidir: renk, yazı tipi ve düzen değiştirilmez. Belgeler bu skill'in `scripts/` klasöründeki betiklerle, olduğu gibi üretilir; senin işin içerik satırlarını yazmaktır.

## Değişmez kurallar

- Hiçbir içerik atlanmaz. Kaynakla karşılaştırma teslimden önce yapılır; kullanıcıya "eksik var mı" diye sorulmaz.
- Geniş Özet kaynağın içinde kalır: dış yorum, paralel anlatı, kaynakta olmayan âlim görüşü eklenmez.
- Maddeleştirme istisnasızdır (kullanıcı aksini istemedikçe): kısa giriş cümlesi + kısa, kendi başına tam cümleli maddeler. "Etiket: içerik" kalıbı kullanılmaz.
- Kaynakta meali ya da lafzı aktarılan her âyet ve hadis Arapça aslıyla kutuya girer, Arapça önce gelir. Yalnızca atıf olarak geçen âyet (kitap âyeti aktarmadan "(Nisâ 4/22)" diye gösteriyorsa) maddede atfıyla kalır.
- Arapça metin ezberden yazılmaz; aşağıdaki "Âyet ve hadis metni" bölümündeki araçlardan alınır. Bulunamayan lafız uydurulmaz.
- Arapça hiçbir zaman Türkçe cümlenin içine yazılmaz (Word'de yazı yönü karışır). Yalnızca kutuda, kendi satırında (AR/AYET) ya da ✎ notunun ayrı satırında yer alır.
- Kitabın tercümesi değiştirilmez. Bozuk OCR pasajı Arapça aslına göre kurulur; tercüme ancak Arapça asılla kesin çelişirse düzeltilir. Her müdahale ✎ düzeltme notuyla işaretlenir. Emin olunamıyorsa tercüme korunur, açıklama Arapça asla uyumlu yazılır.

## Betikler

Betikler bu SKILL.md'nin yanındaki `scripts/` klasöründedir. Skill'in klasörü biliniyorsa `S=<o klasör>/scripts`; bilinmiyorsa yolu bir kez değişkene al:

```bash
B=$(find /mnt/skills ~/.claude / -path /proc -prune -o -path '*genis-ozet-aciklamali-metin/scripts/build.js' -print -quit 2>/dev/null); S=${B%/build.js}
```

`S` boş çıkarsa skill eksik kurulmuştur: kullanıcıya skill paketini (.skill) yeniden yüklemesini söyle; betikleri ezberden yazma.

| Betik | Ne yapar |
|---|---|
| `NODE_PATH=$(npm root -g) node $S/build.js <içerik> <çıktı> [ozet\|metin\|both]` | İçerik satırlarından .docx üretir. Hatalı satırda `dosya:satır` gösterip durur; hiçbir içerik sessizce düşmez. `docx` paketi yoksa `npm install -g docx`. |
| `python3 -I $S/check.py <kaynak.txt> <içerik> ["atlanacak satır regex'i"]` | Teslim öncesi denetim: eksik cümle, dipnot sırası, açıklamasız paragraf, âyet kutusu ve atıfları, kaynakta olmayan isim/sayı, biçim. |
| `python3 -I $S/to_pdf.py <x.docx> [...] --outdir <klasör>` | PDF'e çevirir (İÇİNDEKİLER doldurulur, başlıklar yer imi olur), sayfa sayısını ve incelenecek sayfaları yazar. |

## İş akışı

Görev listesi kur ve şu adımları izle. Çalışma klasörü: `is/` (kaynak, içerik `is/icerik/`, çıktı `is/cikti/`).

1. **Kaynağı al.** Kopyasıyla çalış. docx/epub → `pandoc -t plain --wrap=none`; PDF → `pdftotext -layout`; djvu → `djvutxt`; txt/djvu.txt doğrudan. PDF'ten sayfa başına birkaç kelime geliyorsa (`pdftotext -l 3 x.pdf - | wc -w`) taranmıştır: `pdftoppm -r 300 -png` ile sayfaları çıkar, `tesseract <sayfa>.png - -l tur+ara` ile oku (yoksa `apt-get install -y tesseract-ocr tesseract-ocr-tur tesseract-ocr-ara`). Ham metni `kaynak.txt` olarak sakla; denetim onunla yapılır.
2. **Temizle.** Sayfa başlıkları ve numaraları, satır sonu tireleri ve OCR harf hataları düzeltilir; dipnotlar işaretlerine eşlenir. PDF'ten bozuk gelen Arapça (ayrık "sunum biçimi" harfler, ters sıra) düzeltilmeye çalışılmaz; aslı aşağıdaki araçlarla bulunur. Okunamayan pasajın Arapça aslı da öyle bulunur ve bakılan sayfalar teslimde "Kaynaklar" olarak verilir.
3. **Açıklamalı Tam Metin içeriği**: `metin_1.txt`, `metin_2.txt` … (uzun metni 4-6 dosyaya böl). Kurallar ve satır biçimi aşağıda.
4. **Dipnotlar**: `dipnotlar.txt`, hepsi eksiksiz. Kitapta her sayfada yeniden başlayan dipnot numaraları belge boyunca 1, 2, 3 … diye yeniden numaralanır (Word dipnotları zaten sıralı numaralar; işaret ile metnin eşleşmesi korunur).
5. **Denetle**: `python3 -I $S/check.py is/kaynak.txt is/icerik`. Her "•" bulgusunu tek tek incele: gerçekten eksik ya da yanlış olanı düzelt; OCR'dan kurulmuş ✎ cümle gibi yanlış alarmları geç. Dipnot ve yapı sorunu sıfır olmalı.
6. **Geniş Özet içeriği**: `ozet_1.txt` … Tam metin yapıldıysa özet temizlenmiş metinden yazılır. Kurallar ve satır biçimi aşağıda.
7. **Denetle**: check.py'yi yeniden çalıştır; özet bölümünü incele. Uzunluk oranı (Geniş Özet ayrıntılıdır, kaynağın genellikle %65–85'i kadar tutar), kutusu eksik âyet, özette hiç anılmayan isim, kaynakta bulunmayan sayı/isim (uydurma ya da yanlış aktarım olabilir) ve biçim sorunları burada çıkar.
8. **Derle ve doğrula**:
   - `NODE_PATH=$(npm root -g) node $S/build.js is/icerik is/cikti` (yalnızca biri için sona `ozet` ya da `metin`).
   - Yazı tipleri: `fc-list | grep -qi amiri || apt-get install -y fonts-hosny-amiri` (kurulamazsa devam et).
   - docx skill'i varsa doğrulayıcısıyla her .docx'u denetle: `V=$(find /mnt/skills ~/.claude / -path /proc -prune -o -path '*/docx/scripts/office/validate.py' -print -quit 2>/dev/null)`; `V` boş değilse `(cd "${V%/office/validate.py}" && python3 office/validate.py <tam_yol>.docx)`.
   - `python3 -I $S/to_pdf.py is/cikti/*.docx --outdir is/pdf`; yazdığı incelenecek sayfaları `pdftoppm -jpeg -r 70 -f <n> -l <n> <pdf> is/onizleme/s<n>` ile görüntüleyip bak: kapak, Arapça kutular, tablolar, ✎ notları, dipnotlu sayfalar. Taşan tablo, ters dönen Arapça, boş kutu, bozuk karakter varsa içeriği düzelt ve yeniden derle.
9. **Teslim**: .docx dosyalarını kullanıcıya dosya olarak sun (ortamın dosya gönderme aracıyla). PDF yalnızca kullanıcı isterse gönderilir. Mesajda kısaca: sayfa sayıları, build.js'in yazdığı sayımlar (madde, kutu, açıklama, dipnot), yapılan ✎ düzeltmeler, bakılan kaynak sayfaları. PDF gönderildiyse ve to_pdf.py yedek yazı tipi notu düştüyse bunu tek cümleyle belirt.

### Yalnızca biri istenirse

- **Yalnızca Geniş Özet**: 3-5. adımlar atlanır. Temizlenmiş metni `kaynak_temiz.txt` olarak yaz; check.py'ye kaynak olarak onu ver (özet denetimi onu esas alır).
- **Yalnızca Açıklamalı Tam Metin**: 6-7. adımlar atlanır; `build.js … metin` ile derlenir.

### Uzun kaynaklar

Bir kitap ya da çok bölümlü metin parça parça işlenir: her bölüm ayrı `metin_N.txt` / `ozet_N.txt` dosyasına yazılır, her bölüm bitince check.py çalıştırılır. `is/ilerleme.md` dosyası tutulur: bitmiş bölümler ve sayfalar, son dipnot numarası, ✎ düzeltme listesi, bakılan kaynak sayfaları. Bağlam sıfırlanırsa iş bu dosyadan ve içerik dosyalarından sürdürülür; baştan başlanmaz.

## Âyet ve hadis metni

- **Âyet** her zaman araçtan alınır. Önce kutudaki yazı tipiyle (KFGQPC Hafs) birebir uyumlu mushaf metni: `curl -s "https://api.quran.com/api/v4/verses/by_key/20:25?fields=text_qpc_hafs"` → `text_qpc_hafs`. Bu adrese erişilemezse Kur'an aracının `get_ayah` işlevi, `quran-uthmani` baskısıyla. Baştaki ۞ (hizb işareti) atılır; metnin sonundaki numara (… ٢٥) tek âyette silinir. Ardışık âyetler tek kutuda birleşir; her âyetin sonuna `۝` ve numarası gelir: `… صَدۡرِي ۝٢٥ وَيَسِّرۡ لِيٓ أَمۡرِي ۝٢٦`.
- **Hadis ve âlim sözü** Arapçası Şâmile aracıyla bulunur: `shamela_find` (keywords: lafızdan kısa, ayırt edici Arapça ifadeler; book_queries: kitabın adı, örneğin صحيح البخاري), gerekirse `shamela_open` ile sayfa açılır. Araç yoksa `WebSearch` ile "<eserin Arapça adı> <ayırt edici Arapça ifade>", sonra `WebFetch https://shamela.ws/book/<id>/<sayfa>` ile 120 karakterden kısa birkaç parça istenir.
- Hadis Arapçası tercümenin dayandığı ya da en yakın Sahih kaynaktan alınır ve kaynak satırında belirtilir ("Arapça lafız: Müslim, 1584 · Türkçe: …"). Lafız birebir bulunamazsa en yakın rivâyet "yakın lafız" diye belirtilir. Hiç bulunamazsa Arapça alanı boş kalır ve kaynak satırına "Arapça lafzı bulunamadı" yazılır; lafız asla uydurulmaz.

## Açıklamalı Tam Metin

Her `P` satırının (ya da birbirine sıkı bağlı kısa bir `P`/`L` grubunun) hemen ardından bir `A` gelir. Açıklama:

- Kalın kırmızı **Yani** ile başlar (görüş veya madde listelerinde **Kısacası**) ve paragrafın manasını sade, kısa cümlelerle verir.
- Terimleri ilk geçtikleri yerde parantez içinde tanımlar (zarûrî bilgi, haber-i vâhid, icmâ, kasâme …).
- Birden çok görüş ya da kısım varsa 1), 2), 3) diye ayırır.
- Metin bir itiraz aktarıyorsa "muhatap şöyle itiraz ediyor" der ve cevabın nerede geleceğini belirtir.
- Ardından kalın kırmızı **Örneğin** ile günlük hayattan somut bir örnek verir (okul, sınıf, pazar, mahkeme, trafik, aile, mahalle). Örnek, paragraftaki mantığı birebir yansıtır.
- Tek paragrafı geçmez ve Arapça ibare içermez. Parantezleri derleyici ekler; içeriğe yazılmaz.

Kitapta Arapça aslıyla basılmış âyet, hadis ya da şiir kendi satırına yazılır (`AYET`, `AR`), kitabın Türkçesi ardından `P`/`L` olarak gelir. Kitapta olmayan Arapça tam metne eklenmez; düzeltme gerekiyorsa ✎ notuna girer.

`metin*.txt` satır biçimi (satır başına bir öğe):

- `OUT|Konu_Aciklamali_Tam_Metin.docx`: çıktı dosya adı
- `HEADER|<Müellif> · <Eser> — <Konu> · Açıklamalı Tam Metin`: üst bilgi
- `COVER|AÇIKLAMALI TAM METİN|<BAŞLIK>|Kitabın metni eksiksiz; her paragrafın altında parantez içinde sade anlatım ve örnek|<Müellif>|<Eser · Bölüm (s. x–y)>`: kapak (beş alan)
- `GUIDE`: okuma kılavuzu tablosu ve sayfa sonu (yalnızca belgede bulunan öğeleri anlatır)
- `H1|…`, `H2|…`: ortalı ana başlık / alt başlık
- `S|Ebû Bekr der ki:`: kalın konuşmacı satırı
- `P|…`: kitabın paragrafı; dipnot işareti `[^n]`; eser adı `*italik*`
- `L|…`: girintili madde veya âyet meali satırı
- `AYET|<Arapça>|<kaynak>`: kitaptaki âyetin Arapçası, mushaf hattıyla ﴿ ﴾ içinde; kaynak isteğe bağlı (`2/Bakara, 255`)
- `AR|<Arapça>`: kitaptaki hadis, söz ya da şiirin Arapçası, ayrı sağdan sola satır
- `A|**Yani** … **Örneğin** …`: mavi açıklama kutusu
- `N|<açıklama>||<Arapça ibare>`: ✎ düzeltme notu; Arapça ayrı sağdan sola satırda, birden çok ibare `||` ile

`dipnotlar.txt`: `FN|<n>|<metin>`; dipnot içinde yeni paragraf için ` ¶ ` kullanılır.

## Geniş Özet

- Sıra metnin sırasıdır. Her ana bölüm `H1`, her konu `H2` olur; her `H2` tek cümlelik italik `INTRO` ile açılır, ardından `B1` maddeleri ve gerektiğinde `B2` alt maddeleri gelir.
- Âyetler `KURAN`, hadisler `HADIS`, tanımlar `KAVRAM`, âlim sözleri ve rivâyetler `SOZ` kutusuna girer; kutular ilgili madde grubunun hemen ardına yerleşir. Kutudaki metin maddelerde tekrar edilmez.
- Görüş listeleri, taksimler ve karşılaştırmalar `TABLE` ile verilir.
- Dipnot bilgileri (isnad değerlendirmeleri, tanımlar, biyografiler) `B2` alt madde ya da `KAVRAM` kutusu olarak dahil edilir; özette dipnot işareti kullanılmaz.
- Taramadan kurulan yerler `NOTE` alır.
- Sonda `SRCH|KAYNAKLAR`, ardından metinde ve dipnotlarda geçen bütün eserler `SRC|Müellif — Eser` ve en son `CLOSE` gelir.

`ozet*.txt` satır biçimi:

- `OUT|Konu_GENIS_OZET.docx`, `HEADER|GENİŞ ÖZET · <Konu> — <Müellif>, <Eser>`
- `COVER|GENİŞ ÖZET|<BAŞLIK>|<alt başlık>|<Müellif>|<Eser · Bölüm (s. x–y)>`, ardından `LEGEND` (renk rehberi ve sayfa sonu; yalnızca kullanılan kutu türlerini gösterir)
- `H1|BÖLÜM BAŞLIĞI` ve `H2|Konu`: otomatik kırmızı "1." / "1.1" numaralı başlıklar
- `INTRO|…`: italik gri giriş cümlesi
- `B1|…` / `B2|…`: ● / ◦ maddeler; `**vurgu**` kalın renkli
- `KURAN|📖 KUR'ÂN-I KERÎM · SÛRE n/a|<Arapça>|"<meal>"|<n/Sûre, a>`: altın kutu, ﴿ ﴾ (tam dört alan; atıf `4/Nisâ, 59` biçiminde)
- `HADIS|📜 HADİS-İ ŞERÎF · <KONU>|<Arapça>|"<tercüme>"|<kaynak>`: yeşil kutu, « » (tam dört alan)
- `KAVRAM|💡 KAVRAM · <TERİM>|<tanım>`: mavi kutu
- `SOZ|💬 <KİMİN SÖZÜ>|"<söz>"|<kaynak>`: mor kutu; kaynak bilinmiyorsa son alan boş kalır
- `TABLE|başlık|başlık[|başlık]`, ardından her biri başlık sayısı kadar hücreli `ROW|…` satırları, sonra `ENDTABLE`
- `NOTE|<açıklama>||<Arapça ibare>`: ✎ düzeltme notu
- `SRCH|KAYNAKLAR`, `SRC|Müellif — Eser`, `CLOSE|<kapanış cümlesi>`

## Satır biçimi (ikisi için ortak)

- Satır başına bir öğe; alanlar `|` ile ayrılır. İçerikte düz `|` gerekiyorsa `\|` yazılır.
- Tek alanlı satırlar (`P`, `L`, `B1`, `B2`, `INTRO`, `A`, `CLOSE` …) satırın tamamını alır. Çok alanlı satırlarda (`COVER`, `KURAN`, `HADIS`, `SOZ`, `ROW` …) alan sayısı tutmazsa build.js `dosya:satır` gösterip durur: alanı düzelt ya da `\|` kullan.
- Satır içi biçim: `**kalın vurgu**`, `*italik*` (eser adları), `[^n]` dipnot (yalnızca tam metin), `✎`. Düz tırnaklar otomatik olarak “ ” olur.

## İsteğe bağlı eklentiler (yalnızca kullanıcı isterse)

Varsayılan çıktı yukarıdaki kilitli formattır. Kullanıcı açıkça isterse şu satırlar eklenir:

- **İçindekiler**: `TOC` (ya da `TOC|BAŞLIK`), özette `LEGEND`'dan, tam metinde `GUIDE`'dan sonra. Sayfa numaralarını to_pdf.py ve Word doldurur.
- **Kitabın sayfa numaraları**: `H1|BAŞLIK|s. 12–14`, `H2|Konu|s. 12`: başlığın yanında küçük gri "· s. 12" görünür.
- **Akılda Kalacaklar** (özet): her `H1` bölümünün sonunda `AKIL|madde||madde||madde` (3-6 kısa tam cümle): gri çerçeveli 📌 kutu.
- **Tekrar Soruları** (özet): bölüm sonunda art arda `SORU|…` satırları (3-5 soru, cevabı özette bulunan): ❓ başlıklı numaralı liste.
- **Terimler Sözlüğü** (tam metin): belgenin sonunda `SOZLUK` (yeni sayfada başlık), ardından alfabetik `TERIM|terim|tanım` satırları; tanımlar açıklamalardaki tanımlarla aynı olur.

## Görsel format (build.js bunu uygular)

- A4, kenar boşluğu 1440; Calibri 11pt, iki yana yaslı, satır aralığı 300. Üst bilgi sağda küçük gri, alt bilgi ortada "— n —"; kapakta ikisi de yok.
- Kapak: kırmızı aralıklı etiket, 1F4E5F kalın başlık ve altın B8860B çizgi, italik gri alt başlık, altın çerçeveli FFFBEF müellif kutusu; altında renk rehberi (özet) ya da okuma kılavuzu (metin); içerik yeni sayfada başlar.
- Renkler: Kuran FFF2CC/B8860B, Hadis E2EFDA/548235, Kavram DEEBF7/2E75B6, Söz EDE7F6/7030A0; vurgu C00000.
- Kutular tek hücreli tablodur, 6'lık renkli kenarlık, iç boşluk 160/220. Etiket emoji ve kalın büyük harf; Arapça üstte sağdan sola (âyet KFGQPC Hafs 15pt + Amiri ﴿ ﴾, hadis Amiri 14pt « »), altında italik Türkçe, sağda "— kaynak".
- Tablolar: başlık satırı 2E75B6 zemin beyaz yazı, satırlar beyaz/F2F2F2.
- Açıklama: EEF4FA zemin, 2E75B6 kalın sol çizgi, 1F3A5F 10.5pt, kalın kırmızı "Yani"/"Örneğin", mavi parantezler.
- ✎ notu: FFF8E1 zemin, altın sol çizgi, italik 7F6000 küçük yazı; Arapça ibare ayrı satırda «…».
- Kaynaklar: kırmızı ▸, kalın 1F4E5F müellif — italik eser. Kapanış: ortalı italik cümle, üstünde altın çizgi.
- H1/H2 başlıkları görünümü değiştirmeden Word'ün gezinti bölmesinde ve PDF yer imlerinde yer alır.

## Sorun giderme

- `N alan bekleniyor … M bulundu`: o satırda alan eksik ya da fazla; içerikteki düz `|` için `\|` yaz.
- `Bilinmeyen etiket`: etiket yanlış yazılmış ya da öbür belgenin etiketi kullanılmış (ör. özette `P`).
- `Cannot find module 'docx'`: komutun başında `NODE_PATH=$(npm root -g)` var mı bak; yoksa `npm install -g docx`.
- check.py'nin "kutusu olmayan âyet" listesinde âyetten yalnızca iki üç kelimelik bir ifade aktarılmışsa (örneğin "insanlar için kurulan ilk ev" (Âl-i İmrân 3/96)) kutu gerekip gerekmediğine bağlama bakarak karar ver.
- PDF'te âyetler farklı yazı tipiyle görünüyorsa: KFGQPC Hafs bu bilgisayarda yok; to_pdf.py yerine Amiri Quran kullanır. Word belgesi etkilenmez.
