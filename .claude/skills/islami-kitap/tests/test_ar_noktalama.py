# -*- coding: utf-8 -*-
"""Arapça satırda noktalamadan önceki boşluk bulunuyor mu; doğru yazılmış satıra ve Türkçe cümleye dokunulmuyor mu?"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from ik import denetim, kaynak  # noqa: E402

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


def _bosluk(klasor, ar, tr="Ömer dedi ki: Bırakmayız."):
    (klasor / "kitap.md").write_text(METIN % (ar, tr), encoding="utf-8")
    return [b for b in denetim.denetle(kaynak.oku(klasor / "kitap.md")) if "noktalamadan önce boşluk" in b]


@pytest.mark.parametrize("ar", ["وَقَالَ: {ayet:2:2@1-3} . وَقِيلَ", "قَالَ: «لَا نَدَعُ» .", "(قِيلَ لَهُ) : لِأَنَّ", "فِي النَّسِيئَةِ) ، ثُمَّ", "كَيْفَ ذَلِكَ ؟"])
def test_noktalamadan_onceki_bosluk_bildirilir(tmp_path, ar):
    assert _bosluk(tmp_path, ar) == ["satır 9: Arapça metinde noktalamadan önce boşluk (bitişik yazın)"]


def test_dogru_noktalama_ve_turkce_cumle_bildirilmez(tmp_path):
    ar = "قَالَ أَبُو بَكْرٍ - رَحِمَهُ اللَّهُ -: {ayet:2:2@1-3}. وَقَالَ: «لَا نَدَعُ»، ثُمَّ … كَيْفَ ذَلِكَ؟"
    assert _bosluk(tmp_path, ar) == []
    assert _bosluk(tmp_path, "وَقَالَ عُمَرُ.", 'Neşirde "قَالَ :" yazılıdır .') == []
