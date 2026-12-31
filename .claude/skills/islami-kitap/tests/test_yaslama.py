# -*- coding: utf-8 -*-
"""İki yana yaslanan Arapça satır, çizildiğinde kutusunun genişliğinde mi kalıyor (sağ kenardan taşmıyor mu)?"""
import re
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SKILL / "scripts"))

# Amiri "ه/ة + boşluk + ك" dizisinde iki kelimeyi birbirine yaklaştırır; yaslarken bu yakınlık düşünce satır uzar.
AR = ("بَلْ الْمُسْتَفِيضُ: أَنَّهُ كَانَ يُشْهِدُ فِيهَا جَمَاعَةً أَكْثَرَ مِنْ اثْنَيْنِ، وَقَدْ شَهِدَهَا جَمَاعَةٌ كَثِيرَةٌ، "
      "فَإِذَا كَانَتْ الْحُجَّةُ كَانَتْ تَقُومُ عَلَيْهِمْ بِهِ كَيْفَ شَاءُوا لَمْ يَدُلَّ ذَلِكَ عَلَى بُطْلَانِ خَبَرِ الْوَاحِدِ")
TR = "Bu belgelere iki kişiden fazlasını şahit tutması, iki kişinin haberinin bâtıl olduğuna delâlet etmez."


def _satirlar():
    """Metni farklı enlerde dizer; yaslanan her satır için (metin, çizilen genişlik eksi kutu genişliği)."""
    from weasyprint import HTML
    from weasyprint.text.line_break import line_size
    amiri = (SKILL / "assets" / "fonts" / "Amiri-Regular.ttf").as_uri()
    bicim = (f"@font-face{{font-family:Am;src:url({amiri})}} @page{{size:20cm 400cm}} p{{text-align:justify;font-size:20px}}"
             "p.ar{direction:rtl;font-family:Am;font-size:24px}")
    govde = "".join(f'<p class="ar" style="width:{en}px">{AR}</p><p style="width:{en}px">{TR}</p>' for en in range(300, 500, 8))
    belge = HTML(string=f'<html lang="tr"><style>{bicim}</style>{govde}').render()

    def gez(k):
        duzen = getattr(k, "pango_layout", None)
        if duzen is not None and getattr(duzen, "justification_spacing", 0):
            duzen.reactivate(k.style)
            yield k.text, line_size(duzen.get_first_line()[0], k.style)[0] - k.width
        for c in getattr(k, "children", ()):
            yield from gez(c)
    return [x for s in belge.pages for x in gez(s._page_box)]


def test_yaslanan_arapca_satir_kenardan_tasmaz(monkeypatch):
    from ik.yazitipi import yaslamayi_duzelt
    from weasyprint.layout import inline
    assert yaslamayi_duzelt()  # WeasyPrint'in iç adları değişirse burada görülür
    yeni = _satirlar()
    monkeypatch.setattr(inline, "add_word_spacing", inline.add_word_spacing._asil)
    eski = _satirlar()

    assert max(f for _, f in eski) > 3  # düzeltme olmasa satır taşardı
    assert len(yeni) > 50 and max(abs(f) for _, f in yeni) < 0.1
    assert [m for m, _ in yeni] == [m for m, _ in eski]  # satır bölünmesi değişmez
    latin = [f for m, f in eski if not re.search("[\u0621-\u064a]", m)]
    assert latin and max(map(abs, latin)) < 0.1  # Türkçe satırda böyle bir fark zaten yok


def test_iki_kez_cagrilinca_ust_uste_binmez():
    from ik.yazitipi import yaslamayi_duzelt
    from weasyprint.layout import inline
    yaslamayi_duzelt()
    ilk = inline.add_word_spacing
    assert yaslamayi_duzelt() and inline.add_word_spacing is ilk
