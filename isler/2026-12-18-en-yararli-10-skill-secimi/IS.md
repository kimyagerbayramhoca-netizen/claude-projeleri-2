---
baslik: En yararlı 10 skill seçimi
durum: tamamlandi
baslangic: 2026-12-18
guncelleme: 2026-12-18
etiketler: skill, arastirma
---

# En yararlı 10 skill seçimi

## Amaç
Depoda etkin olan 318 skill arasından bir birey veya küçük işletme için en yararlı 10'unu seçmek ve Türkçe kullanım kılavuzu hazırlamak.

## Teslim edilecekler
- [x] Kılavuz: `ciktilar/en-yararli-10-skill.md`

## Bu işe özel kurallar
- Ölçüt: gerçek bir işi çözmesi, ücretli API gerektirmemesi, somut içerik ve çalışan betik içermesi, alan çeşitliliği.
- Kılavuzdaki her iddia SKILL.md'de yazanla uyuşmalı.

## Bağlam ve kaynaklar
- Kaynak: `claude-skills/` (alirezarezvani/claude-skills), 112 eklenti, 9'u etkin (`.claude/settings.json`).
- Benzersiz SKILL.md: 483; etkin 9 eklentide 318.

## Kararlar
| Tarih | Karar | Neden |
|---|---|---|
| 2026-12-18 | 6 yazılım + 4 iş/işletme skill'i | Alan çeşitliliği; mühendislik ağırlıklı havuzda iş tarafı kaybolmasın |
| 2026-12-18 | general-counsel-advisor ve contract-and-proposal-writer ikisi birden alındı | Biri inceler (betikli), biri yazar; örtüşmüyorlar |

## İlerleme günlüğü
| Tarih | Ne yapıldı | Model |
|---|---|---|
| 2026-12-18 | 4 grup paralel tarandı, 20 aday | 4 × Sonnet |
| 2026-12-18 | Yapı denetimi: 318 SKILL.md, açıklaması eksik yok | Haiku |
| 2026-12-18 | 20 adayın dosyaları ve 48 betiği (`--help`) denendi, 10'u seçildi | Opus |
| 2026-12-18 | Kılavuz yazıldı | Sonnet |
| 2026-12-18 | Kılavuz kaynakla karşılaştırıldı, 1 ifade düzeltildi | Opus |

## Sıradaki adımlar
1. (İsteğe bağlı) Seçilen skill'lerden birini gerçek bir işte denemek: örn. `commit-craft` sır taraması, `dependency-auditor`.
2. (İsteğe bağlı) Kılavuza "Kendi skill'lerim" bölümü eklemek (`genis-ozet-aciklamali-metin` ilk üçe girecek düzeyde).

## Açık sorular
- Betikler yalnızca `--help` ile açıldı; gerçek veriyle çalıştırılmadı.
