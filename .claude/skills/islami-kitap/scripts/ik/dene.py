# -*- coding: utf-8 -*-
"""Bitmiş çıktıları okuyucu gibi açıp dener (kitap.py dene): "önce aç, kendin dene, hata varsa düzelt, sonra getir".

Dosya açılıyor mu, kitap.md'nin son hâlinden mi üretilmiş; boş, taşan ya da birkaç satırda kalan sayfa, bölünen tablo,
kelime arası fazla açılan satır, baskıya geçmiş işaret ({lugat:…}, **, :::) var mı; başlıkların hepsi yerinde mi, iç
bağlantılar bir yere gidiyor mu; kapağın sırtı kitabın sayfa sayısına uyuyor mu. Sonra son bakıştan beri değişen sayfaları
resme dizer.
Mekanik sınama gözün yerini tutmaz: resimler açılıp bakılmadan çıktı kullanıcıya götürülmez.
"""
import hashlib
import html
import json
import re
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path, PurePosixPath

from .duzen import Duzen
from .satir import duz

COZ = 40          # sayfa yoklaması (nokta/inç); yer ölçmeye yeter, 400 sayfa birkaç saniye sürer
KOYU = 190        # bundan açık griler (kutu zemini, filigran) yazı sayılmaz
PAY_MM = 2.0      # yazı kenar boşluğuna bundan fazla girerse taşmıştır
AZ_SATIR = 5      # önceki sayfadan taşıp bu kadar ya da daha az satırda kalan sayfa toplanmalıdır
SEYREK = 0.55     # kelime arası, satır yüksekliğinin bu katını geçerse satır gözle görülür biçimde açıktır (olağanı 0,2)
_H = "A-Za-zçğıöşüÇĞİÖŞÜâîûÂÎÛ"
# Tanınmayan ya da yanlış yazılmış işaret okuyucuya olduğu gibi gider: {sav }, {lügat:…}, ##Başlık, *yarım italik
ISARET = re.compile(rf"\{{[^{{}}]{{0,80}}[{_H}][^{{}}]{{0,80}}\}}|:::|\*\*|\*(?=[{_H}])|(?<=[{_H}])\*|\[\^[^\]\s]+\]|\ufffd"
                    rf"|(?m:^[ \t]*#{{1,6}}[ \t]?[{_H}]\w*)")
BORU = re.compile(r"(?m)^.*\|.*\|.*$")  # tabloya dönüşmemiş tablo satırı (TXT'de tablo zaten böyle yazılır)
# Boş bırakılan künye alanından geriye kalan noktalama: "© Örnek Yazar, ." (kitapçıkta yan yana iki sayfa karışmasın diye
# arada en çok üç boşluk aranır)
YETIM = re.compile(r"[,;:][ \u00a0]{0,3}[,;.](?!\.)|\(\)|“”")
ALAN_HATASI = re.compile(r"Error! |Hata! |Error: Reference source not found|Hata: Başvuru kaynağı bulunamadı")


class Rapor:
    def __init__(self):
        self.satirlar, self.hata, self.resimler = [], 0, []

    def baslik(self, s):
        self.satirlar.append(s)

    def iyi(self, s):
        self.satirlar.append("  ✓ " + s)

    def bak(self, s):
        self.satirlar.append("  • " + s)

    def kotu(self, s):
        self.hata += 1
        self.satirlar.append("  ✗ " + s)


# ---------------- güncellik ----------------
def kaynak_izi(kitap):
    """Çıktıyı belirleyen metnin parmak izi. Derleme başlarken alınır: derleme sürerken yapılan değişiklik çıktıya girmez."""
    kitap = Path(kitap)
    h = hashlib.sha256()
    for f in (kitap, kitap.parent / "acilis.md"):
        if f.exists():
            h.update(f.read_bytes())
    return h.hexdigest()[:20]


def _kayit(cikti, ad, veri=None):
    f = Path(cikti) / ".ara" / ad
    if veri is None:
        try:
            return json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {}
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(veri, ensure_ascii=False, indent=0), encoding="utf-8")
    return veri


def kaydet(cikti, dosyalar, iz, kesin=None):
    """Üretilen dosyaların hangi metinden çıktığını (cikti/.ara/surum.json) ve üretilirken bulunan kesin hataları yazar
    (kesin-hata.json; kesin: {dosya adı: [hata]}). Kaybolan dipnot bitmiş PDF'ten okunamaz, dene onu buradan öğrenir."""
    d, h = _kayit(cikti, "surum.json"), _kayit(cikti, "kesin-hata.json")
    for f in dosyalar:
        d[Path(f).name] = iz
        h[Path(f).name] = (kesin or {}).get(Path(f).name, [])
    _kayit(cikti, "surum.json", d)
    _kayit(cikti, "kesin-hata.json", h)


def guncel_mi(kitap, dosya, iz, surum, r):
    kayitli = surum.get(dosya.name)
    if kayitli:
        eski = kayitli != iz
    else:  # kayıt yoksa saate bakılır; depodan yeni indirilmiş dosyalar aynı ana düşer, bir dakika tanınır
        eski = Path(kitap).stat().st_mtime - dosya.stat().st_mtime > 60
    if eski:
        r.kotu("ESKİ: kitap.md bu dosya üretildikten sonra değişmiş; yeniden üretin")
    return not eski


# ---------------- ortak ----------------
def _harfler(s):
    return re.sub(r"[^\w]|_|\d", "", s.replace("İ", "i").replace("I", "ı").lower())


def beklenen_basliklar(k):
    out = []
    for b in k.bloklar:
        if b["tur"] == "baslik" and b["seviye"] <= 2:
            s = b["metin"]
        elif b["tur"] == "izah_bas":
            s = b["baslik"]
        elif b["tur"] == "paralel" and b.get("parca", 1) == 1:
            s = b.get("baslik") or ""
        else:
            continue
        s = duz(s, k)
        if re.search(r"[A-Za-zÇĞİÖŞÜçğıöşü]{3}", s):
            out.append((b.get("satir"), s))
    return out


def metin_sina(metin, k, r, basliklar=True, boru=True):
    """Baskıya geçmiş işaret, alan hatası ve düşmüş başlık."""
    kalinti = sorted({" ".join(m.group().split())[:40] for m in ISARET.finditer(metin)})
    if boru and BORU.search(metin):
        kalinti.append("tablo satırı: " + BORU.search(metin).group().strip()[:40])
    if kalinti:
        r.kotu("işaret baskıya geçmiş: " + ", ".join(kalinti[:8]))
    yetim = [" ".join(metin[max(0, m.start() - 25):m.end()].split()) for m in YETIM.finditer(metin)]
    if yetim:
        r.kotu("boş kalan yerin noktalaması basılmış: " + " | ".join(yetim[:5]))
    if ALAN_HATASI.search(metin):
        r.kotu("alan hatası metinde görünüyor (içindekiler ya da başvuru güncellenmemiş)")
    if basliklar:
        govde = _harfler(metin)
        dusen = [(n, s) for n, s in beklenen_basliklar(k) if _harfler(s) not in govde]
        for n, s in dusen[:6]:
            r.kotu(f"başlık çıktıda yok (kitap.md satır {n}): {s[:70]}")
        if len(dusen) > 6:
            r.kotu(f"… {len(dusen) - 6} başlık daha yok")
        return not (kalinti or yetim or dusen)
    return not (kalinti or yetim)


def araliklar(sayilar):
    out, s = [], sorted(set(sayilar))
    for x in s:
        if out and x == out[-1][1] + 1:
            out[-1][1] = x
        else:
            out.append([x, x])
    return ", ".join(str(a) if a == b else f"{a}–{b}" for a, b in out)


def pdf_metni(yol):
    p = subprocess.run(["pdftotext", "-layout", str(yol), "-"], capture_output=True)
    return p.stdout.decode("utf-8", "replace").split("\f")


# ---------------- sayfalar ----------------
def sayfalari_olc(yol, okur, d):
    """Her sayfa için (yazının kenarlara uzaklığı mm: sol, üst, sağ, alt | None: boş, metin alanının parmak izi)."""
    from PIL import Image
    mm = 25.4 / COZ
    out = []
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["pdftoppm", "-r", str(COZ), "-gray", str(yol), td + "/p"], capture_output=True, check=True)
        for i, f in enumerate(sorted(Path(td).iterdir()), 1):
            pg = okur.pages[i - 1]
            mb, tb = pg.mediabox, pg.trimbox
            o = COZ / 72
            x, y = (float(tb.left) - float(mb.left)) * o, (float(mb.top) - float(tb.top)) * o
            with Image.open(f) as im:
                im = im.crop((round(x), round(y), round(x + float(tb.width) * o), round(y + float(tb.height) * o)))
                bb = im.point(lambda v: 255 if v < KOYU else 0).getbbox()
                sol, sag = (d.ic, d.dis) if i % 2 else (d.dis, d.ic)
                alan = im.crop((int(sol / mm), int(d.ust / mm), int(im.width - sag / mm), int(im.height - d.alt / mm)))
                iz = hashlib.md5(alan.tobytes()).hexdigest()
                out.append((None if not bb else (bb[0] * mm, bb[1] * mm, (im.width - bb[2]) * mm, (im.height - bb[3]) * mm), iz))
    return out


def _tablo_bolunen(k, sayfalar):
    """Tablo başlığı art arda iki sayfada tekrarlanıyorsa tablo bölünmüştür."""
    ayir = [re.sub(r"\W+", " ", s.replace("İ", "i").replace("I", "ı").lower()) for s in sayfalar]
    out = []
    for b in k.bloklar:
        if b["tur"] != "tablo":
            continue
        hucre = [re.sub(r"\W+", " ", duz(h, k).replace("İ", "i").replace("I", "ı").lower()).strip() for h in b["baslik"]]
        hucre = [h for h in hucre if h]
        if len(hucre) < 2:
            continue
        kalip = re.compile(r"\b" + " ".join(re.escape(h) for h in hucre) + r"\b")
        p = [i for i, s in enumerate(ayir, 1) if kalip.search(s)]
        out += [(a, len(b["satirlar"]), b["satir"]) for a, c in zip(p, p[1:]) if c == a + 1]
    return out


def resim_diz(yol, sayfalar, n, hedef_on_ek, coz=70, tabaka=4):
    """Sayfaları açık kitap gibi (sol çift, sağ tek) yan yana dizer; her resimde `tabaka` açılım. Resim yollarını döndürür."""
    from PIL import Image, ImageDraw, ImageFont
    acilim = sorted({p // 2 for p in sayfalar})
    out = []
    try:
        yazi = ImageFont.load_default(16)
    except TypeError:
        yazi = ImageFont.load_default()
    with tempfile.TemporaryDirectory() as td:
        def al(p):
            if not 1 <= p <= n:
                return None
            h = Path(td) / f"s{p}"
            if not Path(f"{h}.png").exists():
                subprocess.run(["pdftoppm", "-r", str(coz), "-f", str(p), "-l", str(p), "-png", "-singlefile", str(yol), str(h)],
                               capture_output=True)
            return Image.open(f"{h}.png").convert("RGB") if Path(f"{h}.png").exists() else None
        for t in range(0, len(acilim), tabaka):
            grup = [(2 * a, al(2 * a), 2 * a + 1, al(2 * a + 1)) for a in acilim[t:t + tabaka]]
            w = max(im.width for g in grup for im in (g[1], g[3]) if im)
            h = max(im.height for g in grup for im in (g[1], g[3]) if im)
            sut = min(2, len(grup))
            tuval = Image.new("RGB", (sut * (2 * w + 26) + 10, -(-len(grup) // sut) * (h + 34) + 6), (170, 170, 170))
            ciz = ImageDraw.Draw(tuval)
            for j, (p1, im1, p2, im2) in enumerate(grup):
                x, y = 10 + (j % sut) * (2 * w + 26), 24 + (j // sut) * (h + 34)
                for p, im, dx in ((p1, im1, 0), (p2, im2, w + 2)):
                    if im:
                        tuval.paste(im, (x + dx, y))
                        ciz.text((x + dx + 4, y - 20), f"PDF s. {p}" + ("  <- bak" if p in sayfalar else ""), fill=(0, 0, 0), font=yazi)
            f = Path(f"{hedef_on_ek}-{t // tabaka + 1}.png")
            f.parent.mkdir(parents=True, exist_ok=True)
            tuval.save(f)
            out.append(f)
    return out


# ---------------- biçimler ----------------
def pdf_ac(yol, r):
    from pypdf import PdfReader
    try:
        okur = PdfReader(str(yol))
        n = len(okur.pages)
        if not n:
            raise ValueError("sayfa yok")
        return okur, n
    except Exception as e:  # bozuk dosya pypdf'te her tür hatayı verebilir
        r.kotu(f"açılmıyor: {type(e).__name__}: {e}")
        return None, 0


def yazi_tipi_sina(yol, r):
    p = subprocess.run(["pdffonts", str(yol)], capture_output=True, text=True)
    gomulmemis = [s.split()[0] for s in p.stdout.splitlines()[2:] if len(s.split()) > 4 and s.split()[-5] == "no"]
    if gomulmemis:
        r.kotu("gömülmemiş yazı tipi: " + ", ".join(gomulmemis))
    return not gomulmemis


def pdf_sina(yol, k, r, klasor, bakilan, secili=None, hepsi=False):
    okur, n = pdf_ac(yol, r)
    if not okur:
        return 0
    d = Duzen(k.meta)
    olcu = {(round(float(p.trimbox.width) * 25.4 / 72, 1), round(float(p.trimbox.height) * 25.4 / 72, 1)) for p in okur.pages}
    if any(abs(g - d.gen) > 0.3 or abs(y - d.yuk) > 0.3 for g, y in olcu):
        r.kotu(f"sayfa ölçüsü künyedeki boya uymuyor: {', '.join(f'{g}×{y}' for g, y in sorted(olcu))} mm; beklenen {d.gen}×{d.yuk} mm")
    else:
        r.iyi(f"açıldı: {n} sayfa, {d.gen:g}×{d.yuk:g} mm")
    if yazi_tipi_sina(yol, r):
        r.iyi("yazı tiplerinin hepsi gömülü")

    adlar = okur.named_destinations
    bag, kirik = 0, 0
    for p in okur.pages:
        for a in p.get("/Annots") or []:
            a = a.get_object()
            hedef = a.get("/Dest") or (a.get("/A") or {}).get("/D")
            if hedef is None:
                continue
            bag += 1
            kirik += isinstance(hedef, str) and hedef not in adlar
    if kirik:
        r.kotu(f"{kirik} iç bağlantının hedefi yok (içindekiler ya da gönderme)")
    elif bag:
        r.iyi(f"{bag} iç bağlantının hedefi var")

    sayfalar = pdf_metni(yol)[:n]
    if not "".join(sayfalar).strip():
        r.kotu("metin çıkarılamıyor: sayfalar resim olabilir ya da yazı tipi bozuk")
    elif metin_sina("\n".join(sayfalar), k, r):
        r.iyi(f"{len(beklenen_basliklar(k))} başlığın hepsi yerinde, baskıya geçmiş işaret yok")

    olculer = sayfalari_olc(yol, okur, d)
    dolu = [i for i, (o, _) in enumerate(olculer, 1) if o]
    son = max(dolu, default=0)
    bos = [i for i in range(1, son) if i not in set(dolu)]
    tasan = []
    for i, (o, _) in enumerate(olculer, 1):
        if not o or max(o) < 1:  # boş sayfa ya da kenardan kenara resim/zemin
            continue
        sol, sag = (d.ic, d.dis) if i % 2 else (d.dis, d.ic)
        if o[0] < sol - PAY_MM or o[2] < sag - PAY_MM or min(o[1], o[3]) < 4:
            tasan.append(i)
    if tasan:
        r.kotu(f"yazı kenar boşluğuna taşıyor: PDF s. {araliklar(tasan)}")
    else:
        r.iyi("hiçbir sayfada yazı kenara taşmıyor")
    sagbos = [i for i in bos if i % 2]
    if sagbos:
        r.bak(f"sağ sayfa boş kalmış: PDF s. {araliklar(sagbos)}")
    if [i for i in bos if not i % 2]:
        r.satirlar.append(f"    boş sol sayfalar (sonraki bölüm sağ sayfadan başlasın diye): {araliklar(i for i in bos if not i % 2)}")
    kisa = az_satirli([o for o, _ in olculer[:son]], sayfalar, d.ust)
    if kisa:
        r.bak(f"birkaç satırda kalan sayfa: PDF s. {araliklar(kisa)} (önceki sayfadan taşmış; kısaltın ya da doldurun)")
    kutular = subprocess.run(["pdftotext", "-bbox", str(yol), "-"], capture_output=True).stdout
    seyrek = seyrek_satirlar(kutular.decode("utf-8", "replace"))
    if seyrek:
        r.bak("kelime arası fazla açılan satır: " + "; ".join(f"PDF s. {p} “{s} …”" for p, s in seyrek[:6])
              + (f" ve {len(seyrek) - 6} satır daha" if len(seyrek) > 6 else "")
              + " (cümleyi birkaç harf uzatın ya da kısaltın)")
    bolunen = _tablo_bolunen(k, sayfalar)
    for p, satir, yer in bolunen:
        r.bak(f"tablo bölünmüş: PDF s. {p}–{p + 1} ({satir} satırlık, kitap.md satır {yer})")

    # gözle bakılacak sayfalar: son bakıştan beri değişenler (sayfa kayması değişiklik sayılmaz)
    izler = [iz for _, iz in olculer]
    eski = set(bakilan.get(yol.name) or [])
    if secili:
        bakilacak, neden = [p for p in secili if 1 <= p <= n], "istenen sayfalar"
    elif hepsi:
        bakilacak, neden = dolu, "bütün sayfalar"
    elif eski:
        bakilacak, neden = [i for i in dolu if izler[i - 1] not in eski], "son bakıştan beri değişenler"
    else:
        ornek = {1, 2, 3, 4, 5, n - 1, n} | {round(1 + j * (n - 1) / 20) for j in range(21)}
        bakilacak, neden = sorted(p for p in ornek if p in set(dolu)), "ilk bakış: baş, son ve aradan örnekler"
    bakilacak = sorted(set(bakilacak) | (set() if secili else set(tasan) | set(sagbos) | set(kisa)
                                             | {p for p, _, _ in bolunen} | {p for p, _ in seyrek}))
    if not bakilacak:
        r.iyi("son bakıştan beri değişen sayfa yok")
    else:
        ust = 10 ** 6 if hepsi else 48
        r.bak(f"gözle bakılacak: PDF s. {araliklar(bakilacak)} ({neden})"
              + (f"; ilk {ust} tanesi resme dizildi, gerisi için --sayfa" if len(bakilacak) > ust else ""))
        on_ek = klasor / ("dene-yakin" if secili else "dene")
        for f in klasor.glob(on_ek.name + "-[0-9]*.png"):
            f.unlink()
        r.resimler += resim_diz(yol, bakilacak[:ust], n, on_ek, *((100, 1) if secili else (70, 4)))
    if not secili:
        bakilan[yol.name] = izler
    return n


def az_satirli(olculer, sayfalar, ust):
    """Önceki dolu sayfadan taşıp birkaç satırda kalan sayfalar. Üst başlık ve sayfa numarası da satır sayılır; üst başlığı
    olmayan sayfa (bölüm başı) taşma değildir. İki dilli açılımda bir yüzün kısa kalması olağandır: sayfanın kendisi ya da
    karşısı Arapçaysa sayılmaz."""
    out, n = [], min(len(olculer), len(sayfalar))
    for i in range(2, n + 1):
        o, onceki = olculer[i - 1], olculer[i - 2]
        if (o and onceki and 0 < _satir_say(sayfalar[i - 1]) - 2 <= AZ_SATIR and o[1] < ust
                and _satir_say(sayfalar[i - 2]) >= 20
                and not any(_arapca_mi(sayfalar[j - 1]) for j in (i, i ^ 1) if j <= len(sayfalar))):
            out.append(i)
    return out


def seyrek_satirlar(bbox):
    """İki yana yaslanırken kelime arası fazla açılan satırlar: [(sayfa, satırın başı)]. bbox: `pdftotext -bbox` çıktısı.
    Satır sonunda ayrılmayan bir parça ("no. 5712", "[Tevbe 9/122]") topluca alta geçince üstteki satır açılır.
    Aralık çok açılınca pdftotext satırı parçaladığı için kelimeler satıra yüksekliklerinden toplanır. Tablo satırında ve yan
    yana sütunlarda aralıklar birbirine eşit olmaz; onlar sayılmaz."""
    out = []
    for no, sayfa in enumerate(bbox.split("<page ")[1:], 1):
        satirlar = []
        for ust, alt, sol, sag, soz in sorted((float(b), float(d), float(a), float(c), html.unescape(t)) for a, b, c, d, t in re.findall(
                r'<word xMin="([-\d.]+)" yMin="([-\d.]+)" xMax="([-\d.]+)" yMax="([-\d.]+)">([^<]*)</word>', sayfa)):
            if not satirlar or ust - satirlar[-1][0][2] > 2:
                satirlar.append([])
            satirlar[-1].append((sol, sag, ust, alt, soz))
        for k in satirlar:
            k.sort()
            metin = " ".join(x[4] for x in k)
            ara = sorted(b[0] - a[1] for a, b in zip(k, k[1:]) if b[0] > a[1])  # dipnot rakamı kelimeye değer, sayılmaz
            if len(ara) < 3 or re.search(r"[\u0600-\u06ff\ufb50-\ufeff]", metin):
                continue
            orta = ara[len(ara) // 2]
            if orta > SEYREK * (k[0][3] - k[0][2]) and sum(abs(x - orta) < 0.15 * orta for x in ara) >= 0.7 * len(ara):
                out.append((no, metin[:45].rstrip()))
    return out


def _satir_say(metin):
    return sum(1 for s in metin.split("\n") if s.strip())


def _arapca_mi(metin):
    return len(re.findall(r"[\u0600-\u06ff\ufb50-\ufeff]", metin)) > len(re.findall(r"[a-zçğıöşü]", metin))


def _kapakta_tasan(yol, sayfa, en, boy, pay, bosluk=4.0):
    """Kapak sayfasında kesim kenarına `bosluk` mm'den yakın duran ya da dışarıda kalan kelimeler."""
    p = subprocess.run(["pdftotext", "-bbox", "-f", str(sayfa), "-l", str(sayfa), str(yol), "-"], capture_output=True)
    sinir = (pay + bosluk) * 72 / 25.4
    out = []
    for a, b, c, d, soz in re.findall(r'<word xMin="([-\d.]+)" yMin="([-\d.]+)" xMax="([-\d.]+)" yMax="([-\d.]+)">([^<]*)</word>',
                                      p.stdout.decode("utf-8", "replace")):
        if min(float(a), float(b)) < sinir or float(c) > en - sinir or float(d) > boy - sinir:
            out.append(html.unescape(soz))
    return out


def kapak_sina(yol, k, r, n):
    from . import kapak
    okur, _ = pdf_ac(yol, r)
    if not okur:
        return
    o = kapak.olculer(k, n)
    g, y = o["sayfa_w"] + 2 * o["pay"], o["sayfa_h"] + 2 * o["pay"]
    mb = okur.pages[0].mediabox
    gg, yy = float(mb.width) * 25.4 / 72, float(mb.height) * 25.4 / 72
    if abs(g - gg) > 0.3 or abs(y - yy) > 0.3:
        r.kotu(f"kapak bu kitaba göre değil: açık ölçü {gg:.1f}×{yy:.1f} mm, {n} sayfa için {g:.1f}×{y:.1f} mm olmalı "
               f"(sırt {o['sirt']:.1f} mm); `kapak` komutuyla yenileyin")
    else:
        r.iyi(f"açıldı; ölçüsü {n} sayfalık kitaba uyuyor (sırt {o['sirt']:.1f} mm)")
    j = o.get("somiz")
    if j:
        s2 = okur.pages[1].mediabox if len(okur.pages) > 1 else None
        olcu = (float(s2.width) * 25.4 / 72, float(s2.height) * 25.4 / 72) if s2 else (0, 0)
        if abs(olcu[0] - j["w"] - 6) > 0.3 or abs(olcu[1] - j["h"] - 6) > 0.3:  # 6: iki yanda 3 mm kesim payı
            r.kotu("künyede şömiz var, kapak dosyasında yok ya da ölçüsü eski; `kapak` komutuyla yenileyin")
        else:
            r.iyi(f"şömiz 2. sayfada, ölçüsü kapağa uyuyor ({j['w']:.1f}×{j['h']:.1f} mm)")
    for i, s in enumerate(okur.pages, 1):
        pay = 3.0 if j and i == 2 else o["pay"]
        tasan = _kapakta_tasan(yol, i, float(s.mediabox.width), float(s.mediabox.height), pay)
        if tasan:
            r.kotu(f"{'şömizde' if j and i == 2 else 'kapakta'} yazı kesim kenarına dayanıyor ya da dışarı taşıyor: "
                   + " ".join(tasan[:8]) + "; yazıyı kısaltın")
    yazi_tipi_sina(yol, r)
    metin = "\n".join(pdf_metni(yol))
    metin_sina(metin, k, r, basliklar=False)
    if _harfler(duz(str(k.meta.get("baslik") or ""), k)) not in _harfler(metin):
        r.kotu("kitabın adı kapakta okunmuyor")
    if "ISBN barkodu" in metin:  # yer tutucu kutu; matbaaya böyle giderse kapağa basılır
        r.bak("arka kapakta boş 'ISBN barkodu' kutusu basılı: künyeye ISBN'i ya da `barkod_yeri: hayır` yazın")


def kitapcik_sina(yol, k, r):
    okur, n = pdf_ac(yol, r)
    if okur:
        r.iyi(f"açıldı: {n // 2} yaprak") if n % 2 == 0 else r.kotu(f"sayfa sayısı tek ({n}): çift taraflı basılamaz")
        metin_sina("\n".join(pdf_metni(yol)), k, r)


def word_sina(yol, k, r, klasor):
    try:
        import docx
        belge = docx.Document(str(yol))
        metin = "\n".join("".join(t.text or "" for t in p.iter("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t"))
                          for p in belge.element.body.iter("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p"))
    except Exception as e:
        r.kotu(f"açılmıyor: {type(e).__name__}: {e}")
        return
    if metin_sina(metin, k, r):
        r.iyi("dosya sağlam, başlıkların hepsi yerinde")
    if not shutil.which("soffice"):
        r.bak("LibreOffice yok: sayfaları görülemedi, elle açıp bakın")
        return
    with tempfile.TemporaryDirectory() as td:
        try:
            subprocess.run(["soffice", f"-env:UserInstallation=file://{td}/profil", "--headless", "--convert-to", "pdf",
                            "--outdir", td, str(yol)], capture_output=True, timeout=240)
        except subprocess.TimeoutExpired:
            pass
        pdf = Path(td) / (yol.stem + ".pdf")
        if not pdf.exists():
            r.kotu("Word dosyası LibreOffice'te açılamadı")
            return
        okur, n = pdf_ac(pdf, r)
        if ALAN_HATASI.search("\n".join(pdf_metni(pdf))):
            r.kotu("alan hatası sayfada görünüyor (içindekiler ya da başvuru)")
        r.iyi(f"LibreOffice'te açıldı: {n} sayfa")
        r.resimler += resim_diz(pdf, sorted({1, 2, 3, n // 2, n // 2 + 1, n}), n, klasor / "dene-word")


def epub_sina(yol, k, r):
    import xml.etree.ElementTree as ET
    try:
        z = zipfile.ZipFile(yol)
        bozuk = z.testzip()
        if bozuk:
            raise ValueError(f"bozuk parça: {bozuk}")
        ilk = z.infolist()[0]
        if ilk.filename != "mimetype" or ilk.compress_type != zipfile.ZIP_STORED:
            r.kotu("ilk parça sıkıştırılmamış 'mimetype' değil: bazı okuyucular açmaz")
        kok = ET.fromstring(z.read("META-INF/container.xml"))
        opf = next(e.get("full-path") for e in kok.iter() if e.tag.endswith("rootfile"))
        paket = ET.fromstring(z.read(opf))
    except Exception as e:
        r.kotu(f"açılmıyor: {type(e).__name__}: {e}")
        return
    adlar, taban = set(z.namelist()), PurePosixPath(opf).parent

    def coz(taban_, yol_):
        parca = []
        for x in (taban_ / yol_).parts:
            parca = parca[:-1] if x == ".." else parca + [x]
        return "/".join(parca)
    oge = {e.get("id"): coz(taban, e.get("href")) for e in paket.iter() if e.tag.endswith("}item")}
    sira = [oge.get(e.get("idref")) for e in paket.iter() if e.tag.endswith("}itemref")]
    kayip = sorted(x for x in oge.values() if x not in adlar)
    if kayip or None in sira:
        r.kotu("listede olup dosyada olmayan parça: " + ", ".join(kayip[:5] or ["okuma sırasında"]))
    belgeler, metin = {}, []
    for ad in oge.values():
        if ad.endswith((".xhtml", ".html")) and ad in adlar:
            try:
                belgeler[ad] = ET.fromstring(z.read(ad))
            except ET.ParseError as e:
                r.kotu(f"{ad}: bozuk biçim ({e})")
    kimlik = {ad: {e.get("id") for e in b.iter() if e.get("id")} for ad, b in belgeler.items()}
    kirik, bag = set(), 0
    for ad, b in belgeler.items():
        if ad in sira:
            metin.append("".join(b.itertext()))
        for e in b.iter():
            for h in (e.get("href"), e.get("src")):
                if not h or re.match(r"[a-z]+:", h):
                    continue
                bag += 1
                dosya, _, nokta = h.partition("#")
                hedef = coz(PurePosixPath(ad).parent, dosya) if dosya else ad
                if hedef not in adlar or (nokta and hedef in kimlik and nokta not in kimlik[hedef]):
                    kirik.add(h)
    if kirik:
        r.kotu(f"{len(kirik)} kırık bağlantı: " + ", ".join(sorted(kirik)[:5]))
    if metin_sina("\n".join(metin), k, r) and not kirik and not kayip:
        r.iyi(f"açıldı: {len(sira)} bölüm, {bag} bağlantının hepsi yerinde, başlıklar tam")


def txt_sina(yol, k, r):
    try:
        metin = yol.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError as e:
        r.kotu(f"UTF-8 değil: {e}")
        return
    if metin_sina(metin, k, r, boru=False):
        r.iyi(f"açıldı: {metin.count(chr(10)) + 1} satır, başlıklar tam")


def ses_sina(yol, r):
    if not shutil.which("ffprobe"):
        r.bak("ffprobe yok: ses dosyası denenemedi, açıp dinleyin")
        return
    p = subprocess.run(["ffprobe", "-v", "error", "-show_chapters", "-show_format", "-of", "json", str(yol)], capture_output=True, text=True)
    try:
        b = json.loads(p.stdout)
        sn = float(b["format"]["duration"])
    except (ValueError, KeyError):
        r.kotu("ses dosyası açılmıyor: " + p.stderr.strip()[:120])
        return
    r.iyi(f"açıldı: {int(sn // 60)} dk {int(sn % 60)} sn, {len(b.get('chapters') or [])} bölüm işareti")


WEB_JS = r"""
const {chromium}=require('playwright');(async()=>{const t=await chromium.launch();const s=await t.newPage({viewport:{width:390,height:844}});
const h=[];s.on('pageerror',e=>h.push('betik hatası: '+e.message));s.on('requestfailed',q=>h.push('açılmayan dosya: '+q.url().split('/').pop()));
await s.goto(process.argv[2]);await s.waitForTimeout(500);
const gen=await s.evaluate(()=>document.documentElement.scrollWidth-innerWidth);if(gen>1)h.push('telefonda sayfa '+gen+' piksel yana kayıyor');
const kelime=process.argv[4];if(kelime&&await s.$('#ara')){await s.fill('#ara',kelime);await s.waitForTimeout(700);
if(!(await s.$eval('#sonuclar',e=>e.innerText.trim().length)))h.push('arama sonuç vermiyor: '+kelime);await s.fill('#ara','');}
const d=await s.$('a.dnref');if(d){await d.scrollIntoViewIfNeeded();await d.click();await s.waitForTimeout(300);
if(await s.$eval('#dn-kutu',e=>e.hidden))h.push('dipnota dokununca açılmıyor');}
await s.screenshot({path:process.argv[3]});await t.close();console.log(JSON.stringify(h));})().catch(e=>{console.log(JSON.stringify(['tarayıcı: '+e.message.split('\n')[0]]))});
"""


def web_sina(yol, k, r, klasor):
    t = yol.read_text(encoding="utf-8")
    kimlik = set(re.findall(r'\sid="([^"]+)"', t))
    kirik = sorted({h for h in re.findall(r'href="#([^"]+)"', t) if h not in kimlik})
    ses = sorted({s for g in re.findall(r'"((?:ses/[^" ]+\.mp3 ?)+)"', t) for s in g.split() if not (yol.parent / s).exists()})
    if 'id="hepsini-dinle"' not in t:  # seslendirilmemiş kitapta anlatım dosyası aranmaz
        ses = [s for s in ses if s != "ses/anlatim.mp3"]
    if kirik:
        r.kotu(f"{len(kirik)} kırık bağlantı: " + ", ".join(kirik[:5]))
    if ses:
        r.kotu(f"{len(ses)} ses dosyası eksik: " + ", ".join(ses[:5]))
    if not kirik and not ses:
        r.iyi("bağlantılar ve ses dosyaları yerinde")
    if not shutil.which("node"):
        r.bak("tarayıcıda açılamadı (node yok): elle açıp arama, dipnot ve ▶ düğmelerini deneyin")
        return
    kelime = next((w for _, s in beklenen_basliklar(k) for w in re.findall(r"\w{5,}", s)), "")
    klasor.mkdir(parents=True, exist_ok=True)
    resim = klasor / "dene-web.png"
    with tempfile.TemporaryDirectory() as td:
        betik = Path(td) / "ac.js"
        betik.write_text(WEB_JS, encoding="utf-8")
        try:
            p = subprocess.run(["node", str(betik), yol.resolve().as_uri(), str(resim), kelime], capture_output=True, text=True, timeout=90)
            bulgu = json.loads(p.stdout.strip().splitlines()[-1])
        except (subprocess.TimeoutExpired, ValueError, IndexError):
            r.bak("tarayıcıda açılamadı (Playwright yok olabilir): elle açıp arama, dipnot ve ▶ düğmelerini deneyin")
            return
    for b in bulgu:
        r.kotu(b)
    if not bulgu:
        r.iyi("telefon ekranında açıldı; arama ve dipnot denendi")
    if resim.exists():
        r.resimler.append(resim)


# ---------------- hepsi ----------------
def dene(k, kitap, ad, secili=None, hepsi=False):
    kitap = Path(kitap)
    cikti, klasor = kitap.parent / "cikti", kitap.parent / "onizleme"
    r = Rapor()
    iz, surum, bakilan = kaynak_izi(kitap), _kayit(cikti, "surum.json"), _kayit(cikti, "bakilan.json")
    kesin = _kayit(cikti, "kesin-hata.json")
    n = 0
    sinamalar = [
        ("PDF", f"{ad}.pdf", lambda f: pdf_sina(f, k, r, klasor, bakilan, secili, hepsi)),
        ("Kapak", f"{ad}_kapak.pdf", lambda f: kapak_sina(f, k, r, n)),
        ("Kitapçık", f"{ad}_kitapcik.pdf", lambda f: kitapcik_sina(f, k, r)),
        ("Word", f"{ad}.docx", lambda f: word_sina(f, k, r, klasor)),
        ("EPUB", f"{ad}.epub", lambda f: epub_sina(f, k, r)),
        ("TXT", f"{ad}.txt", lambda f: txt_sina(f, k, r)),
        ("Sesli kitap", f"{ad}.m4b", lambda f: ses_sina(f, r)),
        ("Web", "web/index.html", lambda f: web_sina(f, k, r, klasor)),
    ]
    var = 0
    for tur, dosya, sina in sinamalar:
        f = cikti / dosya
        if not f.exists() or (secili and tur != "PDF"):
            continue
        var += 1
        r.baslik(f"{tur}: {dosya}")
        if guncel_mi(kitap, f, iz, surum, r):
            for h in kesin.get(f.name, []):
                r.kotu(h)
        sonuc = sina(f)
        if tur == "PDF":
            n = sonuc
    if not var:
        r.kotu("cikti/ içinde bu kitabın dosyası yok; önce `yap` ile üretin")
    baska = sorted(f.name for f in cikti.glob("*") if f.suffix in (".pdf", ".docx", ".epub", ".txt", ".m4b")
                   and f.name not in {d for _, d, _ in sinamalar}) if cikti.exists() else []
    if baska and not secili:
        r.baslik("cikti/ içinde bu kitaba ait olmayan dosya: " + ", ".join(baska) + " (kitabın adı değiştiyse eskisi kalmıştır; göndermeyin)")
    if var:
        _kayit(cikti, "bakilan.json", bakilan)
    return r
