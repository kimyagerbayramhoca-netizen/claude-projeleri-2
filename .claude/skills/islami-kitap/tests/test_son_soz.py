# -*- coding: utf-8 -*-
"""Paragrafın son satırında tek hece ya da tek sayı kalmasın diye son söz işaretleniyor mu; başka yere dokunulmuyor mu?"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from ik.pdf import DN_SON, dipnot_ayir, son_soz  # noqa: E402

DN = f'<span class="dn"><span class="dnp">Buhârî, <i>Sahîh</i>, no. 5.</span></span>{DN_SON}'


def _yalin(h):
    return re.sub(r"<[^>]*>", "", h).replace("&nbsp;", " ")


def test_son_kelime_onundekiyle_isaretlenir():
    assert son_soz("<p>Haber kabul edilebilir.</p>") == '<p>Haber <span class="sk">kabul edilebilir.</span></p>'
    assert son_soz("<ul><li><b>Ad:</b> Tek söz.</li></ul>") == '<ul><li><b>Ad:</b> <span class="sk">Tek söz.</span></li></ul>'
    assert son_soz("<p>Tek.</p>") == '<p><span class="sk">Tek.</span></p>'
    assert son_soz("<p>Bunu Ebû\u00a0Hanîfe.</p>") == '<p>Bunu <span class="sk">Ebû\u00a0Hanîfe.</span></p>'  # bölünmez boşluk kalır


def _diz(kural, cumleler):
    """Cümleleri farklı enlerde dizer; her paragraf için (sondan bir önceki satır, son satır, önceki satırın fazla kelime arası)."""
    from ik.yazitipi import hecelemeyi_kaydet
    from weasyprint import HTML
    hecelemeyi_kaydet()

    def yazi(k):
        return getattr(k, "text", None) or "".join(yazi(c) for c in getattr(k, "children", ()))

    def ara(k):
        return max([getattr(k, "justification_spacing", 0)] + [ara(c) for c in getattr(k, "children", ())])

    def bul(k, uygun):
        if uygun(k):
            yield k
        else:
            for c in getattr(k, "children", ()):
                yield from bul(c, uygun)

    govde = "".join(f'<p style="width:{en}px">{c}</p>' for en in range(300, 520, 2) for c in cumleler)
    bicim = "@page{size:20cm 900cm} p{font:16px serif;text-align:justify;hyphens:auto;hyphenate-limit-chars:6 2 2}"
    belge = HTML(string=f'<html lang="tr"><style>{bicim}{kural}</style>{son_soz(govde)}').render()
    for s in belge.pages:
        for p in bul(s._page_box, lambda k: getattr(k, "element_tag", "") == "p" and type(k).__name__ == "BlockBox"):
            sat = list(bul(p, lambda k: type(k).__name__ == "LineBox"))
            if len(sat) > 1:
                yield yazi(sat[-2]).rstrip(), yazi(sat[-1]).strip(), ara(sat[-2])


def test_dizilince_kisa_parca_kalmaz_ve_onceki_satir_seyreklesmez():
    css = (Path(__file__).resolve().parent.parent / "assets" / "kitap.css").read_text(encoding="utf-8")
    kural = re.search(r"^\.sk \{[^}]*\}", css, re.M)[0]
    cumleler = ["Belirleyici olan muhalefetin varlığı değil, haberi verenlerin sayısı ve tevâtürün öteki şartlarının bulunup bulunmamasıdır.",
                "Vali Peygamber’den haber verdiği için onun haberini kabul edip amel etmek herkes için ayrıca gerekiyordu."]

    def parcalar(satirlar):
        return [len(re.sub(r"\W", "", son)) for once, son, _ in satirlar if once.endswith("\u2010") and " " not in son]

    kuralsiz, bolunmez, yeni = (list(_diz(k, cumleler)) for k in ("", ".sk { hyphens: none; }", kural))
    assert min(parcalar(kuralsiz)) < 5  # kural olmasa kısa parça kalırdı
    assert parcalar(yeni) and min(parcalar(yeni)) >= 5
    assert max(a for *_, a in yeni) < max(a for *_, a in bolunmez) / 2  # hiç bölmemek önceki satırı çok seyrekleştirir


def test_sondaki_sayi_onundeki_kelimeden_ayrilmaz():
    assert son_soz("<p>Böyledir (Şâfiî, <i>er-Risâle</i>, s. 482).</p>").endswith('</i>, <span class="sk">s.&nbsp;482).</span></p>')
    assert son_soz("<p>İner [Münâfikûn 63/8].</p>") == '<p>İner <span class="sk">[Münâfikûn&nbsp;63/8].</span></p>'


def test_dipnot_isareti_son_kelimeden_sonra_kalir():
    h = son_soz(f"<p>Söz{DN} burada tamamlanmaktadır.{DN}</p>")
    assert '<p>Söz<span class="dn">' in h  # ortadaki dipnotun önündeki kelime bağlanmaz
    assert '<span class="sk">burada tamamlanmaktadır.</span><span class="dn">' in h
    assert h.count('<span class="sk">no.&nbsp;5.</span></span></span>') == 2  # dipnotların kendi son sözleri
    assert DN_SON not in dipnot_ayir(h)


def test_italik_son_kelime_ve_yarim_etiket():
    assert son_soz("<p>Eserin adı <i>es-Sünen</i>.</p>") == '<p>Eserin <span class="sk">adı <i>es-Sünen</i>.</span></p>'
    assert son_soz("<p>Adı <i>el-Fusûl fi’l-usûl</i>.</p>") == "<p>Adı <i>el-Fusûl fi’l-usûl</i>.</p>"


def test_arapca_paragraf_degismez():
    for h in ('<p>قَالَ أَبُو بَكْرٍ رَحِمَهُ اللَّهُ.</p>', '<p>قَالَ تَعَالَى فِي سُورَةِ الْبَقَرَةِ الْآيَةِ 282.</p>'):
        assert son_soz(h) == h


def test_metin_hic_degismez():
    h = f'<p class="tr">Bir, iki{DN} ve üç.</p><p>Tek</p><p></p><ol><li>Dört (V, 279).{DN}</li></ol>'
    assert _yalin(son_soz(h)) == _yalin(h)
