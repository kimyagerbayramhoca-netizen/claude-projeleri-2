// gri_bak.js: basılı sayfada gözden kaçan üç şey. Kusur saymaz, "bak" satırı yazar; kararı sen verirsin.
//   node gri_bak.js <unite-fotokopi.html> [en küçük punto]      (nushalar.sh hedef klasörle kendiliğinden çalıştırır)
// 1) siyah beyaz nüshada renkli kalan öğe: ünitenin kendi stilindeki renk; bas.html'e "html.fotokopi …" kuralı yaz
// 2) renge bağlı söz ("mavi ok"): siyah beyazda anlamı kalmaz; <span class="uc-renkli">…</span><span class="uc-gri">…</span> ile iki söz yaz
// 3) çizimin içinde basılınca 5,5 puntonun altına inen yazı (mühür, nişan, rozet ve çini süsü sayılmaz)
const { chromium } = require('playwright');
(async () => {
  const [, , dosya, enAz = '5.5'] = process.argv;
  if (!dosya) { console.log('kullanım: node gri_bak.js <unite-fotokopi.html> [en küçük punto]'); process.exit(1); }
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 1700 } });
  await p.goto('file://' + require('path').resolve(dosya)); await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(enAz => {
    const o = { renk: {}, soz: {}, kucuk: {} }, gri = document.documentElement.classList.contains('fotokopi');
    const renkli = c => (c || '').match(/rgba?\([^)]+\)/g)?.some(m => { const [r, g, b, a] = m.match(/[\d.]+/g).map(Number); return a !== 0 && Math.max(r, g, b) - Math.min(r, g, b) > 24; });
    const yer = e => { const s = e.closest('.sayfa'), no = s.querySelector('footer.alt .no b'); return no ? 's.' + no.textContent.trim() : 'kimlik ' + ([...s.classList].find(x => /^s\d+$/.test(x)) || 's?').slice(1); };
    const ekle = (k, ad, x) => { (o[k][ad] = o[k][ad] || new Set()).add(x); };
    for (const e of document.querySelectorAll('.sayfa *')) {
      const k = e.getBoundingClientRect(); if (!k.width || !k.height) continue; const s = getComputedStyle(e); if (s.visibility === 'hidden') continue;
      const kendi = [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join(' ').replace(/\s+/g, ' ').trim(), svg = e.ownerSVGElement || e.tagName === 'svg';
      if (gri) {
        const kenar = ['Top', 'Left', 'Bottom', 'Right'].some(y => parseFloat(s['border' + y + 'Width']) && s['border' + y + 'Style'] !== 'none' && renkli(s['border' + y + 'Color']));
        if (svg ? /^(path|rect|circle|ellipse|line|poly\w+|text|tspan)$/.test(e.tagName) && (renkli(s.fill) || (parseFloat(s.strokeWidth) && renkli(s.stroke))) : (kendi && renkli(s.color)) || renkli(s.backgroundColor) || renkli(s.backgroundImage) || kenar)
          ekle('renk', yer(e), (e.closest('[class]').getAttribute('class') || e.tagName).split(' ').slice(0, 2).join('.'));
      }
      const m = kendi.match(/(mavi|turuncu|kırmızı|yeşil|sarı|mor|pembe) (ok|çizgi|çubuk|sütun|eğri|daire|kutu|alan|nokta|top|küre|üçgen|kare)\w*/i); if (m) ekle('soz', yer(e), m[0]);
      if (svg && kendi && /^(text|tspan)$/.test(e.tagName) && !e.closest('[class*="muhur"], [class*="nisan"], [class*="rozet"], [class*="cini"], [class*="sikke"], [class*="sno"], .no-yildiz')) {
        const c = e.getScreenCTM(), pt = parseFloat(s.fontSize) * Math.hypot(c.b, c.d) * .75; if (pt < enAz) ekle('kucuk', yer(e), `${pt.toFixed(1).replace('.', ',')} “${kendi.slice(0, 14)}”`); }
    }
    return Object.fromEntries(Object.entries(o).map(([k, v]) => [k, Object.entries(v).map(([y, x]) => `${y} (${[...x].slice(0, 4).join(', ')}${x.size > 4 ? ' …' : ''})`)]));
  }, +enAz);
  const yaz = (l, a) => { if (l.length) console.log(`bak    ${a}: ${l.slice(0, 8).join(' · ')}${l.length > 8 ? ` · ${l.length - 8} sayfa daha` : ''}`); };
  yaz(r.renk, 'siyah beyaz nüshada renkli kalan öğe'); yaz(r.soz, 'renge bağlı söz, siyah beyazda anlamı kalıyor mu'); yaz(r.kucuk, `çizimde ${enAz.replace('.', ',')} puntodan küçük yazı`);
  if (!r.renk.length && !r.soz.length && !r.kucuk.length) console.log('siyah beyaz ve küçük yazı: bakılacak bir şey yok');
  await b.close();
})();
