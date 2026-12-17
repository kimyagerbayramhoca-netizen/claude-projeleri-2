// build.js — "Geniş Özet" ve "Açıklamalı Tam Metin" Word belgeleri (docx-js)
// Kullanım: NODE_PATH=$(npm root -g) node build.js <içerik_klasörü> <çıktı_klasörü> [ozet|metin|both]
//   ozet*.txt → Geniş Özet · metin*.txt → Açıklamalı Tam Metin · dipnotlar.txt → FN|n|metin (" ¶ " = dipnot içi paragraf)
//   Alan ayırıcı "|". İçerikte düz "|" gerekiyorsa "\|" yazılır. Tek alanlı satırlarda (P, B1, INTRO …) düz "|"
//   içeriği bölmez; alan sayısı tutmayan çok alanlı satırda (KURAN, HADIS, SOZ, COVER, ROW …) dosya:satır
//   gösterilip durulur. Hiçbir içerik sessizce düşmez.
const fs = require("fs");
const path = require("path");
const VERSION = "2.1.0"; // skill sürümü: belge özelliklerine de yazılır

let docx;
try { docx = require("docx"); }
catch (e) {
  console.error('HATA: "docx" paketi bulunamadı. Komutu NODE_PATH=$(npm root -g) ile çalıştır; kurulu değilse: npm install -g docx@9');
  process.exit(1);
}
const DOCX_VERSION = (() => { // paket "exports" ile package.json'u gizlediği için klasörden okunur
  try {
    let d = path.dirname(require.resolve("docx"));
    for (let i = 0; i < 5; i++, d = path.dirname(d)) {
      const f = path.join(d, "package.json");
      if (fs.existsSync(f)) { const j = JSON.parse(fs.readFileSync(f, "utf8")); if (j.name === "docx") return j.version; }
    }
  } catch (e) { /* sürüm okunamazsa denetim atlanır */ }
  return null;
})();
if (DOCX_VERSION && !DOCX_VERSION.startsWith("9.")) {
  console.error(`HATA: docx ${DOCX_VERSION} kurulu; bu betik docx 9.x ile çalışır. Kur: npm install -g docx@9`);
  process.exit(1);
}
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, AlignmentType, BorderStyle,
  ShadingType, LevelFormat, Header, Footer, PageNumber, FootnoteReferenceRun, VerticalAlign, LineRuleType,
  HeadingLevel, TableOfContents,
} = docx;

const [DIR, OUT, WHICH = "both"] = process.argv.slice(2);
if (!DIR || !OUT || !["ozet", "metin", "both"].includes(WHICH)) {
  console.error("Kullanım: node build.js <içerik_klasörü> <çıktı_klasörü> [ozet|metin|both]");
  process.exit(1);
}

// ---------- satırları okuma ve ayrıştırma ----------
const ESC = "\u0001"; // "\|" için geçici işaret
const unesc = (s) => s.split(ESC).join("|");
const listFiles = (re) => fs.readdirSync(DIR).filter((f) => re.test(f)).sort((a, b) => a.localeCompare(b, undefined, { numeric: true }));
const readLines = (file) => fs.readFileSync(path.join(DIR, file), "utf8").replace(/^﻿/, "").split(/\r?\n/)
  .map((text, i) => ({ text, where: `${file}:${i + 1}` })).filter((l) => l.text.trim());
const linesOf = (re) => listFiles(re).flatMap(readLines);

function parse(text) {
  const raw = text.replace(/\\\|/g, ESC);
  const k = raw.indexOf("|");
  return { tag: (k < 0 ? raw : raw.slice(0, k)).trim(), rest: k < 0 ? "" : raw.slice(k + 1) };
}
const whole = (rest) => unesc(rest); // tek alan: satırın kalanı olduğu gibi
const fields = (rest) => rest.split("|").map(unesc);
function fieldsN(rest, min, max, desc) { // alan sayısı min..max arasında olmalı
  const f = fields(rest);
  if (f.length < min || f.length > max) {
    const want = min === max ? `${min}` : `${min}-${max}`;
    throw new Error(`${want} alan bekleniyor (${desc}), ${f.length} bulundu. İçerikte düz "|" varsa "\\|" yaz.`);
  }
  while (f.length < max) f.push("");
  return f;
}
function lastFree(rest, n, desc) { // ilk n-1 alan sabit, son alan serbest metin (fazla "|" son alana katılır)
  const f = fields(rest);
  if (f.length < n) throw new Error(`en az ${n} alan bekleniyor (${desc}), ${f.length} bulundu.`);
  return [...f.slice(0, n - 1), f.slice(n - 1).join("|")];
}
function headingParts(rest) { // "Başlık" ya da "Başlık|s. 45–47" (sayfa atfı isteğe bağlı)
  const f = fields(rest);
  const last = f[f.length - 1];
  if (f.length > 1 && /^\s*ss?\.\s*\d/i.test(last)) return { title: f.slice(0, -1).join("|"), page: last.trim() };
  return { title: f.join("|"), page: null };
}
const meta = (lines, key, def) => {
  const l = lines.find((x) => parse(x.text).tag === key);
  return l ? whole(parse(l.text).rest).trim() : def;
};
function eachLine(lines, fn) { // hata olursa dosya:satır ve satırın kendisi gösterilir
  for (const L of lines) {
    try { fn(parse(L.text)); }
    catch (e) { throw new Error(`${L.where}: ${e.message}\n    ${L.text.slice(0, 140)}`); }
  }
}

// ---------- renkler, yazı tipleri, ölçüler ----------
const TEAL = "1F4E5F", BLUE = "2E75B6", RED = "C00000", GRAY = "595959", DARK = "262626", GOLD = "B8860B";
const BOX = {
  kuran: { fill: "FFF2CC", accent: GOLD }, hadis: { fill: "E2EFDA", accent: "548235" },
  kavram: { fill: "DEEBF7", accent: BLUE }, soz: { fill: "EDE7F6", accent: "7030A0" },
  akil: { fill: "F2F2F2", accent: TEAL }, // isteğe bağlı "Akılda Kalacaklar" kutusu
};
const PAGE_W = 11906, PAGE_H = 16838, MARGIN = 1440, CONTENT_W = PAGE_W - 2 * MARGIN;
const BODY = "Calibri", HAFS = "KFGQPC HafsEx1 Uthmanic Script", AMIRI = "Amiri", SYM = "Segoe UI Symbol", EMOJI = "Segoe UI Emoji";
const LINE = { line: 300, lineRule: LineRuleType.AUTO };
const font = (n) => ({ ascii: n, hAnsi: n, cs: n, eastAsia: n });

// ---------- satır içi biçim: **kalın vurgu**  *italik*  [^n] dipnot  ✎ ----------
const AR = "\\u0600-\\u06FF\\u0750-\\u077F\\u08A0-\\u08FF\\uFB50-\\uFDFF\\uFE70-\\uFEFF";
const AR_SPAN = new RegExp(`[${AR}](?:[${AR}\\s\\u0640،؛:\\.]*[${AR}])?`, "g");
// Matbaa tipografisi (içerik dosyaları değişmez, yalnızca belgeye böyle yazılır):
//   "…" → “…”, 'x' → ‘x’, Kur'ân → Kur’ân, ... → …, " - " → " – " ve satır sonunda bölünmemesi
//   gereken yerlerde bölünmez boşluk: Hz. Ömer · Muâz b. Cebel · s. 48 · nr. 7251 · h. 179 · Peygamber (s.a.v.)
const NB = "\u00A0";
const typo = (t) => t
  .replace(/(^|[\s(\[{—–\-\/«])"/g, "$1“").replace(/"/g, "”")
  .replace(/(^|[\s(\[{—–\-\/«“])'(?=[^\s'])/g, "$1‘").replace(/'/g, "’")
  .replace(/\.\.\./g, "…").replace(/ - /g, " – ").replace(/(\d)-(?=\d)/g, "$1–")
  .replace(/(^|[^\p{L}])(Hz)\. (?=[\p{Lu}])/gu, `$1$2.${NB}`)
  .replace(/(\p{L}) (b|bt)\. (?=\p{Lu})/gu, `$1${NB}$2.${NB}`)
  .replace(/(^|[^\p{L}])(s|ss|c|nr|no|h|m)\. (?=\d)/gu, `$1$2.${NB}`)
  .replace(/ (\((?:[a-zâîû]{1,6}\.){1,4}\))/g, `${NB}$1`);
// Âyet metni (KURAN kutusu, AYET satırı): quran.com QPC metninde her âyet "… كلمة<bölünmez boşluk>٢٥" diye biter ve
// KFGQPC Hafs yazı tipi bu numarayı kendi süslü halkasının içine yerleştirir. "۝٢٥" yazımı bu yazı tipinde halkayı
// iki kez bastığı için ۝ atılır; numaradan önceki boşluk bölünmez yapılır (numara satır başına düşmez).
// Baştaki ۞ (hizb işareti) kutuda gösterilmez.
const ayahText = (t) => t.trim().replace(/^\u06DE\s*/, "")
  .replace(/\s*\u06DD\s*(?=[\u0660-\u0669])/g, NB)
  .replace(/[ \t]+(?=[\u0660-\u0669]+(?:\s|$))/g, NB);
let FOOTNOTES_OK = false; // yalnızca Açıklamalı Tam Metin'de dipnot işareti kullanılabilir

function arabicRuns(text, base, arSize) { // emniyet ağı; içerikte Arapça satır içine yazılmaz
  const out = []; let last = 0;
  for (const m of text.matchAll(AR_SPAN)) {
    if (m.index > last) out.push(new TextRun({ ...base, text: text.slice(last, m.index) }));
    const sz = arSize || base.size;
    out.push(new TextRun({ ...base, text: m[0], rightToLeft: true, font: font(AMIRI), size: sz, sizeComplexScript: sz,
      bold: false, boldComplexScript: false, italics: false, italicsComplexScript: false }));
    last = m.index + m[0].length;
  }
  if (last < text.length) out.push(new TextRun({ ...base, text: text.slice(last) }));
  return out;
}

function inline(raw, base = {}, opt = {}) {
  const parts = typo(raw).split(/(\*\*[^*]+\*\*|\*[^*]+\*|\[\^\d+\]|✎)/g).filter((p) => p !== "");
  const runs = [];
  for (const p of parts) {
    if (p.startsWith("**") && p.endsWith("**")) runs.push(...arabicRuns(p.slice(2, -2), { ...base, bold: true, color: opt.boldColor || TEAL }, opt.arSize));
    else if (p.startsWith("*") && p.endsWith("*") && p.length > 2) runs.push(...arabicRuns(p.slice(1, -1), { ...base, italics: !base.italics }, opt.arSize));
    else if (/^\[\^\d+\]$/.test(p)) {
      if (!FOOTNOTES_OK) throw new Error("Geniş Özet'te dipnot işareti ([^n]) kullanılmaz: bilgiyi B2 maddesi ya da KAVRAM kutusu yap.");
      runs.push(new FootnoteReferenceRun(parseInt(p.slice(2, -1), 10)));
    } else if (p === "✎") runs.push(new TextRun({ ...base, text: "✎", font: font(SYM) }));
    else runs.push(...arabicRuns(p, base, opt.arSize));
  }
  return runs;
}

// ---------- ortak parçalar ----------
const spacer = (after = 120) => new Paragraph({ spacing: { before: 0, after, line: 240 }, children: [new TextRun({ text: "", size: 8 })] });
const pageBreak = () => new Paragraph({ pageBreakBefore: true, spacing: { after: 0 }, children: [] });
const pageRef = (page) => (page ? [new TextRun({ text: "  · " + typo(page), color: "7F7F7F", size: 18, bold: false })] : []);
const tealRule = { bottom: { style: BorderStyle.SINGLE, size: 10, color: TEAL, space: 4 } };

// ✎ düzeltme notu: "açıklama||Arapça ibare||Arapça ibare" — Arapça her zaman ayrı sağdan-sola satırda
function noteParagraphs(rawEscaped) {
  const [tr, ...ars] = rawEscaped.split("||").map(unesc);
  const common = {
    indent: { left: 284 },
    shading: { fill: "FFF8E1", type: ShadingType.CLEAR, color: "auto" },
    border: { left: { style: BorderStyle.SINGLE, size: 12, color: GOLD, space: 6 } },
  };
  const out = [new Paragraph({ ...common, alignment: AlignmentType.JUSTIFIED, keepNext: ars.length > 0,
    spacing: { before: 0, after: ars.length ? 0 : 120, line: 260, lineRule: LineRuleType.AUTO },
    children: [new TextRun({ text: "✎ ", font: font(SYM), color: "7F6000", size: 18 }),
      new TextRun({ text: "düzeltme: ", bold: true, italics: true, color: "7F6000", size: 18 }),
      ...inline(tr, { italics: true, color: "7F6000", size: 18 })] })];
  ars.forEach((a, i) => out.push(new Paragraph({ ...common, bidirectional: true, alignment: AlignmentType.START, keepNext: i < ars.length - 1,
    spacing: { before: 20, after: i === ars.length - 1 ? 120 : 0, line: 300, lineRule: LineRuleType.AUTO },
    children: [new TextRun({ text: "«" + a.trim() + "»", rightToLeft: true, font: font(AMIRI), size: 22, sizeComplexScript: 22, color: "5C4500" })] })));
  return out;
}

function headerFooter(title) {
  return {
    headers: {
      default: new Header({ children: [new Paragraph({
        alignment: AlignmentType.RIGHT, spacing: { after: 0 },
        border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: "BFBFBF", space: 4 } },
        children: [new TextRun({ text: typo(title), size: 16, color: "7F7F7F", font: font(BODY) })],
      })] }),
      first: new Header({ children: [new Paragraph({ children: [] })] }),
    },
    footers: {
      default: new Footer({ children: [new Paragraph({
        alignment: AlignmentType.CENTER,
        children: [new TextRun({ children: ["— ", PageNumber.CURRENT, " —"], size: 18, color: "7F7F7F" })],
      })] }),
      first: new Footer({ children: [new Paragraph({ children: [] })] }),
    },
  };
}

const sectionProps = {
  page: { size: { width: PAGE_W, height: PAGE_H }, margin: { top: MARGIN, right: MARGIN, bottom: MARGIN, left: MARGIN, header: 708, footer: 708 } },
  titlePage: true,
};
// Başlıklar Word'ün "Başlık 1/2" stilini taşır (gezinti bölmesi, PDF yer imleri, isteğe bağlı İçindekiler);
// stiller nötrdür, görünümü yalnızca paragrafın kendi biçimi belirler.
const neutralHeading = (lvl) => ({ run: { font: BODY, size: 22, color: DARK, bold: false, italics: false }, paragraph: { outlineLevel: lvl, spacing: LINE } });
// Dil: metin Türkçe (yazım denetimi, İ/ı büyük-küçük harf), sağdan sola satırlar Arapça.
// widowControl: sayfa başında ya da sonunda tek satır kalmaz.
const baseStyles = { default: {
  document: { run: { font: BODY, size: 22, color: DARK, language: { value: "tr-TR", eastAsia: "tr-TR", bidirectional: "ar-SA" } },
    paragraph: { spacing: LINE, widowControl: true } },
  heading1: neutralHeading(0), heading2: neutralHeading(1),
} };

function singleCellBox({ fill, border, borderSize = 6, children, margins = { top: 160, bottom: 160, left: 220, right: 220 } }) {
  const b = { style: BorderStyle.SINGLE, size: borderSize, color: border };
  const none = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
  return new Table({
    width: { size: CONTENT_W, type: WidthType.DXA }, columnWidths: [CONTENT_W],
    borders: { top: b, bottom: b, left: b, right: b, insideHorizontal: none, insideVertical: none },
    rows: [new TableRow({ cantSplit: true, children: [new TableCell({
      width: { size: CONTENT_W, type: WidthType.DXA },
      shading: fill ? { fill, type: ShadingType.CLEAR, color: "auto" } : undefined,
      margins, borders: { top: b, bottom: b, left: b, right: b }, children,
    })] })],
  });
}

function labelRuns(label, color) {
  const [emo, ...rest] = label.split(" ");
  return [
    new TextRun({ text: emo + " ", font: font(EMOJI), size: 20 }),
    new TextRun({ text: typo(rest.join(" ")), bold: true, color, size: 19, characterSpacing: 10 }),
  ];
}

// COVER|<etiket>|<BAŞLIK>|<alt başlık>|<müellif>|<eser · bölüm>
function cover(body, rest, before) {
  const [label, title, subtitle, author, book] = fieldsN(rest, 5, 5, "COVER|etiket|BAŞLIK|alt başlık|müellif|eser · bölüm").map(typo);
  body.push(new Paragraph({ spacing: { before, after: 200 }, alignment: AlignmentType.CENTER,
    children: [new TextRun({ text: label, bold: true, color: RED, size: 26, characterSpacing: 120 })] }));
  body.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 0, after: 80 },
    border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: GOLD, space: 10 } },
    children: [new TextRun({ text: title, bold: true, color: TEAL, size: 56 })] }));
  body.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 240, after: 720 },
    children: [new TextRun({ text: subtitle, italics: true, color: GRAY, size: 26 })] }));
  body.push(singleCellBox({ fill: "FFFBEF", border: GOLD, borderSize: 12, margins: { top: 240, bottom: 240, left: 300, right: 300 }, children: [
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 80 }, children: [new TextRun({ text: author, bold: true, color: TEAL, size: 28 })] }),
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 0 }, children: [new TextRun({ text: book, italics: true, color: GRAY, size: 21 })] }),
  ] }));
}

// o = { v: dikey boşluk, l1/r1: sol hücre, l2/r2: sağ hücre iç boşlukları, size: sağ sütun yazı boyu }
function twoColTable(rows, w1, o) {
  const w2 = CONTENT_W - w1;
  return new Table({ width: { size: CONTENT_W, type: WidthType.DXA }, columnWidths: [w1, w2], rows: rows.map(({ fill, accent, left, right }) => {
    const b = { style: BorderStyle.SINGLE, size: 6, color: accent };
    const lt = { style: BorderStyle.SINGLE, size: 4, color: "D9D9D9" };
    return new TableRow({ cantSplit: true, children: [
      new TableCell({ width: { size: w1, type: WidthType.DXA }, shading: { fill, type: ShadingType.CLEAR, color: "auto" },
        borders: { top: b, bottom: b, left: b, right: b }, margins: { top: o.v, bottom: o.v, left: o.l1, right: o.r1 }, verticalAlign: VerticalAlign.CENTER,
        children: [new Paragraph({ spacing: { before: 0, after: 0 }, children: left })] }),
      new TableCell({ width: { size: w2, type: WidthType.DXA }, borders: { top: lt, bottom: lt, left: b, right: lt },
        margins: { top: o.v, bottom: o.v, left: o.l2, right: o.r2 }, verticalAlign: VerticalAlign.CENTER,
        children: [new Paragraph({ spacing: { before: 0, after: 0, line: 264, lineRule: LineRuleType.AUTO }, children: [new TextRun({ text: right, italics: true, size: o.size, color: GRAY })] })] }),
    ] });
  }) });
}

function legend(body, used) { // Geniş Özet kapağı: RENK REHBERİ — yalnızca belgede kullanılan kutular
  const items = [
    ["kuran", "KURAN", "📖 KUR'ÂN-I KERÎM", "Âyet-i kerîmeler: Arapça aslı ve meali"],
    ["hadis", "HADIS", "📜 HADİS-İ ŞERÎF", "Hadis-i şerifler: Arapça lafzı ve tercümesi"],
    ["kavram", "KAVRAM", "💡 KAVRAM", "Temel kavramların tanımları"],
    ["soz", "SOZ", "💬 SÖZ", used.has("KURAN") || used.has("HADIS") ? "Âlimlerin sözleri ve rivâyetler" : "Önemli sözler ve alıntılar"],
    ["akil", "AKIL", "📌 AKILDA KALACAKLAR", "Bölümün akılda tutulacak ana noktaları"],
  ].filter(([, tag]) => used.has(tag));
  if (items.length) {
    body.push(new Paragraph({ spacing: { before: 900, after: 120 }, alignment: AlignmentType.CENTER,
      children: [new TextRun({ text: "RENK REHBERİ", bold: true, color: TEAL, size: 20, characterSpacing: 60 })] }));
    body.push(twoColTable(items.map(([k, , lab, desc]) => ({ ...BOX[k], left: labelRuns(lab, BOX[k].accent), right: desc })), 3400,
      { v: 90, l1: 160, r1: 120, l2: 200, r2: 120, size: 20 }));
  }
  body.push(pageBreak());
}

function guide(body, has) { // Açıklamalı Tam Metin kapağı: OKUMA KILAVUZU — yalnızca belgede bulunan öğeler
  body.push(new Paragraph({ spacing: { before: 800, after: 120 }, alignment: AlignmentType.CENTER,
    children: [new TextRun({ text: "OKUMA KILAVUZU", bold: true, color: TEAL, size: 20, characterSpacing: 60 })] }));
  const items = [
    [true, "Kitabın metni", "Siyah, iki yana yaslı paragraflar. Taramadaki yazım hataları düzeltilmiş, sayfa başlıkları ayıklanmıştır.", "FFFFFF", "7F7F7F"],
    [true, "(Açıklama)", "Mavi zeminli, parantez içindeki bölüm: paragrafın sade anlatımı ve günlük hayattan örnek.", "EEF4FA", BLUE],
    [has.arabic, "Arapça ibare", "Kitaptaki Arapça ibareler ayrı satırda, sağdan sola; âyetler mushaf hattıyla verilmiştir.", "FFF2CC", GOLD],
    [has.notes, "✎ düzeltme", "Taramada bozuk çıkan yerlerin Arapça aslına veya bağlama göre nasıl kurulduğunu gösteren not.", "FFF8E1", GOLD],
    [has.footnotes, "Dipnotlar", "Kitaptaki dipnotlar sayfa altında, belge boyunca sıralı numarayla yer alır.", "FFFFFF", TEAL],
  ].filter(([show]) => show);
  body.push(twoColTable(items.map(([, a, b, fill, accent]) => ({ fill, accent, right: b,
    left: a.startsWith("✎")
      ? [new TextRun({ text: "✎ ", font: font(SYM), color: accent, size: 20 }), new TextRun({ text: a.slice(2), bold: true, color: accent, size: 20 })]
      : [new TextRun({ text: a, bold: true, color: accent, size: 20 })] })), 2300,
    { v: 80, l1: 140, r1: 100, l2: 180, r2: 100, size: 19 }));
  body.push(pageBreak());
}

function toc(body, title) { // isteğe bağlı İÇİNDEKİLER: Word açılışta günceller, to_pdf.py PDF'te doldurur
  body.push(new Paragraph({ keepNext: true, spacing: { before: 0, after: 200 }, border: tealRule,
    children: [new TextRun({ text: typo(title), bold: true, color: TEAL, size: 30 })] }));
  body.push(new TableOfContents(title, { hyperlink: true, headingStyleRange: "1-2" }));
  body.push(pageBreak());
}

// Belge özellikleri (Dosya > Bilgi): başlık, konu, müellif · eser, üreten skill sürümü. Yazar alanı boş kalır.
function docProps(lines, kind) {
  const l = lines.find((x) => parse(x.text).tag === "COVER");
  const f = l ? fields(parse(l.text).rest).map((x) => typo(x.trim())) : [];
  return {
    title: f[1] || kind, subject: kind, description: [f[3], f[4]].filter(Boolean).join(" — "),
    creator: "", lastModifiedBy: "", customProperties: [{ name: "Skill", value: `genis-ozet-aciklamali-metin ${VERSION}` }],
  };
}

// Word dosyasını klasör girdisi olmadan yeniden paketler (bulut servislerinde açılmama sorununa karşı)
async function packDocx(doc) {
  const buf = await Packer.toBuffer(doc);
  let JSZip;
  try { JSZip = require(require.resolve("jszip", { paths: [path.dirname(require.resolve("docx"))] })); }
  catch (e) { return buf; }
  const src = await JSZip.loadAsync(buf);
  const out = new JSZip();
  for (const [name, file] of Object.entries(src.files)) {
    if (!file.dir) out.file(name, await file.async("nodebuffer"), { createFolders: false, date: file.date });
  }
  return out.generateAsync({ type: "nodebuffer", compression: "DEFLATE", compressionOptions: { level: 9 } });
}

const bullets = { config: [{ reference: "madde", levels: [
  { level: 0, format: LevelFormat.BULLET, text: "●", alignment: AlignmentType.LEFT,
    style: { paragraph: { indent: { left: 360, hanging: 270 } }, run: { color: RED, font: font(SYM), size: 16 } } },
  { level: 1, format: LevelFormat.BULLET, text: "◦", alignment: AlignmentType.LEFT,
    style: { paragraph: { indent: { left: 760, hanging: 270 } }, run: { color: BLUE, font: font(SYM), size: 22 } } },
] }] };

// ======================================================================
//  GENİŞ ÖZET
// ======================================================================
function buildOzet(lines) {
  FOOTNOTES_OK = false;
  const body = [];
  const used = new Set(lines.map((l) => parse(l.text).tag));
  const count = {};
  let h1 = 0, h2 = 0, table = null, prev = "", soru = 0;

  const flushTable = () => {
    if (!table) return;
    const n = table.header.length;
    const weights = n === 2 ? [30, 70] : n === 3 ? [26, 34, 40] : Array(n).fill(100 / n);
    const widths = weights.map((w) => Math.round((CONTENT_W * w) / 100));
    widths[n - 1] = CONTENT_W - widths.slice(0, -1).reduce((a, b) => a + b, 0);
    const thin = { style: BorderStyle.SINGLE, size: 4, color: "BFBFBF" };
    const borders = { top: thin, bottom: thin, left: thin, right: thin };
    const cell = (txt, i, fill, head) => new TableCell({
      width: { size: widths[i], type: WidthType.DXA }, borders,
      shading: { fill, type: ShadingType.CLEAR, color: "auto" },
      margins: { top: 80, bottom: 80, left: 120, right: 120 }, verticalAlign: VerticalAlign.CENTER,
      children: [new Paragraph({ spacing: { before: 0, after: 0, line: 264, lineRule: LineRuleType.AUTO }, alignment: AlignmentType.LEFT,
        children: head ? [new TextRun({ text: typo(txt), bold: true, color: "FFFFFF", size: 20 })]
          : inline(txt, { size: 20, bold: i === 0 && n > 2, color: i === 0 && n > 2 ? TEAL : DARK }) })],
    });
    const rows = [new TableRow({ tableHeader: true, cantSplit: true, children: table.header.map((t, i) => cell(t, i, BLUE, true)) })];
    table.rows.forEach((r, k) => rows.push(new TableRow({ cantSplit: true, children: r.map((t, i) => cell(t, i, k % 2 ? "F2F2F2" : "FFFFFF", false)) })));
    body.push(spacer(40));
    body.push(new Table({ width: { size: CONTENT_W, type: WidthType.DXA }, columnWidths: widths, rows }));
    body.push(spacer(160));
    table = null;
  };

  const box = (kind, label, arabic, turkish, ref) => {
    const { fill, accent } = BOX[kind];
    const kids = [new Paragraph({ spacing: { before: 0, after: 100 }, keepNext: true, children: labelRuns(label, accent) })];
    if (arabic) {
      const isQ = kind === "kuran";
      const sz = isQ ? 30 : 28;
      const br = (t) => new TextRun({ text: t, rightToLeft: true, font: font(AMIRI), size: sz, sizeComplexScript: sz, color: accent });
      kids.push(new Paragraph({ bidirectional: true, alignment: AlignmentType.START, spacing: { before: 0, after: 120, line: 360, lineRule: LineRuleType.AUTO }, children: [
        br(isQ ? "﴿" : "«"),
        new TextRun({ text: arabic, rightToLeft: true, font: font(isQ ? HAFS : AMIRI), size: sz, sizeComplexScript: sz, color: "1A1A1A" }),
        br(isQ ? "﴾" : "»"),
      ] }));
    }
    if (turkish) kids.push(new Paragraph({ alignment: AlignmentType.JUSTIFIED, spacing: { before: 0, after: ref ? 80 : 0, ...LINE }, children: inline(turkish, { italics: true, size: 22 }) }));
    if (ref) kids.push(new Paragraph({ alignment: AlignmentType.RIGHT, spacing: { before: 0, after: 0 }, children: [new TextRun({ text: "— " + typo(ref), size: 17, color: accent })] }));
    body.push(spacer(40));
    body.push(singleCellBox({ fill, border: accent, children: kids }));
    body.push(spacer(140));
  };

  const akil = (items) => { // isteğe bağlı: bölüm sonu "Akılda Kalacaklar" kutusu
    const { fill, accent } = BOX.akil;
    const kids = [new Paragraph({ spacing: { before: 0, after: 100 }, keepNext: true, children: labelRuns("📌 AKILDA KALACAKLAR", accent) }),
      ...items.map((t, i) => new Paragraph({ numbering: { reference: "madde", level: 0 }, alignment: AlignmentType.JUSTIFIED,
        spacing: { before: 0, after: i === items.length - 1 ? 0 : 60, ...LINE }, children: inline(t, {}, { boldColor: TEAL }) }))];
    body.push(spacer(40));
    body.push(singleCellBox({ fill, border: accent, children: kids }));
    body.push(spacer(140));
  };

  eachLine(lines, ({ tag, rest }) => {
    if (tag !== "ROW" && tag !== "TABLE" && tag !== "ENDTABLE") flushTable();
    count[tag] = (count[tag] || 0) + 1;
    switch (tag) {
      case "OUT": case "HEADER": break;
      case "COVER": cover(body, rest, 2600); break;
      case "LEGEND": legend(body, used); break;
      case "TOC": toc(body, whole(rest).trim() || "İÇİNDEKİLER"); break;
      case "H1": {
        const { title, page } = headingParts(rest);
        h1++; h2 = 0;
        body.push(new Paragraph({ heading: HeadingLevel.HEADING_1, keepNext: true, spacing: { before: 420, after: 160 },
          border: { bottom: { style: BorderStyle.SINGLE, size: 10, color: TEAL, space: 4 } },
          children: [new TextRun({ text: `${h1}. `, bold: true, color: RED, size: 30 }), new TextRun({ text: typo(title), bold: true, color: TEAL, size: 30 }), ...pageRef(page)] }));
        break;
      }
      case "H2": {
        const { title, page } = headingParts(rest);
        h2++;
        body.push(new Paragraph({ heading: HeadingLevel.HEADING_2, keepNext: true, spacing: { before: 280, after: 80 },
          children: [new TextRun({ text: `${h1}.${h2}  `, bold: true, color: RED, size: 25 }), ...inline(title, { bold: true, color: BLUE, size: 25 }), ...pageRef(page)] }));
        break;
      }
      case "INTRO":
        body.push(new Paragraph({ keepNext: true, alignment: AlignmentType.JUSTIFIED, spacing: { before: 0, after: 100, ...LINE },
          children: inline(whole(rest), { italics: true, color: GRAY }) }));
        break;
      case "B1": case "B2":
        body.push(new Paragraph({ numbering: { reference: "madde", level: tag === "B1" ? 0 : 1 }, alignment: AlignmentType.JUSTIFIED,
          spacing: { before: 0, after: 70, ...LINE }, children: inline(whole(rest), {}, { boldColor: tag === "B1" ? TEAL : RED }) }));
        break;
      case "KURAN": case "HADIS": {
        const [label, arabic, turkish, ref] = fieldsN(rest, 4, 4, `${tag}|etiket|Arapça|"Türkçe"|kaynak`);
        box(tag === "KURAN" ? "kuran" : "hadis", label, tag === "KURAN" ? ayahText(arabic) : arabic.trim(), turkish, ref.trim());
        break;
      }
      case "KAVRAM": { const [label, def] = lastFree(rest, 2, "KAVRAM|etiket|tanım"); box("kavram", label, null, def, null); break; }
      case "SOZ": { const [label, quote, ref] = fieldsN(rest, 2, 3, `SOZ|etiket|"söz"|kaynak`); box("soz", label, null, quote, ref.trim()); break; }
      case "AKIL": {
        const items = rest.split("||").map(unesc).map((s) => s.trim()).filter(Boolean);
        if (!items.length) throw new Error("AKIL en az bir madde ister: AKIL|madde||madde");
        akil(items);
        break;
      }
      case "SORU":
        if (prev !== "SORU") {
          soru = 0;
          body.push(new Paragraph({ keepNext: true, spacing: { before: 240, after: 100 }, children: labelRuns("❓ TEKRAR SORULARI", TEAL) }));
        }
        soru++;
        body.push(new Paragraph({ alignment: AlignmentType.JUSTIFIED, spacing: { before: 0, after: 70, ...LINE }, indent: { left: 360, hanging: 360 },
          children: [new TextRun({ text: `${soru}. `, bold: true, color: RED }), ...inline(whole(rest))] }));
        break;
      case "TABLE":
        table = { header: fields(rest), rows: [] };
        if (table.header.length < 2) throw new Error("TABLE en az iki başlık ister.");
        break;
      case "ROW": {
        if (!table) throw new Error("TABLE olmadan ROW.");
        const r = fields(rest);
        if (r.length !== table.header.length) throw new Error(`ROW ${r.length} hücre, TABLE başlığı ${table.header.length}. İçerikte düz "|" varsa "\\|" yaz.`);
        table.rows.push(r);
        break;
      }
      case "ENDTABLE": flushTable(); break;
      case "NOTE": body.push(...noteParagraphs(rest)); break;
      case "SRCH":
        body.push(new Paragraph({ heading: HeadingLevel.HEADING_1, keepNext: true, spacing: { before: 480, after: 160 },
          border: { bottom: { style: BorderStyle.SINGLE, size: 10, color: TEAL, space: 4 } },
          children: [new TextRun({ text: typo(whole(rest)), bold: true, color: TEAL, size: 30 })] }));
        break;
      case "SRC": {
        const [author, title] = whole(rest).split(" — ");
        body.push(new Paragraph({ spacing: { before: 0, after: 50, line: 264, lineRule: LineRuleType.AUTO }, indent: { left: 300, hanging: 300 },
          children: [new TextRun({ text: "▸ ", font: font(SYM), color: RED, size: 20 }), new TextRun({ text: typo(author), bold: true, color: TEAL, size: 21 }),
            new TextRun({ text: " — ", color: GRAY, size: 21 }), ...inline(title || "", { italics: true, size: 21 })] }));
        break;
      }
      case "CLOSE":
        body.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 600, after: 0 },
          border: { top: { style: BorderStyle.SINGLE, size: 12, color: GOLD, space: 12 } },
          children: [new TextRun({ text: typo(whole(rest)), italics: true, color: GRAY, size: 22 })] }));
        break;
      default: throw new Error(`Bilinmeyen etiket (özet): "${tag}"`);
    }
    prev = tag;
  });
  flushTable();

  const c = (t) => count[t] || 0;
  const summary = `Geniş Özet: ${c("H1")} bölüm · ${c("H2")} konu · ${c("B1") + c("B2")} madde · ${c("KURAN")} âyet · ${c("HADIS")} hadis · `
    + `${c("KAVRAM")} kavram · ${c("SOZ")} söz · ${c("TABLE")} tablo · ${c("NOTE")} ✎ not`;
  const doc = new Document({
    ...docProps(lines, "Geniş Özet"),
    features: used.has("TOC") ? { updateFields: true } : undefined,
    styles: baseStyles,
    numbering: bullets,
    sections: [{ properties: sectionProps, ...headerFooter(meta(lines, "HEADER", "GENİŞ ÖZET")), children: body }],
  });
  return { doc, summary };
}

// ======================================================================
//  AÇIKLAMALI TAM METİN
// ======================================================================
function buildMetin(lines, fnLines) {
  FOOTNOTES_OK = true;
  const footnotes = {};
  for (const L of fnLines) {
    const m = L.text.replace(/\\\|/g, ESC).match(/^FN\|(\d+)\|(.*)$/);
    if (!m) throw new Error(`${L.where}: dipnot satırı "FN|<n>|<metin>" biçiminde değil\n    ${L.text.slice(0, 140)}`);
    if (footnotes[m[1]]) throw new Error(`${L.where}: ${m[1]} numaralı dipnot iki kez tanımlı`);
    footnotes[m[1]] = { children: unesc(m[2]).split(" ¶ ").map((para, i) => new Paragraph({ alignment: AlignmentType.JUSTIFIED,
      spacing: { before: 0, after: 40, line: 240, lineRule: LineRuleType.AUTO }, children: inline((i === 0 ? " " : "") + para, { size: 17 }, { arSize: 19 }) })) };
  }
  const refs = lines.map((l) => l.text).join(" ").match(/\[\^(\d+)\]/g) || [];
  const missing = refs.map((r) => r.slice(2, -1)).filter((n) => !footnotes[n]);
  if (missing.length) throw new Error("Metni olmayan dipnot işaretleri: " + missing.join(", "));

  const used = new Set(lines.map((l) => parse(l.text).tag));
  const has = { arabic: used.has("AR") || used.has("AYET"), notes: used.has("N"), footnotes: refs.length > 0 };
  const count = {};
  const body = [];
  const tags = lines.map((l) => parse(l.text).tag);
  let idx = -1;
  eachLine(lines, ({ tag, rest }) => {
    idx++;
    const next = tags[idx + 1];
    count[tag] = (count[tag] || 0) + 1;
    const t = whole(rest);
    switch (tag) {
      case "OUT": case "HEADER": break;
      case "COVER": cover(body, rest, 2200); break;
      case "GUIDE": guide(body, has); break;
      case "TOC": toc(body, t.trim() || "İÇİNDEKİLER"); break;
      case "H1": {
        const { title, page } = headingParts(rest);
        body.push(new Paragraph({ heading: HeadingLevel.HEADING_1, keepNext: true, alignment: AlignmentType.CENTER, spacing: { before: 360, after: 200 },
          border: { bottom: { style: BorderStyle.SINGLE, size: 10, color: TEAL, space: 6 } },
          children: [new TextRun({ text: typo(title), bold: true, color: TEAL, size: 27 }), ...pageRef(page)] }));
        break;
      }
      case "H2": {
        const { title, page } = headingParts(rest);
        body.push(new Paragraph({ heading: HeadingLevel.HEADING_2, keepNext: true, alignment: AlignmentType.CENTER, spacing: { before: 240, after: 160 },
          children: [new TextRun({ text: typo(title), bold: true, color: BLUE, size: 24 }), ...pageRef(page)] }));
        break;
      }
      case "S":
        body.push(new Paragraph({ keepNext: true, spacing: { before: 120, after: 80, ...LINE }, indent: { firstLine: 284 },
          children: inline(t, { bold: true, color: TEAL }) }));
        break;
      case "P": // ardından gelen Arapça satırı ya da ":" ile açtığı listeyi aynı sayfada tut
        body.push(new Paragraph({ alignment: AlignmentType.JUSTIFIED, spacing: { before: 0, after: 120, ...LINE }, indent: { firstLine: 284 },
          keepNext: next === "AYET" || next === "AR" || (/:\s*$/.test(t) && next === "L"), children: inline(t, {}, { boldColor: DARK }) }));
        break;
      case "L":
        body.push(new Paragraph({ alignment: AlignmentType.JUSTIFIED, spacing: { before: 0, after: 80, ...LINE }, indent: { left: 567 },
          children: inline(t, {}) }));
        break;
      case "AR": // kitaptaki Arapça ibare (hadis, söz, şiir): ayrı satırda, sağdan sola
        body.push(new Paragraph({ bidirectional: true, alignment: AlignmentType.START, spacing: { before: 40, after: 120, line: 360, lineRule: LineRuleType.AUTO },
          children: [new TextRun({ text: t.trim(), rightToLeft: true, font: font(AMIRI), size: 28, sizeComplexScript: 28, color: "1A1A1A" })] }));
        break;
      case "AYET": { // kitaptaki âyet: mushaf hattıyla, ﴿ ﴾ içinde; isteğe bağlı kaynak
        const [ar, ref] = fieldsN(rest, 1, 2, "AYET|Arapça|kaynak");
        const br = (x) => new TextRun({ text: x, rightToLeft: true, font: font(AMIRI), size: 30, sizeComplexScript: 30, color: GOLD });
        body.push(new Paragraph({ bidirectional: true, alignment: AlignmentType.START, keepNext: !!ref.trim(),
          spacing: { before: 40, after: ref.trim() ? 40 : 120, line: 360, lineRule: LineRuleType.AUTO },
          children: [br("﴿"), new TextRun({ text: ayahText(ar), rightToLeft: true, font: font(HAFS), size: 30, sizeComplexScript: 30, color: "1A1A1A" }), br("﴾")] }));
        if (ref.trim()) body.push(new Paragraph({ alignment: AlignmentType.RIGHT, spacing: { before: 0, after: 120 },
          children: [new TextRun({ text: "— " + typo(ref.trim()), size: 17, color: GOLD })] }));
        break;
      }
      case "A":
        body.push(new Paragraph({ alignment: AlignmentType.JUSTIFIED, spacing: { before: 40, after: 220, line: 276, lineRule: LineRuleType.AUTO },
          indent: { left: 284 },
          shading: { fill: "EEF4FA", type: ShadingType.CLEAR, color: "auto" },
          border: { left: { style: BorderStyle.SINGLE, size: 18, color: BLUE, space: 8 } },
          children: [new TextRun({ text: "(", bold: true, color: BLUE, size: 21 }), ...inline(t, { size: 21, color: "1F3A5F" }, { boldColor: RED }),
            new TextRun({ text: ")", bold: true, color: BLUE, size: 21 })] }));
        break;
      case "N": body.push(...noteParagraphs(rest)); break;
      case "SOZLUK": // isteğe bağlı: Terimler Sözlüğü başlığı (yeni sayfada)
        body.push(new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: true, keepNext: true, alignment: AlignmentType.CENTER,
          spacing: { before: 0, after: 200 }, border: { bottom: { style: BorderStyle.SINGLE, size: 10, color: TEAL, space: 6 } },
          children: [new TextRun({ text: typo(t.trim()) || "TERİMLER SÖZLÜĞÜ", bold: true, color: TEAL, size: 27 })] }));
        break;
      case "TERIM": { // isteğe bağlı: TERIM|terim|tanım
        const [term, def] = lastFree(rest, 2, "TERIM|terim|tanım");
        body.push(new Paragraph({ alignment: AlignmentType.LEFT, spacing: { before: 0, after: 80, ...LINE }, indent: { left: 300, hanging: 300 },
          children: [new TextRun({ text: "▸ ", font: font(SYM), color: RED, size: 20 }), new TextRun({ text: typo(term.trim()), bold: true, color: TEAL }),
            new TextRun({ text: " — ", color: GRAY }), ...inline(def.trim())] }));
        break;
      }
      default: throw new Error(`Bilinmeyen etiket (metin): "${tag}"`);
    }
  });
  const c = (x) => count[x] || 0;
  const summary = `Açıklamalı Tam Metin: ${c("P")} paragraf · ${c("L")} madde · ${c("A")} açıklama · ${Object.keys(footnotes).length} dipnot · `
    + `${c("N")} ✎ not · ${c("AR") + c("AYET")} Arapça satır`;
  const doc = new Document({
    ...docProps(lines, "Açıklamalı Tam Metin"),
    features: used.has("TOC") ? { updateFields: true } : undefined,
    styles: { ...baseStyles, paragraphStyles: [{ id: "FootnoteText", name: "footnote text", basedOn: "Normal", run: { size: 17 }, paragraph: { spacing: { after: 40, line: 240 } } }] },
    footnotes,
    sections: [{ properties: sectionProps, ...headerFooter(meta(lines, "HEADER", "Açıklamalı Tam Metin")), children: body }],
  });
  return { doc, summary };
}

(async () => {
  const jobs = [];
  if (WHICH !== "metin") {
    const L = linesOf(/^ozet.*\.txt$/i);
    if (L.length) jobs.push([meta(L, "OUT", "GENIS_OZET.docx"), buildOzet(L)]);
  }
  if (WHICH !== "ozet") {
    const L = linesOf(/^metin.*\.txt$/i);
    const F = fs.existsSync(path.join(DIR, "dipnotlar.txt")) ? readLines("dipnotlar.txt") : [];
    if (L.length) jobs.push([meta(L, "OUT", "ACIKLAMALI_TAM_METIN.docx"), buildMetin(L, F)]);
  }
  if (!jobs.length) throw new Error("İçerik bulunamadı: " + DIR + " içinde ozet*.txt / metin*.txt yok");
  fs.mkdirSync(OUT, { recursive: true });
  console.log(`build.js ${VERSION}${DOCX_VERSION ? " · docx " + DOCX_VERSION : ""}`);
  for (const [name, { doc, summary }] of jobs) {
    fs.writeFileSync(path.join(OUT, name), await packDocx(doc));
    console.log(`yazıldı: ${path.join(OUT, name)}  (${summary})`);
  }
})().catch((e) => { console.error("HATA:", e.message || e); process.exit(1); });
