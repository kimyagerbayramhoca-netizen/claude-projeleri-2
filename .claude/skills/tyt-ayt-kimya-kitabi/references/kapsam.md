# Kapsam: hangi sınav, hangi program, hangi konu

Dört kitap (TYT ve AYT; konu anlatımı ve soru bankası) **2028 YKS'ye ve yeni programa** göredir. Karar kullanıcınındır (29 Aralık 2026). Konu listesi, sayfa ve soru sayısı bu belgede yazmaz; `plan.py` verir, çünkü elle yazılan liste ilk değişiklikte eskir.

İçindekiler: [Hangi sınav hangi programa göre](#hangi-sınav-hangi-programa-göre) · [Kod uyarısı](#kod-uyarısı) · [Yeni programda ne değişti](#yeni-programda-ne-değişti) · [Hesap sınırı](#hesap-sınırı) · [Hazır üniteyi yeni programa çevirme](#hazır-üniteyi-yeni-programa-çevirme) · [ÖSYM listesi çıkınca](#ösym-listesi-çıkınca) · [2027 istenirse](#2027-istenirse) · [Sınav yapısı](#sınav-yapısı) · [Kaynaklar](#kaynaklar)

```bash
python3 $S/scripts/plan.py              # dört kitabın özeti
python3 $S/scripts/plan.py TYT          # ünite ve durak tablosu, hangi ünite hazır
python3 $S/scripts/plan.py TYT 9        # ünite kartı: iki kitaptaki sayfalar, testler, süreler
python3 $S/scripts/plan.py TYT 9.4      # durak kartı: ne işlenir, hesap sınırı, sınavda ne çıktı
python3 $S/scripts/plan.py --denetle    # plan_veri.py değişince
```

## Hangi sınav hangi programa göre

| Sınav | Program | Durum |
|---|---|---|
| 2027 YKS | Eski program (kazanımlar) | MEB'in sınava esas belgesi yayımlandı; kitap bu sınava göre değil |
| 2028 YKS | Türkiye Yüzyılı Maarif Modeli, Kimya Dersi Öğretim Programı: 93 öğrenme çıktısı (9. sınıf 23, 10. sınıf 21, 11. sınıf 25, 12. sınıf 24) | MEB, 2028'de yeni programa uyumlu soru modeline geçileceğini duyurdu (15 Aralık 2025) |

**Varsayım:** 9 ve 10. sınıf TYT'ye, 11 ve 12. sınıf AYT'ye konuldu. ÖSYM 2028'in konu listesini yayımlamadı. Dayanak, bugünkü sınavın kendisi: eski programdaki 61 TYT sorusunun hepsi 9 ve 10. sınıf, 114 AYT sorusunun 113'ü 11 ve 12. sınıf konusuydu (2018–2026). Teslimde bu varsayımı söyle.

## Kod uyarısı

İki programın kodları aynı biçimde yazılır, ama başka konuyu gösterir: eski 10.1.2 mol kavramıdır, yeni 10.1.2 tepkimenin oluşumudur; yeni programda mol 10.1.4 ve 10.1.5'tedir.

| Kod | Örnek | Nerede geçer |
|---|---|---|
| Eski program | `10.1.2` | `cikmis_sorular.json`, `radar.py 10.1`, 9 ve 10. sınıf kitaplarındaki `{{radar\|10.1.2}}` |
| Yeni program | `10.1.5` | `plan.py`, `plan/program.json`, sorunun `"konu"` alanı |
| Bizim durak | `9.4`, sınavıyla `T9.4`, `A6.3` | Test numarası, sorunun `"kaynak"` alanı, 2028 kitaplarındaki `{{radar\|T9.4}}`, mini sınavın `"kod"` alanı |

## Yeni programda ne değişti

| | Konular |
|---|---|
| AYT'den TYT'ye indi | Orbitaller, elektron dizilimi, küresel simetri; ardışık iyonlaşma enerjileri; gaz yasaları, ideal gaz, difüzyon; molarite, seyreltme, çözünürlük |
| TYT'den AYT'ye çıktı | Asit ve baz tanımları, nötralleşme; metallerin asitle tepkimesi ve aktifliği; polimerler. TYT'de asit-baz ve metal-asit yalnız tepkime türlerine örnektir |
| Programdan çıktı (bilgi) | Kuantum sayıları, molalite, Nernst eşitliği, amfoter ve soy metal, Kp, kısmi basınç, gerçek gaz, Hess yasası, sabit ve katlı oranlar, tampon çözelti, hidroliz |
| Programdan çıktı (hesap) | Gaz yasaları ve ideal gaz hesabı, elektroliz (Faraday) hesabı |
| Ön bilgi sayıldı | Atom ve kütle numarası, yaygın adlar, karışımları ayırma |
| Yeni geldi | Metal nanoparçacıklar, yeşil kimya, atom ekonomisi, kimyasal ayak izi, mikroplastik, yeşil hidrojen, boyaya duyarlı güneş pili, biyobozunur polimer, yapay zekâ |

- **180 çıkmış sorunun yeni yeri:** 121'i yeni programda işlenen bilgiyle çözülür (tam), 54'ünün konusu duruyor ama istediği bilgi ya da hesap işlenmiyor (kısmen, planda yarım sayılır), 5'inin konusu yok. Tek tek yerleri `plan/plan_veri.py` içindeki `YER` ve `KISMEN` tablolarındadır. Yerleştirme bizim okumamızdır.
- **Yeni gelen konular:** ders saatinin yedide biri bunlarda, ama hiç soru çıkmadı. TYT'nin 14, AYT'nin 11. ünitesinde durak başına 4 sayfa ve 2 test vardır.
- **Yüzde derişim** programda geçmez; 2022–2026'da yedi soruda kullanıldığı için durağı korundu (TYT 13.1).
- **Köprü:** AYT kitapları, 9 ve 10. sınıftan AYT'de sorulan dört konuyu hatırlatan bir üniteyle başlar (`plan.py AYT 0`).

## Hesap sınırı

Programın "hesaplamalara girilmez" dediği yerde hesap sorusu yazılmaz. Durak kartının "hesap" satırı beş durumdan birini verir: `var`, `temel` (tek adım), `nitel` (grafik, sıralama), `yasak`, `-` (sözel). Ne sorulacağı `soru-yazimi.md` "Önce sınıra bak" bölümündedir. Konu anlatımı da aynı sınıra uyar: yasak yerde formül kartı ve sayısal örnek yapılmaz, orantı ve grafik yapılır.

## Hazır üniteyi yeni programa çevirme

9 ve 10. sınıf üniteleri kitap dalındadır (`kitap/9-sinif-yerel`, `kitap/10-sinif-yerel`). `plan.py TYT` her ünitenin yanına kaynağını yazar: "tasarımı hazır (10/02)", "metni hazır, tasarlanacak (9/06)", "yazılacak".

1. Ünitenin bütün durak kartlarını aç, "işlenir" satırlarını hazır sayfalarla yan yana oku.
2. Kartta olmayanı çıkar (örnek: molar hacim, 22,4 L), kartta olup sayfada bulunmayanı ekle. İki listeyi `IS.md`'ye yaz; kullanıcı neyin çıktığını bilsin.
3. Önce hazır üniteden başla: tasarımı ve denetlenmiş metni vardır, örnek çabuk çıkar. Sıfırdan yazılacaklar sonraya kalır.
4. Az çıkan konu kitaptan çıkmaz: programda varsa sorulabilir, kısa yazılır.

## ÖSYM listesi çıkınca

Liste, MEB'in örnek soruları ya da yeni bir program metni yayımlanınca:

1. Farkı yaz: hangi durak öbür sınava geçiyor, hangi konu eklendi ya da çıktı.
2. `plan/plan_veri.py` içinde `TYT`, `AYT`, `KOPRU` listelerini, gerekirse `CIKTI` ve `YER` tablolarını değiştir. Sayfa ve soru sayısını elle yazma.
3. `plan.py --denetle` temiz olunca `sb_kur.py`'yi yeniden çalıştır: sayfa numaraları yenilenir, yazılmış soruya dokunulmaz.
4. Değişikliği `IS.md` "Kararlar" bölümüne ve bu belgedeki tablolara işle.

## 2027 istenirse

Plan büyük ölçüde yeniden kurulur; aynı kitap iki sınava birden uymaz. TYT'ye kimyanın temel kanunları, karışımlar, hâl değişimi ve temel asit-baz girer. Elektron dizilimi, gazlar ve molarite AYT'ye döner. Kuantum sayıları, molalite, Hess, Kp, tampon, Nernst ve elektroliz hesapları eklenir. Konu listesi MEB'in 2027 belgesinden alınır (kimya s. 177'den başlar). Belge 29 MB'tır ve yavaş iner: arka planda indir, kesilirse `curl -C -` ile sürdür.

## Sınav yapısı

| | TYT | AYT |
|---|---|---|
| Kimya sorusu | 7 (Fen 20 soru: Fizik 7, Kimya 7, Biyoloji 6) | 13 (Fen 40 soru: Fizik 14, Kimya 13, Biyoloji 13) |
| Şık | 5 (A–E) | 5 (A–E) |
| Süre | 165 dakika, 120 soru | 180 dakika; sayısal aday iki testten 80 soru çözer |
| Yanlışın etkisi | 4 yanlış 1 doğruyu götürür | aynı |

Tablo 2026-YKS kılavuzundandır (Tablo 1A ve 1B). Yeni yılın kılavuzu çıkınca karşılaştır; test süreleri plandaki `sure` değerinden hesaplanır.

## Kaynaklar

Hepsi 29 Aralık 2026'da açıldı ve okundu.

- Yeni program: [Kimya Dersi Öğretim Programı](https://tymm.meb.gov.tr/assets/pdf/kimya-dersi_20260819_143012_862.pdf) (113 sayfa)
- MEB haberi, 15 Aralık 2025: [yeni müfredata uyumlu soru modeli 2028'de](https://www.meb.gov.tr/yks-ve-lgsde-yeni-mufredata-uyumlu-soru-modeli-2028de-hayata-gececek/haber/39265/tr)
- MEB [Bağlam Temelli Çoktan Seçmeli Soru Yazım Kılavuzu](https://tymm.meb.gov.tr/upload/kilavuz/coktan-secmeli-soru-yazim-kilavuzu.pdf), Mart 2026
- Eski program, sınava esas belge: [2027](https://ttkb.meb.gov.tr/dosyalar/duyurular/ekler/tytaytveydtsinav.pdf) ve [2026](https://ttkb.meb.gov.tr/meb_iys_dosyalar/2025_11/26164023_2026_yks.pdf); kimya bölümleri aynıdır
- [2026-YKS Başvuru Kılavuzu](https://dokuman.osym.gov.tr/pdfdokuman/2026/YKS/basvuru_kilavuz06022026.pdf)
- Kitapçıkların adresleri ve eski programa göre sayım: `cikmis-sorular.md`
