---
baslik: Satış için kalite altyapısı: yazılım işi ve teslim kontrolü
durum: aktif
baslangic: 2026-12-18
guncelleme: 2026-12-18
etiketler: altyapi, yazilim, kalite
---

# Satış için kalite altyapısı: yazılım işi ve teslim kontrolü

## Amaç
Satılacak bütün işler (yazılım, belge, PCB) için müşteriye hiçbir şeyin otomatik kontrolden geçmeden gitmediği bir teslim kapısı ve müşteri yazılımı için aşamalı bir geliştirme akışı.

## Teslim edilecekler
- [x] `teslim-kontrolu` skill'i: `.claude/skills/teslim-kontrolu/` (SKILL.md + `scripts/teslim_kontrol.py` + testler)
- [x] `yazilim-isi` skill'i: `.claude/skills/yazilim-isi/SKILL.md`
- [x] Kurallara bağlama: kök `CLAUDE.md` ve `is-yonetimi` SKILL.md
- [ ] Bağımsız inceleme (opus-danisman) bulgularının işlenmesi
- [ ] main'e birleştirme ve Drive kopyası

## Bu işe özel kurallar
- Kapı betiği yalnızca Python standart kütüphanesi kullanır (her ortamda çalışsın).
- Yeni kontrol: önce testi (yakalıyor + temiz durumda yanlış alarm yok), sonra gerçek veriyle deneme.

## Bağlam ve kaynaklar
- Kullanıcı: "Bu işlerden satış yapılıp para kazanılacak, o yüzden kusursuz olmalı." Program yazmak da iş türlerine eklendi.
- Gerçek deneme verisi: kullanıcının TX/RX PCB paketleri, `genis-ozet` PDF'leri.

## Kararlar
| Tarih | Karar | Neden |
|---|---|---|
| 2026-12-18 | Sonuç düzeyleri GEÇTİ / KALDI / UYARI / ELLE | Makinenin kontrol edemediği noktalar gizlenmesin, açıkça listelensin |
| 2026-12-18 | Test yoksa yazılım KALDI | Satılan yazılımın çalıştığı kanıtsız kalmasın |
| 2026-12-18 | Satır içi `teslim-kontrol: yoksay` işareti; gerekçe IS.md'ye | Bilinçli istisna mümkün ama izli olsun |
| 2026-12-18 | LCSC kodunda `?` geçen değer "doğrulanmamış" sayılır | RX paketinde `C902384?` gibi değerler ilk sürümde gözden kaçtı |
| 2026-12-18 | Kod `isler/<iş>/kod/` altında; ayrı müşteri deposu yalnızca kullanıcı isterse | Basit işler tek yerde; büyük işler temiz devir için ayrı depo |

## İlerleme günlüğü
| Tarih | Ne yapıldı | Model |
|---|---|---|
| 2026-12-18 | Kapı betiği + 19 test yazıldı, hepsi geçti | Opus |
| 2026-12-18 | Gerçek veriyle deneme: belge işi GEÇTİ (4+4 sayfa, yazı tipleri gömülü); TX ve RX PCB GEÇTİ, LCSC uyarıları paketlerdeki OKUBENI listeleriyle birebir | Opus |
| 2026-12-18 | Gerçek veri iki açık gösterdi, düzeltildi: `C…?` LCSC kodları, 4 katmanlı kartta iç katman Gerber kontrolü | Opus |
| 2026-12-18 | `yazilim-isi` ve `teslim-kontrolu` SKILL.md yazıldı; başvurulan 7 skill adı doğrulandı | Opus |
| 2026-12-18 | Bağımsız inceleme başlatıldı | Opus (opus-danisman) |

## Sıradaki adımlar
1. İnceleme bulgularını işle, testleri ve gerçek veri denemesini yeniden çalıştır.
2. Commit, PR, birleştirme; Drive'a yükleme.
3. İlk gerçek yazılım işinde `yazilim-isi` akışını uçtan uca dene; aksayan adımları skill'e geri yaz.

## Açık sorular
- 
