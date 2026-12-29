# Sayfa tarifleri

Bir konu şu sırayla akar. Sayfa sayıları A4 içindir; küçük boyda artar.

| Sıra | Sayfa | İçinde ne var | Sınır |
|---|---|---|---|
| 1 | Ünite açılışı | Konunun sorusu, gündelik bir olay, kazanımlar | 1 sayfa, en fazla 5 kazanım |
| 2 | Konu anlatımı | Tek fikir, bir şekil, bir tablo ya da örnek | Sayfa başına tek ana fikir |
| 3 | Çözümlü örnek | Soru, düşünme yolu, işlem, sağlama | Konu başına 2–4 |
| 4 | Sıra sende | Örneğin benzeri, boş çözüm alanı | Örneğin hemen altında |
| 5 | Kutular | **Dikkat** (sık hata), **Tuzak** (sınavda şaşırtan), **Püf** (kısa yol) | Sayfada en fazla 2 kutu |
| 6 | **Akıl haritası özeti** | Konunun tamamı tek sayfada | Her konunun sonunda, dolu nüsha |
| 7 | Boşluklu harita | Aynı harita, cevap yerleri boş | Dolu haritadan en az bir yaprak sonra |
| 8 | Testler | Kalfa → Usta → Üstad | 10–12 soru / test |
| 9 | Ünite denemesi | Karışık sorular, süre bilgisi | Ünite sonunda |
| 10 | Cevap anahtarı ve çözümler | Kısa gerekçe, çeldiricinin neden yanlış olduğu | Kitabın ya da ünitenin sonunda |

## Anlatım kuralları

- Önce olay, sonra ad: öğrenci önce ne olduğunu görsün, terimi sonra öğrensin.
- Paragraf en fazla 4 satır. Bir terim ilk geçtiği yerde tanımlanır, sonra hep aynı sözcük kullanılır.
- Formül kartında her harfin ne olduğu ve birimi yazılır.
- Şekil metnin söylediğini gösterir; süs için şekil konmaz.
- İki yönlü bağıntıda (böl, çarp) örnek iki yönü de gösterir: biri işlemde, öteki sağlamada.
- "Sıra sende" örnekten en çok bir adım zordur. Sayılar elle kolay bölünür; miktar gerçekte de olabilir (10 mol su bir bardaktır) ve kodla denetlenir.
- TYT anlatımında ileri konuya girme; "AYT'de ayrıntısı var" notu yeter.

## Sade sayfayı dizmek (yalnız istenirse)

`assets/sayfa-iskelet.html` yukarıdaki sırayı hazır bloklarla verir, `scripts/sayfa_yap.py` dizer ve denetler.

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

## Neden boşluklu harita ayrı yaprakta

Öğrenci dolu haritaya bakmadan hatırlamaya çalışınca öğrenir. İki nüsha karşı karşıya durursa bakarak doldurur.

## Tasarım dili

Bütün kitaplar Kimya Rotası tasarımıyla yapılır: yöresel tur, Elif, Yusuf, Pamuk ve Zeynep Hoca, akçe, nişan, Çırak, Kalfa, Usta ve Üstad basamakları, köşeyi katla, 3B gözlük. Kullanıcı 29 Aralık 2026'da sade tasarımı geri çevirdi.
Ortak bileşenler `kitap/yerel-ortak/` klasöründe, kuralları `TASARIM-SISTEMI.md` dosyasındadır. Dosya uzundur; başlıklarını `grep -n '^## '` ile bul, yalnız gereken bölümü oku.
