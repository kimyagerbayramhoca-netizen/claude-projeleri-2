#!/usr/bin/env python3
"""Akıl haritası üreteci: JSON içerik -> vektör PDF / SVG (konu ve ünite özetleri).

  python3 akil_haritasi.py harita.json -o harita.pdf                  dolu harita
  python3 akil_haritasi.py harita.json -o harita-b.pdf --bosluklu     [[...]] yerleri boş kutu olur
  Öteki seçenekler: --en 210 --boy 297 (mm) · --basliksiz (ünite sayfasına gömmek için) · --svg · --png

İçerik biçimi için assets/akil-haritasi-ornek.json dosyasına bak.
İşaretleme: H_2O alt simge · Ca^{2+} üst simge · ^{23}_{11}Na üst üste · [[cevap]] boşluk · ~ bölünmez aralık
Çıkış kodu: 0 temiz · 1 girdi ya da ortam hatası · 2 sığmadı, taştı, çakıştı ya da font hatası
Dallar saat yönünde dizilir: sol üst, sağ üst, sağ orta, sağ alt, sol alt, sol orta.
"""
import argparse, json, math, re, shutil, subprocess, sys, tempfile
from html import escape
from pathlib import Path

try:
    from PIL import ImageFont
except ImportError:
    sys.exit('Pillow gerekli: pip install pillow')

PT = 3.5278      # 1 punto kaç birim (1 birim = 0,1 mm)
KUCUK = 0.68     # alt ve üst simge oranı
SIYAH = '#000'   # gövde yazısı saf siyah: baskıda yalnız K kalıbına çevrilebilsin
MUREKKEP, MA, MK = '#1F2D36', '#14808F', '#0B4F59'
RENKLER = {      # ana (çizgi), koyu (başlık yazısı), açık (kart zemini)
    'cini': (MA, MK, '#E6F4F6'), 'nar': ('#C0392B', '#7E1F16', '#FCEDEA'),
    'gece': ('#2F5DA8', '#1B3766', '#E9F0FA'), 'safran': ('#D08700', '#6E4700', '#FDF4DF'),
    'mor': ('#7B4FA3', '#4C2D6B', '#F3EDF8'), 'zeytin': ('#5E8C31', '#35531A', '#EFF6E6'),
    'gul': ('#BF4F7A', '#762746', '#FBECF2'), 'toprak': ('#99592C', '#5A3216', '#F8EFE7')}
SIRA = list(RENKLER)
AILE = {'N': 'Nunito', 'B': 'Baloo Bhaijaan 2'}
AGIRLIK = (('extrabold', 800), ('800', 800), ('semibold', 600), ('600', 600), ('bold', 700), ('700', 700))
GEREKEN = [('N', 600), ('N', 700), ('N', 800), ('B', 800)]


class Hata(Exception):
    def __init__(self, mesaj, kod=1):
        super().__init__(mesaj)
        self.kod = kod


def daire(x, y, r, dolgu, cizgi=None, kal=5):
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{dolgu}"'
            + (f' stroke="{cizgi}" stroke-width="{kal:.1f}"' if cizgi else '') + '/>')


SIMGE = {        # 100x100 kutuda küçük simgeler; a = ana, k = koyu renk
    'atom': lambda a, k: ''.join(f'<ellipse cx="50" cy="50" rx="45" ry="17" fill="none" stroke="{a}" stroke-width="6" transform="rotate({r} 50 50)"/>' for r in (0, 60, 120)) + daire(50, 50, 10, k),
    'cekirdek': lambda a, k: ''.join(daire(x, y, 17, r, '#fff', 3) for x, y, r in ((36, 32, a), (64, 32, k), (22, 56, k), (78, 56, a), (36, 78, a), (64, 78, k), (50, 55, a))),
    'formul': lambda a, k: f'<rect x="8" y="14" width="84" height="72" rx="14" fill="#fff" stroke="{a}" stroke-width="6"/><path d="M24 42h22M24 58h22M58 50h20M68 40v20" stroke="{k}" stroke-width="7" stroke-linecap="round" fill="none"/>',
    'gosterim': lambda a, k: f'<rect x="6" y="8" width="88" height="84" rx="14" fill="#fff" stroke="{a}" stroke-width="6"/><path d="M19 45l8-21 8 21M22 38h10M20 57h14L20 77h14" stroke="{a}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M48 26l32 48M80 26L48 74" stroke="{k}" stroke-width="10" stroke-linecap="round"/>',
    'simsek': lambda a, k: f'<path d="M58 5 18 56h25l-9 39 48-55H55z" fill="{a}" stroke="{k}" stroke-width="4" stroke-linejoin="round"/>',
    'zaman': lambda a, k: daire(50, 50, 40, '#fff', a, 8) + f'<path d="M50 26v26l17 12" fill="none" stroke="{k}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
    'ikiz': lambda a, k: daire(34, 50, 28, '#fff', a, 7) + daire(66, 50, 28, 'none', k, 7) + daire(24, 50, 8, a) + daire(76, 50, 8, k),
    'katman': lambda a, k: daire(50, 50, 42, '#fff', a) + daire(50, 50, 25, 'none', a) + daire(50, 50, 9, k) + ''.join(daire(x, y, 7, k) for x, y in ((50, 8), (50, 92), (25, 50), (75, 50))),
    'merdiven': lambda a, k: f'<path d="M10 88h22V66h22V44h22V22h16" fill="none" stroke="{a}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>' + daire(21, 70, 8, k) + daire(65, 26, 8, k),
    'bag': lambda a, k: f'<path d="M34 43h32M34 57h32" stroke="{k}" stroke-width="7"/>' + daire(22, 50, 19, a) + daire(78, 50, 18, '#fff', a, 7),
    'beher': lambda a, k: f'<path d="M22 12h56M28 12v66a10 10 0 0 0 10 10h24a10 10 0 0 0 10-10V12" fill="#fff" stroke="{k}" stroke-width="7" stroke-linecap="round"/><path d="M32 50h36v27a7 7 0 0 1-7 7H39a7 7 0 0 1-7-7z" fill="{a}"/>',
    'terazi': lambda a, k: f'<path d="M50 12v74M28 88h44M14 28h72" stroke="{k}" stroke-width="7" stroke-linecap="round" fill="none"/><path d="M14 28 2 58h24zM86 28 74 58h24z" fill="{a}"/>',
    'mercek': lambda a, k: daire(42, 42, 30, '#fff', a, 8) + f'<path d="M65 65l26 26" stroke="{k}" stroke-width="11" stroke-linecap="round"/>',
    'isi': lambda a, k: f'<path d="M50 6c6 20 30 30 30 56a30 30 0 0 1-60 0c0-14 8-22 14-32 4 8 8 12 12 12 2-14-2-24 4-36z" fill="{a}" stroke="{k}" stroke-width="4" stroke-linejoin="round"/>',
    'yaprak': lambda a, k: f'<path d="M14 84C10 36 40 12 88 12c2 50-24 78-74 72z" fill="{a}"/><path d="M14 88C34 60 50 44 70 30" stroke="{k}" stroke-width="6" fill="none" stroke-linecap="round"/>',
    'etiket': lambda a, k: f'<path d="M10 45 46 9h38a7 7 0 0 1 7 7v38L55 90a7 7 0 0 1-10 0L10 55a7 7 0 0 1 0-10z" fill="#fff" stroke="{a}" stroke-width="7" stroke-linejoin="round"/>' + daire(72, 28, 8, k) + f'<path d="M34 50l17 17M47 38l17 17" stroke="{k}" stroke-width="7" stroke-linecap="round"/>',
    'isaret': lambda a, k: f'<path d="M50 7 93 50 50 93 7 50z" fill="#fff" stroke="{a}" stroke-width="9" stroke-linejoin="round"/><path d="M50 30v24" stroke="{k}" stroke-width="11" stroke-linecap="round"/>' + daire(50, 70, 6.5, k),
    'gozluk': lambda a, k: ''.join(f'<rect x="{x}" y="30" width="38" height="38" rx="15" fill="#fff" stroke="{a}" stroke-width="8"/><path d="M{x + 11} 50l9-9" stroke="{k}" stroke-width="6" stroke-linecap="round"/>' for x in (6, 56)) + f'<path d="M44 46q6-7 12 0" stroke="{k}" stroke-width="8" fill="none" stroke-linecap="round"/>',
    'kavanoz': lambda a, k: f'<path d="M32 26h36c10 5 13 11 13 20v33a12 12 0 0 1-12 12H31a12 12 0 0 1-12-12V46c0-9 3-15 13-20z" fill="#fff" stroke="{k}" stroke-width="7"/><path d="M23 56h54v22a9 9 0 0 1-9 9H32a9 9 0 0 1-9-9z" fill="{a}"/><rect x="27" y="7" width="46" height="17" rx="5" fill="{k}"/>',
    'grafik': lambda a, k: f'<path d="M24 58c14 0 12-38 28-38s12 48 36 48" stroke="{a}" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M11 10v78h80" stroke="{k}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
    'olusum': lambda a, k: daire(17, 28, 13, a) + daire(17, 72, 12, '#fff', k, 6) + f'<path d="M36 50h17M46 41l10 9-10 9" stroke="{k}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' + daire(80, 63, 13, '#fff', k, 6) + daire(77, 38, 15, a),
}

# ---------------------------------------------------------------- yazı: çözme, ölçme, sarma
KALIP = re.compile(r'\[\[(?P<b>.+?)\]\]|\^\{(?P<yu>[^}]*)\}_\{(?P<ya>[^}]*)\}'
                   r'|\^(?:\{(?P<u1>[^}]*)\}|(?P<u2>\d*[+−-]|\d+))|_(?:\{(?P<a1>[^}]*)\}|(?P<a2>\d+|[A-Za-z]))')
YIGIN_ARA = 4.5  # üst üste iki sayının rakamları arasındaki en az boşluk (0,45 mm)
SIRA_SAYISI = re.compile(r'\(?\d+\.')  # satır sonunda sonraki sözcükten ayrılmayan sıra sayısı
KUTU_NOKTA = re.compile(r'\]\]\s+(?=[.,;!?…)]|:(?!\s*(?:\d|\[\[)))')  # kutu ile noktalama arasındaki boşluk (1 : 8 gibi oran kalır)


def coz(metin):
    """Metni sözcüklere ayırır. Sözcük = parça listesi: n düz, u üst, a alt, y üst üste, b boşluk."""
    metin = KUTU_NOKTA.sub(']]', metin)
    sozcukler, acik, son = [], [], 0

    def duz(t):
        nonlocal acik
        for i, p in enumerate(t.split(' ')):
            if i and acik:
                sozcukler.append(acik)
                acik = []
            if p:
                acik.append(('n', p.replace('~', '\u00a0')))
    for m in KALIP.finditer(metin):
        duz(metin[son:m.start()])
        son, g = m.end(), m.groupdict()
        if g['b'] is not None:
            ic = []
            for i, s in enumerate(coz(g['b'])):
                ic += ([('n', ' ')] if i else []) + s
            acik.append(('b', ic))
        elif g['yu'] is not None:
            acik.append(('y', g['yu'], g['ya']))
        elif m.group()[0] == '^':
            acik.append(('u', g['u2'] if g['u1'] is None else g['u1']))
        else:
            acik.append(('a', g['a2'] if g['a1'] is None else g['a1']))
    duz(metin[son:])
    return sozcukler + ([acik] if acik else [])


def acik_metin(parcalar):
    """Sözcüğün düz yazısı; boşluk kutusunun içi dahil."""
    return ''.join(acik_metin(p[1]) if p[0] == 'b' else ''.join(p[1:]) for p in parcalar)


KUTU = (0, 1.14)          # boşluk kutusu: en az genişlik (birim), yükseklik (yazı boyunun katı)
KUTU_DIKKAT = (215, 1.52)  # "Sınavda dikkat" yazısı küçük: kutu en az 21 × 5 mm olsun ki elle yazılabilsin


class Olcer:
    def __init__(self, fontlar):
        self.f = {k: ImageFont.truetype(str(y), 1000) for k, y in fontlar.items()}
        self.on = {}
        self.kutu = KUTU

    def en(self, t, aile, w, b):
        k = (t, aile, w)
        if k not in self.on:
            self.on[k] = self.f[(aile, w)].getlength(t) / 1000
        return self.on[k] * b

    def parca(self, p, aile, w, b):
        if p[0] == 'n':
            return self.en(p[1], aile, w, b)
        if p[0] == 'b':
            return max(sum(self.parca(q, aile, 800, b) for q in p[1]) + .6 * b, 3.2 * b, self.kutu[0])
        return max(self.en(q, aile, w, b * KUCUK) for q in p[1:])

    def yigin_tabani(self, p, aile, w, b):
        """Üst üste iki sayının taban çizgileri; rakamların arasında en az YIGIN_ARA kalır."""
        ust, alt = (self.f[(aile, w)].getbbox(q, anchor='ls') for q in p[1:])
        ara = .53 * b - (ust[3] - alt[1]) / 1000 * b * KUCUK
        ek = max(0, YIGIN_ARA - ara) / 2
        return -.36 * b - ek, .17 * b + ek

    def satir(self, st, aile, b):
        return (sum(self.parca(p, aile, w, b) for s, w, _ in st for p in s)
                + sum(self.en(' ', aile, w, b) for _, w, _ in st[1:]))

    def sar(self, bolumler, b, en, aile='N'):
        """[(metin, ağırlık, renk)] bölümleri aynı paragrafta akar; satır listesi döner."""
        satirlar, st, dolu = [], [], 0
        for metin, w, renk in bolumler:
            for s in coz(metin):
                g = sum(self.parca(p, aile, w, b) for p in s)
                if g > en:
                    raise Hata(f'"{metin[:40]}": bir sözcük sütundan geniş; kısalt ya da böl.', 2)
                ara = self.en(' ', aile, w, b) if st else 0
                if st and dolu + ara + g > en:
                    tasi = st[-1:] if len(st) > 1 and SIRA_SAYISI.fullmatch(acik_metin(st[-1][0])) else []
                    if self.satir(tasi + [(s, w, renk)], aile, b) > en:
                        tasi = []
                    satirlar.append(st[:len(st) - len(tasi)])
                    st, dolu = tasi, self.satir(tasi, aile, b)
                    ara = self.en(' ', aile, w, b) if st else 0
                st.append((s, w, renk))
                dolu += ara + g
        return satirlar + ([st] if st else [])


def acik_ton(renk, oran=.45):
    """Rengin beyaza karışmış açık tonu (saydamlık kullanmadan)."""
    return '#' + ''.join(f'{round(255 - (255 - int(renk[i:i + 2], 16)) * oran):02X}' for i in (1, 3, 5))


def yaz(o, st, x, y, b, sinir, aile='N', hiza=0, bosluklu=False, vurgu=MK):
    """Bir satırı <text> yapar. hiza: 0 sol, .5 orta. Boşluk kutusu iki nüshada aynı yeri kaplar."""
    duz = []
    for i, (parcalar, w, renk) in enumerate(st):
        for p in ([('n', ' ')] if i else []) + parcalar:
            if p[0] == 'n' and duz and duz[-1][0][0] == 'n' and duz[-1][1:] == (w, renk):
                duz[-1] = (('n', duz[-1][0][1] + p[1]), w, renk)
            else:
                duz.append((p, w, renk))
    px = x - hiza * sum(o.parca(p, aile, w, b) for p, w, _ in duz)
    x0, kutu, t, d = px, [], [], {'kay': 0, 'atla': 0}

    def ekle(s, w, renk, kay, boy, dx=0):
        dx, dy = dx + d['atla'], kay - d['kay']
        d.update(kay=kay, atla=0)
        t.append(f'<tspan font-weight="{w}" fill="{renk}" font-size="{boy:.1f}"' + (f' dx="{dx:.1f}"' if abs(dx) > .05 else '')
                 + (f' dy="{dy:.2f}"' if abs(dy) > .005 else '') + f'>{escape(s)}</tspan>')

    def parca(p, w, renk):
        kb = b * KUCUK
        if p[0] == 'n':
            ekle(p[1], w, renk, 0, b)
        elif p[0] == 'y':
            gu, ga = (o.en(q, aile, w, kb) for q in p[1:])
            yu, ya = o.yigin_tabani(p, aile, w, b)
            ekle(p[1], w, renk, yu, kb, max(gu, ga) - gu)
            ekle(p[2], w, renk, ya, kb, -ga)
        else:
            ekle(p[1], w, renk, (-.36 if p[0] == 'u' else .17) * b, kb)
    for p, w, renk in duz:
        g = o.parca(p, aile, w, b)
        if p[0] == 'b':
            kutu.append(f'<rect x="{px + .08 * b:.1f}" y="{y - (.29 + o.kutu[1] / 2) * b:.1f}" width="{g - .16 * b:.1f}" height="{o.kutu[1] * b:.1f}" rx="{.24 * b:.1f}" fill="#fff"'
                        + (f' stroke="{vurgu}" stroke-width="2.5" stroke-dasharray="9 6"' if bosluklu else f' stroke="{acik_ton(vurgu)}" stroke-width="2"') + '/>')
            pay = g - sum(o.parca(q, aile, 800, b) for q in p[1])
            if bosluklu:
                d['atla'] += g
            else:
                d['atla'] += pay / 2
                for q in p[1]:
                    parca(q, 800, vurgu)
                d['atla'] += pay / 2
        else:
            parca(p, w, renk)
        px += g
    return ''.join(kutu) + (f'<text xml:space="preserve" x="{x0:.1f}" y="{y:.1f}" font-family="\'{AILE[aile]}\'" font-size="{b:.1f}" '
                            f'data-s="{sinir[0]:.0f},{sinir[1]:.0f}">{"".join(t)}</text>' if t else '')


# ---------------------------------------------------------------- dal kartı ve merkez
def dal_olc(o, dal, en, s):
    ana, koyu, _ = dal['_r']
    bb, bd, ba = 12.6 * PT * s, 10.4 * PT * s, 9.3 * PT * s
    ic = en - 116 * s
    bas = o.sar([(dal['ad'], 800, koyu)], bb, ic - (92 * s if dal.get('simge') else 0), 'B')
    hh = max(106 * s, len(bas) * 1.1 * bb + 34 * s)
    dugum, h, g = [], hh + 4 * s, .5 * bd
    for d in dal['dugumler']:
        d = {'not': d} if isinstance(d, str) else d
        ad, nt = d.get('ad', ''), d.get('not', '')
        ad += ':' if ad and nt and not nt.startswith('=') else ''
        st = o.sar([(ad, 800, koyu), (nt, 600, SIYAH)], bd, ic)
        alt = [o.sar([(a, 600, SIYAH)], ba, ic - 30 * s) for a in d.get('alt', [])]
        hd = len(st) * 1.27 * bd + sum((len(a) * 1.25 + .12) * ba for a in alt)
        dugum.append((st, alt, hd))
        h += hd
    return dict(bb=bb, bd=bd, ba=ba, bas=bas, hh=hh, dugum=dugum, g=g, h=h + g * (len(dugum) - 1) + 26 * s)


def dal_ciz(o, dal, m, x, y, en, h, no, s, bosluklu):
    ana, koyu, acik = dal['_r']
    xl, xt, sag, yb = x + 50 * s, x + 92 * s, x + en - 24 * s, y + m['hh'] / 2
    bd, ba, bb, n = m['bd'], m['ba'], m['bb'], len(m['dugum'])
    fazla = min((h - m['h']) / n, .9 * bd)       # satırdaki kartlar eşit boyda: artan yer düğümlere dağılır
    yk, govde, durak = y + m['hh'] + 4 * s + (h - m['h'] - fazla * n) / 3, [], []
    for st, alt, hd in m['dugum']:
        yk += fazla / 2
        durak.append(yk + .49 * bd)
        govde += [yaz(o, q, xt, yk + (.82 + 1.27 * j) * bd, bd, (xt, sag), 'N', 0, bosluklu, koyu) for j, q in enumerate(st)]
        ya = yk + len(st) * 1.27 * bd + .82 * ba
        for a in alt:
            govde.append(daire(xt + 10 * s, ya - .3 * ba, 5 * s, ana))
            for q in a:
                govde.append(yaz(o, q, xt + 30 * s, ya, ba, (xt, sag), 'N', 0, bosluklu, koyu))
                ya += 1.25 * ba
            ya += .12 * ba
        yk += hd + m['g'] + fazla / 2
    c = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{en:.1f}" height="{h:.1f}" rx="30" fill="{acik}" stroke="{ana}" stroke-width="4"/>',
         f'<path d="M{xl:.1f} {yb:.1f}V{durak[-1]:.1f}" stroke="{ana}" stroke-width="{8 * s:.1f}"/>']
    c += [daire(xl, q, 11 * s, '#fff', ana, 6 * s) for q in durak] + [daire(xl, yb, 31 * s, '#fff', ana, 7 * s)]
    c.append(yaz(o, [([('n', str(no))], 800, koyu)], xl, yb + .33 * bb, bb, (x, xt), 'B', .5))
    c += [yaz(o, q, xt, yb + (.33 + (j - (len(m['bas']) - 1) / 2) * 1.1) * bb, bb, (xt, sag), 'B') for j, q in enumerate(m['bas'])]
    if dal.get('simge'):
        if dal['simge'] not in SIMGE:
            raise Hata(f'"{dal["simge"]}" simgesi yok. Olanlar: {", ".join(SIMGE)}')
        c.append(f'<g transform="translate({sag - 78 * s:.1f} {yb - 39 * s:.1f}) scale({.78 * s:.3f})">{SIMGE[dal["simge"]](ana, koyu)}</g>')
    return ''.join(c + govde)


def buyuk_atom(cx, cy, b, a):
    """Temsilî atom: çekirdekte p proton (artılı) ve n nötron, çevrede katman başına verilen elektron."""
    p, n, kat = a['p'], a['n'], a['katman']
    N = p + n
    rt = min(.05 * b, .17 * b / math.sqrt(N))
    R, c = rt * 1.22 * math.sqrt(N), []
    for i, e in enumerate(kat):
        r = R + .05 * b + (.41 * b - R) * (i + 1) / len(kat)
        c.append(daire(cx, cy, r, 'none', '#7FB5BE', 4))
        c += [daire(cx + r * math.cos(2 * math.pi * j / e + .6 * i + .5), cy + r * math.sin(2 * math.pi * j / e + .6 * i + .5), .034 * b, MA, '#fff', 3) for j in range(e)]
    for i in reversed(range(N)):
        q, t = .92 * R * math.sqrt((i + .5) / N), i * 2.39996
        x, y, arti = cx + q * math.cos(t), cy + q * math.sin(t), (i + 1) * p // N > i * p // N
        c.append(daire(x, y, rt, '#C0392B' if arti else '#8C9CA6', '#fff', 2.5))
        if arti:
            c.append(f'<path d="M{x - .45 * rt:.1f} {y:.1f}h{.9 * rt:.1f}M{x:.1f} {y - .45 * rt:.1f}v{.9 * rt:.1f}" stroke="#fff" stroke-width="{.26 * rt:.1f}"/>')
    return ''.join(c)


def resim_ciz(mrk, cx, cy, b, klasor):
    s = mrk['sekil']
    if s == 'atom':
        return buyuk_atom(cx, cy, b, mrk.get('atom') or {'p': 6, 'n': 6, 'katman': [2, 4]})
    if s in SIMGE:
        return f'<g transform="translate({cx - b / 2:.1f} {cy - b / 2:.1f}) scale({b / 100:.3f})">{SIMGE[s](MA, MK)}</g>'
    yol = Path(klasor) / s
    if not yol.is_file():
        raise Hata(f'Merkez şekli bulunamadı: {s} (yerleşik ad ya da .svg yolu ver)')
    ham = yol.read_text('utf-8')
    if re.search(r'<script|<foreignObject|<image|filter|@import|https?://(?!www\.w3\.org)', ham):
        raise Hata(f'{s}: betik, gömülü resim, filter ya da dış bağlantı içeriyor; düz vektör SVG gerekir.')
    m = re.search(r'<svg[^>]*?viewBox="([^"]+)"[^>]*>(.*)</svg>', ham, re.S)
    if not m:
        raise Hata(f'{s}: viewBox bulunamadı.')
    return f'<svg x="{cx - b / 2:.1f}" y="{cy - b / 2:.1f}" width="{b:.1f}" height="{b:.1f}" viewBox="{m[1]}">{m[2]}</svg>'


def merkez_olc(o, mrk, en):
    ic = en - 44
    b = min(30 * PT, ic / max(o.en(k, 'B', 800, 1) for k in mrk['ad'].split()))
    bolum = [(q, 8.4 * PT, 'N', 1.35, 0) for q in o.sar([(mrk.get('sekil_notu', ''), 600, SIYAH)], 8.4 * PT, ic)]
    bolum += [(q, b, 'B', 1.12, 0) for q in o.sar([(mrk['ad'], 800, MUREKKEP)], b, ic + 1, 'B')]
    bolum += [(q, 9.8 * PT, 'N', 1.3, 0) for q in o.sar([(mrk.get('alt', ''), 700, SIYAH)], 9.8 * PT, ic)]
    for f in mrk.get('formuller', []):
        bolum += [(q, 11.5 * PT, 'N', 1.85, 1) for q in o.sar([(f, 800, MK)], 11.5 * PT, ic - 30)]
    return bolum, sum(q[1] * q[3] for q in bolum)


def dal_yolu(x0, y0, x1, y1, renk, dikey, a=15, b=7):
    """Merkezden karta incelen dal; dolgu yolu olduğu için her boyda temiz basılır."""
    if dikey:
        m = (y0 + y1) / 2
        d = f'M{x0 - a:.1f} {y0:.1f}C{x0 - a:.1f} {m:.1f} {x1 - b:.1f} {m:.1f} {x1 - b:.1f} {y1:.1f}H{x1 + b:.1f}C{x1 + b:.1f} {m:.1f} {x0 + a:.1f} {m:.1f} {x0 + a:.1f} {y0:.1f}Z'
    else:
        m = (x0 + x1) / 2
        d = f'M{x0:.1f} {y0 - a:.1f}C{m:.1f} {y0 - a:.1f} {m:.1f} {y1 - b:.1f} {x1:.1f} {y1 - b:.1f}V{y1 + b:.1f}C{m:.1f} {y1 + b:.1f} {m:.1f} {y0 + a:.1f} {x0:.1f} {y0 + a:.1f}Z'
    return f'<path d="{d}" fill="{renk}"/>'


# ---------------------------------------------------------------- sayfa yerleşimi
def haritala(o, v, W, H, basliksiz, bosluklu, klasor):
    dallar, mrk, n = v['dallar'], v['merkez'], len(v['dallar'])
    if not 4 <= n <= 8:
        raise Hata(f'{n} ana dal var; 4-8 olmalı (en okunaklısı 5-7). Dalları birleştir ya da konuyu böl.')
    for i, d in enumerate(dallar):
        if not 1 <= len(d['dugumler']) <= 6:
            raise Hata(f'"{d["ad"]}" dalında {len(d["dugumler"])} düğüm var; 2-5 hedefle, en çok 6.')
        d['_r'] = RENKLER[d.get('renk') or SIRA[i]]
    K = 20 if basliksiz else 95
    c, ust, alt = [], (16 if basliksiz else 296), H - (16 if basliksiz else 134)

    def tek(metin, w, renk, b, x, y, en, aile='N', hiza=0):
        c.append(yaz(o, o.sar([(metin, w, renk)], b, en, aile)[0], x, y, b, (x - en * hiza, x + en * (1 - hiza)), aile, hiza))
    if not basliksiz:
        if v.get('ust'):
            tek(v['ust'], 700, SIYAH, 10 * PT, K, 124, W * .6)
        tek(v['baslik'], 800, MUREKKEP, min(31 * PT, W * .68 / o.en(v['baslik'], 'B', 800, 1)), K, 226, W * .7, 'B')
        etiket = 'AKIL HARİTASI' + (' · BOŞLUKLU' if bosluklu else '')
        g = o.en(etiket, 'N', 800, 9 * PT) + 54
        c.append(f'<rect x="{W - K - g:.1f}" y="92" width="{g:.1f}" height="54" rx="27" fill="#fff" stroke="{MUREKKEP}" stroke-width="4"/>')
        tek(etiket, 800, MUREKKEP, 9 * PT, W - K - g / 2, 130, g, 'N', .5)
        pr = (W - 2 * K + 8) / n
        c += [f'<rect x="{K + i * pr:.1f}" y="262" width="{pr - 8:.1f}" height="9" rx="4.5" fill="{d["_r"][0]}"/>' for i, d in enumerate(dallar)]
        dip = v.get('alt_not') or ('Kutuları kitaba bakmadan doldur, sonra dolu haritayla karşılaştır.' if bosluklu else '')
        if dip:
            tek(dip, 600, SIYAH, 8.2 * PT, K, H - 88, W - 2 * K)
    if v.get('dikkat'):
        b, k, ar = 9.6 * PT, len(v['dikkat']), 1.66
        o.kutu = KUTU_DIKKAT
        kol = (W - 2 * K - 56 - 40 * (k - 1)) / k
        sts = [o.sar([(m, 600, SIYAH)], b, kol - 30) for m in v['dikkat']]
        h = 100 + max(map(len, sts)) * ar * b
        y = alt - h
        alt, ux = y - 30, K + 52
        c.append(f'<rect x="{K}" y="{y:.1f}" width="{W - 2 * K:.1f}" height="{h:.1f}" rx="26" fill="#FFF8E6" stroke="#D08700" stroke-width="4"/>'
                 f'<path d="M{ux} {y + 20:.1f}l30 52h-60z" fill="#fff" stroke="#C0392B" stroke-width="7" stroke-linejoin="round"/>'
                 f'<path d="M{ux} {y + 39:.1f}v14" stroke="#C0392B" stroke-width="7" stroke-linecap="round"/>' + daire(ux, y + 64, 4, '#C0392B'))
        tek(v.get('dikkat_baslik', 'Sınavda dikkat'), 800, '#7E1F16', 12.5 * PT, K + 96, y + 64, W / 2, 'B')
        for i, sts_i in enumerate(sts):
            x = K + 28 + i * (kol + 40)
            c.append(daire(x + 8, y + 88 + (ar / 2 - .02) * b, 7, '#C0392B'))
            c += [yaz(o, q, x + 28, y + 88 + (ar / 2 + .29 + ar * j) * b, b, (x, x + kol + 6), 'N', 0, bosluklu, '#7E1F16') for j, q in enumerate(sts_i)]
        o.kutu = KUTU
    sg = (n - 3) // 2                                      # sağ ortadaki dal sayısı
    SAG, BR, BL, SOL = list(range(2, 2 + sg)), 2 + sg, 3 + sg, list(range(n - 1, 3 + sg, -1))
    genis, dar = (W - 2 * K - 56) / 2, (W - 2 * K - .23 * W) / 2
    mx0, mx1 = K + (dar if SOL else 0), W - K - (dar if SAG else 0)
    men, mcx, resim = min(mx1 - mx0 - 110, 640), (mx0 + mx1) / 2, mrk.get('sekil')
    bolum, myh = merkez_olc(o, mrk, men)
    alan, G, YAN, fark, son = alt - ust, 84, 40, None, ''
    enler = [genis if i in (0, 1, BR, BL) else dar for i in range(n)]
    for s in [q / 100 for q in range(140, 85, -2)]:        # en büyük yazıdan küçüğe: ilk sığan kalır
        try:
            om = [dal_olc(o, d, enler[i], s) for i, d in enumerate(dallar)]
        except Hata as e:
            son = str(e)
            continue
        hu, ha = max(om[0]['h'], om[1]['h']), max(om[BR]['h'], om[BL]['h'])
        ho = max([sum(om[i]['h'] for i in L) + YAN * (len(L) - 1) for L in (SAG, SOL) if L] + [myh + 60 + (200 if resim else 0)])
        fark = hu + ho + ha + 2 * G - alan
        if fark <= 0:
            break
    else:
        raise Hata('Sığmadı: ' + (f'en küçük yazıda (8 punto) bile {fark / 10:.0f} mm fazla. Düğüm sil, metni kısalt ya da konuyu iki haritaya böl.' if fark else son), 2)
    ek = min(-fark / 4, 40)
    pay3 = (-fark - 2 * ek) / 3
    G, hu, ho, ha = G + ek, hu + pay3, ho + pay3, ha + pay3
    yo = ust + hu + G
    ya = yo + ho + G
    yer = {0: (K, ust, hu), 1: (W - K - genis, ust, hu), BR: (W - K - genis, ya, ha), BL: (K, ya, ha)}
    for L, x in ((SAG, W - K - dar), (SOL, K)):
        if L:
            bos = ho - sum(om[i]['h'] for i in L) - YAN * (len(L) - 1)
            p = min(bos / len(L), 90)
            y = yo + (bos - p * len(L)) / 2
            for i in L:
                yer[i] = (x, y, om[i]['h'] + p)
                y += om[i]['h'] + p + YAN
    rb = min(men - 40, ho - myh - 60) if resim else 0
    mh = myh + rb + 60
    my, yollar, nokta = yo + (ho - mh) / 2, [], []
    for i, d in enumerate(dallar):
        (x, y, h), en = yer[i], enler[i]
        yon, dikey = (-1 if x + en / 2 < W / 2 else 1), i in (0, 1, BR, BL)
        if dikey:
            x0, y0, y1 = mcx + yon * men * .27, (my if i < 2 else my + mh), (y + h if i < 2 else y)
            x1 = min(max(mcx + yon * men * .52, x + 70), x + en - 70)
        else:
            x0, x1, y1 = mcx + yon * men / 2, (x + en if yon < 0 else x), y + h / 2
            y0 = min(max(y1, my + 90), my + mh - 90)
        yollar.append(dal_yolu(x0, y0, x1, y1, d['_r'][0], dikey))
        nokta += [daire(q, r, 13, '#fff', d['_r'][0], 8) for q, r in ((x0, y0), (x1, y1))]
    c += yollar + [dal_ciz(o, d, om[i], yer[i][0], yer[i][1], enler[i], yer[i][2], i + 1, s, bosluklu) for i, d in enumerate(dallar)]
    c.append(f'<rect x="{mcx - men / 2:.1f}" y="{my:.1f}" width="{men:.1f}" height="{mh:.1f}" rx="56" fill="#fff" stroke="{MUREKKEP}" stroke-width="7"/>')
    yk = my + 28
    if resim:
        c.append(resim_ciz(mrk, mcx, yk + rb / 2, rb, klasor))
        yk += rb + 4
    for st, b, aile, ar, kutulu in bolum:
        if kutulu:
            g = o.satir(st, aile, b) + 48
            c.append(f'<rect x="{mcx - g / 2:.1f}" y="{yk + .14 * b:.1f}" width="{g:.1f}" height="{(ar - .28) * b:.1f}" rx="{.5 * b:.1f}" fill="#E6F4F6"/>')
        c.append(yaz(o, st, mcx, yk + (ar / 2 + .35) * b, b, (mcx - men / 2, mcx + men / 2), aile, .5, bosluklu))
        yk += ar * b
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" width="{W / 10:g}mm" height="{H / 10:g}mm" role="img" '
           f'aria-label="{escape(v.get("baslik", mrk["ad"]))} akıl haritası">' + ''.join(c + nokta) + '</svg>')
    return svg, f'{n} dal · {sum(len(d["dugumler"]) for d in dallar)} düğüm · yazı {10.4 * s:.1f} pt (en küçük {min(9.3 * s, 8.2):.1f})'


def acik_cevaplar(v):
    """Boş haritada cevabı başka yerde açık yazan boşluklar. Yalnız sayı ve bağıntıya bakar (6,02·10^{23}, m / M);
    genel sözcükler (proton, mol) haritada zaten geçer, onlar sayılmaz."""
    yazi = []

    def gez(x):
        if isinstance(x, str):
            yazi.append(x)
        for a in x.values() if isinstance(x, dict) else x if isinstance(x, list) else ():
            gez(a)
    gez(v)
    duz = lambda t: re.sub(r'\s*([/·=×+−])\s*', r'\1', re.sub(r'[{}]', '', t.replace('~', ' ')))
    acik = [duz(re.sub(r'\[\[.+?\]\]', '\u25a1', t)) for t in yazi]
    cevap = dict.fromkeys(m for t in yazi for m in re.findall(r'\[\[(.+?)\]\]', t))
    return [m for m in cevap if len(duz(m)) > 2 and re.search(r'[\d/·=×]', m)
            and any(re.search(rf'(?<![\w,.]){re.escape(duz(m))}(?![\w])', t) for t in acik)]


# ---------------------------------------------------------------- tarayıcı: gerçek ölçüyle denetim, PDF, önizleme
JS = r'''
const {chromium}=require('playwright');const [,,html,pdf,png,en,boy]=process.argv;
(async()=>{const t=await chromium.launch();
const s=await t.newPage({viewport:{width:Math.round(en*96/25.4),height:Math.round(boy*96/25.4)},deviceScaleFactor:2});
await s.goto(html);await s.evaluate(()=>document.fonts.ready.then(()=>1));
const hata=await s.evaluate(()=>{const V=document.querySelector('svg').viewBox.baseVal,h=[];
 for(const f of document.fonts)if(f.status==='error')h.push('font yüklenemedi: '+f.family+' '+f.weight);
 const T=[...document.querySelectorAll('text[data-s]')].map(e=>{const b=e.getBBox(),y=+e.getAttribute('y'),p=+e.getAttribute('font-size');
  return{x0:b.x,x1:b.x+b.width,y0:y-.74*p,y1:y+.2*p,s:e.dataset.s.split(',').map(Number),m:e.textContent.trim().slice(0,38)}});
 for(const a of T){if(a.x0<0||a.y0<0||a.x1>V.width||a.y1>V.height)h.push('sayfa dışı: '+a.m);
  const f=Math.max(a.s[0]-a.x0,a.x1-a.s[1]);if(f>5)h.push('kutudan '+(f/10).toFixed(1)+' mm taştı: '+a.m);}
 for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++){const a=T[i],b=T[j];
  if(Math.min(a.x1,b.x1)-Math.max(a.x0,b.x0)>4&&Math.min(a.y1,b.y1)-Math.max(a.y0,b.y0)>3)h.push('çakışma: '+a.m+' | '+b.m);}
 return h;});
if(pdf)await s.pdf({path:pdf,width:en+'mm',height:boy+'mm',printBackground:true,pageRanges:'1'});
if(png)await s.screenshot({path:png});
await t.close();console.log(JSON.stringify(hata));})().catch(e=>{console.error(e.message);process.exit(1)});
'''


def bas(svg, fontlar, pdf, png, en, boy):
    yuz = ''.join(f'@font-face{{font-family:"{AILE[a]}";font-weight:{w};src:url("{y.resolve().as_uri()}")}}' for (a, w), y in fontlar.items())
    with tempfile.TemporaryDirectory() as gec:
        h, j = Path(gec) / 'harita.html', Path(gec) / 'bas.cjs'
        h.write_text(f'<!doctype html><html lang="tr"><meta charset="utf-8"><style>{yuz}html,body{{margin:0}}svg{{display:block}}</style><body>{svg}</body></html>', 'utf-8')
        j.write_text(JS, 'utf-8')
        r = subprocess.run(['node', str(j), h.as_uri(), pdf or '', png or '', f'{en:g}', f'{boy:g}'], capture_output=True, text=True, timeout=180)
    if r.returncode:
        raise Hata('Tarayıcı çalışmadı: ' + r.stderr.strip()[:300])
    hatalar = json.loads(r.stdout.strip().splitlines()[-1])
    if pdf and shutil.which('pdffonts'):
        fl = subprocess.run(['pdffonts', pdf], capture_output=True, text=True).stdout.splitlines()[2:]
        if any('Type 3' in q for q in fl):
            hatalar.append('PDF\'te Type 3 font var (değişken font ya da konturlu yazı).')
        yabanci = sorted({q.split()[0].split('+')[-1] for q in fl if not re.search('Nunito|Baloo', q)})
        if yabanci:
            hatalar.append('Fontta olmayan karakter var; yedek font girdi: ' + ', '.join(yabanci))
    return hatalar


def fontlari_bul(verilen):
    kokler = [Path.cwd(), *Path.cwd().parents, *Path(__file__).resolve().parents]
    kls = Path(verilen) if verilen else next((q for k in kokler for q in (k / 'kitap/fontlar', k / 'fontlar') if q.is_dir()), None)
    if not kls or not kls.is_dir():
        raise Hata('Yazı tipi klasörü yok; --fontlar ile ver (Nunito ve Baloo Bhaijaan 2, statik TTF).')
    bul = {}
    for y in sorted(kls.rglob('*.ttf')):
        ad = re.sub(r'[^a-z0-9]', '', y.stem.lower())
        if 'italic' in ad or 'wght' in ad or 'variable' in ad:      # değişken font PDF'te Type 3 olur
            continue
        aile = 'B' if 'baloobhaijaan2' in ad else 'N' if ad.startswith('nunito') and 'sans' not in ad else None
        w = next((w for a, w in AGIRLIK if a in ad), None)
        if (aile, w) in GEREKEN:
            bul.setdefault((aile, w), y)
    eksik = [f'{AILE[a]} {w}' for a, w in GEREKEN if (a, w) not in bul]
    if eksik:
        raise Hata(f'{kls} içinde statik TTF eksik: ' + ', '.join(eksik))
    return bul


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('json')
    p.add_argument('-o', '--pdf')
    for ad in ('--svg', '--png', '--fontlar'):
        p.add_argument(ad)
    p.add_argument('--bosluklu', action='store_true')
    p.add_argument('--basliksiz', action='store_true')
    p.add_argument('--en', type=float, default=210)
    p.add_argument('--boy', type=float, default=297)
    a = p.parse_args()
    try:
        v = json.loads(Path(a.json).read_text('utf-8'))
        fontlar = fontlari_bul(a.fontlar)
        svg, bilgi = haritala(Olcer(fontlar), v, a.en * 10, a.boy * 10, a.basliksiz, a.bosluklu, Path(a.json).parent)
        if a.svg:
            Path(a.svg).write_text(svg, 'utf-8')
        hatalar = bas(svg, fontlar, a.pdf, a.png, a.en, a.boy)
    except Hata as e:
        print('HATA:', e, file=sys.stderr)
        return e.kod
    except (KeyError, ValueError, OSError) as e:
        print(f'HATA: girdi okunamadı ({type(e).__name__}: {e})', file=sys.stderr)
        return 1
    print(('KALDI' if hatalar else 'GEÇTİ') + f' · {bilgi} · sorun: {len(hatalar)}')
    for h in hatalar[:15]:
        print('  -', h)
    if a.bosluklu and acik_cevaplar(v):
        print('BİLGİ · cevabı haritanın başka yerinde açık yazan boşluk: ' + ', '.join(acik_cevaplar(v)) + ' (o yazıyı kaldır ya da başka sözü boş bırak)')
    return 2 if hatalar else 0


if __name__ == '__main__':
    sys.exit(main())
