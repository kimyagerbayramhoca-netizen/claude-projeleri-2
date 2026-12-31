"""3B sayfası için DOLU CİSİMLER (ORTAK EK; bütün kitaplar): küp, prizma ve hazır mol sahneleri.

Ortak motor (yerel-ortak/cizim/uc_boyut.py) yalnız küre ve çubuk çizer. Bu modül motorun dosyasına dokunmadan kutu ekler:
aynı koordinatlar, aynı iki göz kaydırması, aynı anaglif yolu, aynı imza düzeni (değişmeyen resim yeniden çizilmez).

    import uc_cisim
    uc_cisim.bagla(u)                 # uretec/kur.py; u = KO.Unite(…). uc_sayfa.bagla(u) bunu kendisi çağırır.
    meta.json "uc_boyut": [{"ad": "mol-uclu", "yapi": "mol_uclu", "en": 118, "yuk": 44, "mm_birim": 10, "duz": [46, 17]}, …]

Kutu EĞİK İZDÜŞÜMLE çizilir: ön yüz kâğıda paralel ve GERÇEK ÖLÇÜSÜNDE kalır (mm_birim 10 ve birim cm ise cetvelle ölçülür),
derinlik sağa ve yukarı kaçar. Yeni sahne: Cisim döndüren bir kurucu yaz (burada ya da ünitenin modülünde).
"""
import hashlib
import json
import math

import numpy as np

from cizim import uc_boyut as UB

EGIK = (.36, .30)            # derinliğin kâğıtta sağa ve yukarı kaçma payı (1 birim derinlik başına)
KENAR_MM = .32               # kutu kenar çizgisinin kâğıttaki kalınlığı
# yüzlerin parlaklığı: ön, üst, sağ
ISIK_YUZ = {"on": 1.0, "ust": 1.10, "sag": .74}
# malzeme: anaglifteki gri ton, düz resimdeki renk, desen
MALZEME = {
    "demir": dict(gri=.60, renk="#9AA5B0", desen="metal"),
    "su": dict(gri=.80, renk="#8FD0EA", desen="su"),
    "tuz": dict(gri=.93, renk="#F1F4F7", desen="tane"),
    "bakir": dict(gri=.58, renk="#D08A55", desen="metal"),
    "aluminyum": dict(gri=.74, renk="#C3CCD4", desen="metal"),
}
# 1 mol madde: (görünen ad, formül, mol kütlesi g/mol, yoğunluk g/cm³; oda sıcaklığı)
MADDE = {
    "demir": ("Demir", "Fe", 56.0, 7.87), "su": ("Su", "H2O", 18.0, 1.00), "tuz": ("Sofra tuzu", "NaCl", 58.5, 2.17),
    "aluminyum": ("Alüminyum", "Al", 27.0, 2.70), "bakir": ("Bakır", "Cu", 63.5, 8.96),
}
GAZ_L = 22.4                 # normal şartlarda (0 °C, 1 atm) 1 mol gazın hacmi
TOP_CM = 22.0                # 5 numara futbol topu


def mol_hacmi(ad):
    """1 mol maddenin hacmi (cm³)."""
    _, _, m, d = MADDE[ad]
    return m / d


def mol_kenari(ad):
    """1 mol maddenin (ya da "gaz") doldurduğu küpün kenarı (cm)."""
    return (GAZ_L * 1000 if ad == "gaz" else mol_hacmi(ad)) ** (1 / 3)


class Cisim(UB.Yapi):
    """Yapi (küre, çubuk) + dolu kutular. etiket: [(x, metin)] → sayfada resmin altına, cismin tam altına yazılır."""

    def __init__(self, ad, birim="cm", egik=EGIK):
        super().__init__(ad, birim)
        self.kutu, self.etiket, self.egim, self.egik_uygulandi = [], [], egik, False

    def kutu_ekle(self, p, en, malzeme, boy=None, derin=None, etiket=None, tohum=1):
        """p: ön yüzün sol alt köşesi (x, y, z); en, boy, derin: kenarlar (boy ve derin yoksa küp)."""
        boy, derin = boy or en, derin or en
        p = np.asarray(p, float)
        m = MALZEME[malzeme]
        self.kutu.append(dict(p=p - np.array([0, 0, derin]), u=np.array([en, 0, 0.]), v=np.array([0, boy, 0.]), w=np.array([0, 0, float(derin)]),
                              gri=m["gri"], renk=m["renk"], desen=m["desen"], tohum=tohum))
        if etiket:
            self.etiket_ekle(p + np.array([en / 2, 0, 0]), etiket)
        return self

    def etiket_ekle(self, p, metin):
        """p noktasının kâğıttaki yatay yerine, resmin altına yazı."""
        self.etiket.append([float(p[0] - self.egim[0] * p[2]), metin])
        return self

    def _koseler(self, k):
        return [k["p"] + a * k["u"] + b * k["v"] + c * k["w"] for a in (0, 1) for b in (0, 1) for c in (0, 1)]

    def egik_yap(self):
        """Derinliği sağa ve yukarı kaçırır (bir kez)."""
        if self.egik_uygulandi:
            return self
        a, b = self.egim
        S = np.array([[1, 0, -a], [0, 1, -b], [0, 0, 1.0]])
        for k in self.kutu:
            for x in "puvw":
                k[x] = S @ k[x]
        for q in self.kure:
            q["p"] = S @ q["p"]
        for c in self.cubuk:
            c["a"], c["b"] = S @ c["a"], S @ c["b"]
        self.egik_uygulandi = True
        return self

    def sinir(self):
        los, his = [], []
        if self.kure or self.cubuk:
            lo, hi = super().sinir()
            los.append(lo), his.append(hi)
        for k in self.kutu:
            q = np.array(self._koseler(k))
            los.append(q.min(0)), his.append(q.max(0))
        return np.min(los, axis=0), np.max(his, axis=0)

    def ortala(self):
        self.egik_yap()
        lo, hi = self.sinir()
        m = (lo + hi) / 2
        for k in self.kutu:
            k["p"] = k["p"] - m
        for q in self.kure:
            q["p"] = q["p"] - m
        for c in self.cubuk:
            c["a"], c["b"] = c["a"] - m, c["b"] - m
        for e in self.etiket:
            e[0] -= m[0]
        return self

    def dondur(self, rx=0, ry=0, rz=0):
        if rx or ry or rz:
            if self.kutu:
                raise ValueError("dolu kutulu sahne döndürülmez: ön yüz kâğıda paralel kalmalı (cetvelle ölçülüyor)")
            super().dondur(rx, ry, rz)
        return self


# ------------------------------------------------------------------ çizim

def _desen(ad, a, b, en, boy, tohum, yuz):
    """Yüzey deseni: a, b yüz üzerindeki uzaklık (model birimi). Dönen: tona eklenecek değer."""
    if ad == "metal":                                       # yatay fırça izi
        return .035 * np.sin(b * 41 + 1.3 * np.sin(b * 17)) + .02 * np.sin(b * 97)
    if ad == "su":                                          # üstte halka, önde açık bant ve kabarcık
        if yuz == "ust":
            r = np.hypot(a - en * .5, (b - boy * .5) * 1.6)
            return .05 * np.cos(r / max(en, .1) * 26)
        bant = np.exp(-((a / en + b / boy * .35 - .38) / .10) ** 2) * .16
        kab = sum(((np.hypot(a - en * x, b - boy * y) / en - r) ** 2 < .00012) * .18 for x, y, r in ((.70, .30, .055), (.78, .52, .035), (.62, .60, .03)))
        return bant + kab - .10 * (b < boy * .06)
    rng = np.random.default_rng(tohum * 7 + len(yuz))       # tane: birbirine yaslanmış küçük küp kristaller
    adim = min(en, boy) / 11
    ton = rng.random((int(en / adim) + 1, int(boy / adim) + 1))
    i, j = (np.clip(np.floor(q / adim).astype(int), 0, m - 1) for q, m in zip((a, b), ton.shape))
    u, v = a / adim - i, b / adim - j                       # her karede bir kristal: üstü ve solu ışık, altı ve sağı gölge
    parla = np.where((v > .80) | (u < .16), .05, 0) - np.where((v < .14) | (u > .86), .13, 0)
    return parla - .10 * ton[i, j]


def _yuz_ciz(tmp, P, A, B, ton, yuz, kutu, s, k, ol, ss):
    """Dörtgen yüz: P + a·A + b·B. İki göz kaydırması x' = x + s·k·z; derinlik tamponuyla."""
    zb, img, kim = tmp
    H, W = zb.shape
    kay = lambda q: np.array([q[0] + s * k * q[2], q[1]])
    o, a2, b2 = kay(P), kay(A), kay(B)
    det = a2[0] * b2[1] - a2[1] * b2[0]
    if abs(det) < 1e-9:
        return
    kose = np.array([o, o + a2, o + b2, o + a2 + b2])
    x0, x1 = int(max(0, math.floor(kose[:, 0].min() * ol + W / 2) - 1)), int(min(W, math.ceil(kose[:, 0].max() * ol + W / 2) + 2))
    y0, y1 = int(max(0, math.floor(H / 2 - kose[:, 1].max() * ol) - 1)), int(min(H, math.ceil(H / 2 - kose[:, 1].min() * ol) + 2))
    if x1 <= x0 or y1 <= y0:
        return
    gy, gx = np.mgrid[y0:y1, x0:x1].astype(np.float64)
    dx, dy = (gx + .5 - W / 2) / ol - o[0], (H / 2 - gy - .5) / ol - o[1]
    a, b = (dx * b2[1] - dy * b2[0]) / det, (dy * a2[0] - dx * a2[1]) / det
    z = P[2] + a * A[2] + b * B[2]
    ic = (a >= 0) & (a <= 1) & (b >= 0) & (b <= 1) & (z > zb[y0:y1, x0:x1])
    if not ic.any():
        return
    la, lb = float(np.linalg.norm(A)), float(np.linalg.norm(B))
    # kâğıttaki kenar çizgisi: iki yöndeki izdüşüm yüksekliğine göre aynı kalınlık
    ha, hb = abs(det) / max(np.hypot(*b2), 1e-9), abs(det) / max(np.hypot(*a2), 1e-9)
    kalin = KENAR_MM / 25.4 * UB.DPI * ss / ol
    kenar = np.minimum(np.minimum(a, 1 - a) * ha, np.minimum(b, 1 - b) * hb) < kalin
    d = _desen(kutu["desen"], a * la, b * lb, la, lb, kutu["tohum"], yuz)
    f = ISIK_YUZ[yuz]
    alan = img[y0:y1, x0:x1]
    if img.ndim == 3:
        renk = np.clip(ton * f + d[..., None], 0, 1)
        renk[kenar] = UB._rgb("#2A3140")
    else:
        renk = np.clip(ton * f + d, .05, .985)
        renk[kenar] = .16
    alan[ic] = renk[ic]
    zb[y0:y1, x0:x1][ic] = z[ic]
    kim[y0:y1, x0:x1][ic] = 0


_ASIL_GORUNTU, _ASIL_IMZA = UB.goruntu, UB.imza


def goruntu(yapi, goz=0, k=0.0, olcek=40.0, W=400, H=400, renkli=False, ss=UB.SS, harf=True, golge=False, kimlik=False):
    """uc_boyut.goruntu ile aynı sözleşme; yapıda dolu kutu varsa onları da aynı derinlik tamponuna çizer."""
    if not getattr(yapi, "kutu", None):
        return _ASIL_GORUNTU(yapi, goz, k, olcek, W, H, renkli, ss, harf, golge, kimlik)
    s, Ws, Hs, ol = float(goz), W * ss, H * ss, olcek * ss
    zb = np.full((Hs, Ws), -1e9, np.float32)
    img = np.ones((Hs, Ws, 3) if renkli else (Hs, Ws), np.float32)
    kim = np.zeros((Hs, Ws), np.int16)
    tmp = (zb, img, kim)
    for q in yapi.kutu:
        ton = UB._rgb(q["renk"]) if renkli else q["gri"]
        P, U, V, D = q["p"], q["u"], q["v"], q["w"]
        for yuz, a in (("on", (P + D, U, V)), ("ust", (P + V, U, D)), ("sag", (P + U, D, V))):
            _yuz_ciz(tmp, *a, ton, yuz, q, s, k, ol, ss)
    for c in yapi.cubuk:
        ton = UB._rgb(c["renk"]) if renkli else c["gri"]
        for p, r in (UB._parcala(c["a"], c["b"], c["kesik"]) if c["kesik"] else [(c["a"], c["b"])]):
            UB._silindir_ciz(tmp, p, r, c["r"], ton, s, k, ol)
    for i, a in enumerate(yapi.kure):
        UB._kure_ciz(tmp, a["p"], a["r"], UB._rgb(a["renk"]) if renkli else a["gri"], i + 1, s, k, ol, a["desen"], yapi.R, renkli)
    out = img.reshape((H, ss, W, ss, 3) if renkli else (H, ss, W, ss)).mean(axis=(1, 3))
    return (out, kim) if kimlik else out


def imza(t, y):
    """Kutular ve bu dosyanın kodu da imzaya girer: küp değişince resim yeniden çizilir."""
    asil = _ASIL_IMZA(t, y)
    if not getattr(y, "kutu", None):
        return asil
    with open(__file__, "rb") as fp:
        kod = hashlib.sha1(fp.read()).hexdigest()[:12]
    veri = [asil, [sorted((k, UB._sade(v)) for k, v in q.items()) for q in y.kutu], kod]
    return hashlib.sha1(json.dumps(veri, sort_keys=True, default=str).encode()).hexdigest()[:16]


def bagla(u=None):
    """Motora kutu çizmeyi öğretir (yalnız bu çalışmada; dosyası değişmez) ve hazır sahneleri üniteye tanıtır."""
    UB.goruntu, UB.imza = goruntu, imza
    if u is not None:
        import uc_cisim
        if uc_cisim not in u.moduller:
            u.moduller = [*u.moduller, uc_cisim]


# ------------------------------------------------------------------ hazır sahneler (birim cm)

def _kupler(y, adlar, x, bosluk, z=0.0, etiketli=True):
    for i, ad in enumerate(adlar):
        a = mol_kenari(ad)
        y.kutu_ekle((x, 0, z), a, ad, etiket=MADDE[ad][0] if etiketli else None, tohum=i + 1)
        x += a * (1 + y.egim[0]) + bosluk
    return x


def mol_uclu(adlar="demir,su,tuz"):
    """1 mol demir, su ve sofra tuzu yan yana. mm_birim 10 ile basılınca küpler GERÇEK BOYDADIR."""
    y = Cisim("1 mol: " + adlar)
    _kupler(y, adlar.split(","), 0.0, .75)
    return y


def mol_gaz(adlar="demir,su,tuz"):
    """1 mol gazın küpü (22,4 L, kenar 28,2 cm) ve futbol topu; küpün sol ön köşesinde AYNI ÖLÇEKTE 1 mol katı ve sıvı küpleri."""
    y = Cisim("1 mol gaz", egik=(.34, .24))
    a = mol_kenari("gaz")
    tel = dict(r=.26, gri=.34, renk="#3D2F8C")
    for p in (0, a):
        for q in (0, a):
            for e in range(3):
                b, s = [p, q], [p, q]
                b.insert(e, 0.0), s.insert(e, a)
                y.cubuk_ekle(np.array(b) - [0, 0, a], np.array(s) - [0, 0, a], **tel)
            for w in (0, a):
                y.atom("k", (p, q, w - a), harf="", **tel)
    x = _kupler(y, adlar.split(","), 1.2, 1.0, z=-1.2, etiketli=False)
    rng, dolu = np.random.default_rng(5), []
    while len(dolu) < 15:                                   # seyrek gaz tanecikleri (temsilî): birbirine, duvara, küplere değmez
        q = 2.0 + rng.random(3) * (a - 4.0)
        if (q[1] > 6.5 or q[0] > x + 2) and all(np.linalg.norm(q - t) > 6.0 for t in dolu):
            dolu.append(q)
            y.atom("g", q - [0, 0, a], harf="", r=.72, gri=.60, renk="#13A3A6")
    r = TOP_CM / 2
    top = (a * (1 + y.egim[0] / 2) + 1.4 + r, r, -a * .5)
    y.atom("top", top, harf="", r=r, gri=.96, renk="#F7F8FA", desen="top")
    y.etiket_ekle((a / 2, 0, 0), "1 mol gaz: 22,4 L (0 °C, 1 atm)"), y.etiket_ekle(top, "futbol topu")
    return y
