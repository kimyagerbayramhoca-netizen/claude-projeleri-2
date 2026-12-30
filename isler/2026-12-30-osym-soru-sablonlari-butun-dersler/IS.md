---
baslik: ÖSYM soru şablonları: TYT ve AYT'nin bütün dersleri
durum: aktif
baslangic: 2026-12-30
guncelleme: 2026-12-30
etiketler: sinav,soru,skill
---

# ÖSYM soru şablonları: TYT ve AYT'nin bütün dersleri

## Amaç
ÖSYM'nin 2018–2026 TYT ve AYT sorularından her dersin soru sorma mantığını ve soru yazma şablonlarını çıkarmak. TYT ve AYT için yazılacak yeni sorular bu şablonlarla kurulur. Kimya ile başlandı ve kimya bitti; kapsamın bütün dersler olduğunu kullanıcı 30 Aralık 2026'da söyledi ("tyt ve ayt bütün dersler için bunları yapıyorsun değilmi").

## Teslim edilecekler
Her ders için: katalog (PDF), skill belgesi, metinsiz kod dosyası. Sayılar 2018–2026 toplamıdır, kitapçıkların kendi yazdığı aralıklardan ve cevap anahtarından sayıldı (2619 soru).

- [x] **Kimya** 180 soru (TYT 63, AYT 117): 23 sayfalık katalog, 17 şablon. Kimya kitabı işinin içinde yapıldı: `isler/2026-12-29-tyt-ayt-kimya-konu-anlatimi-kitaplari`
- [ ] **Fizik** 189 (TYT 63, AYT 126)
- [ ] **Biyoloji** 171 (TYT 54, AYT 117)
- [ ] **Matematik** 720 (TYT 360, AYT 360; geometri içinde)
- [ ] **Türkçe** 360 (TYT) ve **edebiyat** 216 (AYT)
- [ ] **Tarih** 234 (TYT 45, AYT Tarih-1 90, Tarih-2 99)
- [ ] **Coğrafya** 198 (TYT 45, AYT Coğrafya-1 54, Coğrafya-2 99)
- [ ] **Felsefe** 252 (TYT 45 + 45, AYT felsefe grubu 108 + 54; ikinci sayılar din dersi almayanların soruları)
- [ ] **Din kültürü** 99 (TYT 45, AYT 54)
- [ ] **Yabancı dil** (İngilizce ve Arapça; kullanıcının yüklediği YDT dosyaları, soru sayısı daha sayılmadı)

Kimya dışında kalan: 2439 soru, kimyanın on üç buçuk katı.

## Ticari bilgiler
<!-- Satılan işte doldurulur (teklif-ve-teslim skill'i). Yalnız no, tarih, durum. Tutar, müşteri adı ve kişisel veri yazılmaz (depo herkese açık). -->
| Belge | No | Tarih | Durum |
|---|---|---|---|

## Bu işe özel kurallar
- **YGS ve LYS'ye bakılmaz** (kullanıcı, 30 Aralık 2026: "YGS VE LYS ONLARA BAKMA KURAL OLARAK BELİRLE"). Ajanlara verilen göreve de yazılır.
- **Şablon alınır, metin alınmaz.** ÖSYM'nin cümlesi, olayı, sayı takımı ve şıkkı kataloğa ve skill'e girmez; soruya yalnız yıl ve numarayla gönderme yapılır. ÖSYM metni hiçbir depoya konmaz, kod dosyası metinsizdir.
- **Örnekler özgündür** (kullanıcı, 30 Aralık 2026: "örnekler ve sorular özgün olmalı sakın iktibas yapma kendin türet sınırlarını zorla"). Her örnek özgünlük taramasından geçer ve anahtarı görmeyen ayrı bir ajana çözdürülür.
- Her soru iki kez, birbirinden habersiz kodlanır; sayılar betikle çıkar. İki okumanın ayrıldığı alan aralık olarak yazılır.
- **Cevap harfi de kodlanır ve ÖSYM'nin resmî anahtarıyla karşılaştırılır.** Anahtar her kitapçığın son sayfasındadır. Kimyada harf yazılmamıştı, bu yüzden karşılaştırılamadı.
- Ders ders ilerlenir: biten ders kullanıcıya gösterilir, düzeltmesi sonraki derslere de uygulanır (`CLAUDE.md`, parça parça çalışma).
- Model adı dosyalara ve kayıtlara yazılmaz. PDF sohbete gönderilir, Drive'a yüklenmez.

## Bağlam ve kaynaklar
- 18 resmî kitapçık (TYT ve AYT, 2018–2026): adresleri `.claude/skills/tyt-ayt-kimya-kitabi/references/cikmis-sorular.md`. Kapta yoksa oradan yeniden indirilir.
- Kullanıcının yüklediği sekiz dosya: AYT sayısal, eşit ağırlık, sözel, AYT din, TYT din, YDT İngilizce, YDT Arapça ve "TYT 2018–2026". Bu sonuncusu TYT din dosyasıyla bayt bayt aynıdır; TYT için resmî kitapçıklar kullanılır.
- Kimyanın usulü ve ölçüsü: `.claude/skills/tyt-ayt-kimya-kitabi/references/osym-sablonlari.md`; denetim ve dersler `references/deneme-sonuclari.md`.
- Gizli depo `kitap-kaynaklari`: katalog kaynağı `kimya-rotasi/osym-katalog/`, kod kitabı ve sayım betikleri `osym-katalog/arac/`, soruları ayıran betikler `kimya-rotasi/osym-olcu/`.

## Kararlar
| Tarih | Karar | Neden |
|---|---|---|
| 2026-12-30 | Öteki dersler kimya kitabı işinden ayrıldı, bu klasörde yürür | Kimya dışında 2439 soru var; kimya kitabının ilerlemesiyle karışmasın |
| 2026-12-30 | Önerilen sıra: fizik, biyoloji, matematik, Türkçe, edebiyat, tarih, coğrafya, felsefe, din, yabancı dil | Fizik ve biyoloji kimyayla aynı testtedir; soruları ayıran betik ve kod kitabı en az değişiklikle oraya taşınır. Sırayı kullanıcı değiştirebilir |

## İlerleme günlüğü
| Tarih | Ne yapıldı | Model |
|---|---|---|
| 2026-12-30 | İş açıldı. Bütün derslerin soru sayısı 18 kitapçıktan çıkarıldı (2619 soru). Resmî cevap anahtarları okundu: tek iptal TYT 2019 matematik 7. Kimyada doğru cevabın yeri anahtardan sayılıp kataloğa eklendi | ana oturum |

## Sıradaki adımlar
Fizik, parça parça:
1. Soruları ayır: Fen testinin 1–7 (TYT) ve 1–14. (AYT) soruları; metin, kök, öncül, şık, görsel; yanına resmî cevap.
2. Fiziğin kod kitabını yaz: biçim ve uyaran kimyadakiyle aynı, düğüm ve şablon listesi fiziğe göre. Önce 20 soruda dene.
3. İki bağımsız okuma, uyum hesabı, ayrılanların karara bağlanması.
4. Şablonlar, kurallar, konu dağılımı, özgün örnekler; anahtarsız çözüm, özgünlük, göz.
5. Katalog ve skill belgesi; kullanıcıya göster, düzeltmeyi al, biyolojiye geç.

## Açık sorular
- Öteki dersler de kimyadaki ayrıntıda mı olsun (23 sayfa, her şablona bir özgün örnek), yoksa daha kısa mı?
- Biten her ders gösterilip onay mı beklensin, yoksa hepsi durmadan mı yapılsın?
- Öteki derslerin belgeleri nerede dursun? Önerimiz ayrı bir skill, ders başına bir belge; kimyanınki yerinde kalır.

## Doğrulanacaklar
- [ ] ÖSYM'nin 2028 konu listesi çıkınca derslerin dağılımı ve programdan çıkan konular yeniden bakılır
- [ ] YDT dosyalarında yıl başına soru sayısı

## Elle kontroller
