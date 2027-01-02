# -*- coding: utf-8 -*-
"""Arapça bir sözü sayfanın metninde bulur; aynen geçmiyorsa aradaki farkı kelime kelime söyler (ik/mukabele.py kullanır).

Karşılaştırma harf harftir. Noktalama ve boşluk sayılmaz; hareke ancak iki tarafta da yazılıysa karşılaştırılır. Müellifin metnine
sonradan konan âyet yeri [البقرة: ٥] ile yazma nüshanın varak işareti [١٢٣/ب] de sayılmaz.

    bul      söz sayfada aynen ya da yalnız yazım farkıyla geçiyor mu; birkaç yerdeyse hangisi
    hizala   aynen geçmiyorsa sayfadaki en yakın yeri, kelime farkları ve her farkın türü
    cevre    sözün hemen önündeki olumsuzluk, hemen ardındaki istisna, şart ya da kayıt: alıntıya alınmazsa anlam değişir
"""
import re
import unicodedata
from bisect import bisect
from collections import defaultdict
from dataclasses import dataclass, replace
from difflib import SequenceMatcher
from functools import cached_property, lru_cache
from typing import NamedTuple

from .samile import RAKAM
from .tahlil import HAREKE
from .veri import SURE_OTEKI_ADLARI, SURELER_AR

# Tek harfle yazılan saygı ifadeleri (Unicode adlarından); ﷺ ve ﷻ gibi ötekileri NFKC açar.
ACILIM = {"\uFD40": "رحمه الله", "\uFD41": "رضي الله عنه", "\uFD42": "رضي الله عنها", "\uFD43": "رضي الله عنهم",
          "\uFD44": "رضي الله عنهما", "\uFD45": "رضي الله عنهن", "\uFD46": "صلى الله عليه وآله", "\uFD47": "عليه السلام",
          "\uFD48": "عليهم السلام", "\uFD49": "عليهما السلام", "\uFD4A": "عليه الصلاة والسلام", "\uFD4B": "قدس سره",
          "\uFD4C": "صلى الله عليه وآله وسلم", "\uFD4D": "عليها السلام", "\uFD4E": "تبارك وتعالى", "\uFD4F": "رحمهم الله",
          "\uFDCF": "سلامه علينا", "\uFDFD": "بسم الله الرحمن الرحيم", "\uFDFE": "سبحانه وتعالى", "\uFDFF": "عز وجل"}
AYNI = str.maketrans("ٱکیھہەۃ", "اكيهههة")            # aynı harfin başka kodları
GEVSEK = str.maketrans("أإآؤئىة", "اااوييه", "ء")    # yazım farkı sayılan harfler
HEMZE = str.maketrans("أإآؤئىة", "ءءءءءيه")          # hemzenin yazıldığı harf fark etmez, kelimedeki yeri fark eder
SINIR, SAYGILI = "\uE000", "\uE001"                  # metinde geçmeyen iki im: bağlanmamış sayfa, kelime dizisinde saygı ifadesi

_H = "\u0621-\u063A\u0641-\u064A\u0671\u067E\u0686\u0698\u06A9\u06AF\u06BE\u06C1\u06C3\u06CC\u06D5\uFB50-\uFD3D\uFE70-\uFEFC"
_R = "[٠-٩۰-۹0-9]"
HARF = re.compile(f"[{_H}\uFD40-\uFDFF{SINIR}]")
KELIME_ICI = re.compile(rf"[{_H}\u200C\u200D]|{HAREKE.pattern}")
KELIME = re.compile(rf"[\uFD40-\uFDFF{SINIR}]|(?:{KELIME_ICI.pattern})+")  # saygı işareti (﵀) bitişik yazılsa da ayrı kelimedir
_SOZ = r"(?:[^\W\d_]|[\u064B-\u0652\u0670])+"        # harekeli ya da harekesiz bir kelime
EK_ISARET = re.compile(rf"[\[(]\s*(?:({_SOZ}(?:\s+{_SOZ}){{0,2}})\s*[:/،,]?\s*(?:(?:الآيات|الآية|آية)\s*:?\s*)?{_R}+(?:\s*[-–،,و]\s*{_R}+)*"
                       rf"|(?:[قل]\s*)?{_R}+\s*/\s*[أابوظ])\s*[\])]")
_LATIN = "A-Za-zÇĞİÖŞÜçğıöşüâîû"
NOT = re.compile(rf"\[[^\[\]]*[{_LATIN}][^\[\]]*\]|\[\s*\d+\s*:[^\[\]]*\]"             # alıntıya düşülen not: [neşirde böyle], (s. 12)
                 rf"|\((?=[^()]*[{_LATIN}])[^(){_H}]*\)")
ATLAMA = re.compile(r"[\[(]?\s*(?:…|\.{3,})\s*[\])]?")
NOKTALAMA = re.compile(r"[.،,؛:؟!«»{}\n-]")
CUMLE_SONU = re.compile(rf"[.؟!\n\f{SINIR}]")

_O = "(?:ه|ها|هما|هم|هن)"
SAYGI_SOZU = re.compile(r"(?<!\S)(?:%s)(?!\S)" % "|".join((  # hemzesiz ve ى'siz yazımla; aradaki boşluk olmayabilir
    f"رحم(?:{_O} الله|ة الله علي{_O})(?: تعالي)?", f"رضي الله(?: تعالي)? عن{_O}", f"رضوان الله(?: تعالي)? علي{_O}(?: اجمعين)?",
    f"صلوات الله(?: تعالي)?(?: وسلامه)? علي{_O}(?: اجمعين)?", "سلامه علينا",
    f"علي{_O}(?: الصلاة و| )السلام", "صلي الله(?: تعالي)? عليه(?: وعلي اله| واله)?(?: وصحبه)?(?: وسلم)?(?: تسليما)?",
    "كرم الله(?: تعالي)? وجهه", "قدس(?: الله)? (?:سره|روحه)", "(?:تبارك و|سبحانه و|)تعالي", "سبحانه", "عز وجل",
    "جل (?:جلاله|وعلا|وعز|ثناوه|ذكره)")).replace(" ", " ?"))
YUMUSAK = str.maketrans("أإآؤئى", "اااويي", "ء")     # رحمة الله (Allah'ın rahmeti) saygı ifadesi sanılmasın: ة durur


def _hemzesizle(kume):
    """Hemzesi hiç yazılmamış da olabilir: الا, اذا"""
    return kume | {re.sub("[أإآ]", "ا", x) for x in kume}


# Alıntının dışında kalınca anlamı değiştiren kelimeler. Önde: olumsuzluk, şart, "ancak / belki / sanki", sözü bir kısma veren (أكثر …)
ONDEKI = _hemzesizle(set("لا ليس ليست لست لسنا لستم لسن ليسا ليسوا لم لن ما غير بغير إلا دون بدون سوى بلا لولا ألا أليس ألم لئلا كيلا لكيلا هل إذا لو متى "
             "إنما أنما ربما لعل لعله كأن كأنه بعض أكثر جمهور معظم غالب".split()))
# Ardında: istisna, şart, sözü bir hâle ya da bir görüşe bağlayan
ISTISNA = _hemzesizle({"إلا"})
ARDINDAKI = _hemzesizle({*"إلا غير سوى دون عدا خلا بخلاف لكن ولكن إذا حتى بشرط لو لولا متى عند".split(), "ما لم", "ما دام", "ما دامت", "ما عدا", "ما خلا",
             "إن كان", "إن كانت", "إن كانوا", "إن لم", "إن شاء", "في قول", "على قول", "على مذهب", "في رواية"})
IKI_HARFLI = _hemzesizle(set("قد هو هي هم من عن في ما لا لم لن إن أن أو أم بل لو كل ذا له لك لي به بك بي كم مع هل إذ أي كي".split()))

SAYGI_F, YAZIM_F, HAREKE_F = "saygı ifadesi farkı", "yazım farkı", "hareke farkı"
YINELEME_F, GECIS_F = "sayfada art arda iki kez yazılmış, alıntıda bir kez", "sayfa geçişinde araya giren başka metin"


# ---------------------------------------------------------------- harfler ve kelimeler

def ortulu(s):
    """Âyet yerleri ve varak işaretleri boşlukla örtülmüş metin; yerler kaymaz."""
    return EK_ISARET.sub(lambda m: " " * len(m[0]) if m[1] is None or re.sub("^سوره", "", gevsek(m[1])) in SURELER else m[0], s)


@lru_cache(None)
def _ac(c):
    return HAREKE.sub("", (ACILIM.get(c) or unicodedata.normalize("NFKC", c)).replace(" ", "")).translate(AYNI)


def harfler(s):
    """→ (harfler, yerler): yalnız Arap harfleri; yerler[i], i. harfin s içindeki yeridir."""
    h, y = [], []
    for m in HARF.finditer(ortulu(s)):
        for x in _ac(m[0]):
            h.append(x)
            y.append(m.start())
    return "".join(h), y


@lru_cache(1 << 16)  # aynı kelimeler sayfa sayfa yinelenir
def sade(s):
    return harfler(s)[0]


def gevsek(s):
    """Hemze, ى/ي ve ة/ه farkı kaldırılmış harfler."""
    return sade(s).translate(GEVSEK)


SURELER = {gevsek(x) for x in SURELER_AR + SURE_OTEKI_ADLARI}


def sayilar(s):
    return [n.translate(RAKAM) for n in re.findall(f"{_R}+", ortulu(s))]


def ayni_yazim(x, z):
    """İki söz yalnız yazımda mı ayrılıyor: hemze (مسألة / مسئلة), ى/ي, ة/ه? (إن / أن de böyle görünür: kelimeler gösterilir.)"""
    a, b = sade(x), sade(z)
    return a.translate(GEVSEK) == b.translate(GEVSEK) or a.translate(HEMZE) == b.translate(HEMZE)


def biri(yazi, kume):
    """Kelime (ya da iki kelime) harekesiz hâliyle kümedekilerden biri mi?"""
    return " ".join(map(sade, yazi.split())) in kume


class Kelime(NamedTuple):
    yazi: str   # yazıldığı gibi
    harf: str   # gevşek harfleri; saygı ifadesi SAYGILI, bağlanmamış sayfa SINIR
    bas: int
    son: int


def kelimeler(s):
    """Metnin kelimeleri. Saygı ifadesi (رحمه الله, ﵀) tek kelime sayılır."""
    k = [Kelime(m[0], h, m.start(), m.end()) for m in KELIME.finditer(ortulu(s)) if (h := gevsek(m[0]))]
    sira, dizi = {}, ""
    for i, x in enumerate(k):
        sira[len(dizi)] = i
        dizi += sade(x.yazi).translate(YUMUSAK) + " "
    out, son = [], 0
    for m in SAYGI_SOZU.finditer(dizi):
        i, j = sira[m.start()], sira.get(m.end() + 1, len(k))
        out += [*k[son:i], Kelime(" ".join(x.yazi for x in k[i:j]), SAYGILI, k[i].bas, k[j - 1].son)]
        son = j
    return out + k[son:]


def temiz(s):
    """Defterdeki ya da kitaptaki alıntı → karşılaştırılacak hâli (Türkçe köşeli not atılmış). Liste, parçaları olan alıntıdır."""
    s = " … ".join(map(str, s)) if isinstance(s, (list, tuple)) else str(s)
    return NOT.sub(" ", unicodedata.normalize("NFC", s))


def parcalar(alinti):
    return [p.strip() for p in ATLAMA.split(temiz(alinti)) if gevsek(p)]


# ---------------------------------------------------------------- sayfa

def _tam_kelime(s, bas, son):
    """s[bas:son + 1] dilimini içinde durduğu kelimelere tamamlar → (ilk, son harfin yeri)"""
    while bas and KELIME_ICI.match(s[bas - 1]):
        bas -= 1
    while son + 1 < len(s) and KELIME_ICI.match(s[son + 1]):
        son += 1
    return bas, son


def gectigi_yerler(soz, s):
    """Sözün s içinde tam kelimelerle geçtiği yerler: [(baş, son)]"""
    (h, y), aranan, i, out = harfler(s), sade(soz), -1, []
    while (i := h.find(aranan, i + 1)) >= 0:
        bas, son = _tam_kelime(s, y[i], y[i + len(aranan) - 1])
        if sade(s[bas:son + 1]) == aranan:
            out.append((bas, son + 1))
    return out


def duzeltilmis(sayfa, bas, son, dogru):
    """Dizgi hatası düzeltilmiş sayfa: govde[bas:son] yerine doğrusu konur, ardındaki sayfa işaretleri kayar."""
    fark = len(dogru) - (son - bas)
    return replace(sayfa, govde=sayfa.govde[:bas] + dogru + sayfa.govde[son:], ic=[(n + fark * (n >= son), no) for n, no in sayfa.ic])


class Metin:
    """Bağlanan sayfaların gövdesi (ya da dipnotu) kitap sırasıyla tek parça hâlinde. Ardışık olmayan iki sayfanın arasına SINIR
    konur, söz onu aşamaz. Sayfalar \\f ile, paragraflar \\n ile ayrılır.

    duzelt: Şâmile'nin dizgi hataları [(yanlış, doğru)]. Yanlış yazı bu sayfalarda tam bir kez geçiyorsa düzeltilir; self.gecen her
    birinin kaç kez geçtiğidir."""

    def __init__(self, sayfalar, alan="govde", duzelt=()):
        self.ham, self.bas, self.gecen, once = "", [], [], None  # bas: [(ham içindeki yer, Sayfa)]
        sira = {s.kitap: i for i, s in reversed(list(enumerate(sayfalar)))}
        sayfalar = sorted({s.url if s.no else id(s): s for s in sayfalar}.values(), key=lambda s: (sira[s.kitap], s.no))
        for yanlis, dogru in duzelt:
            yerler = [(i, *y) for i, s in enumerate(sayfalar) for y in gectigi_yerler(yanlis, s.govde)]
            self.gecen.append(len(yerler))
            if len(yerler) == 1:
                i, bas, son = yerler[0]
                sayfalar[i] = duzeltilmis(sayfalar[i], bas, son, dogru)
        for s in sayfalar:
            if once and (s.kitap, s.no) != (once.kitap, once.no + 1):
                self.ham += SINIR + "\n"
            self.bas.append((len(self.ham), s))
            self.ham += getattr(s, alan) + "\f"
            once = s
        self.harf, self.yer = harfler(self.ham)
        self.gevsek, self.gyer = self.harf.translate(GEVSEK), [y for h, y in zip(self.harf, self.yer) if h != "ء"]

    @property
    def sayfalar(self):
        return [s for _, s in self.bas]

    @cached_property
    def kelimeler(self):
        return kelimeler(self.ham)

    def nerede(self, yer):
        """ham içindeki yer → (Şâmile sayfası, basılı sayfa numarası); sayfa ortasındaki ⦗…⦘ işaretleri hesaba katılır."""
        bas, s = next((b, s) for b, s in reversed(self.bas) if b <= yer)
        return s, next((n for y, n in reversed(s.ic) if y <= yer - bas), s.basili)

    def acik_uclar(self, y):
        """Söz sayfanın ilk ya da son kelimesine değiyor, komşu sayfa da bağlanmamışsa komşunun adresi → (önceki, sonraki)"""
        bagli, ilk, son = {(s.kitap, s.no) for s in self.sayfalar}, self.nerede(y.bas)[0], self.nerede(y.son)[0]
        bas, sonu = max(b for b, _ in self.bas if b <= y.bas), self.ham.index("\f", y.son)
        onceki = (ilk.kitap, ilk.no - 1) if ilk.no > 1 and not HARF.search(self.ham, bas, _tam_kelime(self.ham, y.bas, y.bas)[0]) else None
        sonraki = (son.kitap, son.no + 1) if son.no and not HARF.search(self.ham, _tam_kelime(self.ham, y.son, y.son)[1] + 1, sonu) else None
        return tuple(a if a not in bagli else None for a in (onceki, sonraki))

    def sayfa_basi(self, bas, son):
        """ham[bas:son] bir sayfanın tam başında başlayıp satır sonunda bitiyor mu? (Ardında sözün devamı durur.)"""
        b = max(b for b, _ in self.bas if b <= bas)
        return not sade(self.ham[b:bas]) and bool(re.search(r"[\n\f]", self.ham[son:HARF.search(self.ham, son).start()]))


# ---------------------------------------------------------------- arama

class Yer(NamedTuple):
    """Sözün sayfada bulunduğu yer: Metin.ham içindeki ilk ve son harf. gevsek: yazım farkıyla bulunmuştur."""
    bas: int
    son: int
    gevsek: bool = False


def _adaylar(soz, m):
    """Sözün sayfada geçtiği bütün yerler: harf harf ve (aynı yerler yeniden) yazım farkı sayılmadan. Tek işaret (ﷺ) birkaç harfe
    açılır; açılımın ortasından başlayan ya da orada biten yer söz değildir («ﷺ كانت» içinde «لم كانت» yoktur)."""
    for harf, yer, aranan, gev in ((m.harf, m.yer, sade(soz), False), (m.gevsek, m.gyer, gevsek(soz), True)):
        i = -1
        while (i := harf.find(aranan, i + 1)) >= 0:
            son = i + len(aranan)
            if not (i and yer[i - 1] == yer[i] or son < len(yer) and yer[son - 1] == yer[son]):
                yield Yer(yer[i], yer[son - 1], gev)


def bul(soz, m, tercih=None):
    """Söz sayfada geçiyorsa Yer, geçmiyorsa None. Birkaç yerdeyse tam kelimelerle, aynı yazımla, aynı sayılarla geçen seçilir;
    bunlar eşitse tercih(yer) en küçük olan."""
    return min(_adaylar(soz, m), default=None, key=lambda y: (
        bool(ortasindan(m, y)), y.gevsek, sayi_farki(soz, m, esler(soz, m, y)) != ([], []), *(tercih(y) if tercih else ()), y.bas))


def ortasindan(m, y):
    """Söz kelimenin ortasından başlıyor ya da bitiyorsa sayfadaki tam kelimeler. Baştaki و ve ف düşebilir; geriye iki harf kalıyorsa
    ancak bilinen bir kelimeyse: ورد kelimesinden kalan رد başka sözdür."""
    (bas, ilk), son = _tam_kelime(m.ham, y.bas, y.bas), _tam_kelime(m.ham, y.son, y.son)[1]
    onu, ilk = sade(m.ham[bas:y.bas]), m.ham[y.bas:ilk + 1]
    kesik = [onu.strip("وف") or onu and len(sade(ilk)) == 2 and not biri(ilk, IKI_HARFLI), sade(m.ham[y.son + 1:son + 1])]
    k = kelimeler(m.ham[bas:son + 1]) if any(kesik) else []
    return [x.yazi for x, var in zip(k[:1] + k[-1:], kesik) if var]


def ayri_cumle(m, y, oteki):
    """Parça, alıntının öbür parçalarından cümle sonuyla ayrılıyor, kendisi de başlı başına bir cümle ya da satır değil mi?"""
    arasi = [m.ham[a.son + 1:b.bas] for z in oteki for a, b in [sorted((y, z))]]
    onu, ardi = CUMLE_SONU.split(m.ham[:y.bas])[-1], CUMLE_SONU.split(m.ham[y.son + 1:], maxsplit=1)[0]
    return bool(arasi) and all(map(CUMLE_SONU.search, arasi)) and bool(sade(onu) or sade(ardi))


def sayi_farki(soz, m, ciftler):
    """ciftler: sözün kelimeleri ve sayfadaki karşılıkları (esler). → (sözde olup sayfada aynı iki kelimenin arasında olmayan sayılar,
    sayfada olup sözde olmayanlar). Sayfadaki ayraçlı, tek haneli ya da satır başındaki sayı dipnot ya da madde numarası olabilir: sorulmaz."""
    bas, son, ham = ciftler[0][1].bas, ciftler[-1][1].son, m.ham
    kay, sonu = bas, son
    while kay and not HARF.match(ham[kay - 1]):
        kay -= 1
    while sonu < len(ham) and not HARF.match(ham[sonu]):
        sonu += 1

    def arada(metin, kay, uclar):
        """{sayının ardında durduğu kelimenin sırası: [(sayı, dipnot numarası olamaz)]}"""
        out = defaultdict(list)
        for n in re.finditer(f"{_R}+", ortulu(metin)):
            ciplak = len(n[0]) > 1 and metin[n.start() - 1:n.start()] not in tuple("([{«/\n\f") and metin[n.end():n.end() + 1] not in tuple(")]}»/")
            out[bisect(uclar, kay + n.start())].append((n[0].translate(RAKAM), ciplak and bas < kay + n.start() < son))
        return out
    sozde, sayfada = arada(soz, 0, [x.bas for x, _ in ciftler]), arada(ham[kay:sonu], kay, [z.bas for _, z in ciftler])
    eksik, fazla = [], []
    for sira in range(len(ciftler) + 1):
        kalan = sorted(sayfada[sira], key=lambda n: not n[1])
        for n, _ in sozde[sira]:
            es = next((x for x in kalan if x[0] == n), None)
            kalan.remove(es) if es else eksik.append(n)
        fazla += [n for n, ciplak in kalan if ciplak]
    return eksik, fazla


def ust_numara(m, yer):
    """Sözün üstündeki en yakın numaralı satırın numarası: "١ - (٨) حدثني زهير" → 8; yoksa None"""
    for satir in reversed(re.split(r"[\n\f]", m.ham[:yer].rpartition(SINIR)[2])):
        ilk = HARF.search(satir)
        if n := sayilar(satir[:ilk.start()] if ilk else satir):
            return int(n[-1])
    return None


def cevre(m, y, yerler=(), onceki="", sonraki=""):
    """→ (sözün hemen önündeki olumsuzluk, şart ya da «قيل»; hemen ardında başlayan istisna, şart ya da kayıt); yoksa "". Araya cümle
    sonu girmişse bakılmaz; «إلا» cümle sonundan sonra da sorulur. yerler: alıntının bulunan parçaları; onlardan birinde duran kelime
    sorulmaz. onceki, sonraki: sözün değdiği sayfa sınırının ötesi, o sayfa bağlanmamışsa."""
    bas, son = _tam_kelime(m.ham, y.bas, y.son)
    onu, ardi = max(0, bas - 60), son + 1
    once, sonra = m.ham[onu:bas], m.ham[ardi:ardi + 120]
    if onceki:
        once = onceki[-60:] + " "
    if sonraki:
        sonra = m.ham[ardi:m.ham.index("\f", y.son)] + " " + sonraki[:120]
    alintida = lambda k, kay: any(z.bas < kay + k.son and kay + k.bas <= z.son for z in yerler)  # noqa: E731
    sozler = lambda x: [k for k in kelimeler(x) if k.harf != SAYGILI]  # noqa: E731
    olumsuz = kosul = ""
    if k := sozler(once)[-1:]:
        k, ara = k[0], once[k[0].son:]
        govde = re.sub("^(?:أ?ف|و)(?=..)", "", sade(k.yazi))
        var = biri(govde, ONDEKI) and not NOKTALAMA.search(ara) or govde == "قيل" and not CUMLE_SONU.search(ara)
        olumsuz = k.yazi if var and (onceki or not alintida(k, onu)) else ""
    if k := sozler(sonra):
        ara, k = sonra[:k[0].bas], kelimeler(NOKTALAMA.split(sonra[k[0].bas:])[0])[:3]
        virgul = not re.search("[^،,]", "".join(NOKTALAMA.findall(ara)))
        var = biri(k[0].yazi, ISTISNA) or virgul and any(biri(" ".join(x.yazi for x in k[:n]), ARDINDAKI) for n in (1, 2))
        kosul = " ".join(x.yazi for x in k) if var and (sonraki or not alintida(k[0], ardi + len(ara))) else ""
    return olumsuz, kosul


# ---------------------------------------------------------------- fark

class Fark(NamedTuple):
    tur: str       # SAYGI_F, YAZIM_F, …; boşsa söz başkadır
    sozde: list    # [Kelime]
    sayfada: list


@dataclass
class Hiza:
    oran: float    # sözün kelimelerinden sayfada karşılığı bulunanların oranı
    yer: Yer
    farklar: list
    esler: list    # [(sözdeki kelime, sayfadaki karşılığı)]


def esler(soz, m, y):
    """Yerinde bulunan sözün kelimeleri ve sayfadaki karşılıkları (yerleri m.ham içinde). Boşluğu farklı konmuş yerde, iki tarafın harf
    sayısı tutana kadar kelimeler birleşir: عبدالله / عبد الله."""
    son = y.son + 1
    while HAREKE.match(m.ham[son]):  # ham'ın sonunda hep \f durur
        son += 1
    boy = lambda k: sum(len(gevsek(x.yazi)) for x in k)  # noqa: E731
    birlik = lambda k, kay: Kelime(" ".join(x.yazi for x in k), "", k[0].bas + kay, k[-1].son + kay)  # noqa: E731
    a, b, x, z, out = kelimeler(soz)[::-1], kelimeler(m.ham[y.bas:son])[::-1], [], [], []
    while a or b:
        x.append(a.pop()) if a and (boy(x) <= boy(z) or not b) else z.append(b.pop())
        if boy(x) == boy(z):
            out.append((birlik(x, 0), birlik(z, y.bas)))
            x, z = [], []
    return out


CEZIM, SEDDE = "\u0652", "\u0651"
HAREKELER = "\u064E\u064F\u0650\u064B\u064C\u064D" + CEZIM  # üstün, ötre, esre, tenvinler, cezim


def hareke_ayri(x, z):
    """Aynı harf iki tarafta da harekeli ve hareke ya da şedde başkaysa True. Yazılmamış hareke ve sondaki vakıf cezmi fark sayılmaz."""
    def dok(s):
        out = []  # her harfin [harekesi, şeddesi]
        for c in unicodedata.normalize("NFKC", "".join(ACILIM.get(c, c) for c in s)):
            if HARF.match(c):
                out.append(["", False])
            elif out and c in HAREKELER:
                out[-1][0] = c
            elif out and c == SEDDE:
                out[-1][1] = True
        return out
    a, b = dok(x), dok(z)
    return any(p and q and (p != q and not (i == len(a) and CEZIM in (p, q)) or s != t) for i, ((p, s), (q, t)) in enumerate(zip(a, b), 1))


def ince_farklar(ciftler):
    """Karşılıklı kelimelerin yazım, hareke ve saygı ifadesi farkları → [Fark]"""
    out = []
    for x, z in ciftler:
        if sade(x.yazi) == sade(z.yazi):
            tur = HAREKE_F if hareke_ayri(x.yazi, z.yazi) else ""
        else:
            tur = YAZIM_F if ayni_yazim(x.yazi, z.yazi) else SAYGI_F
        if tur:
            out.append(Fark(tur, [x], [z]))
    return out


def _tur(a, b, a1, a2, b1, b2, m):
    """a[a1:a2] ile b[b1:b2] arasındaki farkın türü; söz gerçekten başkaysa ''."""
    x, z = ([k for k in y if k.harf != SAYGILI] for y in (a[a1:a2], b[b1:b2]))
    if x:
        return YAZIM_F if ayni_yazim(*(" ".join(k.yazi for k in y) for y in (x, z))) else ""
    if not z:
        return SAYGI_F
    harf = lambda i, j: [k.harf for k in b[max(0, i):j]]  # noqa: E731
    if harf(b1, b2) in (harf(b1 - (b2 - b1), b1), harf(b2, b2 + (b2 - b1))):
        return YINELEME_F
    return GECIS_F if m.sayfa_basi(b[b1].bas, b[b2 - 1].son) else ""


def hizala(soz, m):
    """Sayfada aynen geçmeyen sözün en yakın yeri → Hiza; ortak kelime yoksa None. En uzun ortak dizi tutulur; dizi sayfada birkaç
    yerde geçiyorsa söze en çok benzeyen yer seçilir."""
    a, b = kelimeler(soz), m.kelimeler
    ah, bh = [k.harf for k in a], [k.harf for k in b]
    x = SequenceMatcher(None, ah, bh, autojunk=False).find_longest_match(0, len(ah), 0, len(bh))
    yerler = [j for j in range(len(bh) - x.size + 1) if bh[j:j + x.size] == ah[x.a:x.a + x.size]] if x.size else []
    return min((_hizala(a, b, x._replace(b=j), m) for j in yerler), default=None,
               key=lambda h: (sum(not f.tur for f in h.farklar), -h.oran, len(h.farklar)))


def _hizala(a, b, orta, m):
    """Sözün (a) sayfaya (b) yerleştirilmesi; orta: ikisinin en uzun ortak dizisi. İki yandaki eşleşmeler ona yakınsa eklenir:
    uzaktaki tek tük «من», «قال» sayılmaz. Sol yan tersten aranır ki kelime birkaç yerdeyse yakındaki seçilsin."""
    ortak = lambda x, z: SequenceMatcher(None, [k.harf for k in x], [k.harf for k in z], autojunk=False).get_matching_blocks()[:-1]  # noqa: E731
    kucuk = lambda x, z: min(x.size, z.size)  # noqa: E731
    yakin = lambda x, z: kucuk(x, z) >= 4 or z.b - x.b - x.size <= 4 * kucuk(x, z) + z.a - x.a - x.size  # noqa: E731
    zincir, ason, bson = [orta], orta.a + orta.size, orta.b + orta.size
    for x in ortak(a[ason:], b[bson:]):
        x = x._replace(a=ason + x.a, b=bson + x.b)
        if yakin(zincir[-1], x):
            zincir.append(x)
    for x in ortak(a[:orta.a][::-1], b[:orta.b][::-1]):
        x = x._replace(a=orta.a - x.a - x.size, b=orta.b - x.b - x.size)
        if yakin(x, zincir[0]):
            zincir.insert(0, x)
    x = zincir[0]
    if x.a == 1 and x.b and b[x.b - 1].harf in ("و" + a[0].harf, "ف" + a[0].harf):  # sözün başındaki و düşebilir
        zincir[0] = x._replace(a=0, b=x.b - 1, size=x.size + 1)
    ilk, son = zincir[0], zincir[-1]
    kalan = len(a) - son.a - son.size
    saygi = lambda k: all(x.harf == SAYGILI for x in k)  # noqa: E731
    araliklar = [(0, ilk.a, ilk.b if saygi(a[:ilk.a]) else max(0, ilk.b - ilk.a), ilk.b)] * bool(ilk.a)
    araliklar += [(x.a + x.size, z.a, x.b + x.size, z.b) for x, z in zip(zincir, zincir[1:])]
    araliklar += [(len(a) - kalan, len(a), n := son.b + son.size, n if saygi(a[len(a) - kalan:]) else min(len(b), n + kalan))] * bool(kalan)
    birlesik = lambda k: "".join(x.harf for x in k)  # noqa: E731
    farklar = [Fark(_tur(a, b, a1, a2, b1, b2, m), a[a1:a2], b[b1:b2])
               for a1, a2, b1, b2 in araliklar if birlesik(a[a1:a2]) != birlesik(b[b1:b2])]  # yalnız boşluk farkıysa fark değildir
    cift = [(a[x.a + i], b[x.b + i]) for x in zincir for i in range(x.size)]
    x, z = cift[0]
    if x.harf != z.harf:  # sayfadaki kelime de و'sız sayılır
        n = next(i for i, c in enumerate(z.yazi) if i and HARF.match(c))
        cift[0] = x, z._replace(yazi=z.yazi[n:], bas=z.bas + n)
    return Hiza(len(cift) / len(a), Yer(cift[0][1].bas, cift[-1][1].son - 1, True), farklar, cift)


def kirp(k, n=9):
    """Uzun söz ortasından kısaltılır: okuyan yerini bulsun yeter."""
    k = [x.yazi.replace(SINIR, "[bağlanmamış sayfa]") for x in k]
    return " ".join(k) if len(k) <= n else " ".join(k[:n - 4]) + f" ‹{len(k) - n + 1} kelime› " + " ".join(k[-3:])


def fark_yaz(farklar):
    out = []
    for x, z in ((kirp(f.sozde), kirp(f.sayfada)) for f in farklar):
        out.append(f"alıntıda «{x}», sayfada «{z}»" if x and z else f"sayfadaki «{z}» alıntıda yok" if z else f"alıntıdaki «{x}» sayfada yok")
    return "; ".join(out)
