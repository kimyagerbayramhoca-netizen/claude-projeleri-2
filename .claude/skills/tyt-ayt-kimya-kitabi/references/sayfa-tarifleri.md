# Sayfa tarifleri (konu anlatımı)

Hangi sayfanın kitabın kaçıncı sayfasında durduğunu `plan.py TYT 9` yazar; ünitenin kuruluşu `uniteye-ekleme.md` içindedir. Burada her sayfada **ne olduğu** yazar. Soru bankasının sayfaları `soru-bankasi.md` içindedir.

## TYT ve AYT ünitesinin sayfaları

| Sıra | Sayfa | İçinde ne var | Sınır |
|---|---|---|---|
| 1 | Açılış, sol | Turun yolu ve haritası, ünitenin sorusu: gündelik bir olay | Uzun metin yok |
| 2 | Açılış, sağ | **"Hazır mısın?"** (aşağıda), Sınav Radarı, her durağın soru bankasındaki testi ve sayfası | Tek sayfa |
| 3 | Anlatım (durağın sol sayfası) | Tek fikir, bir çizim, bir çözümlü örnek, radar kutusu | En çok 3–4 hap kutusu; **Dikkat** (sık hata), **Tuzak!** (sınavda şaşırtan), **Püf** (kısa yol) |
| 4 | Talim (durağın sağ sayfası) | Soldaki bilgiyle çözülen 8 kısa soru, cevabı katlanan köşede | `bes-yenilik.md` |
| 5 | 3B sayfası | Gözlükle bakılan, ölçtüren ya da saydıran sayfa | Ünitede bir |
| 6 | **Boş harita**, arkasında **dolu harita** | Ünitenin tamamı tek sayfada | Boşu sağda, dolusu hemen arkasında |
| 7 | **Bağlam örneği** (aşağıda) | Bir bağlam ve ona bağlı soruların çözüm yolu | Tek sayfa |
| 8 | Mini sınav | TYT 7 soru 10 dakika, AYT 13 soru 30 dakika | Sol sayfada başlar |

Dört sayfalık durakta (sık çıkan ya da yeni konu) 3. sıra üç sayfa sürer: anlatım, örnekler, ikinci anlatım; Talim yine son sağ sayfadadır. Bir durakta 2–4 çözümlü örnek bulunur.

**Hazır mısın?** Ünitenin istediği ön bilgiyi yoklar: durak kartlarındaki "Ön bilgi sayılan" maddelerinden 4–6 kısa soru. Cevapları ters yazılıdır; her cevabın yanında, bilmeyenin döneceği ünite ya da durak yazar. Bu sayfa not vermez, akçe de vermez.

**Bağlam örneği.** MEB'in 2028 için yayımladığı soru biçimine hazırlar: önce ortak metin, sonra iki ya da üç soru ve her birinin çözüm yolu. Çözümde öğrenciye şu sıra gösterilir: soruyu oku, metinde dayandığı sözün altını çiz, kimya bilgisini ekle, hesapla. Metnin kuralları `soru-yazimi.md` "Bağlamlı soru" bölümündedir. Soru bankasındaki bağlam testinin metni burada kullanılmaz.

Bu iki sayfanın hazır tasarımı yoktur. İlk örnek ünitede çizilip onaya sunulur.

## 9 ve 10. sınıf ünitesinin sayfaları

Hazır ünitelerin düzeni geçerlidir: yola çıkış, duraklar, Hülasa (özet), yan yollar, iki sayfalık Büyük İmtihan, Üstad soruları, cevaplar, final. Eklerin yeri `uniteye-ekleme.md` "Sayfa sırası" bölümündedir. Sınıf kitabının soruları kendi içindedir; Talim'in basamakları Çırak, Kalfa, Usta'dır, Üstad adı yalnız Üstad soruları sayfasındadır.

## Anlatım kuralları

- Önce olay, sonra ad: öğrenci önce ne olduğunu görsün, terimi sonra öğrensin.
- Paragraf en fazla 4 satır. Bir terim ilk geçtiği yerde tanımlanır, sonra hep aynı sözcük kullanılır.
- Formül kartında her harfin ne olduğu ve birimi yazılır.
- Şekil metnin söylediğini gösterir; süs için şekil konmaz.
- İki yönlü bağıntıda (böl, çarp) örnek iki yönü de gösterir: biri işlemde, öteki sağlamada.
- "Sıra sende" örnekten en çok bir adım zordur. Sayılar elle kolay bölünür; miktar gerçekte de olabilir (10 mol su bir bardaktır) ve kodla denetlenir.
- TYT anlatımında ileri konuya girme; "AYT'de ayrıntısı var" notu yeter.

## Sade sayfayı dizmek (yalnız istenirse)

Kimya Rotası dışındaki fasikül ya da tek yapraklık ders notu içindir. İskelet; olay, anlatım, örnek ve "sıra sende" bloklarını hazır verir, betik dizer ve denetler:

```bash
cp $S/assets/sayfa-iskelet.html sayfa-1.html      # köşeli ayraçları doldur, kullanmadığın bloğu sil
python3 $S/scripts/sayfa_yap.py sayfa-1.html -o sayfa-1.pdf --ekran sayfa-1-a4.pdf --png sayfa-1.png --baslik "Kitap adı"
```

Biçim `$S/assets/sayfa.css` dosyasından gelir; renkler akıl haritası ve kapakla aynıdır. Tek numara sağ, çift numara sol sayfadır, cilt payı kendiliğinden sırta geçer. `-o` kesim izli matbaa nüshasıdır, `--ekran` kullanıcıya gösterilecek izsiz nüshadır. Betik sayfayı tarayıcıda ölçer ve kalan boş yeri yazar. İçerik sığmazsa, yazı kutusundan taşar, üst üste biner ya da kesime yaklaşırsa, bir işaret yazı tipinde yoksa çıkış kodu 2 olur. O zaman yazıyı küçültme: metni kısalt ya da konuyu iki sayfaya böl. Dolu bir sayfada blokların arasında 4–5 mm boşluk kalmalı.

| Blok | Ne için |
|---|---|
| `.iki`, `.dort` | İki ve dört eşit sütun; bütün bloklar aynı ızgaraya oturur |
| `.giris` | Konuyu açan olay, iki kısa paragraf |
| `.serit tam` | Kenardan kenara koyu bant; sayfanın akılda kalacak tek sayısı ya da bağıntısı |
| `dfn` | İlk kez tanımlanan terim (siyah, altı çizili) |
| `.formul`, `.yol`, `.ok` | Bağıntı, harflerin adı ve birimi, iki yönlü geçiş; ok aralığı kendisi doldurur, sola dönen `.ok.geri` |
| `.kutu` + `.dikkat`, `.tuzak`, `.puf` | Uyarı kutuları, sayfada en çok iki |
| `.ornek`, `.sira`, `.alan` | Çözümlü örnek, öğrencinin sırası, elle yazılacak satırlar |
| `.kesir`, `.n` | Kesir; satır sonunda bölünmeyecek sayı ve birim |

- 10–11 punto metni iki sütuna böl; sayfa boyunca uzanan satır zor okunur.
- 12 puntodan küçük yazı siyah olur. Renkli küçük yazı üç dört mürekkeple basılır, betik bunu uyarır.
- Şekilde adet yazıyorsa çizimde de o kadar olsun (10 kalem yazıyorsa 10 kalem).
- 0,3 mm'den ince çizgiyi siyah ya da gri çiz; çok mürekkepli ince çizgi baskıda titrer.
- Baş aşağı cevap (`.ters`) öğrencinin hemen denetlemesi içindir; tam çözüm cevap anahtarında olur.

## Neden boş harita ile dolusu arka arkaya

Öğrenci dolu haritaya bakmadan hatırlamaya çalışınca öğrenir. İki nüsha karşı karşıya durursa bakarak doldurur. Boş harita sağ sayfada durur, yaprak çevrilince arkasında dolusu çıkar.

## Tasarım dili

Konu anlatımı kitapları Kimya Rotası tasarımıyla yapılır: yöresel tur, Elif, Yusuf, Pamuk ve Zeynep Hoca, akçe, nişan, Çırak, Kalfa ve Usta basamakları, köşeyi katla, 3B gözlük. Kullanıcı 29 Aralık 2026'da sade tasarımı geri çevirdi. Soru bankasında oyun ögeleri yalnız ünite açılışındadır; test sayfası sınav kitapçığı gibi sade durur (onaylı taslak).
Ortak bileşenler `kitap/yerel-ortak/` klasöründe, kuralları `TASARIM-SISTEMI.md` dosyasındadır. Dosya uzundur; başlıklarını `grep -n '^## '` ile bul, yalnız gereken bölümü oku.
