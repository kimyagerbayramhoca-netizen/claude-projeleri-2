---
name: tyt-ayt-kimya-kitabi
description: >-
  TYT, AYT, 9 ve 10. sınıf kimya konu anlatımı kitabı (Kimya Rotası), fasikülü ya da tek konu hazırlar ve matbaaya hazır PDF çıkarır: konu anlatımı, akıl haritası özeti (dolu ve boşluklu), Talim (karşı sayfa alıştırması), süreli mini sınav, çıkmış soru sayımı (Sınav Radarı), gözlükle bakılan 3B sayfası, kesilen mol ve element çarkı; öğretmen ve siyah beyaz nüsha, CMYK çevrimi, baskı ön kontrolü, sırt, forma, kapak. Kullanıcı TYT, AYT, YKS, kimya kitabı, Kimya Rotası, konu anlatımı, fasikül, konu özeti, akıl haritası, deneme, mini sınav, çıkmış soru, 3B gözlük, çark, matbaa, CMYK, PDF/X, kapak, sırt, forma, künye ya da ISBN dediğinde; "bu üniteyi bastıracağım", "özetini harita yap", "bu konudan kaç soru çıktı", "matbaa bu dosyayı kabul eder mi" gibi isteklerde skill'in adını anmasa da bunu kullan.
---

# TYT / AYT kimya kitabı

Amaç: öğrencinin anlayacağı kadar sade, matbaanın geri çevirmeyeceği kadar düzgün konu anlatımı kitabı. İki kural her şeyin önündedir: **içerik doğru olur** (her sayı kodla hesaplanır) ve **konu özeti akıl haritasıdır** (düz metin özet yazılmaz).

`$S` bu skill'in klasörüdür. `S` tam yolla yazılır ve her yeni kabukta yeniden verilir; o zaman komutun çalıştırıldığı klasör önemli değildir. Sayfa, harita ve kapak yazı tipleri `$S/fontlar` içindedir.

**Kitabın kendisi başka daldadır:** 9 ve 10. sınıf üniteleri, ortak kod (`kitap/yerel-ortak`, `render.js`) ve `kitap/PROJE-DURUMU.md` yalnız `claude/max-file-upload-limit-62wc8f` dalında durur (yaklaşık 630 MB, ana dalla ortak geçmişi yok, birleştirilmez). `kitap/` ile başlayan bir yol gerekiyorsa o dalı bu depoya çekme; betik yalnız gereken üniteyi ayrı bir klasöre birkaç saniyede açar:

```bash
bash $S/scripts/kitap_dali.sh <klasör> 9-sinif-yerel/04-periyodik-tablo
```

## Hangi dosya ne zaman okunur

| İş | Oku |
|---|---|
| Konu seçimi, ünite planı, eksik konular | `references/kapsam.md` |
| Sayfa düzeni, konu akışı | `references/sayfa-tarifleri.md` |
| Ek sayfaları üniteye koyma (tek komut), sayfa sırası, akçe, yeni 9/10 ya da TYT/AYT ünitesi açma | `references/uniteye-ekleme.md` |
| Talim (karşı sayfa alıştırması), 3B sayfası, çark, Sınav Radarı, mini sınav: soruların ve yazıların kuralları | `references/bes-yenilik.md` |
| Hangi konudan kaç soru çıktı, yeni yılın kitapçığını sayıma ekleme | `references/cikmis-sorular.md` |
| Akıl haritası, öteki görseller | `references/gorsel-ve-akil-haritasi.md` |
| Soru ve çözüm yazımı | `references/soru-yazimi.md` |
| CMYK, taşma, matbaaya teslim | `references/baski.md` |
| Kapak, künye, ISBN | `references/kapak-ve-kunye.md` |
| Betikler en son nasıl sonuç verdi | `references/deneme-sonuclari.md` |

Yalnız o iş için gereken dosyayı aç; hepsini birden okuma.

## Başlamadan önce

Depoda `CLAUDE.md` ve `kitap/PROJE-DURUMU.md` varsa önce onlara uy; bu skill'le çelişirse onlar geçerlidir.

Şunları kullanıcıdan ya da matbaadan öğren. Yanıt yoksa varsayılanla ilerle ve teslimde hangi varsayımı yaptığını söyle; eksik bilgi yüzünden işi durdurma.

| Bilgi | Varsayılan | Neden önemli |
|---|---|---|
| Sınav (TYT/AYT), yıl, program | TYT, o yılın MEB kazanım belgesi ve ÖSYM kılavuzu (adresler `kapsam.md` içinde) | Konu listesi yıla göre değişir |
| Kitap boyu | 210×297 mm | Sonradan değişirse bütün sayfalar yeniden dizilir |
| Kâğıt | Kuşe (`--kagit kuse`) | Renk profili ve mürekkep sınırı kâğıda bağlıdır |
| Cilt | Tutkal, 16'lık forma | Sırt genişliğini ve boş sayfa sayısını belirler |
| Matbaanın istediği dosya | PDF/X-4, CMYK, 3 mm taşma | Bazı matbaalar başka standart ister |

## Onay kapıları

Kitap büyük iştir; yanlış yönde giden bir ünite günlerce emek kaybıdır. Bu yüzden:

1. Önce **tek konu** örneği yap: anlatım, örnek, akıl haritası, kısa test.
2. Kullanıcı beğenince **bir ünite** yap.
3. Ünite de onaylanınca ötekilere geç. Ünite dalgası ve birleşik kitap için ayrı onay al.

Kullanıcı yalnız örnek istediyse yalnız örneği yap.

## İş akışı

1. **Kapsam.** Konuyu `kapsam.md` haritasında bul. Depoda işlenmiş ünite varsa ondan başla, sıfırdan yazma.
2. **Plan.** Kazanımları, sayfa sırasını ve soru dağılımını tek sayfalık listeye yaz.
3. **Konu anlatımı.** `sayfa-tarifleri.md` sırasını izle. Metni kendin yaz; yayınevi ve ÖSYM metninden cümle, soru ya da sayı seti alma.
4. **Akıl haritası özeti.** Her konunun sonuna bir harita (aşağıda).
5. **Sorular.** `soru-yazimi.md` kuralları. Her sorunun çözümünü ve çeldirici nedenini yaz.
6. **Doğrulama.** Her sayıyı ve cevabı kodla yeniden hesapla. Yeni sayfanın yanına küçük bir `dogrula.py` koy: sayfanın HTML'sini okusun, her sayıyı hesaplasın, çizimdeki adetleri saysın, denetlenmeyen sayı kalırsa hata versin. Depodaki ünitelerde bu iş `uretec/dogrula.py` dosyasındadır.
7. **PDF ve ön kontrol.** Yazarken `bash $S/scripts/nushalar.sh <ünite klasörü>` birkaç saniyede kurar ve denetler. Teslimden önce `<hedef klasör>` da verilir: öğrenci, öğretmen, siyah beyaz ve matbaa (CMYK) nüshaları çıkar; taşma, üst üste binme, hesap ve baskı ön kontrolü çalışır. Kusur varsa çıkış kodu 2 olur ve satırını yazar.
8. **Kapak, sırt, forma** (aşağıda, "Baskı zinciri").
9. **Gözle kontrol.** Sayfaları 900 piksellik JPEG'e küçült, 4–5 sayfalık parçalarla bir ajana baktır, kısa metin raporu iste. Bilim, öğrencinin yanlış anlayacağı ifade, Türkçe ve çizim ayrı ayrı sorulur; betikler bunları göremez. Büyük görseller bağlamı doldurur.
10. **Teslim.** Dosyaları gönder; ne denendiğini ve ne denenmediğini açıkça söyle.

## Konu anlatımı sayfası

**Varsayılan tasarım Kimya Rotası'dır** (yöresel tur, karakterler, akçe, köşeyi katla). Kullanıcı sade tasarımı geri çevirdi. Yeni TYT ya da AYT sayfası kitap dalının çalışma kopyasında, hazır üniteden başlayarak yapılır: `uretec/sablon.html` + `meta.json` + `kur.py`, ortak kod `kitap/yerel-ortak/`. Yeni yazılan her durak iki sayfadır: solda anlatım, sağda Talim.

**Ek sayfalar** bütün kitaplarda ortaktır, kodu `$S/kitap-eki/` içindedir: Talim (her durak), 3B sayfası (ünitede bir), Sınav Radarı kutusu (gerçek sayım), mini sınav (ünite sonu), çark yaprağı (kitap sonu). Üniteye tek komut koyar, soruları örnek olarak açar; sen soruları yazarsın:

```bash
python3 $S/scripts/ek_kur.py <ünite klasörü>          # kitabın son ünitesinde --cark, istenmeyen ek için --yok 3b
```

Kurulum `references/uniteye-ekleme.md`, soru kuralları `references/bes-yenilik.md` içinde. Hazır 11 üniteye eklemek ayrı onay ister.

**Sade sayfa** yalnız kullanıcı isterse (Kimya Rotası dışındaki fasikül, tek yapraklık ders notu):

```bash
cp $S/assets/sayfa-iskelet.html sayfa-1.html      # köşeli ayraçları doldur, kullanmadığın bloğu sil
python3 $S/scripts/sayfa_yap.py sayfa-1.html -o sayfa-1.pdf --ekran sayfa-1-a4.pdf --png sayfa-1.png --baslik "Kitap adı"
```

Biçim `$S/assets/sayfa.css` dosyasından gelir; renkler akıl haritası ve kapakla aynıdır. Tek numara sağ, çift numara sol sayfadır, cilt payı kendiliğinden sırta geçer. `-o` kesim izli matbaa nüshasıdır, `--ekran` kullanıcıya gösterilecek izsiz nüshadır. Betik sayfayı tarayıcıda ölçer ve kalan boş yeri yazar. İçerik sığmazsa, yazı kutusundan taşar, üst üste biner ya da kesime yaklaşırsa, bir işaret yazı tipinde yoksa çıkış kodu 2 olur. O zaman yazıyı küçültme: metni kısalt ya da konuyu iki sayfaya böl. Dolu bir sayfada blokların arasında 4–5 mm boşluk kalmalı.

## Konu özeti = akıl haritası

```bash
python3 $S/scripts/akil_haritasi.py harita.json -o harita.pdf                # dolu
python3 $S/scripts/akil_haritasi.py harita.json -o harita-bos.pdf --bosluklu # öğrenci dolduracak
```

`$S/assets/akil-haritasi-ornek.json` dosyasını kopyalayıp içeriğini değiştir. Dolu ve boşluklu nüsha aynı yerleşimdedir; dolu harita cevap anahtarı olur. Betik gerçek tarayıcıyla ölçer: yazı taşarsa, çakışırsa ya da font bozulursa çıkış kodu 2 olur. Bu durumda yazıyı küçültmeye çalışma, ifadeleri kısalt ya da konuyu iki haritaya böl.

İyi harita: 5–7 dal, dal başına 2–5 düğüm, düğüm başına tek düşünce. Cümle değil anahtar ifade yaz. Öğrencinin hatırlaması gereken yeri `[[...]]` içine al.

## Baskı zinciri

```bash
bash $S/scripts/araclari_kur.sh                                     # oturum başına bir kez
python3 $S/scripts/baskiya_hazirla.py ic-baski.pdf -o ic-cmyk.pdf --baslik "Kitap adı" --kagit kuse
python3 $S/scripts/on_kontrol.py ic-cmyk.pdf --boy 210x297 --kat 16
python3 $S/scripts/sirt_forma.py 186 --gramaj 80 --hacim 1.25        # sırt ve forma
python3 $S/scripts/kapak_yap.py kapak.json -o kapak.pdf --sirt 10.2 --png kapak.png
python3 $S/scripts/baskiya_hazirla.py kapak.pdf -o kapak-cmyk.pdf --baslik "Kitap adı, kapak"
```

- Ön kontrolde **HATA** varken dosyayı matbaaya hazır diye teslim etme. **UYARI** satırlarını kullanıcıya sade dille aktar.
- `kapak-ornek.json` dosyası `$S/assets/` içindedir. ISBN alınmadan barkod alanı boş kalır.
- PDF/X-4 etiketi eklenir ama bağımsız bir doğrulayıcıyla sınanmaz. Matbaadan kendi ön kontrolünü yapmasını iste ve bunu teslimde söyle.
- Baskıdan önce matbaadan renkli prova istemeyi öner; ekrandaki renk kâğıttaki renk değildir.

## Görsel stüdyo skill'i

Skill listesinde `gorsel-studyo` varsa poster, infografik, kapak çizimi ve tanıtım görseli için onu yükle. Akıl haritasını ise bu skill'in betiğiyle yap, çünkü boşluklu nüsha, font ve baskı denetimi buradadır. Görsel stüdyo yoksa iş durmaz. Dışarıdaki tasarım hizmetlerine içerik gönderme; kullanıcı açıkça isterse gönder.

## Baskıda sorun çıkaran şeyler

- Değişken font, emoji ve CSS `filter` PDF'te Type 3 font ya da düşük çözünürlüklü resim üretir. Statik TTF kullan.
- SVG'de konturlu yazı kullanma; yazıyı açık zemine koy.
- Gövde yazısı saf siyah (#000) olsun. Üç dört mürekkeple basılan küçük yazı, kalıplar kayınca bulanıklaşır.
- → ↓ ↑ δ α Δ Σ ↔ ✓ ★ işaretlerini kalın yazıda kullanma; şekille çiz. Fontta yoksa başka font araya girer.
- Zemin rengi ve resim kesim çizgisinin 3 mm dışına uzansın; yazı kesimden en az 5 mm içeride dursun.

## Teslim listesi

- İç sayfalar CMYK PDF ve ön kontrol sonucu
- Kapak CMYK PDF (sırt genişliği matbaanın kâğıdına göre)
- Öğretmen nüshası ya da cevap anahtarı
- Yapılan varsayımlar ve matbaaya sorulacaklar (`references/baski.md` sonunda)
