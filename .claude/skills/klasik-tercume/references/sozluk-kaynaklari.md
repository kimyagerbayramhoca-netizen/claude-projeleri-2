# Sözlük ve terim kaynakları

Kullanıcının kuralı (2026-12-29): kelimenin anlamı günlük Arapçadan ya da hafızadan değil, aşağıdaki kitaplardan alınır. Bütün tercüme ve kitap işlerinde geçerlidir; Lügatçe tanımları da (`{lugat:…}`) buna girer.

## Hangi soruya hangi kitap

| Soru | Esas alınan | Yardımcı |
|---|---|---|
| Kelimenin kökü ve klasik anlamı nedir? | İbn Manzûr, *Lisânü'l-Arab*; Râgıb el-İsfahânî, *el-Müfredât* | Zebîdî, *Tâcü'l-arûs* |
| Bu ilimde terim olarak ne demektir? | Seyyid Şerîf el-Cürcânî, *et-Ta'rîfât*; Tehânevî, *Keşşâfü ıstılâhâti'l-fünûn* | Ebü'l-Bekā el-Kefevî, *el-Külliyyât* (yakın anlamlı iki terimin farkı) |
| Türkçede ne denir? | Mütercim Âsım Efendi, *Kâmûs Tercümesi*; TDV İslâm Ansiklopedisi (DİA) | `islami-kitap/assets/sozluk/*.yaml`, kitabın `sozluk.yaml`'ı |

Kelime Kur'ân'da geçiyorsa *el-Müfredât* ile başla. Müellif terimi kendisi tanımlıyorsa ya da şârihi açıklıyorsa **o tanım esastır**; sözlük onu sınar, yerine geçmez.

## Nerede bulunur (2026-12-29'da hepsi denendi)

| Eser | Şâmile kimliği | Sayfa → kimlik | Müellifin vefatı |
|---|---|---|---|
| *Lisânü'l-Arab* (Dâru Sâdır, 15 cilt) | 1687 | arama ile | 711 |
| *el-Müfredât* (thk. Dâvûdî) | 23636 | sayfa − 18 | 502 (tartışmalı) |
| *Tâcü'l-arûs* (Kuveyt, 40 cilt) | 7030 | arama ile | 1205 |
| *et-Ta'rîfât* (Dârü'l-Kütübi'l-İlmiyye, 1403/1983) | 7312 | sayfa − 5 | 816 |
| *Keşşâfü ıstılâhâti'l-fünûn* (thk. Ali Dahrûc, 2 cilt) | 2573 | sayfa + 43 ya da 44 | 1158'den sonra |
| *el-Külliyyât* (thk. Dervîş–Mısrî, Risâle) | 7037 | sayfa − 14 | 1094 |
| *el-Kāmûsü'l-muhît* (Risâle), *Kâmûs Tercümesi*'nin aslı | 7283 | sayfa − 24 | 817 |

Şâmile'de: `shamela_find_scoped`, `book_ids: [2573]`, `query` tanımdan beklenen kısa söz ("الأزلي ما لا يكون مسبوقا بالعدم"). Tek kelime aratma, sonuç dağılır.

**Kâmûs Tercümesi** (TYEK, haz. Mustafa Koç – Eyyüp Tanrıverdi, 6 cilt; I. cilt İstanbul 2013). Şâmile'de yoktur:

```bash
A=.claude/skills/klasik-tercume/scripts/kamus_ara.py
python3 -I $A firkat                     # madde başı, neşirdeki okunuşuyla
python3 -I $A --metin "akâ'idde"         # madde içinde geçen söz
python3 -I $A --resim "I, 407"           # sayfanın görüntüsü; alıntı buna bakılarak yazılır
```

Kitap kelimenin **son harfine** göre dizilidir (`ذهب` bâ babında, I. ciltte). Türkçesi XIX. yüzyıl Osmanlıcasıdır: içindeki karşılıklardan bugün yaşayanı seç, cümleyi kopyalama.

**DİA:** Site otomatik erişime kapalıdır (403); zorlama. `WebSearch`'e `allowed_domains: ["islamansiklopedisi.org.tr"]` ver: maddenin adını, yazımını ve kısa tarifini gösterir. Bu, terimin bugünkü yerleşik adını ve yazımını seçmeye yeter. Maddenin kendisi açılıp okunmadan DİA'ya atıf yapılmaz.

## Karar sırası

1. **Metin ve şerh.** Müellif kelimeyi nasıl kullanıyor?
2. **Kök anlam.** Terim anlamı kökle nasıl bağlanıyor? Kökle açıklanamayan karşılık çoğu zaman yanlıştır.
3. **Terim anlamı, o ilme göre.** Cürcânî ve Tehânevî aynı kelimeyi ilim ilim açıklar ("وعند المتكلمين", "وفي اصطلاح الفقهاء"). Metnin ilmine ait olanı al: `عدل` nahivde, fıkıhta ve kelâmda ayrı terimdir.
4. **Zaman.** Cürcânî (816) ve Tehânevî (1158'den sonra) erken müelliflerden asırlarca sonradır. İlk dört asırdan bir metinde terim henüz o anlama yerleşmemiş olabilir; tanımı metnin kendisiyle ve *Lisân*'daki eski kullanımla sına.
5. **Türkçesi.** Türkçede yerleşmiş terim (DİA'da madde başı ise) öyle kalır: mezhep, fırka, imâmet. Yerleşmemişse *Kâmûs Tercümesi*'nin verdiği Türkçe kelimelerden yaşayanı seç.
6. **Kaydet.** Karşılık kitabın `sozluk.yaml`'ına, dayanağı `kaynak:` alanına yazılır ve kitap boyunca değişmez. Lügatçe tanımının dayanağı kaynak defterine ya da `tercume-notlari.md`'ye yazılır.
7. **Kaynaklar ayrılıyorsa** birini sessizce seçme: anlamı değiştiren yerde iki açıklamayı sahipleriyle dipnotta ver ya da `{tereddut:…}` koy.

## Örnek: `الأزلي`

| Kaynak | Ne diyor |
|---|---|
| *et-Ta'rîfât*, 17 | "ما لا يكون مسبوقًا بالعدم" (öncesinde yokluk bulunmayan) |
| *Keşşâfü ıstılâhâti'l-fünûn*, I, 143 | *el-ezel*: "دوام الوجود في الماضي كما أنّ الأبد دوامه في المستقبل"; *el-ezelî*'de Cürcânî'yi aynen aktarır |
| *Kâmûs Tercümesi*, V, 4326 | "Kıdem ma'nâsınadır ki şey'in evvel ve ibtidâsı olmamaktan … 'ibârettir" |
| Lügatçeye yazılan | **ezelî:** Başlangıcı olmayan, öncesinde yokluk bulunmayan |

## Alıntı ve künye

- Sözlük cilt, sayfa ve madde ile gösterilir: İbn Manzûr, *Lisânü'l-Arab*, X, 300 ("فرق"). *Kâmûs Tercümesi* basılı sayfa numarasıyla: Mütercim Âsım, *Kâmûs Tercümesi*, I, 407.
- *Kâmûs Tercümesi* neşri ve DİA telif altındadır. Metinleri depoya konmaz, toplu kopyalanmaz; kısa alıntı künyesiyle verilir.
- Şâmile'de dizgi hatası olabilir. Tanım basılacaksa ve kelime şüpheliyse ikinci bir kitapta (çoğu tanım Cürcânî'den Tehânevî'ye aynen geçer) ya da basılı nüshada doğrula.
