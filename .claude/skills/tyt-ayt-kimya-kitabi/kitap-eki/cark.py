"""Çark: kes, çevir yaprağı (ORTAK EK; bütün kitaplar: 9, 10, TYT, AYT). Usturlap süslemeli iki kâğıt disk, çatal çiviyle birleşir.

Ön yüz ELEMENT ÇARKI (Z 1–20): elementi tepeye getir; numara, simge, ad, elektron dizilimi, yaygın iyon, periyot, grup okunur.
Arka yüz MOL ÇARKI (n = m / M): kütle ile mol kütlesini hizala, kırmızı ok molü gösterir. Kitaba göre:

    kitap   ön yüz                                          arka yüz
    9       element çarkı, katman dizilimi (2·8·1)          sade yüz: ad, sınıf, iyon kuralı (halka yarık yoktur)
    10 TYT  element çarkı, katman dizilimi                  mol çarkı
    AYT     element çarkı, orbital dizilimi ([Ne] 3s² 3p⁴)  mol çarkı

Kurulum (ünitenin uretec/kur.py dosyası):
    import cark
    cark.bagla(u)                    # kitap meta "sinif" alanından okunur; başkası için cark.bagla(u, kitap="AYT")

Şablon (uretec/sablon.html):
    <head> … {{cark-stil}} … </head>
    <section class="sayfa s17 cark-sayfa">{{zemin}}{{cark-hud|17}}{{cini}}{{cark-on}}{{alt|17}}</section>
    <section class="sayfa s18 cark-sayfa">{{zemin}}{{cark-hud|18}}{{cini}}{{cark-arka}}{{alt|18}}</section>
  Ön yüz TEK (sağ) sayfadır, arka yüz onun hemen ardındaki çift sayfa. Yaprak kesileceği için kitabın sonuna konur.

Denetim (uretec/dogrula.py):
    import cark
    cark.denetle(html)               # veri, pencereye sığma, ölçek açıları, 2000 rastgele (m, M), köprüler, ayna yerleşim
Benzetim (diskler basılan PDF'ten kesilir, birleştirilir, döndürülür): python3 yerel-ortak/cark.py unite.pdf 17 <hedef klasör>

Diskler
  P (büyük, R 75,5 mm, "anakap")  ön yüz: 20 elementin verisi + kenar halkası (Z · simge · ad)
                                   arka yüz: dış logaritmik ölçek (m ve n) + kullanım ve çözümlü örnek
                                   halka yarık r 48–55 mm (3 ince köprü): arkadan Q'nun M ölçeği görünür
  Q (küçük, R 58 mm + kürsü)       ön yüz: kürsü penceresi (Z, simge, ad) + pencere A (dizilim, iyon) + pencere B (periyot, grup)
                                   arka yüz: iç logaritmik ölçek (M) + kırmızı ok (n)
Kullanım: kürsüden tut (Q sabit), büyük diski (P) çevir. Ön yüzde seçili element, arka yüzde sonuç (n) hep tepededir.

Açılar: "tepeden saat yönünde" derece, o yüze bakan kişiye göre. Arka yüz ön yüzün aynasıdır: x → −x (uzun kenardan çevirme).
Ölçek: θ(x) = 360° · log10(x), x ∈ [1, 10). İki ölçek de arkadan bakana göre saat yönünde artar.
"""
import math
import os
import re

from cizim import katla as KC
from cizim.temel import f, selcuklu_yildizi, cizgi_d

PT = 0.3528
ORBITAL_BOY = 2.5           # AYT: [Ne]3s²3p⁴ yazısının boyu (mm)
# ------------------------------------------------------------------ ölçüler (mm)
R_P, R_Q = 75.5, 58.0
LIMB = (61.6, 74.0)            # P kenar halkası içerik bandı (kürsü penceresi bunun içinde)
KURSU_P = (61.6, 74.2, 8.6)    # kürsü penceresi: r1, r2, ± yarım açı (kiriş kenarlı)
BANT_A = (30.2, 46.0, 8.0)     # pencere A (doğu): dizilim + iyon (en geniş yazı: AYT’de [Ne]3s²3p⁴)
BANT_B = (15.0, 27.8, 8.0)     # pencere B (batı): periyot + grup
KART_YARI = 8.8                # P'deki kartların yarım açısı (komşu kart 18° ötede)
YARIK = (48.0, 55.0)           # P'deki halka yarık
KOPRU_MANTIS = (1.3, 2.6, 6.6) # köprülerin arka yüz ölçeğindeki yeri (m)
KOPRU_EN = 2.0                 # mm
ADIM = 18.0                    # element başına açı
# sayfa yerleşimi (s1 ön; s2 arka = ayna, uzun kenardan çevirme)
P_ON, Q_ON, Q_DONUS = (85.5, 89.5), (142.0, 223.0), 35.0
P_ARKA, Q_ARKA = (210 - P_ON[0], P_ON[1]), (210 - Q_ON[0], Q_ON[1])

# kitap: diskte yazan ad, arka yüz (mol | ad), dizilim biçimi
KITAP = {"9": dict(ad="9. sınıf", arka="ad", orbital=False), "10": dict(ad="10. sınıf", arka="mol", orbital=False),
         "TYT": dict(ad="TYT", arka="mol", orbital=False), "AYT": dict(ad="AYT", arka="mol", orbital=True)}

# ------------------------------------------------------------------ renkler (Van tokenları; tema eşlemesi karma palete çevirir)
OBS, OBS2, SOLUK, KAR, KIREC, CIZGI = "#1B1D26", "#343947", "#56636E", "#FBFDFD", "#FFFDF7", "#CFDCE0"
GOL, GOLK, GOLA, GOLAA, DERIN = "#13A3A6", "#0A6C74", "#DCF3F1", "#EEF9F8", "#0E4C5A"
KEH, KEHK, KEHA = "#F0A21A", "#8C5500", "#FFF0CF"
MER, MERK, MERA = "#E2533D", "#A12817", "#FDE7E1"
KOB, KOBK, KOBA = "#2B50B5", "#1B3584", "#E6ECFB"
ALTIN, ALTINK, ALTINA, LAJ = "#C9952B", "#8A6212", "#F6E7BF", "#1D3A8A"
ERG, ZUM, GUM, GUMK, GUMA = "#7B3F8C", "#1F8A5B", "#A3B3BE", "#586874", "#EDF2F5"
BALOO, NUN = "'Baloo Bhaijaan 2'", "Nunito"
SINIF_RENK = {"metal": (KEHA, KEHK), "ametal": (GOLA, GOLK), "yari": (KOBA, KOBK), "soy": (MERA, MERK)}
SINIF_AD = {"metal": "metal", "ametal": "ametal", "yari": "yarı metal", "soy": "soy gaz"}

# ------------------------------------------------------------------ veri
# (Z, simge, ad, sınıf, periyot, grup). Yaygın iyon kuralı: 1, 2 ve 13. grup metalleri e⁻ verir (+); 15–17. grup ametalleri
# e⁻ alır (−); H hem H⁺ hem H⁻ (hidrür); soy gaz iyon oluşturmaz. C, Si ve B için iyon değil, kovalent bağ sayısı yazılır
# (C ve Si 4, B 3): C⁴⁻ (karbür) yalnız birkaç bileşikte görülür.
ELEMENT = """1 H Hidrojen ametal 1 1|2 He Helyum soy 1 18|3 Li Lityum metal 2 1|4 Be Berilyum metal 2 2|5 B Bor yari 2 13|6 C Karbon ametal 2 14
7 N Azot ametal 2 15|8 O Oksijen ametal 2 16|9 F Flor ametal 2 17|10 Ne Neon soy 2 18|11 Na Sodyum metal 3 1|12 Mg Magnezyum metal 3 2
13 Al Alüminyum metal 3 13|14 Si Silisyum yari 3 14|15 P Fosfor ametal 3 15|16 S Kükürt ametal 3 16|17 Cl Klor ametal 3 17|18 Ar Argon soy 3 18
19 K Potasyum metal 4 1|20 Ca Kalsiyum metal 4 2"""
IYON = {"H": [("H", "+"), ("H", "−")], "He": "yok", "Li": [("Li", "+")], "Be": [("Be", "2+")], "B": "bag3", "C": "bag4",
        "N": [("N", "3−")], "O": [("O", "2−")], "F": [("F", "−")], "Ne": "yok", "Na": [("Na", "+")], "Mg": [("Mg", "2+")],
        "Al": [("Al", "3+")], "Si": "bag4", "P": [("P", "3−")], "S": [("S", "2−")], "Cl": [("Cl", "−")], "Ar": "yok",
        "K": [("K", "+")], "Ca": [("Ca", "2+")]}


def katmanlar(z):
    """Z ≤ 20 için katman dizilimi (2, 8, 8, 2 kuralı)."""
    k, kalan = [], z
    for kap in (2, 8, 8, 2):
        k.append(min(kap, kalan))
        kalan -= k[-1]
        if not kalan:
            break
    assert kalan == 0
    return k


def orbitaller(z):
    """Z ≤ 20 için soy gaz kısaltmalı orbital dizilimi: 16 → "[Ne]3s^{2}3p^{4}" (katla.genislik yazımı)."""
    cekirdek, kalan = max(((n, ad) for n, ad in ((0, ""), (2, "[He]"), (10, "[Ne]"), (18, "[Ar]")) if n < z), key=lambda q: q[0])[::-1]
    kalan = z - kalan
    alt = {"": ["1s"], "[He]": ["2s", "2p"], "[Ne]": ["3s", "3p"], "[Ar]": ["4s"]}[cekirdek]
    o = cekirdek
    for a in alt:
        n = min(kalan, 2 if a[1] == "s" else 6)
        if n:
            o += f"{a}^{{{n}}}"
        kalan -= n
    assert kalan == 0
    return o


def veri():
    out = []
    for satir in ELEMENT.replace("\n", "|").split("|"):
        z, sembol, ad, sinif, p, g = satir.split()
        z = int(z)
        out.append({"z": z, "sembol": sembol, "ad": ad, "periyot": int(p), "grup": int(g), "dizilim": katmanlar(z), "orbital": orbitaller(z),
                    "sinif": sinif, "iyon": IYON[sembol]})
    return out


def iyon_metin(iyon):
    """Düz metin (denetim ve önizleme için)."""
    if iyon == "yok":
        return "yok"
    if isinstance(iyon, str):
        return iyon[-1] + " bağ"
    return " · ".join(b + y for b, y in iyon)


# ------------------------------------------------------------------ geometri yardımcıları
def kut(r, a):
    """tepeden saat yönünde a derece, r yarıçap → (x, y) (SVG, y aşağı)."""
    t = math.radians(a)
    return (r * math.sin(t), -r * math.cos(t))


def p2(p):
    return f"{f(p[0], 2)} {f(p[1], 2)}"


def dilim_d(r1, r2, a1, a2, kiris=False):
    """Halka dilimi (a1 → a2 saat yönünde). kiris=True: iç/dış kenar düz (maketle kesmek kolay)."""
    if kiris:
        return f"M{p2(kut(r2, a1))} L{p2(kut(r2, a2))} L{p2(kut(r1, a2))} L{p2(kut(r1, a1))} Z"
    buyuk = 1 if (a2 - a1) % 360 > 180 else 0
    return (f"M{p2(kut(r2, a1))} A{f(r2, 2)} {f(r2, 2)} 0 {buyuk} 1 {p2(kut(r2, a2))} L{p2(kut(r1, a2))} "
            f"A{f(r1, 2)} {f(r1, 2)} 0 {buyuk} 0 {p2(kut(r1, a1))} Z")


def daire(r, renk="none", cizgi=None, en=0.3, ek=""):
    c = f' stroke="{cizgi}" stroke-width="{f(en, 2)}"' if cizgi else ""
    return f'<circle r="{f(r, 2)}" fill="{renk}"{c}{ek}/>'


def yazi(x, y, metin, pt, w=800, aile=NUN, renk=OBS, hiza="middle", ek=""):
    return (f'<text x="{f(x, 2)}" y="{f(y, 2)}" font-family="{aile}" font-weight="{w}" font-size="{f(pt * PT, 3)}" '
            f'fill="{renk}" text-anchor="{hiza}"{ek}>{metin}</text>')


def ust_tspan(ust, pt, yuk=None):
    """üst simge: küçük punto, yukarı kaydırılmış; ardından taban çizgisine dönülür."""
    dy = yuk if yuk is not None else pt * PT * .42
    return f'<tspan dy="{f(-dy, 2)}" font-size="{f(pt * PT * .62, 3)}">{ust}</tspan><tspan dy="{f(dy, 2)}"> </tspan>'


def iyon_svg(iyon, pt):
    if iyon == "yok":
        return "yok"
    if isinstance(iyon, str):
        return f"{iyon[-1]} bağ"
    parca = []
    for i, (b, y) in enumerate(iyon):
        parca.append(("  ·  " if i else "") + b + ust_tspan(y, pt))
    return "".join(parca).rstrip()


def yay_yolu(kimlik, r, a_orta, alt=False, aci=150):
    """Yazı yolu: üst yayda soldan sağa (saat yönü), alt yayda soldan sağa (saat yönünün tersi)."""
    if not alt:
        a1, a2 = a_orta - aci / 2, a_orta + aci / 2
        return f'<path id="{kimlik}" d="M{p2(kut(r, a1))} A{f(r)} {f(r)} 0 0 1 {p2(kut(r, a2))}" fill="none"/>'
    a1, a2 = a_orta + aci / 2, a_orta - aci / 2
    return f'<path id="{kimlik}" d="M{p2(kut(r, a1))} A{f(r)} {f(r)} 0 0 0 {p2(kut(r, a2))}" fill="none"/>'


def yay_yazi(kimlik, metin, pt, w=800, aile=NUN, renk=OBS, harf=0):
    ls = f' letter-spacing="{f(harf, 2)}"' if harf else ""
    return (f'<text font-family="{aile}" font-weight="{w}" font-size="{f(pt * PT, 3)}" fill="{renk}"{ls}>'
            f'<textPath href="#{kimlik}" startOffset="50%" text-anchor="middle">{metin}</textPath></text>')


def theta(x):
    """logaritmik ölçek açısı (derece), x mantis [1, 10)."""
    return 360.0 * math.log10(x)


def kopru_acilari_arka():
    return [theta(m) for m in KOPRU_MANTIS]


def kopru_acilari_on():
    return [(-a) % 360 for a in kopru_acilari_arka()]


def yarik_dilimleri(on=True):
    """yarığın köprüler arası parçaları: [(a1, a2)] saat yönünde (o yüzün açılarıyla)."""
    kop = sorted(kopru_acilari_on() if on else kopru_acilari_arka())
    yari = math.degrees(KOPRU_EN / 2 / ((YARIK[0] + YARIK[1]) / 2))
    out = []
    for i, a in enumerate(kop):
        b = kop[(i + 1) % len(kop)] + (360 if i == len(kop) - 1 else 0)
        out.append((a + yari, b - yari))
    return out


# ------------------------------------------------------------------ Q'nun dış çizgisi (daire + kürsü)
def kursu_noktalari():
    """sağ yarı (tepe çerçevesinde), tabandan tepeye; sol yarı ayna."""
    return [(16.0, -55.75), (14.6, -62.0), (16.9, -66.2), (16.4, -70.6), (13.6, -75.4), (9.0, -78.2), (4.6, -78.6),
            (3.0, -80.6), (0.0, -82.2)]


def q_dis_d():
    sag = kursu_noktalari()
    a1 = math.degrees(math.atan2(16.0, 55.75))
    yol = f"M{p2(kut(R_Q, a1))} A{f(R_Q)} {f(R_Q)} 0 1 1 {p2(kut(R_Q, 360 - a1))} "
    sol_yukari = [(-x, y) for x, y in sag[:-1]]           # sol taban → tepe
    sag_asagi = list(reversed(sag[:-1]))                   # tepe → sağ taban
    nok = sol_yukari[1:] + [sag[-1]] + sag_asagi
    return yol + "L" + " L".join(p2(p) for p in nok) + " Z"


def q_dis_noktalar(n=240):
    """simülasyon maskesi için çokgen (yerel, tepe çerçevesi)."""
    sag = kursu_noktalari()
    a1 = math.degrees(math.atan2(16.0, 55.75))
    pts = [kut(R_Q, a1 + (360 - 2 * a1) * i / n) for i in range(n + 1)]
    pts += [(-x, y) for x, y in sag[1:]] + list(reversed(sag[1:-1]))
    return pts


def pencereler():
    """Q ön yüzündeki delikler (yerel, kiriş kenarlı dörtgenler): ad → (r1, r2, a_orta, yarım açı)."""
    return {"kursu": (KURSU_P[0], KURSU_P[1], 0.0, KURSU_P[2]), "A": (BANT_A[0], BANT_A[1], 90.0, BANT_A[2]),
            "B": (BANT_B[0], BANT_B[1], 270.0, BANT_B[2])}


def pencere_kose(r1, r2, a, y):
    return [kut(r2, a - y), kut(r2, a + y), kut(r1, a + y), kut(r1, a - y)]


# ------------------------------------------------------------------ süs parçaları
def hancer(r1, r2, a, en=3.4, renk=ALTIN):
    """usturlap ankebutundaki yıldız göstergesi (alev biçimli hançer) + uçta küçük daire."""
    p = []
    for t in range(0, 11):
        s = t / 10
        r = r1 + (r2 - r1) * s
        w = en * math.sin(math.pi * min(1, s * 1.25)) * (1 - s) ** .35
        p.append((r, w))
    sag = [kut(r, a) for r, _ in p]
    d = []
    for (r, w), (x, y) in zip(p, sag):
        nx, ny = math.cos(math.radians(a)), math.sin(math.radians(a))
        d.append((x + nx * w / 2 * (1 + .35 * math.sin(r)), y + ny * w / 2))
    sol = []
    for (r, w), (x, y) in zip(p, sag):
        nx, ny = math.cos(math.radians(a)), math.sin(math.radians(a))
        sol.append((x - nx * w / 2, y - ny * w / 2))
    yol = "M" + " L".join(p2(q) for q in d + sol[::-1]) + " Z"
    uc = kut(r2 + 1.3, a)
    return (f'<path d="{yol}" fill="{renk}" stroke="{OBS}" stroke-width=".32" stroke-linejoin="round"/>'
            f'<circle cx="{f(uc[0], 2)}" cy="{f(uc[1], 2)}" r="1.05" fill="{KAR}" stroke="{OBS}" stroke-width=".3"/>'
            f'<circle cx="{f(uc[0], 2)}" cy="{f(uc[1], 2)}" r=".38" fill="{MER}"/>')


def merkez_isareti(r=1.6):
    return (f'<circle r="{r}" fill="#fff" stroke="{OBS}" stroke-width=".25"/>'
            f'<path d="M-3.2 0 H3.2 M0 -3.2 V3.2" stroke="{OBS}" stroke-width=".22"/>')


def makas(x, y, aci=0, k=1.0):
    return (f'<g transform="translate({f(x, 2)} {f(y, 2)}) rotate({f(aci, 1)}) scale({f(k, 2)})">'
            f'<circle cx="-2.4" cy="-1.2" r="1" fill="none" stroke="{OBS}" stroke-width=".35"/>'
            f'<circle cx="-2.4" cy="1.2" r="1" fill="none" stroke="{OBS}" stroke-width=".35"/>'
            f'<path d="M-1.5 -.8 L3.2 1.1 M-1.5 .8 L3.2 -1.1" stroke="{OBS}" stroke-width=".42" stroke-linecap="round"/></g>')


def tarama_d(r1, r2, a1, a2, adim=1.6):
    """kesilecek alanı belli eden ince çapraz çizgiler (yarık için)."""
    d = []
    n = int((a2 - a1) * math.pi / 180 * r2 / adim)
    for i in range(n + 1):
        a = a1 + (a2 - a1) * i / max(n, 1)
        d.append(f"M{p2(kut(r1 + .4, a))} L{p2(kut(r2 - .4, a + 1.4))}")
    return " ".join(d)


# ------------------------------------------------------------------ P ÖN YÜZ
def _limb_icerik(e):
    """tepe çerçevesinde (kürsü penceresi) Z · simge · ad."""
    zem, koyu = SINIF_RENK[e["sinif"]]
    o = [f'<path d="{dilim_d(LIMB[0], LIMB[1], -KART_YARI - .2, KART_YARI + .2)}" fill="{zem}"/>',
         yazi(0, -71.0, str(e["z"]), 7.5, 900, renk=koyu, ek=' data-alan="z"'),
         yazi(0, -65.5, e["sembol"], 15.5, 800, BALOO, OBS, ek=' data-alan="sembol"'),
         yazi(0, -62.35, e["ad"], 6.8, 800, renk=OBS2, ek=' data-alan="ad"')]
    return "".join(o)


def _kart_A(e, orbital=False):
    """doğu penceresi: dizilim (üst satır) + iyon (alt satır)."""
    zem, koyu = SINIF_RENK[e["sinif"]]
    r1, r2, _ = BANT_A
    xm = (r1 + r2) / 2
    diz = "·".join(str(k) for k in e["dizilim"])
    o = [f'<path d="{dilim_d(r1 - .8, r2 + .8, 90 - KART_YARI, 90 + KART_YARI)}" fill="{zem}"/>',
         f'<path d="M{f(r1 + 1.2)} .75 H{f(r2 - 1.2)}" stroke="{koyu}" stroke-width=".18" stroke-dasharray=".6 .5" opacity=".7"/>',
         (KC.yazi(e["orbital"], xm, -1.0, ORBITAL_BOY, OBS, "nunito", "orta")[0].replace("<text ", '<text data-alan="dizilim" ', 1) if orbital
          else yazi(xm, -0.95, diz, 9.4, 900, renk=OBS, ek=' data-alan="dizilim"')),
         yazi(xm, 3.75, iyon_svg(e["iyon"], 8.6), 8.6, 900, renk=koyu, ek=' data-alan="iyon"')]
    return "".join(o)


def _kart_B(e):
    """batı penceresi: periyot (dışta, solda) · grup (içte, sağda)."""
    zem, koyu = SINIF_RENK[e["sinif"]]
    r1, r2, _ = BANT_B
    o = [f'<path d="{dilim_d(r1 - .8, r2 + .8, 270 - KART_YARI, 270 + KART_YARI)}" fill="{zem}"/>',
         f'<path d="M{f(-21.4)} -2.3 V2.3" stroke="{koyu}" stroke-width=".2" opacity=".7"/>',
         yazi(-24.5, 1.15, str(e["periyot"]), 9.4, 900, renk=OBS, ek=' data-alan="periyot"'),
         yazi(-18.0, 1.15, str(e["grup"]), 9.4, 900, renk=koyu, ek=' data-alan="grup"')]
    return "".join(o)


def on_P(kitap="TYT"):
    mol = KITAP[kitap]["arka"] == "mol"
    o = [daire(R_P, KIREC)]
    # kenar halkası zemini ve dış derece bölmeleri (usturlap kenarı)
    o.append(f'<path d="{dilim_d(58.2, 75.5, 0, 359.99)}" fill="{GUMA}"/>')
    d = []
    for i in range(200):
        a = i * 1.8
        uz = 1.3 if i % 10 == 0 else (.9 if i % 5 == 0 else .55)
        d.append(f"M{p2(kut(74.25, a))} L{p2(kut(74.25 + uz, a))}")
    o.append(f'<path d="{" ".join(d)}" stroke="{OBS2}" stroke-width=".16"/>')
    o.append(daire(74.2, cizgi=OBS2, en=.22) + daire(61.45, cizgi=OBS2, en=.22) + daire(58.3, cizgi=ALTIN, en=.5))
    # iç süs halkası (Q'nun hemen dışında görünür): eşkenar dörtgenler
    sus = []
    for i in range(20):
        a = i * ADIM + ADIM / 2
        x, y = kut(59.85, a)
        sus.append(f'<path d="M{f(x, 2)} {f(y - .9, 2)} l.9 .9 l-.9 .9 l-.9 -.9 Z" transform="rotate({f(a, 1)} {f(x, 2)} {f(y, 2)})" fill="{ALTIN}"/>')
    o.append("".join(sus))
    # bant zeminleri
    o.append(f'<path d="{dilim_d(BANT_A[0] - 1.3, BANT_A[1] + 1.3, 0, 359.99)}" fill="{GUMA}"/>')
    o.append(f'<path d="{dilim_d(BANT_B[0] - 1.3, BANT_B[1] + 1.3, 0, 359.99)}" fill="{GUMA}"/>')
    o.append(daire(BANT_A[0] - 1.35, cizgi=ALTIN, en=.35) + daire(BANT_A[1] + 1.35, cizgi=ALTIN, en=.35)
             + daire(BANT_B[0] - 1.35, cizgi=ALTIN, en=.35) + daire(BANT_B[1] + 1.35, cizgi=ALTIN, en=.35))
    # merkezde Selçuklu yıldızı (Q'nun altında kalır)
    o.append(f'<path d="{cizgi_d(selcuklu_yildizi(0, 0, 11.5), True, 2)}" fill="{ALTINA}" stroke="{ALTIN}" stroke-width=".3"/>')
    # elementler: her şey "tepe" çerçevesinde çizilir, ψ_k kadar döndürülür
    for e in veri():
        psi = ADIM * (e["z"] - 1)
        o.append(f'<g transform="rotate({f(psi, 2)})" data-z="{e["z"]}" data-psi="{f(psi, 2)}">'
                 f'{_limb_icerik(e)}{_kart_A(e, KITAP[kitap]["orbital"])}{_kart_B(e)}</g>')
    # sektör sınırları (kenar halkası)
    d = []
    for i in range(20):
        a = i * ADIM + ADIM / 2
        d.append(f"M{p2(kut(LIMB[0] - .15, a))} L{p2(kut(LIMB[1] + .2, a))}")
    o.append(f'<path d="{" ".join(d)}" stroke="{OBS2}" stroke-width=".25"/>')
    # yarık (kesilecek) ve köprüler: yalnız mol çarkında
    if mol:
        for a1, a2 in yarik_dilimleri(True):
            o.append(f'<path d="{dilim_d(YARIK[0], YARIK[1], a1, a2)}" fill="{GUMA}" stroke="{OBS}" stroke-width=".3"/>'
                     f'<path d="{tarama_d(YARIK[0], YARIK[1], a1, a2)}" stroke="{GUM}" stroke-width=".18"/>')
        for a in kopru_acilari_on():
            x, y = kut((YARIK[0] + YARIK[1]) / 2, a + 7.2)         # köprünün yanına, kesilip atılacak parçanın içine
            o.append(f'<g transform="translate({f(x, 2)} {f(y, 2)}) rotate({f(a + 7.2, 1)})"><rect x="-4.6" y="-2" width="9.2" height="4" rx="1" fill="#fff"/>'
                     f'{yazi(0, .85, "köprü", 7, 900, renk=MERK)}</g>')
        o.append(f'<path id="usp-yt" d="M{p2(kut(50.6, 332))} A50.6 50.6 0 0 1 {p2(kut(50.6, 60))}" fill="none"/>')
        o.append(yay_yazi("usp-yt", "HALKA YARIĞI KES · KÖPRÜLERİ KESME", 7.4, 900, renk=MERK))
    o.append(merkez_isareti())
    return "".join(o)


# ------------------------------------------------------------------ Q ÖN YÜZ
def _pencere_cerceve(r1, r2, a, y, kalin=1.0):
    k = pencere_kose(r1, r2, a, y)
    d = "M" + " L".join(p2(p) for p in k) + " Z"
    return (f'<path d="{d}" fill="none" stroke="{OBS}" stroke-width="{f(kalin * 2 + .7, 2)}" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{ALTIN}" stroke-width="{f(kalin * 2, 2)}" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="{GUMA}" stroke="{OBS}" stroke-width=".35" stroke-linejoin="round"/>'
            f'<path d="M{p2(k[0])} L{p2(k[2])} M{p2(k[1])} L{p2(k[3])}" stroke="{GUM}" stroke-width=".25"/>')


def on_Q(kitap="TYT"):
    o = [f'<defs><radialGradient id="usq-g" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{KAR}"/><stop offset=".82" stop-color="{KIREC}"/>'
         f'<stop offset="1" stop-color="{ALTINA}"/></radialGradient></defs>',
         f'<path d="{q_dis_d()}" fill="url(#usq-g)"/>']
    # pirinç kenar: koyu halka + noktalar
    o.append(f'<path d="{dilim_d(54.0, 58.0, 0, 359.99)}" fill="{ALTINA}"/>')
    o.append(daire(57.6, cizgi=OBS, en=.35) + daire(54.0, cizgi=ALTIN, en=.5))
    o.append("".join(f'<circle cx="{f(kut(55.8, i * 6)[0], 2)}" cy="{f(kut(55.8, i * 6)[1], 2)}" r=".55" fill="{ALTIN}" stroke="{ALTINK}" stroke-width=".15"/>'
                     for i in range(60) if 18 < i * 6 < 342))
    # kürsü süsü: iç kontur + küçük halka
    sag = kursu_noktalari()
    ic = [(x * .86, y * .985) for x, y in sag[1:]]
    ic_d = "M" + " L".join(p2(p) for p in [(-x, y) for x, y in reversed(ic)] + ic)
    o.append(f'<path d="{ic_d}" fill="none" stroke="{ALTIN}" stroke-width=".45"/>')
    o.append(f'<circle cx="0" cy="-79.6" r="1.25" fill="{MER}" stroke="{OBS}" stroke-width=".3"/>')
    # ankebut kemerleri (pencerelerin, notun ve lejantın dışından geçer)
    for a1, a2 in ((102, 136), (224, 258), (282, 438)):
        for r, en in ((33.6, .55), (34.9, .25)):
            o.append(f'<path d="M{p2(kut(r, a1))} A{r} {r} 0 {1 if a2 - a1 > 180 else 0} 1 {p2(kut(r, a2))}" fill="none" stroke="{ALTIN}" stroke-width="{en}"/>')
    # yıldız göstergeleri (hançer): 4 büyük + 4 küçük
    for a in (45, 135, 225, 315):
        o.append(hancer(36.0, 52.0, a))
    for a in (67, 113, 247, 293):
        o.append(hancer(40.5, 51.2, a, en=2.4, renk=KEH))
    # merkez rozeti (çatal çivinin bacakları dikeyde üstünden geçer)
    o.append(f'<path d="{cizgi_d(selcuklu_yildizi(0, 0, 9.0), True, 2)}" fill="{ALTINA}" stroke="{ALTIN}" stroke-width=".35"/>')
    o.append(f'<circle cx="0" cy="7.5" r="11.8" fill="none" stroke="{ALTIN}" stroke-width=".4" stroke-dasharray="1.2 .7"/>')
    # pencereler
    for ad, (r1, r2, a, y) in pencereler().items():
        o.append(_pencere_cerceve(r1, r2, a, y, .55 if ad == "kursu" else .5))
    # kürsü penceresinin altında okuma okları
    for s in (-1, 1):
        x = s * 10.6
        o.append(f'<path d="M{f(x - .9)} -59.2 L{f(x + .9)} -59.2 L{f(x)} -60.9 Z" fill="{MER}"/>')
    # etiketler
    o.append(yazi(28.4, -0.95, "dizilim", 6.8, 900, renk=GUMK, hiza="end"))
    o.append(yazi(28.4, 3.75, "yaygın iyon", 6.8, 900, renk=GUMK, hiza="end"))
    o.append(yazi(-25.3, -5.0, "periyot", 6.4, 900, renk=GUMK))
    o.append(yazi(-17.8, -4.25, "grup", 6.4, 900, renk=GUMK))
    o.append(yazi(0, -50.2, "numara · simge · ad", 6.4, 900, renk=GUMK))
    # başlık (alt yay)
    o.append(yay_yolu("usq-b1", 49.8, 180, alt=True, aci=110))
    o.append(yay_yazi("usq-b1", "USTURLAP ÇARKI", 10.5, 800, BALOO, LAJ, harf=.35))
    o.append(yay_yolu("usq-b2", 45.6, 180, alt=True, aci=110))
    o.append(yay_yazi("usq-b2", f"{KITAP[kitap]['ad']} · elementi tepeye getir, pencereden oku", 6.4, 800, renk=OBS2))
    # sınıf renkleri (lejant)
    for i, (sk, (zem, koyu)) in enumerate(SINIF_RENK.items()):
        x = -21.5 if i % 2 == 0 else 6.5
        y = 27.6 + (i // 2) * 5.0
        o.append(f'<rect x="{f(x)}" y="{f(y - 2.9)}" width="3.6" height="3.6" rx=".7" fill="{zem}" stroke="{koyu}" stroke-width=".35"/>'
                 + yazi(x + 4.6, y, SINIF_AD[sk], 6.8, 900, renk=koyu, hiza="start"))
    # kural notu (üstte; çatal çivinin bacakları dikeyde merkezden ±22 mm, burası daha yukarıda)
    eksi = ust_tspan("−", 6.6)
    for i, metin in enumerate((f"metal e{eksi}verir (+) · ametal e{eksi}alır (−)", "soy gaz: iyon yok", "B, C, Si: kovalent bağ")):
        o.append(yazi(0, -45.4 + i * 4.1, metin, 6.6, 800, renk=OBS2))
    o.append(f'<path d="M-3.4 -24 V-31 M3.4 -24 V-31" stroke="{CIZGI}" stroke-width=".25" stroke-dasharray=".8 .6"/>')
    o.append(merkez_isareti())
    return "".join(o)


# ------------------------------------------------------------------ ARKA YÜZLER (mol çarkı)
def olcek_tikleri():
    """(değer, tür) listesi: tür ∈ tam, yarim, onda, yirmide."""
    out = []
    for i in range(100, 1000):
        x = i / 100
        if i % 100 == 0:
            out.append((x, "tam"))
        elif i % 50 == 0:
            out.append((x, "yarim"))
        elif i % 10 == 0:
            out.append((x, "onda"))
        elif i % 5 == 0 and x < 2:
            out.append((x, "yirmide"))
    return out


def _sayi_tr(x):
    return f"{x:g}".replace(".", ",")


ARKA_P_TIK = {"tam": 4.6, "yarim": 3.4, "onda": 2.3, "yirmide": 1.5}
ARKA_Q_TIK = {"tam": 3.2, "yarim": 2.4, "onda": 1.8, "yirmide": 1.3}
GOSTERGE = [("CH₄", 16), ("H₂O", 18), ("O₂", 32), ("CO₂", 44), ("NaCl", 58.5), ("soda", 106)]


def arka_P(kitap="TYT"):
    o = [daire(R_P, KIREC)]
    # dış süs halkası
    o.append(f'<path d="{dilim_d(70.6, 75.5, 0, 359.99)}" fill="{GOLAA}"/>')
    o.append(daire(70.6, cizgi=ALTIN, en=.45) + daire(73.6, cizgi=OBS2, en=.2))
    o.append("".join(f'<circle cx="{f(kut(72.1, i * 6 + 3)[0], 2)}" cy="{f(kut(72.1, i * 6 + 3)[1], 2)}" r=".42" fill="{ALTIN}"/>' for i in range(60)))
    # m · n ölçeği (dış), yarığın dış kenarından (55) 1 mm sonra başlar
    r0 = YARIK[1] + 1.0
    d = {k: [] for k in ARKA_P_TIK}
    for x, tur in olcek_tikleri():
        a = theta(x)
        d[tur].append(f'<line data-olcek="m" data-deger="{x:g}" x1="{f(kut(r0, a)[0], 3)}" y1="{f(kut(r0, a)[1], 3)}" '
                      f'x2="{f(kut(r0 + ARKA_P_TIK[tur], a)[0], 3)}" y2="{f(kut(r0 + ARKA_P_TIK[tur], a)[1], 3)}"/>')
    for tur, en in (("tam", .42), ("yarim", .3), ("onda", .22), ("yirmide", .16)):
        o.append(f'<g stroke="{OBS}" stroke-width="{en}" stroke-linecap="butt">{"".join(d[tur])}</g>')
    o.append(daire(r0, cizgi=OBS, en=.2))
    for k in range(1, 10):
        a = theta(k)
        etiket = f' data-etiket="m{k}"'
        o.append(f'<g transform="rotate({f(a, 3)})">{yazi(0, -(r0 + 6.05), str(k), 10.5, 800, BALOO, OBS, ek=etiket)}</g>')
    for x in (1.5, 2.5, 3.5, 4.5):
        a = theta(x)
        o.append(f'<g transform="rotate({f(a, 3)})">{yazi(0, -(r0 + 4.1), _sayi_tr(x), 6.8, 900, renk=OBS2)}</g>')
    for x in (1.1, 1.2, 1.3, 1.4, 1.6, 1.7, 1.8, 1.9):
        a = theta(x)
        o.append(f'<g transform="rotate({f(a, 3)})">{yazi(0, -(r0 + 3.0), _sayi_tr(x), 6.0, 900, renk=GUMK)}</g>')
    o.append(yay_yolu("uap-d", 68.4, 180, alt=True, aci=60))
    o.append(yay_yazi("uap-d", "dış ölçek: m (g) ve sonuç n (mol)", 6.6, 900, renk=GOLK))
    # orta: başlık, formül, adımlar, örnek
    o.append(yay_yolu("uap-b", 41.4, 0, aci=130))
    o.append(yay_yazi("uap-b", f"MOL ÇARKI · {KITAP[kitap]['ad']}", 11.0, 800, BALOO, LAJ, harf=.3))
    o.append(yazi(0, -29.6, "n = m / M", 15.0, 800, BALOO, MERK))
    adim = ["1. Dış ölçekte kütleyi (m) bul.", "2. Yarıktaki M’yi m’nin hizasına çevir.", "3. Tepedeki kırmızı ok n’yi gösterir.", "4. Virgülü kaba hesapla koy."]
    for i, s in enumerate(adim):
        o.append(yazi(-32, -22.4 + i * 4.9, s, 8.2, 800, renk=OBS, hiza="start", ek=' data-orta=""'))
    o.append(f'<rect data-orta="" x="-35.5" y="6.6" width="71" height="23.2" rx="2.4" fill="{MERA}" stroke="{MER}" stroke-width=".35"/>')
    for i, (s, pt, w, r) in enumerate([("ÖRNEK · 53 g soda (Na₂CO₃) kaç mol?", 7.6, 900, MERK), ("M = 106 g/mol. Dıştaki 5,3 ile içteki 1,06’yı", 7.6, 800, OBS),
                                       ("hizala: ok 5’te. Kaba hesap: 53 / 106 ≈ 0,5", 7.6, 800, OBS)]):
        o.append(yazi(0, 11.4 + i * 4.4, s, pt, w, renk=r, ek=' data-orta=""'))
    o.append(yazi(0, 27.4, "n = 0,5 mol", 11.0, 800, BALOO, MERK))
    o.append(yazi(0, 35.0, "Deneme: 1’i 1’e, sonra 5’i 5’e getir;", 6.6, 800, renk=GUMK, ek=' data-orta=""'))
    o.append(yazi(0, 38.8, "ok iki kez de 1’i göstermeli.", 6.6, 800, renk=GUMK, ek=' data-orta=""'))
    # çatal çivi başı
    o.append(daire(5.2, ALTINA, ALTIN, .35) + merkez_isareti(1.4))
    return "".join(o)


def arka_Q():
    o = [f'<path d="{q_dis_d()}" transform="scale(-1 1)" fill="{GUMA}" stroke="{CIZGI}" stroke-width=".3"/>',
         daire(R_Q - .3, KAR)]
    # yarıktan görünen halka zemini
    o.append(f'<path d="{dilim_d(YARIK[0] - .8, YARIK[1] + .9, 0, 359.99)}" fill="{ALTINA}"/>')
    r0 = YARIK[1] + .8          # tik tepesi (P'nin yarık kenarının 0,8 mm altında)
    d = {k: [] for k in ARKA_Q_TIK}
    for x, tur in olcek_tikleri():
        a = theta(x)
        if x == 1.0:
            continue
        d[tur].append(f'<line data-olcek="M" data-deger="{x:g}" x1="{f(kut(r0, a)[0], 3)}" y1="{f(kut(r0, a)[1], 3)}" '
                      f'x2="{f(kut(r0 - ARKA_Q_TIK[tur] - .8, a)[0], 3)}" y2="{f(kut(r0 - ARKA_Q_TIK[tur] - .8, a)[1], 3)}"/>')
    for tur, en in (("tam", .4), ("yarim", .3), ("onda", .22), ("yirmide", .16)):
        o.append(f'<g stroke="{OBS}" stroke-width="{en}">{"".join(d[tur])}</g>')
    for k in range(2, 10):
        a = theta(k)
        o.append(f'<g transform="rotate({f(a, 3)})">{yazi(0, -(r0 - 6.15), str(k), 7.6, 800, BALOO, OBS)}</g>')
    for x in (1.5, 2.5):
        a = theta(x)
        o.append(f'<g transform="rotate({f(a, 3)})">{yazi(0, -(r0 - 5.2), _sayi_tr(x), 5.2, 900, renk=OBS2)}</g>')
    # madde göstergeleri
    for ad, M in GOSTERGE:
        x = M / 10 ** math.floor(math.log10(M))
        a = theta(x)
        o.append(f'<line data-gosterge="{ad}" data-deger="{x:g}" x1="{f(kut(r0, a)[0], 3)}" y1="{f(kut(r0, a)[1], 3)}" '
                 f'x2="{f(kut(r0 - 4.4, a)[0], 3)}" y2="{f(kut(r0 - 4.4, a)[1], 3)}" stroke="{KEH}" stroke-width=".5"/>')
        o.append(f'<g transform="rotate({f(a, 3)})">{yazi(0, -(YARIK[0] + .7), ad, 5.6, 900, renk=KEHK)}</g>')
    # kırmızı ok (M = 1, n'yi gösterir)
    o.append(f'<line data-olcek="M" data-deger="1" data-ok="1" x1="0" y1="{f(-r0, 2)}" x2="0" y2="{f(-(YARIK[0] + .3), 2)}" stroke="{MER}" stroke-width=".7"/>'
             f'<path d="M-1.15 {f(-(r0 - 1.9), 2)} L1.15 {f(-(r0 - 1.9), 2)} L0 {f(-r0 - .1, 2)} Z" fill="{MER}"/>')
    o.append(yazi(1.7, -(r0 - 6.15), "1", 7.6, 800, BALOO, OBS, hiza="start"))
    o.append(yazi(-1.5, -(r0 - 5.0), "n", 6.4, 900, renk=MERK, hiza="end"))
    # kürsünün arka yüzü: P'nin dışında kalan tepe, okun uzantısı
    o.append(f'<path d="M0 {f(-R_P - .4, 2)} V-81 M-1.2 {f(-R_P - .6, 2)} L1.2 {f(-R_P - .6, 2)} L0 {f(-R_P + 1.2, 2)} Z" stroke="{MER}" stroke-width=".55" fill="{MER}"/>')
    # görünmeyen iç bölge: kısa not
    for i, s in enumerate(["Bu yüz büyük diskin arkasında kalır.", "M ölçeği halka yarıktan görünür."]):
        o.append(yazi(0, 34 + i * 4.4, s, 6.6, 800, renk=GUMK))
    o.append(merkez_isareti(1.4))
    return "".join(o)


# ------------------------------------------------------------------ 9. sınıf: sade arka yüz (mol çarkı yok)
SADE_KUTU = (-36.0, 9.0, 72.0, 28.0)                      # iyon kuralı kutusu: sol, üst, en, boy (mm)
SADE_HANCER = (47.0, 60.0, tuple(range(0, 360, 60)))      # süs hançerleri: iç ve dış yarıçap, açılar (kutuya değmeyecek yerlerde)


def arka_P_sade(kitap="9"):
    o = [daire(R_P, KIREC), f'<path d="{dilim_d(66.0, 75.5, 0, 359.99)}" fill="{GOLAA}"/>', daire(66.0, cizgi=ALTIN, en=.5), daire(73.6, cizgi=OBS2, en=.2)]
    o += [hancer(SADE_HANCER[0], SADE_HANCER[1], a) for a in SADE_HANCER[2]]
    o.append(yay_yolu("uas-b", 41.0, 0, aci=120) + yay_yazi("uas-b", f"ELEMENT ÇARKI · {KITAP[kitap]['ad']}", 10.0, 800, BALOO, LAJ, harf=.3))
    for i, ad in enumerate(("Adım", "Sınıfım")):
        y = -19 + i * 10.5
        o.append(yazi(-31, y, ad, 7.4, 900, renk=GUMK, hiza="start") + f'<path d="M-15 {f(y + .8)} H31" stroke="{OBS2}" stroke-width=".25" stroke-dasharray=".5 .7"/>')
    kural = ["1, 2 ve 13. grup metalleri elektron verir: +", "15, 16 ve 17. grup ametalleri elektron alır: −", "Soy gazlar iyon oluşturmaz.", "B, C ve Si kovalent bağ kurar."]
    x, y, en, boy = SADE_KUTU
    o.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(en)}" height="{f(boy)}" rx="2.4" fill="{GOLA}" stroke="{GOLK}" stroke-width=".35"/>' + yazi(0, 14.6, "İYON KURALI", 6.6, 900, renk=GOLK))
    o += [yazi(0, 19.6 + i * 4.6, s, 6.4, 800, renk=OBS) for i, s in enumerate(kural)]
    return "".join(o) + daire(5.2, ALTINA, ALTIN, .35) + merkez_isareti(1.4)


def arka_Q_sade():
    return f'<path d="{q_dis_d()}" transform="scale(-1 1)" fill="{GOLAA}" stroke="{CIZGI}" stroke-width=".3"/>' + merkez_isareti(1.4)


# ------------------------------------------------------------------ SAYFALAR (210 × 297 mm)
def _svg(ic):
    return f'<svg class="cark-svg" viewBox="0 0 210 297" data-serbest="">{ic}</svg>'


def _yuz(ad, merkez, donus, ic, r):
    d = f" rotate({donus})" if donus else ""
    return f'<g transform="translate({merkez[0]} {merkez[1]}){d}" data-yuz="{ad}" data-disk="{merkez[0]} {merkez[1]} {r}">{ic}</g>'


def svg_on(kitap="TYT"):
    """Ön yüz: iki diskin önü, kesme çizgileri, makas işaretleri."""
    (px, py), (qx, qy) = P_ON, Q_ON
    p_kes = f'<circle r="{R_P}" fill="none" stroke="{OBS2}" stroke-width=".26"/>'
    q_kes = f'<path d="{q_dis_d()}" fill="none" stroke="{OBS2}" stroke-width=".26"/>'
    return _svg(_yuz("P-on", P_ON, 0, on_P(kitap) + p_kes, R_P) + _yuz("Q-on", Q_ON, Q_DONUS, on_Q(kitap) + q_kes, R_Q)
                + makas(px - 55.2, py + 58.9, 225) + makas(qx - 43.8, qy + 43.8, 225)
                + yazi(px - 58.5, py + 66.5, "P · büyük disk", 6.5, 900, renk=OBS2, hiza="start")
                + yazi(qx + 28, qy + 60.4, "Q · küçük disk", 6.5, 900, renk=OBS2, hiza="start"))


def svg_arka(kitap="TYT"):
    mol = KITAP[kitap]["arka"] == "mol"
    return _svg(_yuz("P-arka", P_ARKA, 0, arka_P(kitap) if mol else arka_P_sade(kitap), R_P)
                + _yuz("Q-arka", Q_ARKA, -Q_DONUS, arka_Q() if mol else arka_Q_sade(), R_Q))


def _kutu(sol, ust, en, *kart):
    ic = "".join(f'<div class="kart">{k}</div>' for k in kart)
    return f'<div class="cark-kutu" style="left:{sol}mm;top:{ust}mm;width:{en}mm">{ic}</div>'


def _liste(adimlar):
    return '<ol class="cark-adim">' + "".join(f"<li><i>{i}</i><span>{a}</span></li>" for i, a in enumerate(adimlar, 1)) + "</ol>"


def sayfa_on(kitap="TYT"):
    mol, orbital = KITAP[kitap]["arka"] == "mol", KITAP[kitap]["orbital"]
    oy = ("Q’daki üç pencereyi ve P’deki halka yarığı maket bıçağıyla çıkar. <b>Üç köprüyü kesme.</b>" if mol
          else "Q’daki üç pencereyi maket bıçağıyla çıkar.")
    kur = ('<h2>Usturlap <em>Çarkı</em></h2><p class="alt-bas">' + ("Ön yüz: element çarkı · arka yüz: mol çarkı" if mol else "Elementi tepeye getir, pencerelerden oku") + "</p>"
           '<p class="gerec"><b>Gereçler:</b> makas, maket bıçağı, kesme altlığı, 20 mm çatal çivi, pergel ucu.</p>'
           + _liste(["<b>Kes.</b> İki diski dış çizgiden makasla kes. Q’nun tepesindeki çıkıntıyı koparma: çark oradan tutulur.",
                     f"<b>Oy.</b> {oy} Öğretmeninden yardım iste.",
                     "<b>Del.</b> İki diskin ortasındaki artıyı pergel ucuyla del.",
                     "<b>Birleştir.</b> Q’yu P’nin üstüne koy. Çatal çiviyi arkadan tak, bacaklarını önde aç."])
           + '<p class="kucuk">Tepedeki çıkıntıdan tut, büyük diski kenarından çevir. Seçtiğin element hep tepededir.</p>')
    oku = ('<p class="ust">Okuma</p><p><b>Tepe:</b> numara, simge, ad.</p><p><b>Sağ pencere:</b> '
           + ("orbital dizilimi ve yaygın iyon. [He], [Ne], [Ar]: o soy gazın dizilimi." if orbital else "katman dizilimi ve yaygın iyon.") + "</p>"
           "<p><b>Sol pencere:</b> periyot ve grup.</p>")
    iyon = ('<p class="ust">İyon kuralı</p><p>1, 2 ve 13. grup metalleri e<sup>−</sup> verir: Na<sup>+</sup>, Mg<sup>2+</sup>, Al<sup>3+</sup>.</p>'
            "<p>15–17. grup ametalleri e<sup>−</sup> alır: N<sup>3−</sup>, O<sup>2−</sup>, F<sup>−</sup>.</p><p>H: H<sup>+</sup> ve H<sup>−</sup>.</p>"
            "<p>Soy gaz: iyon yok.</p><p>B, C ve Si için iyon yazılmaz, kovalent bağ sayısı yazılır.</p>")
    return svg_on(kitap) + _kutu(11, 170, 69, kur) + _kutu(163, 14.6, 36, oku, iyon)


# Çarkla çözülen sorular: (soru, cevap, denetim). Denetim, basılan ölçekten ya da element verisinden yeniden okunur.
GOREV_MOL = [("36 g su kaç moldür?", "2 mol", ("n", 36, "H₂O")), ("11 g CO<sub>2</sub> kaç moldür?", "0,25 mol", ("n", 11, "CO₂")),
             ("0,5 mol CH<sub>4</sub> kaç gramdır? Oku 5’e getir, CH<sub>4</sub> çizgisinin karşısını oku.", "8 g", ("m", .5, "CH₄"))]
GOREV_ELEMENT = [("3. periyot, 16. grup elementi hangisidir?", "S", lambda e: (e["periyot"], e["grup"]) == (3, 16)),
                 ("Dizilimi 2·8·2 olan element hangisidir?", "Mg", lambda e: e["dizilim"] == [2, 8, 2]),
                 ("Hangi iki element 3− yüklü iyon oluşturur?", "N, P", lambda e: ("3−" in iyon_metin(e["iyon"]))),
                 ("Hangi üç element ne iyon oluşturur ne kovalent bağ kurar?", "He, Ne, Ar", lambda e: e["iyon"] == "yok")]


def _gorev(gorevler):
    c = " · ".join(f"{i}) {g[1]}" for i, g in enumerate(gorevler, 1))
    return ('<p class="ust">Çarkla bul</p>' + _liste([f'{g[0]} <span class="yaz"><span class="ogr">{g[1]}</span></span>' for g in gorevler])
            + f'<p class="ters-alan"><span class="ters">{c}</span></p>')


BASKI = ("<p class=\"ust\">Baskı</p><p>Arkalı önlü, <b>uzun kenardan çevirerek</b>, %100 ölçekle bas; 160–200 g kâğıt dayanıklı olur.</p>"
         "<p>Kesmeden önce ışığa tut: iki yüzdeki artılar üst üste gelmeli. 1 mm’den çok kaymışsa iki yüzü ayrı bas, artıları iğneyle çakıştırıp sırt sırta yapıştır.</p>")


def sayfa_arka(kitap="TYT"):
    if KITAP[kitap]["arka"] != "mol":
        return svg_arka(kitap) + _kutu(131, 176, 68, _gorev(GOREV_ELEMENT), BASKI)
    neden = ("<p>Ölçekler logaritmiktir: bölme, açıların farkına döner.</p><p>log n = log m − log M</p>" if kitap == "AYT"
             else "<p>Hesap makinesinden önce mühendisler böyle cetveller kullanırdı. Halkaları çevirmek bölme yapar: n = m / M</p>")
    sari = ("<p class=\"ust\">Sarı çizgiler</p><p>Sık geçen mol kütleleri: CH<sub>4</sub> 16, H<sub>2</sub>O 18, O<sub>2</sub> 32, CO<sub>2</sub> 44, "
            "NaCl 58,5, soda (Na<sub>2</sub>CO<sub>3</sub>) 106 g/mol.</p>")
    kopru = '<p class="ust">Köprüler</p><p>Köprünün altında kalan çizgiyi iki yanındaki çizgilerden kestir (1,3 · 2,6 · 6,6).</p>'
    return (svg_arka(kitap) + _kutu(11, 14.6, 36, f'<p class="ust">Nasıl çalışır?</p>{neden}', sari)
            + _kutu(131, 170, 68, _gorev(GOREV_MOL), BASKI + kopru))


# ------------------------------------------------------------------ bağlama
def bagla(u, kitap=None):
    """Ünitenin kurucusuna {{cark-stil}}, {{cark-on}}, {{cark-arka}} yer tutucularını ekler (u: kur_ortak.Unite)."""
    k = str(kitap or u.meta["sinif"])
    if k not in KITAP:
        raise KeyError(f"çark için kitap adı bilinmiyor: {k} ({', '.join(KITAP)})")

    def on():
        u._sag_sayfa_denetle("çarkın ön yüzü")
        u.cark_on = u.simdiki
        return sayfa_on(k)

    def arka():
        if u.simdiki is not None and (getattr(u, "cark_on", None) is None or u.sayfa_no(u.cark_on) != u.sayfa_no(u.simdiki) - 1):
            u._uyar(f"çarkın arka yüzü s.{u.sayfa_no(u.simdiki)}: ön yüzün hemen ardındaki sayfa olmalı")
        return sayfa_arka(k)

    def hud(no):
        u.simdiki = int(no)
        return (f'<header class="hud"><span class="logo"><svg viewBox="0 0 24 24"><use href="#logo-yildiz"/></svg>{u.sinif_adi}</span>'
                f'<span class="yer">{u.sayfa_kunye[int(no)][0]}</span></header>')

    u.yer_tutucu("cark-hud", hud)
    u.yer_tutucu("cark-on", on)
    u.yer_tutucu("cark-arka", arka)
    u.yer_tutucu("cark-stil", lambda: f"<style>{STIL}</style>")


# ------------------------------------------------------------------ geometri: basılan sayfadaki kesim çokgenleri (denetim ve benzetim)
def _yerlestir(pts, merkez, donus=0.0, ayna=False):
    c, s = math.cos(math.radians(donus)), math.sin(math.radians(donus))
    return [(merkez[0] + x * c - y * s, merkez[1] + x * s + y * c) for x, y in (((-x if ayna else x), y) for x, y in pts)]


def _dilim_nokta(r1, r2, a1, a2, n=60):
    return [kut(r2, a1 + (a2 - a1) * i / n) for i in range(n + 1)] + [kut(r1, a2 - (a2 - a1) * i / n) for i in range(n + 1)]


def maske_geometrisi(kitap="TYT"):
    """Sayfa koordinatında (mm) her yüzün dış çizgisi ve delikleri: {"on": {"P", "Q"}, "arka": {"P", "Q"}}."""
    out = {}
    for yuz, pm, qm, qd, ayna in (("on", P_ON, Q_ON, Q_DONUS, False), ("arka", P_ARKA, Q_ARKA, -Q_DONUS, True)):
        yarik = yarik_dilimleri(yuz == "on") if KITAP[kitap]["arka"] == "mol" else []
        out[yuz] = {"P": {"merkez": pm, "dis": _yerlestir([kut(R_P, i * 1.5) for i in range(240)], pm),
                          "delik": [_yerlestir(_dilim_nokta(YARIK[0], YARIK[1], a, b), pm) for a, b in yarik]},
                    "Q": {"merkez": qm, "dis": _yerlestir(q_dis_noktalar(), qm, qd, ayna),
                          "delik": [_yerlestir(pencere_kose(*v), qm, qd, ayna) for v in pencereler().values()]}}
    return out


# ------------------------------------------------------------------ denetim
def _grup(html, nitelik):
    """<g … nitelik …> … </g> bloğu (iç içe g'ler sayılarak)."""
    bas = html.rindex("<g", 0, html.index(nitelik))
    derinlik = 0
    for m in re.finditer(r"<(/?)g\b[^>]*>", html[bas:]):
        derinlik += -1 if m.group(1) else 1
        if derinlik == 0:
            return html[bas:bas + m.end()]


def _mantis(v):
    return v / 10 ** math.floor(math.log10(v))


def _tikler(html, yuz, olcek):
    """Basılan çentikler: [(değer, açı)]."""
    return sorted((float(d), math.degrees(math.atan2(float(x), -float(y))) % 360) for d, x, y in
                  re.findall(rf'<line data-olcek="{olcek}" data-deger="([\d.]+)"[^>]*?x1="([-\d.]+)" y1="([-\d.]+)"', _grup(html, f'data-yuz="{yuz}"')))


def _oku(t, aci):
    """Açıdan değere: komşu iki çentik arasında gözle kestirme (doğrusal)."""
    aci %= 360
    return next(v + (w - v) * (aci - a) / (b - a) for (v, a), (w, b) in zip(t, t[1:] + [(10.0, 360.0)]) if a <= aci <= b)


def _aci(t, x):
    return next(a + (b - a) * (x - v) / (w - v) for (v, a), (w, b) in zip(t, t[1:] + [(10.0, 360.0)]) if v <= x <= w)


def denetle(html, kitap=None):
    """Kurulmuş sayfadaki çarkı basılan çizgi ve yazılardan yeniden okur; dogrula_ortak.kontrol satırları yazar."""
    import random
    from dogrula_ortak import mk, kontrol
    kitap = kitap or next(k for k, v in KITAP.items() if f">{v['ad']} · elementi tepeye getir" in html)
    K, t = KITAP[kitap], f"çark {kitap}"
    P = _grup(html, 'data-yuz="P-on"')
    parca = re.findall(r'<g transform="rotate\(([-\d.]+)\)" data-z="(\d+)" data-psi="([-\d.]+)">(.*?)</g>', P, re.S)
    kontrol(f"{t}: 20 element", [int(z) for _, z, _, _ in parca] == list(range(1, 21)))
    ad20 = ("Hidrojen Helyum Lityum Berilyum Bor Karbon Azot Oksijen Flor Neon Sodyum Magnezyum Alüminyum Silisyum Fosfor Kükürt Klor Argon "
            "Potasyum Kalsiyum").split()                           # ikinci, bağımsız liste: ELEMENT'te yanlış yazılan ad burada yakalanır
    kontrol(f"{t}: element adları doğru yazılmış", [re.sub(r"<[^>]+>", "", re.search(r'data-alan="ad"[^>]*>(.*?)</text>', ic, re.S).group(1)) for _, _, _, ic in parca] == ad20)
    hata, en_dar = [], 99.0
    for (don, z, psi, ic), e in zip(parca, veri()):
        alan = {a: re.sub(r"<[^>]+>", "", m) for a, m in re.findall(r'data-alan="(\w+)"[^>]*>(.*?)</text>', ic, re.S)}
        p, g, d = e["periyot"], e["grup"], e["dizilim"]
        kural = ("H+  ·  H−" if e["sembol"] == "H" else "yok" if g == 18 else f"{g - 10} bağ" if e["sembol"] in ("B", "C", "Si")
                 else e["sembol"] + {1: "+", 2: "2+", 13: "3+", 15: "3−", 16: "2−", 17: "−"}[g])
        yaz = KC.duz(e["orbital"]) if K["orbital"] else "·".join(map(str, d))
        dogru = (alan["z"], alan["sembol"], alan["ad"], alan["dizilim"], alan["periyot"], alan["grup"]) == (z, e["sembol"], e["ad"], yaz, str(p), str(g))
        dogru &= re.sub(r"\s+", "", alan["iyon"]) == re.sub(r"\s+", "", kural)
        dogru &= sum(d) == int(z) and len(d) == p and g == (18 if z == "2" else d[-1] if d[-1] <= 2 else d[-1] + 10)         # yer, dizilimden
        soy = {"": 0, "[He]": 2, "[Ne]": 10, "[Ar]": 18}
        dogru &= soy[re.match(r"(\[\w+\])?", e["orbital"]).group(0)] + sum(map(int, re.findall(r"\{(\d)\}", e["orbital"]))) == int(z)
        dogru &= abs(float(psi) - ADIM * (int(z) - 1)) < 1e-6 and don == psi
        en_a = BANT_A[1] - BANT_A[0] - 1.0                                                                                  # pencerelere sığma
        pay = [2 * 62.35 * math.sin(math.radians(KURSU_P[2])) - 1.0 - KC.genislik(e["ad"], 6.8 * PT, "nunito"),
               en_a - (KC.genislik(e["orbital"], ORBITAL_BOY, "nunito9") if K["orbital"] else KC.genislik(yaz, 9.4 * PT, "nunito9")),
               en_a - KC.genislik(kural.replace("  ·  ", " · "), 8.6 * PT, "nunito9")]
        en_dar = min(en_dar, *pay)
        if not dogru or min(pay) < 0:
            hata.append(f"{e['sembol']} {alan} {pay}")
    kontrol(f"{t}: 20 elementin numara, simge, ad, dizilim, iyon, periyot, grup ve açısı {hata or ''}", not hata)
    kontrol(f"{t}: yazılar pencerelere sığıyor (en dar pay {en_dar:.1f} mm)", en_dar >= 0)
    kontrol(f"{t}: pencere < kart < komşu kart; bantlar ve yarık ayrı", BANT_A[2] < KART_YARI < ADIM / 2 and KURSU_P[2] < KART_YARI
            and BANT_A[1] + .8 < YARIK[0] and BANT_B[1] < BANT_A[0] - 1 and YARIK[1] + 2.5 <= R_Q)
    kontrol(f"{t}: diskler sayfada, araları ≥ 6 mm, iki yüz ayna yerleşimli", math.dist(P_ON, Q_ON) - R_P - R_Q >= 6 and P_ON[0] - R_P >= 10
            and Q_ON[0] + R_Q <= 200 and Q_ON[1] + R_Q <= 281.1 and P_ARKA == (210 - P_ON[0], P_ON[1]) and Q_ARKA == (210 - Q_ON[0], Q_ON[1]))
    if K["arka"] != "mol":
        for soru, cevap, sart in GOREV_ELEMENT:
            bul = ", ".join(e["sembol"] for e in veri() if sart(e))
            kontrol(f"{t}: “{re.sub('<[^>]+>', '', soru)}” → {bul}", bul == cevap)
        x, y, en, boy = SADE_KUTU                             # süs hançeri kutunun altında kalmasın (yarı eni 1,7 mm)
        uz = min(math.hypot(max(x - a, 0, a - x - en), max(y - b, 0, b - y - boy)) for aci in SADE_HANCER[2]
                 for a, b in (kut(SADE_HANCER[0] + i * (SADE_HANCER[1] + 2.4 - SADE_HANCER[0]) / 20, aci) for i in range(21)))
        kontrol(f"{t}: iyon kuralı kutusu süs hançerlerine değmiyor (en yakın {uz:.1f} mm)", uz >= 3)
        return
    tm, tM = _tikler(html, "P-arka", "m"), _tikler(html, "Q-arka", "M")
    sap = max(abs(a - theta(v)) for v, a in tm + [x for x in tM if x[0] > 1])
    kontrol(f"{t}: {len(tm)} + {len(tM)} çentiğin açısı 360°·log10(x) (sapma {sap:.4f}°)", len(tm) == len(olcek_tikleri()) and sap < .01)
    kontrol(f"{t}: ok 1’de, tepede", 'data-olcek="M" data-deger="1" data-ok="1" x1="0"' in html)

    def cevir(m, M):
        """m'yi M'nin hizasına çevir; okun gösterdiği değer."""
        return _oku(tm, _aci(tm, _mantis(m)) - _aci(tM, _mantis(M)))

    rng = random.Random(2026)
    cift = [(10 ** rng.uniform(-1, 3), 10 ** rng.uniform(0, 2.6)) for _ in range(2000)]
    en = max(abs(cevir(m, M) / _mantis(m / M) - 1) for m, M in cift)
    kontrol(f"{t}: 2000 rastgele (m, M) çiftinde okunan n = m / M (en büyük hata %{100 * en:.2f})", en < .005)
    gos = re.findall(r'<line data-gosterge="([^"]+)" data-deger="([\d.]+)" x1="([-\d.]+)" y1="([-\d.]+)"', html)
    dogru = [abs(float(d) - _mantis(kutle(ad))) < 1e-9 and abs(math.degrees(math.atan2(float(x), -float(y))) % 360 - theta(float(d))) < .01 for ad, d, x, y in gos]
    kontrol(f"{t}: {len(gos)} sarı çizginin mol kütlesi ve açısı", len(gos) == len(GOSTERGE) and all(dogru))
    kontrol(f"{t}: örnek 53 g Na2CO3 (106 g/mol) → 0,5 mol", mk("Na2CO3") == 106 and abs(cevir(53, 106) - 5) < .02)
    for soru, cevap, (tur, x, ad) in GOREV_MOL:
        M = kutle(ad)
        if tur == "n":
            sonuc, okunan, birim = x / M, cevir(x, M), "mol"
        else:                                                  # ters yön: ok n'de, M'nin hizasındaki m
            sonuc, okunan, birim = x * M, _oku(tm, _aci(tM, _mantis(M)) + _aci(tm, _mantis(x))), "g"
        kontrol(f"{t}: “{re.sub('<[^>]+>', '', soru)}” → {cevap} (çarkta {okunan:.2f})", f"{_sayi_tr(round(sonuc, 6))} {birim}" == cevap
                and abs(okunan / _mantis(sonuc) - 1) < .005)
    P, uzak = _grup(html, 'data-yuz="P-arka"'), []
    for x, y, boy, hiza, metin in re.findall(r'<text x="([-\d.]+)" y="([-\d.]+)"[^>]*? font-size="([\d.]+)" [^>]*?text-anchor="(\w+)" data-orta="">(.*?)</text>', P):
        x, y, boy, w = float(x), float(y), float(boy), KC.genislik(re.sub("<[^>]+>", "", metin), float(boy), "nunito9")
        x0 = x - (w / 2 if hiza == "middle" else 0)
        uzak += [math.hypot(a, b) for a in (x0, x0 + w) for b in (y - .72 * boy, y + .2 * boy)]
    x, y, en_, boy = map(float, re.search(r'<rect data-orta="" x="([-\d.]+)" y="([-\d.]+)" width="([\d.]+)" height="([\d.]+)"', P).groups())
    uzak += [math.hypot(a, b) for a in (x, x + en_) for b in (y, y + boy)]
    kontrol(f"{t}: ortadaki yazılar ve kutu yarığa değmiyor (en uzak {max(uzak):.1f} < {YARIK[0] - .8:.1f} mm)", len(uzak) > 20 and max(uzak) < YARIK[0] - .8)
    kop = kopru_acilari_arka()
    kapali = len(kop) * math.degrees(KOPRU_EN / ((YARIK[0] + YARIK[1]) / 2)) / 360
    kontrol(f"{t}: köprüler iki yüzde aynı yerde, ölçeğin %{100 * kapali:.1f}’ini kapatıyor", kapali < .03
            and all(abs(a - b) < 1e-9 for a, b in zip(sorted(kopru_acilari_on()), sorted((-a) % 360 for a in kop))))


def kutle(ad):
    """Sarı çizgideki maddenin mol kütlesi."""
    from dogrula_ortak import mk
    return mk("Na2CO3" if ad == "soda" else ad.translate(str.maketrans("₂₃₄", "234")))


# ------------------------------------------------------------------ benzetim: basılan PDF'ten kes, birleştir, döndür
class Benzetim:
    YAR, MASA = 86.0, (233, 226, 212)                          # kırpma yarıçapı (mm), masa rengi

    def __init__(self, pdf, sayfa, kitap="TYT", dpi=150):
        """sayfa: ön yüzün PDF'teki sırası (arka yüz bir sonraki)."""
        from PIL import Image
        self.I, self.dpi, geo = Image, dpi, maske_geometrisi(kitap)
        on, arka = self._sayfa(pdf, sayfa), self._sayfa(pdf, sayfa + 1)
        self.P_on, self.Q_on = self._disk(on, geo["on"]["P"]), self._disk(on, geo["on"]["Q"]).rotate(Q_DONUS, resample=Image.BICUBIC)
        self.P_arka, self.Q_arka = self._disk(arka, geo["arka"]["P"]), self._disk(arka, geo["arka"]["Q"]).rotate(-Q_DONUS, resample=Image.BICUBIC)

    def _sayfa(self, pdf, no):
        import subprocess
        import tempfile
        with tempfile.TemporaryDirectory() as k:
            subprocess.run(["pdftoppm", "-f", str(no), "-l", str(no), "-r", str(self.dpi), "-png", pdf, os.path.join(k, "s")], check=True)
            return self.I.open(os.path.join(k, os.listdir(k)[0])).convert("RGB")

    def _disk(self, img, yuz):
        from PIL import ImageDraw
        k, (cx, cy) = self.dpi / 25.4, yuz["merkez"]
        m = self.I.new("L", img.size, 0)
        for i, cokgen in enumerate([yuz["dis"]] + yuz["delik"]):
            ImageDraw.Draw(m).polygon([(x * k, y * k) for x, y in cokgen], fill=0 if i else 255)
        img = img.convert("RGBA")
        img.putalpha(m)
        return img.crop(tuple(int(c * k + s * self.YAR * k) for s in (-1, 1) for c in (cx, cy)))

    def _ust_uste(self, *diskler):
        zemin = self.I.new("RGBA", diskler[0].size, self.MASA + (255,))
        for d in diskler:
            zemin.alpha_composite(d)
        return zemin.convert("RGB")

    def on(self, z):
        """Z numaralı element tepede."""
        return self._ust_uste(self.P_on.rotate(ADIM * (z - 1), resample=self.I.BICUBIC), self.Q_on)

    def arka(self, m, M):
        """m (dış ölçek), M'nin (iç ölçek) hizasında: ok n = m / M'yi gösterir."""
        return self._ust_uste(self.Q_arka, self.P_arka.rotate(-((theta(_mantis(M)) - theta(_mantis(m))) % 360), resample=self.I.BICUBIC))


# ------------------------------------------------------------------ stil (ortak stil.css'e dokunmadan)
STIL = """
.sayfa > svg.cark-svg { position: absolute; left: 0; top: 0; width: 210mm; height: 297mm; z-index: 2; }
.cark-kutu { position: absolute; z-index: 3; display: grid; gap: 2mm; }
.cark-kutu .kart { padding: 2mm 2.4mm 2.2mm; }
.cark-kutu p, .cark-kutu li { font-size: 8.8pt; line-height: 1.22; font-weight: 700; }
.cark-kutu p + p { margin-top: .8mm; }
.cark-kutu h2 { font-family: var(--baslik); font-weight: 800; font-size: 16pt; line-height: 1; color: var(--obs); }
.cark-kutu h2 em { font-style: normal; color: var(--gol); }
.cark-kutu .alt-bas { font-weight: 800; color: var(--soluk); margin-top: .8mm; }
.cark-kutu .ust { font-size: 7.8pt; font-weight: 900; letter-spacing: .08em; text-transform: uppercase; color: var(--mer-k); }
.cark-kutu p + .ust { margin-top: 1.6mm; }
.cark-kutu .gerec { margin: 1.2mm 0 1.4mm; color: var(--obs-2); }
.cark-kutu .kucuk { margin-top: 1.4mm; font-weight: 800; color: var(--gum-k); }
.cark-adim { list-style: none; margin: 0; padding: 0; display: grid; gap: 1.2mm; }
.cark-adim li { display: grid; grid-template-columns: 5.6mm 1fr; gap: 1.6mm; align-items: start; }
.cark-adim li > i { width: 5.4mm; height: 5.4mm; border-radius: 50%; background: var(--obs); color: #fff; display: grid; place-items: center; font-style: normal; font-family: var(--baslik); font-weight: 800; font-size: 9pt; padding-top: .4mm; }
.cark-adim b { font-weight: 900; }
.cark-adim .yaz { display: inline-block; min-width: 16mm; height: 4mm; border-bottom: .3mm dotted var(--obs-2); vertical-align: bottom; }
.cark-kutu .ters-alan { border-top: .3mm dashed var(--cizgi); padding-top: 1mm; text-align: right; font-size: 8.6pt; color: var(--gum-k); }
"""


if __name__ == "__main__":
    import sys
    if len(sys.argv) not in (4, 5):
        raise SystemExit("kullanım: python3 yerel-ortak/cark.py <unite.pdf> <ön yüzün PDF'teki sırası> <hedef klasör> [kitap]")
    _k = sys.argv[4] if len(sys.argv) == 5 else "TYT"
    _b = Benzetim(sys.argv[1], int(sys.argv[2]), _k)
    os.makedirs(sys.argv[3], exist_ok=True)
    _b.on(13).save(os.path.join(sys.argv[3], "cark-on-13Al.png"))
    if KITAP[_k]["arka"] == "mol":
        _b.arka(53, 106).save(os.path.join(sys.argv[3], "cark-arka-53g-soda.png"))
    print("benzetim yazıldı:", sys.argv[3])
