# -*- coding: utf-8 -*-
"""Dış kapak PDF'i: cilt türüne göre açık kapak (arka | sırt | ön), sırt kalınlığı sayfa sayısı ve kâğıttan hesaplanır.

  amerikan / iplik : kesim payı + arka + sırt + ön + kesim payı; sırt kırım çizgileri işaretli
  sert             : mukavva kaplama: katlama payı + arka mukavva + oluk + sırt mukavvası + oluk + ön mukavva + katlama payı
                     (somiz: evet → ikinci sayfa olarak şömiz: kulak + arka + sırt + ön + kulak)
  tel              : sırtsız açık kapak (arka + ön)
  spiral           : ön ve arka kapak ayrı sayfalar

Tasarım tipografiktir (zemin rengi, çerçeve, başlık, süsleme); kapak_resmi verilirse ön yüze resim basılır.
ISBN geçerliyse arka kapağa EAN-13 barkod çizilir.
"""
import html
import math
import re
from pathlib import Path

from .duzen import Duzen
from .satir import tipografi
from .yazitipi import YaziTipleri


def _e(s):
    return html.escape(str(s or ""), quote=True)


def _yazi(metin):
    """Arka kapak ve kulak yazısı: boş satırla ayrılan paragraflar; metindeki gibi **kalın** ve *italik*."""
    out = []
    for p in str(metin or "").split("\n\n"):
        if p.strip():
            s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", _e(tipografi(p.strip())), flags=re.S)
            out.append(f'<p>{re.sub(r"[*](.+?)[*]", r"<i>\1</i>", s, flags=re.S)}</p>')
    return "".join(out)


def _url(p):
    return Path(p).resolve().as_uri()


# ---------------- EAN-13 ----------------
_L = ["0001101", "0011001", "0010011", "0111101", "0100011", "0110001", "0101111", "0111011", "0110111", "0001011"]
_G = ["0100111", "0110011", "0011011", "0100001", "0011101", "0111001", "0000101", "0010001", "0001001", "0010111"]
_R = ["1110010", "1100110", "1101100", "1000010", "1011100", "1001110", "1010000", "1000100", "1001000", "1110100"]
_P = ["LLLLLL", "LLGLGG", "LLGGLG", "LLGGGL", "LGLLGG", "LGGLLG", "LGGGLL", "LGLGLG", "LGLGGL", "LGGLGL"]


def isbn13(s):
    r = "".join(c for c in str(s or "") if c.isdigit() or c in "Xx")
    if len(r) == 10:
        r = "978" + r[:9]
        r += str((10 - sum(int(c) * (1 if i % 2 == 0 else 3) for i, c in enumerate(r)) % 10) % 10)
    if len(r) != 13 or not r.isdigit():
        return None
    kontrol = (10 - sum(int(c) * (1 if i % 2 == 0 else 3) for i, c in enumerate(r[:12])) % 10) % 10
    return r if kontrol == int(r[12]) else None


def barkod_svg(kod, isbn_yazi, font):
    bit = "101"
    for i, c in enumerate(kod[1:7]):
        bit += (_L if _P[int(kod[0])][i] == "L" else _G)[int(c)]
    bit += "01010"
    for c in kod[7:]:
        bit += _R[int(c)]
    bit += "101"
    m = 0.30  # modül genişliği (mm) ≈ %91 boy
    sol = 11 * m
    gen = sol + len(bit) * m + 7 * m
    boy_cubuk = 20.0
    uzun = {i for i in range(len(bit)) if i < 3 or 45 <= i < 50 or i >= 92}
    rects = []
    i = 0
    while i < len(bit):
        if bit[i] == "1":
            j = i
            while j < len(bit) and bit[j] == "1" and ((j in uzun) == (i in uzun)):
                j += 1
            h = boy_cubuk + (2.2 if i in uzun else 0)
            rects.append(f'<rect x="{sol + i * m:.3f}" y="5" width="{(j - i) * m:.3f}" height="{h:.2f}"/>')
            i = j
        else:
            i += 1
    yb = 5 + boy_cubuk + 2.6
    t = (f'<text x="{sol - 1.2:.2f}" y="{yb:.2f}" font-size="3" text-anchor="end">{kod[0]}</text>'
         f'<text x="{sol + 24 * m:.2f}" y="{yb:.2f}" font-size="3" text-anchor="middle" letter-spacing="0.35">{kod[1:7]}</text>'
         f'<text x="{sol + 71 * m:.2f}" y="{yb:.2f}" font-size="3" text-anchor="middle" letter-spacing="0.35">{kod[7:]}</text>'
         f'<text x="{gen / 2:.2f}" y="3.4" font-size="2.6" text-anchor="middle">ISBN {_e(isbn_yazi)}</text>')
    yuk = yb + 1.2
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{gen:.2f}mm" height="{yuk:.2f}mm" viewBox="0 0 {gen:.2f} {yuk:.2f}" '
            f'style="font-family:\'{font}\'"><rect width="100%" height="100%" fill="#fff"/><g fill="#000">{"".join(rects)}</g>'
            f'<g fill="#000">{t}</g></svg>')


# ---------------- geometrik desen ----------------
def _desen_karo(tur, renk, koyuluk):
    """Kapak zemini için tekrarlanan karo (SVG, 100×100 birim). tur: yildiz | sekizgen | gecme"""
    c = f'fill="none" stroke="{renk}" stroke-opacity="{koyuluk}" stroke-width="1.6" stroke-linejoin="round"'
    if tur == "yildiz":  # sekiz köşeli yıldız ağı (hâtem)
        ic = ('<polygon points="20,20 80,20 80,80 20,80"/><polygon points="50,7.6 92.4,50 50,92.4 7.6,50"/>'
              '<path d="M50 0V7.6M50 92.4V100M0 50H7.6M92.4 50H100M0 0L20 20M100 0L80 20M0 100L20 80M100 100L80 80"/>'
              '<circle cx="50" cy="50" r="9"/>')
    elif tur == "sekizgen":  # sekizgen ve kare döşeme, içte yıldız
        ic = ('<polygon points="29.3,0 70.7,0 100,29.3 100,70.7 70.7,100 29.3,100 0,70.7 0,29.3"/>'
              '<polygon points="32,32 68,32 68,68 32,68"/><polygon points="50,24.5 75.5,50 50,75.5 24.5,50"/>')
    else:  # gecme: iç içe geçen daireler (çiçek deseni)
        ic = ('<circle cx="50" cy="50" r="50"/><circle cx="0" cy="0" r="50"/><circle cx="100" cy="0" r="50"/>'
              '<circle cx="0" cy="100" r="50"/><circle cx="100" cy="100" r="50"/>')
    import base64
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100" viewBox="0 0 100 100"><g {c}>{ic}</g></svg>'
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


DESENLER = {"yildiz": "yildiz", "yıldız": "yildiz", "hatem": "yildiz", "hâtem": "yildiz", "sekizgen": "sekizgen",
            "geometrik": "sekizgen", "gecme": "gecme", "geçme": "gecme", "cicek": "gecme", "çiçek": "gecme"}


# ---------------- ölçüler ----------------
def olculer(k, sayfa):
    m = k.meta
    d = Duzen(m)
    notlar = []
    if not sayfa:
        sayfa = 160
        notlar.append("sayfa sayısı bilinmiyor; sırt 160 sayfaya göre hesaplandı (önce PDF'i üretin ya da --sayfa verin)")
    sayfa = int(sayfa) + (int(sayfa) % 2)
    gramaj = float(m.get("kagit_gramaj") or 70)
    hacim = float(m.get("kagit_hacim") or 1.25)
    blok = math.ceil(sayfa / 2) * gramaj * hacim / 1000.0
    ek = float(m.get("sirt_ek") or 0)
    t = float(m.get("tasma") if m.get("tasma") is not None else 3) or 3.0
    c = d.cilt_kod
    o = dict(cilt=c, sayfa=sayfa, blok=blok, W=d.gen, H=d.yuk, duzen=d, notlar=notlar)
    if c in ("amerikan", "iplik"):
        sirt = blok + 0.6 + ek  # 0.6: kapak kartonunun iki kırımı
        o.update(tur="sirtli", pay=t, panel_w=d.gen, panel_h=d.yuk, sirt=sirt, oluk=0,
                 sayfa_w=2 * d.gen + sirt, sayfa_h=d.yuk)
        if sirt < 6:
            notlar.append(f"sırt {sirt:.1f} mm: sırta yazı konmadı (en az 6 mm gerekir)")
    elif c == "sert":
        mk = float(m.get("mukavva") or 2.5)
        kat = float(m.get("katlama_payi") or 15)
        oluk = float(m.get("oluk") or 7)
        pw, ph = d.gen + 1.0, d.yuk + 6.0  # mukavva: ön kenardan 3 mm taşma, oluk tarafında 2 mm geri; üst/alt 3'er mm taşma
        sirt = blok + 2 * mk + 2.0 + ek    # sırt mukavvası: blok + iki kapak mukavvası + yuvarlatma payı
        o.update(tur="sert", pay=kat, panel_w=pw, panel_h=ph, sirt=sirt, oluk=oluk, mukavva=mk,
                 sayfa_w=2 * pw + 2 * oluk + sirt, sayfa_h=ph)
        notlar.append(f"sert kapak: mukavva {pw:.0f}×{ph:.0f} mm, sırt mukavvası {sirt:.1f} mm, oluk {oluk:g} mm, "
                      f"katlama payı {kat:g} mm (yaygın formül; mücellidin ölçüsü farklıysa sirt_ek/oluk/katlama_payi ile eşitleyin)")
        if m.get("somiz"):
            # yüz: mukavva + oluğun kapalı kitapta görünen kısmı (oluk - mukavva kalınlığı) + ön kenarı saran 2 mm
            kulak = float(m.get("somiz_kulak") or 80)
            jp, js = pw + oluk - mk + 2.0, sirt + 2.0
            o["somiz"] = dict(kulak=kulak, yuz=jp, sirt=js, w=2 * kulak + 2 * jp + js, h=ph)
            notlar.append(f"şömiz 2. sayfada: {o['somiz']['w']:.1f}×{ph:.1f} mm (kulaklar {kulak:g}, yüzler {jp:.1f}, sırt {js:.1f} mm)")
    elif c == "tel":
        o.update(tur="sirtli", pay=t, panel_w=d.gen, panel_h=d.yuk, sirt=0.0, oluk=0, sayfa_w=2 * d.gen, sayfa_h=d.yuk)
    else:  # spiral
        o.update(tur="ayri", pay=t, panel_w=d.gen, panel_h=d.yuk, sirt=0.0, oluk=0, sayfa_w=d.gen, sayfa_h=d.yuk)
    return o


# ---------------- HTML ----------------
class KapakYazar:
    def __init__(self, k, o, yt):
        self.k = k
        self.o = o
        self.yt = yt
        m = k.meta
        self.zemin = m.get("kapak_rengi") or "#1F3A33"
        self.yazi = m.get("kapak_yazi_rengi") or "#F3E9D2"
        self.font = yt.metin

    def desen_css(self):
        m = self.k.meta
        tur = DESENLER.get(str(m.get("kapak_desen") or "yok").strip().lower())
        if not tur:
            return ""
        boy = float(m.get("kapak_desen_boyu") or 16)
        koyu = float(m.get("kapak_desen_koyuluk") or 0.16)
        return (f'background-image: url("{_desen_karo(tur, self.yazi, koyu)}"); background-size: {boy:g}mm {boy:g}mm; '
                f'background-position: center;')

    def desen_ek_css(self):
        """kapak_desen_alani: kenar (varsayılan) → desen yalnız çerçevenin dışında kalan bantta; yazı alanı düz zemin."""
        m = self.k.meta
        if not self.desen_css() or str(m.get("kapak_desen_alani") or "kenar").lower().startswith("tam"):
            return ""
        on = "" if m.get("kapak_resmi") else f".on .cerceve.ic {{ background: {self.zemin}; opacity: 1; }}"
        # kulakta yazının altı düz; desen kırımdan 5 mm içeri sürer ki katlama biraz kayarsa kenarda çizgi görünmesin
        kulak = (f".kulak .duz {{ position: absolute; top: -3mm; bottom: -3mm; background: {self.zemin}; }} "
                 ".kulak.arka-k .duz { left: -3mm; right: 5mm; } .kulak.on-k .duz { left: 5mm; right: -3mm; }")
        return f"{on} .arka .cerceve {{ background: {self.zemin}; opacity: 1; }} .sirt {{ background: {self.zemin}; }} {kulak}"

    def on_yuz(self, w, h):
        m = self.k.meta
        resim = m.get("kapak_resmi")
        yol = (self.k.klasor / resim) if resim else None
        arka = ""
        if yol and yol.exists():
            arka = f'<div class="resim" style="background-image:url(\'{_url(yol)}\')"></div>'
        alt = f'<div class="alt">{_e(tipografi(m["alt_baslik"]))}</div>' if m.get("alt_baslik") else ""
        yazar = f'<div class="yazar">{_e(tipografi(m["yazar"]))}</div>' if m.get("yazar") else ""
        kat = []
        for et, an in (("Hazırlayan", "hazirlayan"), ("Çeviren", "cevirmen")):
            if m.get(an):
                kat.append(f'<div class="katki">{et}: {_e(tipografi(m[an]))}</div>')
        yayin = f'<div class="yayinevi">{_e(m["yayinevi"])}</div>' if m.get("yayinevi") else ""
        cer = min(w, h) * 0.055
        if getattr(self.k, "taslak", False):
            arka += '<div class="taslak-serit">TASLAK · uzman onayı bekleniyor</div>'
        return (f'<div class="on" style="width:{w}mm;height:{h}mm">{arka}'
                f'<div class="cerceve" style="inset:{cer}mm"></div><div class="cerceve ic" style="inset:{cer + 1.6}mm"></div>'
                f'<div class="on-ic" style="padding:{cer + 10}mm {cer + 8}mm {cer + 9}mm">'
                f'<div class="ust-sus">۞</div><div class="baslik">{_e(tipografi(m["baslik"]))}</div>{alt}'
                f'<div class="sus"></div>{yazar}{"".join(kat)}<div class="dolgu"></div>{yayin}</div></div>')

    def arka_yuz(self, w, h):
        m = self.k.meta
        paralar = _yazi(m.get("arka_kapak"))
        kod = isbn13(m.get("isbn"))
        bar = ""
        if kod:
            bar = f'<div class="barkod">{barkod_svg(kod, m["isbn"], self.font)}</div>'
        elif m.get("isbn"):
            nt = f"ISBN '{m['isbn']}' geçersiz (kontrol hanesi tutmuyor); barkod çizilmedi"
            if nt not in self.o["notlar"]:
                self.o["notlar"].append(nt)
        elif m.get("barkod_yeri", True):
            bar = '<div class="barkod-yer">ISBN barkodu</div>'
            if "ISBN yok: arka kapakta barkod yeri boş bırakıldı" not in self.o["notlar"]:
                self.o["notlar"].append("ISBN yok: arka kapakta barkod yeri boş bırakıldı")
        yayin = f'<div class="ay">{_e(m["yayinevi"])}</div>' if m.get("yayinevi") else ""
        cer = min(w, h) * 0.055
        return (f'<div class="arka" style="width:{w}mm;height:{h}mm">'
                f'<div class="cerceve" style="inset:{cer}mm"></div>'
                f'<div class="arka-ic" style="padding:{cer + 12}mm {cer + 9}mm {cer + 8}mm">'
                f'<div class="ust-sus">۞</div><div class="arka-metin">{paralar}</div><div class="dolgu"></div>'
                f'<div class="arka-alt">{yayin}{bar}</div></div></div>')

    def sirt(self, w, h):
        m = self.k.meta
        if w < 6:
            return f'<div class="sirt" style="width:{w}mm;height:{h}mm"></div>'
        boy = min(w * 0.42, 5.2)
        parca = [f'<span class="sb">{_e(tipografi(m["baslik"]))}</span>']
        if m.get("yazar"):
            parca.append(f'<span class="sy">{_e(tipografi(m["yazar"]))}</span>')
        yayin = f'<span class="sp">{_e(m["yayinevi"])}</span>' if m.get("yayinevi") else ""
        yon = str(m.get("sirt_yonu") or "yukaridan").lower()
        donus = "rotate(90deg)" if yon.startswith("yuk") else "rotate(-90deg)"
        return (f'<div class="sirt" style="width:{w}mm;height:{h}mm">'
                f'<div class="sirt-ic" style="width:{h - 16}mm;height:{w}mm;font-size:{boy * 2.83:.1f}pt;'
                f'transform:translate(-50%,-50%) {donus}">{" · ".join(parca)}<span class="dolgu-y"></span>{yayin}</div></div>')

    def css(self, sayfa_w, sayfa_h, pay, isaret):
        return f"""
@font-face {{ font-family: "Amiri"; src: url("{_url(self.yt.amiri['Regular'])}"); }}
@page {{ size: {sayfa_w:.2f}mm {sayfa_h:.2f}mm; margin: 0; bleed: {pay:.2f}mm; {isaret} }}
* {{ box-sizing: border-box; }}
html, body {{ margin: 0; padding: 0; }}
body {{ font-family: "{self.font}", serif; color: {self.yazi}; }}
.yaprak {{ position: relative; width: {sayfa_w:.2f}mm; height: {sayfa_h:.2f}mm; page-break-after: always; }}
.yaprak:last-child {{ page-break-after: auto; }}
.zemin {{ position: absolute; left: -{pay:.2f}mm; top: -{pay:.2f}mm; right: -{pay:.2f}mm; bottom: -{pay:.2f}mm; background: {self.zemin}; {self.desen_css()} }}
.satir {{ position: absolute; top: 0; left: 0; display: flex; }}
.on, .arka, .sirt, .kulak, .oluk {{ position: relative; overflow: visible; flex: none; }}
.resim {{ position: absolute; inset: 0; background-size: cover; background-position: center; }}
.cerceve {{ position: absolute; border: 0.5mm solid {self.yazi}; opacity: .75; }}
.cerceve.ic {{ border-width: 0.2mm; }}
{self.desen_ek_css()}
.on-ic, .arka-ic {{ position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; text-align: center; }}
.ust-sus {{ font-family: "Amiri"; font-size: 15pt; opacity: .9; }}
.baslik {{ font-size: 25pt; line-height: 1.12; margin-top: 12mm; letter-spacing: .02em; }}
.alt {{ font-style: italic; font-size: 11.5pt; margin-top: 5mm; line-height: 1.3; }}
.sus {{ width: 16mm; border-top: 0.35mm solid {self.yazi}; margin: 10mm 0 8mm; opacity: .8; }}
.yazar {{ font-size: 11pt; letter-spacing: .14em; text-transform: uppercase; }}
.katki {{ font-size: 9pt; margin-top: 2mm; }}
.dolgu {{ flex: 1; }}
.yayinevi {{ font-size: 9.5pt; letter-spacing: .12em; }}
.arka-metin {{ margin-top: 8mm; font-size: 10pt; line-height: 1.5; text-align: justify; hyphens: auto; }}
.arka-metin p {{ margin: 0 0 3mm; text-indent: 0; }}
.arka-alt {{ width: 100%; display: flex; align-items: flex-end; justify-content: space-between; }}
.ay {{ font-size: 9pt; letter-spacing: .1em; }}
.barkod {{ background: #fff; padding: 1.5mm 2mm 1mm; line-height: 0; }}
.barkod-yer {{ width: 38mm; height: 24mm; border: 0.25mm dashed {self.yazi}; font-size: 7pt; display: flex; align-items: center; justify-content: center; }}
.sirt {{ border-left: 0.15mm solid rgba(255,255,255,.18); border-right: 0.15mm solid rgba(255,255,255,.18); }}
.sirt-ic {{ position: absolute; left: 50%; top: 50%; display: flex; align-items: center; white-space: nowrap; gap: 2.5mm; }}
.sirt-ic .sb {{ letter-spacing: .04em; }}
.sirt-ic .sy {{ font-size: 82%; opacity: .9; }}
.sirt-ic .sp {{ font-size: 72%; letter-spacing: .08em; }}
.dolgu-y {{ flex: 1; }}
.kulak {{ font-size: 8.6pt; line-height: 1.45; }}
.kulak .kulak-ic {{ position: absolute; inset: 22mm 9mm 20mm; text-align: justify; hyphens: auto; }}
.kulak p {{ margin: 0 0 2.5mm; }}
.cizgi {{ position: absolute; background: #fff; mix-blend-mode: difference; }}
.taslak-serit {{ position: absolute; left: -20mm; right: -20mm; top: 42%; z-index: 5; transform: rotate(-24deg);
  background: rgba(255,255,255,.88); color: #000; text-align: center; font-size: 11pt; font-weight: bold;
  letter-spacing: .18em; padding: 2.2mm 0; border-top: .4mm solid #000; border-bottom: .4mm solid #000; }}
"""

    def kirim(self, xler, sayfa_h, pay):
        """Kesim alanının dışına (taşma payına) kırım/katlama çizgisi işaretleri."""
        out = []
        for x in xler:
            u = max(pay - 0.8, 1.5)
            out.append(f'<div class="cizgi" style="left:{x - 0.1:.2f}mm;top:-{pay:.2f}mm;width:0.2mm;height:{u:.2f}mm"></div>')
            out.append(f'<div class="cizgi" style="left:{x - 0.1:.2f}mm;top:{sayfa_h + pay - u:.2f}mm;width:0.2mm;height:{u:.2f}mm"></div>')
        return "".join(out)

    def belge(self):
        o = self.o
        pw, ph, s, ol = o["panel_w"], o["panel_h"], o["sirt"], o["oluk"]
        pay = o["pay"]
        yapraklar = []
        css_pay = pay
        if o["tur"] == "sirtli":
            satir = self.arka_yuz(pw, ph) + (self.sirt(s, ph) if s > 0 else "") + self.on_yuz(pw, ph)
            xler = [pw, pw + s] if s > 0 else [pw]
            yapraklar.append(f'<div class="yaprak"><div class="zemin"></div><div class="satir">{satir}</div></div>')
            sw, sh = o["sayfa_w"], o["sayfa_h"]
            isaret = "marks: crop;"
            yapraklar[-1] = yapraklar[-1].replace('<div class="satir">', self.kirim(xler, sh, pay) + '<div class="satir">', 1)
        elif o["tur"] == "sert":
            oluk = f'<div class="oluk" style="width:{ol}mm;height:{ph}mm"></div>'
            satir = self.arka_yuz(pw, ph) + oluk + self.sirt(s, ph) + oluk + self.on_yuz(pw, ph)
            sw, sh = o["sayfa_w"], o["sayfa_h"]
            xler = [pw, pw + ol, pw + ol + s, pw + 2 * ol + s]
            yapraklar.append(f'<div class="yaprak"><div class="zemin"></div>{self.kirim(xler, sh, pay)}'
                             f'<div class="satir">{satir}</div></div>')
            isaret = "marks: crop;"
            if o.get("somiz"):
                self.somiz_ekle(yapraklar)
        else:  # spiral: ön ve arka ayrı
            sw, sh = pw, ph
            yapraklar.append(f'<div class="yaprak"><div class="zemin"></div><div class="satir">{self.on_yuz(pw, ph)}</div></div>')
            yapraklar.append(f'<div class="yaprak"><div class="zemin"></div><div class="satir">{self.arka_yuz(pw, ph)}</div></div>')
            isaret = "marks: crop;"
        if not self.k.meta.get("kesim_isareti", True):
            isaret = ""
        if o.get("somiz"):
            # şömiz sayfası farklı ölçüde: adlandırılmış sayfa
            jw, jh = o["somiz"]["w"], o["somiz"]["h"]
            ek = f"@page somiz {{ size: {jw:.2f}mm {jh:.2f}mm; bleed: 3mm; {isaret} }} .yaprak.somiz {{ page: somiz; width:{jw:.2f}mm; height:{jh:.2f}mm }}"
        else:
            ek = ""
        return (f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><title>{_e(self.k.meta["baslik"])} – kapak</title>'
                f'<style>{self.css(sw, sh, css_pay, isaret)}{ek}</style></head><body>{"".join(yapraklar)}</body></html>')

    def somiz_ekle(self, yapraklar):
        m = self.k.meta
        kulak, pw, s, ph = (self.o["somiz"][a] for a in ("kulak", "yuz", "sirt", "h"))
        on_k = str(m.get("somiz_on_kulak") or m.get("arka_kapak") or "")
        arka_k = str(m.get("somiz_arka_kulak") or (f"{m.get('yazar')}" if m.get("yazar") else ""))

        def kul(metin, yon):
            return (f'<div class="kulak {yon}" style="width:{kulak}mm;height:{ph}mm"><div class="duz"></div>'
                    f'<div class="kulak-ic">{_yazi(metin)}</div></div>')

        satir = kul(arka_k, "arka-k") + self.arka_yuz(pw, ph) + self.sirt(s, ph) + self.on_yuz(pw, ph) + kul(on_k, "on-k")
        xler = [kulak, kulak + pw, kulak + pw + s, kulak + 2 * pw + s]
        yapraklar.append(f'<div class="yaprak somiz"><div class="zemin" style="left:-3mm;top:-3mm;right:-3mm;bottom:-3mm"></div>'
                         f'{self.kirim(xler, ph, 3)}<div class="satir">{satir}</div></div>')


def uret(k, hedef: Path, sayfa=None):
    import weasyprint
    o = olculer(k, sayfa)
    yt = YaziTipleri(str(k.meta.get("yazi_tipi") or "Gentium Book Plus"))
    y = KapakYazar(k, o, yt)
    h = y.belge()
    hedef.parent.mkdir(parents=True, exist_ok=True)
    weasyprint.HTML(string=h, base_url=str(k.klasor)).write_pdf(str(hedef))
    pay = o["pay"]
    return {"sirt": o["sirt"], "gen": o["sayfa_w"] + 2 * pay, "yuk": o["sayfa_h"] + 2 * pay, "cilt": o["duzen"].cilt["ad"],
            "notlar": o["notlar"] + [x for x in yt.notlar if x not in o["notlar"]]}
