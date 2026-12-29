# -*- coding: utf-8 -*-
"""İçindekiler'e konu başlıkları (`icindekiler_konular`) doğru sayfayla giriyor mu; şömiz basılıyor, kusuru yakalanıyor mu?"""
import re
import subprocess
import sys
import zipfile
from pathlib import Path

KITAP = Path(__file__).resolve().parent.parent / "scripts" / "kitap.py"
UZUN = "Okumak, anlamak ve anladığını yaşamak birbirinden ayrılmaz; bu bölüm üçünü sırayla ele alır. " * 9
KUTU = """::: paralel {tr} | نص {ar} | Deneme, s. 1
هذا نص قصير للتجربة.
---
{govde}
:::
"""
METIN = """---
baslik: "Deneme Kitabı"
yazar: "Örnek Yazar"
boyut: roman
cilt: {cilt}
acilis_sayfasi: hayır
besmele_sayfasi: hayır
barkod_yeri: hayır
paralel_sira: ar-tr
{ek}
---

# Birinci Bölüm

""" + KUTU.format(tr="Birinci Bölüm", ar="أول", govde="Bölümün adını tekrar eden konu.") + """
::: izah Kısa izah
### Ne yapıyor?
""" + UZUN + "\n:::\n\n" + KUTU.format(tr="Haberin Kısımları[^a]", ar="ثان", govde="İkinci konunun metni.") + """
# İkinci Bölüm

""" + UZUN + "\n\n" + KUTU.format(tr="Uzun Konu", ar="ثالث", govde=UZUN + "\n\n" + UZUN) + "\n[^a]: Başlığın dipnotu.\n"


def kur(klasor, ek="", cilt="amerikan"):
    (klasor / "kitap.md").write_text(METIN.replace("{ek}", ek).replace("{cilt}", cilt), encoding="utf-8")
    return klasor / "kitap.md"


def calistir(*a):
    p = subprocess.run([sys.executable, "-I", str(KITAP), *map(str, a)], capture_output=True, text=True)
    assert p.returncode == 0, p.stdout + p.stderr
    return p.stdout + p.stderr


def sayfalar(pdf):
    t = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    return [" ".join(s.split()) for s in t.split("\f")]


def test_konu_basliklari_dogru_sayfayla(tmp_path):
    f = kur(tmp_path, "icindekiler_konular: evet")
    calistir("yap", f, "--cevrimdisi", "--bicim", "pdf,epub,docx")
    s = sayfalar(tmp_path / "cikti" / "Deneme_Kitabi.pdf")
    ic = next(x for x in s if x.startswith("İçindekiler"))
    ana = next(i for i, x in enumerate(s) if "tekrar eden konu" in x and not x.startswith("İçindekiler")) - 2  # bölüm başı, Arapça, Türkçe
    for konu, metin in (("Haberin Kısımları", "İkinci konunun metni."), ("Uzun Konu", None)):
        no = int(re.search(re.escape(konu) + r"[ .]*(\d+)", ic).group(1))
        sayfa = s[ana + no - 1]
        assert konu in sayfa and (metin is None or metin in sayfa), (konu, no, sayfa[:80])
    assert ic.count("Birinci Bölüm") == 1                      # bölümünün adını tekrar eden konu ikinci kez yazılmaz
    assert "Başlığın dipnotu" not in ic
    with zipfile.ZipFile(tmp_path / "cikti" / "Deneme_Kitabi.epub") as z:
        nav = z.read(next(n for n in z.namelist() if n.endswith("nav.xhtml"))).decode()
        for konu in ("Haberin Kısımları", "Uzun Konu"):
            dosya, kimlik = re.search(r'href="([^"#]+)#([^"]+)">' + konu, nav).groups()
            assert f'id="{kimlik}"' in z.read(next(n for n in z.namelist() if n.endswith(dosya))).decode()
    with zipfile.ZipFile(tmp_path / "cikti" / "Deneme_Kitabi.docx") as z:
        satirlar = [re.sub(r"<[^>]+>", "", p) for p in re.findall(r"<w:p>.*?</w:p>", z.read("word/document.xml").decode(), re.S)
                    if 'w:val="TOC2"' in p]
    assert satirlar == [k + "\t" + re.search(k + r"[ .]*(\d+)", ic).group(1) for k in ("Haberin Kısımları", "Uzun Konu")]


def test_ayar_yoksa_yalniz_bolumler(tmp_path):
    f = kur(tmp_path)
    calistir("yap", f, "--cevrimdisi", "--bicim", "pdf")
    ic = next(x for x in sayfalar(tmp_path / "cikti" / "Deneme_Kitabi.pdf") if x.startswith("İçindekiler"))
    assert "Birinci Bölüm" in ic and "İkinci Bölüm" in ic and "Uzun Konu" not in ic


def test_somiz(tmp_path):
    ek = ('somiz: evet\nsomiz_on_kulak: "Kitabı tanıtan yazı"\nsomiz_arka_kulak: "**Yazarın** *Kitâb*\'ı tanıtan yazı"\n'
          'sirt_yonu: asagidan')
    f = kur(tmp_path, ek, "sert")
    c = calistir("kapak", f, "--sayfa", "320", "--cevrimdisi")
    assert "bilinmeyen anahtar" not in c, c
    pdf = tmp_path / "cikti" / "Deneme_Kitabi_kapak.pdf"
    s = sayfalar(pdf)
    assert "Kitabı tanıtan yazı" not in s[0] and "Kitabı tanıtan yazı" in s[1] and "Yazarın Kitâb’ı tanıtan yazı" in s[1], s

    sys.path.insert(0, str(KITAP.parent))
    from ik import kaynak
    from ik.dene import kapak_sina

    class Rapor(list):
        resimler = []
        iyi = bak = lambda self, m: None
        kotu = list.append

    def kusurlar():
        r = Rapor()
        kapak_sina(pdf, kaynak.oku(f, cevrimdisi=True), r, 320)
        return " ".join(r)

    assert kusurlar() == ""
    kur(tmp_path, ek.replace("Kitabı tanıtan yazı", "Kulağa sığmayan yazı. " * 160), "sert")
    calistir("kapak", f, "--sayfa", "320", "--cevrimdisi")
    assert "dışarı taşıyor" in kusurlar()
    kur(tmp_path, cilt="sert")
    calistir("kapak", f, "--sayfa", "320", "--cevrimdisi")
    kur(tmp_path, ek, "sert")
    assert "künyede şömiz var, kapak dosyasında yok" in kusurlar()
