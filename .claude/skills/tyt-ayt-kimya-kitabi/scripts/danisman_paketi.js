// danisman_paketi.js: soruları anahtarı görmeden çözecek kişiye ya da ajana verilecek paket (konu anlatımı ve soru bankası).
//   node danisman_paketi.js <çıktı klasörü> <ünite klasörü>[:13,15,17] …      sayfa, basılan numaradır; yazılmazsa bütün sayfalar
//   node danisman_paketi.js /tmp/paket $K/kitap/tyt-yerel/01-kimya-hayattir:13,15 $K/kitap/tyt-soru/01-kimya-hayattir
// Çıktı:
//   1-sorular.txt               sayfaların öğrenciye görünen yazısı; cevap köşesi, anahtar ve ters yazılı neden kutusu yok
//   sayfa/<ünite>/s013.jpg      aynı sayfaların görüntüsü, cevaplar kapalı
//   2-dayanaklar.txt            hesaplanamayan bilgiler, doğru ya da yanlış oldukları ve dayandıkları söz: CEVAP İÇERİR, çözen bunu ancak
//                               cevaplarını yazdıktan sonra açar
// Ham unite.html verilmez: cevaplar sayfada görünmese de dosyanın içinde yazar. Çıkış kodu 2: bir sayfada cevaba benzeyen yazı kaldı.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [, , cikti, ...uniteler] = process.argv;
if (!uniteler.length) { console.log(fs.readFileSync(__filename, 'utf8').split('\n').slice(1, 3).map(x => x.slice(3)).join('\n')); process.exit(1); }

const GIZLI = '.ters, .ters-alan, .tl-rontgen, .tl-ters, .ms-anahtar, .kose-svg.arka, .cevap, .ele, .ogr, .cz li { visibility: hidden !important; }';
const duz = s => String(s ?? '').replace(/\{\{[^}]*\}\}/g, '[çizim]').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
const oku = f => JSON.parse(fs.readFileSync(f, 'utf8'));

// hesaplanamayan bilgiler: json'daki her "dayanak"
function dayanaklar(x, o) {
  if (!x || typeof x !== 'object') return o;
  if (x.dayanak) {
    const [yer, soz] = Array.isArray(x.dayanak) ? x.dayanak : ['', x.dayanak];
    const durum = x.dogru === true ? 'DOĞRU' : x.dogru === false ? 'YANLIŞ' : 'CEVAP';
    o.push(`   [${durum}] ${duz(x.metin ?? x.cevap ?? x.deger)}  ⇐ ${yer === 'metin' ? '(sorunun kendi metni) ' : ''}“${duz(soz)}”`);
  }
  for (const v of Object.values(x)) dayanaklar(v, o);
  return o;
}

// json'da soru: "siklar" ya da "soru" alanı olan nesne
function sorular(x, yol, o) {
  if (Array.isArray(x)) {
    x.forEach((y, i) => sorular(y, x.length > 1 && y && (y.siklar || y.soru !== undefined) ? `${yol} ${i + 1}` : yol, o));
  } else if (x && typeof x === 'object') {
    if (x.siklar || x.soru !== undefined) {
      const d = dayanaklar(x, []);
      if (d.length) o.push(`${yol}: ${duz(x.soru).slice(-150)}`, ...d);
    } else {
      for (const [k, v] of Object.entries(x)) sorular(v, /^\d+$/.test(k) ? `${yol} (sayfa kimliği ${k})` : yol, o);
    }
  }
  return o;
}

(async () => {
  const tarayici = await chromium.launch();
  const sayfa = await tarayici.newPage({ viewport: { width: 820, height: 1200 }, deviceScaleFactor: 1.25 });
  const metin = [], dayanak = [];
  let kusur = 0;
  for (const u of uniteler) {
    const m = u.match(/^(.*?)(?::([\d,]+))?$/), klasor = path.resolve(m[1]), sec = m[2] && new Set(m[2].split(',').map(Number));
    const html = path.join(klasor, 'unite.html'), ad = path.basename(path.dirname(klasor)) + '-' + path.basename(klasor);
    if (!fs.existsSync(html)) { console.log(`HATA: ${html} yok; önce nushalar.sh`); process.exit(1); }
    fs.mkdirSync(path.join(cikti, 'sayfa', ad), { recursive: true });
    await sayfa.goto('file://' + html);
    await sayfa.evaluate(() => document.fonts.ready);
    await sayfa.addStyleTag({ content: GIZLI });
    await sayfa.evaluate(() => {      // cevap köşesi ya da anahtar bir çizimin içindeyse çizimin bütünü kapatılır
      for (const t of document.querySelectorAll('svg text')) if (/CEVAPLAR|CEVAP ANAHTARI/.test(t.textContent)) t.closest('svg').style.visibility = 'hidden';
      for (const e of document.querySelectorAll('*')) {
        if (e.children.length < 3 && !e.closest('svg') && /^\s*ANAHTAR/i.test(e.textContent || '')) (e.closest('[class*=anahtar]') || e).style.visibility = 'hidden';
      }
    });
    metin.push(`\n######## ${ad}`);
    let n = 0;
    for (const el of await sayfa.$$('section.sayfa')) {
      const no = await el.evaluate(e => +(e.querySelector('footer.alt .no b')?.textContent || 0));
      if (sec && !sec.has(no)) continue;
      await el.screenshot({ path: path.join(cikti, 'sayfa', ad, `s${String(no).padStart(3, '0')}.jpg`), type: 'jpeg', quality: 82 });
      const yazi = (await el.innerText()).replace(/[ \t\u00a0]+/g, ' ').replace(/\n\s*\n+/g, '\n').trim();
      const iz = yazi.match(/.{0,30}(?:CEVAPLAR|(?<!RENK )ANAHTAR|Cevap:|Doğru şık).{0,30}/);
      if (iz) { kusur = 2; console.log(`KUSUR  s. ${no}: cevaba benzeyen yazı kaldı: “${iz[0]}”. Kapatılacak sınıfı GIZLI listesine ekle`); }
      metin.push(`\n=== s. ${no}\n${yazi}`);
      n++;
    }
    if (sec && n < sec.size) { kusur = 2; console.log(`KUSUR  ${ad}: istenen ${sec.size} sayfadan ${n} tanesi bulundu`); }
    const uretec = path.join(klasor, 'uretec');
    const json = k => fs.existsSync(k) ? fs.readdirSync(k).filter(f => f.endsWith('.json') && !/^(unite|harita)/.test(f)).sort().map(f => path.join(k, f)) : [];
    const o = [uretec, path.join(uretec, 'testler'), path.join(uretec, 'denemeler')].flatMap(json).flatMap(f => sorular(oku(f), path.basename(f, '.json'), []));
    dayanak.push(`\n######## ${ad}`, ...o);
    console.log(`${ad}: ${n} sayfa, ${o.filter(x => x.startsWith('   [')).length} sözlü bilgi`);
  }
  await tarayici.close();
  fs.writeFileSync(path.join(cikti, '1-sorular.txt'), metin.join('\n').trim() + '\n');
  fs.writeFileSync(path.join(cikti, '2-dayanaklar.txt'), dayanak.join('\n').trim() + '\n');
  process.exit(kusur);
})();
