# -*- coding: utf-8 -*-
"""Word dosyasının ayarları: yeni bölüm öncekinin dikey hizasını ve sayfa numarasının başlangıcını devralıyor mu, ayarlar Word'ün
beklediği (ISO 29500 şemasındaki) sırada mı ve tek mi?

Çalıştırma (depo kökünden): python3 -m pytest -q .claude/skills/islami-kitap/tests
"""
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest
from docx import Document
from docx.oxml import parse_xml
from docx.oxml.ns import qn
from pypdf import PdfReader

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from ik import kaynak, pdf, word  # noqa: E402

KITAP = """---
baslik: Ayar Sınaması
yazar: Yazar
yayinevi: Yayınevi
ithaf: İthaf.
boyut: cep
---

== ÖN KISIM ==

# Önsöz

Metin.[^1]

# Takdim

Metin.

== ANA METİN ==

# Birinci

Metin {{niyet|Niyet}}, {lugat:riyâ|gösteriş}.[^2]

::: hadis Kaynak, 1
Hadis.
:::

::: kavram Terim
Kavram.
:::

::: not
Not.
:::

::: uyari
Uyarı.
:::

::: paralel Başlık | عنوان | Kaynak
النص العربي
---
Türkçe metin.
:::

| a | b |
|---|---|
| c | d |

# İkinci

Metin.[^3]

[^1]: Bir.
[^2]: İki.
[^3]: Üç.
"""
ACILIS = """### Dua {-}

::: dua | Kaynak, 1
Anlamı: Dua.
:::
"""
BOLUMLER = [  # dikey hiza, sayfa numarasının biçimi ve başlangıcı, dipnot numarası
    ("center", "lowerRoman", "1", None),        # açılış sayfası
    ("both", "lowerRoman", None, None),         # iç kapak
    ("bottom", "lowerRoman", None, None),       # künye
    (None, "lowerRoman", None, None),           # ithaf
    (None, "lowerRoman", None, None),           # İçindekiler
    (None, "lowerRoman", None, "eachSect"),     # Önsöz
    (None, "lowerRoman", None, "eachSect"),     # Takdim
    (None, "decimal", "1", "eachSect"),         # Birinci
    *[(None, "decimal", None, "eachSect")] * 4  # İkinci, Lügatçe, Dizin, Dizin'in iki sütunu
]
SEMA = {  # wml.xsd'deki sıra; her öge en çok bir kez geçer
    "sectPr": "footnotePr endnotePr type pgSz pgMar paperSrc pgBorders lnNumType pgNumType cols formProt vAlign noEndnote titlePg textDirection "
              "bidi rtlGutter docGrid",
    "tblPr": "tblStyle tblpPr tblOverlap bidiVisual tblStyleRowBandSize tblStyleColBandSize tblW jc tblCellSpacing tblInd tblBorders shd tblLayout "
             "tblCellMar tblLook",
    "tblBorders": "top left bottom right insideH insideV",
    "font": "altName panose1 charset family notTrueType pitch sig embedRegular embedBold embedItalic embedBoldItalic",
    "settings": "zoom embedTrueTypeFonts mirrorMargins proofState defaultTabStop autoHyphenation consecutiveHyphenLimit evenAndOddHeaders "
                "characterSpacingControl savePreviewPicture updateFields footnotePr compat rsids mathPr themeFontLang clrSchemeMapping "
                "doNotAutoCompressPictures shapeDefaults decimalSymbol listSeparator",
}


@pytest.fixture(scope="module")
def kitap(tmp_path_factory):
    klasor = tmp_path_factory.mktemp("word")
    (klasor / "acilis.md").write_text(ACILIS, encoding="utf-8")
    (klasor / "kitap.md").write_text(KITAP, encoding="utf-8")
    k = kaynak.oku(klasor / "kitap.md", cevrimdisi=True)
    assert k.hatalar == []
    word.uret(k, klasor / "k.docx", pdf.uret(k, klasor / "k.pdf"))
    return klasor, Document(klasor / "k.docx")


def test_yeni_bolum_oncekinin_ayarini_devralmaz(kitap):
    def deger(sp, ad, ozellik="w:val"):
        e = sp.find(".//" + qn(ad))
        return None if e is None else e.get(qn(ozellik))
    assert [(deger(s._sectPr, "w:vAlign"), deger(s._sectPr, "w:pgNumType", "w:fmt"), deger(s._sectPr, "w:pgNumType", "w:start"),
             deger(s._sectPr, "w:numRestart")) for s in kitap[1].sections] == BOLUMLER


@pytest.mark.parametrize("parca, oge, en_az", [("document", "sectPr", 12), ("document", "tblPr", 7), ("document", "tblBorders", 7),
                                               ("fontTable", "font", 4), ("settings", "settings", 1)])
def test_ayarlar_semadaki_sirada_ve_tek(kitap, parca, oge, en_az):
    with zipfile.ZipFile(kitap[0] / "k.docx") as z:
        kok = parse_xml(z.read(f"word/{parca}.xml"))
    ogeler, sira = list(kok.iter(qn(f"w:{oge}"))), SEMA[oge].split()
    assert len(ogeler) >= en_az
    for e in ogeler:
        adlar = [c.tag.split("}")[1] for c in e]
        adlar = [a for a in adlar if a not in ("headerReference", "footerReference") and (oge != "settings" or a in sira)]
        assert adlar == sorted(set(adlar), key=sira.index)
    if oge == "settings":
        assert kok.find(qn("w:zoom")).get(qn("w:percent"))  # şemada zorunlu, python-docx'in boş belgesinde yok


@pytest.mark.skipif(not shutil.which("soffice"), reason="LibreOffice yok")
def test_on_kisim_sayfa_numaralari_icindekilerle_ayni(kitap):
    klasor, belge = kitap
    subprocess.run(["soffice", f"-env:UserInstallation=file://{klasor}/profil", "--headless", "--convert-to", "pdf", "--outdir", str(klasor / "lo"),
                    str(klasor / "k.docx")], check=True, capture_output=True, timeout=240)
    sayfalar = [p.extract_text().split() for p in PdfReader(klasor / "lo/k.pdf").pages]
    icindekiler = [p.text.split("\t") for p in belge.paragraphs if p.style.name == "toc 1" and "\t" in p.text][:3]
    assert icindekiler == [["Önsöz", "ix"], ["Takdim", "xi"], ["Birinci", "1"]]
    assert [[s[0], s[-1]] for s in sayfalar if s and s[0] in ("Önsöz", "Takdim", "Birinci")] == icindekiler
