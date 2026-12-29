# Ek sayfaları üniteye koyma

Talim, 3B sayfası, Sınav Radarı, mini sınav ve çarkın **içerik** kuralları `bes-yenilik.md` içindedir. Burada yalnız nereye ve nasıl konduğu yazar.

| Ünite | Yol |
|---|---|
| Hazır 9 ve 10. sınıf ünitesi (11 tane) | 1. adımdan başla. Kullanıcıdan **ayrı onay** ister; 9/03 deneme baskısının sonucunu bekler |
| Yeni 9 ya da 10. sınıf ünitesi | Önce iskeleti üret (aşağıda), sonra 2. adım |
| TYT, AYT | Konusu en yakın hazır ünitenin kopyasından başlar (aşağıda) |

## Adımlar

Bütün komutlar tam yolla çalışır; hangi klasörde olduğun önemli değildir. Üç değişkeni her yeni kabukta yeniden yaz:

```bash
S=/tam/yol/.claude/skills/tyt-ayt-kimya-kitabi          # bu skill
K=/tam/yol/kimya                                        # kitabın açılacağı klasör; bu deponun dışında
U=$K/kitap/9-sinif-yerel/04-periyodik-tablo             # ünite
```

**1. Kitabı aç.** Yalnız gereken dosyalar iner, birkaç saniye sürer. Aynı klasörle yeniden çalıştırınca ünite ekler.

```bash
bash $S/scripts/kitap_dali.sh $K 9-sinif-yerel/04-periyodik-tablo
```

**2. Sayfaları yerleştir.** Ünite başına **bir kez** çalışır; seçenekleri aynı satıra yaz. Betik şablonu, `kur.py` ve `dogrula.py` dosyalarını kendisi düzenler, soruları ÖRNEK olarak açar.

```bash
python3 $S/scripts/ek_kur.py $U
```

| Seçenek | Ne zaman |
|---|---|
| (yok) | Talim, 3B sayfası, mini sınav; gerekirse Notlar sayfası |
| `--cark` | Kitabın **son** ünitesi: 9'da 9/10, 10'da 10/06, TYT ve AYT'de son ünite. Çark yaprağı da girer |
| `--yok 3b` | İstenmeyen ek: `talim`, `3b`, `mini`; birden çoksa `--yok talim,3b` |
| `--kod 9.3.1` | Mini sınavdaki radar kutusunun konusu. Hazır ünitelerde kendiliğinden yazılır; yenilerde kodu `python3 $S/kitap-eki/radar.py` listesinden bul |

**3. Soruları yaz.** `$U/uretec/` içindeki `talim.json`, `uc_sayfa.json`, `mini_sinav.json` (kurallar `bes-yenilik.md`, alanların tam listesi modüllerin başında). Başlıkları, üst satırı ve radar ipucunu da kendin yaz. Bir sayfa bitince onun `"taslak": true` satırını sil. İşaret ya da tek bir ÖRNEK sözü kaldıkça denetim hata verir; örnek soru basılamaz. Konu sayfalarındaki radar kutularını da koy: `{{radar|10.1.2|ipucu}}`.

**4. Kur ve denetle.** İlk satır yazarken (birkaç saniye), ikincisi teslimden önce (öğrenci, öğretmen, siyah beyaz, matbaa CMYK nüshaları):

```bash
bash $S/scripts/nushalar.sh $U
bash $S/scripts/nushalar.sh $U <hedef klasör> [dosya adı]
```

`HATA` satırı, tutması gerekirken **tutmayan** koşulu yazar. `BİLGİ` satırı kusur değildir. "s.5 (kimlik 17)": basılan numara 5, json'daki ve şablondaki numara 17. Sorular da böyle anılır: "S17-1" 17 kimlikli Talim'in 1. sorusu, "MS-5" mini sınavın 5. sorusudur.

| İleti | Ne yapılır |
|---|---|
| `kutu taşması [kose-ic …]`, `neden kutusundan taşıyor` | Ters yazılı neden kutusu dolu. Nedenleri kısalt: iki sütunda yedişer satır, satır yaklaşık 45 karakter |
| `talim satırları skor şeridine … biniyor`, `alan dışı` | Kökleri kısalt, resmi küçült. Yazıyı küçültme |
| `dönüş adresi … YOK` | `"baslik"` anlatım sayfasındaki bir başlığın aynısı olur; başka söz için `"ara"` ekle |
| `dayanak sözü … YOK` | Sözü sayfadan aynen al, en az 8 harf |
| `hiçbir şey hesaplamıyor` | Veriden hesapla ya da `"dayanak"` yaz |
| `3B sayfası yarı boş` | Resmi büyüt (`"en"`, `"yuk"`) ya da bir kart ekle |
| `birlikte okunan iki sayfa …` (bilgi) | Ünitenin çift sayfası ayrılmış: araya giren tek sayfayı sona al |

**5. Betiğin göremediği iki şey.**
- **Sorular:** cevap anahtarını görmeyen bir danışman ajana (`opus-danisman`) çözdür. Soruları cevapsız, düz metin olarak ver; cevap dizisini ve yalnız sorunlu maddeleri iste. `ELLE` satırlarındaki sözlü bilgileri de ona sor. İki anlama gelen kökü, işlem yapmadan elenen şıkkı ve sözlükle itiraz edilebilecek sözcüğü ancak böyle görürsün.
- **Görüntü:** sayfaları 900 piksele küçültüp bir yardımcı ajana baktır, kısa metin raporu iste. Üst üste binen süs, sayısı tutmayan tanecik, soluk yazı ancak böyle görülür.

## Numara kimliktir

Şablondaki `sN`, sayfanın **kimliğidir** ve hiç değişmez; basılan numara sayfanın **sırasıdır**. Araya giren sayfa, kullanılmamış bir numara alır (15 sayfalık ünitede ilk ek `s16`). Altbilgi, "s. 12'ye dön" göndermeleri, harita etiketleri ve durak tablosu sıradan hesaplanır (`sayfa_duzeni.py`). Bu yüzden:

- Var olan hiçbir numarayı elle değiştirme.
- Json dosyalarındaki sayfa numaraları da kimliktir: `"dayanak": [2, "…"]` 2 kimlikli sayfadır, 2. sırada basılan değil.
- `meta.json > sayfa_sayisi` ünitenin kendi sayfa sayısıdır, değişmez. Kitabı birleştiren betik sayfaları `unite.html`'den sayar.

## Sayfa sırası

`1 · (durak + talim) çiftleri · ünitenin öteki sayfaları · 3B · mini sınav`. Çark yalnız kitabın son ünitesinde, en sonda. Betiğin verdiği sıra:

| Ünite | Durak + talim | Öteki sayfalar | 3B | Mini sınav | Son ünitede |
|---|---|---|---|---|---|
| 5 duraklı (15 sayfa) | 2–11 | 12–20 | 21 | 22–23 | 24 Notlar, 25–26 çark |
| 6 duraklı (16 sayfa) | 2–13 | 14–22 | 23 | 24–25 | 26 Notlar, 27–28 çark |
| 9/03 (26 sayfa) | araya girmez | 1–26 | var (8–9) | 28–29, önünde Notlar | 30 Notlar, 31–32 çark |

| Sayfa | Yeri | Neden |
|---|---|---|
| Talim | sağ (tek), anlatımının hemen arkası | Anlatımla karşı karşıya durur |
| Mini sınav | sol (çift) başlar | Çevirmeden çözülür |
| Çarkın ön yüzü | sağ (tek) | Yaprak kesilir; arka yüz hemen ardındaki sayfadır |
| Katla sayfası, köşesi katlanan sayfa | sağ (tek), arkası hemen ardındaki sayfa | Araya sayfa girerse katlama bozulur |
| Büyük İmtihan 1/2 ve 2/2 | karşı karşıya | Ayrılırsa denetim `BİLGİ` satırı yazar |

3B sayfası bu yüzden sondadır: ünitenin ortasına konan tek sayfa, arkasındaki çiftleri ayırır.

## Akçe

- **9 ve 10. sınıf:** Talim bonustur (`"akce": 0`). Ünitenin toplamı, unvan eşikleri ve final sayfası değişmez (ortak çizim yalnız 1400 ve 1600 toplamı tanır).
- **TYT, AYT:** Talim'in 50 akçesi durağın payının içindedir (150 = anlatım 100 + talim 50). Toplam yine değişmez.
- 3B, mini sınav ve çark akçe vermez.

## Yeni 9 ya da 10. sınıf ünitesi

```bash
python3 $K/kitap/yerel-ortak/yeni_unite.py 9-sinif-yerel 06-<kisa-ad> --yol 6 --rota "Rota Adı" --unite "Ünite Adı" --durak 5
```

4, 5 ya da 6 durakla kurulur, 1600 akçelik düzen hazır gelir; bütün sayfa türleri örnek içerikle doludur. Sonra `ek_kur.py`. Durak sayısı tekse iskeletin "Bir bakışta" bonus sayfasını betik ünitenin sonuna alır, böylece Katla sağ sayfada kalır.

**Mühürlerin altına yolun adını yaz.** Yazılmazsa "YANLIŞ" ve "DOĞRU" mühürlerinin altında "VAN GÖLÜ TURU" basılır; betik de uyarır. `uretec/kur.py` dosyasında `u = KO.Unite(…)` satırından sonra:

```python
from cizim import sus as U  # noqa: E402        (dosyada yoksa)
u.yer_tutucu("muhur", lambda tur, boy="": U.muhur(u.yeni("mh"), tur, alt="MADEN YOLU I"))
```

Ad en çok 14 harf olsun. Daha uzunsa uçları ortadaki yazıya değer; 10/05'in `kur.py` dosyasındaki `muhur` işlevi gibi harf aralığını daralt.

Talim'in cevapları betikle gelen düzende aynı sayfada ters yazılıdır (`"cevap": "ters"`). Kullanıcının sevdiği **katlanan köşe** için arkadaki durak sayfasının sol alt 64 × 64 mm'sini boş bırak, `"cevap"` satırını sil, sayfaları şöyle yaz: `{{talim|17}}{{alt|17|kose-on}}` ve arkasında `{{talim-kose|17}}{{alt|3|kose-arka}}`.

## TYT ve AYT ünitesi

- `yeni_unite.py` yalnız 9 ve 10'u bilir. TYT/AYT ünitesi konusu en yakın hazır ünitenin kopyasıdır (`kitap/tyt-yerel/02-mol-kavrami`); `meta.json` içinde `"sinif": "TYT"` ya da `"AYT"`. Hazır ünitede ne eksik, ne fazla: `kapsam.md`.
- Kopya **bütün sayfalarıyla** duruyorsa `ek_kur.py` çalışır; AYT'de mini sınavı 13 soru, 4 sayfa kurar.
- Sayfalar tek tek yazılıyorsa (örnek: TYT Mol Kavramı) ekler elle konur ve `sayfa_duzeni.bagla` **çağrılmaz**, çünkü eksik sayfalı üniteyi baştan numaralar. Uzun yer adı varsa yalnız `sayfa_duzeni.serit(u)`.
- `{{rota-haritasi}}` "TYT" ile hata verir; haritayı `{{sahne|…}}` ile çiz.

## Elle eklemek

Betik yalnız hiç ek konmamış ünitede çalışır. Sonradan tek ek koymak ya da tek tek yazılan ünite için aynı işi elle yap; her modülün başında kendi satırları yazar.

`uretec/kur.py`: yeni kimlikler `u` kurulmadan önce, `bagla` satırları hemen sonra:

```python
SAYFA.update({17: ("1. durak · <b>Yer</b>", "1. durak · Talim", 7)})   # üst şerit · altbilgi · akçe çubuğu %: ARDINDAN gelen sayfanınki, sonda 100
SIMDI.update({17: 0})                                                  # ilerleme noktası: kendi durağınınki
u = KO.Unite(__file__, SAYFA, SIMDI)
import sayfa_duzeni, talim, uc_sayfa, radar, mini_sinav, cark  # noqa: E402
sayfa_duzeni.bagla(u)          # hep ilk
talim.bagla(u); uc_sayfa.bagla(u); radar.bagla(u); mini_sinav.bagla(u); cark.bagla(u)      # radar, mini sınavdan önce
```

`uretec/sablon.html`: kullanılanların stili `</head>`'den hemen önce, sayfalar yerlerine:

```html
{{talim-stil}}{{uc-stil}}{{radar-stil}}{{mini-stil}}{{cark-stil}}{{notlar-stil}}
<section class="sayfa s17">{{zemin}}{{hud|17}}{{cini}}{{talim|17}}{{alt|17}}</section>
<section class="sayfa s18 uc-sayfa">{{zemin}}{{hud|18}}{{cini}}{{uc-sayfa|18}}{{alt|18}}</section>
<section class="sayfa s19">{{zemin}}{{hud|19}}{{cini}}{{mini-sinav|19}}{{alt|19}}</section>
<section class="sayfa s21 notlar-sayfa">{{zemin}}{{hud|21}}{{cini}}{{notlar}}{{alt|21}}</section>
<section class="sayfa s22 cark-sayfa">{{zemin}}{{cark-hud|22}}{{cini}}{{cark-on}}{{alt|22}}</section>
<section class="sayfa s23 cark-sayfa">{{zemin}}{{cark-hud|23}}{{cini}}{{cark-arka}}{{alt|23}}</section>
```

`uretec/dogrula.py`: ünitenin kendi sayımları ek sayfaları görmesin, ekler en sonda denetlensin. Yalnız kullandığın modülleri yaz; json dosyası olmayan ek denetimi durdurur.

```python
html = sayfa_duzeni.eksiz(sayfa_oku(__file__))        # ünitenin kendi satırı; SABLON okunuyorsa o da eksiz(...) içine
…
ek_html = sayfa_oku(__file__)                         # D.sonuc() satırından önce
sayfa_duzeni.denetle(ek_html); talim.denetle(__file__, ek_html); uc_sayfa.denetle(__file__, ek_html)
radar.denetle(ek_html); mini_sinav.denetle(__file__, ek_html); cark.denetle(ek_html)
```

Bilinen iki ayrıklık: 10/02 `unite.html`'i `open(HTML)` ile kendisi açar; 9/04 bir satırda basılan numaraları elle yazar (`B = sayfa_duzeni.basili(…)` ile çevrilir). İkisini de `ek_kur.py` halleder.

## Hazır ünitelerde bilinen kusurlar

29 Aralık 2026'da kitap dalında düzeltilenler: sayfadan taşan üst şerit (11 ünite), 9/03'te üst üste binen iki kart ve elle yazılmış "sık sorulur" kutuları, 10/05 s. 2'deki iyon sayısı, 9/05 ve 10/05'te mühürlerin altındaki yanlış yol adı, 9/03 s. 2 ve s. 4'te harf kapatan balon uçları. Bu yüzden hazır ünitelerin `kur.py` dosyasında `sayfa_duzeni.serit(u)`, 9/03'te ayrıca `radar.bagla(u)` satırı var. `ek_kur.py` bunları kendi satırlarıyla değiştirir; ekleri elle koyuyorsan sen de sil, `sayfa_duzeni.bagla(u)` şeridi zaten sığdırır.

Duranlar (düzeltmek kullanıcının iznine bağlı):

- **9/01, 9/03 ve 10/01:** mührün altındaki uzun yol adının uçları ortadaki "YANLIŞ" ya da "DOĞRU" yazısına hafifçe değiyor. Çözümü 10/05'teki gibi dar harf aralığı.
- **Ortak `stil.css`:** resimli romandaki balonun ok ucu yazıya yakınsa harfi kapatır; 9/03'te ünitenin kendi stilinde giderildi (`.pano .konus::after { z-index: -1; }`). Resimli roman konan yeni ünitede aynı satır gerekir.
