---
baslik: PCB tasarım skill'inin onarımı
durum: beklemede
baslangic: 2026-12-18
guncelleme: 2026-12-18
etiketler: pcb, skill, kicad
---

# PCB tasarım skill'inin onarımı

## Amaç
`pcb-tasarim` skill'ini Claude Code'da (bu bulut ortamında) tek cümlelik devre fikrinden doğrulanmış üretim paketine kadar gerçekten çalışır hale getirmek ve claude.ai'ye yeniden yüklenebilir paket olarak teslim etmek.

## Teslim edilecekler
- [ ] `pcbkit.py` ve `build.py` skill'in `scripts/` klasöründe
- [ ] SKILL.md: dosya yolları düzeltilmiş (önce skill klasörü, sonra yüklemeler; `/mnt/user-data/uploads` claude.ai'ye özgü)
- [ ] TX/RX paketlerinden çıkan yeni tuzaklar SKILL.md Bölüm 9'a eklenmiş
- [ ] Üretim paketi denetim betiği (`dogrula.py`): Gerber katmanları, Excellon = kart delik sayısı, CPL ⊂ BOM, boş 3D model dosyası (14 bayt "404"), LCSC `?` listesi
- [ ] Referans kartla uçtan uca test: ERC 0 · DRC 0 · parity 0 · audit 26/26
- [ ] Yeniden yüklenecek paket: `ciktilar/pcb-tasarim.zip`

## Bu işe özel kurallar
- Skill'in kendi K1–K7 kuralları geçerli; özellikle K1 dürüstlük ve K2 kural gevşetmeme.
- KiCad kurulumu ancak kullanıcı bu işe dönmeyi onayladığında başlatılır (2026-12-18'de kurulumu durdurdu).
- Kullanıcının tasarım zip'leri (~24 MB) depoya konmaz; yalnızca küçük açıklama/doğrulama dosyaları `kaynaklar/` altında.

**Doğruluk** (kullanıcının doğruluk belgesinin bu işe uyarlanışı; ayrıntısı `dogruluk` skill'inde, çatışırsa yukarıdaki kurallar geçerlidir):
- İşaret skill'inkidir: `DOĞRULANMADI`. Raporun doğrulama ve varsayım tabloları Doğruluk Notu'nun yerini tutar.
- Skill'in K5 kuralı (onay sormadan güvenli varsayılanla ilerlemek) sürer. Sipariş ve para harcatan karar kullanıcınındır.
- Denetimin hangi araçla yapıldığı yazılır. KiCad 7'nin komut satırında ERC yoktur; `pcbkit.erc` netlist ve pin türü denetimidir, "KiCad ERC 0 hata" diye yazılmaz.
- Çalıştırılmamış denetim "geçti" yazılmaz. Yeni pakete eski bir çalıştırmanın sonucu konacaksa tarihi yazılır.

## Doğrulanacaklar
Kapanan satıra nasıl doğrulandığı yazılır.
- [ ] TX ve RX'in "üretime uygun" sonucu paketlerin kendi raporundan alındı; DRC bu ortamda yeniden çalıştırılmadı (adım 2)
- [ ] TX açıklamasındaki "Şema ERC 0 hata" satırı aracı söylemiyor; `TX_dogrulama.json`'a göre netlist ve pin türü denetimidir. RX'te 8. bölüm bunu yazıyor, "Doğrulama" satırı yazmıyor
- [ ] BQ25798, BQ76905 ve BQ24075 ayarlarının veri sayfasındaki yeri açıklama dosyalarında yazılı değil; sayfa numarasıyla bakılır
- [ ] RX'te sıcaklık eşiklerinin (−1, 9, 44, 60 °C; R35 5,23k, R36 28k) hangi NTC'ye göre hesaplandığı yazmıyor: karttaki B3380, harici B3435. İkisi için ayrı ayrı hesaplanır
- [ ] BOM'da `?` olan LCSC kodları ve JLC dizgi önizlemesi (adım 5)

## Bağlam ve kaynaklar
- Mevcut skill: `kaynaklar/pcb-tasarim_SKILL_mevcut.md` (v3.0, 296 satır). Pakette yalnızca SKILL.md var.
- Kullanıcının iki gerçek tasarımı (2026-12-18'de yüklendi, oturum alanı geçicidir):
  - TX: MX1608 kumanda r1.1, ESP32-C3-MINI-1U + BQ24075 + DW01A/FS8205A, 100×65 mm, 2 katman → `kaynaklar/TX_OKUBENI.md`, `kaynaklar/TX_dogrulama.json`
  - RX: MX1608RX2 2.4G-BMS rev 4.1, BQ25798 + BQ76905, 8 A H-köprü, 66×60 mm, 4 katman → `kaynaklar/RX_OKUBENI.md`, `kaynaklar/RX_dogrulama.json`
- Bu ortamda: `kicad` 7.0.11 apt adayı mevcut (skill'in test edildiği sürüm), Java kurulu, `kicad-cli` kurulu değil.
- Paketlerden çıkan, tuzak listesine eklenecek dersler:
  1. KiCad 7 çok parçalı bölgenin yalnız ilk dış hattını kaydediyor → güç bölgeleri tek dış hatlı bölgelere bölünmeli.
  2. 3D model indirmesi `404: Not Found` (14 bayt) olarak boş gelebiliyor → dosya boyutu denetlenmeli, gerekirse parametrik model.
  3. Pin türü önek eşleşmesi (BQ25798 INT güç girişi sanıldı) → pin türleri tek tek doğrulanmalı.
  4. Ped içi via lehim emer → küçük SMD pedlerin dışına alınmalı ya da "via plugging" seçilmeli.
  5. İç katman bakır kalınlığı siparişte ayrıca seçilmeli (0.5 oz varsayılanında ısınma).
  6. CPL önek listesiyle süzülmemeli (`NTC` öneki listede olmadığı için TX'te NTC1, RX'te NTC1/NTC2 dizgiden düştü) → CPL, kartta `attr smd` olup `exclude_from_pos_files` olmayan bütün parçalardan üretilmeli; üretimden sonra "BOM'daki SMD ⊂ CPL" denetlenmeli.

## Kararlar
| Tarih | Karar | Neden |
|---|---|---|
| 2026-12-18 | İş beklemeye alındı | Kullanıcı isteği: "sonra düzeltirsin" |
| 2026-12-18 | NTC'lerin CPL'de olmaması hata; CPL'ye eklenerek `uretim_paketi_TX_2.zip` / `uretim_paketi_RX_2.zip` üretildi | Kullanıcı onayı: "NTC'ler hata, düzelt". Konum kart dosyasından, diğer bütün satırlarla birebir aynı dönüşümle (TX: X = x − 100, Y = 165 − y; RX: Y = 160 − y); R_0603 dönüş düzeltmesi gerektirmez. Yalnız CPL.csv ve OKUBENI.md değişti (betik: `kaynaklar/ntc_cpl_duzelt.py`) |

## İlerleme günlüğü
| Tarih | Ne yapıldı | Model |
|---|---|---|
| 2026-12-18 | Eksik kod tespit edildi; TX/RX zip'leri açılıp incelendi; `pcbkit.py`/`build.py` içlerinde de yok | Opus |
| 2026-12-18 | TX/RX paketleri teslim kapısından geçirildi: tek kesin hata NTC'lerin CPL'de olmaması; LCSC uyarıları OKUBENI ile tutarlı | Opus |
| 2026-12-18 | NTC düzeltmesi: TX CPL 71 → 72, RX 127 → 129 satır; OKUBENI'lere düzeltme notu. Kapı: ikisi de KALDI'sız, koşullu (elle: JLC dizgi önizlemesi, BOM stok/fiyat). Paketler kullanıcıya dosya olarak gönderildi; Drive bağlayıcısının ~7 MB sınırı nedeniyle zip'ler (10 ve 14 MB) Drive'a yüklenemedi, Drive'da boş `ciktilar/` klasörü açıldı | Opus |
| 2026-12-29 | Doğruluk kuralları bu işe uyarlandı, "Doğrulanacaklar" listesi açıldı. İş beklemede; tasarım dosyalarına dokunulmadı | ana oturum |

## Sıradaki adımlar
1. **Kullanıcıdan:** referans kartın (12 V / 3 A PWM LED sürücü) üretildiği claude.ai sohbetindeki `uretim_paketi.zip`'i (içinde `pcbkit.py` + `build.py`) bulup yüklemesi.
   - Bulunamazsa: `pcbkit.py` SKILL.md Bölüm 8–9'a göre yeniden yazılır ve referans kartla test edilir (uzun iş).
2. KiCad 7.0.11 + Freerouting kurulumu, iki tasarımda bağımsız DRC.
3. `dogrula.py` yazılıp TX ve RX paketlerinde denenmesi (TX/RX zip'leri yeniden yüklenmeli).
4. SKILL.md güncellemesi (ders 6 dahil), paketleme, kullanıcıya teslim.
5. **Kullanıcıdan (sipariş öncesi):** JLC sipariş ekranında dizgi önizlemesinde NTC'lerin yerini ve SOT/SOIC dönüşlerini kontrol etmek; BOM stok/fiyat tarihini not etmek.

## Açık sorular
- `pcbkit.py` / `build.py` hangi sohbette veya dosyada?
