---
name: teklif-ve-teslim
description: Türkiye'deki şirket, şahıs işletmesi ya da kamu müşterisine fiyat teklifi, ek iş teklifi ve teslim tutanağı hazırlar (Word + PDF). "Teklif hazırla", "fiyat ver", "müşteri ne kadar tutar diye sordu", "ek iş çıktı", "teslim tutanağı", "işi teslim ediyorum", "kabul yazısı" denince kullanılır. KDV, stopaj ve tevkifat hesabı; kapsam, kabul, ödeme vadesi, fikri hak devri (FSEK 48, 52) ve KVKK maddeleri hazır. Tutanak, teslim-kontrolu kapısı geçmeden üretilmez. Tüketiciye (bireysel müşteriye) satış bu sürümde desteklenmez.
---

# Teklif ve teslim

Satılan her işin ticari iki ucu: işe başlamadan **teklif**, iş bitince **teslim tutanağı**. İkisi de müşteriye gider; bu yüzden kusursuz, tutarlı ve hesabı doğru olmalı.

> ⚖️ **Bu skill avukat ya da mali müşavir yerine geçmez.** Hazır şartlar genel amaçlıdır. Büyük tutarlı işlerde, tüketiciye satışta, kamu kurumunda ve kişisel veri işlenen işlerde metni bir avukata, vergi kalemlerini mali müşavire gösterin. Kullanıcıya bunu her yeni teklifte bir cümleyle hatırlat.

## Gizlilik (önce bunu oku)

Bu depo **herkese açık** (public). Satılan işin teslim dosyaları, müşterinin verdiği kaynaklar, teklif ve tutanak (müşteri adı, vergi no, IBAN) depoya **girmez**; aksi hâlde teklifteki gizlilik maddesi daha imzalanmadan çiğnenir ve devredilen eser kamuya açılmış olur.

- `belge.py ornek` (ve `teklif`, `teslim`) iş klasörüne otomatik `.gitignore` yazar: `ciktilar/`, `kaynaklar/`, `teklif/`, `teslim/`, `TESLIM_KONTROL.md`. Bu dosyayı silme; `git add -f` kullanma. Kökteki `.gitignore` ayrıca `isler/*/teklif/`, `isler/*/teslim/`, `isler/_saglayici.json`'u dışlar.
- Commit etmeden önce `git status` ile müşteri dosyası olmadığını gör.
- Kalıcı kopya: belgeleri ve teslim dosyalarını kullanıcıya dosya olarak gönder (SendUserFile) ve cihazına indirip saklamasını söyle. Konteyner geçicidir. Drive'a yükleme kapalıdır (`CLAUDE.md`).
- IS.md'ye yalnız **teklif no, durum, tarih** yaz; tutarı ve müşterinin adını yazma (ticari sır). Müşteriyi kısa bir takma adla an. Kişisel veri (ad soyad, telefon, adres, TC kimlik no) hiçbir zaman.
- Müşterinin kişisel verisini Claude'a, Drive'a ya da başka bir yurt dışı hizmete verme (KVKK md. 9); anonim ya da örnek veriyle çalış.
- En güvenlisi depoyu gizli (private) yapmak; kullanıcıya öner.

`isler/_teklif_kayit.csv` yalnız numara ve tarih tutar (müşteri bilgisi yok). Numara aldıktan sonra bu dosyayı **hemen commit et**: konteyner geçici olduğu için aksi hâlde aynı numara tekrar verilebilir.

## Akış

```
talep → 1 kapsam → 2 fiyat → 3 teklif (belge.py teklif) → müşteri onayı → iş
      → teslim-kontrolu çıkış 0 → 4 teslim tutanağı (belge.py teslim) → kabul süresi → son ödeme
```

Komutlar depo kökünden: `B=.claude/skills/teklif-ve-teslim/scripts/belge.py`

### 1. Kapsam
- İş klasörü yoksa önce `is-yonetimi` ile aç.
- Müşteriden öğren ve IS.md'ye yaz: ne isteniyor, ne teslim edilecek, ne zaman, kabul ölçütü ne. Belirsizse **sor**, tahminle teklif verme.
- Müşteri türü: `sirket`, `sahis_isletmesi` ya da `kamu`. Hukuki sonuçları farklıdır: [references/hukuk-notlari.md](references/hukuk-notlari.md).
- **Tüketici** (işi kendi kişisel ihtiyacı için alan kişi) ise belge.py teklif üretmez: 6502 sayılı Kanun ön bilgilendirme formu, cayma hakkı bilgisi ve tüketiciye uygun şartlar ister. Kullanıcıya avukata hazırlatmasını söyle.
- Para birimi kural olarak **TL**. Döviz yalnız 32 sayılı Karar istisnalarında (`doviz_istisnasi`); yurt içindeki müşteriye yurt içinde yapılan iş için döviz kullanılmaz.
- **Kapsam dışı** listesi zorunlu: anlaşmazlıkların çoğu "bu da dahil sanmıştım"dan çıkar.
- Kişisel veri işlenecek mi (müşterinin müşteri listesi, öğrenci kayıtları, sağlık verisi…)? Açıkça `true`/`false` seçilir.

### 2. Fiyat
[references/fiyatlandirma.md](references/fiyatlandirma.md): iş türüne göre saat tahmini, risk payı, revizyon, acele ücreti. Kalemleri saat × ücret ya da sabit kalem olarak yaz. Vergi düzenini (fatura mı serbest meslek makbuzu mu, stopaj, tevkifat) kullanıcının mali müşaviriyle bir kez netleştir ve `isler/_saglayici.json` yanına not et.

### 3. Teklif
```bash
python3 -I $B ornek isler/<iş>            # isler/<iş>/teklif/T-2026-NNN.json taslağı, sıradaki numarayla
# ‹doldurun› yazan her alanı doldur
python3 -I $B hesap isler/<iş>/teklif/T-2026-NNN.json    # tutarları gör
python3 -I $B teklif isler/<iş>/teklif/T-2026-NNN.json   # doğrula → .docx + .pdf
```
- Doğrulama hatası varsa belge **üretilmez** (çıkış 2): eksik alan, yer tutucu, ödeme oranları toplamı ≠ 100, geçersiz KDV ya da tevkifat oranı, `1.250` gibi belirsiz tutar, dövizde istisna yok, tüketici müşteri, `teklif_no` ile dosya adının farklı olması vb.
- `musteri.tur`, `fikri_mulkiyet` ve `kisisel_veri` taslakta **boş** gelir: her teklifte bilerek seçilir.
- Çıkan **UYARI** satırlarını kullanıcıya aynen ilet (tüketici, kamu, KVKK, döviz, stopaj, yetki maddesi).
- Sağlayıcı bilgisini her seferinde yazmamak için bir kez `isler/_saglayici.json` oluştur (`ad, adres, vergi_dairesi, vergi_no, eposta, telefon, banka, iban, hesap_sahibi`); `ornek` onu kullanır.
- Ek iş / değişiklik: `python3 -I $B ornek isler/<iş> --ek T-2026-NNN` → `E-2026-NNN`, başlıkta ana teklif no yazar.
- Teklifi müşteriye göndermeden önce teslim kapısından geçir: `python3 -I .claude/skills/teslim-kontrolu/scripts/teslim_kontrol.py --tur belge --proje isler/<iş>/teklif --rapor <scratchpad>/teklif_kontrol.md` ve PDF'in sayfa görüntüsüne bak.
- Alanların tam listesi ve anlamı: [references/sartlar.md](references/sartlar.md).

### 4. Teslim tutanağı
```bash
python3 -I $B teslim isler/<iş> --teklif teklif/T-2026-NNN.json [--acik "bilinen sınır"]...
```
- Önce `teslim-kontrolu` kapısını kendisi çalıştırır; **çıkış 0 değilse tutanak üretilmez**.
- İçerik: `ciktilar/` içindeki her dosyanın adı, boyutu ve SHA-256 özeti (müşteri için doğrulama komutuyla); IS.md'deki kabul kriterleri; bilinen sınırlar; kabul (itiraz) süresinin bitiş tarihi; ücretsiz hata giderme süresi; **fikri hak devir ya da ruhsat beyanı**; son taksit; imza alanları.
- **Fikri haklar tutanakla geçer** (FSEK md. 48/3: henüz yapılmamış eser üzerinde tasarruf batıldır; md. 52: yazılı şekil). Kullanıcıya söyle: tutanağı sağlayıcı olarak **ıslak imza ya da güvenli elektronik imzayla** imzalasın; düz e-posta onayı yetmez. İmzalı belge damga vergisi doğurabilir (mali müşavir).
- `--taslak` yalnız iç inceleme içindir: belgeye kırmızı "TASLAK" yazar, müşteriye gitmez.
- Müşteri tutanağı imzalayınca ya da kabul süresi itirazsız geçince IS.md'de durumu güncelle.

## IS.md'ye yazılacaklar

`## Ticari bilgiler` bölümü (şablonda var):

| Alan | Örnek |
|---|---|
| Teklif | T-2026-003 · 18.12.2026 · onaylandı 20.12.2026 |
| Ek teklif | E-2026-001 · … |
| Ödemeler | 1. taksit alındı 21.12 · 2. taksit bekliyor |
| Teslim | T-2026-003-TT · 25.01.2027 · kabul süresi 01.02.2027 |

Tutarlar ve müşterinin adı IS.md'ye yazılmaz (depo herkese açık); teklif dosyasında durur.

## Sık hatalar
- Kapsamı belirsiz bırakmak ("site yapılacak"): sayfa sayısı, özellikler, içerik kimden, kaç dil yaz.
- Revizyonu sınırsız bırakmak.
- Fikri hak devrini "tüm haklar" diye yazmak: FSEK 52 hakların **ayrı ayrı** sayılmasını ister; şablon bunu yapar.
- Son taksiti yalnız "tutanak imzalanınca" koşuluna bağlamak: müşteri imzalamazsa ödeme kilitlenir. Şablonun varsayılanı "Kabulde (imza ya da kabul süresinin bildirimsiz dolması, hangisi önceyse)".
- Stopajlı/tevkifatlı işte müşteriye brüt tutarı "ödenecek" diye göstermek: şablon brüt ve hesaba ödenecek tutarı ayrı sütunda verir.
- Müşteri verisini yurt dışındaki bir yapay zekâ ya da bulut hizmetine yüklemek (KVKK md. 9). Müşterinin "onay vermesi" bunu yasal yapmaz.

## Test
`python3 -m pytest .claude/skills/teklif-ve-teslim/tests -q` (LibreOffice ve poppler varsa PDF testleri de çalışır).
