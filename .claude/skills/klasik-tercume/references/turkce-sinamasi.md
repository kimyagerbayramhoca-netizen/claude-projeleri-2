# Türkçe sınaması: küçük kelimeler, zamirler, cümle

Tercüme bittikten sonra Arapçaya bakarak yapılan ikinci okumadır. Aradığı hatalar anlamı sessizce değiştirir: düşen bir "ancak", kime döndüğü belli olmayan bir "onu", yarım kalan bir karşılaştırma. "Yanlış → doğru" örnekleri Cessâs tercümesinde (*el-Fusûl*, haber bahsi) bulunup düzeltilen yerlerdir.

`kitap.py tahlil` bu hataların bir kısmını sayarak bulur (`islami-kitap/references/agir-metin.md` § Mekanik karşılaştırma). Kalanını okuyan bulur.

## 1. Anlam taşıyan küçük kelimeler düşmez

| Arapça | Türkçede kalması gereken | Örnek |
|---|---|---|
| `إنما`, `لا … إلا`, `ما … إلا` | ancak, yalnız, yalnızca, "…-den ibarettir" | "Senin zikrettiğin ise mecazdır" → "Senin zikrettiğin ise **ancak** mecazdır" |
| `قد` + muzâri | bazen, -ebilir, olur ki | `وقد يسهو الرجل`: "**bazen** bir adam yanılır" |
| `كل`, `جميع`, `سائر` / `بعض` / `أكثر` | bütün, her / bazı, bir kısmı / çoğu | "Bilgi bazı insanların haberiyle" → "Bilgi **yalnız bazı** insanların haberiyle" |
| `يجب` / `ينبغي` / `يجوز` / `يستحب` | vâciptir, gerekir / uygun olur / câizdir, mümkündür / müstehaptır | hüküm kipi ne ağırlaşır ne hafifler |
| `لا`, `لم`, `ليس`, `غير` | her olumsuzluk | çift olumsuzda biri düşerse anlam tersine döner |
| `أو` / `و`, `ثم` / `ف` | ya da / ve, sonra / bunun üzerine | "ya da" yerine "ve" yazılırsa şart ikiye katlanır |

**Hasrın yeri de anlamdır.** "Ancak" sınırladığı öğenin hemen önünde durur:
- "yalnızca bununla fetvâ vermiştir" (başka bir şeyle değil) ≠ "bununla yalnızca fetvâ vermiştir" (rivayet etmemiştir). Arapça `وَإِنَّمَا أَفْتَى بِهِ` ikincisini söyler.
- Cümle başındaki "Ancak, …" Türkçede "fakat" okunur. Hasr için cümlenin içine al ya da "…-den ibarettir", "olsa olsa" kullan.

## 2. Her zamir tek kişiye gider

Arapça zamir cinsiyeti, sayıyı, ikili kipi taşır; "o, onu, ona, onun, kendisi" taşımaz. Her zamirde sor: *Türkçe okuyan bunu son iki cümledeki başka birine bağlayabilir mi?* Bağlayabilirse:

1. Merciini köşeli ayraçla yaz: "Hükümdar **onu** sınayıp" → "Hükümdar **[Zerdüşt'ü]** sınayıp".
2. Aynı cümlede iki ayrı kişi varsa birini adla, ötekini zamirle ver; ikisine de "o" deme.
3. Cümleyi kurarak kurtar: "bu haberleri işittiğimiz hâlde bildirdikleri şeye dair" gibi.
4. İsim zamirden önce gelsin. Türkçede yan cümle başa geçince zamir ismi geçmiş olur.
5. Dipnot zamirle başlamaz. Okuyan dipnotu tek başına okur: neyden söz edildiği yazılır.
6. Merci tartışmalıysa birini seçip geçme: dipnotta öteki ihtimali söyle ya da `{tereddut:…}` koy.

Köşeli ek de ölçülüdür. Bir cümlede dörtten fazlası varsa cümle ekle ayakta duruyordur; yeniden kur.

## 3. Cümle

- **Bir cümle bir iş görür.** 45 kelimeyi geçen cümle ya iki cümle olur ya da iki nokta ve noktalı virgülle bölümlenir. Arapçadaki paragraf sınırı değişmez.
- **"-e gelince, o …"** çoğu kez gereksizdir: "söyleyene gelince, o şu iki şeyden birini söyler" → "söyleyen kimse ise şu iki şeyden birini söyler".
- **İsim-fiil zinciri** (-ması, -dığı, -masının) üçü geçerse çözülür: "bilmesi ve hükmetmesi gerekirdi" → "şöyle olması gerekirdi: Her dinleyen … bilmeli; … hükmetmeliydi".
- **Ek eksikliği:** "Efendisine kölesinin cinayeti haber verilip de onu azat eden efendi" → "Kölesinin cinayeti **kendisine** haber verilip de **köleyi** azat eden efendi".
- **Tamlama yanlışı:** "nübüvveti başkasına iddia etti" → "nübüvvetin başkasına ait olduğunu iddia etti".
- **Yarım cümle:** "Ta ki … indirinceye kadar." tek başına cümle değildir → "Bu, … indirinceye kadar böyle sürdü."
- **Çift bağlaç:** "çünkü … -dığı için", "ta ki … -inceye kadar", "sebebiyle … -den dolayı" birlikte kullanılmaz.
- **İngilizce ve Arapça gölgesi:** "onlar nezdinde ulaşmak", "üzerine hüküm vermek", "bir şekilde" gibi kalıplar Türkçesiyle değiştirilir ("onlara ulaşmak").

## 4. Dokunulmayacaklar

Tercüme kokusunu gidermek kaynağı düzeltmek değildir.

- Müellifin tekrarı, sert sözü, kapalı bıraktığı yer olduğu gibi kalır. Kapalılık dipnotla açılır.
- Terim sadeleşmez: illet "neden" olmaz, zâhir "görünen" olmaz (kitabın sözlüğü ne diyorsa o).
- Noktalı virgül, iki nokta, uzun çizgi ve "şöyle ki", "şu iki sebeple" gibi delil sırasını gösteren sözler klasik metinde yerindedir. "Yapay zekâ izi" diye silinmez. O listeler yalnız bizim yazdığımız düzyazı (izah, önsöz, arka kapak) için işe yarar: boş övgü, üçlü sıralama, "sadece … değil, aynı zamanda", her paragrafı özetle bitirme.
- Aracın ipucunu susturmak için doğru cümle bozulmaz. Bakıldı ve doğruysa `sozluk.yaml` → `karsilastirma_tamam` listesine yazılır.

## 5. Sıra

1. `kitap.py tahlil` → "Mekanik karşılaştırma": önce ✗, sonra ?.
2. Bölümü Arapçasıyla bir kez, yalnız Türkçesiyle bir kez oku. İkinci okumada takılınan her yer § 2 ya da § 3'tendir.
3. Düzeltmeleri eski/yeni çiftleri hâlinde listele ve uygulamadan önce Arapçayla karşılaştır. Düzeltmenin kendisi de yeni hata üretir: Cessâs'ta 58 düzeltmeden üçü yeni bir belirsizlik doğurdu; bağımsız okuma yakaladı.
4. Bağımsız denetçiye yalnız değişen paragrafları da okut (Arapça / eski / yeni yan yana).

## Kaynaklar

Bu sayfanın fikirleri şu açık depolardaki yöntemlerden süzüldü; metin ve kod alınmadı, kurallar bizim örneklerimizle yeniden yazıldı: [m4lcolmy/arabic-to-turkish](https://github.com/m4lcolmy/arabic-to-turkish) (zamir ve küçük kelime sınaması; lisans belirtilmemiş), [oguzhankayan/turkish-native](https://github.com/oguzhankayan/turkish-native) (MIT; çeviri kokusu), [saidsurucu/turkce-imla-skill](https://github.com/saidsurucu/turkce-imla-skill) (MIT; anlatım bozuklukları), [bushrabeg/turkce-humanizer](https://github.com/bushrabeg/turkce-humanizer) (MIT; düzyazıda yapay kalıplar), [Tasdax123/claude-fidelity-translator](https://github.com/Tasdax123/claude-fidelity-translator) (MIT; hüküm kipi, "kaynağı iyileştirme").
