// Soru bankası sayfalarının ölçüsü ve yerleşim denetimi (soru_bankasi.py ve nushalar.sh çağırır).
//   node sb_olc.js olc <girdi.html> <cikti.json>     blokların yüksekliğini (mm) ve şık dizilişini ölçer: {"9.4-1": [48.2, "s5"], …}
//   node sb_olc.js <unite.html> [ogretmen]           yerleşim denetimi; sorun yoksa "yerleşim temiz", varsa çıkış kodu 2
// Şık dizilişi: s5 tek satır, s3 üçlü, s2 ikili, s1 alt alta. Şıkların hepsinin tek satırda sığdığı ilk diziliş seçilir.
// Denetimde bakılanlar: 1) sütun taşması, soruların birbirine binmesi  2) şık, tablo ve resmin sütuna sığması
//   3) işlemli sorunun altında en az 10 mm çalışma yeri  4) başlık, alt şerit ve kutuların taşması  5) akıl haritasında taşan ya da çakışan yazı
//   6) çözüm sütunlarının sayfaya sığması. BİLGİ satırı kusur değildir.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const arg = process.argv.slice(2), olc = arg[0] === 'olc', dosya = path.resolve(olc ? arg[1] : arg[0]);
  const t = await chromium.launch();
  const p = await t.newPage({ viewport: { width: 900, height: 1200 } });
  await p.goto('file://' + dosya, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  if (!olc && arg[1]) await p.evaluate(s => document.documentElement.classList.add(s), arg[1]);

  if (olc) {
    const r = await p.evaluate(() => {
      const mm = v => v * 25.4 / 96, o = {};
      document.querySelectorAll('[data-olc]').forEach(b => {
        let dizi = '';
        const k = b.querySelector('.siklar[data-dizi]');
        if (k) for (dizi of ['s5', 's3', 's2', 's1']) {
          k.className = 'siklar ' + dizi;
          if (dizi === 's1') break;
          const en = k.getBoundingClientRect(), sik = [...k.children].map(x => { const a = document.createRange(); a.selectNodeContents(x); return [x.getBoundingClientRect(), a.getBoundingClientRect()]; });
          const ust = Math.min(...sik.map(x => x[0].top));
          const satir = sik.every(([x]) => dizi !== 's5' || Math.abs(x.top - ust) < 2);
          const sigar = sik.every(([x, y], i) => y.right <= en.right + .5 && (i + 1 === sik.length || sik[i + 1][0].top > x.top + 2 || y.right + 4 <= sik[i + 1][0].left));
          if (satir && sigar) break;
        }
        o[b.dataset.olc] = [+mm(b.getBoundingClientRect().height).toFixed(2), dizi];
      });
      return o;
    });
    await t.close();
    fs.writeFileSync(arg[2], JSON.stringify(r));
    return;
  }

  const r = await p.evaluate(() => {
    const mm = v => v * 25.4 / 96, out = [], bilgi = [];
    const kutu = (el, s) => { const a = el.getBoundingClientRect(), b = s.getBoundingClientRect(); return { x0: mm(a.left - b.left), x1: mm(a.right - b.left), y0: mm(a.top - b.top), y1: mm(a.bottom - b.top) }; };
    const kis = el => '"' + (el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 30) + '"';
    document.querySelectorAll('.sayfa.sb').forEach((s, i) => {
      const e = `s.${((s.querySelector('footer.alt .no b') || {}).textContent || String(i + 1)).trim()}: `;
      s.querySelectorAll('.sb-sutun').forEach((c, n) => {
        const k = kutu(c, s), sorular = [...c.querySelectorAll('.sb-soru')], bos = [];
        sorular.forEach((q, j) => {
          const a = kutu(q, s), son = kutu(q.querySelector('.siklar'), s), alt = j + 1 < sorular.length ? kutu(sorular[j + 1], s).y0 : k.y1;
          if (son.y1 > alt + .2) out.push(e + `${q.dataset.soru} ${j + 1 < sorular.length ? 'sonraki sorunun üstüne biniyor' : 'sütundan taşıyor'} (${(son.y1 - alt).toFixed(1)} mm)`);
          if (q.classList.contains('islem') && alt - son.y1 < 10) out.push(e + `${q.dataset.soru} işlemli, altında ${(alt - son.y1).toFixed(1)} mm çalışma yeri var (en az 10)`);
          bos.push(alt - son.y1);
          q.querySelectorAll('p, li, table, svg, img, .sik').forEach(x => { const m = kutu(x, s); if (m.x1 > a.x1 + .4 || m.x0 < a.x0 - .4) out.push(e + `${q.dataset.soru} sütundan yana taşıyor: ${x.tagName.toLowerCase()} ${kis(x)}`); });
          q.querySelectorAll('.sik').forEach(x => { const u = x.querySelectorAll('span'); for (const y of u) if (y.scrollWidth > y.clientWidth + 1 && getComputedStyle(y).display !== 'inline') out.push(e + `${q.dataset.soru} şıkkı sığmıyor: ${kis(x)}`); });
        });
        if (bos.length && Math.min(...bos) > 42) bilgi.push(`BİLGİ  ${e}${n + 1}. sütun yarı boş: soruların altında en az ${Math.min(...bos).toFixed(0)} mm`);
      });
      const ust = s.querySelector('.sb-ust'), st = s.querySelector('.sb-sutunlar');
      if (ust && st && kutu(ust, s).y1 > kutu(st, s).y0 - 1) out.push(e + 'bağlam kutusu soruların üstüne biniyor');
      if (ust) { const k = kutu(ust, s); ust.querySelectorAll('p, table, svg, img, span, h3').forEach(x => { const m = kutu(x, s); if (m.x1 > k.x1 - 1 || m.y1 > k.y1 - .5) out.push(e + `bağlam kutusundan taşıyor: ${kis(x)}`); }); }
      s.querySelectorAll('.sb-bas, .sb-serit, .sb-devam, .cz-bas').forEach(b => {
        const k = kutu(b, s);
        if (b.scrollWidth > b.clientWidth + 1) out.push(e + `şerit taşıyor: ${b.className} ${kis(b)}`);
        b.querySelectorAll('h2, span, b, p, small, em').forEach(x => { const m = kutu(x, s); if (m.x1 - m.x0 > 0 && (m.x1 > k.x1 + .4 || m.y1 > k.y1 + .4 || m.y0 < k.y0 - .6)) out.push(e + `${b.className} içinde taşan yazı: ${kis(x)}`); });
      });
      const ad = s.querySelector('.sb-ad'), su = s.querySelector('.sb-sure');
      if (ad && su && kutu(ad.querySelector('h2'), s).x1 > kutu(su, s).x0 - 1) out.push(e + 'test adı süre kutusuna değiyor');
      s.querySelectorAll('.cz-sutun, .an-sutun').forEach((c, n) => { const son = c.lastElementChild; if (son && kutu(son, s).y1 > 281.6) out.push(e + `${n + 1}. sütun sayfadan taşıyor (${kutu(son, s).y1.toFixed(1)} mm)`); });
      s.querySelectorAll('.cz-sutun > *, .an, .an-unite h3, .an-kap').forEach(x => { if (x.scrollWidth > x.clientWidth + 1) out.push(e + `sütundan yana taşıyor: ${kis(x)}`); });
      s.querySelectorAll('.an').forEach(x => { const [a, b] = x.children, r = document.createRange(); r.selectNodeContents(a); if (r.getBoundingClientRect().right > b.getBoundingClientRect().left - 2) out.push(e + `anahtarda ad harflere değiyor: ${kis(x)}`); });
      const har = s.querySelector('.sb-harita > svg');
      if (har) {
        const V = har.viewBox.baseVal, T = [...har.querySelectorAll('text[data-s]')].map(x => { const b = x.getBBox(), y = +x.getAttribute('y'), q = +x.getAttribute('font-size'); return { x0: b.x, x1: b.x + b.width, y0: y - .74 * q, y1: y + .2 * q, s: x.dataset.s.split(',').map(Number), m: x.textContent.trim().slice(0, 30) }; });
        T.forEach((a, m) => {
          if (a.x0 < 0 || a.y0 < 0 || a.x1 > V.width || a.y1 > V.height) out.push(e + 'haritada sayfa dışı yazı: ' + a.m);
          if (Math.max(a.s[0] - a.x0, a.x1 - a.s[1]) > 5) out.push(e + 'haritada kutusundan taşan yazı: ' + a.m);
          T.slice(m + 1).forEach(b => { if (Math.min(a.x1, b.x1) - Math.max(a.x0, b.x0) > 4 && Math.min(a.y1, b.y1) - Math.max(a.y0, b.y0) > 3) out.push(e + `haritada çakışan yazı: ${a.m} | ${b.m}`); });
        });
      }
    });
    return { out: [...new Set(out)], bilgi };
  });
  await t.close();
  r.bilgi.forEach(x => console.log(x));
  console.log(r.out.length ? r.out.join('\n') : 'yerleşim temiz');
  process.exit(r.out.length ? 2 : 0);
})().catch(e => { console.error(e.message); process.exit(1); });
