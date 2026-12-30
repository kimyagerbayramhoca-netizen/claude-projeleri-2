---
name: dogruluk
description: "Uydurma bilgiyi, yanlış atfı, kaynaktan eksiltmeyi ve yapılmamış işi yapılmış göstermeyi önleyen kurallar (21 kural, alan kuralları, hazır denetim komutları, Doğruluk Notu). Kaynak belgeden özet ya da açıklamalı metin, tercüme, dinî metin, araştırma, veri ve anket, kod, elektronik, sağlık, fiyat ve mevzuat işlerine başlarken ve teslimden önce kullan. Kullanıcı 'doğrulama turu', 'atıf denetimi', 'kapsama denetimi', 'güven sorgusu', 'bağımsız denetim', 'Doğruluk Notu', 'Mod 1/2/3', 'Kural 8'i çiğnedin', 'uydurma', 'emin misin', 'kaynağı ne' dediğinde ya da bir çıktıda hata bulduğunda da kullan."
---

# Doğruluk

Kuralların tam metni kullanıcının kendi belgesidir: `references/dogruluk-ve-halusinasyon-onleme.md`. "Kural 8", "B4", "D3" gibi adlar oradaki numaralardır. Bu dosya hangi işte neresinin okunacağını ve kuralların bu depoda nasıl uygulanacağını söyler. Her cevapta geçerli olan özet `CLAUDE.md`'dedir.

## Hangi işte ne okunur

Belge, tercüme, araştırma, veri ve kod işlerinde **Bölüm A** okunur, yanına işin alan bölümü eklenir. Teslimden önce **Bölüm E** listesi uygulanır.

| İş | Mod | Alan bölümü | Birlikte yürüdüğü skill |
|---|---|---|---|
| Geniş Özet, Açıklamalı Tam Metin, Harmanlama | 1 | B2; dinî metinse B1 | `genis-ozet-aciklamali-metin` |
| Tercüme | Metin 1, dipnot ve izah 2 | B1 | `klasik-tercume` |
| İslâmî kitap | Yazarken 2, verilen metni dizerken 1 | B1 | `islami-kitap` |
| Tablo, form, anket, not kaydı | 1 | B3 | |
| Yazılım | 2 | B4 | `yazilim-isi` |
| Elektronik, PCB, pil | 2 | B5 | `pcb-tasarim` |
| Sağlık, bitkisel ürün, kimya | 2 | B6 | |
| Fiyat, ürün, mevzuat, güncel bilgi | 2 | B7 | |
| Fikir alışverişi, taslak | 3 | yok; Kural 1, 4, 15, 19 yeter | |

Risk düzeyi ve durup sorulacak yerler Bölüm F'dedir. Hata bulununca Bölüm G izlenir.

| Kullanıcı ne der | Uygulanacak komut |
|---|---|
| doğrulama turu | D3 |
| atıf denetimi | D4 |
| kapsama denetimi | D5 |
| güven sorgusu, "neresinden emin değilsin" | D6 |
| bağımsız denetim | D7 |
| "şurada hata var" | D10 |

## Öteki skill'lerle çakışmaz

Bu skill yalnız yazılanın doğru olup olmadığına bakar. Öteki skill'in biçimine, işaretine, üslubuna, iş sırasına, denetim yöntemine ve onay kapısına karışmaz. İki skill aynı konuda ayrı şey söylüyorsa işin kendi skill'i uygulanır; tabloda adı geçmeyen skill'ler için de böyledir.

**Öncelik:** işin `IS.md`'sindeki özel kurallar, sonra işin kendi skill'i, sonra bu belge. Yalnız dört kural hiçbiriyle gevşetilmez: emin değilsen söyle (1), atıf uydurma (7), alıntıyı değiştirme (8), yapılmamış doğrulamayı yapılmış yazma (14).

| Skill | Emin olunmayan yer nasıl gösterilir | Bağımsız denetim nasıl yapılır | Teslim notu |
|---|---|---|---|
| `klasik-tercume`, `islami-kitap` | `{tereddut:…}` ya da kaynaklı dipnot. İzahta kaynaksız okuma "bize göre", kaynağı bulunamayan hadis "tespit edilemedi" | `islami-kitap/references/agir-metin.md` § Denetim ajanı istemi | Tereddüt sayısı ve uzman uyarısıyla aynı mesajda |
| `genis-ozet-aciklamali-metin` | ✎ notu; hadiste "yakın lafız" ya da boş Arapça alanı | `check.py`, sonra "•" bulgularının incelenmesi | Skill'in kendi teslim özetine eklenir |
| `pcb-tasarim` | `DOĞRULANMADI` | Skill'in kapıları (ERC, DRC, parity). Hangi araçla yapıldığı yazılır: KiCad 7'de ERC `pcbkit.erc`'dir | Ayrı not yazılmaz; raporun doğrulama ve varsayım tabloları notun yerini tutar |
| `gorsel-studyo` | Görsele işaret basılmaz; eksik bilgi sorulur ya da boş bırakılıp söylenir | Skill'in kendi denetimi ve önizlemeye bakmak | Sohbette |
| `tyt-ayt-kimya-kitabi` | Kitaba işaret girmez; emin olunmayan değer kullanılmaz | Soruları cevap anahtarını görmeyen ajana çözdürmek | Sohbette, varsayım listesiyle birlikte |
| `yazilim-isi`, `teslim-kontrolu` | `KALDI` ve elle onay satırı | Testler, kod ve güvenlik incelemesi | Teslim mesajında |
| `teklif-ve-teslim` | Belirsizse sorulur, tahminle teklif verilmez | yok | Teklife ve tutanağa girmez |
| `is-yonetimi` | "Açık sorular"a yazılır | yok | yok |

Bu yüzden:
- `[GENEL BİLGİ]`, `[ÇIKARIM]`, `[DOĞRULANAMADI]` işaretleri sohbette, araştırmada ve kendi işareti olmayan belgede kullanılır. Kitapta ve tercümede köşeli ayraç mütercimin eklemesidir; bu işaretler oraya girmez.
- Skill'in seçmeyi ya da kısaltmayı istediği yerde (görsel metni, Geniş Özet) kısaltmak Kural 3'e aykırı değildir. Anlamı değiştiren kayıt yine düşürülmez.
- Skill "onay sorma, varsayılanla ilerle" diyorsa (`pcb-tasarim` K5, `tyt-ayt-kimya-kitabi`) belirsizlikte durulmaz: güvenli varsayılan seçilir ve yazılır. Sipariş, ödeme, silme ve yayımlama gibi geri alınamaz adım yine kullanıcınındır. Parça bitince durmak `CLAUDE.md`'nin kuralıdır ve değişmez.

## Bu depoda nasıl uygulanır

**Doğruluk Notu.** Dosya, bölüm ya da işin tamamı teslim edilirken sohbete yazılır; müşteriye ya da okuyucuya giden dosyanın içine konmaz. Ara parçada tam not yazılmaz, emin olunmayan nokta bir cümleyle söylenir. Bölüm bitince not bütün parçaları kapsar.

**`[GENEL BİLGİ]` işareti her şeye izin vermez.** Kural 6 kaynaksız ayrıntıyı işaretleyerek yazmaya izin verir. Arapça metin, not ve karne kaydı, ilaç dozu bunun dışındadır: kaynağı yoksa hiç yazılmaz (B1, B3, B6). Mod 3'te her cümle işaretlenmez, yalnız Kural 6'daki ayrıntılar işaretlenir (A1).

**Kaynaktaki hata.**
- Müellifin hatası tercümede düzeltilmez: olduğu gibi çevrilir, doğrusu kaynağıyla dipnotta verilir.
- Dizgi hatası müellifin sözü değildir. İşin `IS.md`'si basılı neşre göre düzeltmeyi söylüyorsa düzeltilir ve deftere yazılır; söylemiyorsa `agir-metin.md`'nin 1. adımı uygulanır.
- Özette ve açıklamalı metinde `genis-ozet-aciklamali-metin`'in kuralı geçerlidir: bozuk pasaj aslından kurulur, tercüme ancak Arapça asılla kesin çelişirse düzeltilir, ikisi de ✎ ile gösterilir.

**Doğrulanamayan söz.** Kitabı biz yazıyorsak (Mod 2) girmez, kullanıcıya bildirilir. Verilen metni çeviriyor, özetliyor ya da diziyorsak (Mod 1) metinden çıkarılmaz, doğrulanamadığı bildirilir. D3'teki ve Bölüm F'deki "çıkar" sözü Claude'un eklediği iddialar içindir.

**Bakılmamış kaynak.** Asıl sayfası açılmadan başka kitabın atfından alınan bilgi "yalnız atıftan" diye bilinir ve bildirilir. "Bulunamadı" yalnız gerçekten bakılan kitaplar için söylenir.

**Hafıza kanıt değildir (Kural 18).** `IS.md` ve ajan raporları işin nerede kaldığını gösterir. Oradaki isim, tarih, sayı ve atıf teslim edilen bir metne girecekse kaynağından bakılır.

**Bağımsız denetim (D7).** Tabloda yöntemi yazılı skill'lerde o yöntem uygulanır, D7 metni ötekiler içindir. Yeni sohbet yerine bu konuşmayı görmeyen bir ajan kullanılabilir, genellikle `opus-danisman`; isteme kendi kanaatin yazılmaz. Bulgular kaynaktan doğrulanıp işlenir. Yüksek riskli işte atlanmaz; kullanıcı ajan istemezse atlanır ve notun "Yapılmayan" satırına yazılır.

**Teslim kapısı.** `teslim-kontrolu` betiği dosyayı denetler, içeriğin kaynağa uyup uymadığını bilmez. Önce Bölüm E, sonra kapı.

**Süren işler.** Her işin doğrulama borcu kendi `IS.md`'sindeki "Doğrulanacaklar" başlığındadır. Yeni borç çıkınca oraya eklenir, kapanınca nasıl doğrulandığı yazılır. Cessâs tercümesi ya da YKS kimya setinde çalışıyorsan ve `IS.md`'de bu başlık yoksa `references/suren-isler.md`'deki bölümü oraya taşı.

## Kuralları güncelleme

Aynı tür hata ikinci kez görülürse (C16, G5):
1. Yalnız o işi ilgilendiriyorsa işin `IS.md`'sine, "Bu işe özel kurallar"a yaz.
2. Her işi ilgilendiriyorsa kullanıcıya söyle, tam metne yeni kural olarak ekle, sürüm numarasını ve tarihi değiştir. Var olan kuralların numarasını değiştirme; yeni kural sona eklenir.
3. Özet de değişiyorsa `CLAUDE.md`'yi güncelle.
