#!/usr/bin/env python3
"""Matbaa ön kontrolü: PDF'i ölçer; HATA, UYARI ve BİLGİ satırları basar.

  python3 on_kontrol.py kitap.pdf [--boy 210x297] [--hedef cmyk|rgb] [--tasma 3] [--ppi 300]
      [--punto 6] [--kat 4] [--murekkep 300] [--guvenli 4] [--json rapor.json]

Çıkış kodu: 0 hata yok · 1 dosya ya da araç sorunu · 2 en az bir HATA var."""
import argparse, collections, json, math, re, shutil, subprocess, sys, tempfile
from pathlib import Path
try:
    import numpy as np, pikepdf
    from PIL import Image
except ImportError as e:
    sys.exit(f"Eksik araç: {e.name}. Önce: bash araclari_kur.sh")
MM = 72 / 25.4
IZ = 'q Q cm rg RG g k K cs CS BT Tf Tm Tj TJ \' " Do'


def olcek(m):
    a, b, c, d = (float(v) for v in list(m)[:4]); return math.sqrt(abs(a * d - b * c)) or 1e-6


def calistir(*k):
    r = subprocess.run([str(x) for x in k], capture_output=True, text=True, errors='replace'); return r.stdout, r.stderr


def rgb_mi(cs):
    if cs is None: return False
    ad = str(cs[0]) if isinstance(cs, pikepdf.Array) else str(cs)
    if ad == '/ICCBased': return int(cs[1].get('/N', 3)) == 3
    return ad in ('/DeviceRGB', '/CalRGB') or (ad == '/Indexed' and rgb_mi(cs[1]))


def gez(nesne, kaynak, s, f, R, no, derin=0):
    """İçerik akışını izler: renk işleçleri, gerçek punto, yazının mürekkep sayısı."""
    yigin, tf, tm = [], 1., 1.
    xo = kaynak.get('/XObject') if kaynak is not None else None
    uz = kaynak.get('/ColorSpace') if kaynak is not None else None
    for ins in pikepdf.parse_content_stream(nesne, IZ):
        op, a = str(ins.operator), ins.operands
        if op == 'q': yigin.append((s, f, tf))
        elif op == 'Q': s, f, tf = yigin.pop() if yigin else (s, f, tf)
        elif op == 'cm': s *= olcek(a)
        elif op in ('rg', 'RG'):
            R['rgb'] += 1
            if op == 'rg': f = None
        elif op in ('cs', 'CS'):
            ad = str(a[0]); R['rgb'] += rgb_mi(uz.get(ad) if uz is not None and ad in uz else a[0])
            if op == 'cs': f = None
        elif op == 'g': f = (0, 0, 0, 1 - float(a[0]))
        elif op in ('k', 'K'):
            c = tuple(float(v) for v in a); R['vektor'] = max(R['vektor'], sum(c) * 100)
            if op == 'k': f = c
        elif op == 'BT': tm = 1.
        elif op == 'Tf': tf = abs(float(a[1]))
        elif op == 'Tm': tm = olcek(a)
        elif op == 'Do':
            x = xo.get(str(a[0])) if xo is not None else None
            if x is not None and derin < 9 and x.get('/Subtype') == '/Form':
                gez(x, x.get('/Resources', kaynak), s * (olcek(x['/Matrix']) if '/Matrix' in x else 1), f, R, no, derin + 1)
        else:
            p = round(tf * tm * s, 1); R['punto'][p] += 1; R['punto_sayfa'].setdefault(p, no)
            if f is not None and p < 12 and sum(v > .05 for v in f) > 2: R['coklu'] += 1; R['coklu_sayfa'].add(no)


def murekkep(yol, sinir=300):
    """Sayfaları CMYK olarak dizer; (en koyu yerin toplam mürekkebi %, sayfası, sınırı aşan alanı mm²). En koyu on binde bir ayrı tutulur, alan onu da sayar.
    Boş bir sayfa da basılır: renk kodlamasının yönü (0 = mürekkepsiz mi) ondan okunur, sayfanın koyuluğundan çıkarılmaz."""
    if '-jpegcmyk' not in ''.join(calistir('pdftoppm', '-h')): return None
    with tempfile.TemporaryDirectory() as g:
        b = pikepdf.new(); b.add_blank_page(page_size=(72, 72)); b.save(g + '/bos.pdf'); k = ('-jpegcmyk', '-jpegopt', 'quality=100', '-r', '40')
        calistir('pdftoppm', *k, g + '/bos.pdf', g + '/b'); calistir('pdftoppm', *k, yol, g + '/s'); enb = (0, 0, 0); bos = next(Path(g).glob('b*.jpg'), None)
        if bos is None: return None
        ters = np.asarray(Image.open(bos)).mean() > 128
        for i, p in enumerate(sorted(Path(g).glob('s*.jpg')), 1):
            im = Image.open(p)
            if im.mode != 'CMYK': return None
            a = np.asarray(im).astype(np.float32).sum(axis=2) / 2.55
            if ters: a = 400 - a
            enb = max(enb, (float(np.percentile(a, 99.99)), i, float((a > sinir + 3).sum() * (25.4 / 40) ** 2)), key=lambda x: (x[2], x[0]))
    return enb if enb[1] else None


def kenar_yazisi(yol, kutu, pay):
    no, kesik, yakin = -1, [], []
    for m in re.finditer(r'<page width|<word xMin="([\d.-]+)" yMin="([\d.-]+)" xMax="([\d.-]+)" yMax="([\d.-]+)">([^<]*)', calistir('pdftotext', '-bbox', yol, '-')[0]):
        if m[1] is None: no += 1; continue
        x0, y0, x1, y1 = (float(m[i]) for i in range(1, 5)); a, b, c, d = kutu[min(no, len(kutu) - 1)]
        if x1 <= a or x0 >= c or y1 <= b or y0 >= d: continue
        u = min(x0 - a, c - x1, y0 - b, d - y1) / MM
        (kesik if u < 0 else yakin if u < pay else []).append((no + 1, m[5]))
    return kesik, yakin


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('pdf')
    p.add_argument('--boy', metavar='ENxBOY'); p.add_argument('--hedef', choices=['cmyk', 'rgb']); p.add_argument('--tasma', type=float, default=3)
    p.add_argument('--ppi', type=int, default=300); p.add_argument('--punto', type=float, default=6); p.add_argument('--kat', type=int, default=4)
    p.add_argument('--murekkep', type=float, default=300); p.add_argument('--guvenli', type=float, default=4); p.add_argument('--json')
    a = p.parse_args(); yol = Path(a.pdf)
    if not yol.is_file(): sys.exit(f'Dosya yok: {yol}')
    eksik = [t for t in ('pdffonts', 'pdfimages', 'pdftotext', 'pdftoppm') if not shutil.which(t)]
    if eksik: sys.exit(f'Eksik araç: {", ".join(eksik)}. Önce: bash araclari_kur.sh')
    S, O = [], {}; de = lambda tur, metin: S.append((tur, metin))
    pdf = pikepdf.open(yol); n = len(pdf.pages); kok = pdf.Root; hedef = a.hedef or ('cmyk' if '/OutputIntents' in kok else 'rgb')
    O['sayfa'], O['mb'] = n, round(yol.stat().st_size / 1e6, 1)
    de('BİLGİ' if n % a.kat == 0 else 'UYARI', f'Sayfa sayısı {n}' + ('' if n % a.kat == 0 else f': {a.kat} katı değil, {-n % a.kat} sayfa eklenmeli'))
    # kutular
    boylar, taz, kutu, yok, bag = collections.Counter(), 99., [], 0, 0
    for s in pdf.pages:
        mb = [float(v) for v in s.mediabox]; tb, bb = s.obj.get('/TrimBox'), s.obj.get('/BleedBox'); yok += tb is None; bag += '/Annots' in s.obj
        t = [float(v) for v in (tb if tb is not None else mb)]; b = [float(v) for v in (bb if bb is not None else t)]
        boylar[(round((t[2] - t[0]) / MM, 1), round((t[3] - t[1]) / MM, 1))] += 1
        taz = min(taz, (t[0] - b[0]) / MM, (t[1] - b[1]) / MM, (b[2] - t[2]) / MM, (b[3] - t[3]) / MM); kutu.append((t[0] - mb[0], mb[3] - t[3], t[2] - mb[0], mb[3] - t[1]))
    O['kesim'], O['tasma'] = ' ve '.join(f'{x:g}×{y:g}' for x, y in boylar), round(taz, 2)
    if yok: de('HATA', f'Kesim kutusu (TrimBox) {yok} sayfada yok')
    if len(boylar) > 1: de('HATA', f'Sayfa boyları farklı: {O["kesim"]} mm')
    if a.boy and any(abs(x - y) > .5 for x, y in zip(boylar.most_common(1)[0][0], (float(v) for v in a.boy.lower().split('x')))): de('HATA', f'Kesim {O["kesim"]} mm, istenen {a.boy}')
    de('HATA' if taz < a.tasma - .1 else 'BİLGİ', f'Kesim {O["kesim"]} mm · en az taşma {taz:.1f} mm (istenen {a.tasma:g})')
    # fontlar
    f = calistir('pdffonts', yol)[0].splitlines()[2:]; t3 = [l for l in f if re.search(r'\sType 3\s', l)]
    acik = [l.split()[0] for l in f if (m := re.search(r'(yes|no)\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$', l)) and m[1] == 'no']; O['font'], O['type3'] = len(f), len(t3)
    if t3: de('HATA', f'Type 3 font: {len(t3)} (değişken font ya da emoji olabilir)')
    if acik: de('HATA', f'Gömülmemiş font: {", ".join(acik[:4])}')
    if not t3 and not acik: de('BİLGİ', f'{len(f)} font gömülü, Type 3 yok')
    # görseller
    im = []
    for l in calistir('pdfimages', '-list', yol)[0].splitlines()[2:]:
        q = l.split()
        if len(q) > 13 and q[2] == 'image' and q[12].isdigit(): im.append((min(int(q[12]), int(q[13])), int(q[0]), q[5], int(q[6]), int(q[3]) * int(q[4])))
    dusuk = [x for x in im if x[0] < a.ppi]; rgbg = [x for x in im if x[3] == 3 and x[2] != 'cmyk']; O['gorsel'], O['ppi'] = len(im), min((x[0] for x in im), default=None)
    if dusuk: de('HATA', f'{len(dusuk)} görsel {a.ppi} ppi altında; en düşük {min(dusuk)[0]} ppi (s. {min(dusuk)[1]})')
    elif im: de('BİLGİ', f'{len(im)} görsel · en düşük {O["ppi"]} ppi')
    # içerik: renk ve punto
    R = dict(rgb=0, vektor=0., punto=collections.Counter(), punto_sayfa={}, coklu=0, coklu_sayfa=set())
    for i, s in enumerate(pdf.pages, 1): gez(s, s.obj.get('/Resources'), 1., (0, 0, 0, 1), R, i)
    gecis = grup = 0
    for o in pdf.objects:
        if isinstance(o, (pikepdf.Dictionary, pikepdf.Stream)):
            sh = o if '/ShadingType' in o else o.get('/Shading'); g = o.get('/Group')
            gecis += isinstance(sh, (pikepdf.Dictionary, pikepdf.Stream)) and '/ShadingType' in sh and rgb_mi(sh.get('/ColorSpace'))
            grup += isinstance(g, pikepdf.Dictionary) and rgb_mi(g.get('/CS'))
    O['rgb_kalan'] = dict(renk=R['rgb'], gorsel=len(rgbg), gecis=gecis, grup=grup); kalan = ' · '.join(f'{k} {v}' for k, v in O['rgb_kalan'].items() if v)
    if hedef == 'rgb': de('UYARI', f'Renkler RGB ({kalan or "renk yok"}): matbaadan önce baskiya_hazirla.py çalıştır')
    else:
        de('HATA' if kalan else 'BİLGİ', f'RGB kalan öge: {kalan or "yok"}')
        if '/OutputIntents' not in kok: de('HATA', 'Baskı koşulu (OutputIntent) yok')
        x = kok.get('/Metadata'); de(*(('BİLGİ', 'PDF/X-4 etiketi var (bağımsız doğrulayıcıyla sınanmadı)') if x is not None and b'GTS_PDFXVersion' in x.read_bytes() else ('UYARI', 'PDF/X etiketi yok')))
        if bag: de('HATA', f'{bag} sayfada bağlantı/açıklama var')
        tac = murekkep(yol, a.murekkep); O['murekkep'] = round(tac[0]) if tac else None; O['vektor_murekkep'] = round(R['vektor'])
        if tac: de('HATA' if tac[2] > 2 else 'BİLGİ', f'Toplam mürekkep en çok %{tac[0]:.0f} (s. {tac[1]}), sınır %{a.murekkep:g}, aşan alan {tac[2]:.1f} mm²')
        O['cok_murekkepli_yazi'] = R['coklu']
        if R['coklu']: de('UYARI', f'12 puntodan küçük {R["coklu"]} yazı parçası 3 ya da 4 mürekkeple basılacak (s. {", ".join(map(str, sorted(R["coklu_sayfa"])[:8]))}…): rengi sadeleştir')
    pt = {k: v for k, v in R['punto'].items() if k > .5}; O['en_kucuk_punto'] = min(pt, default=None); kck = sum(v for k, v in pt.items() if k < a.punto)
    if pt: de('UYARI' if kck else 'BİLGİ', f'En küçük yazı {min(pt):g} punto (s. {R["punto_sayfa"][min(pt)]})' + (f'; {kck} parça {a.punto:g} puntonun altında' if kck else ''))
    kesik, yakin = kenar_yazisi(yol, kutu, a.guvenli); O['kesilen_yazi'], O['kenara_yakin_yazi'] = len(kesik), len(yakin); orn = lambda l: ', '.join(f's.{i} “{w}”' for i, w in l[:3])
    if kesik: de('UYARI', f'Kesim çizgisine değen {len(kesik)} sözcük: {orn(kesik)}')
    if yakin: de('UYARI', f'Kesime {a.guvenli:g} mm’den yakın {len(yakin)} sözcük: {orn(yakin)}')
    sira = {'HATA': 0, 'UYARI': 1, 'BİLGİ': 2}; S.sort(key=lambda x: sira[x[0]]); say = collections.Counter(x[0] for x in S)
    print(f'ÖN KONTROL · {yol.name} · hedef {hedef.upper()} · {say["HATA"]} hata, {say["UYARI"]} uyarı')
    for t, m in S: print(f'  {t:6} {m}')
    if a.json: Path(a.json).write_text(json.dumps(dict(dosya=yol.name, olcum=O, satirlar=S), ensure_ascii=False, indent=1))
    return 2 if say['HATA'] else 0


if __name__ == '__main__': sys.exit(main())
