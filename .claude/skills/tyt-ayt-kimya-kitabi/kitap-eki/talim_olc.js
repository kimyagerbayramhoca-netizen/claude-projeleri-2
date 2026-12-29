// Talim sayfasının yerleşim denetimi (render.js'in görmediği şey: üst üste binen kutular).
//   node talim_olc.js <unite.html> [ogretmen]
// Bakılanlar: 1) kartlar birbirinin üstüne binmesin  2) talim satırları skor şeridine, kartlar katlanan köşeye girmesin
//             3) ters yazılı nedenler kutusuna sığsın  4) sıralama kutusunda Roma rakamı resme değmesin
// Sorun yoksa "yerleşim temiz" yazar; varsa çıkış kodu 2.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [dosya, sinif] = process.argv.slice(2);
  const t = await chromium.launch();
  const p = await t.newPage({ viewport: { width: 900, height: 1200 } });
  await p.goto('file://' + path.resolve(dosya), { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  if (sinif) await p.evaluate(s => document.documentElement.classList.add(s), sinif);
  const r = await p.evaluate(() => {
    const mm = v => v * 25.4 / 96, out = [], bilgi = [];
    const kutu = (el, s) => { const a = el.getBoundingClientRect(), b = s.getBoundingClientRect(); return { x0: mm(a.left - b.left), x1: mm(a.right - b.left), y0: mm(a.top - b.top), y1: mm(a.bottom - b.top) }; };
    const biner = (a, b, pay = .3) => Math.min(a.x1, b.x1) - Math.max(a.x0, b.x0) > pay && Math.min(a.y1, b.y1) - Math.max(a.y0, b.y0) > pay;
    const ad = el => (el.dataset.soru || el.className.baseVal || el.className || el.tagName) + ' "' + (el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 26) + '"';
    const yaz = k => `${k.x0.toFixed(1)}–${k.x1.toFixed(1)} × ${k.y0.toFixed(1)}–${k.y1.toFixed(1)} mm`;
    document.querySelectorAll('.sayfa').forEach((s, i) => {
      const e = `s${i + 1}: `, W = 210, H = 297;
      const kart = [...s.querySelectorAll('.kart,.tuzak,.hb,.hazine,.tl-serit,.tl-say')].filter(x => x.getBoundingClientRect().width);
      for (let a = 0; a < kart.length; a++) for (let b = a + 1; b < kart.length; b++) {
        if (kart[a].contains(kart[b]) || kart[b].contains(kart[a])) continue;
        if (biner(kutu(kart[a], s), kutu(kart[b], s))) out.push(e + `üst üste: ${ad(kart[a])} ↔ ${ad(kart[b])}`);
      }
      const on = s.querySelector(':scope > svg.kose-svg.on'), arka = s.querySelector(':scope > svg.kose-svg.arka');
      const kose = on ? { x0: W - 64, x1: W, y0: H - 64, y1: H } : arka ? { x0: 0, x1: 64, y0: H - 64, y1: H } : null;
      if (kose) kart.concat([...s.querySelectorAll('.ic p, .ic li, .kose-ic p, .kose-ic li')]).forEach(k => { if (biner(kutu(k, s), kose)) out.push(e + `katlanan köşeye giriyor: ${ad(k)} ${yaz(kutu(k, s))}`); });
      const skor = s.querySelector('.kose-ic.talim'), son = [...s.querySelectorAll('.ic.talim > .tl-basamak')].pop();
      if (skor && son) {
        const a = kutu(son, s), b = kutu(skor, s);
        bilgi.push(e + `talim satırları ${a.y1.toFixed(1)} mm'de bitiyor, skor şeridi ${b.y0.toFixed(1)} mm'de başlıyor`);
        if (a.y1 > b.y0 - .8) out.push(e + 'talim satırları skor şeridine biniyor');
        const alt = s.querySelector('.alt'); if (alt && b.y1 > kutu(alt, s).y0 + .3) out.push(e + `röntgen altbilgiye biniyor (${b.y1.toFixed(1)} > ${kutu(alt, s).y0.toFixed(1)} mm)`);
      }
      s.querySelectorAll('.tl-ters').forEach(q => {
        const k = kutu(q.closest('.kart'), s), rb = kutu(q.parentNode.querySelector('.tl-rb'), s);
        q.querySelectorAll('p').forEach(x => { const c = kutu(x, s); if (c.x0 < k.x0 + .8 || c.x1 > k.x1 - .8 || c.y0 < rb.y1 - .2 || c.y1 > k.y1 - .4) out.push(e + `neden kutusundan taşıyor: ${ad(x)} ${yaz(c)}`); });
      });
      s.querySelectorAll('.tl-ogeler > div').forEach(d => {
        const b = d.querySelector('b'), g = d.querySelector('.tl-resim svg'); if (!b || !g) return;
        const c = document.createRange(); c.selectNodeContents(b); const m = c.getBoundingClientRect(), z = s.getBoundingClientRect();
        const e_ = kutu(b, s), kb = { x0: mm(m.left - z.left), x1: mm(m.right - z.left), y0: e_.y0, y1: e_.y1 };
        g.querySelectorAll('circle,ellipse,path,line').forEach(x => { if (!x.closest('defs') && biner(kb, kutu(x, s), .15)) out.push(e + `Roma rakamı resme değiyor: ${ad(d)}`); });
      });
      s.querySelectorAll('.tl-ogeler .ogr, .tl-cevap .ogr, .tl-tablo .ogr').forEach(x => { if (x.getBoundingClientRect().width) { const k = kutu(x.closest('.kart'), s), c = kutu(x, s); if (c.x0 < k.x0 || c.x1 > k.x1 || c.y1 > k.y1) out.push(e + `öğretmen cevabı taşıyor: ${ad(x)}`); } });
    });
    return { out: [...new Set(out)], bilgi };
  });
  await t.close();
  r.bilgi.forEach(x => console.log(x));
  console.log(r.out.length ? r.out.join('\n') : 'yerleşim temiz');
  process.exit(r.out.length ? 2 : 0);
})();
