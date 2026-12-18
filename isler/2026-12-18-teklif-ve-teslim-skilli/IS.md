---
baslik: Teklif ve teslim skill'i
durum: tamamlandi
baslangic: 2026-12-18
guncelleme: 2026-12-18
etiketler: altyapi,satis,belge
---

# Teklif ve teslim skill'i

## Amaç
Satılan her işte, Türkiye mevzuatına uygun fiyat teklifi, ek iş teklifi ve teslim tutanağını (Word + gömülü yazı tipli PDF) hatasız üreten `teklif-ve-teslim` skill'i. Hesap (KDV, stopaj, tevkifat) otomatik ve test edilmiş; tutanak teslim kapısı geçmeden çıkmaz.

## Teslim edilecekler
- [x] `.claude/skills/teklif-ve-teslim/SKILL.md` (akış, gizlilik, avukat/mali müşavir uyarısı)
- [x] `scripts/belge.py`: `ornek`, `hesap`, `teklif`, `teslim` komutları
- [x] `references/`: `hukuk-notlari.md`, `fiyatlandirma.md`, `sartlar.md`
- [x] `tests/test_belge.py`
- [x] Bağlantılar: `CLAUDE.md`, `is-yonetimi/SKILL.md`, şablona `## Ticari bilgiler`, `.gitignore`
- [x] Bağımsız hukuk/vergi/kod incelemesi (opus-danisman): 4 kritik, 11 önemli, 17 küçük bulgu işlendi

## Bu işe özel kurallar
- Hukuki ve vergisel her iddia dayanağıyla (madde no) yazılır; emin olunmayan iddia yazılmaz.
- Belgelerde "avukata / mali müşavire gösterin" uyarısı kalır; kaldırılmaz.
- Müşteri bilgisi depoya girmez (depo herkese açık).

## Bağlam ve kaynaklar
- Fikir kaynağı (Türkiye'ye uygun değil): `claude-skills/business-growth/skills/contract-and-proposal-writer/SKILL.md`
- Teslim kapısı: `.claude/skills/teslim-kontrolu/scripts/teslim_kontrol.py`

## Kararlar
| Tarih | Karar | Neden |
|---|---|---|
| 2026-12-18 | Teklif açılınca iş klasörüne `.gitignore` (ciktilar, kaynaklar, teklif, teslim, TESLIM_KONTROL.md); IS.md'ye tutar ve müşteri adı yazılmaz | Depo herkese açık: satılan iş, müşteri bilgisi ve tutar sızmamalı; gizlilik maddesi ve FSEK devri boşa çıkmasın (inceleme K1) |
| 2026-12-18 | `isler/_teklif_kayit.csv` depoda (yalnız no ve tarih) | Konteyner geçici; numara çakışmasın |
| 2026-12-18 | Para birimi simgesi yerine "TL" | ₺ glifi Liberation Sans'ta yok, PDF'te başka yazı tipine düşüyordu |
| 2026-12-18 | Tüketiciye satış bu sürümde reddedilir | 6502: ön bilgilendirme ve cayma bilgisi gerekir; kısa zımni kabul tüketicide haksız şart olabilir (inceleme K4) |
| 2026-12-18 | Fikri hak devri teklifte taahhüt, tutanakta sağlayıcının ıslak/güvenli e-imzalı beyanıyla | FSEK 48/3 (yapılmamış eserde tasarruf batıl), FSEK 52 ve TBK 14-15 yazılı şekil (inceleme K2) |
| 2026-12-18 | Dövizde `doviz_istisnasi` zorunlu | 32 sayılı Karar md. 4/g: yurt içi yerleşikler arasında hizmet bedeli kural olarak TL (inceleme K3) |
| 2026-12-18 | Ödeme vadesi + ihtarsız temerrüt + 15 gün gecikmede durdurma; son taksit "kabulde, hangisi önceyse" | Müşteri tutanağı imzalamazsa ödeme kilitlenmesin; TBK 117 (inceleme Ö2) |
| 2026-12-18 | Fesih maddesi TBK 484'e göre (bütün zararlar) | Sağlayıcının kanuni hakkından vazgeçilmiş sayılmasın (Ö1) |
| 2026-12-18 | KVKK: kişisel veri yurt dışı hizmetlere aktarılmaz, anonim çalışılır | Müşteri onayı md. 9 dayanağı değil (Ö4) |
| 2026-12-18 | Stopaj/tevkifatta ödeme planı brüt + hesaba ödenecek sütunlu | Müşteri fazla ödemesin, yanlış kesinti yapmasın (Ö5) |
| 2026-12-18 | `1.250` gibi belirsiz tutar reddedilir; para alanında en fazla 2 ondalık | Sessizce 1,25 TL'lik teklif çıkıyordu (Ö8) |
| 2026-12-18 | Taksitlerde kuruş farkı son taksite | Taksit toplamı genel toplama kuruşu kuruşuna eşit olsun |
| 2026-12-18 | Tutanak, kapı çıkış 0 değilse üretilmez; `--taslak` kırmızı TASLAK yazar | Kalite kapısını atlamanın yolu kalmasın |

## İlerleme günlüğü
| Tarih | Ne yapıldı | Model |
|---|---|---|
| 2026-12-18 | İş açıldı | — |
| 2026-12-18 | belge.py, SKILL.md, references, 49 test (PDF üretimi dahil) yazıldı; örnek teklif ve tutanak üretildi, sayfa görüntüleri kontrol edildi, teklif teslim kapısından KALDI'sız geçti | Opus (ana oturum) |
| 2026-12-18 | Bağımsız inceleme: hukuk maddeleri mevzuat.gov.tr'den, 2026 vergi oranları web'den doğrulandı; 32 bulgu | Opus (opus-danisman) |
| 2026-12-18 | Bulgular işlendi: şart metinleri, doğrulama, net taksit, tutanakta fikri hak beyanı, iş klasörü gizleme; testler 49 → 94 (teslim kapısıyla 163) hepsi geçiyor; örnek teklif (3 sayfa) ve tutanak yeniden üretilip sayfa görüntüleri kontrol edildi; kapı KALDI'sız | Opus (ana oturum) |
| 2026-12-18 | PR #4 açıldı ve kullanıcı tarafından birleştirildi (`3b99f0b`); skill main'de | Opus (ana oturum) |

## Sıradaki adımlar
1. Kullanıcı depoyu gizli (private) yapmayı düşünsün (en güçlü gizlilik önlemi).
2. Şart metinlerini bir kez avukata göstermek: özellikle FSEK 48/3 kurgusu, temerrüt faizi, sorumluluk sınırı.
3. Kullanıcı ilk gerçek teklifte `isler/_saglayici.json` bilgilerini (unvan, vergi no, IBAN) verecek; vergi düzenini (fatura / serbest meslek makbuzu, stopaj) mali müşavirle netleştirecek.

## Açık sorular
- Kullanıcı şirket mi, şahıs işletmesi mi, serbest meslek mi? (KDV, stopaj, belge türü buna bağlı)
- Depo gizli (private) yapılacak mı?
- Daha önce commit edilmiş `ciktilar/` dosyaları (ör. kendi skill değerlendirmesindeki özet PDF) depoda; bunlar kullanıcının kendi işi, müşteri işi değil. Geçmiş temizliği gerekmiyor sayıldı.
- Tüketiciye satış gerekirse: ön bilgilendirme formu ve tüketici şartları (avukatla) ayrı iş.

## Elle kontroller
<!-- teslim-kontrolu raporundaki ELLE satırları buraya eklenir; yalnız gerçekten yapılan kontrol [x] olur. -->
