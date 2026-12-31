# -*- coding: utf-8 -*-
"""Word (.docx): baskı ölçüsünde, ayna kenar boşluklu, bölümleri sağ sayfadan açılan, gerçek dipnotlu,
bölüm adlı üst başlıklı, içindekiler ve dizin alanlı, yazı tiplerini içinde taşıyan belge.

Word dosyası düzenlemek ve matbaanın Word isteyen işleri içindir; baskı kalıbı için PDF esastır.
Açılışta Word "alanlar güncellensin mi?" diye sorar: Evet denince içindekiler ve dizin sayfa numaralarıyla dolar.
"""
import copy
import io
import re
import uuid
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.opc.packuri import PackURI
from docx.opc.part import Part
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Mm, Pt, RGBColor

from . import kaynak as kaynakmod
from .duzen import Duzen
from .satir import cozumle, dizinsiz, duz_baslik, tipografi
from .veri import MEALLER, OKUNUS
from .yazitipi import YaziTipleri

FN_CT = "application/vnd.openxmlformats-officedocument.wordprocessingml.footnotes+xml"
FN_RT = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/footnotes"
FONT_CT = "application/vnd.openxmlformats-officedocument.obfuscatedFont"
FONT_RT = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/font"
SECT_SIRA = ["headerReference", "footerReference", "footnotePr", "endnotePr", "type", "pgSz", "pgMar", "paperSrc",
             "pgBorders", "lnNumType", "pgNumType", "cols", "formProt", "vAlign", "noEndnote", "titlePg",
             "textDirection", "bidi", "rtlGutter", "docGrid", "printerSettings", "sectPrChange"]
TBL_SIRA = ["tblStyle", "tblpPr", "tblOverlap", "bidiVisual", "tblStyleRowBandSize", "tblStyleColBandSize", "tblW", "jc",
            "tblCellSpacing", "tblInd", "tblBorders", "shd", "tblLayout", "tblCellMar", "tblLook", "tblCaption",
            "tblDescription", "tblPrChange"]
# settings.xml: yalnız boş belgede bulunan ve son_dokunuslar'ın eklediği ögeler
AYAR_SIRA = ["zoom", "embedTrueTypeFonts", "mirrorMargins", "proofState", "defaultTabStop", "autoHyphenation",
             "consecutiveHyphenLimit", "evenAndOddHeaders", "characterSpacingControl", "savePreviewPicture", "updateFields",
             "footnotePr", "compat", "rsids", "mathPr", "themeFontLang", "clrSchemeMapping", "decimalSymbol", "listSeparator"]
PPR_SIRA = ["pStyle", "keepNext", "keepLines", "pageBreakBefore", "framePr", "widowControl", "numPr",
            "suppressLineNumbers", "pBdr", "shd", "tabs", "suppressAutoHyphens", "kinsoku", "wordWrap",
            "overflowPunct", "topLinePunct", "autoSpaceDE", "autoSpaceDN", "bidi", "adjustRightInd", "snapToGrid",
            "spacing", "ind", "contextualSpacing", "mirrorIndents", "suppressOverlap", "jc", "textDirection",
            "textAlignment", "textboxTightWrap", "outlineLvl", "divId", "cnfStyle", "rPr", "sectPr", "pPrChange"]


def _sirali_ekle(ebeveyn, el, sira):
    """Ögeyi şemadaki (ISO 29500) yerine koyar; aynı adlısı varsa onun yerine geçer."""
    for c in ebeveyn.findall(el.tag):
        ebeveyn.remove(c)
    ad = el.tag.split("}")[1]
    i = sira.index(ad) if ad in sira else len(sira)
    for c in ebeveyn:
        cad = c.tag.split("}")[1]
        if cad in sira and sira.index(cad) > i:
            c.addprevious(el)
            return el
    ebeveyn.append(el)
    return el


def _el(tag, **attr):
    e = OxmlElement(tag)
    for k, v in attr.items():
        e.set(qn(k), str(v))
    return e


def _roma(n):
    out = ""
    for d, r in ((1000, "m"), (900, "cm"), (500, "d"), (400, "cd"), (100, "c"), (90, "xc"), (50, "l"), (40, "xl"),
                 (10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")):
        while n >= d:
            out += r
            n -= d
    return out


def _hex(renk):
    return renk.lstrip("#").upper()


class WordYazar:
    def __init__(self, k, yt: YaziTipleri, d: Duzen):
        self.k = k
        self.yt = yt
        self.d = d
        self.doc = Document()
        m = k.meta
        self.govde_font = m.get("word_yazi_tipi") or yt.metin
        self.ar_font = yt.arapca
        self.sus_font = "Amiri"    # âyet ayraçları ve süs: PDF'teki gibi her zaman Amiri
        self.kuran_font = "KFGQPC HAFS Uthmanic Script" if yt.qpc else "Amiri Quran"
        renkli = str(m.get("renk", "siyah")).lower() == "renkli"
        self.vurgu = _hex(m.get("vurgu_rengi") or "#1F4E5F") if renkli else "000000"
        self.zemin = "F4F1EA" if renkli else "F2F2F2"
        self.cizgi = self.vurgu if renkli else "555555"
        self.dipnotlar = []        # (id, [w:p xml])
        self.dn_sayac = 0
        self.dn_kimlik = 0         # footnotes.xml kimliği: belge boyunca tekil (numarayı Word bölüm başında sıfırlar)
        self.dizin_sayfa = ""
        self.lugat_sayfa = ""
        self.dizin_hazir = []      # PDF'ten: [(harf, [(anahtar, sayfalar)])]
        self.sayfa_etiketi = {}    # başlık kimliği → PDF'teki sayfa numarası (içindekiler ön doldurma)
        self.kullanilan = set()
        self.bolum_say = 0
        self.notlar = []
        self.ilk_section = True
        self.sikisik = False       # açılış sayfası: Arapça biraz küçük, tek sayfaya sığsın

    # ---------------- koşu (run) üreticileri ----------------
    def run(self, metin, b=False, i=False, font=None, boyut=None, rtl=False, renk=None, ust=False,
            harf_araligi=None, buyuk=False, stil=None):
        r = OxmlElement("w:r")
        rpr = OxmlElement("w:rPr")
        if stil:
            rpr.append(_el("w:rStyle", **{"w:val": stil}))
        if font:
            rpr.append(_el("w:rFonts", **{"w:ascii": font, "w:hAnsi": font, "w:cs": font, "w:eastAsia": font}))
        if b:
            rpr.append(_el("w:b"))
            rpr.append(_el("w:bCs"))
        if i:
            rpr.append(_el("w:i"))
            rpr.append(_el("w:iCs"))
        if buyuk:
            rpr.append(_el("w:caps"))
        if renk:
            rpr.append(_el("w:color", **{"w:val": renk}))
        if harf_araligi:
            rpr.append(_el("w:spacing", **{"w:val": harf_araligi}))
        if boyut:
            rpr.append(_el("w:sz", **{"w:val": int(boyut * 2)}))
            rpr.append(_el("w:szCs", **{"w:val": int(boyut * 2)}))
        if ust:
            rpr.append(_el("w:vertAlign", **{"w:val": "superscript"}))
        if rtl:
            rpr.append(_el("w:rtl"))
            rpr.append(_el("w:lang", **{"w:bidi": "ar-SA"}))
        r.append(rpr)
        parcalar = metin.split("\n")
        for j, parca in enumerate(parcalar):
            if j:
                r.append(_el("w:br"))
            t = OxmlElement("w:t")
            t.set(qn("xml:space"), "preserve")
            t.text = parca
            r.append(t)
        return r

    def alan(self, komut, yer_tutucu="", boyut=None):
        """Word alanı (PAGE, TOC, XE, INDEX …) için koşular."""
        out = []
        r = OxmlElement("w:r")
        r.append(_el("w:fldChar", **{"w:fldCharType": "begin"}))
        out.append(r)
        r = self.run("", boyut=boyut)
        r.remove(r.find(qn("w:t")))
        it = OxmlElement("w:instrText")
        it.set(qn("xml:space"), "preserve")
        it.text = f" {komut} "
        r.append(it)
        out.append(r)
        r = OxmlElement("w:r")
        r.append(_el("w:fldChar", **{"w:fldCharType": "separate"}))
        out.append(r)
        if yer_tutucu:
            out.append(self.run(yer_tutucu, boyut=boyut))
        r = OxmlElement("w:r")
        r.append(_el("w:fldChar", **{"w:fldCharType": "end"}))
        out.append(r)
        return out

    def ic(self, metin, b=False, i=False, boyut=None, ar_boyut=None, dipnotlu=True):
        """Satır içi biçimli metni koşulara çevirir."""
        out = []
        ar_boyut = ar_boyut or round(self.d.punto * 1.25, 1)
        for p in cozumle(metin, self.k):
            t = p["t"]
            if t == "yazi":
                out.append(self.run(p["s"], b=b or p["b"], i=i or p["i"], boyut=boyut))
            elif t == "ar":
                out.append(self.run(p["s"], b=b or p["b"], font=self.ar_font, boyut=ar_boyut, rtl=True))
            elif t == "kuran":
                f = self.kuran_font if p["yazi"] == "qpc" else "Amiri Quran"
                out.append(self.run("﴿", font=self.sus_font, boyut=ar_boyut, rtl=True))
                out.append(self.run(p["s"], font=f, boyut=ar_boyut, rtl=True))
                out.append(self.run("﴾", font=self.sus_font, boyut=ar_boyut, rtl=True))
            elif t == "saygi":
                if p["ar"]:
                    out.append(self.run(p["s"], font=self.ar_font, boyut=ar_boyut, rtl=True))
                else:
                    out.append(self.run(p["s"], b=b, i=i, boyut=boyut))
            elif t == "dn":
                if dipnotlu:
                    out.extend(self.dipnot(p["id"]))
            elif t == "dizin":
                out.append(self.run(p["s"], b=b or p["b"], i=i or p["i"], boyut=boyut))
                anahtar = p["anahtar"].replace('"', "'")
                out.extend(self.alan(f'XE "{anahtar}"'))
        return out

    def dipnot(self, fid):
        paralar = self.k.dipnotlar.get(fid)
        if not paralar or fid in self.kullanilan:
            return []
        self.kullanilan.add(fid)
        self.dn_sayac += 1
        self.dn_kimlik += 1
        no = self.dn_kimlik
        pler = []
        for j, (tur, metin) in enumerate(paralar):
            p = OxmlElement("w:p")
            ppr = OxmlElement("w:pPr")
            ppr.append(_el("w:pStyle", **{"w:val": "FootnoteText"}))
            if tur == "ar":
                _sirali_ekle(ppr, _el("w:bidi"), PPR_SIRA)
                _sirali_ekle(ppr, _el("w:jc", **{"w:val": "both"}), PPR_SIRA)
            p.append(ppr)
            if j == 0:
                r = OxmlElement("w:r")
                rpr = OxmlElement("w:rPr")
                rpr.append(_el("w:rStyle", **{"w:val": "FootnoteReference"}))
                r.append(rpr)
                r.append(_el("w:footnoteRef"))
                p.append(r)
                p.append(self.run(" "))
            if tur == "ar":
                for r in self.ic(metin, ar_boyut=11, dipnotlu=False):
                    p.append(r)
            else:
                for r in self.ic(metin, ar_boyut=10.5, dipnotlu=False):
                    p.append(r)
            pler.append(p)
        self.dipnotlar.append((no, pler))
        r = OxmlElement("w:r")
        rpr = OxmlElement("w:rPr")
        rpr.append(_el("w:rStyle", **{"w:val": "FootnoteReference"}))
        r.append(rpr)
        r.append(_el("w:footnoteReference", **{"w:id": no}))
        return [r]

    # ---------------- paragraflar ----------------
    def p(self, stil=None, hiza=None, rtl=False, kosular=(), hedef=None):
        if hedef is None:
            par = self.doc.add_paragraph(style=stil)
        else:
            par = hedef.add_paragraph(style=stil)
        if hiza:
            par.alignment = hiza
        if rtl:
            _sirali_ekle(par._p.get_or_add_pPr(), _el("w:bidi"), PPR_SIRA)
        for r in kosular:
            par._p.append(r)
        return par

    def sayfa_sonu(self):
        par = self.doc.add_paragraph()
        par.add_run().add_break(WD_BREAK.PAGE)

    # ---------------- stiller ----------------
    def stiller(self):
        d = self.d
        st = self.doc.styles
        # belge varsayılanları: dil, yazı tipleri
        rpr_def = self.doc.styles.element.find(qn("w:docDefaults")).find(qn("w:rPrDefault")).find(qn("w:rPr"))
        for c in list(rpr_def):
            if c.tag in (qn("w:rFonts"), qn("w:lang")):
                rpr_def.remove(c)
        rpr_def.insert(0, _el("w:rFonts", **{"w:ascii": self.govde_font, "w:hAnsi": self.govde_font,
                                             "w:cs": self.ar_font, "w:eastAsia": self.govde_font}))
        rpr_def.append(_el("w:lang", **{"w:val": "tr-TR", "w:eastAsia": "tr-TR", "w:bidi": "ar-SA"}))

        n = st["Normal"]
        n.font.name = self.govde_font
        n.font.size = Pt(d.punto)
        n.element.get_or_add_rPr().append(_el("w:szCs", **{"w:val": int(d.punto * 2.4)}))
        pf = n.paragraph_format
        pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        pf.first_line_indent = Mm(5)
        pf.space_before = Pt(0)
        pf.space_after = Pt(0)
        pf.line_spacing = d.satir * 0.86
        pf.widow_control = True

        def yeni(ad, temel="Normal", kimlik=None, tur=WD_STYLE_TYPE.PARAGRAPH):
            try:
                s = st[ad]
            except KeyError:
                s = st.add_style(ad, tur)
            if temel and tur == WD_STYLE_TYPE.PARAGRAPH:
                s.base_style = st[temel]
            if kimlik:
                s.element.set(qn("w:styleId"), kimlik)
            return s

        s = yeni("Gövde İlk", kimlik="GovdeIlk")
        s.paragraph_format.first_line_indent = Mm(0)

        h1 = st["Heading 1"]
        h1.base_style = st["Normal"]
        h1.font.name = self.govde_font
        h1.font.size = Pt(d.punto * 1.75)
        h1.font.bold = False
        h1.font.color.rgb = RGBColor.from_string(self.vurgu)
        f = h1.paragraph_format
        f.alignment = WD_ALIGN_PARAGRAPH.CENTER
        f.first_line_indent = Mm(0)
        f.space_before = Pt(0)
        f.space_after = Pt(6)
        f.line_spacing = 1.1
        f.keep_with_next = True
        h2 = st["Heading 2"]
        h2.base_style = st["Normal"]
        h2.font.name = self.govde_font
        h2.font.size = Pt(d.punto * 1.18)
        h2.font.bold = True
        h2.font.color.rgb = RGBColor.from_string(self.vurgu)
        f = h2.paragraph_format
        f.alignment = WD_ALIGN_PARAGRAPH.LEFT
        f.first_line_indent = Mm(0)
        f.space_before = Pt(d.punto * 1.6)
        f.space_after = Pt(d.punto * 0.6)
        f.keep_with_next = True
        h3 = st["Heading 3"]
        h3.base_style = st["Normal"]
        h3.font.name = self.govde_font
        h3.font.size = Pt(d.punto)
        h3.font.bold = True
        h3.font.italic = True
        h3.font.color.rgb = RGBColor(0, 0, 0)
        f = h3.paragraph_format
        f.first_line_indent = Mm(0)
        f.space_before = Pt(d.punto * 1.2)
        f.space_after = Pt(d.punto * 0.4)
        f.keep_with_next = True
        for h in (h1, h2, h3):
            rpr = h.element.get_or_add_rPr()
            for c in rpr.findall(qn("w:rFonts")):
                for a in list(c.attrib):
                    if "Theme" in a:
                        del c.attrib[a]

        s = yeni("Bölüm Etiketi", kimlik="BolumEtiketi")
        s.font.size = Pt(d.punto * 0.82)
        s.font.color.rgb = RGBColor.from_string(self.vurgu)
        s.element.get_or_add_rPr().append(_el("w:caps"))
        s.element.get_or_add_rPr().append(_el("w:spacing", **{"w:val": 50}))
        f = s.paragraph_format
        f.alignment = WD_ALIGN_PARAGRAPH.CENTER
        f.first_line_indent = Mm(0)
        f.space_before = Mm(d.icerik_yuk * 0.16)
        f.space_after = Pt(6)
        f.keep_with_next = True

        s = yeni("Süsleme", kimlik="Susleme")
        s.font.name = self.sus_font
        s.element.rPr.rFonts.set(qn("w:cs"), self.sus_font)
        s.font.size = Pt(d.punto * 1.3)
        s.font.color.rgb = RGBColor.from_string(self.cizgi)
        f = s.paragraph_format
        f.alignment = WD_ALIGN_PARAGRAPH.CENTER
        f.first_line_indent = Mm(0)
        f.space_after = Pt(d.punto * 2)

        s = yeni("Âyet Arapça", kimlik="AyetArapca")
        s.font.name = self.kuran_font
        s.font.size = Pt(d.punto * 1.62)
        s.element.get_or_add_rPr().append(_el("w:szCs", **{"w:val": int(d.punto * 1.62 * 2)}))
        f = s.paragraph_format
        f.alignment = WD_ALIGN_PARAGRAPH.CENTER
        f.first_line_indent = Mm(0)
        f.space_before = Pt(d.punto * 0.9)
        f.space_after = Pt(d.punto * 0.3)
        f.line_spacing = 1.35
        f.keep_with_next = True
        _sirali_ekle(s.element.get_or_add_pPr(), _el("w:bidi"), PPR_SIRA)

        s = yeni("Arapça", kimlik="Arapca")
        s.font.name = self.ar_font
        s.font.size = Pt(d.punto * 1.32)
        s.element.get_or_add_rPr().append(_el("w:szCs", **{"w:val": int(d.punto * 1.32 * 2)}))
        f = s.paragraph_format
        f.alignment = WD_ALIGN_PARAGRAPH.CENTER
        f.first_line_indent = Mm(0)
        f.space_before = Pt(d.punto * 0.4)
        f.space_after = Pt(d.punto * 0.4)
        f.line_spacing = 1.3
        f.keep_with_next = True
        _sirali_ekle(s.element.get_or_add_pPr(), _el("w:bidi"), PPR_SIRA)

        s = yeni("Meal", kimlik="Meal")
        f = s.paragraph_format
        f.first_line_indent = Mm(0)
        f.left_indent = Mm(self.d.icerik_gen * 0.06)
        f.right_indent = Mm(self.d.icerik_gen * 0.06)
        f.space_after = Pt(d.punto * 0.9)

        s = yeni("Kutu Metni", kimlik="KutuMetni")
        s.paragraph_format.first_line_indent = Mm(0)
        s.paragraph_format.space_after = Pt(2)

        s = yeni("Kaynak", kimlik="Kaynak")
        s.font.size = Pt(d.punto * 0.88)
        s.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        s.paragraph_format.first_line_indent = Mm(0)

        s = yeni("Kutu Başlığı", kimlik="KutuBasligi")
        s.font.size = Pt(d.punto * 0.8)
        s.font.color.rgb = RGBColor.from_string(self.vurgu)
        s.element.get_or_add_rPr().append(_el("w:caps"))
        s.element.get_or_add_rPr().append(_el("w:spacing", **{"w:val": 24}))
        s.paragraph_format.first_line_indent = Mm(0)
        s.paragraph_format.space_after = Pt(3)
        s.paragraph_format.keep_with_next = True

        s = yeni("Mısra", kimlik="Misra")
        s.font.italic = True
        s.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        s.paragraph_format.first_line_indent = Mm(0)

        s = yeni("Künye", kimlik="Kunye")
        s.font.size = Pt(7.6)
        s.paragraph_format.first_line_indent = Mm(0)
        s.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        s.paragraph_format.line_spacing = 1.15

        s = yeni("Kaynakça", kimlik="Kaynakca")
        s.font.size = Pt(d.punto * 0.94)
        s.paragraph_format.first_line_indent = Mm(-5)
        s.paragraph_format.left_indent = Mm(5)
        s.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        s.paragraph_format.space_after = Pt(3)

        s = yeni("footnote text", kimlik="FootnoteText")
        s.font.size = Pt(8.4)
        s.element.get_or_add_rPr().append(_el("w:szCs", **{"w:val": 20}))
        s.paragraph_format.first_line_indent = Mm(0)
        s.paragraph_format.line_spacing = 1.0
        s.paragraph_format.space_after = Pt(1)
        s = yeni("footnote reference", temel=None, kimlik="FootnoteReference", tur=WD_STYLE_TYPE.CHARACTER)
        s.font.superscript = True

        for seviye, girinti in ((1, 0), (2, 5)):
            s = yeni(f"toc {seviye}", kimlik=f"TOC{seviye}")
            s.paragraph_format.first_line_indent = Mm(0)
            s.paragraph_format.left_indent = Mm(girinti)
            s.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
            s.paragraph_format.space_before = Pt(5 if seviye == 1 else 0)
            if seviye == 1:
                s.font.bold = True
            tabs = OxmlElement("w:tabs")
            tabs.append(_el("w:tab", **{"w:val": "right", "w:leader": "dot", "w:pos": int(self.d.icerik_gen / 25.4 * 1440)}))
            _sirali_ekle(s.element.get_or_add_pPr(), tabs, PPR_SIRA)
        for ad in ("index 1", "index heading"):
            s = yeni(ad, kimlik=ad.title().replace(" ", ""))
            s.paragraph_format.first_line_indent = Mm(0)
            s.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
            s.font.size = Pt(d.punto * 0.86)
            if ad == "index 1":
                tabs = OxmlElement("w:tabs")
                tabs.append(_el("w:tab", **{"w:val": "right", "w:leader": "dot",
                                            "w:pos": int((self.d.icerik_gen - 6) / 2 / 25.4 * 1440)}))
                _sirali_ekle(s.element.get_or_add_pPr(), tabs, PPR_SIRA)
            if ad == "index heading":
                s.font.bold = True
                s.paragraph_format.space_before = Pt(6)

    # ---------------- bölümler (section) ----------------
    def yeni_bolum(self, tur, tek_sayfa=True):
        if self.ilk_section:
            self.ilk_section = False
            sec = self.doc.sections[0]
        else:
            sec = self.doc.add_section(WD_SECTION.ODD_PAGE if tek_sayfa else WD_SECTION.NEW_PAGE)
            # add_section önceki bölümün bütün ayarlarını kopyalar: dikey hiza o bölümde kalsın, sayfa numarası yeniden başlamasın
            for c in sec._sectPr.findall(qn("w:vAlign")):
                sec._sectPr.remove(c)
            for c in sec._sectPr.findall(qn("w:pgNumType")):
                c.attrib.pop(qn("w:start"), None)
        d = self.d
        sec.page_width = Mm(d.gen)
        sec.page_height = Mm(d.yuk)
        sec.top_margin = Mm(d.ust)
        sec.bottom_margin = Mm(d.alt)
        sec.left_margin = Mm(d.ic)
        sec.right_margin = Mm(d.dis)
        sec.header_distance = Mm(d.ust * 0.45)
        sec.footer_distance = Mm(d.alt * 0.45)
        sec.gutter = Mm(0)
        return sec

    def baslik_altlik(self, sec, tur, bolum_adi=""):
        """tur: ozel (boş) | on (Romen numara) | metin (üst başlık + numara)"""
        sec.different_first_page_header_footer = True
        for hf in (sec.header, sec.even_page_header, sec.first_page_header,
                   sec.footer, sec.even_page_footer, sec.first_page_footer):
            hf.is_linked_to_previous = False
            for par in list(hf.paragraphs):
                for r in list(par._p):
                    if r.tag != qn("w:pPr"):
                        par._p.remove(r)
        if tur == "ozel":
            return

        def numara(f):
            par = f.paragraphs[0]
            par.alignment = WD_ALIGN_PARAGRAPH.CENTER
            par.paragraph_format.first_line_indent = Mm(0)
            for r in self.alan("PAGE", "1", boyut=8.5):
                par._p.append(r)

        for f in (sec.footer, sec.even_page_footer, sec.first_page_footer):
            numara(f)
        if tur == "metin" and self.k.meta.get("ust_baslik", True):
            for hf, metin in ((sec.header, bolum_adi), (sec.even_page_header, tipografi(self.k.meta["baslik"]))):
                par = hf.paragraphs[0]
                par.alignment = WD_ALIGN_PARAGRAPH.CENTER
                par.paragraph_format.first_line_indent = Mm(0)
                par._p.append(self.run(metin, boyut=7.5, buyuk=True, harf_araligi=24, renk="333333"))

    def sect_ayar(self, sec, numara=None, baslat=None, dikey=None, sutun=None, dn_yeniden=False):
        sp = sec._sectPr
        if numara:
            attr = {"w:fmt": numara}
            if baslat:
                attr["w:start"] = baslat
            _sirali_ekle(sp, _el("w:pgNumType", **attr), SECT_SIRA)
        if dikey:
            _sirali_ekle(sp, _el("w:vAlign", **{"w:val": dikey}), SECT_SIRA)
        if sutun:
            _sirali_ekle(sp, _el("w:cols", **{"w:num": sutun, "w:space": 340}), SECT_SIRA)
        if dn_yeniden:
            fp = _el("w:footnotePr")
            fp.append(_el("w:numRestart", **{"w:val": dn_yeniden}))
            _sirali_ekle(sp, fp, SECT_SIRA)

    # ---------------- içerik blokları ----------------
    def kutu_tablo(self, tur):
        """Çerçeveli/zeminli kutu: tek hücreli tablo."""
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = 1
        t = tbl._tbl
        tblPr = t.tblPr
        gen = int(self.d.icerik_gen * (0.92 if tur in ("hadis", "dua") else 1.0) / 25.4 * 1440)
        _sirali_ekle(tblPr, _el("w:tblW", **{"w:w": gen, "w:type": "dxa"}), TBL_SIRA)
        kenar = OxmlElement("w:tblBorders")
        if tur == "hadis":
            for yan in ("top", "bottom"):
                kenar.append(_el(f"w:{yan}", **{"w:val": "single", "w:sz": 4, "w:color": self.cizgi}))
        elif tur == "dua":
            for yan in ("top", "left", "bottom", "right"):
                kenar.append(_el(f"w:{yan}", **{"w:val": "single", "w:sz": 4, "w:color": self.cizgi}))
        elif tur in ("kavram", "not", "uyari"):
            kenar.append(_el("w:left", **{"w:val": "single", "w:sz": 18, "w:color": self.cizgi}))
        yanlar = ("top", "left", "bottom", "right", "insideH", "insideV")
        for yan in yanlar:
            if kenar.find(qn(f"w:{yan}")) is None:
                _sirali_ekle(kenar, _el(f"w:{yan}", **{"w:val": "nil"}), yanlar)
        _sirali_ekle(tblPr, kenar, TBL_SIRA)
        mar = OxmlElement("w:tblCellMar")
        for yan, v in (("top", 90), ("left", 160), ("bottom", 90), ("right", 160)):
            mar.append(_el(f"w:{yan}", **{"w:w": v, "w:type": "dxa"}))
        _sirali_ekle(tblPr, mar, TBL_SIRA)
        hucre = tbl.cell(0, 0)
        if tur in ("kavram", "not", "uyari"):
            tcpr = hucre._tc.get_or_add_tcPr()
            tcpr.append(_el("w:shd", **{"w:val": "clear", "w:color": "auto", "w:fill": self.zemin}))
        hucre.paragraphs[0]._p.getparent().remove(hucre.paragraphs[0]._p)
        return tbl, hucre

    def bosluk(self, pt=4):
        par = self.doc.add_paragraph(style="Gövde İlk")
        par.paragraph_format.space_after = Pt(0)
        par.paragraph_format.line_spacing = Pt(pt)
        return par

    def kutu(self, b):
        tur = b["kutu"]
        og = b["ogeler"]
        kaynak_kutuda = self.k.meta["kaynak_yeri"] != "dipnot" or b["kisim"] == "acilis"
        dn = self.dipnot(b["dipnot"]) if b.get("dipnot") else []
        trler = [i for i, o in enumerate(og) if o[0] in ("tr", "okunus", "misra", "beyit")]
        son_tr = trler[-1] if trler else None

        if tur == "ayet":
            ar, yazi = b.get("arapca") or ("", "qpc")
            f = self.kuran_font if yazi == "qpc" else "Amiri Quran"
            boy = round(self.d.punto * (1.4 if self.sikisik else 1.62), 1)
            self.p("Âyet Arapça", rtl=True, kosular=[self.run("﴿", font=self.sus_font, boyut=boy, rtl=True),
                                                     self.run(ar, font=f, boyut=boy, rtl=True),
                                                     self.run("﴾", font=self.sus_font, boyut=boy, rtl=True)])
            for i, o in enumerate(og):
                ek = dn if (i == son_tr and not kaynak_kutuda) else []
                if o[0] == "okunus":
                    self.p("Meal", kosular=[self.run("Okunuşu: ", b=True, boyut=self.d.punto * 0.9)] + self.ic(o[1], i=True) + ek)
                elif o[0] == "tr":
                    metin = o[1] if o[1].lstrip().startswith(('"', "“")) else f"“{o[1]}”"
                    self.p("Meal", kosular=self.ic(metin) + ek)
            if kaynak_kutuda and b.get("atif"):
                ek = f', {b["meal_kaynak"]}' if b.get("meal_kaynak") else ""
                self.p("Kaynak", kosular=[self.run(f'({b["atif"].goster(self.k.meta["yazim"])}{ek})')])
            elif not og and dn:
                self.p("Meal", kosular=dn)
            if self.k.meta.get("ayet_karekod") is True and b.get("atif") and b["kisim"] != "acilis":
                from . import karekod
                self.karekod(karekod.ayet_adresi(b["atif"]), "Tilâvet", WD_ALIGN_PARAGRAPH.RIGHT)
            return

        cerceveli = tur in ("hadis", "dua", "kavram", "not", "uyari")
        if cerceveli:
            self.bosluk(5)
            tbl, hedef = self.kutu_tablo(tur)
        else:
            hedef = None

        def par(stil, kosular, hiza=None, rtl=False, girinti=None):
            pp = self.p(stil, hiza=hiza, rtl=rtl, kosular=kosular, hedef=hedef)
            if girinti and not cerceveli:
                pp.paragraph_format.left_indent = Mm(self.d.icerik_gen * girinti)
                pp.paragraph_format.right_indent = Mm(self.d.icerik_gen * girinti)
            return pp

        gir = 0.06 if tur in ("soz", "alinti") else None
        if b.get("baslik") and tur in ("soz", "dua", "kavram", "not", "uyari"):
            if tur == "kavram":
                par("Kutu Metni", self.ic(b["baslik"], b=True))
            else:
                par("Kutu Başlığı", self.ic(b["baslik"]), hiza=WD_ALIGN_PARAGRAPH.CENTER if tur == "dua" else None, girinti=gir)
        elif tur in ("not", "uyari"):
            par("Kutu Başlığı", [self.run("Not" if tur == "not" else "Dikkat")])
        if tur == "siir":
            for i, o in enumerate(og):
                ek = dn if (i == son_tr and not kaynak_kutuda) else []
                if o[0] == "beyit":
                    ar = all(kaynakmod.arapca_mi(x) for x in o[1])
                    if ar:
                        par("Arapça", self.ic(o[1][0]) + [self.run("     ")] + self.ic(o[1][1]) + ek, rtl=True)
                    else:
                        par("Mısra", self.ic(o[1][0]) + [self.run("\u2003\u2003")] + self.ic(o[1][1]) + ek)
                elif o[0] == "misra":
                    if kaynakmod.arapca_mi(o[1]):
                        par("Arapça", self.ic(o[1]) + ek, rtl=True)
                    else:
                        par("Mısra", self.ic(o[1]) + ek)
                elif o[0] == "bosluk":
                    par("Mısra", [])
        else:
            for i, o in enumerate(og):
                ek = dn if (i == son_tr and not kaynak_kutuda) else []
                if o[0] == "ar":
                    par("Arapça", self.ic(o[1], ar_boyut=round(self.d.punto * 1.32, 1)), rtl=True)
                elif o[0] == "okunus":
                    par("Kutu Metni", [self.run("Okunuşu: ", b=True, boyut=self.d.punto * 0.9)] + self.ic(o[1], i=True) + ek)
                elif o[0] == "tr":
                    if tur == "dua" and any(x[0] == "okunus" for x in og):
                        par("Kutu Metni", [self.run("Anlamı: ", b=True, boyut=self.d.punto * 0.9)] + self.ic(o[1]) + ek)
                    else:
                        stil = "Kutu Metni" if cerceveli else ("Meal" if tur in ("soz", "alinti") else "Gövde İlk")
                        pp = par(stil, self.ic(o[1], i=(tur == "soz")) + ek, girinti=gir)
                        if tur == "ortala":
                            pp.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        if tur in ("soz", "alinti"):
                            pp.paragraph_format.space_after = Pt(2)
            if son_tr is None and dn and not kaynak_kutuda:
                par("Kutu Metni", dn)
        if kaynak_kutuda and b.get("kaynak"):
            par("Kaynak", [self.run("— ")] + self.ic(b["kaynak"]), girinti=gir)
        if cerceveli:
            self.bosluk(5)
        elif tur in ("soz", "alinti", "siir"):
            self.bosluk(4)

    def blok(self, b, ilk_par):
        t = b["tur"]
        if t == "p":
            self.p("Gövde İlk" if ilk_par else None, kosular=self.ic(b["metin"]))
        elif t == "ar":
            self.p("Arapça", rtl=True, kosular=self.ic(b["metin"], ar_boyut=round(self.d.punto * 1.32, 1)))
        elif t == "baslik" and b["kisim"] == "acilis":
            pp = self.p("Kutu Başlığı", hiza=WD_ALIGN_PARAGRAPH.CENTER, kosular=self.ic(b["metin"]))
            pp.paragraph_format.space_before = Pt(self.d.punto * 0.9)
        elif t == "baslik":
            stil = f"Heading {b['seviye']}"
            self.p(stil, kosular=self.ic(b["metin"]))
        elif t == "liste":
            for o in b["ogeler"]:
                if b["kisim"] == "son" and not b["sirali"]:
                    self.p("Kaynakça", kosular=self.ic(o))
                else:
                    pp = self.p("List Number" if b["sirali"] else "List Bullet", kosular=self.ic(o))
                    pp.paragraph_format.first_line_indent = None
        elif t == "tablo":
            sutun = len(b["baslik"])
            tbl = self.doc.add_table(rows=1 + len(b["satirlar"]), cols=sutun)
            tblPr = tbl._tbl.tblPr
            kenar = OxmlElement("w:tblBorders")
            kenar.append(_el("w:top", **{"w:val": "single", "w:sz": 8, "w:color": "000000"}))
            kenar.append(_el("w:bottom", **{"w:val": "single", "w:sz": 8, "w:color": "000000"}))
            kenar.append(_el("w:insideH", **{"w:val": "single", "w:sz": 2, "w:color": "999999"}))
            _sirali_ekle(tblPr, kenar, TBL_SIRA)
            # Sayfa sonunda PDF'teki gibi (kitap.css, table.tablo): satır ortasından bölünmez, başlık her sayfada yinelenir;
            # beş satıra kadar tablo hiç bölünmez, uzununda ilk iki ve son iki satır ayrılmaz ki sayfada tek satır kalmasın.
            son = len(b["satirlar"])
            for j, r in enumerate([b["baslik"]] + b["satirlar"]):
                trPr = tbl.rows[j]._tr.get_or_add_trPr()
                trPr.append(_el("w:cantSplit"))
                if j == 0:
                    trPr.append(_el("w:tblHeader"))
                for c, metin in enumerate(r[:sutun]):
                    h = tbl.cell(j, c)
                    pp = h.paragraphs[0]
                    pp.style = self.doc.styles["Gövde İlk"]
                    pp.alignment = WD_ALIGN_PARAGRAPH.LEFT
                    if j < son and (son <= 5 or j in (0, 1, son - 1)):
                        pp.paragraph_format.keep_with_next = True
                    for run in self.ic(metin, b=(j == 0), boyut=self.d.punto * 0.9):
                        pp._p.append(run)
            self.bosluk(4)
        elif t in ("sayfa", "bos"):
            self.sayfa_sonu()
            if t == "bos":
                self.sayfa_sonu()
        elif t == "besmele":
            ar = self.k.ayetler.get("1:1@1-4", ("\uFDFD", "amiri"))[0]
            self.p("Âyet Arapça", rtl=True, kosular=[self.run(ar, font=self.kuran_font, boyut=self.d.punto * 1.7, rtl=True)])
        elif t == "ayrac":
            self.p("Gövde İlk", hiza=WD_ALIGN_PARAGRAPH.CENTER, kosular=[self.run("*\u2003*\u2003*")])
        elif t == "resim":
            try:
                genislik = Mm(self.d.icerik_gen * b["genislik"] / 100)
                self.doc.add_picture(b["yol"], width=genislik)
                self.doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
                self.doc.paragraphs[-1].paragraph_format.first_line_indent = Mm(0)
                if b["aciklama"]:
                    pp = self.p("Gövde İlk", hiza=WD_ALIGN_PARAGRAPH.CENTER, kosular=self.ic(b["aciklama"], i=True, boyut=self.d.punto * 0.85))
                    pp.paragraph_format.space_after = Pt(6)
            except Exception as e:  # noqa: BLE001
                self.notlar.append(f"resim eklenemedi ({b['yol']}): {e}")
        elif t == "harita":
            self.harita(b)
        elif t == "kutu":
            self.kutu(b)
        elif t in ("izah_bas", "izah_son"):
            self.izah_cizgi(b)
        elif t == "karekod":
            self.karekod(b["adres"], b["aciklama"], WD_ALIGN_PARAGRAPH.CENTER)
        elif t == "paralel":
            self.paralel(b)

    def harita(self, b):
        """PDF'teki çizimin resmi; açıklamasında (alt metin) haritanın dökümü durur. Çizilemezse iç içe liste."""
        from . import harita
        r = harita.resim(self.k, self.yt, self.d, b)
        if r:
            sekil = self.doc.add_picture(io.BytesIO(r[0]), width=Mm(r[1]))
            sekil._inline.docPr.set("descr", "\n".join(harita.dokum(self.k, b)))
            pp = self.doc.paragraphs[-1]
            pp.alignment = WD_ALIGN_PARAGRAPH.CENTER
            pp.paragraph_format.first_line_indent = Mm(0)
            pp.paragraph_format.keep_with_next = bool(b["aciklama"])
        else:
            self.notlar.append(f"satır {b['satir']}: haritanın resmi üretilemedi (pdftoppm yok), Word'e liste olarak kondu")
            for duzey, no, metin in harita.duzeyler(b):
                pp = self.p("Gövde İlk", kosular=([self.run(f"{no}. ", b=True)] if no else []) + self.ic(metin, b=duzey < 2))
                pp.paragraph_format.left_indent = Mm(6 * duzey)
        if b["aciklama"]:
            pp = self.p("Gövde İlk", hiza=WD_ALIGN_PARAGRAPH.CENTER, kosular=self.ic(b["aciklama"], i=True, boyut=self.d.punto * 0.85))
            pp.paragraph_format.space_after = Pt(6)

    def izah_cizgi(self, b):
        """İzah bölgesinin başı (etiketli başlık, üst çizgi) ya da sonu (alt çizgi)."""
        if b["tur"] == "izah_bas":
            kos = [self.run("İZAH", b=True, renk=self.vurgu)]
            if b.get("baslik"):
                kos += [self.run(" · ")] + self.ic(b["baslik"])
            pp = self.p("Kutu Başlığı", kosular=kos)
            yan = "top"
        else:
            pp = self.p("Gövde İlk")
            yan = "bottom"
        bdr = OxmlElement("w:pBdr")
        bdr.append(_el(f"w:{yan}", **{"w:val": "single", "w:sz": 8, "w:space": 4, "w:color": self.vurgu}))
        _sirali_ekle(pp._p.get_or_add_pPr(), bdr, PPR_SIRA)
        pp.paragraph_format.space_before = Pt(self.d.punto * (1.2 if yan == "top" else 0))
        pp.paragraph_format.space_after = Pt(self.d.punto * (0.4 if yan == "top" else 1.2))

    def paralel(self, b):
        """İki dilli çift: iki sütunlu kenarsız tablo; solda Türkçe, sağda Arapça (Word'de satır sayfa arasında bölünebilir)."""
        tbl = self.doc.add_table(rows=1, cols=2)
        tblPr = tbl._tbl.tblPr
        kenar = OxmlElement("w:tblBorders")
        for yan in ("top", "left", "bottom", "right", "insideH"):
            kenar.append(_el(f"w:{yan}", **{"w:val": "nil"}))
        kenar.append(_el("w:insideV", **{"w:val": "single", "w:sz": 2, "w:color": "BBBBBB"}))
        _sirali_ekle(tblPr, kenar, TBL_SIRA)
        bak = tblPr.find(qn("w:tblLook"))
        if bak is not None:  # ilk sütun/satır vurgusu kapalı (yoksa Türkçe sütun kalın görünür)
            for at in ("w:firstColumn", "w:firstRow", "w:lastColumn", "w:lastRow"):
                bak.set(qn(at), "0")
            bak.set(qn("w:val"), "0000")
        sol, sag = tbl.cell(0, 0), tbl.cell(0, 1)
        for h in (sol, sag):
            h.paragraphs[0]._p.getparent().remove(h.paragraphs[0]._p)
        if b.get("tr_baslik"):
            self.p("Kutu Başlığı", hiza=WD_ALIGN_PARAGRAPH.CENTER, kosular=self.ic(b["tr_baslik"], b=True), hedef=sol)
        son = len(b["tr"]) - 1
        for j, metin in enumerate(b["tr"]):
            ek = self.dipnot(b["dipnot"]) if (j == son and b.get("dipnot")) else []
            self.p("Kutu Metni", kosular=self.ic(metin) + ek, hedef=sol).alignment = WD_ALIGN_PARAGRAPH.LEFT
        boy = round(self.d.punto * 1.32, 1)
        if b.get("ar_baslik"):
            self.p("Arapça", rtl=True, hiza=WD_ALIGN_PARAGRAPH.CENTER, kosular=self.ic(b["ar_baslik"], b=True, ar_boyut=boy), hedef=sag)
        for metin in b["ar"]:
            self.p("Arapça", rtl=True, kosular=self.ic(metin, ar_boyut=boy), hedef=sag)
        self.bosluk(6)

    def karekod(self, adres, aciklama, hiza):
        from . import karekod
        if not karekod.var_mi():
            return
        try:
            self.doc.add_picture(karekod.png(adres), width=Mm(13))
            pp = self.doc.paragraphs[-1]
            pp.alignment = hiza
            pp.paragraph_format.first_line_indent = Mm(0)
            pp.paragraph_format.space_after = Pt(0)
            if aciklama:
                q = self.p("Kaynak", hiza=hiza, kosular=self.ic(aciklama, boyut=self.d.punto * 0.7))
                q.paragraph_format.space_after = Pt(4)
        except Exception as e:  # noqa: BLE001
            self.notlar.append(f"kare kod eklenemedi ({adres}): {e}")

    # ---------------- özel sayfalar ----------------
    def ozel_sayfalar(self):
        m = self.k.meta
        d = self.d
        acilis_ilk = self.k.acilis and m["acilis_yeri"] == "ilk"
        if acilis_ilk:
            self.acilis_sayfasi(ilk=True)
        # iç kapak
        sec = self.yeni_bolum("ozel")
        self.baslik_altlik(sec, "ozel")
        if acilis_ilk:
            self.sect_ayar(sec, dikey="both")
        else:
            self.sect_ayar(sec, numara="lowerRoman", baslat=1, dikey="both")
        kos = [self.run(tipografi(m["baslik"]), boyut=d.punto * 2.15, renk=self.vurgu)]
        if m["alt_baslik"]:
            kos += [self.run("\n"), self.run(tipografi(m["alt_baslik"]), i=True, boyut=d.punto * 1.08)]
        kos += [self.run("\n\n"), self.run("۞", font=self.sus_font, boyut=d.punto * 1.3, renk=self.cizgi), self.run("\n\n")]
        if m["yazar"]:
            kos += [self.run(tipografi(m["yazar"]), boyut=d.punto * 1.1, buyuk=True, harf_araligi=16)]
        for et, an in (("Hazırlayan", "hazirlayan"), ("Çeviren", "cevirmen")):
            if m[an]:
                kos += [self.run(f"\n\n{et}\n", boyut=d.punto * 0.9), self.run(tipografi(m[an]), boyut=d.punto * 0.9)]
        pp = self.p("Gövde İlk", hiza=WD_ALIGN_PARAGRAPH.CENTER, kosular=kos)
        pp.paragraph_format.space_before = Mm(d.icerik_yuk * 0.12)
        alt = " · ".join(x for x in (m["sehir"], str(m["yil"] or "")) if x)
        kos = []
        if m["yayinevi"]:
            kos = [self.run(m["yayinevi"], harf_araligi=12)]
            if alt:
                kos += [self.run("\n"), self.run(alt, boyut=d.punto * 0.85)]
        self.p("Gövde İlk", hiza=WD_ALIGN_PARAGRAPH.CENTER, kosular=kos or [self.run("")])
        # künye
        sec = self.yeni_bolum("ozel", tek_sayfa=False)
        self.baslik_altlik(sec, "ozel")
        self.sect_ayar(sec, dikey="bottom")
        for satir, kalin, italik in self.kunye_satirlari():
            self.p("Künye", kosular=[self.run(satir, b=kalin, i=italik)] if satir else [])
        if self.k.acilis and not acilis_ilk:
            self.acilis_sayfasi()
        # besmele
        if m["besmele_sayfasi"] and not self.k.acilis:
            sec = self.yeni_bolum("ozel")
            self.baslik_altlik(sec, "ozel")
            self.sect_ayar(sec, dikey="center")
            ar = self.k.ayetler.get("1:1@1-4", ("\uFDFD", "amiri"))[0]
            self.p("Âyet Arapça", rtl=True, kosular=[self.run(ar, font=self.kuran_font, boyut=d.punto * 2.6, rtl=True)])
        if m["ithaf"]:
            sec = self.yeni_bolum("ozel")
            self.baslik_altlik(sec, "ozel")
            pp = self.p("Gövde İlk", hiza=WD_ALIGN_PARAGRAPH.RIGHT, kosular=self.ic(m["ithaf"], i=True))
            pp.paragraph_format.space_before = Mm(d.icerik_yuk * 0.3)

    def acilis_sayfasi(self, ilk=False):
        """Açılış sayfası (besmele, niyet hadisi, dualar): tek sayfada, dikey ortalı."""
        sec = self.yeni_bolum("ozel")
        self.baslik_altlik(sec, "ozel")
        if ilk:
            self.sect_ayar(sec, numara="lowerRoman", baslat=1, dikey="center")
        else:
            self.sect_ayar(sec, dikey="center")
        govde = self.doc.element.body
        once = len(govde)
        self.sikisik = True
        for b in self.k.bloklar:
            if b["kisim"] == "acilis":
                self.blok(b, True)
        self.sikisik = False
        # tek sayfaya sığdır: kutu aralarındaki boş paragrafları at, satır aralığı ve boşlukları daralt,
        # Türkçe metni biraz küçült
        for el in list(govde)[once:]:
            if el.tag == qn("w:p") and not "".join(el.itertext()).strip() and el.find(".//" + qn("w:sectPr")) is None:
                govde.remove(el)
        for el in list(govde)[once:]:
            for p in el.iter(qn("w:p")):
                ppr = p.get_or_add_pPr()
                rtl = ppr.find(qn("w:bidi")) is not None or (ppr.find(qn("w:pStyle")) is not None and
                                                            ppr.find(qn("w:pStyle")).get(qn("w:val")) in ("AyetArapca", "Arapca"))
                ps = ppr.find(qn("w:pStyle"))
                etiket = ps is not None and ps.get(qn("w:val")) == "KutuBasligi" and p.getparent() is govde
                _sirali_ekle(ppr, _el("w:spacing", **{"w:before": 200 if etiket else 20, "w:after": 60 if etiket else 20,
                                                       "w:line": 280 if rtl else 235, "w:lineRule": "auto"}), PPR_SIRA)
                if rtl:
                    continue
                for r in p.iter(qn("w:r")):
                    rpr = r.find(qn("w:rPr"))
                    if rpr is None:
                        rpr = OxmlElement("w:rPr")
                        r.insert(0, rpr)
                    if rpr.find(qn("w:sz")) is None:
                        rpr.append(_el("w:sz", **{"w:val": int(self.d.punto * 2 * 0.88)}))

    def kunye_satirlari(self):
        m = self.k.meta
        out = []
        if m["yayinevi"]:
            out.append((m["yayinevi"] + (f": {m['yayin_no']}" if m["yayin_no"] else ""), True, False))
        if m["dizi"]:
            out.append((f"Dizi: {m['dizi']}", False, False))
        out.append((tipografi(m["baslik"]), True, False))
        if m["yazar"]:
            out.append((tipografi(m["yazar"]), False, False))
        out.append(("", False, False))
        for et, an in (("Hazırlayan", "hazirlayan"), ("Çeviren", "cevirmen"), ("Editör", "editor"), ("Tashih", "tashih"),
                       ("Kapak Tasarımı", "kapak_tasarim"), ("Sayfa Düzeni", "sayfa_duzeni")):
            if m[an]:
                out.append((f"{et}: {m[an]}", False, False))
        if self.k.meal_kullanildi:
            out.append((f"Âyet mealleri: {self.k.meal_satiri()}", False, False))
        if self.k.okunus_kullanildi:
            out.append((f"Âyet okunuşları: {OKUNUS[1]}", False, False))
        out.append(("", False, False))
        if m["isbn"]:
            out.append((f"ISBN: {m['isbn']}", False, False))
        if m["sertifika"]:
            out.append((f"Yayıncı Sertifika No: {m['sertifika']}", False, False))
        baski = ", ".join(x for x in (m["baski"], " ".join(x for x in (m["sehir"], str(m["yil"] or "")) if x)) if x)
        if baski:
            out.append((baski, False, False))
        if m["matbaa"]:
            out.append((f"Baskı ve Cilt: {m['matbaa']}" + (f" · Matbaa Sertifika No: {m['matbaa_sertifika']}" if m["matbaa_sertifika"] else ""), False, False))
        ek = m.get("kunye_ek") or []
        for x in ([ek] if isinstance(ek, str) else ek):
            out.append((str(x), False, False))
        out.append(("", False, False))
        for an in ("adres", "iletisim"):
            if m[an]:
                out.append((m[an], False, False))
        telif = m["telif"] or (f"© {m['yayinevi'] or m['hazirlayan'] or m['cevirmen'] or m['yazar']}, {m['yil']}. Bu kitabın bütün yayın hakları saklıdır. "
                               "Kaynak gösterilerek yapılacak kısa alıntılar dışında yayıncının izni olmaksızın "
                               "hiçbir yolla çoğaltılamaz." if (m["yayinevi"] or m["yazar"]) else "")
        if telif:
            out.append((tipografi(telif), False, True))
        return out

    def icindekiler(self):
        sec = self.yeni_bolum("on")
        self.baslik_altlik(sec, "on")
        pp = self.p("Bölüm Etiketi", kosular=[])
        pp.paragraph_format.space_after = Pt(0)
        h = self.p("Gövde İlk", hiza=WD_ALIGN_PARAGRAPH.CENTER, kosular=[self.run("İçindekiler", boyut=self.d.punto * 1.75, renk=self.vurgu)])
        h.paragraph_format.space_after = Pt(self.d.punto * 2)
        pp = self.p("toc 1", kosular=self.alan('TOC \\o "1-2" \\h \\z \\u', ""))
        # alanın sonucu olarak başlıkları önceden yaz (Word güncelleyince sayfa numaraları gelir)
        son = pp._p[-1]
        son.getparent().remove(son)
        for b in self.k.bloklar:
            if b["tur"] == "baslik" and b["seviye"] <= 2 and b["toc"]:
                metin = (b["etiket"] + ": " if b.get("etiket") else "") + dizinsiz(re.sub(r"\[\^[^\]]+\]", "", b["metin"]))
                q = self.p(f"toc {b['seviye']}", kosular=self.ic(metin, dipnotlu=False) +
                           [self.run("\t" + self.sayfa_etiketi.get(b["id"], ""))])
        if self.k.lugat:
            self.p("toc 1", kosular=[self.run(tipografi(self.k.meta["lugatce_baslik"]) + "\t" + (self.lugat_sayfa or ""))])
        if self.dizin_var():
            ds = ""
            if self.dizin_hazir and self.sayfa_etiketi:
                ds = self.dizin_sayfa or ""
            self.p("toc 1", kosular=[self.run("Dizin\t" + ds)])
        r = OxmlElement("w:r")
        r.append(_el("w:fldChar", **{"w:fldCharType": "end"}))
        self.doc.paragraphs[-1]._p.append(r)

    # ---------------- belge ----------------
    def kur(self):
        m = self.k.meta
        self.stiller()
        self.ozel_sayfalar()
        if m["icindekiler"]:
            self.icindekiler()
        ilk_metin = True
        dn_mod = {"bolum": "eachSect", "sayfa": "eachPage"}.get(str(m.get("dipnot_numara")))
        for bol in kaynakmod.bolumler(self.k):
            kisim = bol["kisim"]
            bb = bol["baslik"]
            if bb is None and not bol["bloklar"]:
                continue
            sec = self.yeni_bolum(kisim)
            if kisim == "on":
                self.baslik_altlik(sec, "on")
            else:
                self.baslik_altlik(sec, "metin", duz_baslik(bb["metin"], self.k) if bb else tipografi(m["baslik"]))
                if ilk_metin:
                    self.sect_ayar(sec, numara="decimal", baslat=1)
                    ilk_metin = False
                else:
                    self.sect_ayar(sec, numara="decimal")
            if dn_mod:
                self.sect_ayar(sec, dn_yeniden=dn_mod)
            if dn_mod == "eachSect":
                self.dn_sayac = 0
            ilk_par = True
            if bb:
                self.bolum_say += 1
                if bb["etiket"]:
                    self.p("Bölüm Etiketi", kosular=[self.run(tipografi(bb["etiket"]))])
                    h = self.p("Heading 1", kosular=self.ic(bb["metin"]))
                else:
                    h = self.p("Heading 1", kosular=self.ic(bb["metin"]))
                    h.paragraph_format.space_before = Mm(self.d.icerik_yuk * 0.16 + 6)
                self.p("Süsleme", kosular=[self.run("۞")])
            for b in bol["bloklar"]:
                self.blok(b, ilk_par)
                ilk_par = b["tur"] in ("baslik", "kutu", "tablo", "liste", "ar", "resim", "harita", "ayrac", "sayfa", "bos")
        if self.k.lugat:
            baslik = tipografi(m["lugatce_baslik"])
            sec = self.yeni_bolum("son")
            self.baslik_altlik(sec, "metin", baslik)
            self.sect_ayar(sec, numara="decimal")
            self.p("Heading 1", kosular=[self.run(baslik)]).paragraph_format.space_before = Mm(self.d.icerik_yuk * 0.16)
            self.p("Süsleme", kosular=[self.run("۞")])
            for harf, ogeler in kaynakmod.lugat_listesi(self.k):
                self.p("index heading", kosular=[self.run(harf)])
                for kelime, anlam in ogeler:
                    pp = self.p("Kaynakça", kosular=[self.run(tipografi(kelime), b=True), self.run(": ")] + self.ic(anlam))
                    pp.alignment = WD_ALIGN_PARAGRAPH.LEFT
        if self.dizin_var():
            sec = self.yeni_bolum("son")
            self.baslik_altlik(sec, "metin", "Dizin")
            self.sect_ayar(sec, numara="decimal")
            self.p("Heading 1", kosular=[self.run("Dizin")]).paragraph_format.space_before = Mm(self.d.icerik_yuk * 0.16)
            self.p("Süsleme", kosular=[self.run("۞")])
            # dizin iki sütunlu ayrı kesimde
            sec2 = self.doc.add_section(WD_SECTION.CONTINUOUS)
            self.sect_ayar(sec2, numara="decimal", sutun=2)
            alan = self.alan('INDEX \\e "\t" \\h "A" \\c "2" \\z "1055"', "")
            son = alan.pop()  # 'end' koşusu: ön doldurulmuş girişlerden sonra
            if self.dizin_hazir:
                ilk = True
                for harf, ogeler in self.dizin_hazir:
                    hp = self.p("index heading", kosular=(alan if ilk else []) + [self.run(harf)])
                    ilk = False
                    for key, sayfalar in ogeler:
                        self.p("index 1", kosular=[self.run(f"{key}\t{sayfalar}")])
                self.doc.paragraphs[-1]._p.append(son)
            else:
                self.p("index 1", kosular=alan + [self.run("Dizini oluşturmak için Word'de alanları güncelleyin (F9)."), son])
        self.son_dokunuslar()

    def dizin_var(self):
        if self.k.meta.get("dizin") is False:
            return False
        tum = []
        for b in self.k.bloklar:
            for a in ("metin",):
                if isinstance(b.get(a), str):
                    tum.append(b[a])
            for o in b.get("ogeler", []):
                if isinstance(o, str):
                    tum.append(o)
                elif isinstance(o, tuple) and isinstance(o[1], str):
                    tum.append(o[1])
        for ps in self.k.dipnotlar.values():
            tum.extend(p[1] for p in ps)
        return any("{{" in x for x in tum)

    def son_dokunuslar(self):
        doc = self.doc
        st = doc.settings.element
        for ad, deger in (("zoom", {"w:val": "bestFit", "w:percent": 100}), ("embedTrueTypeFonts", {}), ("mirrorMargins", {}), ("autoHyphenation", {}),
                          ("consecutiveHyphenLimit", {"w:val": 2}), ("evenAndOddHeaders", {}), ("updateFields", {"w:val": "true"})):
            _sirali_ekle(st, _el(f"w:{ad}", **deger), AYAR_SIRA)
        # dipnotlar
        fp = _el("w:footnotePr")
        fp.append(_el("w:footnote", **{"w:id": -1}))
        fp.append(_el("w:footnote", **{"w:id": 0}))
        _sirali_ekle(st, fp, AYAR_SIRA)
        xml = [f'<w:footnotes {nsdecls("w", "r")}>',
               '<w:footnote w:type="separator" w:id="-1"><w:p><w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr>'
               '<w:r><w:separator/></w:r></w:p></w:footnote>',
               '<w:footnote w:type="continuationSeparator" w:id="0"><w:p><w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr>'
               '<w:r><w:continuationSeparator/></w:r></w:p></w:footnote>', "</w:footnotes>"]
        kok = parse_xml("".join(xml))
        for no, pler in self.dipnotlar:
            fn = _el("w:footnote", **{"w:id": no})
            for p in pler:
                fn.append(p)
            kok.append(fn)
        from lxml import etree
        blob = etree.tostring(kok, xml_declaration=True, encoding="UTF-8", standalone=True)
        part = Part(PackURI("/word/footnotes.xml"), FN_CT, blob, doc.part.package)
        doc.part.relate_to(part, FN_RT)
        # belge özellikleri
        cp = doc.core_properties
        cp.title = self.k.meta["baslik"]
        cp.subject = self.k.meta.get("alt_baslik") or ""
        cp.author = self.k.meta.get("yazar") or ""
        cp.language = "tr-TR"
        cp.keywords = "İslâmî kitap"
        self.gom()

    def gom(self):
        """Yazı tiplerini .docx içine gömer (Word ve LibreOffice açıldığı bilgisayarda kurulu olmasa da kullanır)."""
        self.gomulu = []
        ft_part = None
        for rel in self.doc.part.rels.values():
            if rel.reltype == RT.FONT_TABLE:
                ft_part = rel.target_part
        if ft_part is None:
            self.notlar.append("yazı tipi tablosu bulunamadı; yazı tipleri gömülmedi")
            return
        kok = parse_xml(ft_part.blob)
        gomulecek = [(self.govde_font, "Regular", self.yt.metin_dosyalari.get("Regular")),  # her ailede şemanın sırasıyla
                     (self.govde_font, "Bold", self.yt.metin_dosyalari.get("Bold")),
                     (self.govde_font, "Italic", self.yt.metin_dosyalari.get("Italic")),
                     (self.govde_font, "BoldItalic", self.yt.metin_dosyalari.get("Bold Italic")),
                     ("Amiri", "Regular", self.yt.amiri["Regular"]), ("Amiri", "Bold", self.yt.amiri["Bold"]),
                     ("Amiri Quran", "Regular", self.yt.amiri_quran)]
        if self.yt.qpc:
            gomulecek.append((self.kuran_font, "Regular", self.yt.qpc))
        if self.ar_font != "Amiri":
            gomulecek += [(self.ar_font, s, self.yt.arapca_dosyalari[s]) for s in ("Regular", "Bold")]
        if self.govde_font != self.yt.metin:
            gomulecek = gomulecek[4:]
        sayac = 0
        aileler = {}
        for aile, stil, yol in gomulecek:
            if not yol or not Path(yol).exists() or not str(yol).lower().endswith((".ttf", ".otf")):
                continue
            veri = bytearray(Path(yol).read_bytes())
            try:
                from fontTools.ttLib import TTFont
                fs = TTFont(yol, lazy=True)["OS/2"].fsType
                if fs & 0x0002:
                    self.notlar.append(f"{aile} lisansı gömmeye izin vermiyor; gömülmedi")
                    continue
            except Exception:  # noqa: BLE001
                pass
            anahtar = uuid.uuid4()
            k = bytes.fromhex(anahtar.hex)[::-1]
            for i in range(32):
                veri[i] ^= k[i % 16]
            sayac += 1
            part = Part(PackURI(f"/word/fonts/font{sayac}.odttf"), FONT_CT, bytes(veri), self.doc.part.package)
            rid = ft_part.relate_to(part, FONT_RT)
            aileler.setdefault(aile, []).append((stil, rid, "{" + str(anahtar).upper() + "}"))
        for aile, ogeler in aileler.items():
            font = None
            for f in kok.findall(qn("w:font")):
                if f.get(qn("w:name")) == aile:
                    font = f
            if font is None:
                font = _el("w:font", **{"w:name": aile})
                font.append(_el("w:charset", **{"w:val": "00"}))
                font.append(_el("w:family", **{"w:val": "roman"}))
                font.append(_el("w:pitch", **{"w:val": "variable"}))
                kok.append(font)
            for stil, rid, anahtar in ogeler:
                e = OxmlElement(f"w:embed{stil}")
                e.set(qn("r:id"), rid)
                e.set(qn("w:fontKey"), anahtar)
                font.append(e)
            self.gomulu.append(aile)
        from lxml import etree
        ft_part._blob = etree.tostring(kok, xml_declaration=True, encoding="UTF-8", standalone=True)


def uret(k, cikti: Path, pdf_bilgi=None):
    yt = YaziTipleri(str(k.meta.get("yazi_tipi") or "Gentium Book Plus"), k.meta.get("arapca_yazi_tipi"))
    d = Duzen(k.meta)
    w = WordYazar(k, yt, d)
    if pdf_bilgi and pdf_bilgi.get("bolum_sayfalari"):
        ana = pdf_bilgi.get("ana_baslangic") or 1
        for bid, s in pdf_bilgi["bolum_sayfalari"].items():
            w.sayfa_etiketi[bid] = str(s - ana + 1) if s >= ana else _roma(s)
        w.dizin_hazir = pdf_bilgi.get("dizin") or []
        if pdf_bilgi.get("dizin_sayfa"):
            w.dizin_sayfa = str(pdf_bilgi["dizin_sayfa"] - ana + 1)
        if pdf_bilgi.get("lugat_sayfa"):
            w.lugat_sayfa = str(pdf_bilgi["lugat_sayfa"] - ana + 1)
    w.kur()
    cikti.parent.mkdir(parents=True, exist_ok=True)
    w.doc.save(str(cikti))
    return {"bolum": w.bolum_say, "dipnot": len(w.dipnotlar), "gomulu": getattr(w, "gomulu", []), "notlar": w.notlar + yt.notlar}
