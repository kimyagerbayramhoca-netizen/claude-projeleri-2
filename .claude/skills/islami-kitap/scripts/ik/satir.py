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
DIZIN_RE = re.compile(r"\{\{([^}|]+)(?:\|[^}]+)?\}\}")


def boru_bol(metin: str, en_cok: int = 0) -> list:
    r"""Metni | işaretinden böler: bölüm başlığında etiket, kutuda başlık ve kaynak, tabloda hücre. Satır içi işaretin
    içindeki | ({lugat:kelime|anlam}, {{görünen|anahtar}}) ile \| ayırıcı değildir; parçalarda \| artık | olur.
    en_cok: en çok bu kadar yerden böler (0: sınırsız)."""
    yalin = DESEN.sub(lambda m: " " * len(m[0]), metin)
    yerler = [m.start() for m in re.finditer(r"\|", yalin)][:en_cok or None]
    return [metin[a + 1:b].strip().replace("\\|", "|") for a, b in zip([-1, *yerler], [*yerler, len(metin)])]


_TR_SIRA = str.maketrans({"ç": "c\x7f", "ğ": "g\x7f", "ı": "h\x7e", "ö": "o\x7f", "ş": "s\x7f", "ü": "u\x7f",
                          "â": "a", "î": "i", "û": "u", "ā": "a", "ī": "i", "ū": "u", "’": "", "'": ""})


def tr_sira(s: str) -> str:
    """Türkçe alfabe sırası için anahtar (ç ğ ı ö ş ü yerinde; â î û düz harf gibi; büyük/küçük harf fark etmez)."""
    # lower() "İ"yi iki karaktere, "I"yı "i"ye çevirir; ikisi önceden elle küçültülür.
    return s.replace("İ", "i").replace("I", "ı").lower().translate(_TR_SIRA)

AR = "\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF"
_AR_ARA = rf"{AR}\s\u200c\u200f\u2060،؛؟.!:«»\-"
AR_KOSU = re.compile(rf"[{AR}](?:[{_AR_ARA}]*[{AR}])?")
AR_IBARE = re.compile(rf"(?:(?<![^\s\"“])…\s*)?[(\[]?[{AR}](?:[{_AR_ARA}()\[\]…]*[{AR}])?[)\]]?(?:\s*…(?=[\"”]))?")
_ES = {")": "(", "]": "["}
_TIRNAK_ONU = " \t\n\u00a0([{—–-\"'“‘"  # bunlardan sonra gelen tırnak açılıştır


def _denk(k: str) -> bool:
    """Ayraçların hepsi eşli mi?"""
    yigin = []
    for h in k:
        if h in "([":
            yigin.append(h)
        elif h in _ES and (not yigin or yigin.pop() != _ES[h]):
            return False
    return not yigin


def ar_ibareleri(s: str):
    """Satırdaki Arapça ibarelerin (baş, son) yerleri. İbare, içindeki parantez, köşeli ayraç ve üç noktayla bir bütündür:
    parçalara bölünürse Türkçe satırda parçalar soldan sağa sıralanır ve ibare ters okunur. Bütünü saran ayraç dışarıda
    kalır; eşi olmayan ayraç varsa ibare ayraçlardan bölünür."""
    for m in AR_IBARE.finditer(s):
        bas, son = m.span()
        if s[bas] in "([" and (s[son - 1] in _ES and _denk(s[bas + 1:son - 1]) or not _denk(s[bas:son]) and _denk(s[bas + 1:son])):
            bas += 1
        if s[son - 1] in _ES and not _denk(s[bas:son]):
            son -= 1
        if _denk(s[bas:son]):
            yield bas, son
        else:
            yield from (k.span() for k in AR_KOSU.finditer(s, bas, son))


def tipografi(s: str) -> str:
    s = s.replace("...", "…")
    s = re.sub(r"(?<=\s)-(?=\s)", "–", s)
    s = re.sub(r"(?<=\d)-(?=\d)", "–", s)
    s = re.sub(r"(^|[\s(\[{—–-])\"", r"\1“", s)
    s = s.replace('"', "”")
    s = re.sub(r"([\s(\[{—–“])'", r"\1‘", s)  # dış tırnağın hemen ardından gelen iç tırnak da açılıştır
    s = re.sub(r"^'(?![a-zçğıöşüâîû])", "‘", s)  # biçim işaretinden sonra gelen ek (*Sahîh*'ine) kesme işaretidir
    s = s.replace("'", "’")
    return s


_HK = "[\u064b-\u065f\u0670]*"
_DUA = "(?:" + "|".join(_HK.join(w) + _HK for w in (
    "عليه عليها عليهم عليهما صلى صلوات رحمه رحمها رحمهم رحمهما رحمة رضي عز جل سبحانه تبارك تعالى كرم").split()) + r")(?=\s)"
_AR_SOZ = "[\u0621-\u065f\u0670-\u06d3]+"
_AR_ARASOZ = re.compile(
    rf"(?<=\s)-\u2060?\s+(?:(?P<dua>{_DUA}(?:\s+{_AR_SOZ}){{0,6}})\s+-|(?P<soz>{_AR_SOZ}(?:\s+{_AR_SOZ}){{0,2}})\s+-(?!\s+{_DUA}))"
    r"(?=[\s.،؛:؟!)»]|$)")


def arasoz_bagla(s: str) -> str:
    """Arapçada iki çizgi arasındaki dua ve kısa ara söz ("- عليه السلام -") satıra bölünürken çizgisinden ayrılmasın:
    çizgiler içteki kelimeye bölünmez boşlukla bağlanır. Tek başına kullanılan çizgiye dokunulmaz. Kısa çizgiden sonra
    bölünmez boşluğun önünde satır yine bölünebildiği için (UAX 14, LB12a) araya birleştirici (U+2060) konur."""
    return _AR_ARASOZ.sub(lambda m: f"-\u2060\u00a0{m['dua'] or m['soz']}\u00a0-", s)


def tire_bagla(parcalar: list) -> list:
    """Bitişik yazılan ara sözün uzun tiresi ("—Allah daha iyi bilir—") satır sonunda ya da başında yalnız kalmasın:
    tire, bitişik olduğu kelimeye görünmez birleştiriciyle (U+2060) bağlanır. İki yanı boşluklu tireye dokunulmaz."""
    for j, p in enumerate(parcalar):
        if p["t"] != "yazi" or "—" not in p["s"]:
            continue
        s = re.sub(r"(?<=[^\s—\u2060])—(?=[\s,.;:!?)\]”’]|$)", "\u2060—", p["s"])
        s = re.sub(r"(?:^|(?<=[\s(\[]))—(?=[^\s—\u2060,.;:!?)\]])", "—\u2060", s)
        if j and re.match(r"—(?:[\s,.;:!?)\]]|$)", s) and len(s) > 1:  # önündeki *italik*, {sav} … parçasına bitişik
            s = "\u2060" + s
        if j < len(parcalar) - 1 and re.search(r"[\s(\[]—$", s):  # ardından gelen parçaya bitişik
            s += "\u2060"
        p["s"] = s
    return parcalar


_KISALTMA = re.compile(r"(?<![^\s(\[])([Nn]o|[Nn]r|dn|vr|[Ss]|[Cc]|ö|d|h|m)\. (?=\d)")


def kisaltma_bagla(parcalar: list) -> list:
    """Kısaltma ile sayısı satır sonunda ayrılmasın: "s. 122", "no. 2154", "(ö. 43/663)" bölünmez boşlukla bağlanır."""
    for p in parcalar:
        if p["t"] == "yazi":
            p["s"] = _KISALTMA.sub("\\1.\u00a0", p["s"])
    return parcalar


_IZAFET = re.compile(r"(?<=[^\W\d_])-(?=[yY]?[iıuüİIUÜ](?![^\W_]))")


def izafet_bagla(parcalar: list) -> list:
    """Tamlama eki satır başında yalnız kalmasın: "haber-i", "ehl-i", "farz-ı" tireden sonra bölünmez (U+2060)."""
    for p in parcalar:
        if p["t"] == "yazi":
            p["s"] = _IZAFET.sub("-\u2060", p["s"])
    return parcalar


def buyuk_harf(s: str) -> str:
    """Türkçe büyük harf: i → İ, ı → I."""
    return s.replace("i", "İ").replace("ı", "I").upper()


def _ar_bol(s, b, i, cikti, bitisik=False):
    """bitisik: s, bir kelimenin ya da parçanın (Arapça, âyet, saygı, *italik*) hemen ardından geliyor; baştaki tırnak kapanıştır."""
    son = 0
    if bitisik and s[:1] in ('"', "'"):
        s = {'"': "”", "'": "’"}[s[0]] + s[1:]
    for bas, bit in ar_ibareleri(s):
        if bas > son:
            cikti.append({"t": "yazi", "s": tipografi(s[son:bas]), "b": b, "i": i})
        cikti.append({"t": "ar", "s": s[bas:bit], "b": b, "i": False})
        son = bit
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
        g = m.lastgroup
        yazi_var = m.start() > son
        if yazi_var:
            _ar_bol(metin[son:m.start()], b, i, parcalar, bitisik)
        son = m.end()
        if g not in ("kalin", "italik", "dn", "tereddut"):
            bitisik = g != "kacis"
        elif yazi_var:  # görünmeyen işaret: ardındaki tırnağın yönünü işaretten önceki harf belirler ("*haber*" kapanışı)
            bitisik = metin[m.start() - 1] not in _TIRNAK_ONU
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


def duz_baslik(metin: str, kitap=None) -> str:
    """Başlığın üst başlıktaki ve yer imindeki yazısı: işaretsiz ve dipnotsuz; dipnotun iki yanındaki boşluk tek kalır."""
    return " ".join(s for s in duz(metin, kitap).split(" ") if s)


def dizinsiz(metin: str) -> str:
    """{{görünen}} ve {{görünen|anahtar}} → görünen; öteki işaretler durur. İçindekiler'de dizin işareti olmaz."""
    return DIZIN_RE.sub(r"\1", metin)
