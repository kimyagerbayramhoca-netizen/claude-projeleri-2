# -*- coding: utf-8 -*-
"""Evde/ofiste yazdırılabilir kitapçık: sayfalar A4 (ya da Letter) yatay kâğıda ikişer ikişer, katlanıp ortadan
zımbalanacak sırada dizilir (saddle-stitch imposition).

Yazdırma: çift taraflı, KISA kenardan çevir, gerçek boyut (%100). Kâğıtları sırayla üst üste koyup ortadan katla,
sırttan iki zımba vur. 40 sayfadan kalın kitapçıklar birkaç ayrı deste (forma) olarak katlanabilir: kitapcik_deste.
"""
import copy
import tempfile
from pathlib import Path

KAGIT = {"a4": (297.0, 210.0), "letter": (279.4, 215.9), "a3": (420.0, 297.0)}
MM_PT = 72 / 25.4


def sira(n):
    """n (4'ün katı) sayfalık kitapçığın baskı sırası: [(sol, sağ) ön yüz, (sol, sağ) arka yüz, …] (1 tabanlı)."""
    out = []
    for i in range(n // 4):
        out.append((n - 2 * i, 2 * i + 1))
        out.append((2 * i + 2, n - 2 * i - 1))
    return out


def uret(k, hedef: Path, kagit="a4", deste=0):
    from pypdf import PageObject, PdfReader, PdfWriter, Transformation

    from . import pdf as pdfmod

    # 1) kesim payı ve işaretleri olmadan, tel dikiş kenarlarıyla temiz iç sayfalar
    eski = copy.deepcopy(k.meta)
    k.meta.update({"tasma": 0, "kesim_isareti": False, "cilt": "tel", "forma": 4})
    try:
        with tempfile.TemporaryDirectory() as td:
            ara = Path(td) / "ic.pdf"
            bilgi = pdfmod.uret(k, ara, html_kaydet=False)
            okur = PdfReader(str(ara))
            sayfalar = list(okur.pages)
            n = len(sayfalar)
            gen_pt = float(sayfalar[0].mediabox.width)
            yuk_pt = float(sayfalar[0].mediabox.height)
            kw, kh = KAGIT.get(str(kagit).lower(), KAGIT["a4"])
            kw_pt, kh_pt = kw * MM_PT, kh * MM_PT
            yarim = kw_pt / 2
            olcek = min(yarim / gen_pt, kh_pt / yuk_pt)
            w, h = gen_pt * olcek, yuk_pt * olcek
            ust = (kh_pt - h) / 2
            # 2) desteler: her deste ayrı katlanır (kalın kitapçıklarda sırt şişmesin)
            deste = int(deste or 0)
            if deste <= 0:
                deste = n
            deste = max(4, deste - deste % 4)
            yazar = PdfWriter()
            for bas in range(0, n, deste):
                parca = sayfalar[bas:bas + deste]
                m = len(parca)
                for sol, sag in sira(m):
                    yaprak = PageObject.create_blank_page(width=kw_pt, height=kh_pt)
                    # sol sayfanın dış kenarı solda, iç kenarı katlama çizgisinde
                    for no, x in ((sol, yarim - w), (sag, yarim)):
                        t = Transformation().scale(olcek, olcek).translate(x, ust)
                        yaprak.merge_transformed_page(parca[no - 1], t)
                    yazar.add_page(yaprak)
            hedef.parent.mkdir(parents=True, exist_ok=True)
            with open(hedef, "wb") as f:
                yazar.write(f)
    finally:
        k.meta.clear()
        k.meta.update(eski)
    kat = (n + deste - 1) // deste
    return {"sayfa": n, "kagit": len(yazar.pages) // 2, "olcek": olcek, "deste": kat,
            "kitap_olcu": (round(w / MM_PT), round(h / MM_PT)), "notlar": bilgi["notlar"], "dipnotlar": bilgi["dipnotlar"]}
