---
baslik: Müstasfâ tercümesinin incelenmesi
durum: tamamlandi
baslangic: 2026-12-19
guncelleme: 2026-12-19
etiketler: tercume,skill,usul
---

# Müstasfâ tercümesinin incelenmesi

## Amaç
Gazâlî'nin *el-Mustasfâ*'sının Türkçe tercümesini (H. Yunus Apaydın, Rey Yayıncılık, Kayseri 1994, 2 cilt) Keşşâf incelemesindeki gibi incelemek. Usûl, kelâm ve mantık metinlerine özgü tercüme kurallarını `klasik-tercume` skill'ine ve sözlüklere işlemek.

## Teslim edilecekler
- [x] `.claude/skills/klasik-tercume/references/mustasfa-incelemesi.md`: mütercimin ilkeleri, sayımlar, Arapça-Türkçe karşılaştırmalar (giriş, ilimlerin taksimi, maslahat ve tetarrus), hata tablosu, korunacak uygulamalar, Keşşâf'la karşılaştırma
- [x] `klasik-tercume/SKILL.md`: iki yeni ilke (metin tashihi notsuz yapılmaz; esas neşrin sayfası), § 3.1 usûl/kelâm kalıpları, terim kuralları (uydurma karşılık yok, belirsiz kelimeler, kelâm terimi, edat görevi), kontrol listesinde iki yeni madde
- [x] `kalip-ve-terim-tablosu.md` § 6-7: usûl kalıpları ve terimleri
- [x] `islami-kitap/assets/sozluk/usul.yaml` (+27 terim) ve `kaliplar.yaml` (+4 kip/tercih kalıbı)

## Ticari bilgiler
Satılan iş değil (depo altyapısı).

| Belge | No | Tarih | Durum |
|---|---|---|---|

## Bu işe özel kurallar
- Tercümenin metni telifli: depoya konmaz, yalnız kısa inceleme alıntıları.
- Girdi OCR metnidir: OCR artığı (şapka düşmesi, c/e, bozuk Arapça) tercüme hatası sayılmaz.
- Apaydın Bulak 1322 neşrini, karşılaştırma Şâmile 5459'u (Dâru'l-kütübi'l-ilmiyye) kullandı; "atlanmış" denen öğelerin Bulak'ta bulunup bulunmadığı kontrol edilmedi, raporda böyle yazıldı.

## Bağlam ve kaynaklar
- Girdi: kullanıcının yüklediği iki djvu-txt dosyası (oturum yükleme klasöründe; depoda yok).
- Arapça: Şâmile book 5459 (s. 5-7 giriş, 172-175 maslahat/tetarrus).
- Kendi tercümemiz: `ornek-cikti/mustasfa/` (giriş, s. 5-9).
- Önceki iş: `isler/2026-12-19-kessaf-tercumesinin-incelenmesi-ve-tercume-usulu/`.

## Kararlar
| Tarih | Karar | Neden |
|---|---|---|
| 2026-12-19 | Ayrı skill açılmadı; klasik-tercume'ye ikinci kaynak olarak eklendi | Kurallar aynı tercüme usulünün parçası; tek skill tek kontrol listesi |
| 2026-12-19 | فإن قيل … قلنا → "Denirse ki: / Deriz ki:" ayrı satırda; düz cümleye çevrilmez | Müstasfâ'da 300+ yerde tutarlı, girişte kırılmış |
| 2026-12-19 | İhtimal kipleri (انقدح، لا يبعد، يحتمل) sözlüğe ve kontrol listesine | انقدح kesin hükme dönmüş (tetarrus) |
| 2026-12-19 | Müellifin tercihi öznesiz bırakılmaz | "tercihe şayan olan" (c2: 18) kimin görüşü belli değil |
| 2026-12-19 | Uydurma Türkçe karşılık yok; terim korunup açıklanır | "iç-itken", "üstbildirim", "ilinek"; "istismar", "nazım" çağrışımı |
| 2026-12-19 | Metin tashihi dipnotta gerekçeli | Apaydın sessizce düzeltmiş |
| 2026-12-19 | Saygı ifadeleri atılmaz | Apaydın atmış; Keşşâf kararıyla aynı yön |

## İlerleme günlüğü
| Tarih | Ne yapıldı | Model |
|---|---|---|
| 2026-12-19 | İş açıldı; önsöz ve "Tercümede izlenen metod" okundu | Opus (ana oturum) |
| 2026-12-19 | Cilt 1 ve cilt 2 taraması (kalıp, terim, parantez, dipnot, saygı, imla sayımları) | Sonnet (iki `sonnet-yardimci` ajanı, paralel) |
| 2026-12-19 | Ajan sayıları grep ile doğrulandı (büyük-küçük harf duyarsız uyuşuyor); üç pasaj Şâmile Arapçasıyla ve kendi tercümemizle karşılaştırıldı | Opus |
| 2026-12-19 | İnceleme raporu, SKILL.md eklemeleri, kalıp/terim tablosu, usul.yaml ve kaliplar.yaml yazıldı; `kitap.py tahlil` iki örnekte hatasız | Opus |

## Sıradaki adımlar
1. Uygun bir neşir bulunursa (Bulak 1322) "atlanmış" denen üç öğe kontrol edilsin.
2. `ornek-cikti/mustasfa/` örneği yeni kurallara göre gözden geçirilebilir (itiraz kalıbı "Denilirse:" ile tutarlı; kısa ad, ihtimal kipi kontrolü).

## Açık sorular
- Kullanıcının bu kurallarla başlatmak istediği belirli bir tercüme işi var mı?

## Elle kontroller
