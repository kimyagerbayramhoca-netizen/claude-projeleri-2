---
name: islami-kitap
description: "İslâmî kitabı baskıya hazır PDF (kesim payı, gömülü yazı tipleri, sırtlı ve desenli dış kapak), Word, EPUB, TXT, evde A4'e basılacak kitapçık, sesli kitap (M4B/MP3, âyetlerde kârî tilâveti) ve etkileşimli web kitap olarak üretir. Âyetler Medine Mushafı hattıyla, meali (9 meal), okunuşu ve kare kodu otomatik; hadis, söz, dua kutuları, kaynaklar dipnotta; lügatçe, içindekiler, dizin, künye. Klasik Arapça eserleri Şâmile'den alıp iki dilli basar: sol sayfa Türkçe, sağ sayfa Arapça. Boy (cep, roman, A5, orta, büyük) ve cilt (amerikan, iplik, sert kapak, tel, spiral) adıyla seçilir. Kullanıcı risâle, ilmihal, dua kitapçığı, vaaz derlemesi, şerh, tercüme, kırk hadis, siyer gibi bir dinî kitap yazmak, dizmek, mizanpajlamak, matbaaya hazırlamak, klasik eseri tercüme edip basmak, sesli ya da web kitap yapmak veya elindeki metni (docx, pdf, txt) kitaplaştırmak istediğinde mutlaka kullan; 'kitap haline getir', 'baskıya hazırla', 'kapak hazırla', 'kitapçık yap', 'iki dilli', 'sesli kitap' dediğinde de."
---

# İslâmî Kitap: baskıya hazır PDF, Word, EPUB ve TXT

Bu skill bir kitabı tek kaynak dosyadan (`kitap.md`) dört temel biçime dizer (isteğe bağlı kitapçık, sesli kitap ve web kitap aşağıda):

- **PDF**: matbaaya gider. Seçilen boy ve cilde göre ayna kenar boşlukları, 3 mm kesim payı ve kesim işaretleri, gömülü yazı tipleri, bölümler sağ sayfadan, üst başlıkta solda kitap adı sağda bölüm adı, ön kısım Romen rakamlı, dipnotlar sayfa altında (bölüm bölüm numaralı), noktalı içindekiler, sayfa numaralı dizin. İstenirse ayrıca **dış kapak** PDF'i (arka | sırt | ön; sırt kalınlığı sayfa sayısı ve kâğıttan hesaplanır; ISBN barkodu).
- **Word (.docx)**: düzenleme ve Word isteyen matbaa/editör için. Aynı ölçü ve düzen, gerçek Word dipnotları, bölüm başında sıfırlanan dipnot numarası, sağ-sol üst başlıklar, içindekiler ve dizin alanları (PDF'teki sayfa numaralarıyla önceden dolu), yazı tipleri dosyanın içinde.
- **EPUB 3**: telefon, tablet, Kindle (Send to Kindle), Google Play Kitaplar, Apple Books için akan metin e-kitap. Kapak resmi dış kapağın ön yüzünden çizilir; açılır dipnotlar, tıklanabilir içindekiler ve dizin; Arapça ve Kur'ân yazı tipleri gömülü. epubcheck ile hatasız doğrulanmıştır.
- **TXT**: web, sesli okuma ve arşiv için UTF-8 düz metin; dipnotlar bölüm sonunda `[1]` biçiminde.

Ek imkânlar (künyeden açılır, ayrıntı `references/kaynak-bicimi.md`):
- **Mealler:** `meal:` diyanet, elmalili, vakfi (Diyanet Vakfı), ates (Süleyman Ateş), yildirim (Suat Yıldırım), golpinarli, bulac, ozturk, yuksel. Kutuya `| meal adı` yazılırsa yalnız o kutuya.
- **Âyet okunuşu:** `okunus: evet` (ya da kutuya `| okunuş`) → Arapçanın altına Türkçe çeviriyazı (Muhammet Abay, alquran.cloud). Dua kitapçıklarında kullan.
- **Tilâvet kare kodu:** `ayet_karekod: evet` → âyet kutularının altında quran.com kare kodu; tek başına `[karekod https://… | açıklama]` satırı da olur.
- **Lügatçe:** metinde `{lugat:kelime|anlamı}` → kelime metinde görünür, anlamı kitap sonundaki Lügatçe'ye alfabetik girer. Tanım hafızadan değil, klasik sözlüklerden yazılır (`klasik-tercume/references/sozluk-kaynaklari.md`).
- **Kapak deseni:** `kapak_desen: yildiz | sekizgen | gecme` → kapak zemininde geometrik İslâmî desen (varsayılan yalnız çerçeve dışında).
- **İki dilli metin:** `::: paralel Türkçe başlık | Arapça başlık | kaynak` kutusu → PDF'te sol sayfada Türkçe, karşısındaki sağ sayfada Arapça (künyede `paralel_sira: ar-tr` ise sol sayfa Arapça, sağ sayfa Türkçe); art arda kutular açılımlara yerleştirilir, sayfadan uzun olan paragraf paragraf bölünür, hiza basılı PDF'te denetlenir. Word'de iki sütun, EPUB/TXT'de alt alta. Bölümü az, konusu çok kitapta künyeye `icindekiler_konular: evet` yaz: konu başlıkları da İçindekiler'e girer.
- **Sesli kitap:** `sesli kitap.md` → `<ad>.m4b` (bölüm ve alt başlık/hadis işaretli, kapak resimli; Apple Books, Android sesli kitap uygulamaları) ve `<ad>_mp3/` bölüm bölüm MP3. Türkçe metni yerel yapay ses (Piper `tr_TR-dfki`, ilk kullanımda ~63 MB indirilir) okur; âyet kutularında önce kârînin tilâveti (`--kari alafasy | husari | minsavi | abdulbasit | sudeys`, everyayah.com), sonra meal. Hadis/dua Arapçası okunmaz (Türkçe ses Arapçayı telaffuz edemez); salavat açık okunur ("sallallâhu aleyhi ve sellem"), dipnotlar atlanır.
- **Web kitap:** `web kitap.md` → `cikti/web/index.html` (+ `ses/`): yazı tipleri gömülü tek sayfa; içindekiler, kitap içi arama, dokununca açılan dipnot, yazı boyu, açık/koyu tema; âyetlerde ▶ Tilâvet; önce `sesli` çalıştırıldıysa her bölüm ve hadiste ▶ Dinle ve alt çalar. Claude'da sayfa olarak göstermek için `publish_files` ile `index.html` ve `ses/*.mp3` dosyalarını birlikte yayımla (yeni sayfa yalnız kullanıcıya açıktır).
- **Evde basılan kitapçık:** `yap … --kitapcik` → `<ad>_kitapcik.pdf`: sayfalar A4 yatay yaprağa kitapçık sırasıyla ikişer yerleşir; çift taraflı (kısa kenardan çevir) basılıp ortadan katlanır, zımbalanır.

Senin işin içeriği doğru ve kaynaklı yazmak, `kitap.md`'yi doldurmak ve betikleri çalıştırmaktır. Dizgiyi, âyet metnini ve meali betikler yapar.

## Betikler

Betikler bu dosyanın yanındaki `scripts/` klasöründedir. Yolu bilinmiyorsa bir kez bul:

```bash
K=$(find ~/.claude /mnt/skills / -path /proc -prune -o -path '*islami-kitap/scripts/kitap.py' -print -quit 2>/dev/null)
```

Her zaman `python3 -I "$K" …` biçiminde çağır.

| Komut | Ne yapar |
|---|---|
| `kontrol` | İlk iş: eksik Python paketlerini kurar (weasyprint, python-docx, pyphen, pyyaml, segno), yazı tiplerini (Gentium Book Plus skill içinde gelir) ve Kur'ân hattını (KFGQPC Hafs) hazırlar. Projede oturum açılışında kendiliğinden çalışır. |
| `yeni <klasör>` | Klasöre örnek `kitap.md` koyar: künye alanları açıklamalı, bütün kutu türlerinden örnek içerir. Yeni kitaba bu dosyadan başla. |
| `boylar` | Kitap boylarını ve cilt türlerini açıklamalarıyla listeler. |
| `denetle <kitap.md>` | Söz dizimi, âyet atıfları, dipnotlar, kaynaksız hadis, yazım birliği, elle yazılmış salavat, başlık sırası, bozuk Arapça harf; iki dilli kutularda düşen salât, sayı ve âyet yeri. `✗` kesin hatadır, derleme durur; `•` tek tek incelenir. |
| `yap <kitap.md> [--bicim pdf,docx,txt,epub] [--kapak] [--kitapcik] [--onizleme]` | Denetler, sonra `cikti/` klasörüne üretir (varsayılan dört biçim). `--kitapcik` ayrıca A4'e (künyede `kitapcik_kagit: a4 \| letter \| a3`) evde basılacak kitapçık PDF'i yapar ve yazdırma ayarını söyler. `--onizleme` seçili sayfaların küçük resimlerini `onizleme/` klasörüne koyar. |
| `dene <kitap.md> [--sayfa 392-397] [--hepsi]` | `cikti/` içindeki bitmiş dosyaları okuyucu gibi açar: kitap.md'nin son hâlinden mi üretilmiş, ölçü, yazı tipleri, boş, taşan ya da birkaç satırda kalan sayfa, bölünen tablo, kelime arası fazla açılan satır, baskıya geçmiş işaret, düşen başlık, kırık bağlantı; kapağın sırtı sayfa sayısına uyuyor mu; Word, EPUB, TXT, ses ve web de açılır. Sonra son bakıştan beri değişen sayfaları `onizleme/dene-*.png` resimlerine dizer. `--sayfa` o sayfalara yakından baktırır. `✗` varsa çıktı getirilmez. |
| `kaynaklar <kitap.md>` | Hadis, âlim sözü, dua, alıntı ve şiirlerin listesini `cikti/kaynak-raporu.md` olarak çıkarır: Şâmile ile tek tek doğrulamak için. |
| `tahlil <kitap.md>` | Ağır metin (akaid, kelâm, fıkıh, usûl, mantık, belâgat) tercümesinin mekanik denetimi: terim sözlüğüne göre karşılanmayan ve tutarsız terimler, tercih ve şerh kalıpları, Kur'ân'dan iktibas adayları, `{tereddut:…}` notları, izahta müellife nispet edilip Arapçasında karşılığı olmayan terimler; Arapça ile Türkçenin sayarak karşılaştırılması (salât, sayı, hasr, olumsuzluk, belirsiz zamir, uzun cümle) ve kitaptaki Arapçanın `arapca-metin.md` ile kıyası → `cikti/tahlil-raporu.md`. |
| `mukabele <kitap.md> [--defter yol.yaml] [--cevrimdisi]` | Kaynak denetimi: kaynak defterindeki her Arapça alıntıyı, linkindeki Şâmile sayfasını indirip harf harf karşılaştırır; kitapta basılan Arapça kutulara ve satır içi ibarelere de bakar. Değişmiş ya da düşmüş kelimeyi, muhakkikin dipnotundan alınmış sözü, tutmayan cildi ve sayfayı, ölü bağlantıyı gösterir; alıntının dışında kalmış olumsuzluğu, istisnayı ve şartı hatırlatır → `cikti/mukabele-raporu.md`. `✗` düzeltilir, `?` gözle bakılır, `–` bakılamamıştır ve geçti sayılmaz. Tercümenin doğruluğuna bakmaz. |
| `onay <kitap.md>` | Uzman onay kaydı: onaya tabi kısımların durumu (onaylı, değişti, düzeltme, bekliyor). `--kaydet --tur izah --kisim "…" --uzman "…"` onayı `onay.yaml`'a yazar; yalnız kullanıcı bir uzmanın onayını bildirdiğinde. |
| `sesli <kitap.md> [--kari alafasy] [--tilavetsiz] [--mp3siz]` | Sesli kitap: `cikti/<ad>.m4b` + `cikti/<ad>_mp3/`. |
| `web <kitap.md> [--tilavetsiz] [--anlatimsiz]` | Etkileşimli web kitap: `cikti/web/`. `sesli`'den sonra çalıştırılırsa anlatım da girer. |
| `kapak <kitap.md> [--sayfa N]` | Yalnız dış kapağı üretir (sayfa sayısını `cikti/` içindeki PDF'ten alır). |

Âyet metinleri ilk derlemede api.quran.com'dan (Diyanet ve Elmalılı meali de), diğer mealler ve okunuş api.alquran.cloud'dan sûre sûre indirilir ve kitabın yanındaki `.onbellek/` klasöründe saklanır; sonraki derlemeler çevrimdışı da çalışır (`--cevrimdisi`).

## Açılış sayfası (her kitapta)

Her kitabın ilk sayfasına, iç kapaktan önce, `assets/acilis.md` kendiliğinden basılır: **besmele, ihlâs ve niyet hadisi** (Buhârî, "Bed'ü'l-vahy", 1), **faydalı ilim duası** "Allâhümme'nfa'nî bimâ allemtenî…" (İbn Mâce, "Mukaddime", 251; Tirmizî, "Daavât", 3599) ve okumaya başlarken **Hz. Mûsâ'nın duası** (Tâhâ 20/25-28, Elmalılı meali). Hadis ve dua metinleri Şâmile'den doğrulanmıştır. Âyetlerin Arapçası ve meali derlemede Mushaf metninden gelir; kaynaklar bu sayfada kutunun altında durur. Sayfa PDF ve Word'de tek sayfaya sığacak sıkılıkta dizilir, TXT'de en başta yer alır. Açılış sayfası varken ayrı besmele sayfası basılmaz.

- Kapatmak: künyeye `acilis_sayfasi: hayır`.
- İç kapak ve künyeden sonraya almak: `acilis_yeri: kunye_sonrasi`.
- Kitaba özel açılış: kitabın klasörüne kendi `acilis.md` dosyasını koy (ya da `acilis_dosyasi: dosya.md`). Söz dizimi kitap.md ile aynıdır. Kullanıcı açılışa başka bir dua ya da hadis isterse bu dosyaya ekle; içerik kurallarının hepsi burada da geçerlidir (âyet atıfla, hadis kaynaklı ve Arapçası doğrulanmış).

## İş akışı

1. **İsteği anla.** Konu verip kitap yazdırmak mı, elindeki metni (docx, pdf, txt, yapıştırılmış metin) kitaplaştırmak mı? Boy ve cilt söylenmediyse **roman boy + amerikan cilt** varsayılanıyla ilerle ve sonunda bunu belirt; söylendiyse aşağıdaki "Boy ve cilt" tablosuyla künyeye yaz. Künye bilgileri (yazar, yayınevi, ISBN, sertifika) verilmediyse boş bırak: boş alan basılmaz.
2. `kontrol`, sonra `yeni <klasör>`. Klasörü kullanıcının görebileceği çalışma dizininde aç.
3. **Künyeyi doldur** (`kitap.md` başındaki `---` arası). Alanların hepsi şablonda açıklamalıdır.
4. **İçeriği yaz ya da aktar.** Söz dizimi için `references/kaynak-bicimi.md`'yi oku (kutular, dipnotlar, satır içi âyet, dizin işareti, salavat kısaltmaları). Yazım ve kaynak gösterme için `references/yazim-kilavuzu.md`.
   - Elindeki metni aktarırken metni değiştirme; yalnız yapıyı işaretle (başlık, âyet/hadis kutusu, dipnot). Word/PDF'ten metin çıkarmak için `pandoc`, `pdftotext -layout` ya da python-docx kullan.
5. `denetle` → bütün `✗`'leri düzelt, `•`'leri gözden geçir.
   Kitapta hadis, söz ya da dua varsa `kaynaklar` ile raporu çıkar ve her satırı `shamela_find` ile doğrula (metin, kitap/bab/numara, varsa sıhhat hükmünün sahibi). Uyuşmayanı düzelt; bulunamayanı kullanıcıya bildir. Raporun son sütununu doldurup teslimde ekle.
6. **Aç ve dene.** Kullanıcının kuralı: "Önce aç, kendin dene, hata varsa düzelt, sonra bana getir." Tek bölümlük ara parça için de geçerlidir.
   - `yap kitap.md --kapak`, sonra `dene kitap.md`. Kapağı her seferinde birlikte üret: sayfa sayısı değişince sırt da değişir.
   - `dene`nin yazdığı resimleri **Read ile aç ve bak**: bölüm başları, kutular, Arapça satırlar, dipnotlar, içindekiler, karşılıklı iki dilli sayfalar. Kuşkulu yere `dene kitap.md --sayfa 392-397` ile yakından bak.
   - Betik biçimi sınar, anlamı sınamaz. Yeni yazılan sayfaları dizilmiş hâlinden, okuyucu gibi baştan sona oku.
7. **Düzelt.** Hatayı `kitap.md`'de düzelt, 6. adımı tekrarla; ikinci bakışta yalnız değişen sayfalar gelir. `✗` kalmaz. Her `•` satırına karar ver: düzelt ya da neden bırakıldığını teslimde söyle.
8. **Getir:** PDF, Word, EPUB, TXT ve kapak dosyalarını SendUserFile ile gönder (yoksa yolları yaz). Kısa özet: sayfa sayısı, boy, cilt, sırt kalınlığı, otomatik meal/okunuş kullanıldıysa hangisi, matbaa notları (`yap` çıktısındaki `not:` ve `•` satırları). Word dosyası açılınca "alanlar güncellensin mi?" sorusuna **Evet** denmesi gerektiğini söyle. EPUB doğrudan telefona/Kindle'a gönderilebilir. Kullanıcı isterse (ya da dua kitapçığı, kırk hadis gibi dinlenecek kısa eserlerde önererek) `sesli` ve ardından `web` çalıştır; web kitabı `publish_files` ile sayfa yapıp linkini ver. Sesli kitabın yapay sesle okunduğunu, Arapça metinlerin okunmadığını söyle.

## Klasik eser tercümesi (Şâmile hattı)

Kullanıcı bir klasik eseri (kırk hadis, metin, risâle, şerhten bölüm) tercümesiyle birlikte basmak isterse:

**Tercümenin üslubu** (sabit kalıplar, köşeli/yuvarlak parantez düzeni, terimler, şahit şiir, kıraat, kişi ve hadis gösterimi, dipnot türleri) `klasik-tercume` skill'indedir; tercümeye başlamadan onu da oku. Aşağıdaki adımlar Şâmile ve dizgi tarafıdır.


1. **Metni Şâmile'den al.** `shamela_find` ile eseri bul (book_queries'e eserin Arapça adı, keywords'e ilk cümlesinden kısa bir ifade); `shamela_open_many` ile sayfaları sırayla aç. Arapçayı **harfi harfine** kopyala: düzeltme, tamamlama, ezberden ekleme yok. Aynı eserin birden çok neşri varsa birini seç ve bütün kitapta onda kal (harekeli neşir okunaklıdır, ama dizgi hatası varsa harekesizi yeğle). Neşrin sayfa linklerini not et. Şâmile basılı neşrin kopyasıdır, ama muhakkikin sayfa altı notlarını, paragraf başlarının bir kısmını ve kimi noktalamayı düşürür. Neşrin taraması bulunuyorsa (ör. İnternet Arşivi) her bölümün sayfasını oradan da aç: şüpheli okuma, parantezli ibare ve paragraf başı oradan kesinleşir. Taramayı depoya koyma, bağlantısını yaz.
2. **Her birimi (hadis, fasıl, paragraf grubu) bir `::: paralel` kutusuna koy:** önce Arapça, `---`, sonra Türkçe. Kaynak: eser, numara ve neşrin sayfası (`Nevevî, *el-Erbaûn*, nr. 2 (Şâmile neşri, s. 48–51)`). Uzun birimlerde Arapça ve Türkçeyi **aynı sayıda paragrafa** böl; sayfaya sığmazsa betik paragraf çiftlerinden böler ve hiza korunur.
3. **Tercümeyi sen yap:** metne sadık, sade Türkçe; anlamı açmak için eklediğin kelimeleri köşeli ayraç içinde ver (`klasik-tercume` § 2); salavat ve tarziye kısaltmalarla (`{sav}` `{ra}` `{rama}` …). Terimleri `{lugat:kelime|anlam}` ile Lügatçe'ye al. Rivayet bilgisini ("Buhârî ve Müslim rivayet etti") müellifin cümlesi olarak tercüme et, kendinden hüküm ekleme.
4. **Tercümeyi şerhle sına.** Zor ifadeleri (iki anlamlı zamir, nadir kelime, kalıplaşmış terim, îrabı tartışmalı yer) eserin şerhlerinde ara (`shamela_find`, `book_queries` ile şerhin adı; kırk hadis için İbn Dakîk el-Îd, İbn Receb, Nevevî'nin Müslim şerhi). Şerh tercümeni düzeltiyorsa düzelt; birden çok yorum varsa lafza bağlı kal ve yorumları **sahibine nispetle** dipnotta (`[^id]`, Türkçe yüzde) ver. Kitabın yanına `tercume-notlari.md` yaz: her ifade için seçilen tercüme, şârihin açıklaması (Şâmile sayfa linkiyle), karar ve değişiklik tablosu. Şerhte olmayanı yazma, kendi tercihini hüküm gibi sunma.
5. **Künye:** `yazar:` müellif, `cevirmen:` kullanıcı verdiyse; `kunye_ek:` içine Arapça metnin neşri ve "Türkçe tercüme yapay zekâ yardımıyla hazırlanmıştır; yayımlanmadan önce bir uzman tarafından gözden geçirilmelidir." satırı; `telif:` alanına uygun bir metin (klasik metin kamu malıdır; müellife telif yazılmaz). Ön kısma kısa bir "Bu kitapçık hakkında" (hangi neşir, nasıl tercüme edildi) koy; müellif hakkında kaynaksız bilgi yazma.
6. `yap kitap.md --kapak --kitapcik`, sonra `dene kitap.md`; resimlerde her iki dilli açılımın Türkçesiyle Arapçasının karşı karşıya durduğunu gör (`yap` çıktısında `not: iki dilli düzen: …` satırı). `kaynaklar` raporu iki dilli kutuları da listeler.
7. Teslimde `tercume-notlari.md`'yi de ver; tercümenin uzman kontrolünden geçmesi gerektiğini açıkça söyle.

Hazır örnek (Nevevî, el-Erbaûn, ilk beş hadis, şerhle sınanmış dipnotlarıyla): `assets/sablon/iki-dilli.md`; yeni kitabı bundan başlatabilirsin.

**Ağır metin** (akaid, kelâm, fıkıh, usûl, mantık, belâgat matnı, şerh ya da hâşiye) ise ayrıca `references/agir-metin.md`'yi oku ve kademeli yöntemi uygula: tahlil (zamir, îrab, terim, tercih kalıbı, iktibas), sonra lafzî tercüme, sonra Türkçeleştirme, şerhle sınama, `kitap.py tahlil`, en son tek bir bağımsız denetim ajanı. Künyede `sozluk: [kelam, fikih, …]` alanı ilgili terim sözlüklerini seçer (tefsir, i'rab ve kıraat içeren metinde `tefsir` ile `belagat`). Bu sözlükler taslaktır; kullanıcının düzeltmeleri kitap klasöründeki `sozluk.yaml`'a işlenir. Emin olmadığın her yere `{tereddut:…}` koy; bu not baskıda görünmez. Teslimde tereddüt sayısını söyle. Örnek: `ornek-cikti/agir-metin/`. Okuyucu metni takip etmekte zorlanacaksa her iki dilli bölümün ardına `::: izah Başlık` … `:::` bölgesi ekle. Bu bölge tek sütunda ve ayrı görünümle dizilir. Şablonu sabittir: Ne yapıyor? / Akış / Kilit kavramlar / Neden önemli? Her görüş sahibine nispet edilir; kaynaksız okuma "bize göre" diye işaretlenir. Ayrıntısı `agir-metin.md` § İzah katmanı'nda. Örnek: `ornek-cikti/mustasfa/`. İzahlı kitapta `agir-metin.md` § Kontrol noktaları'nı da uygula:
- **Kaynak defteri:** Her atfın Arapça cümlesi ve linki `kaynak-defteri.yaml`'a yazılır. Nakil ise asıl söyleyen de yazılır. Atıf yapılan her eser `# Kaynakça`'da da bulunur; `denetle` eksik kalanları sayar. Defter yazılınca ve teslimden önce `mukabele` çalıştırılır.
- **Müellife nispet:** `tahlil` raporundaki "İzahta müellife nispet" satırlarına tek tek bakılır.
- **Uzman onayı:** Künyeye `uzman_onayi: gerekli` yazılır. Onaysız kısım varken çıktılar TASLAK işaretli çıkar. Onayı yalnız kullanıcı, uzmanın adını vererek bildirirse `kitap.py onay --kaydet` ile yaz; kendi denetimini onay sayma. Uzman yoksa onay uydurma: künyeye `uzman_onayi: yok` yaz, künyede ve "Hakkında" metninde uzmanın bakmadığını açıkça söyle, tereddütleri okuyucuya görünen iki okumalı notlara çevir.

## İçerik kuralları (vazgeçilmez)

Bu kurallar kitabın güvenilirliği içindir; okuyucu basılı kitaptaki âyet ve hadisi kaynak kabul eder.

- **Âyetin Arapçasını asla elle yazma.** `::: ayet 98:5` ya da satır içinde `{ayet:2:255}` yaz; Arapça metin Medine Mushafı (KFGQPC Hafs) hattıyla otomatik gelir. Âyetin bir kısmı gerekiyorsa kelime aralığı ver: `{ayet:67:2@5-8}`. Kaynak metinde zaten Arapça varsa kutuya koyabilirsin; betik onu Mushaf metniyle karşılaştırır, uymazsa hata verir.
- **Meal:** kitapta meal varsa onu yaz (yazarın/mütercimin meali korunur). Yoksa kutuyu boş bırak; künyedeki `meal:` otomatik eklenir ve künyeye "Âyet mealleri: …" satırı düşer. Kullanıcı meal belirtmediyse Diyanet'te kal; yorumu tartışmalı meallere (ozturk, yuksel) ancak kullanıcı isterse geç.
- **Okunuş:** âyet okunuşunu elle yazma; `okunus` seçeneği yayımlanmış çeviriyazıyı getirir. Hadis ve dua okunuşu (`Okunuşu:` satırı) kaynaktaki Arapçadan dikkatle yazılır ve kullanıcıya gözden geçirmesi söylenir.
- **Hadis:** Arapça metni ezberden yazma. Şâmile aracı (`shamela_find`) ya da güvenilir bir kaynaktan bul, kaynağını (kitap, bab, numara) aynen yaz. Bulamazsan Arapçayı koyma, Türkçesini kaynağıyla ver (denetim bunu `•` olarak hatırlatır). **Kaynaksız hadis kutusu derlenmez.** Sıhhat hükmü (sahih, hasen, zayıf) ancak kaynakta yazıyorsa ve kimin hükmü olduğuyla birlikte verilir. Uydurma ya da kaynağı bulunamayan söz hadis diye yazılmaz.
- **Âlim sözü ve alıntı:** sözü söyleyene, kaynağı nakledene göre ver (`::: soz Fudayl b. İyâz | İbn Receb, Câmiu'l-ulûm, I, 72`). Kaynağı doğrulanamayan söz "rivayet edilir" diye bile kitaba girmez; kullanıcıya bildirilir. Bu, kitabı biz yazarkendir. Kullanıcının verdiği metni dizerken metin değişmez: kaynağı doğrulanamayan söz ya da hadis düz metinde kalır, kutuya alınmaz, baskıdan önce kullanıcıya listeyle bildirilir.
- **Salavat ve dualar** elle değil kısaltma ile: `{sav}` `{as}` `{ra}` `{rha}` `{ram}` `{rama}` `{rh}` `{cc}`. Hepsi künyedeki `saygi_bicimi`'ne göre aynı biçimde basılır (s.a.v. / açık yazım / ﷺ).
- **Yazım birliği:** bir kelime kitap boyunca tek türlü yazılır (Buhârî/Buhari, Kur'ân/Kuran karışmaz); denetim karışanları listeler. Kullanıcının metnini aktarıyorsan onun tercihi esastır.
- Kitaba kaynakta olmayan âyet, hadis, tarih, sayı ekleme. Yazdırma işinde (konu verilip kitap istendiğinde) her nakli kaynağıyla yaz.

## Boy ve cilt

Künyede `boyut:` ve `cilt:` adıyla yazılır (büyük-küçük harf, Türkçe karakter, "boy" eki fark etmez: `Cep boy`, `roman`, `normal kitap boyu` hepsi olur). Tam liste: `kitap.py boylar`.

| Kullanıcı ne der | `boyut:` | Ölçü (cm) |
|---|---|---|
| dua kitapçığı, cüz boy, minik | `mini` | 10 × 14 |
| cep boy, cep kitabı | `cep` | 11 × 17 |
| küçük boy | `kucuk` | 12.5 × 19.5 |
| normal / roman / standart kitap boyu | `roman` | 13.5 × 21 |
| geniş roman | `genis` | 14 × 21 |
| A5 | `a5` | 14.8 × 21 |
| orta boy, ilmî / akademik, şerh | `orta` | 16 × 24 |
| ders kitabı boyu | `ders` | 17 × 24 |
| büyük boy, albüm | `buyuk` | 19.5 × 27.5 |
| başka ölçü | `14x20`, `140x200mm` | |

| Kullanıcı ne der | `cilt:` | Etkisi |
|---|---|---|
| karton kapak, normal cilt, amerikan cilt | `amerikan` | Varsayılan. Sırtlı açık kapak. |
| iplik dikişli, dikişli karton | `iplik` | Sayfa sayısı 16'nın katına tamamlanır. |
| ciltli, sert kapak, mukavva, bez/deri cilt, lüks | `sert` | 16'nın katı; kapak mukavva kaplama ölçüsünde (katlama payı, oluk, sırt mukavvası); `somiz: evet` ile şömiz de üretilir. |
| tel dikiş, zımbalı, broşür, kitapçık | `tel` | 4'ün katı, sırtsız kapak; 64 sayfadan kalınsa uyarır. |
| spiral | `spiral` | İç kenara 8 mm delik payı; ön ve arka kapak ayrı sayfa. |

Cilt türü iç kenar boşluğunu (cilt payı) kendiliğinden ayarlar; `kenar:` yazılırsa elle verilen değer geçerlidir. Matbaa sırt ya da sert kapak ölçüsü verirse `sirt_ek`, `oluk`, `katlama_payi`, `mukavva` ile eşitle. Kâğıt, sırt hesabı, forma ve matbaaya teslim listesi için `references/baski-rehberi.md`.

## Sorun çıkarsa

- `✗ … Mushaf metniyle uyuşmuyor`: kutudaki Arapçayı sil, atıf yeterli; ya da doğru âyet numarasını yaz.
- `yedek yazı tipine düşen karakterler`: metin yazı tipinde olmayan bir işaret (ör. ❖, ✦) kullanılmış; çıkar ya da `* * *` ayracını kullan.
- `✗ kayıp dipnot` ya da `✗ dipnot sırası bozuk`: metindeki işaretin notu sayfa altında yok ya da yeri karışık. Yazımdan değil, PDF'i dizen WeasyPrint'in hatasındandır; bilinen hatalarını `scripts/ik/dipnot.py` giderir, yalnız 70 sürümünde. Özette `dipnot düzeltmesi uygulanmadı` notu varsa `pip install weasyprint==70.0` ile o sürümü kur. Yoksa künyeye `dipnot_ayni_sayfada: evet` yazıp yeniden derle.
- `✗ taşan dipnot`: not tek başına sayfa altına (sayfanın %60'ı) sığmıyor. WeasyPrint notu sayfalara bölmez: notu kısalt ya da bir kısmını metne al.
- Âyet indirilemiyorsa (ağ yok): `.onbellek/ayetler.json` başka bir kitaptan kopyalanabilir; yoksa kullanıcıya bildir, Arapçayı elle yazma.
- Word'de içindekiler/dizin boş görünürse: Word'de Ctrl+A, F9 (LibreOffice: Araçlar › Güncelle › Tümünü Güncelle).
- Görünüşe bakmak için kesin hatalara rağmen derlemek: `yap … --zorla` (bu çıktı teslim edilmez).
