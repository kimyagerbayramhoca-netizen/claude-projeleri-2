// Ek sayfaların yerleşim denetimi: talim, 3B sayfası, çark, Sınav Radarı, mini sınav (render.js'in görmediği şey: üst üste binen kutular).
//   node ek_olc.js <unite.html> [ogretmen]
// Bakılanlar: 1) kartlar birbirine ve altbilgiye binmesin  2) kartlar katlanan köşeye, talim satırları skor şeridine girmesin
//             3) ters yazılı kutunun yazısı kutuya sığsın  4) resim, çözüm alanına ve şıklara değmesin; çözüm alanı en az 10 mm kalsın
//             5) kart çarkın disklerine girmesin (makas payı)  6) radar satırı kutusundan taşmasın
//             7) "ogretmen" kipinde sağ üstteki kırmızı nüsha şeridi hiçbir yazının üstüne binmesin
//             8) uzun yer adı üst şeridi (akçe kutusu ve çubuğu) sayfanın sağından taşırmasın
//             9) 3B sayfasında satırların arasında 8 mm'den çok boşluk kalmasın (az resimli sayfa yarı boş görünür)
// Sayfa adı: basılan numara; json'daki kimliği başkaysa o da: "s.5 (kimlik 17)". BİLGİ satırı kusur değildir.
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
    const ALT = 283.2;                                            // içerik alanının altı (mm); altında altbilgi var
    const mm = v => v * 25.4 / 96, out = [], bilgi = [];
    const kutu = (el, s) => { const a = el.getBoundingClientRect(), b = s.getBoundingClientRect(); return { x0: mm(a.left - b.left), x1: mm(a.right - b.left), y0: mm(a.top - b.top), y1: mm(a.bottom - b.top) }; };
    const biner = (a, b, pay = .3) => Math.min(a.x1, b.x1) - Math.max(a.x0, b.x0) > pay && Math.min(a.y1, b.y1) - Math.max(a.y0, b.y0) > pay;
    const ad = el => (el.dataset.soru || el.className.baseVal || el.className || el.tagName) + ' "' + (el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 26) + '"';
    const yaz = k => `${k.x0.toFixed(1)}–${k.x1.toFixed(1)} × ${k.y0.toFixed(1)}–${k.y1.toFixed(1)} mm`;
    document.querySelectorAll('.sayfa').forEach((s, i) => {
      const no = ((s.querySelector('footer.alt .no b') || {}).textContent || String(i + 1)).trim(), kim = (s.className.match(/\bs(\d+)\b/) || [])[1];
      const e = `s.${no}${kim && kim !== no ? ` (kimlik ${kim})` : ''}: `, W = 210, H = 297;
      const kart = [...s.querySelectorAll('.kart,.tuzak,.hb,.hazine,.tl-serit,.tl-say')].filter(x => x.getBoundingClientRect().width);
      for (let a = 0; a < kart.length; a++) for (let b = a + 1; b < kart.length; b++) {
        if (kart[a].contains(kart[b]) || kart[b].contains(kart[a])) continue;
        if (biner(kutu(kart[a], s), kutu(kart[b], s))) out.push(e + `üst üste: ${ad(kart[a])} ↔ ${ad(kart[b])}`);
      }
      const hud = s.querySelector(':scope > header.hud'), sag = hud ? Math.max(...[...hud.querySelectorAll('*')].map(x => kutu(x, s).x1)) : 0;
      if (sag > W - 3) out.push(e + `üst şerit ${sag > W ? `sayfadan ${(sag - W).toFixed(1)} mm taşıyor` : `kesime ${(W - sag).toFixed(1)} mm`}: "${(hud.querySelector('.yer') || hud).textContent.trim()}" (sayfa_duzeni.serit)`);
      kart.forEach(k => { const c = kutu(k, s); if (c.y1 > ALT) out.push(e + `altbilgiye biniyor: ${ad(k)} ${c.y1.toFixed(1)} > ${ALT} mm`); });
      s.querySelectorAll('.tl-soru').forEach(k => {
        const c = kutu(k, s), alan = k.querySelector('.tl-alan'), g = k.querySelector('.tl-resim.sag');
        for (const x of k.children) { const m = kutu(x, s); if (m.y1 > c.y1 - .3 || m.x1 > c.x1 - .3) out.push(e + `karttan taşıyor: ${ad(k)} ${yaz(m)}`); }
        if (alan && kutu(alan, s).y1 - kutu(alan, s).y0 < (alan.classList.contains('tek') ? 6.9 : 10)) out.push(e + `çözüm alanı dar (${(kutu(alan, s).y1 - kutu(alan, s).y0).toFixed(1)} mm): ${ad(k)}`);
        if (g) [alan, k.querySelector('.siklar')].forEach(x => { if (x && biner(kutu(g, s), kutu(x, s), .2)) out.push(e + `resim ${x === alan ? 'çözüm alanına' : 'şıklara'} biniyor: ${ad(k)}`); });
      });
      s.querySelectorAll('.siklar .sik').forEach(x => { if (x.scrollWidth > x.clientWidth + 1) out.push(e + `şık kutusuna sığmıyor: ${ad(x)}`); });
      s.querySelectorAll('.hb-radar').forEach(k => { const c = kutu(k, s); k.querySelectorAll('.rd-say, .rd-yil').forEach(x => { const m = kutu(x, s); if (m.x1 > c.x1 - 1 || m.y1 > c.y1 - .5) out.push(e + `radar satırı kutudan taşıyor: ${ad(k)} ${yaz(m)}`); }); });
      s.querySelectorAll('[data-disk]').forEach(g => {
        const [cx, cy, r] = g.dataset.disk.split(' ').map(Number), m = g.ownerSVGElement.getScreenCTM(), z = s.getBoundingClientRect();
        const X = mm(cx * m.a + m.e - z.left), Y = mm(cy * m.d + m.f - z.top), R = mm(r * m.a);
        kart.forEach(k => { const c = kutu(k, s), u = Math.hypot(Math.max(c.x0 - X, 0, X - c.x1), Math.max(c.y0 - Y, 0, Y - c.y1)) - R; if (u < 1) out.push(e + `kart çark diskine ${u.toFixed(1)} mm: ${ad(k)} (${g.dataset.yuz})`); });
      });
      s.querySelectorAll('.uc-ic').forEach(m => {
        const k = [...m.children].map(x => kutu(x, s)), ara = Math.max(0, ...k.slice(1).map((c, n) => c.y0 - k[n].y1));
        if (ara > 8) out.push(e + `3B sayfası yarı boş: satırların arasında ${ara.toFixed(1)} mm (toplam ${(ara * (k.length - 1)).toFixed(0)} mm); resmi büyüt ("en", "yuk") ya da bir kart ekle`);
      });
      const on = s.querySelector(':scope > svg.kose-svg.on'), arka = s.querySelector(':scope > svg.kose-svg.arka');
      // katlanan köşe bir üçgendir: kartın köşeye bakan ucu kat çizgisini geçiyorsa yazı katın altında kalır
      const icinde = k => on ? (k.y1 - (H - 64)) - (W - k.x1) : arka ? (k.y1 - (H - 64)) - k.x0 : -1;
      if (on || arka) kart.concat([...s.querySelectorAll('.ic p, .ic li, .kose-ic p, .kose-ic li')]).forEach(k => { const u = icinde(kutu(k, s)); if (u > .3) out.push(e + `katlanan köşeye ${u.toFixed(1)} mm giriyor: ${ad(k)} ${yaz(kutu(k, s))}`); });
      const skor = s.querySelector('.kose-ic.talim'), son = [...s.querySelectorAll('.ic.talim > .tl-basamak')].pop();
      if (skor && son) {
        const a = kutu(son, s), b = kutu(skor, s);
        if (a.y1 > b.y0 - .8) out.push(e + `talim satırları skor şeridine ${(a.y1 - b.y0 + .8).toFixed(1)} mm biniyor: soruları kısalt ya da resmi küçült`);
        else bilgi.push(`BİLGİ  ${e}talim sorularının altında ${(b.y0 - a.y1).toFixed(1)} mm yer var`);
      }
      s.querySelectorAll('.tl-ters').forEach(q => {
        const k = kutu(q.closest('.kart'), s), rb = kutu(q.parentNode.querySelector('.tl-rb'), s);
        q.querySelectorAll('p').forEach(x => { const c = kutu(x, s); if (c.x0 < k.x0 + .8 || c.x1 > k.x1 - .8 || c.y0 < rb.y1 - .2 || c.y1 > k.y1 - .4) out.push(e + `neden kutusundan taşıyor: ${ad(x)} ${yaz(c)}; nedenleri kısalt (iki sütunda 7'şer satır, satır yaklaşık 45 karakter)`); });
      });
      s.querySelectorAll('.tl-ogeler > div').forEach(d => {
        const b = d.querySelector('b'), g = d.querySelector('.tl-resim svg'); if (!b || !g) return;
        const c = document.createRange(); c.selectNodeContents(b); const m = c.getBoundingClientRect(), z = s.getBoundingClientRect();
        const e_ = kutu(b, s), kb = { x0: mm(m.left - z.left), x1: mm(m.right - z.left), y0: e_.y0, y1: e_.y1 };
        g.querySelectorAll('circle,ellipse,path,line').forEach(x => { if (!x.closest('defs') && biner(kb, kutu(x, s), .15)) out.push(e + `Roma rakamı resme değiyor: ${ad(d)}`); });
      });
      s.querySelectorAll('.tl-ogeler .ogr, .tl-cevap .ogr, .tl-tablo .ogr').forEach(x => { if (x.getBoundingClientRect().width) { const k = kutu(x.closest('.kart'), s), c = kutu(x, s); if (c.x0 < k.x0 || c.x1 > k.x1 || c.y1 > k.y1) out.push(e + `öğretmen cevabı taşıyor: ${ad(x)}`); } });
      const ser = getComputedStyle(s, '::after');                 // öğretmen nüshasının şeridi (stil.css: html.ogretmen .sayfa::after)
      if (document.documentElement.classList.contains('ogretmen') && ser.position === 'absolute' && /NÜSHA/.test(ser.content)) {
        const f = x => parseFloat(x) || 0, ek = ser.boxSizing === 'border-box' ? 0 : 1;
        const en = mm(f(ser.width) + ek * (f(ser.paddingLeft) + f(ser.paddingRight))), boy = mm(f(ser.height) + ek * (f(ser.paddingTop) + f(ser.paddingBottom)));
        const ku = { x0: W - f(mm(f(ser.right))) - en, x1: W, y0: mm(f(ser.top)), y1: mm(f(ser.top)) + boy }, z = s.getBoundingClientRect();
        const gez = document.createTreeWalker(s, NodeFilter.SHOW_TEXT);
        for (let d; (d = gez.nextNode());) {
          const a = d.parentElement; if (!d.data.trim() || a.closest('defs, style, title, desc') || getComputedStyle(a).visibility === 'hidden') continue;
          const ar = document.createRange(); ar.selectNodeContents(d);
          for (const c of ar.getClientRects()) {
            const m = { x0: mm(c.left - z.left), x1: mm(c.right - z.left), y0: mm(c.top - z.top), y1: mm(c.bottom - z.top) }, q = (m.y1 - m.y0) * .22;
            if (biner({ ...m, y0: m.y0 + q, y1: m.y1 - q }, ku)) { out.push(e + `öğretmen şeridi yazının üstünde: "${d.data.trim().slice(0, 30)}" ${yaz(m)}`); break; }
          }
        }
      }
    });
    return { out: [...new Set(out)], bilgi };
  });
  await t.close();
  r.bilgi.forEach(x => console.log(x));
  console.log(r.out.length ? r.out.join('\n') : 'yerleşim temiz');
  process.exit(r.out.length ? 2 : 0);
})();
