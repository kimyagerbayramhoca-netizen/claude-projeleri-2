---
baslik: Kendi skill'lerimin değerlendirmesi
durum: tamamlandi
baslangic: 2026-12-18
guncelleme: 2026-12-18
etiketler: skill, test
---

# Kendi skill'lerimin değerlendirmesi

## Amaç
Kullanıcının kendi yüklediği skill'lerin (claude.ai "My Uploads") Claude Code ortamında gerçekten iş görüp görmediğini test etmek.

## Teslim edilecekler
- [x] `genis-ozet-aciklamali-metin` uçtan uca testi: `ciktilar/Haber-i_Vahid_GENIS_OZET.pdf`, `ciktilar/Haber-i_Vahid_Aciklamali_Tam_Metin.pdf`
- [x] `pcb-tasarim` incelemesi (sonuç: kod eksik, ayrı iş açıldı)

## Bu işe özel kurallar
- Test, skill'in kendi örnek içeriğiyle yapılır; sonuç sayfa görüntüsüne bakılarak doğrulanır.

## Bağlam ve kaynaklar
- Skill'ler bu ortamda `/root/.claude/plugins/synced/.../` altında (her oturumda hesaptan eşitlenir).
- `genis-ozet-aciklamali-metin`: SKILL.md 167 satır; betikler `build.js`, `check.py`, `hazirla.py`, `to_pdf.py`; örnek `references/ornek/`.

## Kararlar
| Tarih | Karar | Neden |
|---|---|---|
| 2026-12-18 | genis-ozet skill'i olduğu gibi kalır | Testte hatasız çalıştı; değişiklik gerekmiyor |
| 2026-12-18 | pcb-tasarim onarımı ayrı işe taşındı | Kapsamı büyük; kullanıcı sonraya bıraktı |

## İlerleme günlüğü
| Tarih | Ne yapıldı | Model |
|---|---|---|
| 2026-12-18 | genis-ozet: build.js → 2 docx, to_pdf.py → 2 PDF (4'er sayfa); âyet/hadis kutuları ve Arapça görsel olarak kontrol edildi. `fonts-hosny-amiri` kuruldu | Opus |
| 2026-12-18 | pcb-tasarim: SKILL.md (296 satır) okundu; `pcbkit.py`/`build.py` pakette yok | Opus |

## Sıradaki adımlar
1. PCB skill'i için: `2026-12-18-pcb-tasarim-skillinin-onarimi` işine bakın.

## Açık sorular
- 
