---
name: teslim-kontrolu
description: Müşteriye ya da satışa gidecek her işin son kapısı. "Teslim et", "müşteriye gönder", "bitti mi", "satışa hazır mı", "son kontrol" dendiğinde ve bir işin çıktısı kullanıcıya teslim edilmeden önce mutlaka kullan. Yazılım, belge (PDF/Word) ve PCB üretim paketlerini otomatik denetler, TESLIM_KONTROL.md raporu üretir; kesin hata varsa teslimi durdurur.
---

# Teslim kontrolü

Bu işlerden para kazanılıyor. Kural tek: **kapıdan geçmeyen iş teslim edilmez.**
Betiğin ilkesi: **tanıyamadığım ya da sayamadığım şeyi geçirmem.** Tür belirsizse, test sayısı okunamıyorsa, zip açılamıyorsa, kanıt dosyası yoksa sonuç KALDI'dır; "çıkış kodu 0 döndü" tek başına geçti sayılmaz.

Betik: `python3 -I .claude/skills/teslim-kontrolu/scripts/teslim_kontrol.py` (depo kökünden; yalnızca Python standart kütüphanesi + PDF için poppler-utils).

## Çalıştırma

| Durum | Komut |
|---|---|
| İş klasörü (olağan yol) | `... --is isler/<iş>` |
| Türü elle vermek | `... --is isler/<iş> --tur belge --tur yazilim` |
| Kod başka yerde | `... --is isler/<iş> --tur yazilim --proje <kod klasörü>` (varsayılan `isler/<iş>/kod`) |
| İş klasörü olmadan tek denetim | `... --tur pcb --proje paket.zip` |
| Hızlı deneme (temiz ortam kurmadan) | `... --temiz-ortam-yok` (teslim kararı için kullanılmaz) |

**Ne denetlenir:** müşteriye giden şey, yani `ciktilar/` ve içindeki **her arşivin açılmış hali** (zip ve tar/tar.gz; iç içe arşivler 3 kata kadar; uzantının büyük/küçük harfi fark etmez). Açılamayan arşiv (7z, rar, bozuk zip) KALDI'dır: içeriği denetlenemeyen şey teslim edilmez. PCB paketi ve yazılım paketleri varsayılan olarak bu arşivlerden bulunur. **Her** yazılım paketi ayrı denetlenir ve testleri `kod/` üzerinde değil, **paketin temiz bir kopyasında** koşar: bağımlılıklar sıfırdan kurulur (`npm ci`; geçici Python sanal ortamına requirements dosyaları, `requirements-dev/test`, gerçek paket tanımı ve `[test]`/`[dev]` ekleri). `--proje` ile verilen dış paket de aynı taramalardan geçer.

**Tür** şu sırayla belirlenir: `--tur`; IS.md `etiketler` (eşanlamlılar tanınır: yazılım/kod/program/uygulama/bot/web/api → yazilim; belge/kitap/özet/rapor/metin/çeviri/sunum → belge; pcb/kicad/devre/elektronik/kart → pcb); içerik (Gerber içeren paket → pcb, package.json/pyproject/go.mod/test dosyası içeren arşiv ya da `kod/` klasörü → yazilim, PCB paketi dışındaki PDF/Office → belge). Hiçbiri yoksa KALDI. Türe özel denetim gerekmeyen iş için etikete `genel` yazın.

**Çıkış kodu:** `0` teslim edilebilir · `3` koşullu: otomatik kontroller geçti ama elle onay bekleyen satır var · `2` kesin hata var · `1` betik hatası (rapor "BETİK HATASI" yazar; teslim edilemez). Rapor `isler/<iş>/TESLIM_KONTROL.md`; her çalıştırmada eskisi önce silinir.

## Ne kontrol eder

- **Genel (her iş):** IS.md künyesi; "Teslim edilecekler" boş değil ve hepsi işaretli; işaretli maddede adı geçen dosyalar (`ozet.pdf`, `paket.zip`…) gerçekten `ciktilar/` ya da zip'lerin içinde; zip'ler sağlam, boyut sınırı içinde, sembolik bağsız; boş ya da "404" içerikli dosya; yer tutucu (belgede TODO/FIXME/TBD her yerde, kodda yalnız yorumda; lorem ipsum; `{{BÜYÜK_HARF}}` şablon alanı; Word "Error! Reference source not found"); sızan gizli anahtar (AWS, GitHub, GitLab, npm, sk-, Slack, Google, Stripe, Telegram, özel anahtar blokları); şüpheli parola atamaları (JSON, `.env` biçimi, URL içinde kimlik bilgisi); anahtar/sertifika dosyaları (.pem içeriği, .p12, .pfx, .jks, .keystore, .ppk, id_rsa); `.env`; pakette `.git`, `node_modules`, `__pycache__`, `.venv`; sembolik bağlar; Türkçe karakterli/boşluklu dosya adı; yanıtlanmamış "Açık sorular"; işaretsiz "Doğrulanacaklar"; yoksay işaretli satırların sayısı.
- **Belge:** her PDF açılıyor mu, sayfa sayısı, yazı tipleri gömülü mü (gömülü olmayan özel yazı tipi KALDI; yalnız standart 14 PDF yazı tipi UYARI); Office dosyalarının paket yapısı; Word'de **yorum/iç not ve kabul edilmemiş izlenen değişiklik** KALDI; **PDF ve Office metninin içinde** yer tutucu (`{{ … }}`, `[[ … ]]`, run'lara bölünmüş TODO dahil), Word alan hatası ve sızan gizli bilgi; metin çıkarılamıyorsa KALDI. PCB paketindeki şema/montaj PDF'leri PCB'ye aittir, belge olarak denetlenmez. Elle: sayfa görüntüleri, kaynakla karşılaştırma, künye ve alıntı/telif; Arapça varsa yön ve harf bitişmesi.
- **Yazılım:** README (kurulum + kullanım), lisans/devir, bağımlılık sürümleri sabit mi; **bütün alt projeler** (monorepo: her `package.json`, `go.mod`, `Cargo.toml`, Python kökü) ayrı ayrı test edilir. Geçen test **sayılır**: 0 ya da okunamazsa KALDI; çıkış kodu 0 olsa bile çıktıda kırık test varsa KALDI; `echo`, `exit 0`, `|| true`, `--passWithNoTests` gibi sahte ya da hatayı gizleyen test komutları KALDI; atlanan test UYARI; testsiz Go paketi UYARI; testi başka kökte geçen projede test betiği olmayan araç `package.json`'ı UYARI. Projenin `.venv`'i yalnız `--temiz-ortam-yok` ile kullanılır; teslim kararında her zaman temiz ortam kurulur. IS.md'de "Kabul kriterleri" ve en az kriter sayısı kadar satırlı "Kriter → test" tablosu. Elle: `/code-review`, `/security-review`, kriter-test eşlemesi.
- **PCB:** Gerber'ler tek klasörde; zorunlu katmanlar ve her birinden tek dosya; Gerber içeriği (`%FS`, `M02*`; Edge_Cuts'ta çizim); iç katmanlar (kicad_pcb'ye göre); Excellon (`M48`, `M30`); kartta NPTH delik varsa NPTH dosyası ya da MixedPlating; BOM, CPL, F_Paste; CPL ⊂ BOM; **BOM'daki SMD parçaların hepsi CPL'de** (kicad_pcb'den; yoksa fabrika dizmez); CPL'de yinelenen satır, katman, dönüş, konum; BOM'da birden çok satırda geçen parça KALDI; LCSC kodları (sütun yok / boş / `?` / biçim dışı → UYARI); boş 3D modeller; `dogrulama.json` (yoksa KALDI; DRC ihlali, bağlantısız ped, eski dolgu, ERC hatası → KALDI; `kicad_pcb_sha256` varsa kartla karşılaştırılır, yoksa UYARI); OKUBENI'de katman, kalınlık, bakır, yüzey kaplaması. Elle: JLC dizgi önizlemesi, BOM stok/fiyat tarihi.

## Sonuçları işleme kuralları

1. **KALDI** → düzelt, kapıyı yeniden çalıştır. Kural gevşetmek, testi atlamak/silmek, kontrolü kandırmak (dosya adını değiştirmek, sahte test eklemek) yasak.
2. **Yanlış alarm** olduğundan eminsen satırın sonuna `teslim-kontrol: yoksay` yorumunu ekle. Her yoksay **kullanıcıya sorularak** eklenir ve gerekçesi IS.md "Kararlar"a yazılır. Rapor yoksay satırlarını sayar ve UYARI olarak gösterir.
3. **UYARI** → ya düzelt ya da kabul gerekçesini IS.md "Kararlar"a yaz (örn. "LCSC kodu yok: THT parça, elle lehimlenecek").
4. **ELLE** (çıkış kodu 3) → kontrolü gerçekten yap. Sonra raporun sonundaki bloğu IS.md'ye `## Elle kontroller` başlığıyla ekle ve yaptığın maddeleri `[x]` yap; kapıyı yeniden çalıştır, satır GEÇTİ olur. Her satırın sonundaki `[iz:…]` teslim dosyalarının parmak izidir: çıktılarda tek bir dosya değişirse eski onaylar geçersiz olur ve kontroller yeniden yapılır. Birden çok PCB paketinde onay paket başınadır. Yapmadığın bir maddeyi işaretlemek yasak. Ne yaptığını "İlerleme günlüğü"ne yaz.
5. Kapı `0` ile geçince: IS.md künyesini güncelle, kullanıcıya özet ver (kaç kontrol geçti, kabul edilen uyarılar ve gerekçeleri, elle yapılan kontroller), çıktıları dosya olarak gönder.
6. `TESLIM_KONTROL.md` iç belgedir; müşteriye kullanıcı isterse verilir (yazılım işlerinde test raporu olarak işe yarar).

## Betiğin kendisi

Testleri: `python3 -m pytest -q .claude/skills/teslim-kontrolu/tests`. Betiğe yeni kontrol eklerken önce testini yaz: hem yakaladığını hem de temiz durumda yanlış alarm vermediğini göster. Sonra gerçek bir iş paketiyle dene.
