# Proje talimatları

Kullanıcıyla Türkçe yazış.

## İş klasörleri (her işte geçerli)

Kullanıcının her işi `isler/<YYYY-AA-GG>-<kisa-ad>/` klasöründe, kendi `IS.md` dosyasıyla yürür. Nasıl yapılacağı `is-yonetimi` skill'inde (`.claude/skills/is-yonetimi/SKILL.md`).

- Yeni bir iş başlıyorsa önce iş klasörünü aç (`is-yonetimi`); tek soruluk sohbetler ve bu depo altyapısındaki küçük ayarlar için klasör açma.
- Kullanıcı bir işten söz ediyorsa ya da "devam" diyorsa önce o işin `IS.md`'sini oku. Oradaki "Bu işe özel kurallar" bu dosyadaki genel kurallardan önce gelir.
- **Müşteriye ya da satışa giden hiçbir çıktı `teslim-kontrolu` kapısından geçmeden teslim edilmez.** Yazılım işleri `yazilim-isi` akışıyla yürür.
- Arapçadan (ya da Osmanlıcadan) tercüme işleri `klasik-tercume` skill'inin üslup kurallarıyla yapılır; kitap olarak basılacaksa `islami-kitap` ile birlikte.
- Müşteriye satılan işte işe başlamadan **teklif**, teslimde **teslim tutanağı** `teklif-ve-teslim` skill'iyle hazırlanır. Satılan işin teslim dosyaları, kaynakları, teklif ve tutanağı bu depoya girmez (depo herkese açık); kullanıcıya dosya olarak gönderilir. **Satılacak kitapların kaynakları gizli depodadır:** `kimyagerbayramhoca-netizen/kitap-kaynaklari`. Oturumda yoksa `add_repo` ile (push yetkisiyle) eklenir; kayıt doğrudan `main` dalına yapılır, PR açılmaz. Kendi kuralları oradaki `CLAUDE.md`'dedir.
- **Drive'a yükleme yapılmaz** (kullanıcı, 30 Aralık 2026: depolama sorunu). Skill'lerdeki ve iş dosyalarındaki "Drive'a yükle" adımları kullanıcı yeniden isteyene kadar atlanır, dosyalar sohbete gönderilir. Drive'da duran eski dosyalar okunabilir; kullanıcı onaylamadan silinmez. Kalıcı yeri olmayan kaynak dosya kullanıcıya açıkça söylenir; bulut kabı geçicidir.
- Bir işte çalıştığın her oturumun sonunda `IS.md`'yi güncelle (ilerleme günlüğü, kararlar, sıradaki adımlar) ve dizini yenile. Bütün işlerin listesi: `isler/README.md`.

## Parça parça çalışma (her işte geçerli)

Kullanıcı işlerin tek seferde yapılmasını istemiyor; işler parça parça, gerekirse sayfa sayfa ya da paragraf paragraf yürür.

- İşe başlarken işi küçük parçalara böl ve listeyi `IS.md`'nin "Sıradaki adımlar" kısmına yaz. Yazı ve tercüme işinde parça en çok bir sayfadır, ağır metinde bir paragraftır. Öbür işlerde tek başına görülüp denenebilen en küçük adımdır.
- Her turda bir parça yap, sonucu göster ve dur. Sıradaki parçanın ne olduğunu tek cümleyle söyle; kullanıcı "devam" deyince ona geç.
- Kullanıcının düzeltmesini önce o parçaya, sonra kalan parçalara uygula. Kural hâline gelen düzeltmeyi `IS.md`'nin "Bu işe özel kurallar" kısmına yaz.
- Kullanıcı bir iş için açıkça "hepsini yap" ya da "durmadan devam et" derse o işte durmadan ilerle. Tek adımlık küçük işler bölünmez.

## Doğruluk (her işte geçerli)

Kullanıcı uydurma bilgi, yanlış atıf, kaynaktan eksiltme ve yapılmamış işi yapılmış gösterme istemiyor. Aşağıdaki özet her cevapta geçerlidir. Tam metin ve alan kuralları `dogruluk` skill'indedir; belge, tercüme, araştırma, veri, kod, elektronik ve sağlık işlerine başlarken onu aç. Parantez içindeki numaralar oradaki kurallardır.

- Emin değilsen ya da bilgi kaynakta yoksa söyle; boşluğu tahminle doldurma (1).
- Kullanıcı belge verdiyse yalnız ondan yaz: kaynakta olmayanı ekleme, olanı atlama (2, 3).
- Kaynağa ya da araç çıktısına dayanmayan bilgiyi `[GENEL BİLGİ]`, `[ÇIKARIM]` ya da `[DOĞRULANAMADI]` diye işaretle (4).
- İsim, tarih, sayı, sayfa, hadis ve âyet numarası, alıntı, Arapça metin, künye, URL, doz, bileşen değeri, fiyat ve sürüm bilgisini ezberden yazma; kaynaktan al ya da araçla doğrula. Atıf uydurma (5, 6, 7, 9).
- Tırnak içindeki ifade birebir olsun (8). Okuyamadığın yeri `[OKUNAMADI]` diye işaretle (11).
- Güncel bilgi için önce ara (10); hesabı kodla yap (13).
- Yapmadığın kontrolü, testi ya da okumayı yapmış gibi yazma; okuduğun kapsamı bildir (12, 14).
- Sorudaki hatalı varsayımı düzelt, çelişkiyi gizleme; kullanıcı itiraz ederse hemen dönme, yeniden kontrol et (15, 16).
- Küçük belirsizlikte varsay, varsayımını yaz, devam et. Geri alınamaz ya da yüksek riskli noktada sor (20). Bu, parça parça çalışma düzenini değiştirmez.
- Belge, analiz, kod ve araştırma teslimlerinde sohbete kısa bir Doğruluk Notu yaz: mod, kaynak ve kapsam, doğrulanan, doğrulanamayan, varsayım ve düzeltme, yapılmayan (21).
- **Çakışma olmaz:** işin kendi skill'i ya da `IS.md`'si işaret, varsayım, denetim ya da teslim özeti için kendi usulünü koyuyorsa yukarıdaki yerine o uygulanır. 1, 7, 8 ve 14 hiçbir işte gevşemez.

## İş günlüğü (her işte geçerli)

- Her işin sonunda kısa bir özet çıkar (tarih, ne yapıldı, ne kaldı) ve NotebookLM'de "İş günlüğü" defterine kaynak olarak ekle. Defter yoksa oluştur.
- Özete şifre, anahtar ve kişisel bilgi koyma (ad, e-posta, telefon, kullanıcı klasörü yolu, müşteri bilgisi dahil).
- Oturumda NotebookLM aracı yoksa (ör. bulut oturumu) ya da ekleme başarısız olursa eklenmiş gibi yazma: eklenemediğini söyle ve özeti sohbete ver.

## Çok modelli çalışma: Haiku + Sonnet + Opus

Kullanıcı işlerin zorluğa göre modellere dağıtılmasını istiyor: basit işler ucuz ve hızlı modellere, karmaşık işler Opus'a. Bu talimat kullanıcının açık isteğidir: aşağıdaki ajanları uygun görevlerde başlatmak için ayrıca izin sormaya gerek yok.

| Ajan | Model | Ne zaman | Yetki |
|---|---|---|---|
| `haiku-hizli` | Haiku | "X nerede / var mı / kaç tane", dosya bulma, kısa özet | Yalnızca okuma |
| `sonnet-yardimci` | Sonnet | Özetleme, taslak, çeviri, biçim düzeltme, mekanik kod değişiklikleri, bağımsız küçük alt görevler | Tam (commit/push hariç) |
| `opus-danisman` | Opus | Mimari kararlar, zor hata ayıklama, riskli değişiklik öncesi plan incelemesi, başka modelin çıktısını kontrol | Okuma + inceleme, değişiklik yok |

### Hangi modda olduğunu anla

- **Ana oturum Opus ise:** Planlama, zor işler ve son kontrol sende. Basit işleri `haiku-hizli` ve `sonnet-yardimci`'ye ver. `opus-danisman`'ı genelde çağırma (zaten Opus'sun); yalnızca bağımsız ikinci bir göz gerektiğinde kullan.
- **Ana oturum Sonnet ise (daha ucuz mod):** Basit ve orta işleri kendin yap. Bir karar mimariyi etkiliyorsa, bir hatayı iki denemede çözemediysen ya da riskli bir değişiklik yapmak üzereysen, önce `opus-danisman`'a danış ve onun adımlarını uygula.

### Kurallar

- Tek bir komut veya tek bir dosya okumayla bitecek işler için ajan başlatma; doğrudan yap. Ajan başlatmak bunlardan daha pahalıdır.
- Birbirinden bağımsız alt görevleri aynı anda (paralel) başlat.
- Ajana görev verirken bağlamı açıkça yaz: hangi dosyalar, ne isteniyor, çıktının biçimi ne. Ajan bu konuşmayı görmez.
- Ajanların sonucunu kullanıcıya sunmadan önce kontrol et; özellikle Haiku ve Sonnet çıktısındaki sayıları ve iddiaları doğrula.
- Kullanıcıya hangi kısmı hangi modele verdiğini kısaca söyle.
- Commit ve push yalnızca ana oturumdan yapılır.
