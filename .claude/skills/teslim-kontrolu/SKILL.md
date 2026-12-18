---
name: teslim-kontrolu
description: Müşteriye ya da satışa gidecek her işin son kapısı. "Teslim et", "müşteriye gönder", "bitti mi", "satışa hazır mı", "son kontrol" dendiğinde ve bir işin çıktısı kullanıcıya teslim edilmeden önce mutlaka kullan. Yazılım, belge (PDF/Word) ve PCB üretim paketlerini otomatik denetler, TESLIM_KONTROL.md raporu üretir; kesin hata varsa teslimi durdurur.
---

# Teslim kontrolü

Bu işlerden para kazanılıyor. Kural tek: **kapıdan geçmeyen iş teslim edilmez.** Otomatik kontrol hatasızlığı garanti etmez; bu yüzden rapor, makinenin kontrol edemediği noktaları da (ELLE) açıkça listeler.

Betik: `python3 -I .claude/skills/teslim-kontrolu/scripts/teslim_kontrol.py` (depo kökünden; yalnızca Python standart kütüphanesi + PDF için poppler-utils).

## Çalıştırma

| Durum | Komut |
|---|---|
| İş klasörü (tür IS.md etiketlerinden: yazilim / belge / pcb) | `... --is isler/<iş>` |
| Türü elle vermek | `... --is isler/<iş> --tur belge --tur yazilim` |
| Kod başka yerde | `... --is isler/<iş> --tur yazilim --proje <kod klasörü>` (varsayılan `isler/<iş>/kod`) |
| PCB paketi (klasör ya da zip) | `... --is isler/<iş> --tur pcb --proje <uretim_paketi.zip>` (varsayılan `ciktilar/`) |
| İş klasörü olmadan tek denetim | `... --tur pcb --proje paket.zip` |

Rapor `isler/<iş>/TESLIM_KONTROL.md` olarak yazılır. Çıkış kodu: `0` teslim edilebilir, `2` kesin hata var.

## Ne kontrol eder

- **Genel (her iş):** IS.md künyesi; "Teslim edilecekler" maddelerinin hepsi işaretli mi; `ciktilar/` dolu mu; boş ya da "404" içerikli dosya; yer tutucu metin (TODO, FIXME, lorem ipsum, {{…}}); sızan gizli anahtar (AWS, GitHub, sk-, Slack, Google, Stripe, özel anahtar); `.env` dosyası; Türkçe karakterli/boşluklu dosya adı; yanıtlanmamış "Açık sorular".
- **Belge:** her PDF açılıyor mu, sayfa sayısı, yazı tipleri gömülü mü (gömülü değilse başka cihazda bozuk görünür); DOCX/XLSX/PPTX paket yapısı sağlam mı.
- **Yazılım:** README (kurulum + kullanım), lisans/devir, bağımlılık sürümleri sabit mi (kilit dosyası / `==`), sır ve yer tutucu taraması, **otomatik testler gerçekten çalıştırılır** (npm test / pytest / go test / cargo test; test yoksa KALDI), commit edilmemiş değişiklik, IS.md'de "Kabul kriterleri".
- **PCB:** zorunlu Gerber katmanları, iç katmanlar (kicad_pcb'deki katman sayısına göre), Excellon, BOM, CPL, CPL ⊂ BOM, SMD varsa F_Paste, LCSC kodları (boş / `?` ile doğrulanmamış / biçim dışı), boş 3D model dosyaları, dogrulama.json'daki DRC/ERC kanıtı.

## Sonuçları işleme kuralları

1. **KALDI** → düzelt, kapıyı yeniden çalıştır. Kural gevşetmek, testi atlamak/silmek, kontrolü kandırmak (örn. dosyayı yeniden adlandırmak) yasak. Yanlış alarm olduğundan eminsen: satırın sonuna `# teslim-kontrol: yoksay` ekle ve nedenini IS.md "Kararlar"a yaz.
2. **UYARI** → ya düzelt ya da kabul gerekçesini IS.md "Kararlar"a yaz (örn. "LCSC kodu yok: THT parça, elle lehimlenecek").
3. **ELLE** → gerçekten yap; ne yaptığını IS.md "İlerleme günlüğü"ne yaz. Yapmadıysan kullanıcıya teslimde açıkça söyle.
4. Kapı geçince: IS.md künyesini güncelle, kullanıcıya özet ver (kaç kontrol geçti, kabul edilen uyarılar ve gerekçeleri, elle yapılan kontroller), çıktıları dosya olarak gönder.
5. `TESLIM_KONTROL.md` iç belgedir; müşteriye kullanıcı isterse verilir (yazılım işlerinde test raporu olarak işe yarar).

## Betiğin kendisi

Testleri: `python3 -m pytest -q .claude/skills/teslim-kontrolu/tests`. Betiğe yeni kontrol eklerken önce testini yaz (hem yakaladığını hem de temiz durumda yanlış alarm vermediğini göster), sonra gerçek bir iş paketiyle dene.
