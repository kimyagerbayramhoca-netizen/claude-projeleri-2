"""Harita: ünitenin akıl haritasını sayfaya gömer (ORTAK EK; konu anlatımı ve soru bankası aynı uretec/harita.json dosyasını kullanır).

Çizimi akil_haritasi.py yapar; burada yalnız sayfaya yerleşir. Boş ve dolu harita aynı yerleşimdedir, dolu harita boşun cevap anahtarıdır.

Konu anlatımı (uretec/kur.py):  import harita; harita.bagla(u)
Şablon:  {{harita|bos}} · {{harita|dolu}} · {{harita|dolu|186|140}}          en ve boy mm; varsayılan 186 × 236 (başlıklı tam sayfa)
         Sayfada: <div class="harita-kutu">{{harita|bos}}</div>   (stil çağrıyla birlikte gelir)
json: akil_haritasi.py biçimi (assets/akil-haritasi-ornek.json); boş kalacak söz [[…]] içine yazılır, dal başına 1–3 boşluk yeter.
Sığmazsa kurucu UYARI yazar: yazıyı küçültme, ifadeyi kısalt ya da düğüm azalt.
"""
import json
import os
from pathlib import Path

STIL = ("<style>.harita-kutu { background: #fff; border: var(--cz) solid var(--obs); border-radius: var(--r); display: grid; place-items: center; overflow: hidden; }"
        " .harita-kutu > svg { display: block; }</style>")


def ciz(u, bosluklu=False, en=186.0, boy=236.0):
    """uretec/harita.json → satır içi SVG (en × boy mm). Dosya yoksa ya da harita sığmıyorsa sayfada kırmızı not kalır ve uyarı yazılır."""
    import akil_haritasi as AH
    yol = os.path.join(u.uretec, "harita.json")
    not_ = lambda m: f'<p style="font-weight:900;color:#B02A1C;text-align:center">{m}</p>'
    if not os.path.exists(yol):
        u._uyar("uretec/harita.json yok: akıl haritası çizilmedi")
        return not_("uretec/harita.json daha yazılmadı")
    with open(yol, encoding="utf-8") as fp:
        v = json.load(fp)
    fontlar = AH.fontlari_bul(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fontlar"))
    try:
        svg, _ = AH.haritala(AH.Olcer(fontlar), v, en * 10, boy * 10, True, bosluklu, Path(yol).parent)
    except AH.Hata as e:
        u._uyar(f"akıl haritası {en:g} × {boy:g} mm alana sığmıyor (uretec/harita.json): {e}")
        return not_("Harita sığmıyor: uretec/harita.json ifadelerini kısalt")
    if bosluklu and AH.acik_cevaplar(v):
        u._uyar(f"boş haritada cevabı başka yerde açık yazan boşluk var: {', '.join(AH.acik_cevaplar(v))}; o yazıyı kaldır ya da başka sözü boş bırak (uretec/harita.json)")
    return svg.replace("<svg ", f'<svg style="width:{en:g}mm;height:{boy:g}mm" ', 1)


def bagla(u):
    ilk = []

    def yer(tur="dolu", en="186", boy="236"):
        stil = "" if ilk else STIL
        ilk.append(1)
        return stil + ciz(u, tur == "bos", float(en), float(boy))
    u.yer_tutucu("harita", yer)
