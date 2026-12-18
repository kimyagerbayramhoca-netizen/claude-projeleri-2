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

## Kararlar
| Tarih | Karar | Neden |
|---|---|---|
| 2026-12-18 | İş beklemeye alındı | Kullanıcı isteği: "sonra düzeltirsin" |

## İlerleme günlüğü
| Tarih | Ne yapıldı | Model |
|---|---|---|
| 2026-12-18 | Eksik kod tespit edildi; TX/RX zip'leri açılıp incelendi; `pcbkit.py`/`build.py` içlerinde de yok | Opus |
| 2026-12-18 | TX/RX paketleri teslim kapısından geçirildi: tek kesin hata NTC'lerin CPL'de olmaması; LCSC uyarıları OKUBENI ile tutarlı | Opus |

## Sıradaki adımlar
1. **Kullanıcıdan:** referans kartın (12 V / 3 A PWM LED sürücü) üretildiği claude.ai sohbetindeki `uretim_paketi.zip`'i (içinde `pcbkit.py` + `build.py`) bulup yüklemesi.
   - Bulunamazsa: `pcbkit.py` SKILL.md Bölüm 8–9'a göre yeniden yazılır ve referans kartla test edilir (uzun iş).
2. KiCad 7.0.11 + Freerouting kurulumu, iki tasarımda bağımsız DRC.
3. `dogrula.py` yazılıp TX ve RX paketlerinde denenmesi (TX/RX zip'leri yeniden yüklenmeli).
4. SKILL.md güncellemesi, paketleme, kullanıcıya teslim.

## Açık sorular
- `pcbkit.py` / `build.py` hangi sohbette veya dosyada?
- TX'te `NTC1`, RX'te `NTC1` ve `NTC2` BOM'da ve SMD (`attr smd`, F.Cu) ama CPL'de yok: JLC dizmez. Bilinçli mi (elle lehim), hata mı? OKUBENI'deki elle lehim listesinde NTC yok. (teslim-kontrolu bulgusu, 2026-12-18)
