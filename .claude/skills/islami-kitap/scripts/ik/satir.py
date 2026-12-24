# -*- coding: utf-8 -*-
"""Satır içi biçim: **kalın**, *italik*, [^dipnot], {ayet:2:255}, {kuran:…}, {{dizin}}, {sav}, {tereddut:…} … → parça listesi."""
import re

from .veri import SAYGI, SAYGI_BICIM

DESEN = re.compile(
    r"(?P<kacis>\\[*{}\[\]\\|])"
    r"|(?P<kalin>\*\*)"
    r"|(?P<italik>\*)"
    r"|\[\^(?P<dn>[^\]\s]+)\]"
    r"|\{ayet:(?P<ayet>[^}|]+)(?:\|(?P<ayetpar>[^}]*))?\}"
    r"|\{kuran:(?P<kuran>[^}]*)\}"
    r"|\{ar:(?P<ar>[^}]*)\}"
    r"|\{\{(?P<dizin>[^}|]+)(?:\|(?P<dizinkey>[^}]+))?\}\}"
    r"|\{(?P<saygi>sav|as|rama|ra|rha|ram|rh|cc)\}"
    r"|\{lugat:(?P<lugat>[^}|]+)(?:\|(?P<lugatanlam>[^}]*))?\}"
    r"|\{teredd[uü]t:(?P<tereddut>[^}]*)\}"
)
LUGAT_RE = re.compile(r"\{lugat:([^}|]+)(?:\|([^}]*))?\}")


def tr_sira(s: str) -> str:
    """Türkçe alfabe sırası için anahtar (ç ğ ı ö ş ü yerinde; â î û düz harf gibi)."""
    return s.lower().translate(str.maketrans({"ç": "c\x7f", "ğ": "g\x7f", "ı": "h\x7e", "ö": "o\x7f", "ş": "s\x7f", "ü": "u\x7f",
                                              "â": "a", "î": "i", "û": "u", "ā": "a", "ī": "i", "ū": "u", "’": "", "'": ""}))

AR = "\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF"
AR_KOSU = re.compile(rf"[{AR}](?:[{AR}\s\u200c\u200f،؛؟.!:«»\-]*[{AR}])?")


def tipografi(s: str) -> str:
    s = s.replace("...", "…")
    s = re.sub(r"(?<=\s)-(?=\s)", "–", s)
    s = re.sub(r"(?<=\d)-(?=\d)", "–", s)
    s = re.sub(r"(^|[\s(\[{—–-])\"", r"\1“", s)
    s = s.replace('"', "”")
    s = re.sub(r"([\s(\[{—–])'", r"\1‘", s)
    s = re.sub(r"^'(?![a-zçğıöşüâîû])", "‘", s)  # biçim işaretinden sonra gelen ek (*Sahîh*'ine) kesme işaretidir
    s = s.replace("'", "’")
    return s


def buyuk_harf(s: str) -> str:
    """Türkçe büyük harf: i → İ, ı → I."""
    return s.replace("i", "İ").replace("ı", "I").upper()


def _ar_bol(s, b, i, cikti, bitisik=False):
    """bitisik: s, Arapça/âyet/saygı parçasının hemen ardından geliyor; baştaki tırnak kapanıştır."""
    son = 0
    if bitisik and s.startswith('"'):
        s = "”" + s[1:]
    for m in AR_KOSU.finditer(s):
        if m.start() > son:
            cikti.append({"t": "yazi", "s": tipografi(s[son:m.start()]), "b": b, "i": i})
        cikti.append({"t": "ar", "s": m.group(0), "b": b, "i": False})
        son = m.end()
        if s[son:son + 1] == '"':  # Arapça kelimeye bitişik tırnak kapanıştır
            s = s[:son] + "”" + s[son + 1:]
    if son < len(s):
        cikti.append({"t": "yazi", "s": tipografi(s[son:]), "b": b, "i": i})


def cozumle(metin: str, kitap=None) -> list:
    """Parçalar: yazi / ar / kuran / dn / dizin / saygi."""
    parcalar = []
    b = i = bitisik = False
    son = 0
    bicim = SAYGI_BICIM.get(str(kitap.meta.get("saygi_bicimi", "kisaltma")) if kitap else "kisaltma", 0)
    for m in DESEN.finditer(metin):
        if m.start() > son:
            _ar_bol(metin[son:m.start()], b, i, parcalar, bitisik)
        son = m.end()
        g = m.lastgroup
        bitisik = g in ("ayet", "ayetpar", "kuran", "ar", "saygi", "lugat", "lugatanlam", "dizin", "dizinkey")
        # isteğe bağlı ikinci kısım (|…) eşleşince lastgroup onun adını verir: ana gruba çevir
        g = {"ayetpar": "ayet", "dizinkey": "dizin", "lugatanlam": "lugat"}.get(g, g)
        if g == "kacis":
            parcalar.append({"t": "yazi", "s": m.group(0)[1], "b": b, "i": i})
        elif g == "kalin":
            b = not b
        elif g == "italik":
            i = not i
        elif g == "dn":
            parcalar.append({"t": "dn", "id": m.group("dn")})
        elif g == "ayet":
            ref = m.group("ayet").strip()
            if m.group("ayetpar"):
                parcalar.append({"t": "kuran", "s": m.group("ayetpar").strip(), "yazi": "elle", "ref": ref})
            else:
                ar, yazi = (kitap.ayetler.get(ref) if kitap else None) or ("", "qpc")
                parcalar.append({"t": "kuran", "s": ar, "yazi": yazi, "ref": ref})
        elif g == "kuran":
            parcalar.append({"t": "kuran", "s": m.group("kuran").strip(), "yazi": "elle", "ref": ""})
        elif g == "ar":
            parcalar.append({"t": "ar", "s": m.group("ar").strip(), "b": b, "i": False})
        elif g == "dizin":
            gorunen = m.group("dizin").strip()
            parcalar.append({"t": "dizin", "s": tipografi(gorunen), "anahtar": tipografi((m.group("dizinkey") or gorunen).strip()), "b": b, "i": i})
        elif g == "lugat":  # metinde yalnız kelime görünür; anlamı kitap sonundaki Lügatçe'ye gider
            parcalar.append({"t": "yazi", "s": tipografi(m.group("lugat").strip()), "b": b, "i": i})
        elif g == "tereddut":  # tercümanın notu: baskıda görünmez, 'tahlil' raporunda listelenir
            pass
        elif g == "saygi":
            s = SAYGI[m.group("saygi")][bicim]
            parcalar.append({"t": "saygi", "s": s, "ar": bicim == 2})
    if son < len(metin):
        _ar_bol(metin[son:], b, i, parcalar, bitisik)
    return parcalar


def duz(metin: str, kitap=None, dipnot_isareti=None) -> str:
    """Düz metin karşılığı (TXT ve arama için)."""
    out = []
    for p in cozumle(metin, kitap):
        t = p["t"]
        if t in ("yazi", "ar", "saygi"):
            out.append(p["s"])
        elif t == "dizin":
            out.append(p["s"])
        elif t == "kuran":
            out.append("﴿" + p["s"] + "﴾")
        elif t == "dn" and dipnot_isareti:
            out.append(dipnot_isareti(p["id"]))
    return "".join(out)
