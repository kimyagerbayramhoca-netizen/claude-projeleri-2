#!/usr/bin/env python3
"""Sayfa sayısından forma, boş sayfa, sırt kalınlığı ve kapak yaprağı ölçüsü.

  python3 sirt_forma.py 186 --gramaj 80 --hacim 1.25 [--kalinlik 0.10] [--kapak 0.30]
      [--cilt tutkal|iplik|tel] [--forma 16] [--boy 210x297] [--tasma 3] [--json]

Kâğıt kalınlığı (mm) = gramaj × hacim / 1000. Kesin kalınlığı matbaa verir; o zaman --kalinlik kullan."""
import argparse, json, math
p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument('sayfa', type=int); p.add_argument('--gramaj', type=float, default=80); p.add_argument('--hacim', type=float, default=1.25)
p.add_argument('--kalinlik', type=float); p.add_argument('--kapak', type=float, default=.30); p.add_argument('--cilt', choices=['tutkal', 'iplik', 'tel'], default='tutkal')
p.add_argument('--forma', type=int, default=16); p.add_argument('--boy', default='210x297'); p.add_argument('--tasma', type=float, default=3); p.add_argument('--json', action='store_true')
a = p.parse_args(); en, boy = (float(v) for v in a.boy.lower().split('x')); kat = 4 if a.cilt == 'tel' else a.forma
dolu = math.ceil(a.sayfa / kat) * kat; kagit = a.kalinlik or a.gramaj * a.hacim / 1000
sirt = 0 if a.cilt == 'tel' else round(dolu / 2 * kagit + 2 * a.kapak, 1)
s = dict(sayfa=a.sayfa, basilacak=dolu, bos=dolu - a.sayfa, forma=round(dolu / a.forma, 2), kagit_mm=round(kagit, 4), sirt_mm=sirt,
         kapak_kesim_mm=[round(2 * en + sirt, 1), boy], kapak_tasmali_mm=[round(2 * en + sirt + 2 * a.tasma, 1), boy + 2 * a.tasma])
if a.json: print(json.dumps(s))
else:
    print(f"{a.sayfa} sayfa → {dolu} basılacak ({s['bos']} boş) · {s['forma']:g} forma ({a.forma}'lık) · {a.cilt} cilt")
    print(f"Sırt ≈ {sirt:g} mm (kâğıt {kagit:g} mm) · kapak yaprağı {s['kapak_kesim_mm'][0]:g}×{boy:g} mm, taşmalı {s['kapak_tasmali_mm'][0]:g}×{s['kapak_tasmali_mm'][1]:g} mm")
    if a.cilt != 'tel' and sirt < 5: print('Uyarı: sırt 5 mm’den dar; sırta yazı koyma, kayınca ön yüze taşar.')
    if a.cilt == 'tel' and dolu > 64: print('Uyarı: 64 sayfadan kalın kitapta tel dikiş kabarır; tutkal ya da iplik iste.')
