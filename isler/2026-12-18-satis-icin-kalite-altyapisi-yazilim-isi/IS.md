---
baslik: Satış için kalite altyapısı: yazılım işi ve teslim kontrolü
durum: tamamlandi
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
- [x] Bağımsız inceleme (opus-danisman) bulgularının işlenmesi (iki tur: 15 + 17 bulgu)
- [x] main'e birleştirme (PR #3) ve Drive kopyası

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
| 2026-12-18 | İlke: "tanıyamadığım ya da sayamadığım şeyi geçirmem" | İlk sürüm türü bilinmeyen işi, sayılamayan testi, açılamayan zip'i sessizce geçiriyordu |
| 2026-12-18 | Denetlenen şey müşteriye giden arşivdir; testler her paketin temiz kopyasında, bağımlılıklar sıfırdan kurularak koşar | `kod/`'da geçen test, müşterideki paketin çalıştığını kanıtlamaz |
| 2026-12-18 | Çıkış kodu 3 = koşullu: ELLE satırları IS.md `## Elle kontroller`'de `[x]` ile onaylanmadan teslim yok; onay teslim dosyalarının parmak izine bağlı | Elle kontroller rapor sonunda unutulmasın; dosya değişince eski onay geçmesin |
| 2026-12-18 | Açılamayan arşiv (7z, rar, bozuk zip) KALDI | İçeriği denetlenemeyen şey teslim edilmez |
| 2026-12-18 | BOM'daki SMD parça CPL'de yoksa KALDI | Gerçek paketlerde NTC'lerin dizilmeyeceği böyle ortaya çıktı |

## İlerleme günlüğü
| Tarih | Ne yapıldı | Model |
|---|---|---|
| 2026-12-18 | Kapı betiği + 19 test yazıldı, hepsi geçti | Opus |
| 2026-12-18 | Gerçek veriyle deneme: belge işi GEÇTİ (4+4 sayfa, yazı tipleri gömülü); TX ve RX PCB GEÇTİ, LCSC uyarıları paketlerdeki OKUBENI listeleriyle birebir | Opus |
| 2026-12-18 | Gerçek veri iki açık gösterdi, düzeltildi: `C…?` LCSC kodları, 4 katmanlı kartta iç katman Gerber kontrolü | Opus |
| 2026-12-18 | `yazilim-isi` ve `teslim-kontrolu` SKILL.md yazıldı; başvurulan 7 skill adı doğrulandı | Opus |
| 2026-12-18 | Bağımsız inceleme 1. tur: 15 bulgu (3 kritik: tür bilinmezse denetimsiz geçiş, zip içi taranmıyor, çıkış 0 = geçti sayılıyor) | Opus (opus-danisman) |
| 2026-12-18 | Betik yeniden yazıldı; 51 test. Gerçek veri: iş 3 KOŞULLU (önceden denetlenmeden geçiyordu); TX/RX'te yeni gerçek bulgu: NTC'ler BOM'da ama CPL'de yok | Opus |
| 2026-12-18 | Bağımsız inceleme 2. tur: 8 bulgu kapandı, 7 kısmen; 17 yeni bulgu (4 kritik: yazılım zip'i türden tanınmıyor, yalnız ilk paket test ediliyor, `.ZIP` açılmıyor, `\|\| true` geçiyor) | Opus (opus-danisman) |
| 2026-12-18 | Hepsi kırmızı testle sabitlenip düzeltildi: 69 test; denetçinin 7 senaryo betiği beklenen sonucu veriyor; TX/RX ve iş 3 regresyonu değişmedi | Opus |
| 2026-12-18 | Drive'a yüklendi (iş klasörü, skill'ler, CLAUDE.md); PR #3 açıldı, kullanıcı birleştirdi (merge `2e7171e`). İş tamamlandı | Opus |

## Sıradaki adımlar
1. İlk gerçek yazılım işinde `yazilim-isi` akışını uçtan uca dene; aksayan adımları skill'e geri yaz.

## Açık sorular
- 
