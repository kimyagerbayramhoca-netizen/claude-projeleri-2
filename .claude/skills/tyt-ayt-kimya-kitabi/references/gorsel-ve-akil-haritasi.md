# Akıl haritası ve görseller

## Harita içeriği nasıl seçilir

1. Konunun ana başlıklarını dal yap (5–7 dal).
2. Her dala öğrencinin sınavda kullanacağı 2–5 bilgi koy: tanım, bağıntı, karşılaştırma, örnek.
3. "Sınavda dikkat" kutusuna en çok karıştırılan 2–3 noktayı yaz.
4. Boşlukları seç: hatırlanması gereken sözcük ya da sayı `[[...]]` içine girer. Düğüm başına en fazla bir boşluk; her şey boş olursa harita ipucu vermez. Boş bıraktığın sayı ya da bağıntı (`6,02·10^{23}`, `m / M`) haritanın başka yerinde açık yazmasın; betik yazanı bildirir. Genel sözcük (proton, mol) başka düğümde geçebilir.
5. Doğrula: sayıları kodla hesapla, terimlerin konu anlatımında geçtiğini `grep` ile denetle. Özet, anlatılmayan bilgi içermez.

## JSON alanları

- `ust`, `baslik`, `alt_not`
- `merkez`: `ad`, `alt`, `sekil` ("atom", simge adı ya da .svg yolu), `atom` (`p`, `n`, `katman`), `sekil_notu`, `formuller`
- `dallar`: 4–8 dal; her birinde `ad`, `simge`, `renk`, `dugumler` (1–6; `ad`, `not`, `alt`). Simge dalın konusunu göstersin: `atom`, `cekirdek`, `gosterim`, `katman`, `bag`, `ikiz`, `olusum`, `formul`, `beher`, `kavanoz`, `etiket`, `isaret`, `gozluk`, `grafik`, `merdiven`, `terazi`, `zaman`, `simsek`, `isi`, `mercek`, `yaprak`
- `dikkat`, `dikkat_baslik`

İşaretleme: `H_2O`, `Ca^{2+}`, `^{23}_{11}Na` (üst üste), `[[cevap]]` (boşluk), `~` (bölünmez aralık).
"Sınavda dikkat" yazısı küçük olduğu için oradaki boşluk kutuları betikte en az 21 × 5 mm yapılır.
Renkler: cini, nar, gece, safran, mor, zeytin, gul, toprak.

## Seçenekler

`--bosluklu` boşluklu nüsha · `--basliksiz` ünite sayfasına gömmek için · `--svg` vektör çıktı · `--png` önizleme · `--en 195 --boy 275` sayfa boyu (mm) · `--fontlar KLASÖR`.
Çıkış kodu 0 temiz, 1 girdi hatası, 2 sığmadı ya da çakıştı. Kod 2'de ifadeleri kısalt, dal sayısını azalt ya da konuyu ikiye böl.

## Baskı kuralları

- Yazılar açık zeminde ve siyah; konturlu yazı ve CSS `filter` yok.
- PDF'te Type 3 font sayısı 0 olmalı. Betik bunu kendisi denetler.
- Harita kitaba tek sayfa olarak girecekse taşmalı zemin isteme; beyaz zeminli harita kesimde sorun çıkarmaz.

## Öteki görseller

- Şema, düzenek ve grafik: vektör çiz (SVG). Yazı içeren görseli resim olarak koyma.
- Atom renkleri kitap dizisiyle aynıdır: H `#F3F5F8`, C `#3A3F4B`, N `#2B50B5`, O `#E2533D`, S `#F2C230`, Cl `#39A85A`, Na `#8E5BD0`, Mg `#5FC08A`, Ca `#9DB7C6`, He `#5ED3F3`, Fe `#D96B2B`, Cu `#C8743A`. Mavi atom azottur, başka atom mavi çizilmez.
- **Siyah beyaz nüsha:** dolgular açık griye döner, koyu çizgi koyu kalır. Dolguyla çizilip anlam taşıyan küçük parçaya sınıf ver, koyu basılır: ok ucuna `class="ok-uc"`, başka çizimin içine konan piktograma `ghs-ic`, güvenlik işaretine `isaret-ic`.
- Çizimdeki en küçük yazı basılınca 5,5 puntonun altına inmez. Öğrencinin birbirinden ayıracağı piktogram (alev ile çember üstü alev) en az 8 mm basılır.
- Harfle ya da sayıyla anılan parça (K, L, 1, 2) beyaz daire içinde yazılır ve hiçbir çizgiye değmez.
- Ölçü kabında hacim su yüzeyinin en alt noktasından okunur; çizimde o nokta çizgiye gelir.
- **Çizim de bilgidir:** doğa olayı ve aygıt gerçek biçimiyle çizilir, biçimi kaynaktan bakılır. Tropikal kasırgayı altından hortum inen bir bulut gibi çizmiştik; doğrusu, ortasında göz olan sarmal buluttur.
- Fotoğraf ya da resim: basılacağı boyda en az 300 ppi. Kaynağını ve kullanım iznini kaydet.
- Skill listesinde `gorsel-studyo` varsa poster, infografik ve kapak çizimi için yükle; çıktısını yine `baskiya_hazirla.py` ve `on_kontrol.py`'den geçir. Bu depoda henüz birlikte denenmedi.
- Gerçek kişi, cami, kilise ve manastır sahnesi oyun ögesi yapılmaz; logo kullanılmaz.
