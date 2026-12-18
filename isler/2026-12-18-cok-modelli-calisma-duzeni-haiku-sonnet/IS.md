---
baslik: Çok modelli çalışma düzeni (Haiku + Sonnet + Opus)
durum: tamamlandi
baslangic: 2026-12-18
guncelleme: 2026-12-18
etiketler: altyapi, claude-code
---

# Çok modelli çalışma düzeni (Haiku + Sonnet + Opus)

## Amaç
Basit işlerin ucuz ve hızlı modellere, karmaşık işlerin Opus'a kendiliğinden dağıtıldığı kalıcı bir çalışma düzeni.

## Teslim edilecekler
- [x] `sonnet-yardimci` ajanı: `.claude/agents/sonnet-yardimci.md`
- [x] `haiku-hizli` ajanı (yalnızca okur): `.claude/agents/haiku-hizli.md`
- [x] `opus-danisman` ajanı (danışman, dosya değiştirmez): `.claude/agents/opus-danisman.md`
- [x] Yönlendirme kuralları: kök `CLAUDE.md`
- [x] Pull request #1 (main'e birleştirme)

## Bu işe özel kurallar
- Tek komutluk veya tek dosyalık işler için ajan başlatılmaz.
- Commit ve push yalnızca ana oturumdan yapılır.
- Ajan çıktıları kullanıcıya sunulmadan önce kontrol edilir.

## Bağlam ve kaynaklar
- `/model` ve `/advisor` komutları sohbete yazılınca etkisiz kalıyor; model, uygulamanın model seçicisinden değiştirilir.
- Ajan dosyaları, oturum açılırken yüklenir. Yeni ajan aynı oturumda hemen değil, sonra kullanılabilir oldu.
- PR: https://github.com/kimyagerbayramhoca-netizen/claude-projeleri-2/pull/1

## Kararlar
| Tarih | Karar | Neden |
|---|---|---|
| 2026-12-18 | Ana oturum Opus, yardımcılar Haiku/Sonnet | Kullanıcı isteği: basit iş Sonnet, karmaşık iş Opus |
| 2026-12-18 | Sonnet ana oturumu için `opus-danisman` eklendi | Daha ucuz modda zor kararlarda Opus'a danışılabilsin |
| 2026-12-18 | Haiku'ya yalnızca Read/Glob/Grep yetkisi | En ucuz modelin dosya değiştirmesi riskli |

## İlerleme günlüğü
| Tarih | Ne yapıldı | Model |
|---|---|---|
| 2026-12-18 | Sonnet ajanı ve CLAUDE.md yazıldı, PR #1 açıldı | Opus |
| 2026-12-18 | Haiku ve Opus ajanları eklendi, kurallar 3 kademeye çıktı | Opus |
| 2026-12-18 | Sonnet ajanı ilk gerçek görevde denendi (skill envanteri), sayıları doğrulandı | Sonnet + Opus |

## Sıradaki adımlar
1. Kullanıcı PR #1'i GitHub'dan birleştirsin; yeni oturumlar main'den açılınca düzen kendiliğinden yüklenir.

## Açık sorular
- 
