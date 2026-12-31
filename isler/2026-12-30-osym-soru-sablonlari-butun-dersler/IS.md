---
baslik: ÖSYM soru şablonları ve konu planı: TYT, AYT ve YDT'nin bütün dersleri
durum: beklemede
baslangic: 2026-12-30
guncelleme: 2026-12-31
etiketler: sinav,soru,skill
---

# ÖSYM soru şablonları ve konu planı: TYT, AYT ve YDT'nin bütün dersleri

## Amaç
Her dersin **taslağını** çıkarmak: konu anlatımının planı ve ÖSYM'nin 2018–2026 sorularından çıkarılmış soru yazma şablonları. TYT ve AYT için yazılacak konular ve sorular bu taslaklarla kurulur. Kimya ile başlandı; kapsamın bütün dersler olduğunu kullanıcı 30 Aralık 2026'da söyledi ("tyt ve ayt bütün dersler için bunları yapıyorsun değilmi").

**Durum:** taslak aşaması bitti, bütün PDF'ler kullanıcıya gönderildi. Kullanıcının düzeltmesi ve yazımın hangi dersten başlayacağı bekleniyor.

## Teslim edilecekler
Her ders için PDF (iki bölüm: konu anlatımı planı, soru şablonları), düz metin belgesi ve metinsiz kod dosyası. Belgeler gizli depoda: `kitap-kaynaklari/ders-taslaklari/<ders>/`. Kullanma kılavuzu bu depoda: `osym-soru-sablonlari` skill'i.

- [x] **Kimya** 180 soru (TYT 63, AYT 117): 17 şablon, 23 sayfa. Kimya kitabı işinin içinde yapıldı: `isler/2026-12-29-tyt-ayt-kimya-konu-anlatimi-kitaplari`
- [x] **Fizik** 189 soru (TYT 63, AYT 126): 21 ünite, 78 durak, 16 şablon, 23 sayfa
- [x] **Biyoloji** 171 (54, 117): 21 ünite, 78 durak, 14 şablon, 22 sayfa
- [x] **Matematik** 720 (360, 360; geometri içinde): 28 ünite, 108 durak, 18 şablon, 24 sayfa
- [x] **Türkçe ve edebiyat** 576 (TYT Türkçe 360, AYT edebiyat 216): 33 ünite, 94 durak, 24 şablon, 24 sayfa
- [x] **Tarih** 234 (45, 189): 20 ünite, 92 durak, 17 şablon, 23 sayfa
- [x] **Coğrafya** 198 (45, 153): 19 ünite, 79 durak, 17 şablon, 22 sayfa
- [x] **Felsefe, psikoloji, sosyoloji, mantık** 252 (90, 162): 25 ünite, 101 durak, 18 şablon, 23 sayfa
- [x] **Din kültürü ve ahlak bilgisi** 99 (45, 54): 20 ünite, 90 durak, 15 şablon, 21 sayfa
- [x] **İngilizce** (YDT) 720: 23 ünite, 96 durak, 18 şablon, 22 sayfa
- [x] **Arapça** (YDT) 720: 24 ünite, 104 durak, 22 şablon, 25 sayfa
- [x] **Skill:** `.claude/skills/osym-soru-sablonlari/SKILL.md`; konuya göre okuma aracı gizli depoda `ders-taslaklari/ortak/oku.py`

Kimya dışında 3879 soru, 234 ünite, 920 durak, 179 şablon, 229 sayfa.

### Okumaların resmî anahtarla karşılaştırılması
Birinci okuma bütün soruları, ikinci okuma rastgele örneklemi çözdü (fizik ve biyolojide hepsini). Matematikte tek soru iptaldir (TYT 2019, 7), sayıma girmez. Her dersin uyum tablosu kendi belgesinin "Yöntem ve sınırlar" bölümündedir.

| Ders | Birinci okuma | İkinci okuma |
|---|---|---|
| Fizik | 189 / 189 | 188 / 189 |
| Biyoloji | 171 / 171 | 169 / 171 |
| Matematik | 719 / 719 | 127 / 127 |
| Türkçe ve edebiyat | 563 / 576 | 115 / 115 |
| Tarih | 232 / 234 | 48 / 48 |
| Coğrafya | 197 / 198 | 48 / 48 |
| Felsefe grubu | 247 / 252 | 60 / 60 |
| Din | 98 / 99 | 40 / 40 |
| İngilizce | 716 / 720 | 55 / 56 |
| Arapça | 719 / 720 | 56 / 56 |

Kimyada cevap harfi kodlanmamıştı; bu karşılaştırma orada yapılmadı.

## Ticari bilgiler
<!-- Satılan işte doldurulur (teklif-ve-teslim skill'i). Yalnız no, tarih, durum. Tutar, müşteri adı ve kişisel veri yazılmaz (depo herkese açık). -->
| Belge | No | Tarih | Durum |
|---|---|---|---|

## Bu işe özel kurallar
- **Önce taslak, yazma işi en son** (kullanıcı, 30 Aralık 2026: "şuan sadede taslak oluşturuyorsun yazmaişi en son"). Taslakta örnek soru, test ve konu metni yoktur. Yazım, bütün derslerin taslağı bitince ve kullanıcı isteyince başlar.
- **YGS ve LYS'ye bakılmaz** (kullanıcı, 30 Aralık 2026: "YGS VE LYS ONLARA BAKMA KURAL OLARAK BELİRLE"). Ajanlara verilen göreve de yazılır.
- **Şablon alınır, metin alınmaz.** ÖSYM ve MEB'in cümlesi, olayı, sayı takımı ve şıkkı taslağa ve skill'e girmez; soruya yalnız yıl ve numarayla gönderme yapılır. Kitapçık metni hiçbir depoya konmaz, kod dosyası metinsizdir.
- Yazım aşamasında **örnekler özgündür** (kullanıcı, 30 Aralık 2026: "örnekler ve sorular özgün olmalı sakın iktibas yapma kendin türet sınırlarını zorla"). Her örnek özgünlük taramasından geçer ve anahtarı görmeyen ayrı bir ajana çözdürülür.
- **Bütün sorular bir kez, rastgele bir örneklem ikinci kez** birbirinden habersiz kodlanır; sayılar betikle çıkar. Cevap harfi de kodlanır ve ÖSYM'nin resmî anahtarıyla karşılaştırılır.
- **Taslak iki bölümlüdür: konu anlatımı ve soru** (kullanıcı, 30 Aralık 2026: "konu anlatımlarıda dahil ediyosun değilmi"). Konu anlatımı bölümünde üniteler, duraklar, konunun sınavdaki yeri, sayfa düzeni, yanılgılar ve akıl haritasının dalları planlanır; metin yazılmaz.
- **Dersler sırayla, durmadan ve onay sormadan yapılır** (kullanıcı, 30 Aralık 2026: "sırayla derslere devam et sroma"). Bu izin taslak içindir; yazım için ayrıca sorulur.
- Âyet meali, hadis metni, Arapça cümle, edebî alıntı, isim ve sayı ezberden yazılmaz.
- Model adı dosyalara ve kayıtlara yazılmaz. PDF sohbete gönderilir, Drive'a yüklenmez.

## Bağlam ve kaynaklar
- 18 resmî kitapçık (TYT ve AYT, 2018–2026): adresleri `.claude/skills/tyt-ayt-kimya-kitabi/references/cikmis-sorular.md`. Kapta yoksa oradan yeniden indirilir.
- Kullanıcının yüklediği sekiz dosya: AYT sayısal, eşit ağırlık, sözel, AYT din, TYT din, YDT İngilizce, YDT Arapça ve "TYT 2018–2026". Bu sonuncusu TYT din dosyasıyla bayt bayt aynıdır; TYT için resmî kitapçıklar kullanıldı. YDT metni kullanıcının dosyasından (MEB derlemesi), numara ve cevap ÖSYM'den alındı.
- Öğretim programları: MEB, tymm.meb.gov.tr (Türkiye Yüzyılı Maarif Modeli). İngilizce ve Arapçada sınavın bugünkü kapsamı MEB'in 2026 ve 2027 YKS kazanım belgelerinden.
- Kimyanın usulü ve ölçüsü: `.claude/skills/tyt-ayt-kimya-kitabi/references/osym-sablonlari.md`.
- Gizli depo `kitap-kaynaklari`: `ders-taslaklari/` (dizini kendi `README.md`'sinde), araçlar `ders-taslaklari/ortak/`.

## Kararlar
| Tarih | Karar | Neden |
|---|---|---|
| 2026-12-30 | Öteki dersler kimya kitabı işinden ayrıldı, bu klasörde yürür | Kimya dışında binlerce soru var; kimya kitabının ilerlemesiyle karışmasın |
| 2026-12-30 | Sıra: fizik, biyoloji, matematik, Türkçe ve edebiyat, tarih, coğrafya, felsefe, din, İngilizce, Arapça | Fizik ve biyoloji kimyayla aynı testtedir; betikler en az değişiklikle oraya taşındı |
| 2026-12-31 | Ders belgeleri gizli depoda, açık depoda yalnız kısa skill (varsayım; kullanıcıya söylendi) | Satılacak kitapların kaynağıdır, açık depo herkese açıktır |
| 2026-12-31 | 9–10. sınıf konuları TYT, 11–12. sınıf konuları AYT kitabına yazıldı (varsayım) | ÖSYM'nin 2028 konu listesi yayımlanmadı. TYT'de sorulan 12. sınıf inkılap konuları için tarihe köprü ünitesi kondu |
| 2026-12-31 | Türkçe ile edebiyat tek belge; İngilizce ile Arapça ayrı belge | Türkçede konular iki sınava yayılır; iki yabancı dilin ortak konusu yok |
| 2026-12-31 | YDT taslakları bugünkü sınava göre kuruldu, yeni programlar ayrıca gösterildi | YDT'nin 2028 kapsamı yayımlanmadı |
| 2026-12-31 | İki ünitede işlenen konu toplam satırında bir kez sayılır | İlk basımda biyoloji, coğrafya, matematik ve Türkçe–edebiyat toplamları fazla çıkıyordu; düzeltildi |

## İlerleme günlüğü
| Tarih | Ne yapıldı | Model |
|---|---|---|
| 2026-12-30 | İş açıldı. Bütün derslerin soru sayısı 18 kitapçıktan çıkarıldı. Resmî cevap anahtarları okundu: tek iptal TYT 2019 matematik 7. Fizik taslağı bitti | ana oturum, okuyucu ajanlar |
| 2026-12-31 | Biyoloji, matematik, Türkçe–edebiyat, tarih, coğrafya, felsefe grubu, din, İngilizce ve Arapça taslakları bitti. Üreteç ortaklaştırıldı; on ders son hâliyle yeniden basılıp gönderildi. Belgelerin tablo biçimi düzeltildi, `oku.py` yazıldı ve 234 ünitenin hepsinde denendi. `osym-soru-sablonlari` skill'i yazıldı | ana oturum, okuyucu ajanlar |

## Sıradaki adımlar
1. Kullanıcının düzeltmesi gelirse o derse, ortak bir düzeltmeyse bütün derslere uygulanır (`bas.sh <ders>`).
2. Yazım aşaması kimyayla başlar (öneri): 21 × 27 cm konu anlatımının örnek sayfası gösterilir. O iş kimya kitabının klasöründe yürür.
3. Başka bir dersin kitabı istenirse o ders için yeni iş klasörü açılır; önce tek örnek (bir durak ya da bir test), sonra onay.
4. ÖSYM'nin 2028 konu listesi yayımlanınca "Doğrulanacaklar"daki maddeler bakılır, taslaklar yeniden basılır.

## Açık sorular
- Öteki dersler için de kitap yazılacak mı, yoksa taslak mı kalacak? Yazım hangi dersten başlasın?
- Din kitabında hangi mealin kullanılacağı ve baskı izni.
- Ders belgelerinin gizli depoda durması uygun mu? (Şimdilik öyle yapıldı.)

## Doğrulanacaklar
- [ ] **ÖSYM'nin 2028 konu listesi.** Buna bağlı olanlar: TYT Türkçe'nin 11. sınıf dil bilgisini kapsayıp kapsamadığı · AYT edebiyatta akım, topluluk ve sanat adları · TYT geometrisinde dörtgen, çember ve cisimler · TYT tarihte 12. sınıf inkılap konuları (köprü ünitesi) · çağdaş tarihin AYT'de kalıp kalmadığı · coğrafyada programdan çıkan ekosistem ve kalkınma projeleri · felsefe grubunda programdan çıkan konular ve 11. sınıf felsefesinin payı · din dersinde sınıf–sınav eşlemesi
- [ ] YDT'nin 2028 kapsamı ve düzeyi; Arapçada hangi sınıfın hangi programı okuduğu, 11 ve 12. sınıfın yeni programı
- [ ] Taslakları dersin öğretmeni okumadı; yazıma başlamadan önce o dersin taslağı okutulur
- [ ] Tarih, coğrafya, felsefe ve din ünite kartlarındaki olay, yer, kişi ve sayılar programdan başka bir kaynaktan doğrulanmadı; yazarken bakılır
- [ ] Türkçe kartlarındaki yazım ve noktalama yanılgıları TDK kılavuzundan bakılmadı
- [x] YDT dosyalarında yıl başına soru sayısı: 80; dokuz yılda dil başına 720

## Elle kontroller
