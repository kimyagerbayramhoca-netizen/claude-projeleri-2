---
name: tyt-ayt-kimya-kitabi
description: >-
  TYT, AYT, 9 ve 10. sınıf için kimya konu anlatımı kitabı ve soru bankası (Kimya Rotası) hazırlar, matbaaya hazır PDF çıkarır. Konu anlatımı: duraklar, Talim, akıl haritası özeti, 3B sayfası, mini sınav, çark. Soru bankası: durak testi, bağlam temelli soru, sarmal test, deneme, cevap anahtarı, çözüm; tek doğru şık ve hesap denetimi. 2028 YKS'nin yeni programı, hesap sınırları, 180 çıkmış sorunun yeri, ÖSYM'nin soru mantığı ve 17 soru şablonu, dört kitabın sayfa planı içindedir. Öğretmen ve siyah beyaz nüsha, CMYK, ön kontrol, forma, sırt, kapak. Kullanıcı TYT, AYT, YKS, kimya kitabı, konu anlatımı, soru bankası, test, yeni nesil soru, soru şablonu, ÖSYM tarzı soru, deneme, fasikül, akıl haritası, çıkmış soru, 3B gözlük, çark, matbaa, CMYK, kapak, forma ya da ISBN dediğinde; "bu konudan test yaz", "bu üniteyi bastıracağım", "bu konudan kaç soru çıktı", "yeni programda bu hesap var mı", "matbaa bu dosyayı kabul eder mi" gibi isteklerde skill'in adını anmasa da bunu kullan.
---

# Kimya Rotası: konu anlatımı ve soru bankası

Amaç: öğrencinin anlayacağı kadar sade, sınava uygun, matbaanın geri çevirmeyeceği kadar düzgün kitap. Dört kural her işte geçerlidir:

1. **İçerik doğrudur.** Her sayı ve cevap kodla yeniden hesaplanır; kimyasal gerçek ve günlük değer kaynaktan doğrulanır. Emin olunmayan değer kitaba girmez; "doğrulanamadı" gibi bir işaret de sayfaya yazılmaz, onun yerine değer değiştirilir.
2. **Programın sınırı aşılmaz.** TYT ve AYT kitapları 2028 YKS'nin yeni programına göredir. Soru ya da sayfa yazmadan önce durağın kartı okunur (`plan.py TYT 9.4`).
3. **Konu özeti akıl haritasıdır.** Düz metin özet yazılmaz.
4. **Metin ve soru bizimdir.** ÖSYM, MEB ve yayınevi metninden cümle, soru, şık ya da sayı seti alınmaz. Ünite bitince `ozgunluk.py` ile taranır (`soru-yazimi.md`, "Telif"). **YGS ve LYS'ye hiç bakılmaz** (kullanıcının kuralı): ne kaynak olarak, ne çıkmış soru sayımında, ne özgünlük taramasında. Çıkmış soru, 2018'den bu yana TYT ve AYT'dir.

`$S` bu skill'in klasörüdür, `$K` kitabın açıldığı çalışma klasörü. İkisi de tam yolla yazılır ve her yeni kabukta yeniden verilir; o zaman komutun nerede çalıştırıldığı önemli değildir.

## Hangi iş, hangi belge

| İş | Oku |
|---|---|
| **TYT ya da AYT konu anlatımı:** ünite açma, sayfa sırası | `references/uniteye-ekleme.md` "TYT ve AYT ünitesi", `references/sayfa-tarifleri.md` |
| Talim, 3B sayfası, çark, Sınav Radarı, mini sınav, harita sayfası | `references/bes-yenilik.md` |
| **TYT ya da AYT soru bankası:** test, bağlam testi, sarmal, deneme, çözüm sayfaları | `references/soru-bankasi.md` |
| **Hangi soru kurulacak:** ÖSYM'nin soru mantığı, 17 şablon ve iskeletleri, yanlış şık yolları, konuya göre şablon, test reçetesi (soru yazılacaksa **hep** okunur) | `references/osym-sablonlari.md` |
| Soru ve çözüm yazma kuralları (iki kitapta ortak; soru yazılacaksa **hep** okunur) | `references/soru-yazimi.md` |
| Konu listesi, yeni programda ne değişti, 2027 ile 2028 farkı, ÖSYM listesi çıkınca ne yapılır | `references/kapsam.md` |
| Hangi konudan kaç soru çıktı, yeni yılın kitapçığını ekleme | `references/cikmis-sorular.md` |
| **9 ya da 10. sınıf ünitesi:** ek sayfa koyma, yeni ünite açma | `references/uniteye-ekleme.md`, `references/bes-yenilik.md` |
| **ÖSYM ölçüsünde sayfa** (21 × 27 cm, 5 mm pay, Arial 9 punto, üç boyutlu CMYK çizim): dizgi, tablo, grafik ölçüleri | `references/osym-dizgi.md` |
| Akıl haritası ve öteki görseller | `references/gorsel-ve-akil-haritasi.md` |
| Fasikül ya da tek yapraklık ders notu (Kimya Rotası tasarımı istenmiyorsa) | `references/sayfa-tarifleri.md` "Sade sayfayı dizmek" |
| Yalnız baskı: CMYK, taşma, matbaanın geri çevirdiği dosya | `references/baski.md` |
| Kapak, künye, ISBN | `references/kapak-ve-kunye.md` |
| Betikler en son nasıl sonuç verdi, ne denenmedi | `references/deneme-sonuclari.md` |

Yalnız o iş için gereken dosyayı aç; hepsini birden okuma.

Kimya dışındaki derslerin (fizik, biyoloji, matematik, Türkçe …) konu planı ve soru şablonları burada değil, `osym-soru-sablonlari` skill'indedir.

## Başlamadan önce

Depoda `CLAUDE.md`, işin `IS.md` dosyası ya da `kitap/PROJE-DURUMU.md` varsa önce onlara uy; bu skill'le çelişirse onlar geçerlidir. Bir ayrık vardır: kitap dalından `$K` içine inen `CLAUDE.md` 9 ve 10. sınıf ders kitabı için yazıldı. "Yalnızca ders kitabı kapsamında kal" satırı TYT ve AYT işini bağlamaz; onay, telif, uydurma bilgi, ajan sayısı ve gizlilik kuralları bağlar.

Aşağıdakileri kullanıcıdan ya da matbaadan öğren. Yanıt yoksa varsayılanla ilerle ve teslimde hangi varsayımı yaptığını söyle; eksik bilgi yüzünden işi durdurma.

| Bilgi | Varsayılan | Neden önemli |
|---|---|---|
| Sınav ve yıl | 2028 YKS; 9 ve 10. sınıf TYT, 11 ve 12. sınıf AYT | ÖSYM 2028 listesini yayımlamadı; 2027 istenirse konular değişir (`kapsam.md`) |
| Kitap boyu | 210 × 270 mm (kullanıcı, 30 Aralık 2026); hazır iki ünite hâlâ 210 × 297 mm | Sonradan değişirse bütün sayfalar yeniden dizilir (`osym-dizgi.md`) |
| Kâğıt | Kuşe (`--kagit kuse`) | Renk profili ve mürekkep sınırı kâğıda bağlıdır |
| Cilt | Tutkal, 16'lık forma | Sırt genişliğini ve boş sayfa sayısını belirler |
| Matbaanın istediği dosya | PDF/X-4, CMYK, yeni düzende 5 mm taşma (A4 ünitelerde 3 mm) | Bazı matbaalar başka standart ister |

**Onay kapıları.** Kitap büyük iştir; yanlış yönde giden bir ünite günlerce emek kaybıdır. Sıra: örnek ünite → kullanıcı beğenince sıradaki ünite → ünite dalgası ve birleşik kitap için ayrı onay. Kullanıcı yalnız örnek istediyse yalnız örneği yap. Hazır 9 ve 10. sınıf ünitelerine ek koymak da ayrı onay ister.

## Kitabı açma

Kitabın kendisi başka daldadır: 9 ve 10. sınıf üniteleri, ortak kod (`kitap/yerel-ortak`, `render.js`) ve `kitap/PROJE-DURUMU.md` yalnız `claude/max-file-upload-limit-62wc8f` dalında durur (yaklaşık 630 MB, ana dalla ortak geçmişi yok, birleştirilmez). O dalı bu depoya çekme; betik gerekeni ayrı bir klasöre birkaç saniyede açar, ekleri de kopyalar:

```bash
bash $S/scripts/kitap_dali.sh $K                                  # yalnız ortak kod (soru bankasına yeter)
bash $S/scripts/kitap_dali.sh $K 10-sinif-yerel/02-mol-kavrami    # ayrıca hazır ünite
```

Kod kuralı: ortak dosyalara (`stil.css`, `kur_ortak.py`, `render.js`, `uc_boyut.py`) dokunulmaz. Yeni özellik `$S/kitap-eki/` altında ayrı modül olur; onu çağırmayan ünitenin çıktısı değişmez.

## Dört kitabın planı

Sayfa, test ve soru sayıları, sayfa numaraları ve süreler elle yazılmaz; plan kurallardan hesaplar.

```bash
python3 $S/scripts/plan.py            # dört kitabın özeti
python3 $S/scripts/plan.py TYT        # üniteler, duraklar, hangisi hazır
python3 $S/scripts/plan.py TYT 9      # ünite kartı: iki kitaptaki sayfalar, testler
python3 $S/scripts/plan.py TYT 9.4    # durak kartı: ne işlenir, hesap sınırı, sınavda ne çıktı, testin karışımı
```

**Numara iki kitapta ortaktır:** konu anlatımının 9.4 durağını bitiren öğrenci soru bankasında Test 9.4'ü açar; test de altında konu anlatımının sayfasını yazar. Bu yüzden durak adını ya da sırasını tek kitapta değiştirme.

## Konu anlatımı hattı

Tasarım Kimya Rotası'dır: yöresel tur, karakterler, akçe; köşeyi katlama yalnız 9 ve 10. sınıftadır (TYT ve AYT'de 31 Aralık 2026'da kalktı, yanıtlar sayfadaki soruların altında). Kullanıcı sade tasarımı geri çevirdi. En yakın **hazır üniteden** başlanır; sıfırdan sayfa çizmeye girişme, önce hazır parçaya bak.

1. Durak kartlarını ve hazır üniteyi yan yana oku: fazlayı, eksiği yaz (`kapsam.md`).
2. Üniteyi kur (`uniteye-ekleme.md`): hazır ünite kopyalanır, ekleri `ek_kur.py` koyar, sonra sayfalar plan sırasına alınır: açılış → duraklar → 3B → boş ve dolu harita → bağlam örneği → mini sınav.
3. Durak iki sayfadır: solda anlatım, sağda Talim. Sık çıkan ya da yeni konunun durağı dört sayfadır: üç sayfa anlatım ve örnek, sonra Talim. Hangisinin kaç sayfa olduğu kartta yazar.
4. Soruları ve eklerin yazılarını yaz (`osym-sablonlari.md`, `soru-yazimi.md`, `bes-yenilik.md`).
5. Denetle, göster (aşağıda "Denetim").

9 ve 10. sınıf ünitelerinde sıra değişmez; ekleri tek komut koyar: `python3 $S/scripts/ek_kur.py <ünite klasörü>`.

## Soru bankası hattı

```bash
python3 $S/scripts/sb_kur.py $K TYT 9          # ünite açılır: açılış, testler, bağlam, sarmal; sorular ÖRNEK gelir
python3 $S/scripts/plan.py TYT 9.4             # yazmadan önce durak kartı
bash $S/scripts/nushalar.sh $K/kitap/tyt-soru/09-mol-kavrami
```

1. Durak kartını oku, on iki satırlık soru planı yap (her satırda şablon ve düğüm: `osym-sablonlari.md`), sonra `uretec/testler/9-4.json` dosyasını yaz. Sayfayı sen dizmezsin: betik soruların boyunu ölçer, sütunlara dağıtır, çözümleri kitabın sonunda toplar.
2. Sıra: durak testleri → bağlam testi → sarmal → açılıştaki hatırlatma haritası (`uretec/harita.json`; ÖRNEK gelir, üstüne yazılır). Denemeler (`TYT deneme`) ve kitabın sonu (`TYT son`) üniteler bitince gelir.
3. Test sayfası sınav gibi sade durur; oyun ögesi eklenmez.

Dosya biçimi, iletiler ve kitap sonu `soru-bankasi.md` içindedir.

## Denetim

Dördü de gerekir, çünkü her biri ötekinin göremediğini görür:

1. **Betik.** Yazarken `bash $S/scripts/nushalar.sh <ünite>` (birkaç saniye). Soru bankasında `testler` satırı her testin durumunu ayrı yazar; yalnız bir testi yazdıysan ötekilerin ÖRNEK kalması onu kusurlu yapmaz. Teslimden önce hedef klasörle: öğrenci, öğretmen, siyah beyaz ve matbaa (CMYK) nüshaları çıkar; taşma, üst üste binme, hesap, tek doğru şık ve ön kontrol denetlenir. `HATA` satırı, tutması gerekirken **tutmayan** koşuldur; çıkış kodu 2 ise teslim edilmez. Soru türlerinin sınavdakine ne kadar yakın olduğunu `python3 $S/scripts/sablon_say.py <ünite ya da kitap>` yazar (her soruda `"sablon"` numarası ister). `bak` satırı kusur değildir ama okunur: siyah beyazda renkli kalan öğe, "mavi ok" gibi renge bağlı söz, 5,5 puntodan küçük çizim yazısı (`gri_bak.js`), yarı boş sütun.
2. **Bağımsız çözüm.** Soruları anahtarı görmeyen bir ajana (`opus-danisman`) çözdür; cevapsız metni ve cevapları kapatılmış sayfaları `node $S/scripts/danisman_paketi.js <klasör> <ünite>` hazırlar. Betik iki anlama gelen kökü, eksik kabulü, gerçek dışı sayıyı göremez. İstenecek liste `soru-yazimi.md` "Doğrulama" bölümündedir. Ajan başlatamıyorsan bu adımı yapılmış sayma: kendi çözümün bağımsız değildir, teslimde "bağımsız çözüm yapılmadı" de. Uzman nüshasında çözenler ChatGPT ve Claude'dur (kullanıcı, 1 Ocak 2027): soruları gizli depodaki `kimya-rotasi/denetim/arac/anahtarsiz.py` anahtarsız metne çevirir, harfleri `karsilastir_yanit.py` karşılaştırır; ChatGPT'ye yalnız bu metin gider.
3. **Göz.** Sayfaları 900 piksellik JPEG'e küçült, 4–5 sayfalık parçalarla bir ajana baktır, en çok 15 satır rapor iste. Aralarına siyah beyaz nüshadan 4–6 sayfa kat: soluk piktogram ve kaybolan ok ucu yalnız orada görülür. Bulguyu kendin de doğrula; ajanın her bulgusu kusur değildir. Büyük görseller bağlamı doldurur.
4. **Özgünlük.** `python3 $S/scripts/ozgunluk.py <ünite> … --kaynak <ÖSYM ve MEB metinleri>`: birebir söz dizisi, yakın anlatım, aynı sayı takımı, kendi sorularımızda yinelenen olay.

Cevabı değişen ya da yeniden yazılan soru dördünden de yeniden geçer.

## Akıl haritası

```bash
python3 $S/scripts/akil_haritasi.py harita.json -o harita.pdf                # dolu
python3 $S/scripts/akil_haritasi.py harita.json -o harita-bos.pdf --bosluklu # öğrenci dolduracak
```

Komutlar tek başına harita içindir: `$S/assets/akil-haritasi-ornek.json` dosyasını kopyalayıp içeriğini değiştir. **Ünitede** bunlar gerekmez; harita `uretec/harita.json` dosyasından üniteyle birlikte çizilir (konu anlatımında önce boş, sonra dolu; soru bankasının açılışında dolu). İyi harita: 5–7 dal, dal başına 2–5 düğüm, düğüm başına tek düşünce; cümle değil anahtar ifade. Öğrencinin hatırlaması gereken yer `[[...]]` içine alınır. Yazı taşarsa, çakışırsa ya da font bozulursa çıkış kodu 2 olur: yazıyı küçültme, ifadeyi kısalt ya da konuyu ikiye böl.

## Baskı zinciri

**TYT ve AYT kitapları InDesign, Illustrator ve Photoshop'tan geçer** (kullanıcı, 1 Ocak 2027). Hat gizli depodadır: `kimya-rotasi/sablonlar/adobe/kitap.sh`; baskı PDF'i InDesign'dan alınır, aşağıdaki CMYK çevirisi onlara uygulanmaz. Aşağısı 9 ve 10. sınıf üniteleri ve A4 nüshalar içindir; `on_kontrol.py` ve sırt hesabı ikisinde de kullanılır.

`nushalar.sh` bir ünitenin CMYK nüshasını ve ön kontrolünü kendisi yapar. Aşağıdaki komutlar birleşik kitap, kapak ve dışarıdan gelen dosya içindir.

```bash
bash $S/scripts/araclari_kur.sh                                     # oturum başına bir kez
python3 $S/scripts/baskiya_hazirla.py ic-baski.pdf -o ic-cmyk.pdf --baslik "Kitap adı" --kagit kuse
python3 $S/scripts/on_kontrol.py ic-cmyk.pdf --boy 210x297 --kat 16
python3 $S/scripts/sirt_forma.py 272 --gramaj 80 --hacim 1.25        # sırt ve forma
python3 $S/scripts/kapak_yap.py kapak.json -o kapak.pdf --sirt 14.2 --png kapak.png     # sırt: bir önceki komutun sonucu
python3 $S/scripts/baskiya_hazirla.py kapak.pdf -o kapak-cmyk.pdf --baslik "Kitap adı, kapak"
```

- Ön kontrolde **HATA** varken dosyayı matbaaya hazır diye teslim etme. **UYARI** satırlarını kullanıcıya sade dille aktar.
- `kapak-ornek.json` dosyası `$S/assets/` içindedir. ISBN alınmadan barkod alanı boş kalır.
- PDF/X-4 etiketi eklenir ama bağımsız bir doğrulayıcıyla sınanmaz. Matbaadan kendi ön kontrolünü yapmasını iste ve bunu teslimde söyle.
- Baskıdan önce matbaadan renkli prova istemeyi öner; ekrandaki renk kâğıttaki renk değildir.

**Baskıda sorun çıkaran şeyler:**

- Değişken font, emoji ve CSS `filter` PDF'te Type 3 font ya da düşük çözünürlüklü resim üretir. Statik TTF kullan (`$S/fontlar`).
- SVG'de konturlu yazı kullanma; yazıyı açık zemine koy.
- Gövde yazısı saf siyah (#000) olsun. Üç dört mürekkeple basılan küçük yazı, kalıplar kayınca bulanıklaşır.
- → ↓ ↑ δ α Δ Σ ↔ ✓ ★ işaretlerini kalın yazıda kullanma; şekille çiz. Fontta yoksa başka font araya girer.
- Zemin rengi ve resim kesim çizgisinin 3 mm dışına uzansın; yazı kesimden en az 5 mm içeride dursun.

## Dışarıya giden içerik

- Çalışma deposu herkese açıktır: sorular, cevaplar, sayfa metni ve PDF depoya konmaz, kullanıcıya dosya olarak gönderilir. Depoya yalnız araç ve plan girer.
- Dışarıdaki tasarım hizmetlerine içerik gönderme; kullanıcı açıkça isterse gönder.
- Poster, infografik ya da kapak çizimi gerekiyorsa ve skill listesinde `gorsel-studyo` varsa onu yükle. Akıl haritası yine bu skill'in betiğiyle yapılır: boş nüsha, font ve baskı denetimi buradadır.

## Teslim

- İç sayfalar: öğrenci nüshası ve matbaa için CMYK PDF, ön kontrol sonucu
- Öğretmen nüshası; soru bankasında cevap anahtarı ve çözümler
- Kitap bitiyorsa kapak CMYK PDF (sırt genişliği matbaanın kâğıdına göre)
- Mesajda kısaca: yapılan varsayımlar, neyin nasıl denendiği, neyin denenmediği, matbaaya sorulacaklar (`references/baski.md` sonunda)
- Depoda `teslim-kontrolu` skill'i varsa satışa giden dosya önce o kapıdan geçer
