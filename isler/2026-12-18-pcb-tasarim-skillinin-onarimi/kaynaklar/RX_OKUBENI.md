# MX1608RX2 2.4G-BMS — rev 4.1 (2026-11-20)

ESP32-C3 (BLE 5 / Wi-Fi / ESP-NOW) kumandalı RC araç kartı. **2S LiFePO4 ya da 2S LiPo** paketle çalışır.
Kimya montajda seçilmez; **tek BOM** vardır. Kimya kumandadan seçilir. Araç yazılımı seçimi NVS'de saklar ve
eşikleri BQ76905 ile BQ25798'e yazar.

Kart üstünde bulunanlar:
- USB-C şarj: BQ25798 buck-boost
- 2S koruma + iç balans: BQ76905
- 8 A sürüş H-köprüsü, 3 A direksiyon sürücüsü, ses çıkışı
- Qwiic I2C genişleme

| | |
|---|---|
| Kart | 66.00 × 60.00 mm, 4 katman (F / In1 GND / In2 / B), FR-4 Tg170 1.6 mm (JLC04161H-7628), dış 1 oz / **iç 1 oz (siparişte seçin)**, ENIG |
| Batarya | 2S LiFePO4 (6.4 V nominal) ya da 2S LiPo (7.4 V nominal); XT30 (J1) |
| Şarj | USB-C 5 V (J6) → BQ25798 2S şarj. Giriş akımı donanım tavanı 2.39 A (ILIM_HIZ). Şarj akımı ve VREG yazılımla ayarlanır (LiFePO4 7.20 V / LiPo 8.40 V) |
| Sürüş motoru | 8 A sürekli. TPS28225 ×2 + N-MOSFET köprü, INA180 ile akım ölçümü (0.1 V/A) |
| Direksiyon motoru | DRV8833 paralel mod: sürekli ≤ 1.5 A (kilitli tutma yazılımla sınırlı), kısa tepe 3 A |
| BMS | BQ76905 (I2C 0x08). Alçak taraf DSG/CHG: CSD16340Q3 ×2. Şönt 2 mΩ Kelvin. FET bölgesi NTC1 |
| Lojik besleme | +5 V: TPS54202 buck + VBUS diyot-VEYA; 3V3: SPX3819 LDO |

---

## 1. ÖNCE OKU — kritik uyarılar

1. **Pil türü kumandadan seçilmeden şarj sınırı 3.60 V/hücredir.** Bu "ortak güvenli" kiptir: COV 3.70 V, CUV 3.00 V, balans kapalı.
   - Seçim servis menüsünden yapılır (kumandada iki düğme 3 s).
   - Araç seçimi yalnız şu koşullarda kabul eder: motor ≥ 2 s duruyor, şarj yok, BMS hatası yok.
   - LiFePO4 istenirken bir hücre 3.60 V'un üstündeyse istek reddedilir.
   - LiPo seçimi önce "doğrulama bekliyor" olarak kaydedilir.
2. **Balans soketi J3 (1 = B−, 2 = orta, 3 = B+) mutlaka takılı olmalı.** BQ76905 hücre gerilimlerini J3'ten ölçer. J3 takılmadan BMS hücreleri göremez; FET'ler kapalı kalır.
   Takma sırası: önce J1 (güç), sonra J3. Sökerken tersi.
3. **Polarite:** J1 XT30, pin 2 = B+, pin 1 = B−. Pil kablosuna dişi XT30 lehimlerken + ucu fişin "+" işaretine gelmeli. J2 dişi XT30'dur (motor); pil fişi takılamaz.
4. **USB-C girişi yalnız 5 V'tur** (CC 5.1k çekme-aşağı, PD pazarlığı yok). En az 2 A veren bir kaynak kullanın.
   - Kaynak daha zayıfsa BQ25798'in giriş gerilimi optimizasyonu (VINDPM) akımı düşürür.
   - Şarj süresi uzar ama kart zarar görmez.
5. **Programlama USB-C'den yapılır** (ESP32-C3 yerel USB, IO18/IO19).
   - İndirme kipi: SW1 (EŞLE/BOOT) basılıyken kartı açın.
   - Eşleştirme: açılıştan sonraki 30 s içinde SW1'e 3 s basın. Açılış anında basılı tutmayın.
6. **Yazılım sınırları (donanımı korur):**
   - Sürüş PWM görevi ≤ %97 (bootstrap).
   - Kalkışta ≥ 300 ms rampa.
   - `I_MOT` > 12 A olursa görevi düşürün.
   - Radyo bağlantısı 300 ms kesilirse motorlar durur (failsafe).
7. JP1 lehim köprüsü kapatılırsa kart anahtarsız (J7) sürekli açık kalır. JP2 NTC seçimidir: 1-2 köprülü = kart NTC2 (fabrika); 2-3 = harici J8 (103AT, B3435).

## 2. Soketler, köprüler, düğme

| Ref | Tip | Görev / pinler | Akım |
|---|---|---|---|
| J1 | XT30 erkek | Batarya: 1 = B−, 2 = B+ | 15 A |
| J2 | XT30 dişi | Sürüş motoru (M1A / M1B) | 15 A tepe |
| J3 | JST-XH 3P | Balans: 1 = B−, 2 = orta, 3 = B+ | sinyal |
| J4 | JST-XH 2P | Direksiyon motoru (M2A / M2B) | 1.5 A sürekli / 3 A tepe |
| J5 | PicoBlade 2P | Hoparlör / ses modülü (F2 1.5 A PTC) | 1 A |
| J6 | USB-C (TYPE-C-31-M-12) | 5 V şarj + ESP32 USB (programlama/seri) | 2.4 A |
| J7 | KK 2.54 2P | Güç anahtarı (yalnız Q3 kapı akımı, ≈ 65 µA) | — |
| J8 | JST-PH 2P | Harici pil NTC 10 kΩ B3435 (JP2 2-3) | — |
| J9 | JST-SH 4P (Qwiic) | 1 GND, 2 3V3, 3 SDA, 4 SCL | — |
| JP1 | Lehim köprüsü | Kapalı = anahtarsız sürekli açık | — |
| JP2 | 3'lü lehim köprüsü | 1-2 = kart NTC2 (fabrika), 2-3 = J8 | — |
| SW1 | Dokunsal düğme | IO9: EŞLE (açılıştan sonra 3 s) / BOOT (açılışta basılı) | — |

Test pedleri alt yüzdedir: TP1–TP20. Etiketler serigrafide (GND, 3V3, EN, IO9, D−/D+, SCL/SDA, VSYS, 5V, IMOT, VBUS, SYS, ALRT, INT, QON, CE, REGN, B−).

## 3. Bloklar ve sabit donanım ayarları

**Şarj — BQ25798 (U5):**
- Anahtarlama 750 kHz. L1 2.2 µH (Isat ≥ 5 A, en kötü tepe 3.35 A). BTST C44/C45 47 nF, REGN C46 4.7 µF.
- ILIM_HIZ: R33 71.5k (REGN) / R34 100k → 2.39 A giriş tavanı. PROG R32 8.2k.
- TS: R35 5.23k / R36 28k. Şarj −1 °C altında ve 60 °C üstünde durur; 9 °C altında %20 akım, 44 °C üstünde VREG −400 mV.
- STAT → D9 (yanık = şarj, 1 Hz = hata). CE: Q8 2N7002 (IO3 yüksek → şarj izinli).
- Giriş koruması: F3 2.6 A PTC, D2 SMF24A TVS, U9 USBLC6 (D+/D−). C49 47 µF söndürme: ESR 0.8 Ω'a kadar 20 V hatalı kaynakta tepe 25.4 V.

**BMS — BQ76905 (U4):**
- 2S bağlı; kullanılmayan VC girişleri orta uca (VCM) bağlı. Hücre girişleri R19–R21 20 Ω + C16–C18 1 µF.
- BAT besleme: D7 (BAT54WS) → R22 100 Ω + C29 2.2 µF.
- Akım: R14 2 mΩ şönt, net-tie NT1–NT3 ile Kelvin. SRP/SRN filtresi R15/R16 100 Ω + C15 100 nF.
- I2C: R28/R29 470 Ω seri. ALERT → TP15. REGOUT → C31 1 µF.
- DSG/CHG FET kaybı 8 A en kötü durumda 1.2 W → Tj ≈ 67 °C.

**Güç:**
- Q3 AGM30P05AP yumuşak anahtar (J7 / JP1), F1 15 A hızlı sigorta (BMS arızasına yedek).
- +5 V rayı: TPS54202 buck (giriş VSYS, D5) ile VBUS (D6 Schottky) diyot-VEYA. Pil yokken ya da şarjda ESP32 USB'den beslenir.
- 3V3: SPX3819 LDO, Tj ≈ 74 °C (en kötü).

## 4. İlk enerji (bring-up) sırası

1. **Pilsiz, USB-C'den:** 5 V kaynak, akım sınırı 0.5 A.
   - TP13 VBUS ≈ 5 V, TP10 5V ≈ 4.7 V (D6 düşümü), TP2 3V3 = 3.30 V olmalı.
   - Yazılımı yükleyin.
   - I2C taramasında 0x6B (BQ25798) görünmeli. BQ76905 (0x08) pil yokken yanıt vermeyebilir.
2. **Pil, akım sınırlı kaynakla:** J1 + J3'e 2S yerine akım sınırlı laboratuvar kaynağı (7.0 V, 0.3 A) ve hücre ortası için bölücü.
   - BQ76905 0x08'de görünmeli.
   - Hücre gerilimleri ±10 mV, TP20 B− ↔ GND farkı ≈ 0 olmalı.
   - DSG/CHG FET'leri yazılımdan açılınca VSYS gelir.
3. **Yükte:** motorları takmadan önce PWM'i %10 ile deneyin.
   - `I_MOT` ofsetini (0 A'da ≈ 0 V) kaydedin.
   - Sonra motor + rampa testi.
   - Şarjı ilk kez kimya seçiliyken izleyerek yapın: VREG, ICHG ve TS okumalarını kontrol edin.

## 5. Üretim dosyaları

| Dosya | İçerik |
|---|---|
| `proje.kicad_pro/.kicad_pcb/.kicad_sch` | KiCad 7+ proje (kütüphaneler `MX1608_BMS.*`, 3D modeller `MX1608_BMS.3dshapes`) |
| `gerber/` | F_Cu, In1_Cu, In2_Cu, B_Cu, F/B_Mask, F/B_SilkS, F_Paste, Edge_Cuts + `proje.drl` (Excellon) |
| `BOM.csv` | 72 satır / 138 parça (Designator, Value, Footprint, MPN, LCSC, Quantity, Description) |
| `CPL.csv` | 129 SMD parça (JLC formatı) |
| `montaj_ust.pdf`, `montaj_alt.pdf`, `sema.pdf` | Montaj çizimleri ve şema |

Diğer notlar:
- **Elle lehimlenen THT parçalar:** C19, C20, J1, J2, J3, J4, J5, J7, J8.
- **Katman yığını:** JLC04161H-7628. In1 kesintisiz GND. In2 sinyal + SW1/SW2 + Kelvin. Kontrollü empedans gerekmiyor; USB 2.0 FS kısa hat.
- **Kurallar:** en ince iz 0.15 mm, en dar açıklık 0.20 mm, via 0.5/0.3 mm (güç viaları 0.6/0.3 ve 0.8/0.4), bakır–kenar ≥ 0.5 mm.
- **Doğrulama:** KiCad DRC 0 hata / 0 uyarı / 0 bağlantısız ped. Şema ↔ PCB netlist farkı 0. Şema ERC 0 hata. Bağımsız denetim: bölüm 8.
- **LCSC kodu `?` olan kalemler** siparişte MPN ile eşleştirilmeli: C49, D2, D7, D8, D9, F3, L2, R19–R21, R32, R33, R35, R36, SW1.

## 6. rev 4.0 son kontrolde yapılan düzeltmeler (2026-11-20)

- **BQ25798 çevresi yeniden yerleşti:**
  - C44 (BTST1) pin hizasına alındı. C46 ve C48 kaydırıldı.
  - C45 (BTST2) sol kolon şeridine alındı. R32, R33, R37 yeniden yerleşti. TP16 taşındı.
  - Sol kolon (ILIM, BATP, BTST2, PROG, INT) ve üst sıra (TS, SDA, SCL, CE, QON) 0.4 mm adımlı kaçış ön-izleriyle çözüldü.
- **BQ76905 çevresi yeniden yerleşti:** R22/C29 (BAT filtresi) ve D7 üst bölgeye, C31/R28/R29/TP15 alt-sağa alındı.
  - Sağ kolonda merdiven kaçış: REGOUT, ALERT, SDA, SCL, VSS.
  - Alt sırada şaşırtmalı via: SRN, TS, DSG, CHG.
  - C10 (+5 V toplu) U8 yanına taşındı.
- **Güç bölgeleri tek dış hatlı bölgelere bölündü.** KiCad 7 çok parçalı bölgenin yalnız ilk hattını kaydediyordu; PP, SW1, SW2 ve BUCK_IN bağlantıları kopuktu.
- U5 güç pinleri (SYS, SW1, SW2, PMID) bölgelere izle bağlandı. BUCK_IN bölgesi ped bindirmeli yapıldı. BATN_S iki dikiş viası aldı.
- JP2 net-tie grubu (1,2) etkinleştirildi. BMS_D termal viaları yönlendirmeden önce eklendi; In2 sinyalleri bunlardan kaçınıyor.
- **Kelvin çifti SNS_P, SNS_N'nin altına/yanına rehberli yönlendirildi.** Ortalama ayrım 1.25 → 0.6 mm, döngü alanı ≈ 55 → 34 mm².

## 7. 3D görünüm

- Açma: zip'i klasör olarak çıkarın → `proje.kicad_pcb` → `Alt+3`. `MX1608_BMS.3dshapes` klasörü kart dosyasının yanında kalmalı (model yolları `${KIPRJMOD}`). Mekanik CAD için `Dosya → Dışa Aktar → STEP`.
- Denetim (`dogrulama.json` → `3d`): 138 / 138 bileşen modelli, 37 STEP dosyası, KiCad 3D yükleyicisi 138 başvurunun tamamını yükledi, STEP dışa aktarımında 138 / 138 bileşen → BAŞARILI. Gövdesiz (BOM dışı) 33 ayak izi: FID×3, JP×2, MH×5, NT×3, TP×20.
- Parametrik (yaklaşık) modeller: dış çerçeve ayak iziyle birebir, yükseklik katalog ana ölçüsü, iç ayrıntı yaklaşık. Kutu ve mekanik tasarımda üretici çizimi esastır. Diğer modeller KiCad / Espressif kütüphanelerinden.

| Ref | Kılıf | Model ölçüsü |
|---|---|---|
| U4 | QFN-20 3.5 × 3.5 (BQ76905) | 3.5 × 3.5 × 0.9 mm |
| U5 | VQFN-29 RQM 4 × 4 (BQ25798) | 4 × 4 × 0.9 mm |
| J6 | USB-C HRO TYPE-C-31-M-12 | kabuk 8.94 × 7.3 × 3.2 mm |
| F3 | 1812 PTC (MF-MSMF260) | 4.5 × 3.2 × 0.9 mm |
| J1 / J2 | XT30UPB-M / XT30UPB-F | gövde ≈ 9.4 mm + lehim ayağı 3.0 mm |
| Q1–Q7 | PowerPAK 1212-8 | 3.05 × 3.05 × 1.04 mm |
| F1 | NANO2 451/453 | 6.1 × 2.69 × 2.69 mm |
| J5 | PicoBlade 53047-0210 | gövde ≈ 4.2 mm + uç 2.3 mm |
| Q8 | SOT-323 | 2.0 × 1.25 × 0.95 mm |
| R32–R40, C37, C41, C44, C45, C47, C48, C50, C54 | 0402 | R 1.0 × 0.5 × 0.35 mm, C 1.0 × 0.5 × 0.5 mm |

- 2026-11-20: U4, U5, J6 ve F3'ün model dosyaları indirme hatasıyla boş gelmişti (`404: Not Found`, 14 bayt); ilk 3D görselde bu parçalar görünmüyordu. Modeller parametrik olarak yeniden üretildi. Gerber, delik, BOM, CPL, PCB ve şema değişmedi.

## 8. Bağımsız denetim ve rev 4.1 düzeltmeleri (2026-11-20)

**Sonuç:** üretime uygun. Bulunan hatalar düzeltildi, kalanlar aşağıda gerekçesiyle listelendi.

| Denetim | Sonuç |
|---|---|
| Şema ERC (kicad-cli netlisti + pin türleri) | 0 hata. 16 kullanılmayan pin NC işaretli |
| KiCad DRC (dolgu yenilenerek, uyarılar dahil) | 0 hata, 0 uyarı, 0 bağlantısız ped |
| Bağımsız geometri (KiCad'den ayrı) | Net-arası açıklık en dar 0.200 mm (4 katman). Kenar ≥ 0.50 mm. Delik-delik ≥ 0.30 mm. Halka: via 0.10, PTH 0.15 mm. Açık net 0, yetim bakır 0 |
| Gerber ↔ kart | Bakır dökümler Gerber'de birebir (fark ≤ %0.04). Excellon delik sayısı = kart |
| Montaj | 3 fiducial (1 mm bakır / 2 mm maske). EP pasta oranı: U2 %63 (maske açıklığına göre), U4 %62 |

**rev 4.1'de düzeltilenler**
- **Şema türleri:** BQ25798 INT pini önek eşleşmesi yüzünden güç girişi tanımlıydı → açık-akaçlı çıkış. DRV8833 paralel çıkışları üç-durumlu yapıldı.
- **PWR_FLAG:** BMS_BAT ve VBUS_F'ye eklendi. 3V3'tekini kaldırdım; o rayı U3 çıkışı sürüyor.
- **Direksiyon yolları:** İç katmanda 0.4 mm idi; parça parça genişletildi (VSYS ortalama 1.3 mm, M2A 0.6–1.2 mm, M2B 0.8–1.5 mm). Yol direnci VSYS→U2 −%54, M2A −%37, M2B −%31. VSYS katman geçişine 3 paralel via eklendi.
- **İz köşeleri:** 20 adet 90° köşeye 45° pah kırıldı.
- **Ped içi vialar:** 6 via küçük SMD pedlerin dışına taşındı (Q2, Q5, Q7 kaynak; Q1.2; F1.2). Böylece lehim emilmesi önlenir.
- **Tedarik:** LCSC kodları eklendi: U1 ESP32-C3-MINI-1U-H4 (C3013922; -H4X de olur), Q1/Q2 CSD16340Q3 (C47616), L1 MWSA0603S-2R2MT (C408445).

**Kalan, gerekçesiyle kabul edilenler**
- **İç bakır 1 oz sipariş edilmeli.** 0.5 oz ile M2A'nın 8 mm'lik dikey iç katman bölümü 1.5 A'de ≈ 30 °C ısınır (yanında AUX_G / MOT_IO izleri var, genişletilemedi). Yazılımda direksiyon kilitli tutma PWM'i ≤ %60 ile sınırlanmalı.
- **Şarj SW1/SW2 iç katman bantları:** en dar 0.70 / 0.92 mm, ≈ 8 mm uzunlukta. 2.5 A'de bant başına ≈ 60 mW harcanır; 1 oz iç bakırla yarıya iner.
- **Pah kırılamayan 4 köşe** (SPK_P, SCL_B, SDA_B ×2): iç tarafta 0.20 mm sınırında komşu bakır var. Düşük hızlı hatlar olduğu için elektriksel etkisi yok.
- **Q1.1 kaynak pedindeki via:** yer olmadığı için taşınamadı. Q1/Q2 dren pedlerindeki 12'şer termal via bilinçli. Siparişte "via plugging / epoxy filled" seçilirse lehim emilmesi tamamen kalkar.
- **Dekuplaj mesafeleri:**
  - DRV8833 VM → C1 10 µF 4.5 mm. In1 GND düzlemi 0.2 mm altta olduğu için döngü küçük.
  - BQ25798 BAT → C42/C43 6.5 mm. BAT pini anahtarlama döngüsünün dışında.
  - BQ25798 VBUS / PMID / SYS 100 nF kondansatörleri pine 0.44–1.44 mm.
- **H-köprü FET'leri (Q3–Q7) dren pedinde termal via yok.** Dren netleri (VSYS, M1A, M1B) üst katmanın geniş dökümlerinde; alt katmanda aynı net bakırı olmadığı için via ısıyı taşıyamaz. Hesap (8 A, VGS 5 V, 100 °C RDS): FET başına ≈ 0.6 W, Tj ≈ 70–75 °C (40 °C ortam). Motor çıkışındaki 2.1 mm boğazlar kısa (< 3 mm); 8 A'de ≈ 30 mW, ihmal edilebilir.

## 9. CPL düzeltmesi (2026-12-18)

- `NTC1` (FET bölgesi, BMS TS) ve `NTC2` (kart NTC'si, JP2 1-2 fabrika ayarı) BOM'da ve SMD olduğu hâlde `CPL.csv`'de yoktu; JLC dizgide bu iki parçayı yerleştirmeyecekti. CPL'ye eklendi (10k NTC B3380, R_0603, NCP18XH103F03RB, LCSC C77131):
  - NTC1: X 54.5000 mm, Y 25.3000 mm, Top, 0°
  - NTC2: X 18.6000 mm, Y 10.6000 mm, Top, 0°
- Konumlar kart dosyasından alındı; diğer 127 satırla aynı orijin (X = x − 100, Y = 160 − y). R_0603 için dönüş düzeltmesi gerekmez. CPL artık 129 SMD parça.
- Kök neden: CPL üreteci parçaları önek listesiyle süzüyordu ve `NTC` öneki listede yoktu.
- Gerber, delik, BOM, kart ve şema dosyaları değişmedi.
