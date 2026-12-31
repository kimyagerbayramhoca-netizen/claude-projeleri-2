# -*- coding: utf-8 -*-
"""İki noktayla biten giriş cümlesi iki dilli açılımın sonunda tek kalıyor mu; öteki açılımlar eskisi gibi mi bölünüyor?"""
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from ik import kaynak, paralel  # noqa: E402

METIN = """---
baslik: "Deneme"
yazar: "Örnek Yazar"
---

# Bölüm

::: paralel Başlık | باب | Örnek, *Kitap*, I, 1
%s
---
%s
:::
"""


def _acilimlar(klasor, tr, yukseklik):
    """Paragraf yükseklikleri verilen kutunun açılımlara bölünüşü (sayfa 100 mm)."""
    (klasor / "kitap.md").write_text(METIN % ("\n\n".join(["قَالَ."] * len(tr)), "\n\n".join(tr)), encoding="utf-8")
    k, d = kaynak.oku(klasor / "kitap.md"), SimpleNamespace(icerik_yuk=100)
    kutu = next(b for b in k.bloklar if b["tur"] == "paralel")
    assert paralel.bol(k, d, {paralel.anahtar(kutu): (500, 500, False, False)})
    parcalar = [b for b in k.bloklar if b["tur"] == "paralel"]
    olcum = {paralel.anahtar(b): (y, y, False, False) for b, y in zip(parcalar, yukseklik)}
    plan, notlar = paralel.planla(k, d, olcum, {})
    assert not notlar
    return next(iter(plan.values()))


def test_giris_cumlesi_cevabiyla_birlikte_gecer(tmp_path):
    assert _acilimlar(tmp_path, ["Soru.", "Buna cevap iki yöndendir:", "Biri.", "Öteki."], [60, 10, 50, 40]) == [[0], [1, 2], [3]]
    assert _acilimlar(tmp_path, ["Soru.", "Cevap şudur:[^a]", "Biri."], [60, 10, 50]) == [[0], [1, 2]]


def test_oteki_paragraflar_ve_sigmayan_giris_yerinde_kalir(tmp_path):
    assert _acilimlar(tmp_path, ["Soru.", "Buna iki cevap vardır.", "Biri.", "Öteki."], [60, 10, 50, 40]) == [[0, 1], [2, 3]]
    assert _acilimlar(tmp_path, ["Soru.", "Buna cevap iki yöndendir:", "Biri."], [60, 10, 90]) == [[0, 1], [2]]
    assert _acilimlar(tmp_path, ["Buna cevap iki yöndendir:", "Biri."], [50, 60]) == [[0], [1]]
