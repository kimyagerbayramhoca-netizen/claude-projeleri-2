# -*- coding: utf-8 -*-
"""Kaynağın yazılışını okur: yazar, eser, cilt, sayfa, hadis numarası (ik/mukabele.py ve ik/defter.py kullanır).

    yer_coz      defterdeki yer: "I, 12–13" · "c. 2, s. 45" · "Îmân, 1 (I, 10–11)" · "nr. 4676"
    atif_coz     kitapta sözün altına yazılan kaynak: 'Şehristânî, *el-Milel*, I, 12' · 'Müslim, "Îmân", 1 (nr. 8)'
    dipnot_coz   dipnotta cümle içinde geçen kaynaklar: 'Gazzâlî: Sübkî, *Tabakāt*, VI, 191; Hatîb, II, 217.'
    anilanlar    denetim notunun andığı cilt, sayfa, numara ve sayılar

Okunamayan kısım atlanmaz, `kalan` diye söylenir: "IX s. 12" yazısının yalnız sayfası sınanıp geçti sayılmasın. Bab ve madde
numarası ("Îmân, 1", "md. 60") yer sayılmaz.
"""
import re
from functools import lru_cache
from typing import NamedTuple

from .denetim import SURE_SADE, _sade
from .satir import DESEN

_ARALIK = r"\d{1,6}(?:\s*[–-]\s*\d{1,6})?"
_LISTE = rf"{_ARALIK}(?:\s*(?:,|\bve\b)\s*{_ARALIK})*"
_SONU = r"(?![\w/]|\s*vd\b|\.\s*(?:cil[td]|sayfa|bas[kı]|b[âa]b|kısım|cüz|fasıl))"   # "345 vd." nerede bittiğini söylemez: okunmaz
# "II, 45" · "II/1, 45" · "II/45" · "c. 2, s. 45" · "2/45" · "s. 45" · "45, 48–50"
YER = re.compile(rf"(?<![\w/])(?:(?:[Cc]\.\s*)?([IVXLC]+)(?:\s*/\s*\d+(?=\s*,))?\s*[,/]\s*|[Cc]\.\s*(\d{{1,3}})\s*[,/]\s*|(\d{{1,3}})\s*/\s*)?"
                 rf"([Ss]\.\s*)?({_LISTE}){_SONU}")
NUMARA = re.compile(rf"\b(?:nr|no)\.\s*({_LISTE}){_SONU}", re.I)
AYRAC = re.compile(r"\([^()]*\)")
VEFAT = re.compile(r"\(ö\.[^()]*\)")
BIRIM = re.compile(r"(?:^|\W)(?:cil[td]\w*|sayfa\w*|numara\w*|c|s|nr|no|ve|veya|ile)\W*$", re.I)  # bunların ardındaki sayı bab numarası değildir
NESIR_YILI = re.compile(r"1[2-4]\d\d|1[89]\d\d|20\d\d")   # hicrî 1200–1499, milâdî 1800–2099
ROMA = [(100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]


def roma(s):
    d = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}
    return sum(-d[a] if d[a] < d.get(b, 0) else d[a] for a, b in zip(s, s[1:] + " "))


def roma_yaz(n):
    out = ""
    for d, h in ROMA:
        while n >= d:
            out, n = out + h, n - d
    return out


def yer_yaz(cilt, sayfa):
    return "numarasız sayfa" if sayfa is None else f"{roma_yaz(cilt)}, {sayfa}" if cilt else f"s. {sayfa}"


def _araliklar(liste):
    """"253–56, 290" → [(253, 256), (290, 290)]: kısaltılmış aralığın sonu tamamlanır."""
    uclar = [re.findall(r"\d+", x) for x in re.split(r",|ve", liste)]
    return [(int(u[0]), int(u[0][:-len(u[-1])] + u[-1])) for u in uclar]


def _cilt_sayfa(m):
    return roma(m[1]) if m[1] else int(m[2] or m[3] or 0) or None, _araliklar(m[5])


def _ort(s, bulunan, kay=0):
    """Okunan yerleri boşlukla örter; öbür harflerin yeri kaymaz."""
    for m in bulunan:
        s = s[:kay + m.start()] + " " * len(m[0]) + s[kay + m.end():]
    return s


def _kalan(s):
    """Okunan yerleri örtülmüş yazıda cilt, sayfa ya da numara olabilecek bir şey kaldıysa o kısım; yoksa ''. Adın ardındaki sayı
    (Îmân, 1 · md. 60) bab ya da madde numarasıdır. Ayraç içindeki ad başka bir neşrin adı olabilir: onun sayısı da sorulur, yılı sorulmaz."""
    out = []
    for m in re.finditer(r"[^();]+", s):
        icte = s.count("(", 0, m.start()) > s.count(")", 0, m.start())
        for n in re.finditer(r"\d+|\b[IVXLC]+\b", m[0]):
            once = m[0][:n.start()]
            adli = re.search(r"[^\W\d_][\s.,:'’\"“”-]*$", once) and not BIRIM.search(once)
            if not (n[0].isdigit() and adli and (not icte or NESIR_YILI.fullmatch(n[0]))):
                out.append(re.sub(r"^(?:ve\b|[\s,.:–-])+|[\s,.:–-]+$", "", re.sub(r"\s+", " ", m[0])))
                break
    return "; ".join(out)


def yer_coz(yer):
    """Defterdeki yer → (cilt, sayfa aralıkları, numara aralıkları, okunmayan kısım): "I, 12–13" → (1, [(12, 13)], [], ""). Bir kayıt
    bir yeri tutar: ikinci yer ("I, 13; öncesi için I, 12") okunmayan kısımda kalır."""
    return _yer_coz(str(yer or ""))


@lru_cache(None)  # bir eserin kayıtları o eser her anıldığında yeniden sorulur
def _yer_coz(yer):
    s, _, ek = yer.partition(";")
    nolar = list(NUMARA.finditer(s))
    s = _ort(s, nolar)
    ayrac = list(AYRAC.finditer(s))
    kay, m = 0, None
    for bas, x in ((0, _ort(s, ayrac)), *((a.start() + 1, a[0][1:-1]) for a in ayrac)):  # ayraçların dışı ya da biri baştan sona yer mi?
        if m := YER.fullmatch(x, len(x) - len(x.lstrip(" ,")), len(x.rstrip(" ,"))):
            kay = bas
            break
    m = m or next((x for x in YER.finditer(s) if any(x.group(1, 2, 3, 4))), None)
    kalan = [_kalan(_ort(s, [m] if m else [], kay)), ek.strip() if re.search(r"\d", ek) else ""]
    return (*(_cilt_sayfa(m) if m else (None, [])), [a for x in nolar for a in _araliklar(x[1])], "; ".join(filter(None, kalan)))


# ---------------------------------------------------------------- kitapta yazılan kaynak

class Atif(NamedTuple):
    """Kitapta yazılmış bir kaynak"""
    yazar: str
    eser: str        # yazılmamışsa "": hadis kitabı yazarının adıyla anılır
    yerler: list     # [(cilt, [(ilk, son sayfa)])]
    numaralar: list  # [(ilk, son)]
    kalan: str       # okunmayan yer
    yazi: str        # atfın bütünü


ESERLI = re.compile(r"(?:((?:\bb\.|[^,;.:?!()\[\]*\"“”])+),\s*)?\*([^*\n]+)\*")
_AD = r"[^\W\d_](?:\bb\.|[^,;.:()\[\]*\"“”\d])*"
HADIS = re.compile(rf"\s*({_AD}),(?=\s*(?:[\"“]|(?:nr|no)\.))", re.I)                      # Müslim, "Îmân", 1 (nr. 8)
YALIN = re.compile(rf"\s*({_AD})(?:,\s*(?!(?:cil[td]|sayfa|s|c|nr|no|md|bab|[IVXLC]+)\b)({_AD}))?")  # yıldızsız: Şehristânî, el-Milel, I, 12


def atif_coz(kaynak):
    """→ [Atif]. "; " ile ya da cümle sonuyla ayrılmış birkaç kaynak olabilir; adı yazılmamış yer ("öncesi için I, 12") önceki eserindir."""
    s = _ort(kaynak, VEFAT.finditer(kaynak))
    bas = [(m.start(), m[1] or "", m[2], m.end()) for m in ESERLI.finditer(s)]
    for a in (0, *(m.end() for m in re.finditer(r";|(?<=[\d)\"”])\.(?=\s+[^\W\d_])", s))):
        if m := HADIS.match(s, a):
            bas.append((a, m[1], "", m.end()))
    if not bas and (m := YALIN.match(s)):
        bas.append((0, m[1], m[2] or "", m.end()))
    bas.sort()
    out = []
    for (a, yazar, eser, son), sonraki in zip(bas, [x[0] for x in bas[1:]] + [len(s)]):
        t = s[son:sonraki]
        nolar = list(NUMARA.finditer(t))
        t = _ort(t, nolar)
        yerler = [m for m in YER.finditer(t) if any(m.group(1, 2, 3, 4)) or eser and not AYRAC.sub("", t[:m.start()]).strip(" ,")]
        out.append(Atif(yazar.strip(), eser.strip(), [_cilt_sayfa(m) for m in yerler], [n for x in nolar for n in _araliklar(x[1])],
                        _kalan(_ort(t, yerler)), re.sub(r"\s+", " ", s[a:sonraki]).strip(" ;.").replace("*", "")))
    return [a for a in out if re.search(r"\d", a.yazi)] or out


_YERI = r"(?:[IVXLC]+\s*[,/]|\b(?:s|c|nr|no)\.)\s*\d"
_YERLI = re.compile(rf"\*|\b{_YERI}")
_ITALIK = re.compile(rf"\*([^*\n]+)\*((?:['’]\w+)?\s*(?:[,:(]|{_YERI}|\d+\s*/\s*\d))?")   # ardından yer gelmeyen *italik* eser adı değildir
_AYET = re.compile(r"((?:[^\W\d_][\w'’-]*\s+)?[^\W\d_][\w'’-]*)\s+\d{1,3}\s*/\s*\d{1,3}(?:\s*[–-]\s*\d{1,3})?")   # Âl-i İmrân 3/103–105
_YIL = re.compile(r"(?<![\w/])(\d{1,3})\s*/\s*(\d{3,4})(?!\d)")   # 37/657
_PARCA = re.compile(r";|(?<=[\d)\"”])\.(?=\s+[\"“]?[A-ZÇĞİÖŞÜÂÎÛĀĪŪ])")   # "391. hadis" cümle sonu değildir
_DEVAM = re.compile(rf"\s*(?:{_YERI}|{_LISTE}[\s.]*$|[\"“][^\"“”]*[\"”],\s*\d)")   # adsız yer: "X, 317" · "193" · "“Zekât”, 5"


def _ayet_mi(m):
    return any(SURE_SADE.get(_sade(x)) for x in (m[1], m[1].split()[-1]))


def _yil_mi(m):
    """Hicrî ve milâdî yıl birbirini tutuyor mu? 37/657 tarihtir, 19/174 cilt ve sayfadır."""
    return abs(int(m[1]) * .970224 + 621.57 - int(m[2])) < 2


def kaynak_adi(a):
    """Atfın yerinden önce yazılan ad: "Sübkî, *Tabakāt*" · "Müslim" · eseri italik yazılmamışsa yazısının başı ("Hatîb")"""
    return ", ".join(filter(None, (a.yazar, a.eser and f"*{a.eser}*"))) or re.split(rf"\b{_YERI}", a.yazi)[0].strip(" ,:(")


def dipnot_coz(yazi):
    """Dipnotta anılan kaynaklar → [Atif]. Kitabın işaretleri, âyet yerleri, tarihler ve yer söylemeyen ayraçlar ("(İbn Vehb rivayeti)") düşer;
    "vd." yazılmışsa ilk sayfa sorulur. Noktalı virgülün ardından adsız yazılan yer ("V, 154; X, 317") önceki kaynağındır. Eseri *italik*
    yazılmamış yerde ("Hatîb, II, 217", "öncesi için I, 12", "a.g.e., I, 73") yazar ve eser boştur: kimin olduğunu yazısı ve notun öbür
    kaynakları gösterir."""
    s = DESEN.sub(lambda m: m["dizin"] or "*" * bool(m["italik"]), yazi)
    s = AYRAC.sub(lambda m: m[0] if _YERLI.search(m[0]) else "", re.sub(r"(?<=\d)\s*vd\b\.?", "", VEFAT.sub("", s)))
    s = _ITALIK.sub(lambda m: m[0] if m[2] else m[1], re.sub(r"\s+(?=[,;.])", "", s))
    s = _AYET.sub(lambda m: "" if _ayet_mi(m) else m[0], _YIL.sub(lambda m: "" if _yil_mi(m) else m[0], s))
    out = []
    for p in _PARCA.split(s):
        if out and _DEVAM.match(p):
            p = f"{kaynak_adi(out[-1])}, {p.strip()}"
        adi = re.sub(r"^[^\"“]*:\s*", "", p)   # "Ebû Ca'fer es-Simnânî: Hatîb, II, 217": iki noktadan önceki, kaynağın adı değildir
        if "*" in p or HADIS.match(adi):
            out += atif_coz(p if "*" in p else adi)
            continue
        nolar = list(NUMARA.finditer(adi))
        yerler = [_cilt_sayfa(m) for m in YER.finditer(_ort(adi, nolar)) if any(m.group(1, 2, 3, 4))]
        if yerler or nolar:
            out.append(Atif("", "", yerler, [n for x in nolar for n in _araliklar(x[1])], "", re.sub(r"\s+", " ", adi).strip(" ,.")))
    return out


# ---------------------------------------------------------------- denetim notu

_TARIH = re.compile(r"\b\d{1,2}[./]\d{1,2}[./]\d{2,4}\b|\b\d{4}-\d{1,2}-\d{1,2}\b")
_ANMA = [(re.compile(x, re.I if kucuk else 0), turler) for x, turler, kucuk in (
    (rf"\b(?:nr|no|numara\w*)\b\.?\s*:?\s*({_LISTE})", "n", True), (rf"({_LISTE})\s+numara", "n", True),
    (rf"\b([IVXLC]+)(?:\s*/\s*\d+(?=\s*,))?\s*[,/]\s*(?:s\.\s*)?({_LISTE})", "cs", False),
    (r"\b([IVXLC]+|\d+)\.\s*cil[td]", "c", False), (r"\b[Cc](?:ilt)?\b\.?\s*([IVXLC]+|\d+)\b", "c", False),
    (rf"\bs\.\s*({_LISTE})", "s", True), (rf"\b({_LISTE})\.\s*sayfa", "s", True), (rf"\bsayfa\w*\s+({_LISTE})", "s", True),
    (rf"\bŞâmile['’]de\s+({_LISTE})", "s", False))]


def anilanlar(notu):
    """Notun andığı ciltler "c2", sayfalar "s45", numaralar "n8" ve bunlardan başka sayılar "73". Cilt, sayfa ve numara öyle yazılmışsa
    sayılır ("II, 45" · "II. cilt" · "s. 45" · "45. sayfa" · "Şâmile'de 45" · "nr. 8"); tarih ve başka bir şeyin adedi onların yerine geçmez."""
    s, out = _TARIH.sub(" ", notu), set()
    for desen, turler in _ANMA:
        for m in desen.finditer(s):
            for tur, x in zip(turler, m.groups()):
                araliklar = [(roma(x), roma(x))] if x[0] in "IVXLC" else _araliklar(x)
                out |= {f"{tur}{n}" for a, b in araliklar for n in (range(a, b + 1) if b - a < 100 else (a, b))}
        s = _ort(s, desen.finditer(s))
    return out | set(re.findall(r"\d+", s))


def yer_anahtari(yazi):
    """Sınanmayan yeri anan notta bulunması gerekenler: yazıdaki her sayı, sayı yoksa cildi"""
    sayi = dict.fromkeys(re.findall(r"\d+", yazi))
    return tuple(tuple(f"{t}{n}" for t in "csn") for n in sayi) or tuple((f"c{roma(x)}",) for x in re.findall(r"\b[IVXLC]+\b", yazi))
