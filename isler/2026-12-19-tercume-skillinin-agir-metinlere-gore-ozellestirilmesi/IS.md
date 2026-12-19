---
baslik: Tercüme skill'inin ağır metinlere göre özelleştirilmesi
durum: tamamlandi
baslangic: 2026-12-19
guncelleme: 2026-12-19
etiketler: tercume,skill
---

# Tercüme skill'inin ağır metinlere göre özelleştirilmesi

## Amaç
`klasik-tercume` skill'ini "bize özel" hale getirmek. Kullanıcının verdiği eserler (Keşşâf, Müstasfâ, Şerhu'l-Mevâkıf, el-Fasl) ağır ve anlaşılması zor metinlerdi; skill bu tür metinler için tek bir ev usulüne kavuşmalıydı. Kullanıcı: "Yetki sende, gerekli gördüklerini yap."

## Teslim edilecekler
- [x] SKILL.md § 0 "Bizim usulümüz: ağır metin": okur ve denge, üç katman (tercüme / okur yardımı / çalışma defteri), cümle iskeleti, iş akışı, ölçüler tablosu; description ve dosya tablosu güncellendi
- [x] `references/dort-tercume-karsilastirmasi.md`: ağır metnin sekiz zorluğu, dört mütercimin mantığı yan yana, ortak hata haritası, bizim seçimimiz
- [x] `references/tercume-inceleme-usulu.md`: yayımlanmış bir tercümeyi inceleme adımları (hazırlık, vaat listesi, sayımlar, pasaj seçimi, ajan yönergesi, doğrulama, yazım şablonu, kapanış)
- [x] Dört inceleme dosyasına "Tercüme mantığı (özet)" bölümü
- [x] `scripts/riskli_cumle.py`: Arapça metinde olumsuzluk, şart-taksim, nicelik, pekiştirici, cedel, konuşan-muhatap, kısa ad, şerh açımı ve alıntı işaretlerini bulup paragraf paragraf kontrol listesi yazar (düz metin ya da kitap.md)
- [x] `scripts/iki_dilli_ayir.py`: iki dilli PDF'i sayfa işaretli metne çevirir, Türkçe sayfaları ayırır, NOTLAR sayfasını bildirir
- [x] `islami-kitap/references/agir-metin.md`: kademe 2'ye riskli liste ve cümle iskeleti, kademe 4'e köşeli parantez kuralı, kademe 6'ya âyet atfı ve liste işaretleme, denetim istemine iskelet kontrolü
- [x] `ornek-cikti/mustasfa` ve `ornek-cikti/agir-metin`: Türkçe yüzdeki mütercim eklemeleri yuvarlaktan köşeliye (19 + 10 yer); kitaplar yeniden derlendi

## Ticari bilgiler
Satılan iş değil.

## Bu işe özel kurallar
- Telifli tercüme metni depoya girmez; yalnız kısa inceleme alıntıları.
- Sözlükler TASLAK; uzman onayı yazılmaz.

## Bağlam ve kaynaklar
- Önceki işler: Keşşâf, Müstasfâ, Mevâkıf ve Fasl incelemeleri (`isler/2026-12-19-*`).
- Betiklerin testi: Mevâkıf c2 [1109], c3 [430] ve Fasl c4 s.153 Arapça parçaları; `ornek-cikti/*/kitap.md`; Mevâkıf c1 PDF'i (önceki ayrıştırmayla aynı 20.745 satır, NOTLAR S.941).

## Kararlar
| Tarih | Karar | Neden |
|---|---|---|
| 2026-12-19 | Hedef okur: ilahiyat eğitimi almış ama metni Arapçasından takip edemeyen okur | Türker'in okuru dar, Bulut'unki geniş; ikisinin hataları da müdahale dengesinin bozulduğu yerde |
| 2026-12-19 | Metin sadık, okur yardımı metnin dışında (köşeli ≤ ~6 kelime, dipnot, izah, sözlük) | Metni serbestleştirmek pekiştirici ve liste kaybına, hiç yardım etmemek görünmez eklemeye yol açtı |
| 2026-12-19 | Cümle iskeleti tercümeden önce yazılır | Dört tercümede anlamı bozan hataların çoğu iskelette (ses, olumsuzluk, dal, nicelik, kip), kelime seçiminde değil |
| 2026-12-19 | Terim varsayılanı: Arapça terim + ilk geçişte açıklama; Türkçeleştirilirse bütün alt alanlarda aynı politika | Mevâkıf'taki iki katmanlı politika tutarsızlık doğurdu |
| 2026-12-19 | Kendi örnek çıktılarımız da yeni kurala uyduruldu | Örnek yuvarlak ekleme gösterirse sonraki tercümeler onu taklit eder |
| 2026-12-19 | `riskli_cumle.py` hüküm vermez, kontrol listesi üretir; أمّا (konu edatı) إمّا'dan hemzeyle ayrılır; "ما" olumsuzluğu bilerek alınmadı | Belirsiz kelimede yanlış alarm listeyi işe yaramaz kılar |

## İlerleme günlüğü
| Tarih | Ne yapıldı | Model |
|---|---|---|
| 2026-12-19 | İş açıldı | — |
| 2026-12-19 | Dört incelemenin sentezi, § 0 ev usulü, karşılaştırma ve inceleme usulü dosyaları, iki betik, agir-metin.md bağlantıları, örnek çıktıların düzeltilip derlenmesi; testler (`tahlil` 17/41 ve 37/186 değişmedi, `denetle` kesin hata yok) | Opus (ajan kullanılmadı: iş sentez ve karar işiydi) |

## Sıradaki adımlar
1. Bir sonraki gerçek tercümede § 0 akışını baştan sona uygula ve aksayan yeri skill'e işle.
2. (İsteğe bağlı) `riskli_cumle.py`'ye Türkçe yüzle kaba karşılaştırma eklenebilir (Arapçadaki olumsuzluk sayısı ile Türkçedeki olumsuzluk ekleri).

## Açık sorular
- Örnek çıktılardaki dua kalıpları ("(sallallahu aleyhi ve sellem)", "(rahimehullah)") yuvarlakta kaldı; § 5'e göre islami-kitap kısaltmalarına ({sav}, {rh}) çevrilmeleri gerekebilir. Kullanıcıya sorulmadı, dokunulmadı.

## Elle kontroller
