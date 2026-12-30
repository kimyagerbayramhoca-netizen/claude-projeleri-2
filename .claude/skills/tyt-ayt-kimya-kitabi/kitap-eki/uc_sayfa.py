"""3B sayfası: gözlükle bakılan tam sayfa (ORTAK EK; bütün kitaplar: 9, 10, TYT, AYT).

Sayfanın her şeyi ünitenin uretec/uc_sayfa.json dosyasındadır ve TEK KAYNAKTIR: resimler, yazılar, tablo, sorular, öğretmen
nüshasının kırmızıları ve denetim aynı veriden çıkar. Resimler ortak motorla (cizim/uc_boyut.py) ve onun dolu cisim ekiyle
(uc_cisim.py) çizilir; ortak dosyaların hiçbiri değişmez. Hazır örnek: "1 mol ne kadar yer tutar?" (küpler GERÇEK BOYDA).

Kurulum (ünitenin uretec/kur.py dosyası; u kurulduktan hemen sonra):
    import uc_sayfa
    uc_sayfa.bagla(u)

Şablon (uretec/sablon.html):
    <head> … {{uc-stil}} … </head>
    <section class="sayfa s12 uc-sayfa">{{zemin}}{{hud|12}}{{cini}}{{uc-sayfa|12}}{{alt|12}}</section>
  Köşesi dolu sayfa: "kose": "arka" (sol alt 64 × 64 mm, önceki sayfanın cevapları: {{talim-kose|11}} … {{alt|12|kose-arka}}) ya da
  "on" (sağ alt köşe katlanır). O zaman "alt" listesindeki satırlar köşenin yanındaki dar alana, ötekiler üste dizilir.
  Yer: üstte 191 mm, köşenin yanında 129 × 51 mm. Alta 3 kısa soru ya da kısa yazılı iki hap kutusu + 2 soru sığar.

Denetim (uretec/dogrula.py):
    import uc_sayfa
    uc_sayfa.denetle(__file__, html)     # hesaplar, ayrıklık sınırı, taşma, GERÇEK BOY (basılan resimde ölçülür), gözlük notu
Yerleşim: node yerel-ortak/ek_olc.js unite.html

uc_sayfa.json: {"12": {"baslik": "1 mol <em>ne kadar yer</em> tutar?", "giris", "not": "4. durağın 3B sayfası", "kose": null,
  "resimler": {"mol-uclu": {"yapi", "en", "yuk", "mm_birim", "duz": [46, 17], "donus", "gercek": true}},
  "satirlar": [[kart, …], …], "alt": [[kart, …], …]}}
  "resimler" anahtarı resmin adıdır. Ad KATALOG'daysa (ch4, nh3, h2o, co2, bf3, nacl, elmas, grafit, buz, gaz, kup, hid-na, hid-cl)
  "yapi" yazılmaz, {} yeter. Değilse "yapi": uc_cisim.py'deki (mol_uclu, mol_gaz), motordaki (ch4, nacl, buz, gaz_kutusu, mol_kupu,
  "hidrasyon:Na", "hidrasyon:Cl" …) ya da ünitenin sahneler_unite.py dosyasındaki kurucunun adı.
  "gercek": true → mm_birim 10, birim cm: küplerin ön yüzü basılan resimde ölçülür, kenarına eşit çıkmazsa hata.
  Aynı satırdaki kartlar yan yana durur; "pay": [1.2, 1] sütun oranıdır. Kart türleri ("tur"):
    uc       et, sekil, resim, metin; isteğe bağlı: tablo {"sutunlar", "satirlar"}. Tek başına satırda geniş karttır.
    kilit · dikkat · unutma     bas (yoksa kutunun adı), metin                 hap bilgi kutuları (sayfada 3–4 tane)
    dene     sorular: [{"soru", "cevap", "birim", "hesap"}]                    kısa sorular, cevapları ters yazılı; sözlü cevapta
             hesap yerine "dayanak": [sayfa, "o sayfadaki söz"] (talim.py'de anlatılır)
  Tablo hücresi: "metin" · {"deger": "7,1 cm³", "hesap": "mol_hacmi('demir')"} · {"bos": "1,9", "birim": "cm", "hesap": …} (öğrenci
  ölçüp yazar). Metindeki sayılar "denetim": [["28 cm", "mol_kenari('gaz')"], …] ile hesaba bağlanır: sayı o kartta geçmeli
  ve ifadenin aynı basamağa yuvarlanmışı olmalı. İfadelerde NA, M, mk("CO2") ve uc_cisim'in adları (GAZ_L, TOP_CM …) geçer;
  say("hid-na", "O") resimdeki O atomlarını sayar (6 su molekülü). Yalnız "6" yazmak hesap değildir, denetim kabul etmez.
"""
import json
import math
import os
import re

import numpy as np

import uc_cisim
from cizim import uc_boyut as UB
from cizim.temel import f

GOZLUK = ('<span class="uc-renkli"><b>3B gözlükle bak:</b> kırmızı cam sol gözde, kitap 35–40 cm uzakta ve düz. Gözlüğün yoksa küçük düz resme bak.</span>'
          '<span class="uc-gri"><b>Siyah beyaz nüsha:</b> derinlik yalnız renkli sayfada, 3B gözlükle görünür. Burada aynı resmin düz hâli var; soruların hepsi ondan çözülür.</span>')
HAP = {"kilit": "Kilit bilgi", "dikkat": "Dikkat!", "unutma": "Unutma!"}
AYRIKLIK_UST = UB.AYRIKLIK_UST_MM
GERCEK_PAY = .35                             # gerçek boyda izin verilen ölçme farkı (mm); kenar çizgisi kadar


def oku(uretec):
    with open(os.path.join(uretec, "uc_sayfa.json"), encoding="utf-8") as fp:
        return json.load(fp)


def kartlar(v):
    return [k for satir in v["satirlar"] + v.get("alt", []) for k in satir]


# ------------------------------------------------------------------ sayfa

class _Yapi:
    def __init__(self, u, z):
        from talim import bagla_birim
        self.u = u
        self.c = lambda metin: u._cozumle(bagla_birim(z(metin)))

    def hucre(self, h):
        if not isinstance(h, dict):
            return f"<td>{self.c(h)}</td>"
        if "bos" in h:
            return (f'<td class="bos"><i class="bosluk"><span class="ogr">{self.c(h["bos"])}</span></i>{self.c(h.get("birim", ""))}</td>')
        return f'<td>{self.c(h["deger"])}</td>'

    def tablo(self, t):
        bas = "".join(f"<th>{self.c(x)}</th>" for x in t["sutunlar"])
        return (f'<table class="uc-tablo"><tr>{bas}</tr>' +
                "".join(f'<tr>{"".join(self.hucre(h) for h in r)}</tr>' for r in t["satirlar"]) + "</table>")

    def uc(self, k, genis):
        b = self.u._uc(k["resim"])
        y = self.u.uc_etiket.get(k["resim"]) or []
        et = "".join(f'<span style="left:{f(50 + 100 * x * b["mm_birim"] / b["en_mm"], 2)}%">{self.c(m)}</span>' for x, m in y)
        resim = f'<div class="uc-resim">{self.u.yt["ana"](k["resim"])}{f"""<div class="uc-et">{et}</div>""" if et else ""}</div>'
        duz = f'<div class="uc-duz">{self.u.yt["duz"](k["resim"])}<span class="duz-et">gözlüksüz</span></div>'
        yan = duz + "".join(f"<p>{self.c(m)}</p>" for m in ([k["metin"]] if isinstance(k.get("metin"), str) else k.get("metin", [])))
        if k.get("tablo"):
            yan += self.tablo(k["tablo"])
        return (f'<div class="kart ub{" genis" if genis else ""}"><div class="kart-bas"><span class="et">{self.c(k["et"])}</span>'
                f'<span class="sekil-ad">{self.c(k.get("sekil", ""))}</span></div><div class="ub-govde">{resim}<div class="ub-yan">{yan}</div></div></div>')

    def hap(self, k):
        hbi, tur = self.u.yt["hbi"], k["tur"]
        ic = f'<b class="bas">{self.c(k.get("bas", HAP[tur]))}</b><p>{self.c(k["metin"])}</p>'
        if tur == "kilit":
            return f'<div class="hb hb-kilit"><span class="madalyon">{hbi("anahtar")}</span><div>{ic}</div>{hbi("delik", "anahtar-delik")}</div>'
        return f'<div class="hb hb-dikkat">{hbi("dikkat")}<div>{ic}</div></div>' if tur == "dikkat" else f'<div class="hb hb-unutma">{ic}</div>'

    def dene(self, k, no):
        s = "".join(f'<div class="soru-k"><i>{i}</i><div><b>{self.c(q["soru"])}</b><span class="yaz"><span class="ogr">{self.c(_cevap(q))}</span></span></div></div>'
                    for i, q in enumerate(k["sorular"], 1))
        c = " · ".join(f'<span class="n">{i}) {self.c(_cevap(q))}</span>' for i, q in enumerate(k["sorular"], 1))
        return (f'<div class="kart kendini-dene uc-dene" data-soru="UB{no}"><div class="kart-bas"><span class="et kob">{self.u.yt["ikon"]("hedef")}'
                f'{self.c(k.get("et", "Kendini dene"))}</span><span class="cip">bonus</span></div><div class="uc-sorular">{s}</div>'
                f'<div class="ters-alan"><span class="ters">Cevaplar: {c}</span></div></div>')

    def satir(self, r, no):
        pay = next((k["pay"] for k in r if k.get("pay")), [1] * len(r))
        ic = "".join(self.uc(k, len(r) == 1) if k["tur"] == "uc" else self.dene(k, no) if k["tur"] == "dene" else self.hap(k) for k in r)
        return ic if len(r) == 1 else f'<div class="bento uc-satir" style="grid-template-columns:{" ".join(f"minmax(0,{p}fr)" for p in pay)}">{ic}</div>'

    def sayfa(self, v, no):
        yt, kose = self.u.yt, v.get("kose")
        bas = (f'<div class="k-bas">{yt["rozet"]("3B", "-")}<div><h1>{self.c(v["baslik"])}</h1><p>{self.c(v["giris"])}</p></div>'
               f'<span class="kat-not">{yt["ub-ikon"]("gozluk")}{self.c(v["not"])}</span></div>')
        serit = f'<div class="ub-serit">{yt["ub-ikon"]("gozluk")}<span>{GOZLUK}</span><span class="sag">bonus · akçesiz</span></div>'
        ust, alt = ("".join(self.satir(r, no) for r in v.get(ad, [])) for ad in ("satirlar", "alt"))
        if not kose:
            return bas + f'<main class="ic uc-ic" style="top:37mm">{serit}{ust}{alt}</main>'
        yer = "left:70mm;right:11mm" if kose == "arka" else "left:11mm;width:129mm"
        return (bas + f'<main class="ic uc-ic" style="top:37mm;bottom:69mm">{serit}{ust}</main>'
                f'<div class="kose-ic uc-ic" style="{yer};top:230mm;bottom:15.6mm">{alt}</div>')


def _cevap(q):
    return f'{q["cevap"]} {q.get("birim", "")}'.strip()


def _sahneler(u, veri):
    """Sayfaların resimlerini meta "uc_boyut" listesine ekler; etiket yerlerini sahneden okur."""
    u.uc_etiket = {}
    for v in veri.values():
        for ad, r in v["resimler"].items():
            giris = {"ad": ad, **{k: x for k, x in r.items() if k != "gercek"}}
            u.meta.setdefault("uc_boyut", []).append(giris)
            u.uc_etiket[ad] = getattr(UB.yapi_kur(UB.tanim(giris), u.moduller), "etiket", [])


def bagla(u, zengin=None):
    """Ünitenin kurucusuna 3B sayfa yer tutucularını ekler (u: kur_ortak.Unite)."""
    if zengin is None:
        import kur_ortak
        zengin = kur_ortak.zengin
    uc_cisim.bagla(u)
    veri = oku(u.uretec)
    _sahneler(u, veri)
    y = _Yapi(u, zengin)

    def sayfa(no):
        if str(no) not in veri:
            raise KeyError(f"uc_sayfa.json'da s.{no} yok (var olanlar: {', '.join(veri)})")
        return y.sayfa(veri[str(no)], no)

    u.yer_tutucu("uc-sayfa", sayfa)
    u.yer_tutucu("uc-stil", lambda: f"<style>{STIL}</style>")
    return veri


# ------------------------------------------------------------------ denetim

_SAYI = re.compile(r"\d+(?: \d{3})*(?:,\d+)?(?:·10\^[−-]?\d+)?")


def ayni_sayi(metin, deger):
    """Metindeki ilk sayı, değerin AYNI basamağa yuvarlanmışı mı? "28 cm" ↔ 28,19 · "22 400" ↔ 22400 · "7,1 cm³" ↔ 7,116"""
    m = _SAYI.search(metin)
    if not m:
        return False
    taban, _, us = m.group(0).replace(" ", "").partition("·10^")
    kat = 10.0 ** int((us or "0").replace("−", "-"))
    basamak = len(taban.partition(",")[2])
    return abs(float(taban.replace(",", ".")) - deger / kat) <= .5 * 10 ** -basamak + 1e-9


def _duz_metin(k):
    """Kartın öğrencinin gördüğü bütün metni."""
    p = [k.get(a, "") for a in ("et", "sekil", "bas")] + ([k["metin"]] if isinstance(k.get("metin"), str) else k.get("metin", []))
    return re.sub(r"<[^>]+>|&nbsp;", " ", " ".join(p)).replace("  ", " ")


def on_yuz_olc(png, bilgi, x_cm):
    """Basılan anaglifte ön yüzün boyu (mm): yüzün orta sütununda alt kenar çizgisi ile ön üst kenar çizgisinin dıştan dışa uzaklığı.
    Kaydırma yalnız yatay olduğundan boy iki gözde de aynıdır; öğrenci cetveli dik tutup bunu ölçer."""
    from PIL import Image
    dizi = np.asarray(Image.open(png).convert("RGB"))[..., 1]            # sağ göz resmi (yeşil kanal)
    px_mm = UB.DPI / 25.4
    sutun = dizi[:, int(dizi.shape[1] / 2 + x_cm * bilgi["mm_birim"] * px_mm)]
    koyu = np.flatnonzero(sutun < 85)
    if not len(koyu):
        return 0.0
    grup = np.split(koyu, np.flatnonzero(np.diff(koyu) > 2) + 1)          # alttan üste: alt kenar, ön üst kenar, arka üst kenar
    return (grup[-1][-1] - grup[-2][0] + 1) / px_mm if len(grup) > 1 else 0.0


def denetle(dogrula_dosyasi, html=None):
    """Bütün 3B sayfalarını denetler; dogrula_ortak.kontrol satırları yazar."""
    from dogrula_ortak import kontrol
    from talim import _esit_mi, _esitlikler, bilgi_denetle, bos_hesap, hesap_alani
    from sayfa_duzeni import ad as sayfa_adi, taslak_mi
    alan = {k: getattr(uc_cisim, k) for k in dir(uc_cisim) if k[0] != "_"}
    alan.update(hesap_alani(), pi=math.pi)
    h = lambda ifade: eval(ifade, dict(alan))
    uretec = os.path.dirname(os.path.abspath(dogrula_dosyasi))
    gorsel = os.path.join(os.path.dirname(uretec), "gorsel")
    with open(os.path.join(gorsel, "uc-boyut.json"), encoding="utf-8") as fp:
        bilgi = json.load(fp)
    uc_cisim.bagla()
    try:
        import sahneler_unite                 # ünitenin kendi 3B sahneleri
        moduller = (sahneler_unite, uc_cisim)
    except ImportError:
        moduller = (uc_cisim,)
    for no, v in oku(uretec).items():
        t = f"3B {sayfa_adi(html, no)}"
        kur = lambda ad, v=v: UB.yapi_kur(UB.tanim({"ad": ad, **{k: x for k, x in v["resimler"][ad].items() if k != "gercek"}}), moduller)
        alan["say"] = lambda ad, el, kur=kur: sum(k["el"] == el for k in kur(ad).kure)
        kullanilan = [k["resim"] for k in kartlar(v) if k["tur"] == "uc"]
        taslak_mi(t, v, kontrol)
        kontrol(f"{t}: her resim bir kartta {kullanilan}", sorted(kullanilan) == sorted(v["resimler"]))
        hap = sum(k["tur"] in HAP for k in kartlar(v))
        kontrol(f"{t}: {hap} hap bilgi kutusu (en çok 4)", hap <= 4)
        kontrol(f"{t}: köşe varsa alt satırlar ayrılmış", bool(v.get("kose")) <= bool(v.get("alt")))
        for ad, r in v["resimler"].items():
            b = bilgi[ad]
            kontrol(f"{t}: {ad} ayrıklığı {b['ayriklik_mm']:.2f} ≤ {AYRIKLIK_UST} mm", b["ayriklik_mm"] <= AYRIKLIK_UST + 1e-6)
            kontrol(f"{t}: {ad} çerçevesine sığıyor (taşma {b['tasma_mm']} mm)", b["tasma_mm"] == 0)
            if r.get("gercek"):
                y = kur(ad)
                kontrol(f"{t}: {ad} gerçek boyda (1 cm = 10 mm)", y.birim == "cm" and b["mm_birim"] == 10)
                for q in y.kutu:
                    x = q["p"][0] + q["w"][0] + q["u"][0] / 2
                    olcu, kenar = on_yuz_olc(os.path.join(gorsel, f"ana-{ad}.png"), b, x), q["v"][1] * 10
                    kontrol(f"{t}: basılan küpün boyu {olcu:.1f} mm, olması gereken {kenar:.1f} mm", abs(olcu - kenar) <= GERCEK_PAY)
        for k in kartlar(v):
            for metin, ifade in k.get("denetim", []):
                kontrol(f"{t}: “{metin}” = {ifade} ({h(ifade):.6g})", not bos_hesap(ifade) and metin in _duz_metin(k) and ayni_sayi(metin, h(ifade)))
            for e in _esitlikler(_duz_metin(k)):
                kontrol(f"{t}: işlem “{e}”", _esit_mi(e))
            for c in (c for r in k.get("tablo", {}).get("satirlar", []) for c in r if isinstance(c, dict)):
                m = c.get("bos") or c["deger"]
                bilgi_denetle(f"{t}: tablo “{m}”", c, lambda d, m=m: ayni_sayi(m, d), h, kontrol, html)
            for i, q in enumerate(k.get("sorular", []), 1):
                bilgi_denetle(f"{t}: {i}. soru {_cevap(q)}", q, lambda d, q=q: ayni_sayi(q["cevap"], d), h, kontrol, html)
        if html:
            s = re.search(rf'<section class="sayfa s{no}\b.*?</section>', html, re.S)
            kontrol(f"{t}: sayfada; gözlük notu ve her 3B resmin gözlüksüz eşi var", bool(s) and GOZLUK in s.group(0)
                    and all(f"ana-{a}.png" in s.group(0) and f"/duz-{a}.png" in s.group(0) for a in kullanilan))


# ------------------------------------------------------------------ stil (ortak stil.css'e dokunmadan)

STIL = """
.uc-ic { display: flex; flex-direction: column; gap: 2.3mm; }
main.uc-ic { justify-content: space-between; }
.uc-ic .bento.uc-satir { align-items: stretch; }
.uc-resim { position: relative; align-self: center; }
.uc-et { position: relative; height: 5mm; }
.uc-et span { position: absolute; top: .4mm; transform: translateX(-50%); white-space: nowrap; font-family: var(--baslik); font-weight: 800; font-size: 11pt; line-height: 1; }
.kart.ub.genis .ub-yan { justify-content: space-evenly; }
.uc-duz { display: flex; flex-direction: column; align-items: center; gap: .6mm; }
.uc-tablo { width: 100%; border-collapse: separate; border-spacing: 0; border: .35mm solid var(--obs); border-radius: 2mm; overflow: hidden; background: #fff; }
.uc-tablo th { background: var(--gol-a); font-size: 7.8pt; font-weight: 900; line-height: 1.1; padding: .8mm .6mm; }
.uc-tablo td { font-size: 9.5pt; font-weight: 800; text-align: center; padding: .75mm .5mm; border-top: .3mm solid var(--cizgi); white-space: nowrap; line-height: 1.15; }
.uc-tablo td:first-child, .uc-tablo th:first-child { text-align: left; padding-left: 1.4mm; }
.uc-tablo td + td, .uc-tablo th + th { border-left: .3mm solid var(--cizgi); }
.uc-tablo td.bos { background: var(--kirec); }
.uc-tablo .bosluk { display: inline-block; width: 8.4mm; height: 3.6mm; border-bottom: .3mm dotted var(--obs-2); margin-right: .8mm; font-style: normal; text-align: center; }
.uc-dene .uc-sorular { display: grid; grid-auto-flow: column; grid-auto-columns: minmax(0, 1fr); gap: 1mm 4mm; }
.kose-ic .uc-dene .uc-sorular { grid-auto-flow: row; gap: 1.5mm; margin-top: 1mm; } .kose-ic .uc-dene .soru-k { margin-top: 0; }
.kose-ic .uc-dene .soru-k > div { display: grid; grid-template-columns: 1fr 32mm; gap: 2.4mm; align-items: end; }
.kose-ic .uc-dene .ters-alan { position: absolute; right: 21mm; top: 2.4mm; margin: 0; padding: 0; border: 0; }
.uc-dene .n { white-space: nowrap; }
.uc-dene .yaz { height: 5.4mm; }
html.ogretmen .uc-tablo .bosluk > .ogr { left: 0; right: 0; }
html.fotokopi .uc-tablo th, html.fotokopi .uc-tablo td.bos { background: #fff; }
.uc-gri { display: none; } html.fotokopi .uc-renkli { display: none; } html.fotokopi .uc-gri { display: inline; }
"""
