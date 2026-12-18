# Teklif JSON alanları ve şartlar

`belge.py ornek` taslağı yazar; `‹doldurun›` kalan her alan hatadır.

## Alanlar

| Alan | Zorunlu | Açıklama |
|---|---|---|
| `teklif_no` | ✔ | `T-YYYY-NNN`; ek iş `E-YYYY-NNN`. Dosya adı olarak kullanılır. |
| `ana_teklif_no` | | Ek iş teklifinde ana teklif. Başlık "EK İŞ / DEĞİŞİKLİK TEKLİFİ" olur. |
| `tarih` | ✔ | `YYYY-AA-GG` |
| `gecerlilik_gun` | ✔ | ≥ 1. Bitiş tarihi belgeye yazılır (TBK md. 3). |
| `para_birimi` | | `TRY` (varsayılan), `USD`, `EUR`. Dövizde `doviz_istisnasi` zorunlu: `musteri_yurt_disinda_yerlesik`, `turk_vatandasi_olmayan_taraf`, `ihracat_doviz_kazandirici`, `yurt_disinda_ifa` (32 sayılı Karar). |
| `saglayici` | ✔ | `ad`, `adres`, `eposta` ya da `telefon` zorunlu; `vergi_dairesi`, `vergi_no`, `banka`, `iban`, `hesap_sahibi`. |
| `musteri` | ✔ | `ad`, `tur` (`sirket` / `sahis_isletmesi` / `kamu`; tüketici bu sürümde desteklenmiyor); `yetkili`, `adres`, vergi bilgileri, iletişim. |
| `is_tanimi` | ✔ | 1–3 cümle. |
| `kapsam`, `kapsam_disi`, `teslim_edilecekler` | ✔ | Boş olmayan madde listeleri. |
| `takvim` | ✔ | `[{"asama", "sure"}]`; `takvim_notu` isteğe bağlı. |
| `kalemler` | ✔ | `[{"aciklama", "miktar" > 0, "birim", "birim_fiyat"}]`. Binlik ayırıcı **kullanmayın** (`1250` ya da `1250,50`); `1.250` belirsiz diye reddedilir. Para alanlarında en fazla 2 ondalık. |
| `indirim` | | Tutar; ara toplamı geçemez. |
| `kdv_orani` | | 0, 1, 10, 20 (varsayılan 20). 0 ise `kdv_istisna_gerekcesi` zorunlu ve belgeye yazılır. |
| `kdv_tevkifati` | | `"2/10"`, `"3/10"`, `"4/10"`, `"5/10"`, `"7/10"`, `"9/10"`, `"10/10"`; müşteri öder, net tutardan düşülür. |
| `stopaj_orani` | | Serbest meslekte genellikle 20 (GVK 18 işlerinde 17); müşteri keser. Kesinti varsa ödeme planında brüt ve hesaba ödenecek tutar ayrı sütunlarda çıkar. |
| `odeme_plani` | ✔ | `[{"oran", "kosul"}]`, oranlar toplamı tam 100. Kuruş farkı son taksite. Son taksit koşulunu imzaya bağlamayın: "Kabulde (tutanağın imzalanması ya da kabul süresinin bildirimsiz dolması, hangisi önceyse)". |
| `odeme_vadesi_gun` | | Koşuldan sonra ödeme süresi (varsayılan 7, en çok 90). Süre bitince ihtarsız temerrüt. |
| `revizyon_hakki` | ✔ | Kabul süresi içinde talep edilen ücretsiz revizyon turu sayısı (0 olabilir). |
| `kabul_suresi_gun` | ✔ | ≥ 1. Teslimden sonra ayıp bildirme süresi (TBK md. 474, 477). |
| `garanti_gun` | ✔ | Kabulden sonra ücretsiz hata giderme süresi (0 olabilir). `destek` ek açıklama. |
| `ek_is_saat_ucreti` | | Kapsam dışı işler için saat ücreti. |
| `fikri_mulkiyet` | ✔ | `devir` (FSEK 21–25 hakları tek tek; teklif taahhüt eder, devir tutanaktaki imzalı beyanla olur; sağlayıcının genel araçları kendisinde kalır) ya da `lisans` (münhasır olmayan çoğaltma ve işleme ruhsatı; diğer haklar sağlayıcıda). Taslakta varsayılan yok. |
| `kisisel_veri` | ✔ | `true` / `false` (taslakta varsayılan yok). `true` ise KVKK maddesi eklenir: veri yurt dışı hizmetlere aktarılmaz, anonim çalışılır. |
| `yetkili_mahkeme` | | Örn. `"Ankara"`. HMK 17 uyarısı verilir (yalnız tacirler ve kamu arasında geçerli). |
| `ek_sartlar` | | `[{"baslik", "metin"}]` işe özel maddeler. |

## Hazır şartlar (sırasıyla)

1. **Geçerlilik ve onay**: kabulün süre içinde sağlayıcıya ulaşması; takvim günü ve TBK 93.
2. **Kapsam ve ek işler**.
3. **Revizyon**: kabul süresi içinde, kaç tur; yeni özellik revizyon değildir.
4. **Müşterinin katkısı**.
5. **Teslim ve kabul**: teslim işin iletilmesiyle olur, tutanakla belgelenir; açık ve gizli ayıp (TBK 474, 477).
6. **Hata giderme ve destek**.
7. **Ödeme ve gecikme**: vade, ihtarsız temerrüt, yasal faiz, 15 gün gecikmede işi durdurma; stopaj/tevkifat; dövizde TCMB kuru.
8. **Fikri haklar**: devir taahhüdü ya da ruhsat; imzalı beyan şartı (FSEK 48, 52).
9. **Gizlilik**.
10. **Kişisel veriler** (yalnız `kisisel_veri: true`).
11. **Sorumluluk**: kast ve ağır ihmal dışında ödenen bedelle sınırlı; dolaylı zarar hariç.
12. **Sözleşmenin sona ermesi**: TBK 484.
13. **Bildirimler**: e-posta adresleri; kanuni şekil saklı.
14. **Uyuşmazlık** (yalnız `yetkili_mahkeme` verilmişse).
15. **Bütünlük**.
16. `ek_sartlar`.

Ek iş teklifinde yalnız 1, "Ana teklifle ilişki" (ana teklifin şartları geçerli, çelişkide ek teklif öncelikli), 7 ve `ek_sartlar` basılır.

Teslim tutanağında: dosyalar ve SHA-256 (gizli dosyalar hariç; doğrulama komutu yazılı), kalite kontrol, kabul kriterleri, kabul süresi, **fikri hak devir ya da ruhsat beyanı** (sağlayıcı ıslak ya da güvenli e-imzayla imzalar), son taksit (kesinti varsa brüt ve net).

Şart metinlerini değiştirmek gerekirse `belge.py` içindeki `sartlar()` işlevini düzenle ve testleri çalıştır; değişikliği IS.md "Kararlar"a gerekçesiyle yaz.
