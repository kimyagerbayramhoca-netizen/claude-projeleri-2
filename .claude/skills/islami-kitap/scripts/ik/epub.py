# -*- coding: utf-8 -*-
"""EPUB 3 e-kitap: telefon, tablet, Kindle (Send to Kindle), Google Play Kitaplar, Apple Books.

PDF'in HTML üreticisini (pdf.HtmlYazar) kullanır; sayfa düzeni yerine akan metin üretir:
- her bölüm ayrı XHTML dosyası; içindekiler (nav.xhtml + toc.ncx) tıklanabilir
- dipnotlar açılır not (epub:type="footnote"), bölüm sonunda da görünür
- âyetler KFGQPC Hafs, Arapça Amiri ile; yazı tipleri kitabın içine gömülür (metin yazı tipi kullanılan harflere göre küçültülür)
- kapak resmi: dış kapağın ön yüzü (künyedeki kapak rengi, deseni ve resmiyle) JPEG olarak çizilir
- Lügatçe ve dizin (dizinde sayfa numarası yerine metindeki yere bağlantı)
"""
import datetime
import html
import re
import shutil
import subprocess
import tempfile
import uuid
import zipfile
from pathlib import Path

from . import kaynak as kaynakmod
from .duzen import Duzen
from .pdf import HtmlYazar
from .satir import tipografi
from .yazitipi import FONTS, YaziTipleri

SKILL = Path(__file__).resolve().parents[2]
E = html.escape
XHTML_BAS = ('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n'
             '<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="tr" xml:lang="tr">\n'
             '<head><meta charset="utf-8"/><title>{baslik}</title><link rel="stylesheet" type="text/css" href="../css/kitap.css"/></head>\n'
             '<body{govde_sinif}>\n')
XHTML_SON = "\n</body>\n</html>\n"


def _xhtml(s: str) -> str:
    """HTML parçasını XHTML'e uydurur (boş öğeler kapatılır)."""
    s = re.sub(r"<(br|img|hr|col|meta|link)(\s[^<>]*?)?\s*(?<!/)>", lambda m: f"<{m.group(1)}{m.group(2) or ''}/>", s)
    return s.replace("&nbsp;", "&#160;")


DN_YERI = re.compile(r"<!--dn(\d+)-->")  # dipnotun gövdedeki yeri; numarası dosya bitince okuma sırasına göre verilir
DN_YAN_YANA = re.compile(r"(<!--dn\d+-->)(?=<!--dn\d+-->)")


class EpubYazar(HtmlYazar):
    SON_BAGLI = False
    EPUB_TURU = ' epub:type="{}"'  # web çıktısında boş

    def __init__(self, k, yt, d):
        super().__init__(k, yt, d)
        self.dn_no = 0
        self.bekleyen = []        # dosyanın dipnotları: [(tür, HTML), …]
        self.resimler = {}        # kaynak yol → OEBPS içindeki ad
        self.dz_dosya = {}        # dizin işareti → dosya adı

    def dipnot(self, fid):
        paralar = self.k.dipnotlar.get(fid)
        if not paralar or fid in self.kullanilan_dn:
            return ""
        self.kullanilan_dn.add(fid)
        self.bekleyen.append([(tur, self.ic(metin)) for tur, metin in paralar])
        return f"<!--dn{len(self.bekleyen) - 1}-->"

    def dn_kimlik(self, n):
        return str(n)

    def blok(self, b):
        if b["tur"] == "resim":
            yol = Path(b["yol"])
            if not yol.exists():
                return ""
            ad = self.resimler.setdefault(str(yol), f"r{len(self.resimler) + 1}{yol.suffix.lower()}")
            ac = f'<figcaption>{self.ic(b["aciklama"])}</figcaption>' if b["aciklama"] else ""
            return f'<figure class="resim"><img src="../images/{ad}" style="width:{b["genislik"]}%" alt="{E(b["aciklama"])}"/>{ac}</figure>'
        if b["tur"] in ("sayfa", "bos"):
            return ""
        return super().blok(b)

    def karekod(self, adres, aciklama="", ortali=False):
        yazi = self.ic(aciklama) if aciklama and aciklama != "Tilâvet" else "Tilâveti dinle"
        return f'<p class="baglanti"><a href="{E(adres)}">{yazi} ↗</a></p>'

    def dosya_bitir(self, dosya, govde):
        """Dipnotlara gövdedeki sıraya göre numara verir, notları gövdenin sonuna ekler ve sonucu döndürür; dizin
        işaretlerini bu dosyaya bağlar; dipnot sayacını yeniler."""
        for aidler in self.dizin.values():
            for aid in aidler:
                self.dz_dosya.setdefault(aid, dosya)
        sirali, epub_turu = [], self.EPUB_TURU.format

        def isaret(m):
            sirali.append(self.bekleyen[int(m[1])])
            n = self.dn_no + len(sirali)
            kid = self.dn_kimlik(n)
            return f'<a{epub_turu("noteref")} href="#dn{kid}" id="dnr{kid}" class="dnref">{n}</a>'

        # yan yana iki işaret "56" gibi tek sayı görünmesin: "5,6"
        govde = DN_YERI.sub(isaret, DN_YAN_YANA.sub(r'\1<span class="dn-ara">,</span>', govde))
        notlar = []
        for n, paralar in enumerate(sirali, self.dn_no + 1):
            kid = self.dn_kimlik(n)
            ic = []
            for j, (tur, metin) in enumerate(paralar):
                no = f'<a class="dn-geri" href="#dnr{kid}">{n}.</a> ' if j == 0 else ""
                sinif = ' class="dn-ar" lang="ar" dir="rtl"' if tur == "ar" else ""
                ic.append(f"<p{sinif}>{no}{metin}</p>")
            notlar.append(f'<aside{epub_turu("footnote")} id="dn{kid}" class="dipnot">{DN_YERI.sub(isaret, "".join(ic))}</aside>')
        if notlar:
            govde += f'<section class="notlar"{epub_turu("footnotes")}><hr/>{"".join(notlar)}</section>'
        self.bekleyen = []
        self.dn_no = self.dn_no + len(sirali) if str(self.k.meta.get("dipnot_numara")) == "surekli" else 0
        return govde


def _kapak_resmi(k, yt, hedef: Path):
    """Ön kapağı JPEG olarak çizer (1600 px genişlik). Başaramazsa None."""
    if not shutil.which("pdftoppm"):
        return None
    try:
        import weasyprint

        from .kapak import KapakYazar, olculer
        o = olculer(k, 160)
        y = KapakYazar(k, o, yt)
        d = Duzen(k.meta)
        w, h = d.gen, d.yuk
        css = y.css(w, h, 0, "").replace("bleed: 0.00mm;", "")
        govde = f'<div class="yaprak"><div class="zemin"></div><div class="satir">{y.on_yuz(w, h)}</div></div>'
        sayfa = (f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><style>{css}</style></head>'
                 f"<body>{govde}</body></html>")
        with tempfile.TemporaryDirectory() as td:
            pdf = Path(td) / "kapak.pdf"
            weasyprint.HTML(string=sayfa, base_url=str(k.klasor)).write_pdf(str(pdf))
            subprocess.run(["pdftoppm", "-jpeg", "-jpegopt", "quality=88", "-scale-to-x", "1600", "-scale-to-y", "-1",
                            "-singlefile", str(pdf), str(hedef.with_suffix(""))], check=True, capture_output=True)
        return hedef if hedef.exists() else None
    except Exception:  # noqa: BLE001
        return None


def _kucult(kaynak: Path, hedef: Path, metin: str):
    """Latin metin yazı tipini kitapta geçen harflere göre küçültür; olmazsa olduğu gibi kopyalar."""
    try:
        import logging

        from fontTools import subset
        logging.getLogger("fontTools").setLevel(logging.ERROR)
        sec = subset.Options()
        sec.layout_features = ["*"]
        sec.name_IDs = ["*"]
        sec.notdef_outline = True
        sec.drop_tables += ["DSIG"]
        f = subset.load_font(str(kaynak), sec)
        s = subset.Subsetter(sec)
        s.populate(text=metin + "0123456789.,;:!?()[]-–—’‘“”…'\" ")
        s.subset(f)
        subset.save_font(f, str(hedef), sec)
    except Exception:  # noqa: BLE001
        shutil.copy(kaynak, hedef)


def uret(k, hedef: Path):
    yt = YaziTipleri(str(k.meta.get("yazi_tipi") or "Gentium Book Plus"), k.meta.get("arapca_yazi_tipi"))
    d = Duzen(k.meta)
    m = k.meta
    y = EpubYazar(k, yt, d)
    notlar = list(yt.notlar)
    dosyalar = []   # (ad, başlık, xhtml gövdesi, gövde sınıfı)
    toc = []        # (seviye, başlık, href)

    def ekle(ad, baslik, govde, sinif=""):
        dosyalar.append((ad, baslik, y.dosya_bitir(ad, govde), sinif))

    baslik = tipografi(m["baslik"])
    if k.acilis and m["acilis_yeri"] == "ilk":
        ekle("acilis.xhtml", "Açılış", y.acilis_sayfasi(), "ozel")
    ekle("ickapak.xhtml", baslik, y.ickapak(), "ozel")
    ekle("kunye.xhtml", "Künye", y.kunye(), "ozel")
    if k.acilis and m["acilis_yeri"] != "ilk":
        ekle("acilis.xhtml", "Açılış", y.acilis_sayfasi(), "ozel")
    if m["besmele_sayfasi"] and not k.acilis:
        ekle("besmele.xhtml", "Besmele", y.besmele_sayfasi(), "ozel")
    if m["ithaf"]:
        ekle("ithaf.xhtml", "İthaf", y.ithaf(), "ozel")
    ilk_metin = None
    konular = kaynakmod.konu_basliklari(k)
    for i, bol in enumerate(kaynakmod.bolumler(k), 1):
        bb = bol["baslik"]
        if bb is None and not bol["bloklar"]:
            continue
        ad = f"b{i:03d}.xhtml"
        ic = []
        if bb:
            et = f'<p class="b-etiket">{E(tipografi(bb["etiket"]))}</p>' if bb["etiket"] else ""
            ic.append(f'<header class="bolum-bas">{et}<h1 id="{bb["id"]}">{y.ic(bb["metin"])}</h1><p class="b-sus">۞</p></header>')
            if bb["toc"]:
                toc.append((1, (tipografi(bb["etiket"]) + ": " if bb["etiket"] else "") + kaynakmod_duz(k, bb["metin"]), f"{ad}#{bb['id']}"))
        for b in bol["bloklar"]:
            ic.append(y.blok(b))
            if b["tur"] == "baslik" and b["seviye"] == 2 and b["toc"]:
                toc.append((2, kaynakmod_duz(k, b["metin"]), f"{ad}#{b['id']}"))
            if b["tur"] == "paralel" and (b["kisim"], b["satir"]) in konular:
                toc.append((2, kaynakmod_duz(k, b["tr_baslik"]), f"{ad}#{konular[(b['kisim'], b['satir'])]}"))
        if bol["kisim"] == "metin" and ilk_metin is None:
            ilk_metin = ad
        ekle(ad, kaynakmod_duz(k, bb["metin"]) if bb else baslik, f'<section class="bolum {bol["kisim"]}">{"".join(ic)}</section>')
    if k.lugat:
        lb = tipografi(m["lugatce_baslik"])
        ekle("lugatce.xhtml", lb, y.lugatce_html())
        toc.append((1, lb, "lugatce.xhtml#lugatce"))
    if y.dizin_var() and y.dizin:
        sat = []
        for harf, ogeler in _dizin_listesi(y):
            sat.append(f'<p class="dz-harf">{E(harf)}</p>')
            for key, aidler in ogeler:
                baglar = ", ".join(f'<a href="{y.dz_dosya.get(a, "")}#{a}">{j}</a>' for j, a in enumerate(aidler, 1))
                sat.append(f'<p class="dz-satir">{E(key)} <span class="dz-s">{baglar}</span></p>')
        dosyalar.append(("dizin.xhtml", "Dizin", f'<section class="bolum son dizin"><h1 id="dizin">Dizin</h1>{"".join(sat)}</section>', ""))
        toc.append((1, "Dizin", "dizin.xhtml#dizin"))

    # ---------- paket ----------
    hedef.parent.mkdir(parents=True, exist_ok=True)
    kimlik = _kimlik(m)
    simdi = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        kapak = _kapak_resmi(k, yt, td / "kapak.jpg")
        if not kapak:
            notlar.append("kapak resmi çizilemedi (pdftoppm yok ya da kapak hatası); e-kitap kapaksız")
        tum_metin = "".join(x[2] for x in dosyalar) + baslik
        duz_metin = html.unescape(re.sub(r"<[^>]+>", " ", tum_metin))
        fontlar = []  # (dosya adı, yol, aile, kalın, italik)
        metin_dosyalari = yt.metin_dosyalari or {}
        for stil, (kalin, italik) in (("Regular", (False, False)), ("Italic", (False, True)), ("Bold", (True, False)),
                                     ("Bold Italic", (True, True))):
            kay = metin_dosyalari.get(stil)
            if kay and Path(kay).exists() and Path(kay).suffix.lower() in (".ttf", ".otf"):
                ad = f"metin-{stil.replace(' ', '').lower()}{Path(kay).suffix.lower()}"
                _kucult(Path(kay), td / ad, duz_metin)
                fontlar.append((ad, td / ad, "Metin", kalin, italik))
        for ad, yol, aile, kalin in (("amiri.ttf", FONTS / "Amiri-Regular.ttf", "Amiri", False),
                                     ("amiri-bold.ttf", FONTS / "Amiri-Bold.ttf", "Amiri", True),
                                     ("amiri-quran.ttf", FONTS / "AmiriQuran.ttf", "Amiri Quran", False)):
            fontlar.append((ad, yol, aile, kalin, False))
        if yt.qpc:
            fontlar.append(("qpc-hafs.ttf", Path(yt.qpc), "QPC Hafs", False, False))
        if yt.arapca != "Amiri":
            for ad, s in (("arapca", "Regular"), ("arapca-bold", "Bold")):
                yol = Path(yt.arapca_dosyalari[s])
                fontlar.append((ad + yol.suffix.lower(), yol, yt.arapca, s == "Bold", False))

        css = _css(k, fontlar, bool(yt.qpc)) + yt.arapca_css()
        manifest, spine = [], []
        z = zipfile.ZipFile(hedef, "w")
        z.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip", compress_type=zipfile.ZIP_STORED)

        def yaz(ad, veri):
            z.writestr("OEBPS/" + ad, veri, compress_type=zipfile.ZIP_DEFLATED)

        z.writestr("META-INF/container.xml", '<?xml version="1.0" encoding="utf-8"?>\n'
                   '<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
                   '<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>'
                   '</rootfiles></container>', compress_type=zipfile.ZIP_DEFLATED)
        yaz("css/kitap.css", css)
        manifest.append('<item id="css" href="css/kitap.css" media-type="text/css"/>')
        for j, (ad, yol, *_ ) in enumerate(fontlar):
            yaz(f"fonts/{ad}", Path(yol).read_bytes())
            tur = "font/otf" if ad.endswith(".otf") else "font/ttf"
            manifest.append(f'<item id="f{j}" href="fonts/{ad}" media-type="{tur}"/>')
        for kay, ad in y.resimler.items():
            yaz(f"images/{ad}", Path(kay).read_bytes())
            tur = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".gif": "image/gif",
                   ".svg": "image/svg+xml", ".webp": "image/webp"}.get(Path(ad).suffix, "application/octet-stream")
            manifest.append(f'<item id="i{ad.split(".")[0]}" href="images/{ad}" media-type="{tur}"/>')
        if kapak:
            yaz("images/kapak.jpg", kapak.read_bytes())
            manifest.append('<item id="kapak-resmi" href="images/kapak.jpg" media-type="image/jpeg" properties="cover-image"/>')
            kapak_x = (XHTML_BAS.format(baslik=E(baslik), govde_sinif=' class="kapak"') +
                       f'<div class="kapak"><img src="../images/kapak.jpg" alt="{E(baslik)}"/></div>' + XHTML_SON)
            yaz("text/kapak.xhtml", kapak_x)
            manifest.append('<item id="kapak" href="text/kapak.xhtml" media-type="application/xhtml+xml"/>')
            spine.append('<itemref idref="kapak" linear="yes"/>')
        hatali = []
        for j, (ad, bas, govde, sinif) in enumerate(dosyalar):
            x = XHTML_BAS.format(baslik=E(bas), govde_sinif=f' class="{sinif}"' if sinif else "") + _xhtml(govde) + XHTML_SON
            try:
                import xml.dom.minidom
                xml.dom.minidom.parseString(x.encode("utf-8"))
            except Exception as e:  # noqa: BLE001
                hatali.append(f"{ad}: {e}")
            yaz(f"text/{ad}", x)
            ozellik = ' properties="svg"' if "<svg" in govde else ""
            manifest.append(f'<item id="x{j}" href="text/{ad}" media-type="application/xhtml+xml"{ozellik}/>')
            spine.append(f'<itemref idref="x{j}"/>')
            if ad == "kunye.xhtml" and m.get("icindekiler", True):
                spine.append('<itemref idref="nav"/>')
        if not m.get("icindekiler", True):
            spine.append('<itemref idref="nav" linear="no"/>')
        # içindekiler: nav.xhtml (EPUB 3) + toc.ncx (eski okuyucular, Kindle)
        yaz("nav.xhtml", _nav(baslik, toc, ilk_metin, bool(kapak)))
        manifest.append('<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>')
        yaz("toc.ncx", _ncx(baslik, kimlik, toc))
        manifest.append('<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>')
        yaz("content.opf", _opf(m, kimlik, simdi, manifest, spine, bool(kapak)))
        z.close()
    for h in hatali:
        notlar.append(f"XHTML hatası: {h}")
    return {"bolum": len([t for t in toc if t[0] == 1]), "dosya": len(dosyalar), "kapak": bool(kapak),
            "boyut": hedef.stat().st_size, "notlar": notlar}


def kaynakmod_duz(k, metin):
    from .satir import duz
    return duz(re.sub(r"\[\^[^\]]+\]", "", metin), k).replace("{{", "").replace("}}", "")


def _dizin_listesi(y):
    from .satir import buyuk_harf, tr_sira
    out = []
    for key in sorted(y.dizin, key=tr_sira):
        ilk = buyuk_harf(key[:1]).replace("Â", "A").replace("Î", "İ").replace("Û", "U")
        if not out or out[-1][0] != ilk:
            out.append((ilk, []))
        out[-1][1].append((key, y.dizin[key]))
    return out


def _kimlik(m):
    from .kapak import isbn13
    kod = isbn13(m.get("isbn"))
    if kod:
        return f"urn:isbn:{kod}"
    return "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, "islami-kitap:" + str(m.get("baslik")) + ":" + str(m.get("yazar"))))


def _opf(m, kimlik, simdi, manifest, spine, kapak):
    yazar = m.get("yazar") or m.get("hazirlayan") or ""
    ek = []
    if yazar:
        ek.append(f'<dc:creator id="yazar">{E(tipografi(yazar))}</dc:creator>')
    for an, rol in (("hazirlayan", "edt"), ("cevirmen", "trl")):
        if m.get(an) and m.get(an) != yazar:
            ek.append(f'<dc:contributor id="{an}">{E(tipografi(m[an]))}</dc:contributor>'
                      f'<meta refines="#{an}" property="role" scheme="marc:relators">{rol}</meta>')
    if m.get("yayinevi"):
        ek.append(f"<dc:publisher>{E(m['yayinevi'])}</dc:publisher>")
    if m.get("yil"):
        ek.append(f"<dc:date>{E(str(m['yil']))}</dc:date>")
    if m.get("alt_baslik"):
        ek.append(f"<dc:description>{E(tipografi(m['alt_baslik']))}</dc:description>")
    ek.append("<dc:subject>Din</dc:subject>")
    if kapak:
        ek.append('<meta name="cover" content="kapak-resmi"/>')
    return ('<?xml version="1.0" encoding="utf-8"?>\n'
            '<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="kimlik" xml:lang="tr">'
            '<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">'
            f'<dc:identifier id="kimlik">{E(kimlik)}</dc:identifier><dc:title>{E(tipografi(m["baslik"]))}</dc:title>'
            f'<dc:language>tr</dc:language>{"".join(ek)}<meta property="dcterms:modified">{simdi}</meta></metadata>'
            f'<manifest>{"".join(manifest)}</manifest><spine toc="ncx">{"".join(spine)}</spine></package>')


def _nav(baslik, toc, ilk_metin, kapak):
    def liste(ogeler):
        out, i = [], 0
        while i < len(ogeler):
            sev, bas, href = ogeler[i]
            alt = []
            j = i + 1
            while j < len(ogeler) and ogeler[j][0] > sev:
                alt.append(ogeler[j])
                j += 1
            ic = f"<ol>{liste(alt)}</ol>" if alt else ""
            out.append(f'<li><a href="text/{href}">{E(bas)}</a>{ic}</li>')
            i = j
        return "".join(out)
    simgeler = []
    if kapak:
        simgeler.append('<li><a epub:type="cover" href="text/kapak.xhtml">Kapak</a></li>')
    simgeler.append('<li><a epub:type="toc" href="#icindekiler">İçindekiler</a></li>')
    if ilk_metin:
        simgeler.append(f'<li><a epub:type="bodymatter" href="text/{ilk_metin}">Metin</a></li>')
    return ('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n'
            '<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="tr" xml:lang="tr">'
            f'<head><meta charset="utf-8"/><title>{E(baslik)}</title><link rel="stylesheet" type="text/css" href="css/kitap.css"/></head>'
            f'<body><nav epub:type="toc" id="icindekiler" class="icindekiler"><h1>İçindekiler</h1><ol>{liste(toc)}</ol></nav>'
            f'<nav epub:type="landmarks" hidden="hidden"><ol>{"".join(simgeler)}</ol></nav></body></html>')


def _ncx(baslik, kimlik, toc):
    noktalar = []
    for j, (sev, bas, href) in enumerate([t for t in toc if t[0] == 1], 1):
        noktalar.append(f'<navPoint id="n{j}" playOrder="{j}"><navLabel><text>{E(bas)}</text></navLabel>'
                        f'<content src="text/{href}"/></navPoint>')
    return ('<?xml version="1.0" encoding="utf-8"?>\n<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">'
            f'<head><meta name="dtb:uid" content="{E(kimlik)}"/></head><docTitle><text>{E(baslik)}</text></docTitle>'
            f'<navMap>{"".join(noktalar)}</navMap></ncx>')


def _css(k, fontlar, qpc):
    m = k.meta
    renkli = str(m.get("renk", "siyah")).lower() == "renkli"
    vurgu = (m.get("vurgu_rengi") or "#1F4E5F") if renkli else "#1F1F1F"
    zemin = "#F4F1EA" if renkli else "#F2F2F2"
    yuzler = []
    for ad, _, aile, kalin, italik in fontlar:
        yuzler.append(f'@font-face {{ font-family: "{aile}"; font-weight: {"bold" if kalin else "normal"}; '
                      f'font-style: {"italic" if italik else "normal"}; src: url("../fonts/{ad}"); }}')
    kuran = '"QPC Hafs", "Amiri Quran"' if qpc else '"Amiri Quran"'
    sablon = (SKILL / "assets" / "epub.css").read_text(encoding="utf-8")
    for a, v in {"FONTLAR": "\n".join(yuzler), "KURAN_AILE": kuran, "VURGU": vurgu, "ZEMIN": zemin}.items():
        sablon = sablon.replace("{{" + a + "}}", v)
    return sablon
