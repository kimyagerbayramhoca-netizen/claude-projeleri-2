# -*- coding: utf-8 -*-
"""kitap.py dene: temiz kitapta susuyor, bozulmuş çıktıyı yakalıyor mu?

Çalıştırma (depo kökünden): python3 -m pytest -q .claude/skills/islami-kitap/tests
Küçük bir kitap bir kez üretilir; her sınama onun kopyasında tek bir şeyi bozar.
"""
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

KITAP = Path(__file__).resolve().parent.parent / "scripts" / "kitap.py"
UZUN = "Okumak, anlamak ve anladığını yaşamak birbirinden ayrılmaz; bu bölüm üçünü sırayla ele alır. " * 14
METIN = f"""---
baslik: "Deneme Kitabı"
yazar: "Örnek Yazar"
boyut: roman
cilt: amerikan
tasma: 3
acilis_sayfasi: hayır
besmele_sayfasi: hayır
icindekiler: evet
barkod_yeri: hayır
---

# Birinci Bölüm

{UZUN}

{UZUN}[^a]

## Alt Başlık

| Kavram | Anlamı | Yeri |
|---|---|---|
| Haber | bildirilen söz | baş |
| Rivayet | aktarılan söz | orta |

# İkinci Bölüm

{UZUN}

::: paralel Kısa Metin | نص قصير | Deneme, s. 1
هذا نص قصير للتجربة.
---
Bu, deneme için kısa bir metindir.[^b]
:::

# Üçüncü Bölüm

{UZUN}

[^a]: Birinci dipnot.
[^b]: {UZUN}
"""


def calistir(*a):
    p = subprocess.run([sys.executable, "-I", str(KITAP), *map(str, a)], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


@pytest.fixture(scope="module")
def asil(tmp_path_factory):
    k = tmp_path_factory.mktemp("asil") / "kitap"
    k.mkdir()
    (k / "kitap.md").write_text(METIN, encoding="utf-8")
    kod, cikti = calistir("yap", k / "kitap.md", "--cevrimdisi", "--kapak")
    assert kod == 0, cikti
    return k


@pytest.fixture
def kitap(asil, tmp_path):
    """Word'süz kopya: LibreOffice yavaş olduğu için Word yalnız kendi sınamalarında denenir."""
    shutil.copytree(asil, tmp_path / "k")
    (tmp_path / "k" / "cikti" / "Deneme_Kitabi.docx").unlink()
    return tmp_path / "k"


def degistir(kitap, eski, yeni):
    f = kitap / "kitap.md"
    t = f.read_text(encoding="utf-8")
    assert eski in t
    f.write_text(t.replace(eski, yeni, 1), encoding="utf-8")


def bakilacak(cikti):
    m = re.search(r"gözle bakılacak: PDF s\. ([\d, –]+)", cikti)
    out = set()
    for p in re.findall(r"(\d+)(?:–(\d+))?", m.group(1)) if m else []:
        out |= set(range(int(p[0]), int(p[1] or p[0]) + 1))
    return out


def test_temiz_kitap(asil):
    kod, c = calistir("dene", asil / "kitap.md")
    assert kod == 0 and "✗" not in c, c
    assert [s for s in c.splitlines() if s.startswith("  •")] == [s for s in c.splitlines() if "gözle bakılacak" in s], c
    for tur in ("PDF:", "Kapak:", "Word:", "EPUB:", "TXT:"):
        assert tur in c
    resimler = re.findall(r"^  (/.+\.png)$", c, re.M)
    assert resimler and all(Path(r).stat().st_size > 5000 for r in resimler)


def test_eski_cikti(kitap):
    degistir(kitap, "Birinci dipnot.", "Birinci dipnot değişti.")
    kod, c = calistir("dene", kitap / "kitap.md")
    assert kod == 1 and c.count("ESKİ") == 4, c  # PDF, kapak, EPUB, TXT


def test_kapak_baska_sayfa_sayisina_gore(kitap):
    calistir("kapak", kitap / "kitap.md", "--sayfa", "300", "--cevrimdisi")
    kod, c = calistir("dene", kitap / "kitap.md")
    assert kod == 1 and "kapak bu kitaba göre değil" in c, c


def test_baskiya_gecen_isaret(kitap):
    degistir(kitap, "Birinci dipnot.", r"Resûlullah \{sav\} buyurdu.")
    calistir("yap", kitap / "kitap.md", "--cevrimdisi", "--bicim", "txt,epub")
    kod, c = calistir("dene", kitap / "kitap.md")
    assert kod == 1 and c.count("işaret baskıya geçmiş: {sav}") == 2, c


def test_yanlis_yazilmis_isaret(kitap):
    """Tanınmayan işaret hata vermeden basılır; yakalayan tek yer bitmiş çıktıdır."""
    degistir(kitap, "Birinci dipnot.", "Resûlullah {sav } buyurdu.")
    degistir(kitap, "## Alt Başlık", "##Alt Başlık")
    calistir("yap", kitap / "kitap.md", "--cevrimdisi", "--bicim", "pdf", "--kapak", "--zorla")
    kod, c = calistir("dene", kitap / "kitap.md")
    assert kod == 1 and "{sav }" in c and "##Alt" in c, c


def test_bos_kunye_alani(kitap):
    """Yıl boşken hazır telif satırı "© Örnek Yazar, ." çıkıyordu; boş ISBN kutusu da kapağa basılıyor."""
    metin = subprocess.run(["pdftotext", str(kitap / "cikti" / "Deneme_Kitabi.pdf"), "-"], capture_output=True, text=True).stdout
    assert "© Örnek Yazar. Bu kitabın" in " ".join(metin.split())
    degistir(kitap, "barkod_yeri: hayır", 'telif: "© Örnek Yazar, ."')
    calistir("yap", kitap / "kitap.md", "--cevrimdisi", "--bicim", "pdf", "--kapak")
    kod, c = calistir("dene", kitap / "kitap.md")
    assert kod == 1 and "noktalaması basılmış: " in c and "© Örnek Yazar, ." in c and "'ISBN barkodu' kutusu" in c, c


def test_yetim_noktalama_kurali():
    sys.path.insert(0, str(KITAP.parent))
    from ik.dene import YETIM
    for kusurlu in ("© Örnek Yazar, .", "İstanbul, , 2026", "Çeviren: .", "Tashih ()", "“”"):
        assert YETIM.search(kusurlu), kusurlu
    for temiz in ("a, b, ...", "a, b, …", "koydu ve:            . Bu", "( ) Doğru ( ) Yanlış", "vd.; s. 5", "1,5 mm", "5,6"):
        assert not YETIM.search(temiz), temiz


def test_birkac_satirda_kalan_sayfa():
    sys.path.insert(0, str(KITAP.parent))
    from ik.dene import az_satirli

    def sayfa(satir, yazi="metin satırı"):
        return "\n".join(["Üst Başlık", *[yazi] * satir, "7"])
    dolu, ustte, asagida = sayfa(34), (18, 12, 15, 15), (18, 40, 15, 15)  # sol, üst, sağ, alt boşluk (mm)
    assert az_satirli([ustte] * 2, [dolu, sayfa(3)], 20) == [2]
    assert az_satirli([ustte] * 2, [dolu, sayfa(5)], 20) == [2]
    assert az_satirli([ustte] * 2, [dolu, sayfa(6)], 20) == []               # altı satır yeter
    assert az_satirli([ustte, asagida], [dolu, sayfa(3)], 20) == []          # üst başlık yok: bölüm başı
    assert az_satirli([ustte] * 2, [sayfa(9), sayfa(3)], 20) == []           # önceki sayfa dolu değil: taşma yok
    assert az_satirli([ustte] * 3, [dolu, sayfa(34, "نص عربي"), sayfa(3)], 20) == []  # iki dilli açılımın kısa yüzü


def test_kelime_arasi_acilan_satir(kitap):
    """Satır sonunda ayrılmayan uzun parça topluca alta geçince üstteki satırın kelime arası açılır."""
    sys.path.insert(0, str(KITAP.parent))
    from ik.dene import seyrek_satirlar

    def satir(y, aralar, metin):
        x, out = 40, []
        for s, ara in zip(metin.split(), [*aralar, 0]):
            out.append(f'<word xMin="{x}" yMin="{y}" xMax="{x + 5 * len(s)}" yMax="{y + 15}">{s}</word>')
            x += 5 * len(s) + ara
        return "\n".join(out)
    acik = "Kitab’ı bırakmayacağını söylemiştir [Nesâî,"
    sayfa = '<page width="9" height="9">'
    bbox = (sayfa + satir(100, [3] * 3, acik) + "</page>"
            + sayfa + satir(100, [10] * 3, acik) + satir(115, [3] * 3, acik) + satir(130, [10] * 3, "هذا نص قصير للتجربة")
            + satir(145, [10, 10], "üç kelimelik satır") + satir(160, [60, 25, 90], "Rivayet Bedir Uhud Hendek") + "</page>")
    assert seyrek_satirlar(bbox) == [(2, acik)]

    degistir(kitap, "# Üçüncü Bölüm\n", "# Üçüncü Bölüm\n\nBu satırda yalnız beş kelime " + "\u00a0".join(["uzun"] * 9) + " vardır.\n")
    calistir("yap", kitap / "kitap.md", "--cevrimdisi", "--bicim", "pdf", "--kapak")
    _, c = calistir("dene", kitap / "kitap.md")
    assert "• kelime arası fazla açılan satır: PDF s. " in c and "“Bu satırda yalnız beş kelime …”" in c, c


def test_yarim_kalmis_pdf(kitap):
    f = kitap / "cikti" / "Deneme_Kitabi.pdf"
    f.write_bytes(f.read_bytes()[:3000])
    kod, c = calistir("dene", kitap / "kitap.md")
    assert kod == 1 and "açılmıyor" in c, c


def test_kenara_tasan_yazi(kitap):
    degistir(kitap, "# Üçüncü Bölüm\n", "# Üçüncü Bölüm\n\n" + "1234567890" * 9 + "\n")  # hecelenemez
    calistir("yap", kitap / "kitap.md", "--cevrimdisi", "--bicim", "pdf", "--kapak")
    kod, c = calistir("dene", kitap / "kitap.md")
    assert kod == 1 and "yazı kenar boşluğuna taşıyor" in c, c


def test_boy_kunyeye_uymuyor(kitap):
    degistir(kitap, "boyut: roman", "boyut: orta")
    kod, c = calistir("dene", kitap / "kitap.md")
    assert kod == 1 and "sayfa ölçüsü künyedeki boya uymuyor" in c, c


def test_epub_kirik_baglanti(kitap):
    f = kitap / "cikti" / "Deneme_Kitabi.epub"
    y = f.with_suffix(".yeni")
    with zipfile.ZipFile(f) as a, zipfile.ZipFile(y, "w") as b:
        for i in a.infolist():
            v = a.read(i)
            if i.filename.endswith("nav.xhtml"):
                v = re.sub(rb'href="([^"#]+)\.xhtml', rb'href="\1-yok.xhtml', v, count=1)
            b.writestr(i, v)
    y.replace(f)
    kod, c = calistir("dene", kitap / "kitap.md")
    assert kod == 1 and "kırık bağlantı" in c, c


def test_dusen_baslik(kitap):
    f = kitap / "cikti" / "Deneme_Kitabi.txt"
    t = f.read_text(encoding="utf-8")
    f.write_text(re.sub("İkinci Bölüm|İKİNCİ BÖLÜM", "", t), encoding="utf-8")
    kod, c = calistir("dene", kitap / "kitap.md")
    assert kod == 1 and "başlık çıktıda yok" in c and "İkinci Bölüm" in c, c


def test_bozuk_word(asil, tmp_path):
    shutil.copytree(asil, tmp_path / "k")
    f = tmp_path / "k" / "cikti" / "Deneme_Kitabi.docx"
    f.write_bytes(f.read_bytes()[:5000])
    kod, c = calistir("dene", tmp_path / "k" / "kitap.md")
    assert kod == 1 and "Word" in c and "açılmıyor" in c, c


def test_yalniz_degisen_sayfa_gosterilir(kitap):
    calistir("dene", kitap / "kitap.md")
    _, c = calistir("dene", kitap / "kitap.md")
    assert "son bakıştan beri değişen sayfa yok" in c, c
    # ikinci bölümün başına iki sayfalık metin: sonraki sayfalar kayar ama içerikleri aynı kalır
    degistir(kitap, "# İkinci Bölüm\n", "# Araya Giren Bölüm\n\n" + (UZUN + "\n\n") * 3 + "# İkinci Bölüm\n")
    calistir("yap", kitap / "kitap.md", "--cevrimdisi", "--bicim", "pdf", "--kapak")
    _, c = calistir("dene", kitap / "kitap.md")
    n = int(re.search(r"açıldı: (\d+) sayfa", c).group(1))
    assert bakilacak(c) and n - 2 not in bakilacak(c) and len(bakilacak(c)) < n / 2, c


def test_yakindan_bakis(kitap):
    kod, c = calistir("dene", kitap / "kitap.md", "--sayfa", "7-8")
    assert kod == 0 and c.count("dene-yakin-") == 2 and "Kapak" not in c, c


def test_web_sayfasi(kitap):
    kod, c = calistir("web", kitap / "kitap.md", "--cevrimdisi", "--tilavetsiz")
    assert kod == 0 and "Getirmeden önce" in c, c
    kod, c = calistir("dene", kitap / "kitap.md")
    if "tarayıcıda açılamadı" in c:
        pytest.skip("Playwright yok")
    assert kod == 0 and "telefon ekranında açıldı; arama ve dipnot denendi" in c, c
    f = kitap / "cikti" / "web" / "index.html"
    t = f.read_text(encoding="utf-8")
    f.write_text(t.replace("</article>", '<p style="width:900px">geniş</p><a href="#yok">x</a></article>', 1), encoding="utf-8")
    kod, c = calistir("dene", kitap / "kitap.md")
    assert kod == 1 and "yana kayıyor" in c and "1 kırık bağlantı: yok" in c, c
