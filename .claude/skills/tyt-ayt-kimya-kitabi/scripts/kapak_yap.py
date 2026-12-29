#!/usr/bin/env python3
"""Kapağı tek yaprak (arka + sırt + ön) PDF yapar: taşma, kesim ve kırım çizgileri, boş barkod alanı.

  python3 kapak_yap.py kapak.json -o kapak.pdf --sirt 10.2 [--boy 210x297] [--tasma 3] [--png kapak.png] [--taslak]

Sırt genişliğini sirt_forma.py verir. Çıktı RGB'dir; sonra baskiya_hazirla.py'den geçir.
Çıkış kodu: 0 temiz · 1 girdi ya da ortam hatası · 2 yazı kutusuna sığmadı."""
import argparse, html, json, math, random, struct, subprocess, sys, tempfile
from pathlib import Path
import pikepdf
MM, PAY, ZEMIN = 72 / 25.4, 10, '#fbf6ea'
JS = """const {chromium}=require('playwright');(async()=>{const [h,o,w,b]=process.argv.slice(2);const t=await chromium.launch();const p=await t.newPage();
await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);
const r=await p.evaluate(()=>[...document.querySelectorAll('[data-ad]')].filter(e=>e.scrollHeight>e.clientHeight+2||e.scrollWidth>e.clientWidth+2).map(e=>e.dataset.ad));
await p.pdf({path:o,width:w+'mm',height:b+'mm',printBackground:true});console.log(JSON.stringify(r));await t.close()})().catch(e=>{console.error(e.message);process.exit(1)})"""


def fontlar(kls):
    """Statik TTF'ler; değişken font (fvar) PDF'te Type 3'e döner, o yüzden atlanır."""
    css = []
    for f in sorted(Path(kls).rglob('*.ttf')):
        aile = next((a for k, a in (('baloo', 'Baloo Bhaijaan 2'), ('nunito', 'Nunito')) if k in f.name.lower()), None)
        b = f.read_bytes(); t = {b[12 + 16 * i:16 + 16 * i]: struct.unpack('>I', b[20 + 16 * i:24 + 16 * i])[0] for i in range(struct.unpack('>H', b[4:6])[0])}
        if not aile or b'fvar' in t or b'OS/2' not in t or 'italic' in f.name.lower(): continue
        w = struct.unpack('>H', b[t[b'OS/2'] + 4:t[b'OS/2'] + 6])[0]
        css.append(f"@font-face{{font-family:'{aile}';font-weight:{w};src:url('file://{f.resolve()}')}}")
    return css


def karis(h, o):
    a, b = ([int(x[i:i + 2], 16) for i in (1, 3, 5)] for x in (h, ZEMIN)); return '#%02x%02x%02x' % tuple(round(p * o + q * (1 - o)) for p, q in zip(a, b))


def petek(w, h, renkler, r=11):
    """Aşağıya doğru sıklaşan altıgen örgü; bazıları halka (benzen) olarak çizilir."""
    z, s, i, x = random.Random(9), [], 0, 0.
    while x < w + r:
        y = r * math.sqrt(3) / 2 * (i % 2)
        while y < h + r:
            d = (y / h - .56) / .44
            if d > z.random() * .75:
                n = ' '.join(f'{x + r * .93 * math.cos(math.radians(60 * k)):.2f},{y + r * .93 * math.sin(math.radians(60 * k)):.2f}' for k in range(6))
                c = karis(z.choice(renkler), .30 + .70 * min(1, max(0, d)) * (.6 + .4 * z.random()))
                s.append(f'<polygon points="{n}" fill="{c}"/>')
                if z.random() < .22: s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r * .5:.2f}" fill="none" stroke="{ZEMIN}" stroke-width=".9"/>')
            y += r * math.sqrt(3)
        x += r * 1.5; i += 1
    return ''.join(s)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('json'); p.add_argument('-o', '--pdf', required=True); p.add_argument('--sirt', type=float, required=True); p.add_argument('--boy', default='210x297')
    p.add_argument('--tasma', type=float, default=3); p.add_argument('--png'); p.add_argument('--taslak', action='store_true'); p.add_argument('--fontlar')
    a = p.parse_args(); v = json.loads(Path(a.json).read_text()); en, boy = (float(x) for x in a.boy.lower().split('x')); t, sr = a.tasma, a.sirt
    e = lambda k: html.escape(str(v.get(k) or ''))
    kls = a.fontlar or next((k / 'kitap/fontlar' for k in [Path.cwd(), *Path(__file__).resolve().parents] if (k / 'kitap/fontlar').is_dir()), None)
    if not kls or not (css := fontlar(kls)): sys.exit('Statik Baloo/Nunito TTF bulunamadı; --fontlar ile klasörü ver.')
    W, H = 2 * en + sr + 2 * (t + PAY), boy + 2 * (t + PAY); yw, yh = W - 2 * PAY, H - 2 * PAY; r1, r2, r3 = (v.get('renkler') or ['#0f6f86', '#c8452f', '#e3a62b'])[:3]
    uz = max(len(s) for s in str(v['baslik']).split()); punto = min(98, 480 * en / 210 / (.62 * uz)); ox = t + en + sr
    x0, x1, y0, y1 = PAY + t, W - PAY - t, PAY + t, H - PAY - t; iz = []
    for x in (x0, x1): iz += [(x, 1, x, 7, ''), (x, H - 7, x, H - 1, '')]
    for x in (x0 + en, x0 + en + sr): iz += [(x, 1, x, 7, ' stroke-dasharray="1 .7"'), (x, H - 7, x, H - 1, ' stroke-dasharray="1 .7"')]
    for y in (y0, y1): iz += [(1, y, 7, y, ''), (W - 7, y, W - 1, y, '')]
    cizgi = ''.join(f'<line x1="{q[0]}" y1="{q[1]}" x2="{q[2]}" y2="{q[3]}" stroke="#000" stroke-width=".15"{q[4]}/>' for q in iz)
    cx, cy, k = ox + en * .5, t + boy * .70, en * .25
    atom = ''.join(f'<ellipse cx="{cx}" cy="{cy}" rx="{k}" ry="{k * .36}" transform="rotate({g} {cx} {cy})" fill="none" stroke="{r2}" stroke-width="1.6"/>' for g in (0, 60, 120))
    atom = f'<circle cx="{cx}" cy="{cy}" r="{k * 1.13}" fill="{ZEMIN}"/>' + atom + f'<circle cx="{cx}" cy="{cy}" r="{k * .15}" fill="{r1}"/>' + ''.join(f'<circle cx="{cx + k * math.cos(math.radians(g)):.2f}" cy="{cy + k * math.sin(math.radians(g)):.2f}" r="{k * .055}" fill="{r3}"/>' for g in (0, 60, 120, 180))
    sirt = f'<div class="sirt"><div data-ad="sırt"><b>{e("baslik")}</b><span>{e("ust")}</span></div></div>' if sr >= 5 else ''
    bar = '<i>barkod alanı</i>' if a.taslak else ''
    h = f'''<!doctype html><meta charset="utf-8"><style>{"".join(css)}@page{{size:{W}mm {H}mm;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}mm;height:{H}mm;overflow:hidden}}body{{position:relative;font-family:'Nunito';color:#000;-webkit-print-color-adjust:exact}}
.y{{position:absolute;left:{PAY}mm;top:{PAY}mm;width:{yw}mm;height:{yh}mm;background:{ZEMIN};overflow:hidden}}svg{{position:absolute;left:0;top:0}}.y>div{{position:absolute}}
.on{{left:{ox + 16}mm;top:{t + 20}mm;width:{en - 32}mm;height:{boy * .40}mm}}.on b,.on h1,.on p{{display:block}}.on b{{font:700 17pt 'Baloo Bhaijaan 2';color:{r2};letter-spacing:.06em}}
h1{{font:800 {punto:.1f}pt/1.02 'Baloo Bhaijaan 2';color:{r1};margin:2mm 0 3mm}}.on p{{font-size:15pt;line-height:1.35;font-weight:600}}
.yazar{{left:{ox + 16}mm;top:{t + boy - 24}mm;width:{en - 32}mm;height:11mm;text-align:center}}.yazar span{{background:{ZEMIN};border-radius:6mm;padding:1.6mm 7mm;font:700 14pt 'Baloo Bhaijaan 2';display:inline-block}}
.arka{{left:{t + 18}mm;top:{t + 24}mm;width:{en - 36}mm;height:{boy * .47}mm;font-size:11.5pt;line-height:1.5}}.arka h2{{font:700 21pt/1.2 'Baloo Bhaijaan 2';color:{r1};margin-bottom:4mm}}.arka li{{margin:1.6mm 0 0 5mm}}.arka ul{{margin-top:4mm}}
.barkod{{left:{t + en - 68}mm;top:{t + boy - 48}mm;width:52mm;height:32mm;background:#fff;text-align:center;padding-top:12mm;font-size:9pt}}
.yayin{{left:{t + 16}mm;top:{t + boy - 31}mm;background:{ZEMIN};border-radius:3mm;padding:2mm 4mm;font-size:9.5pt;max-width:{en - 92}mm}}
.sirt{{left:{t + en}mm;top:{t}mm;width:{sr}mm;height:{boy * .56}mm}}.sirt div{{position:absolute;left:{sr}mm;top:14mm;width:{boy * .56 - 18}mm;height:{sr}mm;line-height:{sr}mm;transform:rotate(90deg);transform-origin:0 0;white-space:nowrap;font-size:{min(15, sr * 1.55):.1f}pt}}.sirt b{{font-family:'Baloo Bhaijaan 2';color:{r1};margin-right:6mm}}
</style><div class="y"><svg width="{yw}mm" height="{yh}mm" viewBox="0 0 {yw} {yh}">{petek(yw, yh, [r1, r2, r3])}{atom}</svg>
<div class="on" data-ad="ön"><b>{e("ust")}</b><h1>{e("baslik")}</h1><p>{e("alt")}</p></div><div class="yazar" data-ad="yazar"><span>{e("yazar")}</span></div>{sirt}
<div class="arka" data-ad="arka"><h2>{e("arka_baslik")}</h2><p>{e("arka")}</p><ul>{"".join(f"<li>{html.escape(m)}</li>" for m in v.get("maddeler", []))}</ul></div>
<div class="barkod">{bar}</div><div class="yayin">{e("yayin_satiri")}</div></div><svg width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">{cizgi}</svg>'''
    with tempfile.TemporaryDirectory() as g:
        (Path(g) / 'k.html').write_text(h); (Path(g) / 'k.js').write_text(JS)
        q = subprocess.run(['node', f'{g}/k.js', f'{g}/k.html', f'{g}/k.pdf', str(W), str(H)], capture_output=True, text=True)
        if q.returncode: sys.exit('Tarayıcı hatası: ' + q.stderr[:300])
        with pikepdf.open(f'{g}/k.pdf') as pdf:
            n = len(pdf.pages); o = pdf.pages[0].obj; mb = [float(x) for x in pdf.pages[0].mediabox]
            for ad, d in (('/TrimBox', PAY + t), ('/BleedBox', PAY)): o[ad] = pikepdf.Array([round(x, 3) for x in (d * MM, mb[3] - (H - d) * MM, (W - d) * MM, mb[3] - d * MM)])
            pdf.save(a.pdf)
    if a.png: subprocess.run(['pdftoppm', '-r', '110', '-png', '-singlefile', a.pdf, str(Path(a.png).with_suffix(''))])
    tasan = json.loads(q.stdout.strip() or '[]'); print(f'Kapak: {2 * en + sr:g}×{boy:g} mm kesim, sırt {sr:g} mm, {n} sayfa · sığmayan yazı: {", ".join(tasan) or "yok"}')
    return 2 if tasan or n != 1 else 0


if __name__ == '__main__': sys.exit(main())
