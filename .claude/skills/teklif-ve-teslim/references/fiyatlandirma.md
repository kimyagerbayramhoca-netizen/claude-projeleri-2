# Fiyatlandırma

Amaç: tutarlı, savunulabilir ve zarar ettirmeyen fiyat. Piyasa ücretleri hızla değişir; buradaki çarpanlar yöntemdir, rakam değil. Kullanıcının saat ücretini bir kez sor ve `isler/_saglayici.json` yanına (git dışı) not et.

## Yöntem

1. **İşi parçala.** Her parça için iyimser (i), olası (o), kötümser (k) saat tahmini yaz.
2. **Beklenen süre** = (i + 4·o + k) / 6. Toplamı al.
3. **Risk payı** ekle:

   | Durum | Pay |
   |---|---|
   | İş tanıdık, kapsam net | %10 |
   | Kısmen yeni teknoloji ya da belirsiz kapsam | %25 |
   | Müşterinin sistemine bağlanma, eski kod, belirsiz veri | %40 |

4. **Ek kalemler:** proje yönetimi ve iletişim (%10–15), test ve teslim kontrolü (yazılımda %15–25), revizyon turları.
5. **Acele:** standart takvimin yarısında isteniyorsa %30–50 ek.
6. **Tutar** = saat × saat ücreti, yuvarlak bir sayıya yuvarla. İndirim varsa ayrı satırda göster; ücreti düşürme.
7. Kalemleri müşterinin anlayacağı adlarla yaz ("Analiz ve tasarım", "Geliştirme ve test"), iç saat hesabını değil.

## İş türüne göre kontrol listesi

**Yazılım**: kullanıcı rolleri, ekran sayısı, entegrasyonlar, veri taşıma, barındırma kimin, bakım dahil mi, kaynak kod teslim mi, mağaza (App Store / Google Play) yayını dahil mi. Bakım ve barındırma için ayrı aylık teklif ver.

**Belge, kitap, ders özeti** (`genis-ozet-aciklamali-metin`): kaynak sayfa sayısı, çıktı sayfa hedefi, dil, kaynak kimden, biçim (Word/PDF), görsel, baskı hazırlığı. Fiyatı kaynak sayfa ya da çıktı sayfası başına vermek kolaydır. Telif notu: [hukuk-notlari.md](hukuk-notlari.md).

**PCB** (`pcb-tasarim`): katman sayısı, kart boyutu, parça sayısı, yüksek gerilim/akım, RF, üretim paketi (Gerber, BOM, CPL) dahil mi, prototip siparişi ve parça bedeli kimin. Üretim ve parça bedelini **ayrı kalem** ya da kapsam dışı yaz; döviz kuruna bağlıdır.

## Ödeme planı

- Küçük iş (tek parça): %50 onayda, %50 kabulde.
- Orta/büyük iş: %30–40 onayda, ara aşama(lar)da, %30 kabulde.
- Son taksit koşulunu yalnız imzaya bağlamayın: "Kabulde (tutanağın imzalanması ya da kabul süresinin bildirimsiz dolması, hangisi önceyse)". Müşteri imzalamazsa ödeme kilitlenmesin.
- Yeni ve tanımadığınız müşteride ön ödeme almadan başlamayın.

## Teklifte yazılması gerekenler (belge.py zorunlu tutar)
Kapsam, kapsam dışı, teslim edilecekler, takvim, kalemler, ödeme planı (toplam %100), revizyon hakkı, kabul süresi, hata giderme süresi, fikri hak seçimi, kişisel veri.
