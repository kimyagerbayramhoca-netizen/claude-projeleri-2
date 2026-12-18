# En yararlı 10 skill

Bu depoda Claude Code eklentileri olarak 318 skill etkin. Hepsi paralel olarak tarandı, 20 aday çıktı ve betikleri test edildi. Sonunda alan çeşitliliği gözetilerek 10 tanesi seçildi: 6'sı yazılım geliştirme, 4'ü iş ve işletme alanından.

| # | Skill | Eklenti | Ne işe yarar |
|---|-------|---------|--------------|
| 1 | code-reviewer | engineering-skills | PR, diff veya kod parçasını inceler, birleştirme kararı verir |
| 2 | tdd-guide | engineering-skills | Test üretir, kapsama boşluklarını bulur, red-green-refactor yürütür |
| 3 | red-green-proof | engineering-skills | Hatayı testle kanıtlar, düzeltmeyi geri alıp testin gerçekten kırıldığını doğrular |
| 4 | commit-craft | engineering-advanced-skills | Karışık değişiklikleri temiz commit serisine böler, sızan sırları engeller |
| 5 | dependency-auditor | engineering-advanced-skills | Bağımlılıklarda zafiyet ve lisans denetimi, yükseltme planı |
| 6 | ship-gate | engineering-advanced-skills | Canlıya çıkmadan önce kod tabanını tarar, kritik bulguda engeller |
| 7 | seo-audit | marketing-skills | Sitenin neden sıralanmadığını teknik, sayfa içi ve içerik düzeyinde bulur |
| 8 | financial-analyst | finance-skills | Oran analizi, DCF değerleme, bütçe sapması, tahmin |
| 9 | general-counsel-advisor | c-level-skills | Sözleşme ve term sheet risk taraması, IP ve mevzuat soruları |
| 10 | contract-and-proposal-writer | business-growth-skills | Sözleşme, teklif, SOW, NDA ve MSA taslağı yazar |

## 1. code-reviewer

**Ne yapar:** Pull request, diff, commit ya da yapıştırılan bir fonksiyonu inceler. Dile özgü kural paketleri uygular ve engelleyici/engelleyici olmayan bulgularla birleştirme kararı verir.

**İçinde ne var:**
- Betikler: `pr_analyzer.py`, `code_quality_checker.py`, `review_report_generator.py`
- `rules/universal.md` ve 13 dil için `languages/*.md` (Python, TypeScript/JavaScript, Go, Swift, Kotlin, C#, Java, C, C++, Rust, Ruby, PHP, Dart)
- Karar tablosu: 90+ ve yüksek bulgu yoksa Approve; 75+ ve en fazla 2 yüksek bulguysa Approve with suggestions; 50-74 Request changes; altı Block

**Ne zaman kullan:** "Bu PR birleştirilebilir mi?" ya da "bu fonksiyonda ne yanlış?" dediğinde.

**Örnek istek:**
```
feature-login dalını main ile karşılaştırıp kod incelemesi yap; birleştirmeye uygun mu söyle.
```

## 2. tdd-guide

**Ne yapar:** Jest, Pytest, JUnit ve Vitest için test üretir, kapsama raporundaki boşlukları P0/P1/P2 olarak sıralar, red-green-refactor döngüsünü yönlendirir.

**İçinde ne var:**
- Betikler: `test_generator.py`, `coverage_analyzer.py`, `tdd_workflow.py`, `fixture_generator.py`
- Ek betikler: `framework_adapter.py`, `metrics_calculator.py`, `format_detector.py`, `output_formatter.py`
- `references/` altında framework, TDD en iyi uygulamaları ve CI entegrasyonu rehberleri
- Property-based ve mutation testing bölümleri

**Ne zaman kullan:** Kod yazmadan önce ya da sonra test yazdırmak, kapsamayı artırmak istediğinde.

**Örnek istek:**
```
auth.py için pytest testleri yaz, önce başarısız olan testlerle başlayalım.
```

**Dikkat:** Yalnızca LCOV, JSON ve XML kapsama raporlarını okur. Birim test odaklıdır; E2E ve performans testi için başka araç gerekir. Üretilen testler iskelettir, insan gözden geçirmesi ister.

## 3. red-green-proof

**Ne yapar:** Şüpheli bir hatayı kanıtlanmış hataya çevirir. Önce nedeni doğrular, düzeltmeden önce kırılan bir test yazar, düzeltmeyi uygular ve sonunda düzeltmeyi geri alıp testin tekrar kırıldığını görür.

**İçinde ne var:**
- Betik: `red_green_evidence.py` (red-green-red kanıt kaydının eksiksiz olup olmadığını kontrol eder)
- Nedeni `Proven`, `Inferred` veya `Unknown` diye etiketleme kuralı
- Gerçek kırmızı alınamadığında yapısal, model ve karakterizasyon testi seçenekleri

**Ne zaman kullan:** Bir hatayı düzelttiğinde ya da "bu regresyon testi gerçekten işe yarıyor mu?" diye sorduğunda.

**Örnek istek:**
```
Bu hatayı red-green-proof ile kanıtla: bitmiş çalıştırmalar durum ucunda "çalışıyor" görünüyor.
```

## 4. commit-craft

**Ne yapar:** Karışık bir çalışma ağacını, her biri tek mantıksal değişiklik içeren commit serisine böler. Staged sırları ve `.env` dosyalarını commit oluşmadan engeller.

**İçinde ne var:**
- Betikler: `commit_planner.py`, `secret_gate.py`, `message_linter.py` (hepsi git'i yalnızca okur, asla stage/commit/push yapmaz)
- `assets/hooks/` altında `pre-commit`, `commit-msg`, `pre-push`
- `references/` altında commit serisi tasarımı, mesaj disiplini, sızıntı müdahalesi; ayrıca `series_checklist.md`

**Ne zaman kullan:** "Bunu commit et" dediğinde, işi commitlere bölmek veya push öncesi kontrol için.

**Örnek istek:**
```
Çalışma ağacımdaki değişiklikleri mantıklı commitlere böl ve mesajlarını yaz; push etme.
```

**Dikkat:** Gerçek bir sır yakalanırsa commit yapılmaz; `--no-verify` kullanılmaz. Push edilmiş bir sır önce yenilenmelidir.

## 5. dependency-auditor

**Ne yapar:** Proje bağımlılıklarını bilinen zafiyetler ve lisans uyumu açısından tarar, risk sırasına göre yükseltme planı çıkarır.

**İçinde ne var:**
- Betikler: `dep_scanner.py`, `license_checker.py`, `upgrade_planner.py`
- 8 ekosistem: Node, Python, Go, Rust, Ruby, Java, PHP, C#/.NET
- `references/` altında zafiyet değerlendirme, lisans uyumluluk matrisi ve bağımlılık yönetimi rehberleri

**Ne zaman kullan:** Sürüm öncesi, büyük sürüm yükseltmesinden önce veya lisans incelemesinde.

**Örnek istek:**
```
Projemin bağımlılıklarını zafiyet ve lisans açısından tara, yükseltme planı çıkar.
```

**Dikkat:** Betikler çevrimdışı çalışır ve canlı zafiyet servislerini çağırmaz; yaklaşık 16 CVE desenli yerleşik küme yalnızca ön tarama sayılır. Güncel kapsama için `npm audit`, `pip-audit` veya `cargo audit` ile birlikte kullanılmalıdır.

## 6. ship-gate

**Ne yapar:** Canlıya çıkmadan önce kod tabanını tarar ve 8 kategoride geçti/kaldı/elle doğrula raporu verir. Kritik bulgu varsa "DO NOT SHIP" der.

**İçinde ne var:**
- Betik: `ship_gate_scanner.py`
- `references/checks.md` ve `references/patterns.md`
- 8 kategori: SEC, DB, DEPLOY, CODE, AI, DEP, FE, OBS
- Üç sonuç: CLEAR TO SHIP, SHIP WITH CAUTION, DO NOT SHIP

**Ne zaman kullan:** "Deploy edebilir miyim?" ya da "canlıya çıkıyorum" dediğinde. Skill, deploy niyetini fark edince önce tarama yapıp yapmadığını sorar.

**Örnek istek:**
```
Canlıya çıkmadan önce ship-gate taramasını çalıştır ve kritik sorunları listele.
```

**Dikkat:** Yalnızca denetler, düzeltmez; CI/CD kurmaz ve deploy sonrası çalışmaz.

## 7. seo-audit

**Ne yapar:** Bir sitenin neden sıralanmadığını teknik SEO, sayfa içi ve içerik katmanlarında arar; öncelikli bir eylem planı sunar.

**İçinde ne var:**
- Betikler: `seo_checker.py` (tek sayfayı 0-100 puanlar), `seo_health_scorer.py` (7 kategoride site sağlığı puanı; saas/ecommerce/local/publisher)
- `references/` altında denetim çerçevesi, Core Web Vitals eşikleri, E-E-A-T ve şema türleri
- Rapor biçimi: yönetici özeti, bulgular (Sorun/Etki/Kanıt/Çözüm/Öncelik), öncelikli eylem planı

**Ne zaman kullan:** Trafik düştüğünde, bir sayfa Google'da görünmediğinde veya SEO denetimi istediğinde.

**Örnek istek:**
```
Sitemin ana sayfasını SEO açısından denetle ve neden sıralanmadığını açıkla.
```

## 8. financial-analyst

**Ne yapar:** Finansal tablolardan oran analizi yapar, DCF ile şirket değerler, bütçe sapmasını açıklar ve kurala dayalı tahmin kurar.

**İçinde ne var:**
- Betikler: `ratio_calculator.py`, `dcf_valuation.py`, `budget_variance_analyzer.py`, `forecast_builder.py` (yalnızca standart kütüphane)
- Şablonlar: sapma raporu, DCF analizi, tahmin raporu
- `references/` altında oran, değerleme, tahmin ve sektör uyarlamaları rehberleri
- `assets/sample_financial_data.json` örnek veri

**Ne zaman kullan:** "Bu işletme ne kadar eder?" ya da "harcama neden bütçeyi aştı?" sorularında.

**Örnek istek:**
```
Bu gelir tablosu ve bilançodan oran analizi yap, ardından 5 yıllık DCF değerlemesi çıkar.
```

## 9. general-counsel-advisor

**Ne yapar:** Sözleşme ve term sheet'lerde riskli maddeleri tarar, IP stratejisi ve mevzuat tetikleyicileri konusunda sorulacak soruları çıkarır.

**İçinde ne var:**
- Betikler: `contract_risk_scanner.py` (12 yaygın riskli madde), `term_sheet_analyzer.py` (0-100 kurucu dostu puan)
- `references/`: `contracts_playbook.md`, `ip_and_regulatory.md`, `term_sheet_decoder.md`
- Dört iş akışı: sözleşme incelemesi, term sheet yanıtı, IP denetimi, mevzuat tetikleyici değerlendirmesi

**Ne zaman kullan:** "Bu sözleşme riskli mi?" ya da "anlaşmada nelere dikkat etmeliyim?" dediğinde.

**Örnek istek:**
```
Ekteki SaaS sözleşmesini riskli maddeler açısından tara ve avukata götürülecek maddeleri listele.
```

**Dikkat:** Hukuki tavsiye değildir; çıktılar yetkili bir avukatla görüşmek için başlangıç noktasıdır.

## 10. contract-and-proposal-writer

**Ne yapar:** Serbest çalışma sözleşmesi, teklif, SOW, NDA ve MSA taslakları yazar. ABD (Delaware), AB (GDPR), Birleşik Krallık ve DACH için bölgeye özgü maddeler içerir.

**İçinde ne var:**
- Betik yok; tamamı yönergeler ve şablonlardan oluşur
- Şablon A: sabit fiyatlı web geliştirme sözleşmesi; Şablon B: aylık danışmanlık retaineri; Şablon C: SaaS ortaklık sözleşmesi
- GDPR Madde 28 veri işleme eki bloğu
- pandoc ile DOCX'e dönüştürme adımları, sık yapılan hatalar ve en iyi uygulamalar

**Ne zaman kullan:** Yeni bir müşteriyle çalışmaya başlarken hızlıca sözleşme veya teklif gerektiğinde.

**Örnek istek:**
```
Almanya'daki bir müşteri için sabit fiyatlı yazılım geliştirme sözleşmesi taslağı hazırla, GDPR eki dahil olsun.
```

**Dikkat:** Hukuki danışmanlığın yerini tutmaz; yüksek tutarlı veya karmaşık işlerde avukata gösterilmelidir.

## Nasıl kullanılır

Claude Code'da isteğinizi doğal dille yazmanız yeterli; ilgili skill kendiliğinden devreye girer. İsterseniz skill'i adıyla da çağırabilirsiniz, örneğin:

```
/engineering-skills:code-reviewer
```

## Az farkla kalanlar

- saas-metrics-coach: SaaS metriklerini yorumlama
- cfo-advisor: kurucular için finans stratejisi
- month-end-close: ay sonu kapanış işleri
- a11y-audit: erişilebilirlik denetimi
- incident-commander: olay yönetimi
- git-worktree-manager: paralel git çalışma ağaçları
- changelog-generator: birleşen commitlerden sürüm notları
- competitive-intel: rakip istihbaratı
