# -*- coding: utf-8 -*-
"""İzahta müellife nispet edilen terimin Arapçası metinde aranırken aynı kelimenin öteki biçimleri de sayılıyor mu?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from ik import kaynak, tahlil  # noqa: E402

METIN = """---
baslik: "Deneme"
yazar: "Örnek Yazar"
sozluk: [usul]
---

# Bölüm

::: paralel Bâtıl Ölçü | باب | Örnek, *Kitap*, I, 1
قَالَ: فَهَذَا اعْتِبَارٌ ظَاهِرُ الْبُطْلَانِ.
---
Dedi ki: Bu, bâtıllığı açık bir ölçüdür.
:::

::: izah Bâtıl Ölçü
### Ne yapıyor?
Müellif bu ölçünün bâtıl olduğunu söyler. Bunun haram olduğunu da söyler.
:::
"""


def _terimler(klasor, sozluk):
    (klasor / "kitap.md").write_text(METIN, encoding="utf-8")
    (klasor / "sozluk.yaml").write_text(sozluk, encoding="utf-8")
    return sorted(t for _, _, t, _, _ in tahlil.nispet_tara(kaynak.oku(klasor / "kitap.md")))


def test_oteki_bicim_yazilmamissa_sorulur(tmp_path):
    assert _terimler(tmp_path, "alan: kitap\nterimler: []\n") == ["bâtıl", "haram"]


def test_oteki_bicim_yazilinca_yalniz_o_terim_susar(tmp_path):
    assert _terimler(tmp_path, "alan: kitap\nterimler: []\nizah_bicimleri:\n  باطل: [بطلان]\n") == ["haram"]


def test_bicim_tercume_taramasina_katilmaz(tmp_path):
    (tmp_path / "sozluk.yaml").write_text("alan: kitap\nterimler: []\nizah_bicimleri:\n  حرام: [تحريم]\n", encoding="utf-8")
    terimler, _ = tahlil.sozluk_yukle(["fikih"], tmp_path)
    assert all("تحريم" not in t.ar for t in terimler)
