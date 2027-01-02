# -*- coding: utf-8 -*-
"""Baskıya hazır PDF: HTML + CSS (Paged Media) → WeasyPrint.

Ayna kenar boşlukları, kesim payı (bleed) ve kesim işaretleri, sağ sayfadan açılan bölümler, bölüm adlı
üst başlıklar, Romen rakamlı ön kısım, sayfa altı dipnotlar, noktalı içindekiler, sayfa numaralı dizin,
gömülü yazı tipleri, Türkçe heceleme.
"""
import html
import re
from pathlib import Path

from . import dipnot as dipnotmod
from . import kaynak as kaynakmod
from . import paralel as paralelmod
from . import satir as satirmod
from .duzen import Duzen
from .satir import arasoz_bagla, buyuk_harf, cozumle, izafet_bagla, kisaltma_bagla, tipografi, tire_bagla, tr_sira
from .veri import MEALLER, OKUNUS
from .yazitipi import YaziTipleri, hecelemeyi_kaydet, yaslamayi_duzelt

SKILL = Path(__file__).resolve().parents[2]
E = html.escape


def izah_bosluklari(k, belge):
    """İzahın hemen ardından iki dilli bir kısım geliyorsa, o kısım sol sayfadan başlamak zorundadır: izah tek
    sayıda sayfa tutarsa araya boş bir sayfa girer. Bu boşlukları yazara bildirir (izahı kısaltmak/uzatmak kapatır)."""
    konum = {}
    for i, s in enumerate(belge.pages):
        for a in s.anchors:
            konum.setdefault(a, i)
    out = []
    bl = k.bloklar
    for j, b in enumerate(bl[:-1]):
        if b["tur"] != "izah_son" or bl[j + 1]["tur"] != "paralel":
            continue
        son = konum.get(f"iz{b.get('bas', 0)}e")
        sonraki = konum.get(f"pk{paralelmod.anahtar(bl[j + 1])}x0l")
        if son is not None and sonraki is not None and sonraki - son == 2:
            bas = konum.get(f"iz{b.get('bas', 0)}", son)
            out.append(f"satır {b.get('bas')}: izah {son - bas + 1} sayfa tuttu; ardından gelen iki dilli kısım sol "
                       f"sayfadan başladığı için PDF'in {son + 2}. sayfası boş kaldı (izahı bir sayfa kısaltmak ya da "
                       "uzatmak boşluğu kapatır)")
    return out


def son_kelimeyi_bagla(parcalar):
    """Ortalanan Arapçanın son iki kelimesini bölünmez boşlukla bağlar: son satırda tek kelime kalmaz. Kaynak metin değişmez."""
    if sum(len(p["s"].split()) for p in parcalar if p["t"] in ("yazi", "ar")) < 4:
        return parcalar
    for p in reversed(parcalar):
        if p["t"] == "dn":
            continue
        if p["t"] not in ("yazi", "ar"):  # sonda âyet ya da saygı ifadesi var: dokunulmaz
            break
        s = p["s"].rstrip()
        i = s.rfind(" ")
        if i >= 0:
            p["s"] = s[:i] + "\u00a0" + s[i + 1:] + p["s"][len(s):]
            if any(h.isalpha() for h in s[i + 1:]):  # yalnız noktalama bağlandıysa bir önceki kelimeye geç
                break
    return parcalar


def _url(p):
    return Path(p).resolve().as_uri()


DN_SON = "<!--dn-->"  # dipnotun bittiği yer; hemen ardından ikinci dipnot gelirse araya virgül konur


def dipnot_ayir(html):
    """Yan yana iki dipnot işareti "56" gibi tek sayı görünmesin: "5,6"."""
    return html.replace(DN_SON + '<span class="dn">', '<span class="dn-ara">,</span><span class="dn">').replace(DN_SON, "")


_PARAGRAF = re.compile(r"(<(p|li)(?: [^>]*)?>)([\s\S]*?)(</\2>)")
_DN_KUYRUK = re.compile(r'(?:<span class="dn">(?:(?!' + DN_SON + r")[\s\S])*" + DN_SON + r")+$")
_DN_METNI = re.compile(r'(<span class="dnp">)((?:(?!</span></span>' + DN_SON + r')[\s\S])*)(</span></span>' + DN_SON + ")")
_SON_SOZ = re.compile(r"(?:^|(?<=\s))(?:(?P<once>[^\s<>]+)\s)?(?P<soz>(?:</?[ib]>|[^\s<>])+)$")
_ETIKET = re.compile(r"<[^>]*>")
_ARAPCA = re.compile(r"[\u0600-\u08FF\uFB50-\uFEFF]")


def _soz_bagla(metin):
    m = _SON_SOZ.search(metin)
    if not m:
        return metin
    soz = m["soz"]
    yalin = _ETIKET.sub("", soz)
    if any(soz.count(f"<{e}>") != soz.count(f"</{e}>") for e in "ib") or _ARAPCA.search(yalin) or not re.search(r"\w", yalin):
        return metin
    bas = m.start("soz")
    if m["once"]:  # önündeki kelime de alınır: hyphenate-limit-zone ancak satırda başlayan metinde çalışır
        bas, ara = m.start("once"), metin[m.end("once"):bas]
        if re.fullmatch(r"[\d/–]+[^\w\s]*", yalin):  # "s. 482)." ve "[Münâfikûn 63/8]." birlikte iner
            ara = "&nbsp;"
        soz = m["once"] + ara + soz
    return f'{metin[:bas]}<span class="sk">{soz}</span>'


def son_soz(html):
    """Paragrafın, maddenin ve dipnotun son satırında tek hece ("edilebi-/lir.") ya da tek sayı ("s./482).") kalmasın:
    son kelime `.sk` ile işaretlenir, sondaki sayı önündeki kelimeden ayrılmaz. Kural kitap.css'tedir: Son kelime ancak
    satırda gözle görülür boşluk açılacaksa ve sona en az beş harf kalacaksa hecelenir. Hiç hecelenmezse uzun kelime
    bütünüyle iner ve önceki satır fazla seyrekleşir. Satır sayısı değişmez, çünkü o son satır zaten vardır. Arapça
    paragraflara dokunulmaz (hecelenmezler). dipnot_ayir'dan önce çağrılır."""
    def paragraf(m):
        ac, _, ic, kapa = m.groups()
        dn = _DN_KUYRUK.search(ic)
        govde, kuyruk = (ic[:dn.start()], ic[dn.start():]) if dn else (ic, "")
        harf = _ETIKET.sub("", re.sub(r'<span class="dn">(?:(?!' + DN_SON + r")[\s\S])*" + DN_SON, "", govde))
        if 2 * len(_ARAPCA.findall(harf)) > len(harf):
            return m.group(0)
        return ac + _soz_bagla(govde) + kuyruk + kapa
    html = _PARAGRAF.sub(paragraf, html)
    return _DN_METNI.sub(lambda m: m[1] + _soz_bagla(m[2]) + m[3], html)


class HtmlYazar:
    SON_BAGLI = True  # yalnız PDF: e-kitapta ve web'de satır sonları okuyucuya göre değişir

    def __init__(self, k, yt: YaziTipleri, duzen: Duzen, dizin_sayfalari=None, bos_sayfa=0):
        self.k = k
        self.yt = yt
        self.d = duzen
        self.dz_say = 0
        self.dizin = {}  # anahtar -> [anchor ids]
        self.dizin_sayfalari = dizin_sayfalari
        self.bos_sayfa = bos_sayfa
        self.kullanilan_dn = set()

    # ---------- satır içi ----------
    def ic(self, metin, son_bagli=False):
        out = []
        if self.SON_BAGLI:
            parcalar = izafet_bagla(kisaltma_bagla(tire_bagla(cozumle(arasoz_bagla(metin), self.k))))
        else:
            parcalar = cozumle(metin, self.k)
        for p in son_kelimeyi_bagla(parcalar) if son_bagli else parcalar:
            t = p["t"]
            if t == "yazi":
                s = E(p["s"])
                if p["i"]:
                    s = f"<i>{s}</i>"
                if p["b"]:
                    s = f"<b>{s}</b>"
                out.append(s)
            elif t == "ar":
                s = f'<span class="ar-i" lang="ar" dir="rtl">{E(p["s"])}</span>'
                out.append(f"<b>{s}</b>" if p["b"] else s)
            elif t == "kuran":
                sinif = "kuran-i" if p["yazi"] == "qpc" else "kuran-i amq"
                out.append(f'<span class="{sinif}" lang="ar" dir="rtl"><span class="ayr">﴿</span>{E(p["s"])}<span class="ayr">﴾</span></span>')
            elif t == "saygi":
                out.append(f'<span class="ar-i saygi" lang="ar">{E(p["s"])}</span>' if p["ar"] else E(p["s"]))
            elif t == "dn":
                out.append(self.dipnot(p["id"]))
            elif t == "dizin":
                self.dz_say += 1
                aid = f"dz{self.dz_say}"
                self.dizin.setdefault(p["anahtar"], []).append(aid)
                s = E(p["s"])
                if p["i"]:
                    s = f"<i>{s}</i>"
                if p["b"]:
                    s = f"<b>{s}</b>"
                out.append(f'<span class="dz" id="{aid}">{s}</span>')
        return "".join(out)

    def dipnot(self, fid):
        paralar = self.k.dipnotlar.get(fid)
        if not paralar or fid in self.kullanilan_dn:
            return ""
        self.kullanilan_dn.add(fid)
        ic = []
        for tur, metin in paralar:
            if tur == "ar":
                ic.append(f'<span class="dnp dn-ar" lang="ar" dir="rtl">{self.ic(metin)}</span>')
            else:
                ic.append(f'<span class="dnp">{self.ic(metin)}</span>')
        return f'<span class="dn">{"".join(ic)}</span>{DN_SON}'

    # ---------- bloklar ----------
    def blok(self, b):
        t = b["tur"]
        if t == "p":
            return f"<p>{self.ic(b['metin'])}</p>"
        if t == "ar":
            return f'<p class="ar-p" lang="ar" dir="rtl">{self.ic(b["metin"], self.SON_BAGLI)}</p>'
        if t == "baslik":
            return self.baslik(b)
        if t == "liste":
            tag = "ol" if b["sirali"] else "ul"
            return f"<{tag}>" + "".join(f"<li>{self.ic(o)}</li>" for o in b["ogeler"]) + f"</{tag}>"
        if t == "tablo":
            bas = "".join(f"<th>{self.ic(c)}</th>" for c in b["baslik"])
            sat = "".join("<tr>" + "".join(f"<td>{self.ic(c)}</td>" for c in r) + "</tr>" for r in b["satirlar"])
            kucuk = " kucuk" if len(b["satirlar"]) <= 5 else ""  # küçük tablo sayfa sonunda bölünmez
            return f'<table class="tablo{kucuk}"><thead><tr>{bas}</tr></thead><tbody>{sat}</tbody></table>'
        if t == "sayfa":
            return '<div class="sayfa-sonu"></div>'
        if t == "bos":
            return '<div class="bos-sayfa-oncesi"></div><div class="bos-sayfa">&#8203;</div>'
        if t == "besmele":
            return f'<p class="besmele" lang="ar" dir="rtl">{E(self.k.ayetler.get("1:1@1-4", ("﷽",))[0])}</p>'
        if t == "ayrac":
            return '<p class="ayrac">*&#8195;*&#8195;*</p>'
        if t == "resim":
            ac = f'<figcaption>{self.ic(b["aciklama"])}</figcaption>' if b["aciklama"] else ""
            return f'<figure class="resim"><img src="{_url(b["yol"])}" style="width:{b["genislik"]}%" alt="">{ac}</figure>'
        if t == "kutu":
            return self.kutu(b)
        if t == "izah_bas":  # tercümeden ayrı açıklama katmanı; izah_son'a kadar tek sütun, ayrı görünüm
            bas = f'<p class="izah-baslik">{self.ic(b["baslik"])}</p>' if b.get("baslik") else ""
            return (f'<section class="izah" id="iz{b["satir"]}"><header class="izah-bas"><p class="izah-etiket">İzah</p>'
                    f'{bas}</header>')
        if t == "izah_son":
            return f'<div class="p-son" id="iz{b.get("bas", 0)}e"></div></section>'
        if t == "karekod":
            return self.karekod(b["adres"], b["aciklama"], ortali=True)
        if t == "paralel":  # tek başına (EPUB vb.): önce Arapça, altında Türkçe
            return f'<div class="paralel-tek">{paralelmod.yuz_ar(self, b)}{paralelmod.yuz_tr(self, b)}</div>'
        return ""

    def baslik(self, b):
        """Dipnotlu başlığın dipnotsuz yazısı data-ust'a konur; üst başlık ve yer imi onu basar (kitap.css), yoksa numara oraya da geçer."""
        h, ic = f"h{b['seviye']}", self.ic(b["metin"])
        ust = f' data-ust="{E(satirmod.duz_baslik(b["metin"], self.k))}"' if DN_SON in ic else ""
        return f'<{h} id="{b["id"]}"{ust}>{ic}</{h}>'

    def karekod(self, adres, aciklama="", ortali=False):
        from . import karekod
        if not karekod.var_mi():
            return ""
        ac = f'<span class="kk-yazi">{self.ic(aciklama)}</span>' if aciklama else ""
        return (f'<div class="karekod{" orta" if ortali else ""}"><img src="{karekod.svg_uri(adres)}" alt="">{ac}</div>')

    def _son_dn(self, b):
        return self.dipnot(b["dipnot"]) if b.get("dipnot") else ""

    def kutu(self, b):
        tur = b["kutu"]
        og = b["ogeler"]
        dn = self._son_dn(b)
        kaynak_kutuda = self.k.meta["kaynak_yeri"] != "dipnot" or b["kisim"] == "acilis"
        parcalar = []
        trler = [i for i, o in enumerate(og) if o[0] in ("tr", "okunus", "misra", "beyit")]
        son_tr = trler[-1] if trler else None

        def tr_p(i, metin, sinif="tr"):
            ek = dn if (i == son_tr and not kaynak_kutuda) else ""
            return f'<p class="{sinif}">{self.ic(metin)}{ek}</p>'

        def okunus_p(i, metin, sinif="okunus"):
            ek = dn if (i == son_tr and not kaynak_kutuda) else ""  # tercümesi yoksa kaynak okunuşa bağlanır
            return f'<p class="{sinif}"><span class="etk">Okunuşu: </span>{self.ic(metin)}{ek}</p>'

        if tur == "ayet":
            ar, yazi = b.get("arapca") or ("", "qpc")
            sinif = "kuran" + ("" if yazi == "qpc" else " amq")
            parcalar.append(f'<p class="{sinif}" lang="ar" dir="rtl"><span class="ayr">﴿</span>{E(ar)}<span class="ayr">﴾</span></p>')
            for i, o in enumerate(og):
                if o[0] == "okunus":
                    parcalar.append(okunus_p(i, o[1], "okunus ayet-okunus"))
                elif o[0] == "tr":
                    metin = o[1]
                    if not metin.lstrip().startswith(('"', "“")):
                        metin = f"“{metin}”"
                    parcalar.append(tr_p(i, metin, "meal"))
            if kaynak_kutuda and b.get("atif"):
                ek = f', {E(b["meal_kaynak"])}' if b.get("meal_kaynak") else ""
                parcalar.append(f'<p class="kaynak">({E(b["atif"].goster(self.k.meta["yazim"]))}{ek})</p>')
            elif not og and dn:
                parcalar.append(f'<p class="meal">{dn}</p>')
            if self.k.meta.get("ayet_karekod") is True and b.get("atif") and b["kisim"] != "acilis":
                from . import karekod
                parcalar.append(self.karekod(karekod.ayet_adresi(b["atif"]), "Tilâvet"))
            return f'<div class="kutu ayet">{"".join(parcalar)}</div>'

        if b.get("baslik") and tur in ("soz", "dua", "kavram", "not", "uyari"):
            parcalar.append(f'<p class="kutu-baslik">{self.ic(b["baslik"])}</p>')
        elif tur in ("not", "uyari"):
            parcalar.append(f'<p class="kutu-baslik">{"Not" if tur == "not" else "Dikkat"}</p>')
        if tur == "siir":
            for i, o in enumerate(og):
                if o[0] == "beyit":
                    ar = all(kaynakmod.arapca_mi(x) for x in o[1])
                    yon = ' dir="rtl" lang="ar" class="beyit ar-beyit"' if ar else ' class="beyit"'
                    ek = dn if (i == son_tr and not kaynak_kutuda) else ""
                    parcalar.append(f'<table{yon}><tr><td class="m1">{self.ic(o[1][0])}</td><td class="m2">{self.ic(o[1][1])}{ek}</td></tr></table>')
                elif o[0] == "misra":
                    ar = kaynakmod.arapca_mi(o[1])
                    ek = dn if (i == son_tr and not kaynak_kutuda) else ""
                    if ar:
                        parcalar.append(f'<p class="misra ar-p" lang="ar" dir="rtl">{self.ic(o[1])}{ek}</p>')
                    else:
                        parcalar.append(f'<p class="misra">{self.ic(o[1])}{ek}</p>')
                elif o[0] == "bosluk":
                    parcalar.append('<p class="misra-bosluk">&#8203;</p>')
        else:
            for i, o in enumerate(og):
                if o[0] == "ar":
                    parcalar.append(f'<p class="ar-p" lang="ar" dir="rtl">{self.ic(o[1], self.SON_BAGLI)}</p>')
                elif o[0] == "okunus":
                    parcalar.append(okunus_p(i, o[1]))
                elif o[0] == "tr":
                    if tur == "dua" and any(x[0] == "okunus" for x in og):
                        metin = o[1]
                        ek = dn if (i == son_tr and not kaynak_kutuda) else ""
                        parcalar.append(f'<p class="tr"><span class="etk">Anlamı: </span>{self.ic(metin)}{ek}</p>')
                    else:
                        parcalar.append(tr_p(i, o[1]))
            if son_tr is None and dn and not kaynak_kutuda:
                parcalar[-1] = parcalar[-1].replace("</p>", dn + "</p>", 1) if parcalar else dn
        if kaynak_kutuda and b.get("kaynak"):
            parcalar.append(f'<p class="kaynak">— {self.ic(b["kaynak"])}</p>')
        return f'<div class="kutu {tur}">{"".join(parcalar)}</div>'

    # ---------- özel sayfalar ----------
    def ickapak(self):
        m = self.k.meta
        sag = " sag" if (self.k.acilis and self.k.meta["acilis_yeri"] == "ilk") else ""
        p = [f'<section class="ozel ickapak{sag}"><div class="dikey ust-hiza">']
        p.append(f'<h1 class="kitap-adi">{E(tipografi(m["baslik"]))}</h1>')
        if m["alt_baslik"]:
            p.append(f'<p class="alt-baslik">{E(tipografi(m["alt_baslik"]))}</p>')
        p.append('<p class="susleme">۞</p>')
        if m["yazar"]:
            p.append(f'<p class="yazar">{E(tipografi(m["yazar"]))}</p>')
        for et, an in (("Hazırlayan", "hazirlayan"), ("Çeviren", "cevirmen")):
            if m[an]:
                p.append(f'<p class="katki">{et}<br>{E(tipografi(m[an]))}</p>')
        p.append("</div>")
        if m["yayinevi"]:
            alt = " · ".join(x for x in (m["sehir"], str(m["yil"] or "")) if x)
            p.append(f'<p class="yayinevi">{E(m["yayinevi"])}{"<br><span>" + E(alt) + "</span>" if alt else ""}</p>')
        p.append("</section>")
        return "".join(p)

    def kunye(self):
        m = self.k.meta
        sat = []

        def ekle(et, v):
            if v:
                sat.append(f"<p>{E(et)}{': ' if et else ''}{E(str(v))}</p>")

        if m["yayinevi"]:
            sat.append(f'<p class="k-yayinevi">{E(m["yayinevi"])}{": " + E(str(m["yayin_no"])) if m["yayin_no"] else ""}</p>')
        if m["dizi"]:
            ekle("Dizi", m["dizi"])
        sat.append(f'<p class="k-ad">{E(tipografi(m["baslik"]))}</p>')
        if m["yazar"]:
            sat.append(f"<p>{E(tipografi(m['yazar']))}</p>")
        sat.append('<p class="k-bosluk"></p>')
        for et, an in (("Hazırlayan", "hazirlayan"), ("Çeviren", "cevirmen"), ("Editör", "editor"), ("Tashih", "tashih"),
                       ("Kapak Tasarımı", "kapak_tasarim"), ("Sayfa Düzeni", "sayfa_duzeni")):
            ekle(et, m[an])
        if self.k.meal_kullanildi:
            ekle("Âyet mealleri", self.k.meal_satiri())
        if self.k.okunus_kullanildi:
            ekle("Âyet okunuşları", OKUNUS[1])
        sat.append('<p class="k-bosluk"></p>')
        ekle("ISBN", m["isbn"])
        ekle("Yayıncı Sertifika No", m["sertifika"])
        baski = ", ".join(x for x in (m["baski"], " ".join(x for x in (m["sehir"], str(m["yil"] or "")) if x)) if x)
        ekle("", baski)
        if m["matbaa"]:
            ekle("Baskı ve Cilt", m["matbaa"] + (f" · Matbaa Sertifika No: {m['matbaa_sertifika']}" if m["matbaa_sertifika"] else ""))
        ek = m.get("kunye_ek") or []
        if isinstance(ek, str):
            ek = [ek]
        for x in ek:
            ekle("", x)
        sat.append('<p class="k-bosluk"></p>')
        if m["adres"]:
            ekle("", m["adres"])
        if m["iletisim"]:
            ekle("", m["iletisim"])
        telif = kaynakmod.telif_metni(m)
        if telif:
            sat.append(f'<p class="telif">{E(tipografi(telif))}</p>')
        return f'<section class="ozel kunye"><div class="dikey alt-hiza">{"".join(sat)}</div></section>'

    def besmele_sayfasi(self):
        ar = self.k.ayetler.get("1:1@1-4", ("\uFDFD", "amiri"))[0]
        return f'<section class="ozel besmele-s"><div class="dikey"><p class="besmele buyuk" lang="ar" dir="rtl">{E(ar)}</p></div></section>'

    def acilis_sayfasi(self):
        ic = "".join(self.blok(b) for b in self.k.bloklar if b["kisim"] == "acilis")
        sag = " sag" if self.k.meta["acilis_yeri"] != "ilk" else ""
        return f'<section class="ozel acilis{sag}"><div class="acilis-ic">{ic}</div></section>'

    def ithaf(self):
        return f'<section class="ozel ithaf"><div class="dikey ust3"><p>{self.ic(self.k.meta["ithaf"])}</p></div></section>'

    def icindekiler(self):
        sat = []
        konular = kaynakmod.konu_basliklari(self.k)
        for b in self.k.bloklar:
            kid = konular.get((b["kisim"], b["satir"])) if b["tur"] == "paralel" and b.get("tr_baslik") else None
            if kid:  # künyede icindekiler_konular: evet
                bas, son = re.fullmatch(r"(.*?)([^\s<>]*)", self.ic_duz(b["tr_baslik"]), re.S).groups()
                sat.append(f'<li class="t2 konu{" roma" if b["kisim"] == "on" else ""}"><a href="#{kid}">{bas}'
                           f'<span class="t-son" data-href="#{kid}">{son}</span></a></li>')
            if b["tur"] != "baslik" or b["seviye"] > 2 or not b["toc"]:
                continue
            sinif = f"t{b['seviye']}" + (" roma" if b["kisim"] == "on" else "")
            et = f'<span class="t-etiket">{E(tipografi(b["etiket"]))}</span><br>' if b.get("etiket") else ""
            sat.append(f'<li class="{sinif}"><a href="#{b["id"]}">{et}{self.ic_duz(b["metin"])}</a></li>')
        if self.k.lugat:
            sat.append(f'<li class="t1"><a href="#lugatce">{E(tipografi(self.k.meta["lugatce_baslik"]))}</a></li>')
        if self.dizin_var():
            sat.append('<li class="t1"><a href="#dizin">Dizin</a></li>')
        return f'<section class="icindekiler"><h1 class="ozel-baslik" id="icindekiler">İçindekiler</h1><ul>{"".join(sat)}</ul></section>'

    def ic_duz(self, metin):
        metin = satirmod.dizinsiz(metin)
        # içindekilerde dipnot ve dizin işareti olmaz
        return self.ic(re.sub(r"\[\^[^\]]+\]", "", metin).replace("{{", "").replace("}}", ""))

    def dizin_var(self):
        dz = self.k.meta.get("dizin")
        if dz is False:
            return False
        return any("{{" in (b.get("metin") or "") or any("{{" in (o[1] if isinstance(o[1], str) else "") for o in b.get("ogeler", []) if isinstance(o, tuple))
                   or any("{{" in o for o in b.get("ogeler", []) if isinstance(o, str)) for b in self.k.bloklar) \
            or any("{{" in p[1] for ps in self.k.dipnotlar.values() for p in ps)

    def dizin_listesi(self):
        """[(harf, [(anahtar, "3, 7"), …]), …] Türkçe alfabe sırasıyla."""
        out = []
        for key in sorted(self.dizin, key=tr_sira):
            ilk = buyuk_harf(key[:1]).replace("Â", "A").replace("Î", "İ").replace("Û", "U")
            if not out or out[-1][0] != ilk:
                out.append((ilk, []))
            if self.dizin_sayfalari:
                nums = []
                for aid in self.dizin[key]:
                    n = self.dizin_sayfalari.get(aid)
                    if n and n not in nums:
                        nums.append(n)
                sayfalar = ", ".join(nums)
            else:
                sayfalar = ", ".join("000" for _ in self.dizin[key][:3])
            out[-1][1].append((key, sayfalar))
        return out

    def lugatce_html(self):
        sat = []
        for harf, ogeler in kaynakmod.lugat_listesi(self.k):
            sat.append(f'<p class="dz-harf">{E(harf)}</p>')
            for kelime, anlam in ogeler:
                sat.append(f'<p class="lg-satir"><b>{E(tipografi(kelime))}</b>: {self.ic(anlam)}</p>')
        baslik = E(tipografi(self.k.meta["lugatce_baslik"]))
        return f'<section class="bolum son lugatce"><h1 id="lugatce">{baslik}</h1><div class="lg-kolon">{"".join(sat)}</div></section>'

    def dizin_html(self):
        sat = []
        for harf, ogeler in self.dizin_listesi():
            sat.append(f'<p class="dz-harf">{E(harf)}</p>')
            for key, sayfalar in ogeler:
                sat.append(f'<p class="dz-satir">{E(key)}<span class="dz-s">{E(sayfalar)}</span></p>')
        return f'<section class="bolum son dizin"><h1 id="dizin">Dizin</h1><div class="dz-kolon">{"".join(sat)}</div></section>'

    # ---------- belge ----------
    def belge(self):
        m = self.k.meta
        g = []
        if self.k.acilis and m["acilis_yeri"] == "ilk":
            g.append(self.acilis_sayfasi())
        g.append(self.ickapak())
        g.append(self.kunye())
        if self.k.acilis and m["acilis_yeri"] != "ilk":
            g.append(self.acilis_sayfasi())
        if m["besmele_sayfasi"] and not self.k.acilis:
            g.append(self.besmele_sayfasi())
        if m["ithaf"]:
            g.append(self.ithaf())
        if m["icindekiler"]:
            g.append(self.icindekiler())
        ilk_metin = True
        for bol in kaynakmod.bolumler(self.k):
            kisim = bol["kisim"]
            sinif = ["bolum", kisim]
            if kisim == "metin" and ilk_metin:
                sinif.append("ilk")
                ilk_metin = False
            ic = []
            bb = bol["baslik"]
            if bb:
                et = f'<p class="b-etiket">{E(tipografi(bb["etiket"]))}</p>' if bb["etiket"] else ""
                ic.append(f'<header class="bolum-bas">{et}{self.baslik(bb)}<p class="b-sus">۞</p></header>')
            else:
                sinif.append("basliksiz")
            for tur, x in paralelmod.kosular(bol["bloklar"]):
                if tur == "kosu":
                    ic.append(paralelmod.kosu_html(self, x, getattr(self.k, "paralel_plan", {}) or {}))
                else:
                    ic.append(self.blok(x))
            g.append(f'<section class="{" ".join(sinif)}">{"".join(ic)}</section>')
        if self.k.lugat:
            g.append(self.lugatce_html())
        if self.dizin_var():
            g.append(self.dizin_html())
        for i in range(self.bos_sayfa):
            g.append(f'<section class="ozel bos-ek" id="__bos{i}">&#8203;</section>')
        return g

    def css(self):
        d = self.d
        m = self.k.meta
        renkli = str(m.get("renk", "siyah")).lower() == "renkli"
        vurgu = m.get("vurgu_rengi") or "#1F4E5F" if renkli else "#000000"
        zemin = "#F4F1EA" if renkli else "#F2F2F2"
        cizgi = vurgu if renkli else "#555555"
        kitap_adi = tipografi(m["baslik"]).replace('"', '\\"')
        ust_aktif = m.get("ust_baslik", True)
        ust_sol = f'content: "{kitap_adi}";' if ust_aktif else "content: none;"
        ust_sag = "content: string(bolum);" if ust_aktif else "content: none;"
        tasma = f"bleed: {d.tasma}mm;" if d.tasma else ""
        isaret = "marks: crop;" if (m.get("kesim_isareti") and d.tasma) else ""
        sag = "right" if m.get("bolum_sag_sayfa", True) else "page"
        dn_reset = {"bolum": "section.bolum { counter-reset: footnote; }", "sayfa": "", "surekli": ""}.get(str(m.get("dipnot_numara")), "")
        dn_sayfa = " footnote" if str(m.get("dipnot_numara")) == "sayfa" else ""  # dipnot.py çalıştırır
        qpc = f'@font-face {{ font-family: "QPC Hafs"; src: url("{_url(self.yt.qpc)}"); }}' if self.yt.qpc else ""
        kuran_aile = '"QPC Hafs", "Amiri Quran"' if self.yt.qpc else '"Amiri Quran"'
        sablon = (SKILL / "assets" / "kitap.css").read_text(encoding="utf-8")
        degiskenler = {
            "GEN": f"{d.gen}mm", "YUK": f"{d.yuk}mm", "UST": f"{d.ust}mm", "ALT": f"{d.alt}mm", "IC": f"{d.ic}mm",
            "DIS": f"{d.dis}mm", "TASMA": tasma, "ISARET": isaret, "PUNTO": f"{d.punto}pt", "SATIR": str(d.satir),
            "METIN_AILE": f'"{self.yt.metin}"', "KURAN_AILE": kuran_aile, "VURGU": vurgu, "ZEMIN": zemin, "CIZGI": cizgi,
            "UST_SOL": ust_sol, "UST_SAG": ust_sag, "SAG": sag, "DN_RESET": dn_reset, "DN_SAYFA": f"counter-reset:{dn_sayfa};" if dn_sayfa else "", "DN_ILK": dn_sayfa,
            "DN_YER": "line" if m.get("dipnot_ayni_sayfada") else "auto",
            "ICERIK_YUK": f"{d.icerik_yuk - 2:.1f}mm", "BOLUM_UST": f"{d.icerik_yuk * 0.16:.1f}mm",
            "AMIRI": _url(self.yt.amiri["Regular"]), "AMIRI_B": _url(self.yt.amiri["Bold"]), "AMIRI_Q": _url(self.yt.amiri_quran),
            "QPC": qpc,
        }
        for a, v in degiskenler.items():
            sablon = sablon.replace("{{" + a + "}}", v)
        return sablon + self.yt.arapca_css(_url)

    def html(self):
        govde = dipnot_ayir(son_soz("\n".join(self.belge())))
        m = self.k.meta
        filigran = '<div class="taslak-filigran">TASLAK</div>' if getattr(self.k, "taslak", False) else ""
        return (f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><title>{E(m["baslik"])}</title>'
                f'<meta name="author" content="{E(m["yazar"] or m["hazirlayan"] or "")}">'
                f'<meta name="description" content="{E(m["alt_baslik"] or "")}">'
                f'<style>{self.css()}</style></head><body>{filigran}{govde}</body></html>')


def _sayfa_etiketleri(belge):
    """Her fiziksel sayfanın basılı numarası (Romen ön kısım, sonra 1'den)."""
    ilk_metin = None
    for i, s in enumerate(belge.pages):
        if any(a.startswith("__ana_baslangic") for a in s.anchors):
            ilk_metin = i
            break
    return ilk_metin


def uret(k, cikti: Path, html_kaydet=True):
    uyari = dipnotmod.duzelt()
    asil = k.bloklar  # iki dilli düzen uzun çiftleri yalnız PDF için parçalara böler; öteki biçimler asıl blokları görür
    numara = k.meta.get("dipnot_numara")
    if uyari and numara == "sayfa":  # numarayı sayfa başında 1'e döndüren de o düzeltmedir
        k.meta["dipnot_numara"] = "bolum"
    try:
        bilgi = _uret(k, cikti, html_kaydet)
    finally:
        k.bloklar, k.meta["dipnot_numara"] = asil, numara
    if uyari:
        bilgi["notlar"].insert(0, uyari)
        if numara == "sayfa":
            bilgi["notlar"].insert(1, "künyedeki 'dipnot_numara: sayfa' bu yüzden uygulanamadı: PDF'te dipnot numarası her bölümde 1'den başlıyor")
    return bilgi


def _uret(k, cikti: Path, html_kaydet=True):
    import weasyprint

    hecelemeyi_kaydet()
    yaslamayi_duzelt()
    yt = YaziTipleri(str(k.meta.get("yazi_tipi") or "Gentium Book Plus"), k.meta.get("arapca_yazi_tipi"))
    d = Duzen(k.meta)
    notlar = list(yt.notlar)

    def render(yazar):
        h = yazar.html()
        h = h.replace('<section class="bolum metin ilk', '<section id="__ana_baslangic" class="bolum metin ilk', 1)
        return h, weasyprint.HTML(string=h, base_url=str(k.klasor)).render()

    k.paralel_plan = {}
    olcum = paralelmod.olc(k, yt, d)
    if olcum and paralelmod.bol(k, d, olcum):
        olcum = paralelmod.olc(k, yt, d)
    carpan = {}
    if olcum:
        k.paralel_plan, pnot = paralelmod.planla(k, d, olcum, carpan)
    y1 = HtmlYazar(k, yt, d)
    h, belge = render(y1)
    if olcum:
        for _ in range(5):  # karşılıklı hiza bozulduysa o koşuyu daha sıkı yerleştirip yeniden diz
            bozuk = paralelmod.denetle(k, belge, k.paralel_plan)
            if not bozuk:
                break
            if paralelmod.bol(k, d, olcum, 0.97, bozuk):  # kıl payı sığar görünen çift taştı: paragraf paragraf böl
                olcum = paralelmod.olc(k, yt, d)
            else:
                for key in bozuk:
                    carpan[key] = carpan.get(key, 0.97) - 0.08
            k.paralel_plan, pnot = paralelmod.planla(k, d, olcum, carpan)
            y1 = HtmlYazar(k, yt, d)
            h, belge = render(y1)
        else:
            notlar.append("iki dilli koşulardan birinde karşılıklı hiza sağlanamadı; uzun paralel kutuları bölün")
        notlar.extend(pnot)
        acilim = sum(len(v) for v in k.paralel_plan.values())
        notlar.append(f"iki dilli düzen: {sum(1 for b in k.bloklar if b['tur'] == 'paralel' and b.get('parca', 1) == 1)} çift, {acilim} karşılıklı açılım "
                      f"({paralelmod.sira_metni(k)})")
        notlar.extend(izah_bosluklari(k, belge))
    gerek_ikinci = bool(y1.dizin)
    forma = d.forma
    if gerek_ikinci:
        ana = None
        konum = {}
        for i, s in enumerate(belge.pages):
            for a in s.anchors:
                konum.setdefault(a, i)
        ana = konum.get("__ana_baslangic")
        etiket = {}
        for aid, i in konum.items():
            if aid.startswith("dz"):
                etiket[aid] = str(i - ana + 1) if (ana is not None and i >= ana) else _roma(i + 1)
        y2 = HtmlYazar(k, yt, d, dizin_sayfalari=etiket)
        h, belge = render(y2)
        y1 = y2
    toplam = onceki = len(belge.pages)
    while forma > 1 and toplam % forma:
        # Kitabın sonundan kayan dipnotlar boş sayfaların başına yerleşir; sayı bu yüzden ilk eklemede tutmazsa ikincide tutar.
        metin_sonu = next((i for i, s in enumerate(belge.pages) if "__bos0" in s.anchors), toplam)
        y3 = HtmlYazar(k, yt, d, dizin_sayfalari=y1.dizin_sayfalari, bos_sayfa=toplam + forma - toplam % forma - metin_sonu)
        h, belge = render(y3)
        toplam = len(belge.pages)
    if toplam > onceki and forma > 2:
        notlar.append(f"{d.cilt['ad']}: sayfa sayısı {forma} ile tam bölünecek şekilde sona {toplam - onceki} boş sayfa eklendi.")
    cikti.parent.mkdir(parents=True, exist_ok=True)
    belge.write_pdf(str(cikti))
    if html_kaydet:
        (cikti.parent / ".ara").mkdir(exist_ok=True)
        (cikti.parent / ".ara" / (cikti.stem + ".html")).write_text(h, encoding="utf-8")
    ana_i = None
    for i, s in enumerate(belge.pages):
        if "__ana_baslangic" in s.anchors and ana_i is None:
            ana_i = i
    bolum_sayfalari = {}
    for i, s in enumerate(belge.pages):
        for a in s.anchors:
            if (a.startswith("b") and a[1:].isdigit()) or a.startswith("konu-"):
                bolum_sayfalari.setdefault(a, i + 1)
    return {"sayfa": toplam, "notlar": notlar, "ana_baslangic": (ana_i + 1) if ana_i is not None else None,
            "yazi_tipi": yt.metin, "arapca_yazi_tipi": yt.arapca, "duzen": d, "bolum_sayfalari": bolum_sayfalari,
            "dizin": y1.dizin_listesi() if y1.dizin_sayfalari else [],
            "dizin_sayfa": next((i + 1 for i, s in enumerate(belge.pages) if "dizin" in s.anchors), None),
            "lugat_sayfa": next((i + 1 for i, s in enumerate(belge.pages) if "lugatce" in s.anchors), None),
            "dipnotlar": dipnotmod.dokum(belge, str(k.meta.get("dipnot_numara")))}


def _roma(n):
    deg = [(1000, "m"), (900, "cm"), (500, "d"), (400, "cd"), (100, "c"), (90, "xc"), (50, "l"), (40, "xl"), (10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")]
    s = ""
    for v, r in deg:
        while n >= v:
            s += r
            n -= v
    return s
