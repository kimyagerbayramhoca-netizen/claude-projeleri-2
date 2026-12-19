---
baslik: Mevâkıf Şerhi ve el-Fasl tercümelerinin incelenmesi
durum: tamamlandi
baslangic: 2026-12-19
guncelleme: 2026-12-19
etiketler: tercume,skill,kelam
---

# Mevâkıf Şerhi ve el-Fasl tercümelerinin incelenmesi

## Amaç
İki TYEK tercümesini, Cürcânî'nin *Şerhu'l-Mevâkıf*'ını (Ömer Türker, 3 cilt) ve İbn Hazm'ın *el-Fasl*'ını (Halil İbrahim Bulut, 3 cilt), Arapçasıyla derinlemesine karşılaştırmak. Tercüme mantığını, güçlü yanlarını ve hatalarını çıkarıp `klasik-tercume` skill'ine kaydetmek. Kullanıcının isteği: "Cürcani ve ibn hazm". Keşşâf ve Müstasfâ işlerindeki kalıpla aynı şekilde yorumlandı.

## Teslim edilecekler
- [x] `.claude/skills/klasik-tercume/references/mevakif-incelemesi.md`: künye, önsöz ilkeleri, sayımlar, 8 örnek karşılaştırma, notlar, 15 satırlık hata tablosu, güçlü yanlar
- [x] `.claude/skills/klasik-tercume/references/fasl-incelemesi.md`: künye, sayımlar, 6 örnek karşılaştırma (Şâmile linkli), notlar, 18 satırlık hata tablosu, güçlü yanlar
- [x] `SKILL.md`: description'da dört eser; dosya tablosuna yeni satırlar; yeni § 3.2 (kelâm, cedel, fırak; 15 kural); kontrol listesi 20 → 27 madde
- [x] `references/kalip-ve-terim-tablosu.md` § 8: kelâm/cedel/fırak kalıpları (25 satır)
- [x] `islami-kitap/assets/sozluk/kelam.yaml`: 11 cedel terimi (icâb, tenezzül, ıttırâd, sû'-i vaz', nakz, münâkaza, muâraza, men', mülâzeme, lâzım, şenâat). TASLAK
- [x] `scripts/sure_kontrol.py`: âyet atıflarında sûre adı ile numarasını karşılaştıran betik

## Ticari bilgiler
Satılan iş değil.

## Bu işe özel kurallar
- Telifli tercüme metni depoya konmaz; yalnız kısa inceleme alıntıları. PDF'ler ve çıkarılan metinler depoya girmez (scratchpad'de kalır).
- Ajan bulguları ancak Opus Arapçayı (Şâmile ya da TYEK karşı sayfası görüntüsü) okuyarak doğruladıktan sonra "kesin" yazılır.
- Uzman onayı yazılmaz; sözlük eklemeleri TASLAK.

## Bağlam ve kaynaklar
- Kullanıcının yüklediği 6 PDF (oturum yüklemeleri): Mevâkıf c1 956, c2 1264, c3 846 sayfa; Fasl c1 1152, c2 1136, c3 1096 sayfa. İkisi de iki dilli (çift sayfa Türkçe, tek sayfa Arapça; PDF sayfa no = basılı sayfa no).
- Fasl Arapçası: Şâmile book 6521 (ör. c3 s.2 = sayfa 303, c4 s.146 = 593). Şerhu'l-Mevâkıf Şâmile'de yok; Arapça karşı sayfa görüntüsünden okundu. *Ta'rîfât* = Şâmile 7312.
- Önceki işler: Keşşâf ve Müstasfâ incelemeleri (aynı skill).

## Kararlar
| Tarih | Karar | Neden |
|---|---|---|
| 2026-12-19 | Her eser için ayrı inceleme dosyası; genel kurallar SKILL.md § 3.2'de | Önceki iki incelemeyle aynı yapı; skill kısa kalır, ayrıntı referansta |
| 2026-12-19 | Mevâkıf'ta Arapça yalnız TYEK karşı sayfasından | Eser Şâmile'de yok |
| 2026-12-19 | Âyet atfı denetimi betik olarak eklendi | İki eserin notlarında 19 tutarsız atıf elle bulunamayacak kadar dağınıktı |
| 2026-12-19 | Ajanın "şüpheli" dediği bulgular, Opus görüntüde doğrulamadıkça hata tablosuna alınmadı | Doğrulama kuralı |

## İlerleme günlüğü
| Tarih | Ne yapıldı | Model |
|---|---|---|
| 2026-12-19 | İş açıldı | — |
| 2026-12-19 | 6 PDF metne çıkarıldı, Türkçe sayfalar ayrıldı; sayımlar, not sınıflaması, önsöz okuması | Opus |
| 2026-12-19 | Fasl: 7 pasaj Arapçayla karşılaştırıldı | Sonnet (sonnet-yardimci) |
| 2026-12-19 | Mevâkıf: 7 pasaj Arapça görüntüyle karşılaştırıldı, renk ayrımı kelime düzeyinde denetlendi | Sonnet (sonnet-yardimci) |
| 2026-12-19 | Ajan bulgularının doğrulanması (Fasl Şâmile'de, Mevâkıf sayfa görüntüsünde); ajanın bir yanlış iddiası ("Diğer fakihler kayboldu") ayıklandı | Opus |
| 2026-12-19 | `sure_kontrol.py` yazıldı ve test edildi (notlarda 19 tutarsız atıf; örnek çıktılarda 0) | Opus |
| 2026-12-19 | İki inceleme dosyası, SKILL.md § 3.2 ve kontrol listesi, terim tablosu § 8, kelam.yaml yazıldı; `kitap.py tahlil` testleri önceki sonuçlarla aynı (17/41, 37/186) | Opus |

## Sıradaki adımlar
1. (İsteğe bağlı) Fasl'daki 10 tutarsız atıfta adın mı numaranın mı yanlış olduğunu âyet metnine bakarak tek tek çöz.
2. (İsteğe bağlı) Mevâkıf'ın 2015 ya da 2021 baskısı bulunursa *Ta'rîfât* notlarının orada olup olmadığına bak.

## Açık sorular
- "Cürcani ve ibn hazm" mesajı önceki kalıba göre yorumlandı; kullanıcı başka bir şey istediyse ayarlanacak.
- Fasl not 182 (el-Messîse "Dımeşk nahiyesi") doğrulanmadı.
- Müstasfâ'daki üç atlamanın Bulak neşrinde olup olmadığı (eski açık soru) hâlâ kontrol edilmedi.

## Elle kontroller
