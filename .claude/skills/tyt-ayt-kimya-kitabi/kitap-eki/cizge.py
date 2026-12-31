"""Çizge: soruların grafikleri (ORTAK EK). Json'daki veriden sınav kitapçığındaki gibi sade, iki renkli grafik çizer.

Neden veriden: grafik elle çizilirse sorunun sayılarıyla uyuşmayabilir. Burada eğri, kılavuz çizgileri ve sütunlar aynı sayılardan çıkar.
Renkler siyah ve kitabın tek vurgu rengidir (var(--sb-k)); siyah beyaz baskıda da ayırt edilir, çünkü ikinci eğri kesik çizilir.

  import cizge
  svg = cizge.cizge({"tur": "egri", …})

Ortak alanlar: en, boy (mm; varsayılan 80 × 48), x_ad, y_ad (birimle: "Zaman (s)"), x_ek ve y_ek (eksendeki sayılar: [10, 20] ya da
  [[10, "t_1"], …]), x_son, y_son (eksenin bittiği değer), izgara (true: değer okunacaksa ince kılavuz ağı), aciklama (resmi görmeyen için tek cümle),
  sifir (eksenlerin kesiştiği yerde "0"; eksende sayı varsa kendiliğinden yazılır, false kaldırır)
"tur": "egri"
  egriler: [{"nokta": [[0, 0], [10, 0.4]], "bicim": "yumusak" | "kirik", "stil": "vurgu" | "siyah" | "kesik", "ad": "X", "ad_yer": [12, 0.5]}]
  kilavuz: [[10, 0.4]]        noktadan iki eksene kesik çizgi
  noktalar: [[10, 0.4, "K"]]  işaretli ve adlı nokta; ad, eğriye değmesin diye yükselen eğride sola, ötekilerde sağa yazılır
  bolgeler: [[0, 5, "I"]]     dikey kesik çizgilerle ayrılmış bölge ve adı (ısınma eğrisi, enerji diyagramı)
"tur": "sutun"
  sutunlar: [["Fe", 56], ["Al", 27]]; deger_yaz: true → sayı sütunun üstünde yazar
Yazılarda alt ve üst simge: H_2O, Ca^{2+}, 10^{23}.
"""
from cizim import katla as KC
from cizim.temel import f

SIYAH, GRI, AG = "#1B1D26", "#586874", "#D5DEE2"
DOLU = "var(--obs)"              # ok ucu ve nokta: siyah beyaz nüsha #rrggbb yazılmış dolguları açık griye çevirir, bunlar koyu kalmalı
VURGU, ACIK = "var(--sb-k)", "var(--sb-a)"
YAZI = 2.95                      # eksen yazısı (mm): 8,4 punto


def _en(metin, boy=YAZI):
    return KC.genislik(metin, boy, "nunito")


def _yaz(metin, x, y, hiza="sol", boy=YAZI, renk=SIYAH, font="nunito"):
    return KC.yazi(str(metin), x, y, boy, renk, font, hiza)[0]


def _ek(liste):
    """[10, 20] ya da [[10, "t_1"]] → [(değer, yazı)]"""
    return [(x[0], str(x[1])) if isinstance(x, (list, tuple)) else (x, f"{x:g}".replace(".", ",").replace("-", "−")) for x in liste or []]


def _yumusak(p):
    """Noktalardan geçen ve aralarda dalgalanmayan eğri (tekdüze kübik, Fritsch–Carlson) → SVG yolu."""
    n = len(p)
    if n < 3:
        return "M" + " L".join(f"{f(x, 2)} {f(y, 2)}" for x, y in p)
    h = [p[i + 1][0] - p[i][0] for i in range(n - 1)]
    if min(h) <= 0:
        raise ValueError("grafik: eğri noktaları soldan sağa sıralı olmalı")
    d = [(p[i + 1][1] - p[i][1]) / h[i] for i in range(n - 1)]
    m = [d[0]] + [0 if d[i - 1] * d[i] <= 0 else 3 * (h[i - 1] + h[i]) / ((2 * h[i] + h[i - 1]) / d[i - 1] + (h[i] + 2 * h[i - 1]) / d[i]) for i in range(1, n - 1)] + [d[-1]]
    o = f"M{f(p[0][0], 2)} {f(p[0][1], 2)}"
    for i in range(n - 1):
        (x0, y0), (x1, y1) = p[i], p[i + 1]
        o += f" C{f(x0 + h[i] / 3, 2)} {f(y0 + m[i] * h[i] / 3, 2)} {f(x1 - h[i] / 3, 2)} {f(y1 - m[i + 1] * h[i] / 3, 2)} {f(x1, 2)} {f(y1, 2)}"
    return o


def _ok(x, y, yon):
    """Eksen ucundaki ok başı."""
    d = f"M{f(x, 2)} {f(y, 2)} l-2.4 -1 v2 Z" if yon == "x" else f"M{f(x, 2)} {f(y, 2)} l-1 2.4 h2 Z"
    return f'<path d="{d}" fill="{DOLU}"/>'


def _svg(en, boy, ic, v):
    ad = str(v.get("aciklama", "grafik")).replace('"', "'")
    return f'<svg class="cizge" viewBox="0 0 {f(en, 2)} {f(boy, 2)}" style="width:{f(en, 2)}mm;height:{f(boy, 2)}mm" role="img" aria-label="{ad}">{"".join(ic)}</svg>'


def cizge(v):
    return {"egri": _egri, "sutun": _sutun}[v.get("tur", "egri")](v)


def _sifirla(v, x_ek, y_ek):
    """Eksende sayı varsa başlangıç noktasına "0" yazılır; eğrinin sıfırdan başladığı görülsün."""
    return [(0, "0")] + y_ek if v.get("sifir", bool(x_ek or y_ek)) and not any(d == 0 for d, _ in x_ek + y_ek) else y_ek


def _alan(v, x_ek, y_ek, alt_satir):
    """Çizim alanı (sol, üst, sağ, alt) mm: eksen yazılarına yer bırakır."""
    en, boy = v.get("en", 80), v.get("boy", 48)
    sol = max([_en(t) for _, t in y_ek] + [0]) + 3.2
    ust = 6.5 if v.get("y_ad") else 2.4          # ok ucu ust − 2,6'da: eksen adının altına değmez
    alt = boy - (4.4 if alt_satir else 1.4) - (4.0 if v.get("x_ad") else 0)
    return en, boy, sol, ust, en - 2.6, alt


def _eksenler(v, en, sol, ust, sag, alt, alt_satir, boy):
    o = [f'<path d="M{f(sol, 2)} {f(ust - 1.2, 2)} V{f(alt, 2)} H{f(sag + 1, 2)}" fill="none" stroke="{SIYAH}" stroke-width=".42"/>', _ok(sol, ust - 2.6, "y"), _ok(sag + 2.4, alt, "x")]
    if v.get("y_ad"):
        o.append(_yaz(v["y_ad"], .2, 2.4, font="nunito9"))
    if v.get("x_ad"):
        o.append(_yaz(v["x_ad"], sag + 2.4, boy - .7, "sag", font="nunito9"))
    return o


def _egim(egriler, x, y):
    """Noktanın üstünde durduğu eğri orada yükseliyorsa artı."""
    en = (float("inf"), 0)
    for e in egriler:
        for (a, b), (c, d) in zip(e["nokta"], e["nokta"][1:]):
            if a <= x <= c and c > a:
                en = min(en, (abs(b + (d - b) * (x - a) / (c - a) - y), d - b))
    return en[1]


def _egri(v):
    x_ek, y_ek = _ek(v.get("x_ek")), _ek(v.get("y_ek"))
    tum = [p for e in v["egriler"] for p in e["nokta"]]
    x_son = v.get("x_son") or max([p[0] for p in tum] + [x for x, _ in x_ek]) * 1.06
    y_son = v.get("y_son") or max([p[1] for p in tum] + [y for y, _ in y_ek]) * 1.1
    y_ek = _sifirla(v, x_ek, y_ek)
    en, boy, sol, ust, sag, alt = _alan(v, x_ek, y_ek, bool(x_ek))
    X = lambda x: sol + (sag - sol) * x / x_son
    Y = lambda y: alt - (alt - ust) * y / y_son
    o = []
    if v.get("izgara"):
        o += [f'<path d="M{f(X(x), 2)} {f(ust, 2)} V{f(alt, 2)}" stroke="{AG}" stroke-width=".22"/>' for x, _ in x_ek if x]
        o += [f'<path d="M{f(sol, 2)} {f(Y(y), 2)} H{f(sag, 2)}" stroke="{AG}" stroke-width=".22"/>' for y, _ in y_ek if y]
    for a, b, ad in v.get("bolgeler", []):
        if b < x_son:
            o.append(f'<path d="M{f(X(b), 2)} {f(ust, 2)} V{f(alt, 2)}" stroke="{GRI}" stroke-width=".28" stroke-dasharray="1.2 1"/>')
        o.append(_yaz(ad, (X(a) + X(b)) / 2, ust + 2.6, "orta", renk=GRI))
    for x, y in v.get("kilavuz", []):
        o.append(f'<path d="M{f(sol, 2)} {f(Y(y), 2)} H{f(X(x), 2)} V{f(alt, 2)}" fill="none" stroke="{GRI}" stroke-width=".3" stroke-dasharray="1.2 1"/>')
    o += _eksenler(v, en, sol, ust, sag, alt, bool(x_ek), boy)
    for x, t in x_ek:
        o += [f'<path d="M{f(X(x), 2)} {f(alt, 2)} v1" stroke="{SIYAH}" stroke-width=".35"/>'] if x else []
        o.append(_yaz(t, X(x), alt + 3.9, "orta"))
    for y, t in y_ek:
        o += [f'<path d="M{f(sol - 1, 2)} {f(Y(y), 2)} h1" stroke="{SIYAH}" stroke-width=".35"/>'] if y else []
        o.append(_yaz(t, sol - 1.7, Y(y) + 1.02, "sag"))
    for i, e in enumerate(v["egriler"]):
        p = [(X(x), Y(y)) for x, y in e["nokta"]]
        yol = _yumusak(p) if e.get("bicim", "yumusak") == "yumusak" else "M" + " L".join(f"{f(x, 2)} {f(y, 2)}" for x, y in p)
        stil = e.get("stil", ("vurgu", "kesik", "siyah")[i % 3])
        renk = VURGU if stil == "vurgu" else SIYAH
        kesik = ' stroke-dasharray="2.2 1.2"' if stil == "kesik" else ""
        o.append(f'<path d="{yol}" fill="none" stroke="{renk}" stroke-width=".7" stroke-linecap="round" stroke-linejoin="round"{kesik}/>')
        if e.get("ad"):
            x, y = (X(e["ad_yer"][0]), Y(e["ad_yer"][1])) if e.get("ad_yer") else (p[-1][0] - .6, p[-1][1] - 1.6)
            o.append(_yaz(e["ad"], x, y, "sol" if e.get("ad_yer") else "sag", 3.3, renk, "nunito9"))
    for n in v.get("noktalar", []):
        x, y = X(n[0]), Y(n[1])
        o.append(f'<circle cx="{f(x, 2)}" cy="{f(y, 2)}" r="1.05" fill="{DOLU}"/>')
        if len(n) > 2:
            sol_yan = _egim(v["egriler"], n[0], n[1]) > 0
            o.append(_yaz(n[2], x - 1.3 if sol_yan else x + 1.3, y - 1.3, "sag" if sol_yan else "sol", font="nunito9"))
    return _svg(en, boy, o, v)


def _sutun(v):
    y_ek, s = _sifirla(v, [], _ek(v.get("y_ek"))), v["sutunlar"]
    y_son = v.get("y_son") or max(d for _, d in s) * 1.16
    en, boy, sol, ust, sag, alt = _alan(v, [], y_ek, True)
    Y = lambda y: alt - (alt - ust) * y / y_son
    adim = (sag - sol) / len(s)
    w, o = min(adim * .52, 11), []
    if v.get("izgara"):
        o += [f'<path d="M{f(sol, 2)} {f(Y(y), 2)} H{f(sag, 2)}" stroke="{AG}" stroke-width=".22"/>' for y, _ in y_ek if y]
    for i, (ad, d) in enumerate(s):
        x = sol + adim * (i + .5)
        o.append(f'<rect x="{f(x - w / 2, 2)}" y="{f(Y(d), 2)}" width="{f(w, 2)}" height="{f(alt - Y(d), 2)}" fill="{ACIK}" stroke="{VURGU}" stroke-width=".4"/>')
        if v.get("deger_yaz"):
            o.append(_yaz(f"{d:g}".replace(".", ","), x, Y(d) - 1.1, "orta"))
        o.append(_yaz(ad, x, alt + 3.9, "orta"))
    o += _eksenler(v, en, sol, ust, sag, alt, True, boy)
    for y, t in y_ek:
        o += [f'<path d="M{f(sol - 1, 2)} {f(Y(y), 2)} h1" stroke="{SIYAH}" stroke-width=".35"/>'] if y else []
        o.append(_yaz(t, sol - 1.7, Y(y) + 1.02, "sag"))
    return _svg(en, boy, o, v)
