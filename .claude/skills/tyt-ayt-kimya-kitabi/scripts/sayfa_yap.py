#!/usr/bin/env python3
"""Konu anlatımı sayfalarını taşmalı ve kesim izli PDF yapar, sayfayı tarayıcıda ölçüp denetler.

  python3 sayfa_yap.py sayfa.html -o sayfa.pdf [--ekran okuma.pdf] [--png onizleme.png] [--baslik "Kitap adı"]
      [--boy 210x297] [--tasma 3] [--guvenli 5] [--cilt 12] [--dpi 150] [--fontlar KLASÖR]

sayfa.html yalnız gövdedir: her sayfa bir <section class="sayfa" data-no="1">. Tek numara sağ, çift numara
sol sayfadır; cilt payı kendiliğinden sırta gelir. Bileşenler: assets/sayfa.css, boş kalıp: assets/sayfa-iskelet.html.
Çıktı RGB'dir; matbaa için baskiya_hazirla.py ve on_kontrol.py'den geçir. --ekran, kesim izi olmayan tam boy nüshadır.

HATA: sayfaya sığmayan içerik, kutusundan taşan, üst üste binen ya da kesime yakın yazı, eksik resim,
      Type 3 font, yabancı font (işaret Nunito ya da Baloo'da yoksa araya girer).
UYARI: 4 satırı geçen paragraf, sayfada 2'den çok kutu, 25 mm'den çok boş yer, 12 puntodan küçük renkli yazı.
Çıkış kodu: 0 temiz · 1 girdi ya da ortam hatası · 2 en az bir HATA var."""
import argparse, html, json, math, os, re, subprocess, sys, tempfile
from pathlib import Path
sys.dont_write_bytecode = True  # skill klasöründe __pycache__ kalmasın
import pikepdf
from kapak_yap import MM, PAY, font_klasoru, fontlar

VARLIK = Path(__file__).resolve().parent.parent / 'assets'
JS = r"""
const {chromium} = require('playwright');

function olc(a) {
  const MM = 96 / 25.4, bicim = new Map(), st = e => bicim.get(e) || (bicim.set(e, getComputedStyle(e)), bicim.get(e));
  const kisa = m => m.replace(/\s+/g, ' ').slice(0, 38);
  const ad = e => (typeof e.className === 'string' && e.className.trim()) || e.tagName.toLowerCase();
  return [...document.querySelectorAll('.sayfa')].map(s => {
    const hata = new Set(), uyari = new Set(), r = s.getBoundingClientRect(), t = a.tasma * MM, sag = s.classList.contains('sag');
    const g = {l: r.left + t + (sag ? a.cilt : a.guvenli) * MM, r: r.right - t - (sag ? a.guvenli : a.cilt) * MM,
               u: r.top + t + a.guvenli * MM, b: r.bottom - t - a.guvenli * MM};

    // yazı satırları: harflerin kapladığı yaklaşık kutu (satır aralığı sayılmaz)
    const yazi = [], w = document.createTreeWalker(s, NodeFilter.SHOW_TEXT);
    let enk = 99;
    while (w.nextNode()) {
      const n = w.currentNode, e = n.parentElement, m = n.textContent.trim();
      if (!m || st(e).visibility === 'hidden' || e.closest('style,script,title,desc')) continue;
      const f = parseFloat(st(e).fontSize) * (e.ownerSVGElement ? Math.hypot(e.getScreenCTM().a, e.getScreenCTM().b) : 1);
      enk = Math.min(enk, f * .75);
      // 12 puntodan küçük, gri ya da koyu olmayan yazı üç dört mürekkeple basılır (baskiya_hazirla.py koyuyu siyaha alır)
      const k = (e.ownerSVGElement ? st(e).fill : st(e).color).match(/[\d.]+/g).slice(0, 3).map(v => v / 255), d = k.map(v => v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4);
      if (f * .75 < 11.95 && Math.max(...k) - Math.min(...k) > .024 && .2126 * d[0] + .7152 * d[1] + .0722 * d[2] >= .05) uyari.add(`küçük renkli yazı (${(f * .75).toFixed(1)} punto): “${kisa(m)}”`);
      const q = document.createRange(); q.selectNodeContents(n);
      for (const d of q.getClientRects()) {
        const o = (d.top + d.bottom) / 2;
        if (d.width > .5) yazi.push({n, e, m, l: d.left, r: d.right, u: o - f * .36, b: o + f * .36});
      }
    }
    for (const y of yazi) {
      if (y.l < g.l - .5 || y.r > g.r + .5 || y.u < g.u - .5 || y.b > g.b + .5) hata.add(`kesime ya da cilde yakın yazı: “${kisa(y.m)}”`);
      for (let x = y.e; x && x !== s; x = x.parentElement) {
        const c = st(x);
        if (x.ownerSVGElement || c.display === 'inline' || (c.backgroundColor === 'rgba(0, 0, 0, 0)' && c.backgroundImage === 'none' && !parseFloat(c.borderTopWidth) && c.overflow === 'visible')) continue;
        const q = x.getBoundingClientRect();
        if (y.l < q.left - 1 || y.r > q.right + 1 || y.u < q.top - 1 || y.b > q.bottom + 1) hata.add(`yazı kutusundan taşıyor [${ad(x)}]: “${kisa(y.m)}”`);
      }
    }
    for (let i = 0; i < yazi.length; i++) for (let j = i + 1; j < yazi.length; j++) {
      const A = yazi[i], B = yazi[j];
      if (A.n === B.n) continue;
      const x = Math.min(A.r, B.r) - Math.max(A.l, B.l), y = Math.min(A.b, B.b) - Math.max(A.u, B.u);
      if (x > 1 && y > .3 * Math.min(A.b - A.u, B.b - B.u)) hata.add(`üst üste yazı: “${kisa(A.m)}” ile “${kisa(B.m)}”`);
    }

    // dikey yer: akıştaki blokların toplam boyu sayfanın iç boyunu geçmesin
    const c = st(s), ara = parseFloat(c.rowGap) || 0;
    const blok = [...s.children].filter(e => !/absolute|fixed/.test(st(e).position) && e.getBoundingClientRect().height);
    const dolu = blok.reduce((n, e) => n + e.getBoundingClientRect().height + parseFloat(st(e).marginTop) + parseFloat(st(e).marginBottom), 0) + ara * (blok.length - 1);
    const bos = (s.clientHeight - parseFloat(c.paddingTop) - parseFloat(c.paddingBottom) - dolu) / MM;
    if (bos < -.2) hata.add(`sayfaya sığmadı: ${(-bos).toFixed(1)} mm fazla`);
    if (bos > 25) uyari.add(`sayfada ${bos.toFixed(0)} mm boş yer kaldı`);

    // sayfa tarifi: kısa paragraf, az kutu
    for (const p of s.querySelectorAll('p:not([data-uzun])')) {
      const q = st(p), n = Math.round((p.clientHeight - parseFloat(q.paddingTop) - parseFloat(q.paddingBottom)) / parseFloat(q.lineHeight));
      if (n > 4) uyari.add(`${n} satırlık paragraf (en çok 4): “${kisa(p.textContent.trim())}”`);
    }
    const kutu = s.querySelectorAll('.kutu').length;
    if (kutu > 2) uyari.add(`${kutu} kutu var (en çok 2)`);
    for (const m of s.querySelectorAll('img')) if (!m.naturalWidth) hata.add(`resim açılmadı: ${m.getAttribute('src')}`);
    return {no: s.dataset.no, hata: [...hata], uyari: [...uyari], bos: +bos.toFixed(1), enk: +enk.toFixed(1)};
  });
}

(async () => {
  const a = JSON.parse(process.argv[2]), t = await chromium.launch();
  const p = await t.newPage({viewport: {width: Math.ceil(a.w * 96) + 20, height: 1300}});
  await p.goto('file://' + a.html); await p.emulateMedia({media: 'print'}); await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(olc, a);
  await p.pdf({path: a.pdf, width: a.w + 'in', height: a.h + 'in', printBackground: true});
  console.log(JSON.stringify(r)); await t.close();
})().catch(e => { console.error(e.message); process.exit(1); });
"""


def izler(W, H, pay):
    """Kesim izleri: kesim çizgisinin uzantısında, taşmanın 3 mm dışında başlar."""
    d = [(x, a, x, b) for x in (pay, W - pay) for a, b in ((1, 7), (H - 7, H - 1))]
    d += [(a, y, b, y) for y in (pay, H - pay) for a, b in ((1, 7), (W - 7, W - 1))]
    return ''.join(f'<line x1="{p:g}" y1="{q:g}" x2="{r:g}" y2="{s:g}"/>' for p, q, r, s in d)


def belge(govde, css, en, boy, t, baslik):
    """Gövdedeki her sayfayı kâğıda koyar; sağ/sol sınıfını numaradan verir."""
    W, H = en + 2 * (t + PAY), boy + 2 * (t + PAY); sayi = 0

    def kagit(m):
        nonlocal sayi
        sayi += 1
        no = re.search(r'data-no="(\d+)"', m[1]); no = int(no[1]) if no else sayi
        nitelik = m[1] if 'data-no=' in m[1] else m[1] + f' data-no="{no}"'
        nitelik = re.sub(r'class="sayfa\b', f'class="sayfa {"sag" if no % 2 else "sol"}', nitelik, count=1)
        kunye = f'{baslik} · sayfa {no} · kesim {en:g}×{boy:g} mm · taşma {t:g} mm'
        return (f'<div class="kagit"><svg class="izler" viewBox="0 0 {W:g} {H:g}">{izler(W, H, PAY + t)}</svg>'
                f'<div class="kagit-kunye">{html.escape(kunye)}</div><section {nitelik}>')

    govde = re.sub(r'<section\s+([^>]*class="sayfa\b[^>]*)>', kagit, govde)
    # her sayfanın kapanışı: sonraki kâğıttan ya da belge sonundan hemen önce
    parca = govde.split('<div class="kagit">'); bitir = lambda p: p[:p.rindex('</section>') + 10] + '</div>' + p[p.rindex('</section>') + 10:]
    govde = '<div class="kagit">'.join(parca[:1] + [bitir(p) for p in parca[1:]])
    olcu = f':root{{--en:{en:g}mm;--boy:{boy:g}mm;--t:{t:g}mm;--pay:{PAY}mm}}@page{{margin:0}}'
    return sayi, f'<!doctype html><html lang="tr"><meta charset="utf-8"><title>{html.escape(baslik)}</title><style>{css}{olcu}</style><body>{govde}</body></html>'


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('html'); p.add_argument('-o', '--pdf', required=True); p.add_argument('--ekran'); p.add_argument('--png'); p.add_argument('--baslik', default='TYT/AYT Kimya')
    p.add_argument('--boy', default='210x297'); p.add_argument('--tasma', type=float, default=3); p.add_argument('--guvenli', type=float, default=5)
    p.add_argument('--cilt', type=float, default=12); p.add_argument('--dpi', type=int, default=150); p.add_argument('--fontlar')
    a = p.parse_args(); girdi = Path(a.html).resolve(); en, boy = (float(x) for x in a.boy.lower().split('x')); t = a.tasma
    if not girdi.is_file(): sys.exit(f'Dosya yok: {girdi}')
    kls = font_klasoru(a.fontlar)
    if not kls or not (css := fontlar(kls)): sys.exit('Statik Baloo/Nunito TTF bulunamadı; --fontlar ile klasörü ver.')
    govde = girdi.read_text(); ac, kapa = (len(re.findall(k, govde)) for k in (r'<section\b', '</section>'))
    if ac != kapa: sys.exit(f'Etiket hatası: {ac} <section> açılmış, {kapa} kapanmış.')
    n, h = belge(govde, ''.join(css) + (VARLIK / 'sayfa.css').read_text(), en, boy, t, a.baslik)
    if not n: sys.exit('Sayfa yok: <section class="sayfa" data-no="1"> bekleniyor.')
    # Chromium kâğıdı 1/100 inçe yuvarlar; yukarı yuvarlanırsa sayfa ne küçülür ne de boş sayfa doğar
    W, H = (math.ceil((x + 2 * (t + PAY)) / .254 - 1e-6) / 100 for x in (en, boy))
    gecici = girdi.with_name(f'.{girdi.stem}-{os.getpid()}.html')  # girdinin yanında: göreli resim yolları çalışsın; adı her çalışmada ayrı
    with tempfile.TemporaryDirectory() as g:
        try:
            gecici.write_text(h); (Path(g) / 's.js').write_text(JS)
            ayar = dict(html=str(gecici), pdf=f'{g}/s.pdf', w=W, h=H, tasma=t, guvenli=a.guvenli, cilt=a.cilt)
            q = subprocess.run(['node', f'{g}/s.js', json.dumps(ayar)], capture_output=True, text=True)
        finally: gecici.unlink(missing_ok=True)
        if q.returncode: sys.exit('Tarayıcı hatası: ' + q.stderr[:400])
        olcum = json.loads(q.stdout); hata, uyari = [], []
        with pikepdf.open(f'{g}/s.pdf') as pdf:
            if len(pdf.pages) != n: hata.append(f'{n} sayfa yerine {len(pdf.pages)} sayfa çıktı')
            for s in pdf.pages:
                ust = float(s.mediabox[3])
                for ad, d in (('/TrimBox', PAY + t), ('/BleedBox', PAY)):
                    e, b = en + 2 * (t + PAY - d), boy + 2 * (t + PAY - d)
                    s.obj[ad] = pikepdf.Array([round(x, 3) for x in (d * MM, ust - (d + b) * MM, (d + e) * MM, ust - d * MM)])
            pdf.save(a.pdf)
            if a.ekran:  # ekranda okumak ve ev yazıcısı için: kâğıt kesim çizgisinde biter
                for s in pdf.pages:
                    k = s.obj['/TrimBox']; s.obj['/MediaBox'] = s.obj['/CropBox'] = k; del s.obj['/BleedBox']
                pdf.save(a.ekran)
    for l in subprocess.run(['pdffonts', a.pdf], capture_output=True, text=True).stdout.splitlines()[2:]:
        if ' Type 3 ' in l: hata.append('Type 3 font: değişken font, emoji ya da CSS filter olabilir')
        elif not re.search('nunito|baloo', l.split()[0], re.I): hata.append(f'yabancı font {l.split()[0]}: bir işaret Nunito ya da Baloo’da yok, şekille çiz')
    for s in olcum:
        hata += [f's. {s["no"]}: {m}' for m in s['hata']]; uyari += [f's. {s["no"]}: {m}' for m in s['uyari']]
    print(f'{a.pdf}: {n} sayfa · kesim {en:g}×{boy:g} mm, taşma {t:g} mm · {len(hata)} hata, {len(uyari)} uyarı')
    for s in olcum: print(f'  s. {s["no"]}: boş yer {s["bos"]} mm · en küçük yazı {s["enk"]} punto')
    for ad, liste in (('HATA', hata), ('UYARI', uyari)):
        for m in dict.fromkeys(liste): print(f'  {ad:6} {m}')
    if a.png:
        k = a.dpi / 25.4; cikis = Path(a.png)
        for i, s in enumerate(olcum, 1):
            yol = cikis if n == 1 else cikis.with_stem(f'{cikis.stem}-{s["no"]}')
            subprocess.run(['pdftoppm', '-r', str(a.dpi), '-f', str(i), '-l', str(i), '-x', str(round((PAY + t) * k)), '-y', str(round((PAY + t) * k)),
                            '-W', str(round(en * k)), '-H', str(round(boy * k)), '-png', '-singlefile', a.pdf, str(yol.with_suffix(''))])
    return 2 if hata else 0


if __name__ == '__main__': sys.exit(main())
