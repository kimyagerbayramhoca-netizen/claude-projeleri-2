# Çıkmış soru sayımı: hangi konudan kaç soru, hangi yıl

Veri `kitap-eki/cikmis_sorular.json`, araç `kitap-eki/radar.py`. ÖSYM'nin yayımladığı 18 kitapçıktaki (2018–2026, TYT ve AYT) 180 kimya sorusunun yılı, numarası, konusu ve biçimi yazılıdır. **Soru metni, sayısı ve şıkkı yoktur; eklenmez de** (telif, ayrıca depo herkese açık).

Tablolar: `python3 $S/kitap-eki/radar.py` (ünite ünite) · `radar.py 10.1` (ünitenin konuları) · `radar.py T9.4` (2028 kitaplarının durağı). Aşağıdaki sayılar ilk komutun 29 Aralık 2026 çıktısıdır.

**Bu belgedeki kodlar eski programındır** (2018–2027 sınavları). "Bugünkü program" sözü de onu anlatır. Yeni programda aynı numara başka konudur: `kapsam.md`, "Kod uyarısı". 180 sorunun yeni programdaki yeri `plan/plan_veri.py` içindedir: `YER` sorunun durağını, `KISMEN` konusu duran ama istediği bilgi programdan çıkmış 54 soruyu verir. 2028 kitaplarının planı o tablodan çıkar; bir durakta ne çıktığını `plan.py TYT 9.4` kartı yazar.

## Ne çıktı

Sütunlardaki rakam o yılın soru sayısıdır. Yargılı: I, II, III biçiminde. İşlemli: doğru şık ancak sayıyla işlem yapılarak bulunuyor.

| TYT | Toplam | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | Yargılı | İşlemli |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9.1 Kimya Bilimi | 7 | · | 1 | 1 | 1 | 1 | 1 | 1 | 1 | · | 0 | 0 |
| 9.2 Atom ve Periyodik Sistem | 10 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 3 | 3 |
| 9.3 Türler Arası Etkileşimler | 10 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 3 | 0 |
| 9.4 Maddenin Hâlleri | 8 | 1 | · | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 8 | 0 |
| 9.5 Doğa ve Kimya | 0 | · | · | · | · | · | · | · | · | · | 0 | 0 |
| 10.1 Kanunlar ve Hesaplamalar | 7 | 1 | · | · | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 6 |
| 10.2 Karışımlar | 9 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 4 | 4 |
| 10.3 Asitler, Bazlar, Tuzlar | 9 | · | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| 10.4 Kimya Her Yerde | 1 | · | 1 | · | · | · | · | · | · | · | 0 | 0 |
| Bugünkü programda yok | 2 | 2 | · | · | · | · | · | · | · | · | 2 | 0 |
| **Toplam** | **63** | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | **23** | **13** |

| AYT | Toplam | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | Yargılı | İşlemli |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11.1 Modern Atom Teorisi | 10 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 1 |
| 11.2 Gazlar | 12 | 1 | 2 | 1 | 1 | 1 | 2 | 1 | 1 | 2 | 3 | 11 |
| 11.3 Sıvı Çözeltiler | 14 | 1 | 1 | 2 | 2 | 2 | 2 | 2 | 1 | 1 | 1 | 13 |
| 11.4 Tepkimelerde Enerji | 9 | · | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 3 | 8 |
| 11.5 Tepkimelerde Hız | 8 | 1 | 1 | 1 | 1 | · | 1 | 1 | 1 | 1 | 2 | 4 |
| 11.6 Tepkimelerde Denge | 17 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 5 | 7 |
| 12.1 Kimya ve Elektrik | 19 | 2 | 2 | 3 | 2 | 2 | 3 | 2 | 2 | 1 | 7 | 10 |
| 12.2 Karbon Kimyasına Giriş | 10 | · | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 1 |
| 12.3 Organik Bileşikler | 14 | 2 | 2 | · | 2 | 2 | · | 2 | 2 | 2 | 6 | 1 |
| 12.4 Enerji Kaynakları | 0 | · | · | · | · | · | · | · | · | · | 0 | 0 |
| 10. sınıf konusu (10.1.4) | 1 | 1 | · | · | · | · | · | · | · | · | 0 | 1 |
| Bugünkü programda yok | 3 | 3 | · | · | · | · | · | · | · | · | 1 | 1 |
| **Toplam** | **117** | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | **32** | **58** |

Kitabı planlarken işe yarayanlar:

- **Sınıf dağılımı:** programdaki 61 TYT sorusunun hepsi 9 ve 10. sınıf konusu; 114 AYT sorusunun 113'ü 11 ve 12. sınıf konusu.
- **TYT 2021–2026'da neredeyse sabit:** sırayla 9.1, 9.2, 9.3, 9.4, 10.1, 10.2, 10.3'ten birer soru (2026'da 9.1 yerine ikinci bir 9.3).
- **Biçim:** TYT'de soruların 23/63'ü yargılı, 13/63'ü işlemli; son beş yılda 13/35 ve 10/35. AYT'de 32/117 ve 58/117; son beş yılda 20/65 ve 34/65. Mini sınavın soru biçimi bu orana göre seçilir.
- **Öne çıkan konular:** sıvılar 9.4.3 (7), homojen ve heterojen karışımlar 10.2.1 (8), periyodik sistem 9.2.3 (6), asit ve baz tepkimeleri 10.3.2 (6); sulu çözelti dengeleri 11.6.3 (10), derişim birimleri 11.3.2 (9), elektrot potansiyelleri 12.1.3 (8), hidrokarbonlar 12.3.1 (8), kuantum modeli 11.1.1 (7).
- **Çok sorulduğu sanılıp az çıkanlar:** atom modelleri 9.2.1 yalnız 1 (2024), kimyanın temel kanunları 10.1.1 yalnız 2 (2018, 2022), mol kavramı 10.1.2 yalnız 2 (2023, 2024). Mol yine de vazgeçilmezdir: 10.1.4'ün ve AYT hesaplarının dilidir.

## Kitaba nasıl yazılır

- `{{radar|10.1.2|ipucu}}` kutuyu, `{{radar-sayi|9.2.1}}` yalnız sayım satırını yazar: “TYT'de **2 soru**” ve dokuz yıl kutucuğu; soru çıkan yıllar doludur. Elle sayı yazılmaz.
- **2028 kitaplarında (TYT, AYT)** kod durağın numarasıdır: `{{radar|T9.4|ipucu}}`, birden çok durak `T9.3+T9.4`, bütün ünite `T9`, AYT `A6.3`. İki sınavın soruları birlikte sayılır ve hangisinde çıktığı yazar, çünkü çok durağın sorusu öbür sınavdan gelir. Açık renkli yıl kutusu, sorduğu bilgi programdan çıkmış soruyu gösterir. Köprü durağı (`A0.3`) hatırlattığı TYT ünitesinin sorularını sayar.
- İpucuna sıklık sözü yazılmaz ("sık sorulur", "her yıl", "mutlaka"); betik geri çevirir. İpucu, sorunun **neresine bakılacağını** söyler.
- Hiç soru çıkmayan konuda “henüz soru yok” yazar. Konu kitaptan çıkarılmaz: programda varsa sorulabilir.
- Sayım tahmin değildir. “Bu yıl çıkar”, “sırası geldi” yazılmaz.
- 11 ve 12. sınıf konusu 9 ya da 10. sınıf kitabında geçiyorsa (örnek: 9/03'teki orbital) kutu kendiliğinden AYT'yi sayar.

## Yöntem

1. 18 kitapçığın kimya soruları (TYT Fen 8–14, AYT Fen 15–27) tek tek okundu.
2. İki okuyucu birbirinden habersiz, her soruya 2027 kazanım belgesinden bir kazanım yazdı. 139 soruda aynı kazanımı, 41 soruda farklı kazanımı seçtiler.
3. Farklı olan 41 soru yeniden okundu ve karara bağlandı; ayrıca 180 satırın hepsi gözden geçirildi, okuyucuların aynı yazdığı iki soru da düzeltildi.

Karar kuralı: soru, MEB belgesindeki açıklaması onu anan kazanıma yazılır. İki konu birlikteyse doğru şıkkı bulduran bilgi asıl kazanımdır, öteki “ikinci” sütununa yazılır (sayıma girmez). Belgede karşılığı olmayan beş soru boş bırakıldı: TYT 2018-12 ve 14; AYT 2018-19, 25 ve 26.

**Sınırları.** Eşleştirme bizim okumamızdır, ÖSYM konu listesi yayımlamaz. Sayılar küçüktür: 1 ile 2 soru arasındaki fark bir şey söylemez. Yıl kutucukları bu yüzden toplamın yanında durur.

## Yeni yılı ekleme

1. Kitapçığı ÖSYM'den indir (aşağıdaki sıra), `pdftotext -layout` ile metne çevir. Formül ve şekil metinde kaybolur; o soruları sayfanın görüntüsünden oku.
2. TYT'de 8–14, AYT'de 15–27. sorulara birer satır yaz: `["TYT", 2027, 8, "kazanım", "ikinci ya da boş", yargılı 0/1, işlemli 0/1]`. Kazanım numarası o yılın MEB belgesinden gelir; belge değiştiyse önce eski yılların numaraları yeni belgeye taşınır.
3. Satırları bağımsız ikinci bir okuyucuya da yazdır, farkları karar kuralıyla kapat.
4. `python3 $S/kitap-eki/radar.py` çalıştır: eksik ya da yinelenen soruyu, yanlış kodu “VERİ HATASI” diye yazar. Yarım okunan yıl sayıma girmez.
5. Aynı sorulara `plan/plan_veri.py` `YER` tablosunda da yer ver (`T27-8 T3.2`), istediği bilgi yeni programda yoksa `KISMEN`'e ekle. `plan.py --denetle` çalıştır. Sayfa ve test sayısı değişirse bunu kullanıcıya söyle: basılmış ya da onaylanmış kitabın planı kendiliğinden değiştirilmez.
6. Kitabın radar kutuları kendiliğinden yenilenir (yıl sayısı on olunca kutucuk satırını gözle denetle). Yukarıdaki tabloları ve `kaynak` satırını güncelle.

## Resmî adresler

`https://dokuman.osym.gov.tr/pdfdokuman/` ile başlar; hepsi açıldı ve okundu (29 Aralık 2026).

| Yıl | TYT | AYT |
|---|---|---|
| 2018 | `2018/YKS/TYT_01072018.pdf` | `2018/YKS/AYT_01072018.pdf` |
| 2019 | `2019/YKS/TSK/tyt_yks_2019_web.pdf` | `2019/YKS/TSK/ayt_yks_2019_web.pdf` |
| 2020 | `2020/YKS/TSK/tyt_yks_2020.pdf` | `2020/YKS/TSK/ayt_yks_2020.pdf` |
| 2021 | `2021/YKS/TSK/tyt_yks_2021.pdf` | `2021/YKS/TSK/ayt_yks_2021.pdf` |
| 2022 | `2022/YKS/TSK/yks_2022_tyt.pdf` | `2022/YKS/TSK/yks_2022_ayt.pdf` |
| 2023 | `2023/YKS/TSK/yks_tyt_2023_kitapcik_T23ky.pdf` | `2023/YKS/TSK/yks_ayt_2023_kitapcik_g5A2H.pdf` |
| 2024 | `2024/YKS/TSK/yks_tyt_2024_kitapcik_T24kt.pdf` | `2024/YKS/TSK/yks_ayt_2024_kitapcik_ts85k.pdf` |
| 2025 | `2025/YKS/TSK/yks_tyt_2025_kitapcik_d250.pdf` | `2025/YKS/TSK/yks_ayt_2025_kitapcik_st12.pdf` |
| 2026 | `2026/YKS/TSK/yks_tyt_2026_kitapcik_d350.pdf` | `2026/YKS/TSK/yks_ayt_2026_kitapcik_kt12.pdf` |

**Eski sınavlar ve MSÜ** (yalnız özgünlük taraması için; radar kutusuna sayılmaz). Adresler `https://dokuman.osym.gov.tr/` ile başlar, sitenin kendi sayfalarından alındı (30 Aralık 2026). Yalnız 2019 MSÜ indirildi ve okundu: MSÜ'de soruların küçük bir bölümü yayımlanıyor, o yılın fen testinden iki soru var. Ötekileri indirirken site istekleri "Erişim Engellendi" diye geri çevirdi; zorlama, kullanıcıdan tarayıcısıyla indirip vermesini iste.

| Yıl | YGS | LYS-2 kimya |
|---|---|---|
| 2010 | `web/eskidosyalar/276.pdf` (fen) | `web/eskidosyalar/282.pdf` |
| 2011 | `web/eskidosyalar/209.pdf` | `web/eskidosyalar/214.pdf` |
| 2012 | `pdfdokuman/2012/OSYS/2012YGSSorular.pdf` | `web/eskidosyalar/183.pdf` |
| 2013 | `pdfdokuman/2013/OSYS/24.03.2013 YGS.pdf` | `web/eskidosyalar/144.pdf` |
| 2014 | `pdfdokuman/2014/YGS/InternetKitapcigi29032018.pdf` | `pdfdokuman/2014/LYS/sorucevap/2014LYS2KiMYA22062014.pdf` |
| 2015 | `pdfdokuman/2015/YGS/YGS-2015-INTERNET-KITAPCIGI19032015.pdf` (%20'si) | `pdfdokuman/2015/LYS/Sorular/2015_LYS2_KIMYA30062015.pdf` |
| 2016 | `pdfdokuman/2016/YGS/YGS14032016.pdf` | `pdfdokuman/2016/LYS/Sorular/LYS2_KIMYA26062016.pdf` |
| 2017 | `pdfdokuman/2017/OSYS/YGS/YGSkitapcigi12032017.pdf` | `pdfdokuman/2017/OSYS/LYS/LYS2KIMYA18062017.pdf` |

MSÜ, `pdfdokuman/` altında: `2018/MSU/InternetKitapcigi20032018.pdf` · `2019/MSU/internetkitapcigi07042019.pdf` · `2020/MSU/internetkitapcik14062020.pdf` · `2021/MSU/kitapcik_04042021.pdf` · `2022/MSU/internetkitapcik27032022.pdf` · `2023/MSU/tsk_02042023.pdf` · `2024/MSU/tsk03032024.pdf` · `2025/MSU/tsk23022025.pdf` · `2026/MSU/msu_tskbd0103026.pdf`.

Yeni yılın adresi duyuru sayfasındadır: `https://www.osym.gov.tr/<yıl>yks-tyt-ayt-ve-ydt-temel-soru-kitapciklari-ve-cevap-anahtarlari`. Ana sayfa yavaş açılır, duyuru sayfası ve `dokuman.osym.gov.tr` açılır.
