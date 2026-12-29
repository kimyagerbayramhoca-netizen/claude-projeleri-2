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

## Bu depoda nasıl uygulanır

**Öncelik.** İşin `IS.md`'sindeki özel kurallar önce gelir, sonra işin kendi skill'i, sonra bu belge. Kural 1, 7, 8 ve 14 bunların hiçbiriyle gevşetilmez. Skill'lerdeki onay kapıları (kabul kriterleri, uzman onayı, `teslim-kontrolu`) aynen geçerlidir.

**Parça parça çalışma.** Kural 20'deki "durma, işaretle, devam et" sözü parçanın içindeki küçük belirsizlik içindir. Parça bitince yine durulur ve "devam" beklenir.

**Doğruluk Notu nereye yazılır.** Dosya, bölüm ya da işin tamamı teslim edilirken sohbete yazılır; müşteriye ya da okuyucuya giden dosyanın içine konmaz. Sohbette gösterilen ara parçada tam not yazılmaz, emin olunmayan nokta bir cümleyle söylenir. Bölüm bitince not bütün parçaları kapsar.

**İşaretler.**
- Kitapta ve tercümede köşeli ayraç mütercimin eklemesidir. Bu yüzden `[ÇIKARIM]`, `[DOĞRULANAMADI]` gibi işaretler metne girmez. Yerine `{tereddut:…}` ya da kaynaklı dipnot kullanılır, kalanı Doğruluk Notu'nda bildirilir.
- Geniş Özet ve Açıklamalı Tam Metin'de işaretin yerini ✎ notu tutar.
- Mod 3'te her cümle işaretlenmez, yalnız Kural 6'daki ayrıntılar işaretlenir (A1).

**`[GENEL BİLGİ]` işareti her şeye izin vermez.** Kural 6 kaynaksız ayrıntıyı işaretleyerek yazmaya izin verir. Arapça metin, not ve karne kaydı, ilaç dozu bunun dışındadır: kaynağı yoksa hiç yazılmaz (B1, B3, B6).

**Kaynaktaki hata.**
- Tercümede müellifin sözü düzeltilmez: olduğu gibi çevrilir, doğrusu kaynağıyla dipnotta verilir.
- Özette ve açıklamalı metinde `genis-ozet-aciklamali-metin`'in kuralı geçerlidir: bozuk pasaj aslından kurulur, tercüme ancak Arapça asılla kesin çelişirse düzeltilir, ikisi de ✎ ile gösterilir.
- Kaynakta bulunan ama doğrulanamayan bilgi Mod 1'de metinden çıkarılmaz (Kural 3), doğrulanamadığı bildirilir. D3'teki ve Bölüm F'deki "çıkar" sözü Claude'un eklediği iddialar içindir.

**Hafıza kanıt değildir (Kural 18).** `IS.md` ve ajan raporları işin nerede kaldığını gösterir. Oradaki isim, tarih, sayı ve atıf teslim edilen bir metne girecekse kaynağından bakılır.

**Bağımsız denetim (D7).** Yeni sohbet açmak yerine bu konuşmayı görmeyen bir ajan kullanılabilir, genellikle `opus-danisman`. İsteme kaynağın yolu, çıktının yolu ve D7 metni yazılır; kendi kanaatin yazılmaz. Ajanın bulguları kaynaktan doğrulanıp işlenir. Yüksek riskli işte bu adım atlanmaz.

**Teslim kapısı.** `teslim-kontrolu` betiği dosyayı denetler, içeriğin kaynağa uyup uymadığını bilmez. Önce Bölüm E, sonra kapı.

## Kuralları güncelleme

Aynı tür hata ikinci kez görülürse (C16, G5):
1. Yalnız o işi ilgilendiriyorsa işin `IS.md`'sine, "Bu işe özel kurallar"a yaz.
2. Her işi ilgilendiriyorsa kullanıcıya söyle, tam metne yeni kural olarak ekle, sürüm numarasını ve tarihi değiştir. Var olan kuralların numarasını değiştirme; yeni kural sona eklenir.
3. Özet de değişiyorsa `CLAUDE.md`'yi güncelle.
