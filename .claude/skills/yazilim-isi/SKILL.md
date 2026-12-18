---
name: yazilim-isi
description: Müşteri ya da satış için program, uygulama, betik, web sitesi, API, bot veya otomasyon yazarken kullan. İstekten teslim paketine kadar aşamalı, kapılı akış: kabul kriterleri, test önce geliştirme, kod ve güvenlik incelemesi, bağımlılık ve sır taraması, belgeleme, sürümleme ve teslim-kontrolu. "Program yaz", "uygulama yap", "şu işi otomatikleştir", "müşteri için yazılım" dendiğinde kullan.
---

# Yazılım işi

Satılacak yazılımda hedef: müşteri ne istediyse o, kanıtlanmış biçimde çalışır; kurulumu ve kullanımı yazılıdır; içinde sır, yer tutucu, kırık test yoktur. Her aşamanın bir **kapısı** var; kapı geçilmeden sonraki aşamaya geçilmez.

## Aşama 0 — İş klasörü
`is-yonetimi` ile iş klasörü aç (etiketlere `yazilim` ekle). Kod `isler/<iş>/kod/` altında durur. Büyük ya da süreklilik isteyen işlerde kullanıcı isterse müşteriye ayrı özel depo açılır (yalnızca kullanıcı isterse).

## Aşama 1 — Gereksinim → kabul kriterleri
IS.md'ye şu bölümü ekle ve doldur:

```
## Kabul kriterleri
1. <ölçülebilir davranış: "X girdisi verilince Y çıktısı/ekranı oluşur">
2. ...

## Kriter → test
| Kriter | Test | Durum |
|---|---|---|
```

- Her kriter test edilebilir olmalı ("hızlı olsun" değil, "1000 kayıt 2 sn içinde listelenir").
- Kapsam dışı olanları "Bu işe özel kurallar"a yaz (sonradan "bunu da yapsaydın" tartışmasını önler).
- Platform, dil, çalışacağı ortam, veri hacmi, kişisel veri işlenip işlenmediği belirsizse kullanıcıya **tek seferde** kısa sorular sor.
- **Kapı:** kriterler yazılı ve kullanıcı onaylı.

## Aşama 2 — Tasarım
- Basit iş (tek dosya, tek akış): tasarım notu IS.md "Kararlar"da 2-3 satır.
- Birden çok bileşen, veritabanı, ödeme, kimlik doğrulama, dış servis varsa: kısa mimari notu + ana oturum Sonnet ise `opus-danisman`'a plan incelemesi.
- Bağımlılık seçimi: bakımı süren, yaygın, lisansı uygun (GPL ise müşteriye etkisini yaz) kütüphaneler; sürümler kilit dosyasıyla sabitlenir.
- **Kapı:** tasarım kararları gerekçeleriyle IS.md'de.

## Aşama 3 — Geliştirme (test önce)
- Her kabul kriteri için önce başarısız test, sonra kod (`engineering-skills:tdd-guide`). "Kriter → test" tablosunu doldur.
- Hata düzeltirken `engineering-skills:red-green-proof`: düzeltmeden önce kırmızı test, düzeltme, geri alınca tekrar kırmızı.
- Kenar durumları: boş girdi, hatalı girdi, Türkçe karakter (İ/ı, ş, ğ), büyük veri, ağ kesintisi, dosya yoksa.
- Hata mesajları kullanıcıya anlaşılır Türkçe (müşteri başka dil istemedikçe); gizli bilgi/iz yığını kullanıcıya gösterilmez.
- Sırlar (API anahtarı, parola) koda yazılmaz: ortam değişkeni + `.env.example`.
- **Kapı:** bütün testler yeşil; her kriterin en az bir testi var.

## Aşama 4 — İnceleme
- `/code-review` (yerleşik) ve gerekirse `engineering-skills:code-reviewer`.
- Girdi alan, ağa açılan, dosya yazan, ödeme/kimlik işleyen her işte `/security-review`.
- Bağımlılık açığı ve lisansı: `engineering-advanced-skills:dependency-auditor` + ekosistemin kendi aracı (`npm audit`, `pip-audit`, `cargo audit`) erişilebiliyorsa.
- Commit'ler: `engineering-advanced-skills:commit-craft` (sır kapısı dahil).
- Canlıya çıkacaksa: `engineering-advanced-skills:ship-gate`.
- **Kapı:** engelleyici bulgu kalmadı; kabul edilen bulgular gerekçesiyle IS.md "Kararlar"da.

## Aşama 5 — Teslim paketi
`kod/` içinde:
- `README.md` (Türkçe): ne yapar, gereksinimler, **kurulum** (sıfırdan, kopyala-yapıştır komutlar), **kullanım** (örneklerle), yapılandırma (`.env.example` alanları), sık sorunlar, destek/iletişim.
- `LICENSE` ya da devir notu: müşteriyle anlaşılan kullanım/devir şartı (anlaşma yoksa kullanıcıya sor; hukuki metin için avukat önerisi).
- `CHANGELOG.md` ve sürüm etiketi (ilk teslim `v1.0.0`; `engineering-advanced-skills:changelog-generator`).
- Kilit dosyası (package-lock.json, uv.lock/poetry.lock ya da `==` sabitli requirements.txt, go.sum, Cargo.lock).
- Kişisel veri işleniyorsa README'de "Kişisel veriler" bölümü: hangi veri, nerede saklanıyor, ne kadar süre. KVKK yükümlülüklerini (aydınlatma metni, açık rıza, saklama) kullanıcıya hatırlat; hukuki tavsiye verme.
- `ciktilar/` içine müşteriye gidecek paket: `<urun>-v1.0.0.zip` (`.git`, `node_modules`, `.env`, önbellekler hariç) + gerekiyorsa derlenmiş sürüm.
- Testler pakete dahil olmalı: teslim kapısı testleri `kod/` üzerinde değil, **zip'in temiz kopyasında** (bağımlılıklar sıfırdan kurularak) çalıştırır. Testi olmayan paket kapıdan geçmez.
- **Temiz ortam denemesi:** paketi geçici bir klasöre aç, README'deki kurulum adımlarını harfiyen uygula, testleri ve örnek kullanımı çalıştır. Çalışmazsa README ya da paket düzeltilir.

## Aşama 6 — Teslim kapısı
`python3 -I .claude/skills/teslim-kontrolu/scripts/teslim_kontrol.py --is isler/<iş> --tur yazilim`
Çıkış kodu `0` olana kadar teslim yok (`teslim-kontrolu` skill'indeki kurallar): KALDI'lar düzeltilir; `3` (koşullu) ise kod incelemesi, güvenlik incelemesi ve kriter-test eşlemesi gerçekten yapılıp IS.md `## Elle kontroller` altında `[x]` ile onaylanır. Sonra kullanıcıya: paket dosyası, kısa teslim özeti (ne yapıldı, kriterlerin hepsi hangi testle doğrulandı, bilinen sınırlar, kabul edilen uyarılar).

## Yasaklar
- Çalıştırmadığın testi "geçti" diye raporlamak; testi atlamak, silmek, `skip` etmek ya da beklenen değeri koda uydurmak.
- Müşterinin görmediği "geçici" çözümler, sahte veri, sabit kodlanmış cevaplar.
- Lisansı belirsiz kod/kütüphane kopyalamak.
- Kullanıcıya sormadan kapsamı genişletmek ya da daraltmak.
