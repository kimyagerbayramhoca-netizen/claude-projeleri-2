# -*- coding: utf-8 -*-
r"""Tablo hücresinde \| ile yazılan işaretler, Lügatçe'nin madde başları, Word'de tablonun sayfa sonunda bölünüşü.

Çalıştırma (depo kökünden): python3 -m pytest -q .claude/skills/islami-kitap/tests
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from docx import Document
from docx.oxml.ns import qn

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from ik import kaynak, metin, word  # noqa: E402

KUNYE = """---
baslik: Tablo Sınaması
boyut: cep
acilis_sayfasi: hayır
besmele_sayfasi: hayır
icindekiler: hayır
bolum_sag_sayfa: hayır
---

# Bölüm

"""


def oku(klasor, govde):
    yol = klasor / "kitap.md"
    yol.write_text(KUNYE + govde + "\n", encoding="utf-8")
    k = kaynak.oku(yol, cevrimdisi=True)
    assert not k.hatalar
    return k


def test_hucredeki_isaretlerin_ters_bolusu_basilmaz(tmp_path):
    k = oku(tmp_path, r"""
| {{ihlâsı\|İhlâs}} | Açıklama |
|---|---|
| {lugat:nas\|âyet ve hadis metni} | a \| b |
""")
    tablo = next(b for b in k.bloklar if b["tur"] == "tablo")
    assert [tablo["baslik"], *tablo["satirlar"]] == [["{{ihlâsı|İhlâs}}", "Açıklama"], ["{lugat:nas|âyet ve hadis metni}", "a | b"]]
    assert k.lugat == {"nas": "âyet ve hadis metni"}
    metin.uret(k, tmp_path / "k.txt")
    yazi = (tmp_path / "k.txt").read_text(encoding="utf-8")
    assert "\\" not in yazi and "ihlâsı" in yazi and "a | b" in yazi and "Nas: âyet ve hadis metni" in yazi


@pytest.mark.parametrize("metinde, basta", [
    ("kesbî", "Kesbî"), ("va'd", "Va'd"), ("şer'î", "Şer'î"), ("i'tikad", "İ'tikad"), ("ehl-i sünnet", "Ehl-i sünnet"), ("sû-i zan", "Sû-i zan"),
    ("el-Fusûl", "el-Fusûl"), ("er-Risâle", "er-Risâle"), ("eş-Şifâ", "eş-Şifâ")])
def test_lugatce_madde_basi_buyuk_harfle_baslar(tmp_path, metinde, basta):
    k = oku(tmp_path, f"Metinde {{lugat:{metinde}|anlamı}} geçer.")
    assert [madde for _, ogeler in kaynak.lugat_listesi(k) for madde, _ in ogeler] == [basta]


def tablo_yaz(no, satir):
    """Satırları iki üç satıra taşan tablo. Başlığında T1H, 2. satırının başında T1S2A, sonunda T1S2Z durur."""
    uzun = "hücrenin metni birkaç satıra taşsın diye uzunca yazıldı ve sürüp gider"
    return "\n".join([f"| T{no}H | Not |", "|---|---|", *(f"| T{no}S{j}A {uzun} T{no}S{j}Z | kısa |" for j in range(1, satir + 1))])


@pytest.mark.parametrize("satir, bagli", [(1, [0]), (3, [0, 1, 2]), (5, [0, 1, 2, 3, 4]), (6, [0, 1, 5]), (9, [0, 1, 8])])
def test_word_tablosunun_satir_ayarlari(tmp_path, satir, bagli):
    word.uret(oku(tmp_path, tablo_yaz(1, satir)), tmp_path / "k.docx", None)
    satirlar = next(t for t in Document(tmp_path / "k.docx").tables if t.cell(0, 0).text == "T1H").rows
    assert all(s._tr.trPr.find(qn("w:cantSplit")) is not None for s in satirlar)
    assert [i for i, s in enumerate(satirlar) if s._tr.trPr.find(qn("w:tblHeader")) is not None] == [0]
    assert [i for i, s in enumerate(satirlar) if all(h.paragraphs[0].paragraph_format.keep_with_next for h in s.cells)] == bagli


@pytest.mark.skipif(not shutil.which("soffice"), reason="LibreOffice yok")
def test_word_tablosu_sayfa_sonunda(tmp_path):
    """Tabloların önündeki satır sayısı değişir, böylece tablo sayfa sonuna değişik yerlerinden rastlar."""
    boylar = [4, 9, 5, 7, 4, 9, 5, 6]
    govde = "\n\n".join("Dolgu satırı.\n\n" * (2 * i) + tablo_yaz(i, n) for i, n in enumerate(boylar))
    word.uret(oku(tmp_path, govde), tmp_path / "k.docx", None)
    subprocess.run(["soffice", f"-env:UserInstallation=file://{tmp_path}/profil", "--headless", "--convert-to", "pdf",
                    "--outdir", str(tmp_path), str(tmp_path / "k.docx")], capture_output=True, timeout=120, check=True)
    sayfalar = subprocess.run(["pdftotext", str(tmp_path / "k.pdf"), "-"], capture_output=True, text=True, check=True).stdout.split("\f")
    bolunen = 0
    for i, n in enumerate(boylar):
        parcalar = [(re.findall(rf"T{i}S(\d+)A", s), re.findall(rf"T{i}S(\d+)Z", s), f"T{i}H" in s) for s in sayfalar if re.search(rf"T{i}S\d", s)]
        assert all(bas == son for bas, son, _ in parcalar), "satır ortasından bölündü"
        assert all(baslik for _, _, baslik in parcalar), "başlık yinelenmedi"
        assert len(parcalar) == 1 or n > 5 and all(len(bas) > 1 for bas, _, _ in parcalar)
        bolunen += len(parcalar) > 1
    assert bolunen  # hiçbir tablo sayfa sonuna rastlamasaydı sınama boşa geçerdi
