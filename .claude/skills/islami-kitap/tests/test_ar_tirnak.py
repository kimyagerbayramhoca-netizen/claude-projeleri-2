# -*- coding: utf-8 -*-
"""Baştan sona Arapça satırda düz tırnak bulunuyor mu; Türkçe cümledeki tırnağa ve « » işaretine dokunulmuyor mu?"""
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


def _tirnak(klasor, ar, tr="Ömer dedi ki: “Bırakmayız.”"):
    (klasor / "kitap.md").write_text(METIN % (ar, tr), encoding="utf-8")
    return [b for b in denetim.denetle(kaynak.oku(klasor / "kitap.md")) if "düz tırnak" in b]


@pytest.mark.parametrize("ar", ['وَقَالَ عُمَرُ: " لَا نَدَعُ ".', "وَقَالَ عُمَرُ: “لَا نَدَعُ”.", 'قَالَ "نَعَمْ" {ayet:2:2@1-3}'])
def test_arapca_satirdaki_duz_tirnak_bildirilir(tmp_path, ar):
    assert _tirnak(tmp_path, ar) == ["satır 9: Arapça metinde düz tırnak (« » yazın)"]


def test_dogru_tirnak_ve_turkce_cumle_bildirilmez(tmp_path):
    assert _tirnak(tmp_path, "وَقَالَ عُمَرُ: «لَا نَدَعُ».") == []
    assert _tirnak(tmp_path, "وَقَالَ عُمَرُ.", 'Neşirde "لَا نَدَعُ" (bırakmayız) yazılıdır.') == []
