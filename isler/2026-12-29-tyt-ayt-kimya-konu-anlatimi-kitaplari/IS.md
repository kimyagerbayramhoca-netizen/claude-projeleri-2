---
baslik: TYT AYT kimya konu anlatımı kitapları
durum: aktif
baslangic: 2026-12-29
guncelleme: 2026-12-29
etiketler: kitap,kimya,skill
---

# TYT AYT kimya konu anlatımı kitapları

## Amaç
TYT ve AYT için baskıya hazır, profesyonel kimya konu anlatımı kitapları. Konu özetleri akıl haritası olur (dolu ve boşluklu). Kitabı üreten araç `tyt-ayt-kimya-kitabi` skill'idir. Aynı aile: 9 ve 10. sınıf "Kimya Rotası" ders kitabı.

## Teslim edilecekler
- [x] Skill: iş akışı, akıl haritası, CMYK baskı zinciri, ön kontrol, sırt ve kapak betikleri
- [x] İlk göz kontrolünde çıkan kusurların düzeltilmesi
- [ ] Skill'in 4 sayfalık küçük bir konuyla baştan sona denenmesi (2 sayfa anlatım, 1 akıl haritası, 1 sayfa soru)
- [ ] Tek konuluk gerçek örnek (kullanıcı onayından sonra)
- [ ] TYT ve AYT kitapları (ayrı onay ister)

## Ticari bilgiler
| Belge | No | Tarih | Durum |
|---|---|---|---|

## Bu işe özel kurallar
- Kitabı yazmak, ünite dalgası, birleşik kitap ve ünite sayfalarının ortak kodunu (`kitap/yerel-ortak`) değiştirmek ayrı ayrı kullanıcı onayı ister.
- Yayınevi ve ÖSYM metninden cümle, soru ya da sayı seti alınmaz. Her sayı ve cevap kodla yeniden hesaplanır; her soruda tek doğru şık olur.
- Yer, tarih ve sınav bilgisi doğrulanmadan yazılmaz. Cami, kilise ve manastır oyun sahnesi yapılmaz, logo kullanılmaz.
- İçerik dışarıdaki tasarım hizmetlerine gönderilmez.
- Model adı bu işin dosyalarına ve kayıt mesajlarına yazılmaz (kullanıcının kitap dalındaki kuralı).
- Kitap dalındaki otomatik özetleme sınırı 100 binde kalır (kullanıcı kararı); yeniden sorulmaz.
- Kısa ve sade yaz; PDF ve önizlemeleri sohbete gönder.

## Bağlam ve kaynaklar
- **Kitap ayrı daldadır:** `claude/max-file-upload-limit-62wc8f`. Yaklaşık 540 MB, ana dalla ortak geçmişi yok, birleştirilmez. Durum: o daldaki `kitap/PROJE-DURUMU.md`, ayrıntı: `kitap/PROJE-AYRINTI.md`.
- **Skill'in güncel sürümü ana hattadır:** `.claude/skills/tyt-ayt-kimya-kitabi` (yazı tipleri `fontlar/` içinde, SIL OFL lisansı). Kitap dalındaki kopya geridedir (91f0a5f: yalnız harita dizgisi ve baskı rengi var; kutu, örnek harita, kapak ve yazı tipleri yok). O daldaki `kitap/SKILL-DEVIR.md` listesinden 6A, 6B, 7A ve 7B bitti; kalan 5, 8 ve 1.
- Kitap dalını açmak için: ayrı klasöre `git worktree add --no-checkout`, seyrek çekim, yalnız gereken ünite. Baskı PDF'i: `node kitap/yerel-ortak/render.js <ünitenin tam yolu> --baski`.
- Ünite durumu (yeni tasarım): tamam 10/01–10/06, 9/03, 9/04, 9/05; göz kontrolü eksik 9/01, 9/02; başlanmadı 9/06–9/10. AYT (11 ve 12. sınıf) ünitesi yok.
- Deneme sonuçları: skill içinde `references/deneme-sonuclari.md`.

## Kararlar
| Tarih | Karar | Neden |
|---|---|---|
| 2026-12-29 | Konu özetleri akıl haritası olur | Kullanıcı isteği |
| 2026-12-29 | Skill ana hatta alındı, kitap kendi dalında kaldı | Skill her oturumda yüklensin; kitap dalı çok büyük ve geçmişi ayrı |
| 2026-12-29 | Dolu haritada cevap kutunun ortasında, ince çerçeveli | Sağa yaslı cevap eğreti duruyordu |

## İlerleme günlüğü
| Tarih | Ne yapıldı | Model |
|---|---|---|
| 2026-12-29 | Skill yazıldı ve ilk kez denendi (kitap dalı, af8b81d) | önceki oturum |
| 2026-12-29 | Göz kontrolünde çıkan kusurlar düzeltildi: 3B ve açık mavi baskı rengi, harita dizgisi, boşluk kutuları, örnek harita, kapak. Skill ana hatta alındı | ana oturum; renk ve dizgi yamalarının ilk hâli önceki oturumdan |

## Sıradaki adımlar
1. Skill'i baştan sona dene: Mol Kavramı'ndan 4 sayfa (2 anlatım, 1 akıl haritası, 1 soru). Parça parça: önce 1. anlatım sayfası.
2. Denemede çıkan kusurları skill'de düzelt, sonucu göster.
3. Sınav yapısı, konu listesi ve künye kurallarını resmî kaynaktan doğrula (`references/kapsam.md`, `kapak-ve-kunye.md`).
4. Kullanıcı onaylarsa tek konuluk gerçek örnek (öneri: Atom ve Yapısı).

## Açık sorular
- Hedef sınav yılı ve program; kitap boyu, kâğıt, cilt; matbaanın istediği dosya.
- Rota ve akçe oyun düzeni TYT/AYT kitabında kalacak mı?
- Akıl haritası konu başına mı, ünite başına mı?
- Kitap adı ve yazar.
- 9/03 deneme baskısının kâğıt sonucu (3B gözlük, katlama).
- Ünite sayfalarında bilinen kusurlar (ortak kod, onay ister): 9/03 s. 17'de üst bant deseni sağda taşma payına uzanmıyor ve "HÜLASA · KATLA" yazısı yukarıda; s. 8'de "HAP BİLGİ" kapsülünün ilk satırı üst kenara yapışık; s. 3'te 1,5 puntoluk yazı var.

## Elle kontroller
