# MX1608 KUMANDA (TX) r1.1 — üretim paketi

ESP32-C3-MINI-1U (U.FL harici anten) + BQ24075 USB-C şarj/güç yolu + DW01A/FS8205A 1S koruma.
Kart 100 × 65 mm, 2 katman FR-4 Tg170 1.6 mm, 1 oz, ENIG.

## İçerik
| Dosya | Açıklama |
|---|---|
| `proje.kicad_pro / .kicad_pcb / .kicad_sch` | KiCad 7/8/9 projesi (şema ↔ PCB netlist farkı 0) |
| `MX1608_TX.pretty`, `MX1608_TX.kicad_sym`, `MX1608_TX.3dshapes` | Proje-yerel ayak izi, sembol ve 3D model kütüphaneleri |
| `gerber/` | RS-274X: F_Cu, B_Cu, F_Mask, B_Mask, F_SilkS, B_SilkS, F_Paste, Edge_Cuts + `proje.drl` (Excellon) |
| `BOM.csv` | Designator, Value, Footprint, MPN, LCSC, Quantity, Description |
| `CPL.csv` | Dizgi (JLC formatı, sol-alt köşe orijin); yalnız SMD parçalar |
| `montaj_ust.pdf`, `montaj_alt.pdf`, `sema.pdf` | Montaj çizimleri ve şema |

## Fabrika ayarları (JLCPCB)
2 katman, 1.6 mm, 1 oz dış bakır, ENIG, yeşil maske / beyaz serigrafi. En dar iz/boşluk 0.20/0.20 mm, en küçük via 0.5/0.3 mm.
PCBA: yalnız üst yüz. CPL dönüşlerini JLC önizlemesinde kontrol edin (SOT-23 ve TSSOP-8 için düzeltme uygulandı).

## Elle lehimlenecek (THT) parçalar
BZ1 buzzer, J2/J6 JST-PH, J3/J4 5 pin başlık (çubuklar), J5 4 pin dişi soket (OLED), SW1 kayar anahtar, SW2–SW7 6 mm tuşlar.

## Tedarikte doğrulanacak LCSC kodları (BOM'da `?`)
D1 SMF12A, D6/D7 LED, F1 PTC, R5 1.78k, R6 1.6k, U3 DW01A ve THT parçalar. (U1: ESP32-C3-MINI-1U-H4, C3013922; -H4X de olur.)
JLC eşleştirmesi MPN üzerinden yapılabilir.

## Mekanik
- OLED modülü (0.96", SSD1306, I2C) J5'e doğrudan takılır, gövdesi U1'in üzerine uzanır ve kart üst kenarıyla aynı hizada biter.
  Soket pin sırası: **1 = SDA, 2 = SCL, 3 = VCC (3V3), 4 = GND**. Modülün pin sırası GND-VCC-SCL-SDA olmalıdır.
  VCC-GND sırası farklı modüllerde ters bağlanır, bu yüzden takmadan önce modül yazısını kontrol edin. Görüntü yazılımda 180° döndürülür.
- KY-023 çubuk modülleri J3/J4'e 5 telli kabloyla bağlanır (GND, 3V3, VRx, VRy, SW). Modül **3.3 V** ile beslenir, 5 V verilmez.
- SW1 güç anahtarı üst kenardadır ve yalnız LDO'yu açıp kapatır. Anahtar kapalıyken USB-C ile şarj sürer.

## İlk enerji (bring-up)
1. Pil takmadan USB-C (akım sınırlı, 5 V / 0.5 A): VBUS ≈ 5 V, VSYS ≈ 4.4–5.5 V, PGOOD (yeşil) yanar, CHG söner.
   SW1 açıkken 3V3 = 3.30 V ± %2 olmalıdır (TP2).
2. Pili takarken polariteyi J2 serigrafisinden doğrulayın (1 = +). Q1 ters takmada yolu keser, ama bağlantıyı yine de doğrulayın.
   BAT (TP4) değeri hücre gerilimine eşit olmalıdır. Şarjda CHG (kırmızı) yanar; 0.5 A, 4.20 V.
3. İlk yazılım USB-C üzerinden yüklenir (USB-JTAG/CDC). Gerekirse OK tuşu (IO9) basılıyken güç verilir.
   Çubuk uçları ve merkezi menüden kalibre edilir (ADC tam ölçek ≈ 2.37 V, ham kod ≈ 3890).
   Tuş eşikleri: 275 / 735 / 1132 / 1536 / 1999 mV.

## 3D görünüm

- Açma: zip'i klasör olarak çıkarın → `proje.kicad_pcb` → `Alt+3`. `MX1608_TX.3dshapes` klasörü kart dosyasının yanında kalmalı (model yolları `${KIPRJMOD}`). Mekanik CAD için `Dosya → Dışa Aktar → STEP`.
- Denetim (`dogrulama.json` → `3d`): 85 / 85 bileşen modelli, 20 STEP dosyası, KiCad 3D yükleyicisi 85 başvurunun tamamını yükledi, STEP dışa aktarımında 85 / 85 bileşen → BAŞARILI. Gövdesiz (BOM dışı) 16 ayak izi: FID×3, MH×4, TP×9.
- Parametrik (yaklaşık) model: J1 USB-C HRO TYPE-C-31-M-12, kabuk 8.94 × 7.3 × 3.2 mm. Dış çerçeve ayak iziyle birebir, iç ayrıntı yaklaşık; kutu tasarımında üretici çizimi esastır. Diğer modeller KiCad / Espressif kütüphanelerinden.
- 2026-11-20: J1 model dosyası indirme hatasıyla boş gelmişti (`404: Not Found`, 14 bayt); ilk 3D görselde USB-C görünmüyordu. Model parametrik olarak yeniden üretildi. Gerber, delik, BOM, CPL, PCB ve şema değişmedi.

## Bağımsız denetim ve r1.1 düzeltmeleri (2026-11-20)

**Sonuç:** üretime uygun.

| Denetim | Sonuç |
|---|---|
| Şema ERC | 0 hata. 19 kullanılmayan pin NC işaretli. DW_VCC ve VBUS'a PWR_FLAG eklendi; 3V3'tekini kaldırdım (U4 çıkışı sürer) |
| KiCad DRC (dolgu yenilenerek, uyarılar dahil) | 0 hata, 0 uyarı, 0 bağlantısız ped |
| Bağımsız geometri | Açıklık en dar 0.200 mm. Kenar ≥ 0.50 mm. Delik-delik ≥ 0.25 mm. Halka: via 0.10, PTH 0.20 mm. Açık net 0, yetim bakır 0 |
| Gerber ↔ kart | Dökümler birebir. Excellon 344 delik = kart |
| Akım | En yüksek akım 0.5 A şarj (PTC 0.75 A). Bütün yollar 1 oz'da ΔT < 10 °C |

- **Düzeltilen:** 8 adet 90° iz köşesine 45° pah kırıldı.
- **Kalan köşe:** LED2_K'de 1 köşe; iç tarafta 0.20 mm sınırında komşu bakır var, elektriksel etkisi yok.
- **Dekuplaj mesafeleri:** BQ24075 IN 1.8 mm (4.7 µF), BAT 2.5 mm (10 µF), DW01A VCC 3.5 mm (RC filtre), LDO IN 1.5 mm. Düşük frekanslı devreler olduğu için kabul edildi.

## CPL düzeltmesi (2026-12-18)

- `NTC1` (10k NTC B3380, R_0603, NCP18XH103F03RB, LCSC C77131) BOM'da ve SMD olduğu hâlde `CPL.csv`'de yoktu; JLC dizgide bu parçayı yerleştirmeyecekti. CPL'ye eklendi: X 24.0000 mm, Y 14.0000 mm, Top, 0°. Konum kart dosyasından alındı; diğer 71 satırla aynı orijin (X = x − 100, Y = 165 − y). R_0603 için dönüş düzeltmesi gerekmez. CPL artık 72 SMD parça.
- Kök neden: CPL üreteci parçaları önek listesiyle süzüyordu ve `NTC` öneki listede yoktu.
- Gerber, delik, BOM, kart ve şema dosyaları değişmedi.
