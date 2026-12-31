#!/usr/bin/env python3
"""RGB kitap PDF'ini matbaa için CMYK'ya çevirir. Yazı vektör, fontlar gömülü kalır.

  python3 baskiya_hazirla.py giris.pdf -o cikis.pdf --baslik "Kitap adı"
      [--kagit kuse|hamur] [--profil matbaanin.icc] [--murekkep 300]
      [--sabit E30613=0,100,100,0] [--yazi-siniri 14] [--kesim 210x297] [--tasma 3]

Gri ve siyah renkler ile küçük koyu yazı yalnız siyah kalıba (K) gider, belirgin lacivert küçük yazı K + C olur; öteki renkler ICC ile çevrilir.
Çıkış kodu: 0 temiz · 1 girdi ya da araç hatası · 2 çevrilemeyen öge kaldı."""
import argparse, collections, datetime, io, math, sys, time, uuid
from pathlib import Path
from xml.sax.saxutils import escape
try:
    import numpy as np, pikepdf
    from PIL import Image, ImageChops, ImageCms
except ImportError as e:
    sys.exit(f"Eksik araç: {e.name}. Önce: bash araclari_kur.sh")
from pikepdf import Array, Dictionary, Name, Operator, Stream

COLORD = Path('/usr/share/color/icc/colord')
KAGIT = {'kuse': ('FOGRA39L_coated.icc', 'FOGRA39', 'Kuşe kâğıt, ofset'),
         'hamur': ('FOGRA47L_uncoated.icc', 'FOGRA47', '1. hamur kâğıt, ofset')}
MM = 72 / 25.4
# r g b → c m y k (en büyük kanaldan tam siyah ayırma); yalnız PostScript işlevli geçişlerde kullanılır
PS_CMYK = (b' 3 copy 2 copy lt { exch } if pop 2 copy lt { exch } if pop 4 1 roll'
           b' 3 index exch sub 3 1 roll 3 index exch sub 3 1 roll 3 index exch sub 3 1 roll 4 3 roll 1 exch sub ')


def olcek(m):
    a, b, c, d = (float(v) for v in list(m)[:4])
    return math.sqrt(abs(a * d - b * c)) or 1e-6


def lab(c):
    """sRGB (0–255) → CIE Lab; iki renk arasındaki görünen farkı ölçmek için."""
    c = np.asarray(c, float) / 255; c = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    x = c @ np.array([[.4124, .2126, .0193], [.3576, .7152, .1192], [.1805, .0722, .9505]]) / np.array([.9505, 1, 1.089])
    f = np.where(x > .008856, np.cbrt(x), 7.787 * x + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


class Cevirici:
    def __init__(self, pdf, profil, sinir, sabit, yazi):
        self.pdf, self.sinir, self.sabit, self.yazi = pdf, sinir * 2.55, sabit, yazi
        self.t = ImageCms.buildTransform(ImageCms.createProfile('sRGB'), str(profil), 'RGB', 'CMYK',
                                         renderingIntent=1, flags=0x2000)
        self.geri = ImageCms.buildTransform(str(profil), ImageCms.createProfile('sRGB'), 'CMYK', 'RGB', renderingIntent=1, flags=0x2000)
        self.bellek, self.bitti, self.tablo = {}, set(), None
        self.say, self.sorun = collections.Counter(), collections.Counter()

    # --- renk ---
    def dizi(self, rgb):
        """(h, w, 3) uint8 → mürekkep sınırına uyan (h, w, 4) kayan noktalı dizi (0–255)."""
        h, w = rgb.shape[:2]
        im = ImageCms.applyTransform(Image.frombytes('RGB', (w, h), rgb.tobytes()), self.t)
        a = np.frombuffer(im.tobytes(), np.uint8).reshape(h, w, 4).astype(np.float32)
        top = a.sum(axis=2); fazla = top > self.sinir
        if fazla.any():
            s = np.where(fazla, np.clip((self.sinir - a[..., 3]) / np.maximum(top - a[..., 3], 1), 0, 1), 1)
            a[..., :3] *= s[..., None]
        return a

    def renk(self, rgb):
        k = tuple(int(round(min(1, max(0, float(v))) * 255)) for v in rgb)
        if k not in self.bellek:
            sabit = next((c for s, c in self.sabit.items() if all(abs(x - y) <= 2 for x, y in zip(s, k))), None)
            if sabit is not None: c = sabit
            elif max(k) - min(k) <= 6: c = (0, 0, 0, round(1 - sum(k) / 765, 4))
            else: c = tuple(0 if v < 4 else round(float(v) / 255, 4) for v in self.dizi(np.array([[k]], np.uint8))[0, 0])
            if sabit is None and min(k) >= 215 and max(k) - min(k) > 6: c = self.acik_zemin(k, c)
            self.bellek[k] = c
        return self.bellek[k]

    def kagitta(self, n):
        """(m, 4) uint8 mürekkep → kâğıtta görünecek renk (Lab)."""
        return lab(np.asarray(ImageCms.applyTransform(Image.frombytes('CMYK', (len(n), 1), n.tobytes()), self.geri))[0])

    def acik_zemin(self, k, c):
        """Profil açık zemine gereksiz üçüncü mürekkep katar, renk griye kaçar. İki mürekkeple kâğıtta en yakın
        rengi veren karışımı dener; profilin verdiği daha yakınsa ona dokunmaz."""
        if self.tablo is None:
            a, b = (x.ravel() for x in np.meshgrid(np.arange(103), np.arange(103))); z = 0 * a  # her mürekkep %0–40
            n = np.concatenate([np.stack(q, -1) for q in ((a, b, z, z), (a, z, b, z), (z, a, b, z))]).astype(np.uint8)
            self.tablo = n, self.kagitta(n)
        n, renkler = self.tablo; hedef = lab(k); fark = ((renkler - hedef) ** 2).sum(-1); i = int(fark.argmin())
        eski = np.array([[round(v * 255) for v in c]], np.uint8)
        if fark[i] >= ((self.kagitta(eski)[0] - hedef) ** 2).sum(): return c
        self.say['iki mürekkebe indirilen açık zemin'] += 1
        return tuple(round(int(v) / 255, 4) for v in n[i])

    @staticmethod
    def koyu(rgb):
        l = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in rgb]
        return .2126 * l[0] + .7152 * l[1] + .0722 * l[2] < .05

    @staticmethod
    def yazi_rengi(rgb):
        """Küçük koyu yazı: siyah, gri ve siyaha yakın renk yalnız K; belirgin lacivert K + C (iki mürekkep)."""
        r, g, b = rgb
        if b >= .27 and r <= g <= b and b - r > 6 / 255:
            return round((b - r) / b, 4), 0, 0, round(1 - ((g + b) / 2) ** 1.5, 4)  # üs, özgün koyuluğu korur
        return 0, 0, 0, 1

    def islem(self, rgb, op, siyah=False):
        return (list(self.yazi_rengi(rgb) if siyah else self.renk(rgb)), Operator(op))

    def uzay(self, cs):
        if cs is None: return None
        ad = str(cs[0]) if isinstance(cs, Array) else str(cs)
        if ad in ('/DeviceRGB', '/RGB', '/CalRGB'): return 'RGB'
        if ad in ('/DeviceGray', '/G', '/CalGray'): return 'GRI'
        if ad in ('/DeviceCMYK', '/CMYK'): return 'CMYK'
        if ad == '/ICCBased': return {1: 'GRI', 3: 'RGB', 4: 'CMYK'}.get(int(cs[1].get('/N', 3)), 'DIGER')
        if ad in ('/Indexed', '/I'): return f'DIZIN-{self.uzay(cs[1])}'
        return 'DIGER'

    # --- içerik akışı ---
    def punto(self, liste, i, d):
        tf, tm, enb = d['tf'], 1., 0.
        for j in range(i + 1, len(liste)):
            op = str(liste[j].operator)
            if op == 'ET': break
            if op == 'Tf': tf = abs(float(liste[j].operands[1]))
            elif op == 'Tm': tm = olcek(liste[j].operands)
            elif op in ('Tj', 'TJ', "'", '"'): enb = max(enb, tf * tm * d['s'])
        return enb

    def akis(self, nesne, kaynak, s):
        liste, cikti, yigin = list(pikepdf.parse_content_stream(nesne)), [], []
        xo = kaynak.get('/XObject') if kaynak is not None else None
        uz = kaynak.get('/ColorSpace') if kaynak is not None else None
        d = dict(s=s, f=(0., 0., 0.), du='GRI', cu='GRI', tf=1.); kucuk = zorlandi = False
        for i, ins in enumerate(liste):
            if isinstance(ins, pikepdf.ContentStreamInlineImage):
                self.sorun['satır içi görsel'] += 1; cikti.append(ins); continue
            op, a, rgb = str(ins.operator), ins.operands, None
            if op in ('rg', 'RG'): rgb = tuple(float(v) for v in a)
            elif op in ('cs', 'CS'):
                ad = str(a[0]); tur = self.uzay(uz.get(ad) if uz is not None and ad in uz else a[0])
                d['du' if op == 'cs' else 'cu'] = tur
                if tur == 'RGB': rgb = (0., 0., 0.)
                elif op == 'cs': d['f'] = None
            elif op in ('sc', 'scn', 'SC', 'SCN'):
                if d['du' if op[0] == 's' else 'cu'] == 'RGB' and len(a) == 3: rgb = tuple(float(v) for v in a)
                elif op[0] == 's': d['f'] = None
            if rgb is not None:
                dolgu = op[0] in 'rcs'
                if dolgu: d['f'] = rgb
                z = dolgu and kucuk and self.koyu(rgb); zorlandi = zorlandi or z
                cikti.append(self.islem(rgb, 'k' if dolgu else 'K', z)); self.say['renk'] += 1; continue
            if op == 'q': yigin.append(dict(d))
            elif op == 'Q': d = yigin.pop() if yigin else d
            elif op == 'cm': d['s'] *= olcek(a)
            elif op == 'Tf': d['tf'] = abs(float(a[1]))
            elif op == 'g': d['f'] = (float(a[0]),) * 3; d['du'] = 'GRI'
            elif op == 'k': d['f'] = None; d['du'] = 'CMYK'
            elif op == 'Do' and xo is not None:
                x = xo.get(str(a[0]))
                if x is not None and x.get('/Subtype') == '/Form': self.form(x, d['s'], kaynak)
            cikti.append(ins)
            if op == 'BT':
                kucuk = 0 < self.punto(liste, i, d) < self.yazi; zorlandi = False
                if kucuk and d['f'] is not None and self.koyu(d['f']) and self.renk(d['f']) != (0, 0, 0, 1):
                    zorlandi = True; cikti.append(self.islem(d['f'], 'k', True)); self.say['K+C lacivert yazı' if self.yazi_rengi(d['f'])[0] else 'siyaha alınan yazı'] += 1
            elif op == 'ET':
                if zorlandi and d['f'] is not None: cikti.append(self.islem(d['f'], 'k'))
                kucuk = zorlandi = False
        return pikepdf.unparse_content_stream(cikti)

    def form(self, x, s, ust):
        if x.objgen in self.bitti: return
        self.bitti.add(x.objgen)
        if '/Matrix' in x: s *= olcek(x['/Matrix'])
        x.write(self.akis(x, x.get('/Resources', ust), s))

    # --- görsel ve renk geçişi ---
    @staticmethod
    def anaglif(a):
        """3B gözlük çizimi mi: her pikselde G = B, hem kırmızı hem camgöbeği var."""
        r, g, b = (a[..., i].astype(int) for i in range(3))
        return bool((abs(g - b) <= 6).mean() > .999 and (r - g > 60).mean() > .0005 and (g - r > 60).mean() > .0005)

    def resim(self, o):
        if self.uzay(o.get('/ColorSpace')) not in ('RGB', 'DIZIN-RGB'): return
        try: im = pikepdf.PdfImage(o).as_pil_image().convert('RGB')
        except Exception as e: self.sorun[f'görsel ({type(e).__name__})'] += 1; return
        w, h = im.size; r, g, b = im.split()
        fark = max(ImageChops.difference(r, g).getextrema()[1], ImageChops.difference(g, b).getextrema()[1])
        jpg = 'DCTDecode' in str(o.get('/Filter', '')) or w * h > 90000
        if fark <= 4: yeni, uz = g, Name.DeviceGray
        elif self.anaglif(np.asarray(im)):  # kırmızı yalnız M+Y, camgöbeği yalnız C, örtüşme yalnız K
            d = 255 - np.asarray(im).astype(int); c, my = d[..., 0], (d[..., 1] + d[..., 2]) // 2; k = np.minimum(c, my)
            a = np.stack([c - k, my - k, my - k, k], axis=2).astype(np.uint8)
            yeni, uz, jpg = Image.frombytes('CMYK', (w, h), a.tobytes()), Name.DeviceCMYK, False; self.say['3B görsel'] += 1
        else:
            a = np.clip(self.dizi(np.asarray(im)), 0, 255).astype(np.uint8)
            yeni, uz = Image.frombytes('CMYK', (w, h), a.tobytes()), Name.DeviceCMYK
        if '/Decode' in o: del o['/Decode']
        if jpg:
            buf = io.BytesIO(); yeni.save(buf, 'JPEG', quality=93, subsampling=0)
            o.write(buf.getvalue(), filter=Name.DCTDecode)
            if yeni.mode == 'CMYK': o['/Decode'] = Array([1, 0] * 4)  # Pillow CMYK JPEG'i ters yazar
        else: o.write(yeni.tobytes())
        o['/ColorSpace'] = uz; o['/BitsPerComponent'] = 8; self.say['görsel'] += 1

    def derle(self, f):
        """PDF işlevini (tür 0, 2, 3 ya da işlev dizisi) Python işlevine çevirir."""
        if isinstance(f, Array):
            p = [self.derle(g) for g in f]; return lambda x: [q(x)[0] for q in p]
        t, d = int(f['/FunctionType']), [float(v) for v in f['/Domain']]
        if t == 2:
            c0, c1 = ([float(v) for v in f.get(k, v0)] for k, v0 in (('/C0', [0]), ('/C1', [1]))); n = float(f['/N'])
            return lambda x: [a + max(x, 0) ** n * (b - a) for a, b in zip(c0, c1)]
        if t == 3:
            fs = [self.derle(g) for g in f['/Functions']]; e = [float(v) for v in f['/Encode']]
            b = [d[0]] + [float(v) for v in f['/Bounds']] + [d[1]]
            def u(x):
                k = min(sum(1 for v in b[1:-1] if x >= v), len(fs) - 1); a0, a1, e0, e1 = b[k], b[k + 1], e[2 * k], e[2 * k + 1]
                return fs[k](e0 if a1 == a0 else e0 + (x - a0) * (e1 - e0) / (a1 - a0))
            return u
        if t == 0 and int(f['/BitsPerSample']) in (8, 16):
            n, bit, r = int(f['/Size'][0]), int(f['/BitsPerSample']), [float(v) for v in f['/Range']]; m = len(r) // 2
            ham = np.frombuffer(f.read_bytes(), '>u2' if bit == 16 else np.uint8)[:n * m].reshape(n, m) / (2 ** bit - 1)
            def u(x):
                p = (min(max(x, d[0]), d[1]) - d[0]) / ((d[1] - d[0]) or 1) * (n - 1); i = int(p); v = ham[i] + (p - i) * (ham[min(i + 1, n - 1)] - ham[i])
                return [r[2 * k] + float(v[k]) * (r[2 * k + 1] - r[2 * k]) for k in range(m)]
            return u
        raise ValueError(f'işlev türü {t}')

    def islev(self, f):
        if not isinstance(f, Array) and int(f['/FunctionType']) == 4:
            g = f.read_bytes().rstrip(); j = g.rfind(b'}'); y = Stream(self.pdf, g[:j] + PS_CMYK + b'}')
            y['/FunctionType'] = 4; y['/Domain'] = Array([float(v) for v in f['/Domain']]); y['/Range'] = Array([0, 1] * 4)
            self.say['yaklaşık çevrilen geçiş'] += 1; return y
        N, g = 512, self.derle(f); d0, d1 = (float(v) for v in (f[0] if isinstance(f, Array) else f)['/Domain'])
        rgb = np.rint(np.clip([[g(d0 + (d1 - d0) * i / (N - 1)) for i in range(N)]], 0, 1) * 255).astype(np.uint8)
        if int((rgb.max(axis=2).astype(int) - rgb.min(axis=2)).max()) <= 3:
            a = np.zeros((1, N, 4)); a[..., 3] = 255 - rgb.mean(axis=2)
        else: a = self.dizi(rgb)
        y = Stream(self.pdf, np.clip(np.rint(a), 0, 255).astype(np.uint8).tobytes())
        y['/FunctionType'] = 0; y['/Domain'] = Array([d0, d1]); y['/Range'] = Array([0, 1] * 4)
        y['/Size'] = Array([N]); y['/BitsPerSample'] = 8
        return y

    def golge(self, o):
        if self.uzay(o.get('/ColorSpace')) != 'RGB': return
        try: o['/Function'] = self.islev(o['/Function'])
        except Exception as e: self.sorun[f'renk geçişi ({e})'] += 1; return
        o['/ColorSpace'] = Name.DeviceCMYK; self.say['renk geçişi'] += 1
        if '/Background' in o: o['/Background'] = Array(list(self.renk(o['/Background'])))

    def gez(self, o):
        if isinstance(o, Array): cocuk = list(o)
        elif isinstance(o, (Dictionary, Stream)):
            if '/ShadingType' in o: self.golge(o)
            elif o.get('/Subtype') == '/Image': self.resim(o)
            elif isinstance(o, Stream) and (o.get('/Subtype') == '/Form' or o.get('/PatternType') == 1): self.form(o, 1., None)
            if '/G' in o and '/BC' in o and len(o['/BC']) == 3: o['/BC'] = Array(list(self.renk(o['/BC'])))
            if o.get('/S') == '/Transparency' and self.uzay(o.get('/CS')) == 'RGB': o['/CS'] = Name.DeviceCMYK
            cocuk = [o[k] for k in list(o.keys())]
        else: return
        for c in cocuk:
            if isinstance(c, pikepdf.Object) and not c.is_indirect: self.gez(c)


def kutular(s, kesim, tasma):
    o, mb = s.obj, [float(v) for v in s.mediabox]
    if kesim or '/TrimBox' not in o:
        en, boy = [v * MM for v in kesim] if kesim else (mb[2] - mb[0], mb[3] - mb[1])
        x, y = (mb[0] + mb[2] - en) / 2, (mb[1] + mb[3] - boy) / 2
        o['/TrimBox'] = Array([round(v, 3) for v in (x, y, x + en, y + boy)])
    t = [float(v) for v in o['/TrimBox']]; p = tasma * MM
    if '/BleedBox' not in o:
        o['/BleedBox'] = Array([round(v, 3) for v in (max(mb[0], t[0] - p), max(mb[1], t[1] - p), min(mb[2], t[2] + p), min(mb[3], t[3] + p))])
    for k in ('/ArtBox', '/Annots', '/AA'):  # PDF/X: kesim alanında bağlantı ve eylem olmaz
        if k in o: del o[k]
    if '/Group' not in o: o['/Group'] = Dictionary(Type=Name.Group, S=Name.Transparency, CS=Name.DeviceCMYK)


def kunye(pdf, baslik, icc, kosul, aciklama):
    an = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0); iso = an.isoformat().replace('+00:00', 'Z')
    pdf.docinfo['/Title'] = baslik; pdf.docinfo['/Trapped'] = Name('/False')
    for k in ('/CreationDate', '/ModDate'): pdf.docinfo[k] = an.strftime("D:%Y%m%d%H%M%SZ")
    pr = Stream(pdf, icc); pr['/N'] = 4
    pdf.Root['/OutputIntents'] = Array([Dictionary(Type=Name.OutputIntent, S=Name.GTS_PDFX, OutputConditionIdentifier=kosul,
        OutputCondition=aciklama, RegistryName='http://www.color.org', Info=aciklama, DestOutputProfile=pr)])
    xmp = f'''<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?>
<x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"><rdf:Description rdf:about=""
 xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:xmp="http://ns.adobe.com/xap/1.0/" xmlns:pdf="http://ns.adobe.com/pdf/1.3/"
 xmlns:xmpMM="http://ns.adobe.com/xap/1.0/mm/" xmlns:pdfxid="http://www.npes.org/pdfx/ns/id/">
<dc:title><rdf:Alt><rdf:li xml:lang="x-default">{escape(baslik)}</rdf:li></rdf:Alt></dc:title>
<xmp:CreateDate>{iso}</xmp:CreateDate><xmp:ModifyDate>{iso}</xmp:ModifyDate><xmp:MetadataDate>{iso}</xmp:MetadataDate>
<pdf:Trapped>False</pdf:Trapped><xmpMM:DocumentID>uuid:{uuid.uuid4()}</xmpMM:DocumentID><xmpMM:VersionID>1</xmpMM:VersionID>
<xmpMM:RenditionClass>default</xmpMM:RenditionClass><pdfxid:GTS_PDFXVersion>PDF/X-4</pdfxid:GTS_PDFXVersion>
</rdf:Description></rdf:RDF></x:xmpmeta>
<?xpacket end="w"?>'''
    m = Stream(pdf, xmp.encode('utf-8')); m['/Type'] = Name.Metadata; m['/Subtype'] = Name.XML; pdf.Root['/Metadata'] = m


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('giris'); p.add_argument('-o', '--cikis', required=True); p.add_argument('--baslik')
    p.add_argument('--kagit', choices=KAGIT, default='kuse'); p.add_argument('--profil'); p.add_argument('--murekkep', type=float, default=300)
    p.add_argument('--sabit', action='append', default=[], metavar='RRGGBB=C,M,Y,K'); p.add_argument('--yazi-siniri', type=float, default=14)
    p.add_argument('--kesim', metavar='ENxBOY'); p.add_argument('--tasma', type=float, default=3)
    a = p.parse_args(); t0 = time.time()
    if not Path(a.giris).is_file(): sys.exit(f'Dosya yok: {a.giris}')
    if Path(a.giris).resolve() == Path(a.cikis).resolve(): sys.exit('Çıktı, girdinin üstüne yazılamaz.')
    yol = Path(a.profil) if a.profil else COLORD / KAGIT[a.kagit][0]
    if not yol.is_file(): sys.exit(f'Renk profili yok: {yol}. Önce: bash araclari_kur.sh ya da --profil ver.')
    icc = yol.read_bytes()
    if icc[16:20] != b'CMYK': sys.exit(f'{yol.name} bir CMYK profili değil.')
    # Kırmızı ve camgöbeği saf kalır: gözlüklü 3B sayfalarda iki renk birbirine karışmamalı
    sabit = {(255, 0, 0): (0, 1, 1, 0), (0, 255, 255): (1, 0, 0, 0)}
    for s in a.sabit:
        h, c = s.lstrip('#').split('='); sabit[tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))] = tuple(float(v) / 100 for v in c.split(','))
    pdf = pikepdf.open(a.giris); c = Cevirici(pdf, yol, a.murekkep, sabit, a.yazi_siniri)
    kesim = [float(v) for v in a.kesim.lower().split('x')] if a.kesim else None
    for s in pdf.pages:
        kay = s.obj.get('/Resources'); kay = kay if kay is not None else s.resources
        s.obj['/Contents'] = pdf.make_stream(c.akis(s, kay, 1.)); kutular(s, kesim, a.tasma)
    for o in list(pdf.objects): c.gez(o)
    for k in ('/OpenAction', '/AA', '/AcroForm'):
        if k in pdf.Root: del pdf.Root[k]
    kunye(pdf, a.baslik or str(pdf.docinfo.get('/Title', Path(a.giris).stem)), icc,
          'Custom' if a.profil else KAGIT[a.kagit][1], yol.stem if a.profil else KAGIT[a.kagit][2])
    pdf.save(a.cikis, min_version='1.6', object_stream_mode=pikepdf.ObjectStreamMode.disable, compress_streams=True)
    print(f"CMYK hazır: {len(pdf.pages)} sayfa · profil {yol.name} · {Path(a.cikis).stat().st_size / 1e6:.1f} MB · {time.time() - t0:.0f} sn")
    print('  ' + ' · '.join(f'{k} {v}' for k, v in c.say.items()) + f' · farklı renk {len(c.bellek)}')
    if c.sorun: print('  ÇEVRİLEMEYEN: ' + ' · '.join(f'{k} {v}' for k, v in c.sorun.items())); return 2
    return 0


if __name__ == '__main__': sys.exit(main())
