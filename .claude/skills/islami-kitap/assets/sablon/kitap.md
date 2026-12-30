---
# ── Künye ── (boş bırakılan alanlar basılmaz)
baslik: "Niyet ve İhlâs"
alt_baslik: "Amellerin Ruhu Üzerine Kısa Bir Risâle"
yazar: "Örnek Yazar"
hazirlayan: ""
yayinevi: "Örnek Yayınları"
dizi: "Risâleler Dizisi"
yayin_no: "1"
sertifika: ""
matbaa: ""
isbn: ""
baski: "1. Baskı"
sehir: "İstanbul"
yil: 2026
ithaf: "Niyetini düzeltmek için yola çıkan herkese…"
acilis_sayfasi: evet    # ilk sayfa: besmele, niyet hadisi, ilim duası, Tâhâ duası (assets/acilis.md; kitaba özel için klasöre acilis.md)
acilis_yeri: ilk        # ilk (iç kapaktan önce) | kunye_sonrasi
besmele_sayfasi: evet   # açılış sayfası varken ayrıca basılmaz
icindekiler: evet

# ── Baskı ──
boyut: roman            # cep (11x17) · kucuk (12.5x19.5) · roman/normal (13.5x21) · a5 · orta (16x24)
                        # buyuk (19.5x27.5) … ya da ölçü: 14x20, 140x200mm  (tam liste: kitap.py boylar)
cilt: amerikan          # amerikan (karton kapak) · iplik (iplik dikişli karton) · sert (mukavva ciltli)
                        # tel (tel dikiş, ≤64 sf) · spiral — iç kenar boşluğu, forma ve kapak buna göre ayarlanır
tasma: 3                # kesim payı (mm); 0 = yok
kesim_isareti: evet
forma: 0                # 0 = cilt türüne göre (tel 4, iplik/sert 16); matbaa isterse 16 ya da 32
renk: siyah             # siyah (tek renk iç baskı) | renkli
dipnot_numara: bolum    # bolum | surekli | sayfa
# dipnot_ayni_sayfada: evet → not, işaretiyle aynı sayfada kalır (sayfa altı boşluğu biraz artabilir); yazılmazsa yalnız dipnot_numara: sayfa iken açıktır
kaynak_yeri: dipnot     # âyet/hadis/söz kaynakları: dipnot | kutu
meal: diyanet           # meali yazılmayan âyete otomatik meal: diyanet | elmalili | vakfi | ates | yildirim
                        # golpinarli | bulac | ozturk | yuksel | yok  (kutuya "| elmalili" yazılırsa o kutuya)
okunus: hayır           # evet → âyetlerin altına Türkçe okunuş (çeviriyazı); tek kutu için: ::: ayet 1:1 | okunuş
ayet_karekod: hayır     # evet → âyet kutularına tilâvet kare kodu (quran.com)
yazim: diyanet          # sûre adları: diyanet (Âl-i İmrân) | sade (Al-i Imran)
saygi_bicimi: kisaltma  # {sav} → (s.a.v.) | acik → (sallallâhu aleyhi ve sellem) | arapca → ﷺ

# ── Dış kapak (kitap.py kapak) ──
arka_kapak: "Niyet, amelin ruhudur. Bu küçük risâle, âyetler ve hadisler ışığında niyetin ve ihlâsın kulluk hayatındaki yerini sade bir dille anlatıyor."
kapak_desen: yildiz     # yildiz (hâtem) · sekizgen · gecme · yok — kapak zemininde geometrik desen
kapak_desen_alani: kenar  # kenar (yalnız çerçeve dışı bant) | tam
kagit_gramaj: 70
kagit_hacim: 1.25       # 1.0 ince kâğıt · 1.25 1. hamur · 1.5–2.0 kitap kâğıdı (enso, şamua)
kitapcik_kagit: a4      # yap --kitapcik: evde basılacak kitapçığın kâğıdı (a4 | letter | a3)
# sert kapakta:  mukavva: 2.5 · katlama_payi: 15 · oluk: 7 · somiz: hayır (evet → şömiz de üretilir)
---

== ÖN KISIM ==

# Önsöz

Hamd âlemlerin Rabbi olan Allah'a, salât ve selâm Peygamberimiz Hz. Muhammed'e {sav}, âline ve ashâbına olsun.

Bu risâle, kulluğun özünü oluşturan niyet ve {lugat:ihlâs|bir işi yalnız Allah rızâsı için yapmak} konusunu, okuyucuyu yormadan ve kaynaklara bağlı kalarak anlatmak için hazırlandı. Kur'ân-ı Kerîm, insanı {ayet:67:2@5-8} "hanginizin daha güzel amel yapacağını sınamak için" yaratıldığını haber verir.[^onsoz1]

[^onsoz1]: Mülk 67/2.

== ANA METİN ==

# BİRİNCİ BÖLÜM | Niyetin Anlamı ve Önemi

Niyet sözlükte "bir şeye yönelmek, kastetmek" demektir. Dinî bir terim olarak ise kişinin yaptığı işi Allah rızâsı için yapmaya kalben karar vermesidir. {{Niyet}}, amelin hem geçerliliğini hem de değerini belirler.

::: kavram Niyet
Kalbin bir işe, onu Allah'ın emrine uyarak ve O'nun rızâsını gözeterek yapmak üzere yönelmesi.
:::

## Hadislerde Niyet

İslâm âlimlerinin "dinin üçte biri" diye nitelediği meşhur hadis, Hz. Ömer {ra} tarafından rivayet edilmiştir.[^ahmed] İmam {{Buhârî}} *el-Câmiu's-sahîh*'ine bu hadisle başlar:

::: hadis Buhârî, "Bed'ü'l-vahy", 1
إِنَّمَا الْأَعْمَالُ بِالنِّيَّاتِ، وَإِنَّمَا لِكُلِّ امْرِئٍ مَا نَوَى، فَمَنْ كَانَتْ هِجْرَتُهُ إِلَى دُنْيَا يُصِيبُهَا، أَوْ إِلَى امْرَأَةٍ يَنْكِحُهَا، فَهِجْرَتُهُ إِلَى مَا هَاجَرَ إِلَيْهِ
"Ameller ancak niyetlere göredir. Herkese ancak niyet ettiği şey vardır. Kimin hicreti elde edeceği bir dünyalığa yahut evleneceği bir kadına ise onun hicreti de hicret ettiği şeyedir."
:::

[^ahmed]: İbn Receb, İmam Ahmed'den, İslâm'ın esaslarının üç hadise dayandığını nakleder: "Ameller niyetlere göredir", "Kim bizim bu işimizde ondan olmayan bir şey ihdas ederse o reddedilir" ve "Helâl de bellidir, haram da bellidir." Bk. İbn Receb, *Câmiu'l-ulûm ve'l-hikem*, I, 71.

Hadisteki "hicret" örneği, aynı görünen iki amelin niyete göre nasıl farklı değer kazandığını gösterir. Dışarıdan bakıldığında iki muhacir de aynı yolu yürür; fakat biri Allah ve Resûlü için, diğeri bir dünyalık için yürümektedir.

## Niyetin Ameldeki Yeri

Fıkıh âlimleri niyetin iki işlevini öne çıkarır:

1. İbâdeti âdetten ayırmak: Sadece aç kalmak oruç değildir; oruç, niyetle ibâdete dönüşür.
2. İbâdetleri birbirinden ayırmak: Farz namaz ile nâfile namaz, kaza orucu ile nezir orucu niyetle ayrılır.

| İş | Niyetsiz | Niyetle |
|---|---|---|
| Yemek yemek | Âdet | İbâdete güç kazanmak |
| Uyumak | Dinlenmek | Gece ibâdetine hazırlanmak |
| Çalışmak | Geçim | Helâl kazanç ve ailenin hakkı |

::: soz Abdullah b. Mübârek | İbn Receb, Câmiu'l-ulûm ve'l-hikem, I, 71
رُبَّ عَمَلٍ صَغِيرٍ تُعَظِّمُهُ النِّيَّةُ، وَرُبَّ عَمَلٍ كَبِيرٍ تُصَغِّرُهُ النِّيَّةُ
"Nice küçük amel vardır ki niyet onu büyütür; nice büyük amel vardır ki niyet onu küçültür."
:::

# İKİNCİ BÖLÜM | İhlâs: Ameli Yalnız Allah İçin Yapmak

{{İhlâs}}, ameli her türlü gösterişten arındırıp yalnız Allah rızâsına yöneltmektir. Kur'ân, dinin özünün bu olduğunu açıkça bildirir:

::: ayet 98:5
:::

Âlimler, kabul edilen amelin iki şartını bu âyetle birlikte zikreder: ihlâs ve sünnete uygunluk.[^fudayl]

[^fudayl]: Fudayl b. İyâz şöyle der:
    إِنَّ الْعَمَلَ إِذَا كَانَ خَالِصًا وَلَمْ يَكُنْ صَوَابًا لَمْ يُقْبَلْ، وَإِذَا كَانَ صَوَابًا وَلَمْ يَكُنْ خَالِصًا لَمْ يُقْبَلْ حَتَّى يَكُونَ خَالِصًا صَوَابًا
    "Amel hâlis olur da doğru olmazsa kabul edilmez; doğru olur da hâlis olmazsa yine kabul edilmez. Ta ki hem hâlis hem doğru olsun." Bk. İbn Receb, *Câmiu'l-ulûm ve'l-hikem*, I, 72.

## İhlâsı Koruyan Dua

Peygamberimiz {sav} dualarında Rabbinden hidâyet ve takvâ isterdi:

::: dua Hidâyet ve Takvâ Duası | Müslim, "Zikir", 72
اللَّهُمَّ إِنِّي أَسْأَلُكَ الْهُدَى وَالتُّقَى، وَالْعَفَافَ وَالْغِنَى
Okunuşu: Allâhümme innî es'elüke'l-hüdâ ve't-tükâ ve'l-afâfe ve'l-ginâ.
Anlamı: Allahım! Senden hidâyet, takvâ, iffet ve gönül zenginliği isterim.
:::

Kur'ân'ın öğrettiği şu dua da her işin başında okunabilir:

::: ayet 2:201
:::

* * *

::: siir Yunus Emre
Gelin tanış olalım || İşi kolay kılalım
Sevelim sevilelim || Dünya kimseye kalmaz
:::

== SON KISIM ==

# Kaynakça

- Buhârî, Muhammed b. İsmâîl, *el-Câmiu's-sahîh*.
- Müslim b. Haccâc, *el-Câmiu's-sahîh*.
- İbn Receb el-Hanbelî, *Câmiu'l-ulûm ve'l-hikem*, thk. Şuayb el-Arnaût – İbrâhim Bâceş.
