---
baslik: Keşşâf tercümesinin incelenmesi ve tercüme usulü skill'i
durum: tamamlandi
baslangic: 2026-12-19
guncelleme: 2026-12-19
etiketler: tercume,skill,tefsir
---

# Keşşâf tercümesinin incelenmesi ve tercüme usulü skill'i

## Amaç
Zemahşerî'nin *el-Keşşâf* tefsirinin Türkçe tercümesini (TYEK, Metin-Çeviri, ed. Murat Sülün, 6 cilt, 2016-2020) inceleyip tercüme mantığını çıkarmak. Çıkan kuralları bir skill'e kaydetmek ve mevcut çeviri altyapısına (islami-kitap, ağır metin rehberi, sözlükler) bağlamak. Böylece bundan sonraki tercüme işleri bu kurallarla yürüyecek.

## Teslim edilecekler
- [x] `.claude/skills/klasik-tercume/SKILL.md`: tercüme usulü (ilkeler, işaret sistemi, sabit kalıplar, terimler, âyet/hadis/kişi/şiir/kıraat, dipnot türleri, 14 maddelik kontrol listesi)
- [x] `.claude/skills/klasik-tercume/references/kessaf-incelemesi.md`: künye, editör ilkeleri, sayımlar, Arapça-Türkçe örnek karşılaştırmalar, görülen hatalar, mütercim farkları
- [x] `.claude/skills/klasik-tercume/references/kalip-ve-terim-tablosu.md`: kalıp, nahiv, belâgat, kıraat, saygı ve imla tablosu (Keşşâf karşılığı ve bizim kararımız)
- [x] `.claude/skills/islami-kitap/assets/sozluk/tefsir.yaml`: 43 terimlik taslak sözlük (`kitap.py tahlil` makine denetimi için)
- [x] Cilt 2 ve 3'ün Arapçayla derin karşılaştırması (yedi pasaj: Nisâ 4/93, Mâide 5/64, En'âm 6/103, A'râf 7/143, Yûnus 10/26, Hûd 11/106-108, Yûsuf 12/24): `kessaf-incelemesi.md` § 4.6, hata tablosu 16-27; yeni kurallar SKILL.md'de; tefsir.yaml 45 terim
- [x] Cilt 1, 4, 5, 6'nın Arapçayla derin karşılaştırması (on yedi pasaj): `kessaf-incelemesi.md` § 4.7, hata tablosu 28-35; SKILL.md'ye somut ad, nahiv terimi, hüküm cümlesi, kip, rivayet eşleme, mezhep adının metne eklenmemesi kuralları; kontrol listesi 20 madde; kalıp tablosuna 6 satır
- [x] Bağlantılar: islami-kitap SKILL.md (klasik eser ve ağır metin), agir-metin.md (kademe 4, sözlük listesi, denetim istemi), kaliplar.yaml (قيل, إن قلت), CLAUDE.md (tek satır)

## Ticari bilgiler
Satılan iş değil (depo altyapısı).

| Belge | No | Tarih | Durum |
|---|---|---|---|

## Bu işe özel kurallar
- Tercümenin PDF'leri ve çıkarılan metni telifli: depoya konmaz. Yalnız kısa inceleme alıntıları ve sayımlar yazılır.
- Hata iddiasından önce basılı sayfanın görüntüsüne bakılır (pdftotext kalın yazıyı iki kez çıkarabiliyor).
- Sözlük ve kurallar taslaktır; uzman onayı yazılmaz.

## Bağlam ve kaynaklar
- Girdi: kullanıcının yüklediği 6 cilt PDF (oturum yükleme klasöründe; depoda yok).
- Arapça metin: Şâmile book 23627 (Keşşâf, İntisâf ve Kâfi'ş-şâf ile); Tîbî, *Fütûhu'l-gayb*: book 20891.
- Çalışma dosyaları (geçici, oturuma bağlı): scratchpad `kessaf/` klasörü (cilt metinleri, ajan raporları `rapor-c2-4.md`, `rapor-c5-6.md`).

## Kararlar
| Tarih | Karar | Neden |
|---|---|---|
| 2026-12-19 | Ayrı `klasik-tercume` skill'i; sözlük islami-kitap içinde | Tercüme usulü dizgiden bağımsız işlerde de lazım; sözlük `tahlil` aracının denetimine girsin |
| 2026-12-19 | Tek işaret sistemi: `[ ]` yalnız ekleme, `( )` terim/asıl, italik transkripsiyon + `[anlam]` | Keşşâf'ta ciltler arası kayma okuru şaşırtıyor |
| 2026-12-19 | Lemma sırası Arapçayı izler | Keşşâf meal sırasını izliyor; Arapçayla karşılaştırma zorlaşıyor |
| 2026-12-19 | Vefat tarihi yalnız ilk anışta, "(ö. …/…)" | Keşşâf her anışta tekrarlıyor; yazım kılavuzuyla uyum |
| 2026-12-19 | Mezhebî ifade aynen; bağlam ve karşı görüş dipnotta kaynağıyla; mezhebî meale ilk geçişte not | Keşşâf aynen çeviriyor (doğru) ama karşı görüşü ve mealin te'vilî olduğunu göstermiyor |
| 2026-12-19 | Kaynağı bulunamayan hadis işaretsiz kalmaz; fazilet hadislerine hüküm notu | Keşşâf'ta `[KT.b]` yalnız 1. ciltte; fazilet hadislerine hiç not yok |
| 2026-12-19 | Dipnot yoğunluğu işin başında kararlaştırılır | Keşşâf'ta "/ ed." 22'den 604'e çıkmış |
| 2026-12-19 | Polemik adlar köşelide tanımlanmaz, kimin kastedildiği dipnotta; not müellifi ne över ne kınar | c3 [398] köşeli tanımlar okuru yanıltıyor; c3 [398] ve [800] notları polemiğe katılıyor |
| 2026-12-19 | Şahit beyitte açıklanan kelime aynı karşılıkla ve transkripsiyonla | c3 [798] zefîr/şehîk, [923] hemme beyitte başka kelimeyle çevrilmiş |
| 2026-12-19 | Önce neşrin kendi notları (İntisâf, Kâfi'ş-şâf, şevâhid şerhi) | Kimin kastedildiği, hadisin yeri orada hazır; tercüme kullanmamış |
| 2026-12-19 | Somut ad, kurum, yıldız adlarında geleneksel Türkçe karşılık; çağdaş kurum ve Batılı ad yok | c1-c6'da sur, kulüp, Jüpiter, balıkçıl, yavru hataları |
| 2026-12-19 | Her paragrafın hüküm cümlesi, kipi ve rivayet atfı ayrıca karşılaştırılır | c1 [1401], c4 [446], c6 [1802] |
| 2026-12-19 | Müellifin terimi korunur; kitap adı / ıstılah şüphesinde şerhe bakılır | c2 [821] mecaz → "kinaye"; c2 [1667] صاحب الجمل → "Şu cümlelerin sahibi" |

## İlerleme günlüğü
| Tarih | Ne yapıldı | Model |
|---|---|---|
| 2026-12-19 | İş açıldı; 6 cildin metni çıkarıldı, önsöz ve ilkeler okundu | Opus (ana oturum) |
| 2026-12-19 | Cilt 2-4 ve 5-6 kalıp/işaret/terim taraması | Sonnet (iki `sonnet-yardimci` ajanı, paralel) |
| 2026-12-19 | Ajan sayıları ve sayfa atıfları grep ile doğrulandı; bir yanlış iddia (Tîbî'nin hiç anılmadığı) düzeltildi | Opus |
| 2026-12-19 | Arapça (Şâmile) ve Türkçe karşılaştırma: Fâtiha [11]-[14], [43]-[48]; Bakara 7; İhlâs; Kıyâme 75/23; sayfa görüntüsü kontrolleri (c1 s.70, s.164) | Opus |
| 2026-12-19 | SKILL.md, iki başvuru dosyası, tefsir.yaml yazıldı; islami-kitap'a bağlandı; `kitap.py tahlil` üç örnekte hatasız çalıştı | Opus |
| 2026-12-19 | Cilt 2-3'ten yedi pasaj Şâmile neşri, neşir notları ve Tîbî ile cümle cümle karşılaştırıldı; 12 yeni hata/zaaf, 4 iyi uygulama; SKILL.md, kalıp tablosu, tefsir.yaml güncellendi; `tahlil` iki örnekte hatasız | Opus (ana oturum, ajan yok) |
| 2026-12-19 | Cilt 1, 4, 5, 6: on yedi pasaj dört ajanla karşılaştırıldı (Sonnet kullanım sınırına takılıp sınır sıfırlanınca devam etti); ana bulgular Şâmile'de yeniden okunarak doğrulandı (Bakara 2/275, Kehf 18/29, Tâhâ 20/7, Hac 22/52, Nûr 24/35, Sâffât 37/96, Sâd 38/21-25, Kalem 68/42); § 4.7 ve kurallar yazıldı | Sonnet (dört `sonnet-yardimci`, paralel) + Opus (doğrulama, yazım) |

## Sıradaki adımlar
1. İlk gerçek tercüme işinde skill'i kullan; işe yaramayan ya da eksik kuralı SKILL.md'ye işle.
2. tefsir.yaml ve kalıp tablosunu bir uzmana gösterme imkânı olursa düzeltmeleri işle.

## Açık sorular
- Kullanıcının "şu an yapılan işler" derken kastettiği belirli bir tercüme işi var mı? Depoda açık tercüme işi yok.

## Elle kontroller
