# -*- coding: utf-8 -*-
r"""Etiketi başlıktan ayıran | işareti: satır içi işaretin içindeki | ({lugat:kelime|anlam}, {{görünen|anahtar}}) ve \| ayırıcı sanılıyor mu,
işaretler çıktıya ham geçiyor mu, etikete yazılıp basılamayan işaret sessiz kalıyor mu? Kutu başlığı ve tablo hücresi de aynı işaretten bölünür.

Çalıştırma (depo kökünden): python3 -m pytest -q .claude/skills/islami-kitap/tests
"""
import re
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest
from docx import Document
from docx.oxml.ns import qn
from pypdf import PdfReader

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from ik import epub, kaynak, metin, pdf, word  # noqa: E402

KUNYE = """---
baslik: Başlık Sınaması
boyut: cep
acilis_sayfasi: hayır
besmele_sayfasi: hayır
bolum_sag_sayfa: hayır
---

"""
BASLIKLAR = [  # yazılışı, okunan (etiket, başlık), basılan başlık
    (r"# {lugat:Fetret|iki peygamber arası dönem} devri", ("", "{lugat:Fetret|iki peygamber arası dönem} devri"), "Fetret devri"),
    (r"# {{Niyetin|Niyet}} yeri", ("", "{{Niyetin|Niyet}} yeri"), "Niyetin yeri"),
    (r"# A \| B", ("", "A | B"), "A | B"),
    (r"# BİRİNCİ BÖLÜM | Niyetin Anlamı", ("BİRİNCİ BÖLÜM", "Niyetin Anlamı"), "Niyetin Anlamı"),
    (r"# İKİNCİ BÖLÜM | {{İhlâsın|İhlâs}} *özü* \| {lugat:alâmet|belirti} {sav}",
     ("İKİNCİ BÖLÜM", "{{İhlâsın|İhlâs}} *özü* | {lugat:alâmet|belirti} {sav}"), "İhlâsın özü | alâmet (s.a.v.)"),
    (r"# I \| II | {{ameli\|Amel}} kabul", ("I | II", "{{ameli|Amel}} kabul"), "ameli kabul"),
    (r"# Etiketsiz başlık", ("", "Etiketsiz başlık"), "Etiketsiz başlık"),
    (r"## {{Riyânın|Riyâ}} *zararı*", ("", "{{Riyânın|Riyâ}} *zararı*"), "Riyânın zararı"),
]
LUGAT = {"Fetret": "iki peygamber arası dönem", "alâmet": "belirti"}
DIZIN = ["Amel", "İhlâs", "Niyet", "Riyâ"]


def oku(klasor, govde):
    yol = klasor / "kitap.md"
    yol.write_text(KUNYE + govde + "\n", encoding="utf-8")
    return kaynak.oku(yol, cevrimdisi=True)


@pytest.fixture(scope="module")
def kitap(tmp_path_factory):
    klasor = tmp_path_factory.mktemp("baslik")
    k = oku(klasor, "\n\nMetin.\n\n".join(b for b, _, _ in BASLIKLAR) + "\n\nMetin.")
    assert k.hatalar == []
    return k, klasor


def test_baslik_etiketinden_ayrilir(kitap):
    assert [(b["etiket"], b["metin"]) for b in kitap[0].bloklar if b["tur"] == "baslik"] == [okunan for _, okunan, _ in BASLIKLAR]
    assert kitap[0].lugat == LUGAT


def etiketli(ayrac):
    return [okunan[0] + ayrac + basilan if okunan[0] else basilan for _, okunan, basilan in BASLIKLAR]


def test_pdf(kitap):
    k, klasor = kitap
    pdf.uret(k, klasor / "k.pdf", html_kaydet=False)

    def adlar(ogeler):
        return [a for o in ogeler for a in (adlar(o) if isinstance(o, list) else [o.title])]
    assert adlar(PdfReader(klasor / "k.pdf").outline)[2:] == [basilan for _, _, basilan in BASLIKLAR] + ["Lügatçe", "Dizin"]
    yazi = subprocess.run(["pdftotext", "-layout", str(klasor / "k.pdf"), "-"], capture_output=True, text=True, check=True).stdout
    assert not re.search(r"[{}\\]", yazi)
    icindekiler = next(s for s in yazi.split("\f") if "İçindekiler" in s)
    assert all(re.search(rf"^ *{re.escape(basilan)} *[. ]+\d+$", icindekiler, re.M) for _, _, basilan in BASLIKLAR)
    lugatce, dizin = yazi.split("\f")[-3:-1]
    assert "Fetret: iki peygamber arası dönem" in lugatce and "Alâmet: belirti" in lugatce
    assert sorted(re.findall(r"(\w+) +\d+(?:\n| {2,})", dizin)) == sorted(DIZIN)


def test_word(kitap):
    k, klasor = kitap
    word.uret(k, klasor / "k.docx")
    belge = Document(klasor / "k.docx")

    def yazi(e, tur="w:t"):
        return "".join(t.text for t in e.iter(qn(tur)))
    ust = [yazi(s.header._element) for s in belge.sections if not s.header.is_linked_to_previous]
    assert [u for u in ust if u] == [basilan for b, _, basilan in BASLIKLAR if b.startswith("# ")] + ["Lügatçe", "Dizin"]
    icindekiler = [yazi(p._p).split("\t")[0] for p in belge.paragraphs if p.style.name.startswith("toc ")]
    assert [i for i in icindekiler if i] == etiketli(": ") + ["Lügatçe", "Dizin"]
    girdiler = re.findall(r'XE "(.*?)"', yazi(belge.element.body, "w:instrText"))
    assert sorted(girdiler) == sorted(DIZIN)  # İçindekiler satırı dizine ikinci kez girmez


def test_epub_ve_txt(kitap):
    k, klasor = kitap
    epub.uret(k, klasor / "k.epub")
    with zipfile.ZipFile(klasor / "k.epub") as z:
        nav = z.read("OEBPS/nav.xhtml").decode("utf-8")
        assert not any(re.search(r"\{\{|\{lugat|\}\}|\\", re.sub(r"<[^>]+>", "", z.read(n).decode("utf-8"))) for n in z.namelist() if n.endswith("html"))
    assert re.findall(r'<a href="[^"]*">([^<]*)<', nav)[:len(BASLIKLAR)] == etiketli(": ")
    metin.uret(k, klasor / "k.txt")
    yazi = (klasor / "k.txt").read_text(encoding="utf-8")
    assert not re.search(r"[{}\\]", yazi) and all(b in yazi.split("\n") for b in etiketli(": "))


@pytest.mark.parametrize("etiket", ["Birinci Kısım[^1]", "*Birinci* Kısım", "Resûlullah {sav}", "{{Niyet|niyet}}", "{lugat:Fetret"])
def test_etikette_basilamayan_isaret_kesin_hatadir(tmp_path, etiket):
    k = oku(tmp_path, f"# Bölüm\n\nMetin.\n\n# {etiket} | Asıl başlık\n\nMetin.\n\n[^1]: Not.")
    satir = k.kaynak_dosya.read_text(encoding="utf-8").split("\n").index(f"# {etiket} | Asıl başlık") + 1
    assert len(k.hatalar) == 1 and k.hatalar[0].startswith(f"satır {satir}: bölüm etiketinde") and f"'{etiket}'" in k.hatalar[0]


def test_kutu_basligi_ve_tablo(tmp_path):
    k = oku(tmp_path, r"""
# Bölüm

::: kavram {lugat:Vahiy|Allah'ın peygamberine bildirmesi}
Metin.
:::

::: soz {{Hikmetin|Hikmet}} \| başı | Kaynak, *Eser*, 1
Söz.
:::

| {lugat:nas|âyet ve hadis metni} | {{ihlâsı\|İhlâs}} |
|---|---|
| a \| b | c |
""")
    assert k.hatalar == [] and k.lugat == {"Vahiy": "Allah'ın peygamberine bildirmesi", "nas": "âyet ve hadis metni"}
    kutular = [(b.get("baslik"), b.get("kaynak")) for b in k.bloklar if b["tur"] == "kutu"]
    assert kutular == [("{lugat:Vahiy|Allah'ın peygamberine bildirmesi}", ""), ("{{Hikmetin|Hikmet}} | başı", "Kaynak, *Eser*, 1")]
    tablo = next(b for b in k.bloklar if b["tur"] == "tablo")
    assert [tablo["baslik"], *tablo["satirlar"]] == [["{lugat:nas|âyet ve hadis metni}", "{{ihlâsı|İhlâs}}"], ["a | b", "c"]]
