# -*- coding: utf-8 -*-
"""Akıl haritası: kitabın içindeki kısa listeden çizilir. Ayrı çizim programı ve resim dosyası istemez.

    ::: harita Konunun haritası
    Abdestte Niyet Şart mı?
    1. Deliller
       - Âyet
    2. Görüşler
       - Hanefîler: sünnettir
    :::

Düz satır merkezdir (yazılmazsa bölümün başlığı), onun altında en çok iki düzey olur: dal ve madde.
PDF'te yazılar canlıdır, kitabın yazı tipiyle ve olabildiğince metnin puntosuyla basılır; kollar ve kutular altlarındaki
SVG'dedir. Word'e aynı çizimin resmi, e-kitaba ve web'e kutulu liste, TXT'ye düz liste girer.
"""
import html
import itertools
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from .satir import duz, duz_baslik

E = html.escape

SATIR = re.compile(r"^(\s*)(?:[-•]|(\d+)[.)])\s+(\S.*?)\s*$")
YASAK = re.compile(r"\[\^|\{\{|\{(?:lugat|ayet|kuran):")
BOY = re.compile(r"(\d+(?:[.,]\d+)?)\s*(mm|cm)")

# Ölçüler. Punto, madde yazısına (f) göredir; öbürleri düğümün kendi yazı boyuyla em. kitap.css'teki .hrt kuralları
# aynı puntoyu ve satır aralığını taşır, ikisi birlikte değişir.
PUNTO = {"k": 1.12, "d": 1.08, "m": 1.0}
DOLGU = {"k": (.85, .7, .9, .7), "d": (.4, .6, .42, .6), "m": (.1, .15, .24, .15)}   # üst, sağ, alt, sol
KOSE = {"k": .55, "d": .5}
DAL_CIZGI = .075
NO_CAP, NO_SOL, NO_ARA = 1.29, .5, .5     # numara dairesi: çapı, solundaki ve sağındaki boşluk
ARA_X = (1.8, 1.7)                        # merkez–dal, dal–madde (f ile em)
ARA_Y = (1.05, .28)                       # dallar arası, maddeler arası
KOL = (.26, .095)                         # ana kol: merkezde kalın, dalda ince
MADDE_CIZGI = .055
# Yazının en geniş satırı: merkez, dal, madde (kendi yazı boyuyla em). Bütün eşleşmeler denenir, en büyük yazıyı veren
# seçilir; bölünen her satır puanı biraz kırar (SATIR_PUANI), yazı zaten metin puntosundaysa en az bölünen kazanır.
GENISLIK = ((6.6, 5.4), (10, 9, 8, 7, 6), (26, 20, 17, 14, 12, 10, 8.5))
SATIR_PUANI = .008
EN_AZ = .86                               # yazı, metnin puntosunun bu kadarının altına inerse uyarılır (11 puntoda 9,5)
SAYFA = float("inf")                      # '| sayfa' yazılan boy
PX = .75                                  # WeasyPrint'in birimi (CSS pikseli) → punto
MM = 72 / 25.4


def oku(k, arg, icerik, no, kisim):
    """'::: harita Açıklama | 120mm' kutusunun içi → blok. Boy yazılmazsa harita kendi boyunca yer tutar; yazılırsa aralar
    açılarak o boya yayılır. 'sayfa' yazılırsa bir sayfada tek başına durur."""
    kok, dallar = [], []
    taban = madde = None
    for n, ham in enumerate(icerik, no + 1):
        s = ham.expandtabs(4)
        if not s.strip():
            continue
        m = SATIR.match(s)
        if m:
            girinti, sira, metin = len(m[1]), m[2] or "", m[3]
            if taban is None or girinti <= taban:
                taban, madde = girinti, None
                dallar.append({"no": sira, "metin": metin, "maddeler": []})
            elif madde is None or girinti <= madde:
                madde = girinti if madde is None else madde
                dallar[-1]["maddeler"].append(f"{sira}. {metin}" if sira else metin)
            else:
                k.hatalar.append(f"satır {n}: haritada merkezin altında iki düzey olur, dal ve madde; bu satır üçüncü düzeyde: {metin[:40]}")
        elif not dallar:
            kok.append(s.strip())
        elif s[0] == " ":  # üstteki satırın devamı
            son = dallar[-1]
            if son["maddeler"]:
                son["maddeler"][-1] += " " + s.strip()
            else:
                son["metin"] += " " + s.strip()
        else:
            k.hatalar.append(f"satır {n}: haritada dal ve madde '- ' ya da '1. ' ile başlar: {s.strip()[:40]}")
    if kisim == "acilis":
        k.hatalar.append(f"satır {no}: açılış sayfasında harita olmaz")
    if not dallar:
        k.hatalar.append(f"satır {no}: haritada dal yok ('- ' ile başlayan satırlar)")
    if not kok:
        bb = next((b for b in reversed(k.bloklar) if b["tur"] == "baslik" and b["seviye"] == 1), None)
        if bb:
            kok = [duz_baslik(bb["metin"], k)]
        else:
            k.hatalar.append(f"satır {no}: haritanın merkezi yok; listenin üstüne düz bir satır yazın")
    boy = None
    if len(arg) > 1:
        m = BOY.fullmatch(arg[1])
        if m:
            boy = float(m[1].replace(",", ".")) * (10 if m[2] == "cm" else 1)
        elif arg[1].lower() == "sayfa":
            boy = SAYFA
        else:
            k.hatalar.append(f"satır {no}: haritanın boyu anlaşılamadı: '{arg[1]}' ('120mm' ya da 'sayfa' yazın)")
    b = {"tur": "harita", "kisim": kisim, "satir": no, "aciklama": arg[0] if arg else "", "kok": " ".join(kok),
         "dallar": dallar, "boy": boy}
    b["ogeler"] = [m for _, _, m in duzeyler(b)]
    for x in b["ogeler"] + [b["aciklama"]]:
        if YASAK.search(x):
            k.hatalar.append(f"satır {no}: haritada dipnot, lügat, dizin ve âyet işareti olmaz; bunlar metindeki karşılığında durur: {x[:50]}")
    return b


def duzeyler(b):
    """Haritanın satırları okuma sırasıyla: (düzey, numara, metin); 0 merkez, 1 dal, 2 madde."""
    yield 0, "", b["kok"]
    for d in b["dallar"]:
        yield 1, d["no"], d["metin"]
        for m in d["maddeler"]:
            yield 2, "", m


def dokum(k, b):
    """Düz metin satırları (TXT ve Word'deki resmin açıklaması)."""
    return ["   " * duzey + (f"{no}. " if no else "- " if duzey else "") + duz(m, k) for duzey, no, m in duzeyler(b)]


def liste_html(y, b):
    """E-kitap ve web: küçük ekranda da okunsun diye resim değil, kutulu liste (epub.css, .hrt-…)."""
    sat = []
    for d in b["dallar"]:
        no = f'<span class="hrt-no">{E(d["no"])}</span> ' if d["no"] else ""
        alt = "".join(f"<li>{_yazi(y, m)}</li>" for m in d["maddeler"])
        sat.append(f'<li><p class="hrt-dal">{no}{_yazi(y, d["metin"])}</p>{f"<ul>{alt}</ul>" if alt else ""}</li>')
    ac = f'<figcaption>{y.ic(b["aciklama"])}</figcaption>' if b["aciklama"] else ""
    return f'<figure class="harita"><p class="hrt-kok">{_yazi(y, b["kok"])}</p><ul class="hrt-dallar">{"".join(sat)}</ul>{ac}</figure>'


def sayfa_html(y, b):
    """PDF: ölçülüp yerleştirilmiş harita (kitap.css, .hrt)."""
    ac = f'<figcaption>{y.ic(b["aciklama"])}</figcaption>' if b["aciklama"] else ""
    c, bicim = ciz(y, b), ""
    if b["boy"] == SAYFA:                                 # sayfayı doldurur, yanına yazı girmez; artan boy üste ve alta dağılır
        yuk = (y.d.icerik_yuk - 1) * MM
        bicim = f' style="box-sizing:border-box;height:{yuk:.1f}pt;margin:0;padding-top:{max(0, yuk - c["boy"] - 8 * MM) * .42:.1f}pt"'
    return f'<figure class="harita" id="hr{b["satir"]}"{bicim}>{c["html"]}{ac}</figure>'


# ---------- ölçme ve yerleştirme ----------
# Satır sonunda bölünmeyenler: izafet (Ehl-i sünnet), içinde çizgi olan kelime (el-Üm) ve soru eki (ibadet mi, şart mıdır)
IZAFET = re.compile(r"(\w-y?[iıuü])\s(?=\S)")
CIZGILI = re.compile(r"\S*\w-\w\S*")
SORU = re.compile(r"\s(?=m[iıuü](?:d[iıuü]r|yd[iıuü]|s[iıuü]n|y[iıuü][mz])?(?!\w))")


def _yazi(y, metin):
    """Satır içi işaretleri çözülmüş HTML."""
    parcalar = re.split(r"(<[^>]*>)", y.ic(metin))
    return "".join(p if i % 2 else CIZGILI.sub(r'<span class="bir">\g<0></span>', IZAFET.sub("\\1\u00a0", SORU.sub("\u00a0", p)))
                   for i, p in enumerate(parcalar))


def _anlamdan_bol(h):
    """Yazının noktalamadan ikiye bölünmüş hâlleri, [(sıra, HTML)]. İki nokta önce gelir ("Kolları:" / "Eserî, Eş'arî, Mâtürîdî"),
    sığmazsa öbürleri ("Âyet: yıkamayı emreder," / "niyeti anmaz"; "Mâtürîdî" / "(ö. 333/944)")."""
    return [(h[m.start() - 1] != ":", h[:m.start()] + "<br>" + h[m.end():]) for m in re.finditer(r"(?<=[,:;])\s(?=\S)|\s(?=\()", h)
            if h.rfind("<", 0, m.start()) <= h.rfind(">", 0, m.start())]


def _olc(y, istek, f):
    """istek: [(sınıf, HTML, kabın eni)] → [(satır sayısı, en uzun satır, boy)]. Ölçüler punto, f madde yazısının puntosu."""
    import weasyprint
    from weasyprint.formatting_structure.boxes import LineBox

    govde = "".join(f'<div class="{s}" id="hrt{i}" style="width:{en:.2f}pt">{h}</div>' for i, (s, h, en) in enumerate(istek))
    css = y.css() + ("@page olcum { size: 2000mm 100000mm; margin: 0; bleed: 0; marks: none;"
                     " @top-center { content: none; } @bottom-center { content: none; } }"
                     f".hrt {{ page: olcum; font-size: {f:.3f}pt; }} .hrt div {{ position: static; }}")
    belge = weasyprint.HTML(base_url=str(y.k.klasor), string=(
        f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><style>{css}</style></head>'
        f'<body><div class="hrt">{govde}</div></body></html>')).render()
    sonuc = {}
    for sayfa in belge.pages:
        for kutu in sayfa._page_box.descendants():
            kimlik = kutu.element.get("id") if kutu.element is not None else None
            if kimlik and kimlik.startswith("hrt") and kimlik not in sonuc:
                satirlar = [x for x in kutu.children if isinstance(x, LineBox)]
                sonuc[kimlik] = (len(satirlar), max((x.width for x in satirlar), default=0) * PX, kutu.height * PX)
    return [sonuc[f"hrt{i}"] for i in range(len(istek))]


def _kaplar(y, dugumler):
    """Her düğüm için denenen kap genişlikleri: [(kap, satır sayısı, en uzun satır, boy)], genişliğe göre sıralı, f=1.
    dugumler: [(sınıf, HTML, en geniş kap)]; kap ve sonuçlar f biriminde."""
    f0 = 10.0
    tek = _olc(y, [(s, h, 400 * f0) for s, h, _ in dugumler], f0)
    istek, yer = [], []
    for i, ((s, h, en), (_, uzun, _)) in enumerate(zip(dugumler, tek)):
        w = 2.5
        while w < min(uzun / f0, en):
            istek.append((s, h, w * f0))
            yer.append((i, w))
            w += .5
        if uzun / f0 > en:
            istek.append((s, h, en * f0))
            yer.append((i, en))
    sonuc = [[] for _ in dugumler]
    for (i, w), (n, uzun, boy) in zip(yer, _olc(y, istek, f0)):
        sonuc[i].append((w, n, uzun / f0, boy / f0))
    for i, (n, uzun, boy) in enumerate(tek):
        if uzun / f0 <= dugumler[i][2]:
            sonuc[i].append((uzun / f0 + .02, n, uzun / f0, boy / f0))
    return sonuc


def _sec(kaplar, en):
    """en genişliğine sığan en az satır; o satır sayısını veren en dar kap (satırlar birbirine yakın uzunlukta olur)."""
    sigan = [x for x in kaplar if x[0] <= en + 1e-6] or kaplar[:1]
    n = min(x[1] for x in sigan)
    return next(x for x in sigan if x[1] == n)


def _kutu_olcusu(sinif, uzun, boy, no=False):
    """Yazının ölçüsünden kutununki (f biriminde)."""
    p = PUNTO[sinif]
    ust, sag, alt, sol = (v * p for v in DOLGU[sinif])
    if no:
        sol, boy = (NO_SOL + NO_CAP + NO_ARA) * p, max(boy, NO_CAP * p)
    return uzun + sol + sag, boy + ust + alt


def _toplam(kok, dallar, fx=1.0, fy=1.0):
    """Yerleşimin eni ve boyu (f biriminde). kok: (en, boy); dallar: [((en, boy), [(en, boy), …]), …]"""
    en = kok[0] + ARA_X[0] * fx + max((d[0] for d, _ in dallar), default=0)
    en_madde = max((m[0] for _, ms in dallar for m in ms), default=0)
    if en_madde:
        en += ARA_X[1] * fx + en_madde
    boylar = [max(d[1], sum(m[1] for m in ms) + ARA_Y[1] * fy * max(0, len(ms) - 1)) for d, ms in dallar]
    return en, max(kok[1], sum(boylar) + ARA_Y[0] * fy * max(0, len(boylar) - 1)), boylar


def _kol(x0, y0, x3, y3, a, b):
    """Merkezden dala incelerek giden eğri kolun çevresi (SVG yolu)."""
    dx, n, ust, alt = x3 - x0, 28, [], []
    p = ((x0, y0), (x0 + dx * .52, y0), (x0 + dx * .5, y3), (x3, y3))
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        x, y = (sum(c * q[j] for c, q in zip((u ** 3, 3 * u * u * t, 3 * u * t * t, t ** 3), p)) for j in (0, 1))
        tx, ty = (sum(c * (p[z + 1][j] - p[z][j]) for z, c in enumerate((u * u, 2 * u * t, t * t))) for j in (0, 1))
        boy = (tx * tx + ty * ty) ** .5 or 1
        w = (a + (b - a) * t ** .8) / 2
        ust.append((x - ty / boy * w, y + tx / boy * w))
        alt.insert(0, (x + ty / boy * w, y - tx / boy * w))
    return "M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in ust + alt) + "Z"


def ciz(y, b):
    """Haritayı kitabın yazı alanına sığdırıp çizer → {"html", "en", "boy", "punto"} (hepsi punto). Sonuç blokta saklanır:
    kitap dizilirken birkaç kez basılır, Word de aynı çizimi kullanır."""
    d = y.d
    anahtar = (round(d.icerik_gen, 2), round(d.icerik_yuk, 2), d.punto, y.yt.metin, y.yt.arapca)
    if b.get("cizim", {}).get("anahtar") == anahtar:
        return b["cizim"]
    gen = d.icerik_gen * MM
    tavan = (d.icerik_yuk - 14) * MM                      # açıklama satırı ve boşluklar çıkınca kalan sayfa
    boy = min(b["boy"] * MM, tavan) if b["boy"] else tavan

    kok = ("k", _yazi(y, b["kok"]), GENISLIK[0][0] * PUNTO["k"])
    dallar = [("d", _yazi(y, x["metin"]), GENISLIK[1][0] * PUNTO["d"]) for x in b["dallar"]]
    maddeler = [[("m", _yazi(y, m), GENISLIK[2][0]) for m in x["maddeler"]] for x in b["dallar"]]
    nolar = [x["no"] for x in b["dallar"]]
    hepsi = [kok] + dallar + [m for ms in maddeler for m in ms]
    kaplar = _kaplar(y, hepsi)
    sira = iter(range(1 + len(dallar), len(hepsi)))
    madde_yer = [[next(sira) for _ in ms] for ms in maddeler]

    def kutular(s):
        return (_kutu_olcusu("k", *s[0][2:]),
                [(_kutu_olcusu("d", *s[1 + i][2:], no), [_kutu_olcusu("m", *s[j][2:]) for j in madde_yer[i]]) for i, no in enumerate(nolar)])

    en_iyi, en_az = None, None
    for enler in itertools.product(*GENISLIK):
        s = [_sec(x, en * PUNTO[hepsi[i][0]]) for i, x in enumerate(kaplar) for en in [enler["kdm".index(hepsi[i][0])]]]
        w, h, _ = _toplam(*kutular(s))
        satir = sum(x[1] for x in s)
        en_az = satir if en_az is None else en_az            # ilk deneme en geniş satırlarla
        f = min(gen / w, boy / h, d.punto)
        puan = f * (1 - SATIR_PUANI * (satir - en_az))
        if en_iyi is None or puan > en_iyi[0] * 1.002:
            en_iyi = (puan, f, s)
    _, f, s = en_iyi
    f *= .995

    # Seçilen puntoda ve kapta, basılacağı gibi bir kez daha ölçülür: satırlar kitapta da aynı yerden bölünür.
    kap = [max(x[0], x[2] + .02) for x in s]
    sutun = {t: max((e for x, e in zip(hepsi, kap) if x[0] == t), default=0) for t in "dm"}
    aday = [(i, sira, h) for i, x in enumerate(s) if i and x[1] == 2 for sira, h in _anlamdan_bol(hepsi[i][1])]
    bolunen = {}
    for (i, sira, h), (n, uzun, _) in zip(aday, _olc(y, [(hepsi[i][0], h, sutun[hepsi[i][0]] * f) for i, _, h in aday], f) if aday else []):
        if n == 2 and uzun <= sutun[hepsi[i][0]] * f and (sira, uzun) < bolunen.get(i, (9,))[:2]:
            bolunen[i] = sira, uzun, h
    for i, (_, uzun, h) in bolunen.items():
        hepsi[i], kap[i] = (hepsi[i][0], h, 0), uzun / f + .02
    s = [(en, n, uzun / f, h / f) for en, (n, uzun, h) in zip(kap, _olc(y, [(x[0], x[1], en * f) for x, en in zip(hepsi, kap)], f))]
    kk, dd = kutular(s)
    fx = fy = 1.0
    while fx < 1.9 and _toplam(kk, dd, fx + .04)[0] * f <= gen * .995:
        fx += .04
    while b["boy"] and fy < 3 and _toplam(kk, dd, fx, fy + .04)[1] * f <= boy * .995:
        fy += .04
    w, h, dal_boy = _toplam(kk, dd, fx, fy)

    renk = _renk(y.k.meta)
    x0 = (gen / f - w) / 2                                # artan en iki yana eşit kalır
    x1 = x0 + kk[0] + ARA_X[0] * fx
    x2 = x1 + max((q[0] for q, _ in dd), default=0) + ARA_X[1] * fx
    kollar, kutu_svg, yazilar = [], [], []

    def yaz(sinif, x, ust, en, ic):
        yazilar.append(f'<div class="{sinif}" style="left:{x * f:.2f}pt;top:{ust * f:.2f}pt;width:{en * f:.2f}pt">{ic}</div>')

    def yuvarlak(sinif, x, ust, en, boy_, ek):
        kutu_svg.append(f'<rect x="{x * f:.2f}" y="{ust * f:.2f}" width="{en * f:.2f}" height="{boy_ * f:.2f}" '
                        f'rx="{KOSE[sinif] * PUNTO[sinif] * f:.2f}" {ek}/>')

    # merkez
    cx, cy = x0 + kk[0] / 2, h / 2
    yuvarlak("k", x0, cy - kk[1] / 2, *kk, f'fill="{renk}"')
    yaz("k", cx - s[0][0] / 2, cy - kk[1] / 2 + DOLGU["k"][0] * PUNTO["k"], s[0][0], kok[1])
    ust = (h - sum(dal_boy) - ARA_Y[0] * fy * max(0, len(dd) - 1)) / 2
    for i, ((dk, mk), blok_boy) in enumerate(zip(dd, dal_boy)):
        orta, p = ust + blok_boy / 2, PUNTO["d"]
        # dal: ince çerçeveli kutu, içinde (varsa) numara dairesi ve yazı
        c = DAL_CIZGI * p
        yuvarlak("d", x1 + c / 2, orta - dk[1] / 2 + c / 2, dk[0] - c, dk[1] - c, f'fill="none" stroke="{renk}" stroke-width="{c * f:.2f}"')
        kollar.append(f'<path d="{_kol(cx * f, cy * f, (x1 + c / 2) * f, orta * f, KOL[0] * f, KOL[1] * f)}" fill="{renk}"/>')
        kay = (DOLGU["d"][0] - DOLGU["d"][2]) * p / 2        # üst ve alt dolgu eşit değil: yazı kutunun ortasından bu kadar yukarıda
        sol = x1 + DOLGU["d"][3] * p
        if nolar[i]:
            r = NO_CAP * p / 2
            sol = x1 + (NO_SOL + NO_CAP + NO_ARA) * p
            kutu_svg.append(f'<circle cx="{(x1 + NO_SOL * p + r) * f:.2f}" cy="{(orta + kay) * f:.2f}" r="{r * f:.2f}" fill="{renk}"/>')
            yaz("n", x1 + NO_SOL * p, orta + kay - r, 2 * r, E(nolar[i]))
        yaz("d", sol, orta + kay - s[1 + i][3] / 2, s[1 + i][0], hepsi[1 + i][1])
        # maddeler: yazının altından geçen çizgi eğriyle dala bağlanır
        yer = orta - (sum(m[1] for m in mk) + ARA_Y[1] * fy * max(0, len(mk) - 1)) / 2
        for j, m in zip(madde_yer[i], mk):
            ax, alt = x1 + dk[0], yer + m[1] - MADDE_CIZGI / 2
            bk = (x2 - ax) / 2
            kollar.append(f'<path d="M{ax * f:.2f} {orta * f:.2f}C{(ax + bk) * f:.2f} {orta * f:.2f} {(x2 - bk) * f:.2f} {alt * f:.2f} '
                          f'{x2 * f:.2f} {alt * f:.2f}H{(x2 + m[0]) * f:.2f}" fill="none" stroke="{renk}" '
                          f'stroke-width="{MADDE_CIZGI * f:.2f}" stroke-linecap="round"/>')
            yaz("m", x2 + DOLGU["m"][3], yer + DOLGU["m"][0], s[j][0], hepsi[j][1])
            yer += m[1] + ARA_Y[1] * fy
        ust += blok_boy + ARA_Y[0] * fy
    olcu = f'width="{gen:.2f}pt" height="{h * f:.2f}pt" viewBox="0 0 {gen:.2f} {h * f:.2f}"'
    b["cizim"] = {"anahtar": anahtar, "en": gen, "boy": h * f, "punto": f, "html": (
        f'<div class="hrt" style="width:{gen:.2f}pt;height:{h * f:.2f}pt;font-size:{f:.3f}pt">'
        f'<svg xmlns="http://www.w3.org/2000/svg" {olcu}>{"".join(kollar)}{"".join(kutu_svg)}</svg>{"".join(yazilar)}</div>')}
    return b["cizim"]


def _renk(m):
    return (m.get("vurgu_rengi") or "#1F4E5F") if str(m.get("renk", "siyah")).lower() == "renkli" else "#000"


def _sayi(x):
    return f"{x:.1f}".rstrip("0").rstrip(".").replace(".", ",")


def _kalan_yer(belge, b):
    """Önündeki yazının sayfasına sığmayıp sonraki sayfanın başına geçen harita → (o sayfanın sırası, orada çizime kalan boy, mm).
    Sayfanın başında değilse ya da sayfa bilerek değişmişse (bölüm başı, [sayfa]) → (0, 0)."""
    def ozellik(kutu, ad):
        return kutu.element.get(ad) if kutu.element is not None else None

    kimlik = f"hr{b['satir']}"
    i = next((i for i, s in enumerate(belge.pages) if kimlik in s.anchors), 0)
    if not i:
        return 0, 0
    ust = next(x for x in belge.pages[i]._page_box.descendants() if any(ozellik(c, "id") == kimlik for c in getattr(x, "children", ())))
    sekil, sayfa = ust.children[0], belge.pages[i - 1]._page_box
    onceki = next((x for x in sayfa.descendants() if x.element is ust.element and x.children), None)
    if not onceki or ozellik(sekil, "id") != kimlik or ozellik(onceki.children[-1], "class") == "sayfa-sonu":
        return 0, 0
    son = onceki.children[-1]
    dipnot = sum(x.margin_height() for x in sayfa.children if type(x).__name__ == "FootnoteAreaBox")
    yer = sayfa.content_box_y() + sayfa.height - dipnot - son.border_box_y() - son.border_height() - max(son.margin_bottom, sekil.margin_top)
    return i, int(((yer - sekil.height) * PX + b["cizim"]["boy"]) / MM)


def notlar(y, belge):
    """Yazısı küçük kalan haritalar (en uzun maddesiyle) ve önünde boşluk bırakıp sonraki sayfaya geçenler (o boşluğa sığacağı boyla)."""
    out, d = [], y.d
    for b in (x for x in y.k.bloklar if x["tur"] == "harita"):
        c = ciz(y, b)
        if c["punto"] < d.punto * EN_AZ:
            uzun = max((duz(x, y.k) for x in b["ogeler"][1:]), key=len, default="")
            out.append(f"satır {b['satir']}: haritanın yazısı {_sayi(c['punto'])} puntoya indi (metin {_sayi(d.punto)} punto). Maddeleri "
                       f"kısaltın ya da haritayı ikiye bölün; en uzunu {len(uzun)} harf: {uzun}")
        sayfa, kalan = _kalan_yer(belge, b) if b["boy"] != SAYFA else (0, 0)
        if kalan >= 40:
            punto = ciz(y, {**b, "boy": kalan, "cizim": {}})["punto"]
            out.append(f"satır {b['satir']}: harita PDF'in {sayfa}. sayfasının kalanına sığmadı, sonraki sayfaya geçti. " + (
                f"Boyunu '| {kalan}mm' yazarsanız oraya sığar, yazısı {_sayi(punto)} punto olur" if punto >= d.punto * .75 else
                f"Oraya sığması için yazısı {_sayi(punto)} puntoya inmeli: maddeleri azaltın ya da haritayı sonraki paragrafın ardına alın"))
    return out


def resim(k, yt, d, b, dpi=400):
    """Word için haritanın resmi: (PNG, eni mm). pdftoppm yoksa ya da çizilemezse None."""
    if not shutil.which("pdftoppm"):
        return None
    import weasyprint

    from .pdf import HtmlYazar
    y = HtmlYazar(k, yt, d)
    c = ciz(y, b)
    css = y.css() + (f"@page resim {{ size: {c['en']:.2f}pt {c['boy']:.2f}pt; margin: 0; bleed: 0; marks: none;"
                     " @top-center { content: none; } @bottom-center { content: none; } } .hrt { page: resim; }")
    with tempfile.TemporaryDirectory() as td:
        pdf, png = Path(td) / "h.pdf", Path(td) / "h"
        weasyprint.HTML(base_url=str(k.klasor), string=(
            f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><style>{css}</style></head><body>{c["html"]}</body></html>')).write_pdf(str(pdf))
        r = subprocess.run(["pdftoppm", "-r", str(dpi), "-png", "-singlefile", str(pdf), str(png)], capture_output=True)
        dosya = png.with_suffix(".png")
        return (dosya.read_bytes(), c["en"] / MM) if r.returncode == 0 and dosya.exists() else None


# ---------- denetim ----------
def _sade(s):
    s = re.sub(r"^\s*\d+[.)]\s+", "", s)                    # '## 1. Mezhep Nedir?' ile '1. Mezhep Nedir?' dalı aynı addır
    return re.sub(r"[\W_]+", "", s.replace("İ", "i").replace("I", "ı").lower())


def denetle(k):
    """Dalları bölümün ara başlıklarından alınmış haritada adı değişmiş, atlanmış ya da sırası kaymış başlık var mı? İzah da
    dal olabilir ('İzah' ya da kendi başlığıyla); haritadan önceki başlık ve izah haritada bulunmak zorunda değildir."""
    from .kaynak import bolumler
    out = []
    for bol in bolumler(k):
        basliklar = [x for x in bol["bloklar"] if x["tur"] == "izah_bas" or x["tur"] == "baslik" and x["seviye"] == 2]
        yer = {}
        for i, x in enumerate(basliklar):
            for ad in ("İzah", x["baslik"]) if x["tur"] == "izah_bas" else (x["metin"],):
                yer.setdefault(_sade(duz_baslik(ad, k)), i)
        for b in (x for x in bol["bloklar"] if x["tur"] == "harita"):
            dallar = [duz(x["metin"], k) for x in b["dallar"]]
            eslesen = [yer[_sade(x)] for x in dallar if _sade(x) in yer]
            if len(eslesen) * 2 < len(dallar) or not eslesen:   # dalları başlıklardan alınmamış harita
                continue
            on = f"satır {b['satir']}: haritada "
            out += [on + f"'{x}' dalı var, bölümde bu adla ara başlık yok" for x in dallar if _sade(x) not in yer]
            if eslesen != sorted(eslesen):
                out.append(on + "dalların sırası bölümdeki ara başlıklarınkinden farklı")
            out += [on + f"'{duz_baslik(x['metin'], k)}' ara başlığı yok" for i, x in enumerate(basliklar)
                    if min(eslesen) < i < max(eslesen) and i not in eslesen and x["tur"] == "baslik" and x["satir"] > b["satir"]]
    return out
