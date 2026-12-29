# -*- coding: utf-8 -*-
"""Mekanik karşılaştırma: iki dilli bölümlerde Arapça ile Türkçeyi paragraf paragraf sayarak karşılaştırır.

Gözün atladığı küçük şeyleri arar: düşen salât ve selâm, değişen sayı, yanlış âyet yeri, "ancak"sız kalan إنما, kaybolan
olumsuzluk, kime döndüğü belli olmayan zamir. Doğruluk hükmü vermez; bakılacak yeri gösterir.

  ✗  sayılabilen fark: saygı ifadesi, âyet yeri, sayı. Hemen her zaman düzeltme ister.
  ?  ipucu: Arapçası açılıp bakılır, cümle doğruysa dokunulmaz. Doğal Türkçe, ipucunu susturmak için bozulmaz.

Bakılıp doğru bulunan ipucu, kitabın sozluk.yaml dosyasına şöyle yazılır ve o kelimeler metinde durdukça sorulmaz:

    karsilastirma_tamam:
      - hasr: "Türkçe metinden, o paragrafa özgü birkaç kelime"

Noktalama ve ayraçlar eşleşmede sayılmaz; kelimeler olduğu gibi yazılır.

Kitap klasöründe kaynaktan çekilmiş Arapça metin duruyorsa (arapca-metin.md) kitaptaki Arapça da onunla kelime kelime
karşılaştırılır: bölerken düşen satır, yanlışlıkla değişen kelime ve yanlış âyet işareti görünür.
"""
import difflib
import re
import statistics
from collections import Counter

from .denetim import SURE_SADE, _sade
from .satir import duz
from .tahlil import HAREKE, ar_sade, ham_birimler, tr_sade
from .veri import AYET_SAYILARI

KESIN, IPUCU = "✗", "?"
ASCII = str.maketrans("çğıöşü", "cgiosu")


def tr_yalin(s):
    """Küçük harfli, şapkasız, Türkçe harfleri sadeleşmiş metin (desenler kısa kalsın diye)."""
    return tr_sade(s).translate(ASCII)


def ar_yalin(s):
    """Harekesiz, ama hemze ve elif ayrımı duran Arapça: إلا ile ألا birbirine karışmaz. Âyet işaretleri çıkarılır."""
    s = HAREKE.sub("", re.sub(r"\{[^}]*\}", " ", s))
    return " " + re.sub(r"\s+", " ", re.sub("[^\u0621-\u064A ]", " ", s)).strip() + " "


def _iz(s):
    """Metin parçasının izi: yalnız harf ve rakam. Tırnak, köşeli ayraç ve kesme farkı eşleşmeyi bozmasın diye."""
    return " ".join(re.findall(r"[^\W_]+", tr_yalin(s)))


KOSELI = re.compile(r"\[[^\[\]]*\]")
DN = re.compile(r"\[\^([^\]]+)\]")


def _say(desen, s):
    return len(re.findall(desen, s))


def _baglam(desen, s, n=5):
    """Arapça eşleşmelerin ilk üçü, ardından gelen birkaç kelimeyle: okuyan yerini bulsun."""
    out = []
    for m in list(re.finditer(desen, s))[:3]:
        out.append((m.group(0).strip() + " " + " ".join(s[m.end():].split()[:n])).strip() + "…")
    return "، ".join(out)


# ---------------------------------------------------------------- Arapça ile Türkçe arasında

SAYGI = {  # ad: (sadeleşmiş Arapçada, sadeleşmiş ham Türkçede)
    "salât ve selâm": (r"صلي الله (?:تعالي )?عليه|عليه (?:(?:افضل )?الصلاه و)?السلام|عليه(?:م|ما|ا) السلام|"
                       r"صلوات الله (?:تعالي )?(?:وسلامه )?علي",
                       r"\{(?:sav|as)\}|\((?:s\.? ?a\.? ?[vs]|a\.? ?s)\.?\)|sallallahu|salat ve selam|aleyhi(?:s ?|mu|ma|mus)s?selam"),
    "tarziye": (r"رضي الله (?:تعالي )?عن", r"\{(?:ra|rha|ram|rama)\}|\(r\.? ?a(?:nh[a-z]*)?\.?\)|radiyallahu|razi olsun"),
    "rahmet duası": (r"رحم(?:ه|ها|هما|هم) الله", r"\{rh\}|\(rh\.?(?: ?a\.?)?\)|rahimehu|rahmetullahi|rahmet et|rahmet eyle"),
}


def saygi(b):
    ar, tr = ar_sade(b["ar"].replace("ﷺ", " صلى الله عليه ").replace("{sav}", " صلى الله عليه ")), tr_yalin(b["tr"])
    for ad, (da, dt) in SAYGI.items():
        a, t, disarda = _say(da, ar), _say(dt, tr), _say(dt, KOSELI.sub(" ", tr))
        if a > t:
            yield "saygı", KESIN, f"{ad} Arapçada {a}, Türkçede {t}"
        elif disarda > a:
            yield "saygı", IPUCU, f"{ad} Türkçede {disarda}, Arapçada {a}: mütercimin eklediği köşeli parantezde durur"


AYET_AR = re.compile(r"\{ayet:\s*(\d+):(\d+)(?:-(\d+))?")
AYET_TR = re.compile(r"([A-ZÂÎÛÇĞİÖŞÜ][\w’'\-]*(?:\s[A-ZÂÎÛÇĞİÖŞÜ][\w’'\-]*)?)\s+(\d{1,3})\s*/\s*(\d{1,3})(?:\s*[-–]\s*(\d{1,3}))?")


def _ayetler_ar(s):
    return {(int(m[1]), a) for m in AYET_AR.finditer(s) for a in range(int(m[2]), int(m[3] or m[2]) + 1)}


def _ayetler_tr(s):
    out = _ayetler_ar(s)
    for m in AYET_TR.finditer(s):
        su, a1, a2 = int(m[2]), int(m[3]), int(m[4] or m[3])
        if SURE_SADE.get(_sade(m[1])) or SURE_SADE.get(_sade(m[1].split()[-1])):
            if 1 <= su <= 114 and a2 <= AYET_SAYILARI[su - 1]:
                out |= {(su, a) for a in range(a1, a2 + 1)}
    return out


def ayet(b):
    a, t = _ayetler_ar(b["ar"]), _ayetler_tr(b["tr"])
    if a - t - _ayetler_tr(b["dipnot"]):
        yield "âyet", KESIN, "Türkçede yeri gösterilmeyen: " + ", ".join(f"{x}/{y}" for x, y in sorted(a - t - _ayetler_tr(b["dipnot"])))
    if t - a:
        yield "âyet", IPUCU, "Arapçada {ayet:…} işareti olmayan: " + ", ".join(f"{x}/{y}" for x, y in sorted(t - a))


SAYILAR = {  # sayı: (sadeleşmiş Arapça, sadeleşmiş Türkçe)
    3: ("ثلاثه|ثلاث", "uc"), 4: ("اربعه|اربع", "dort|dord"), 5: ("خمسه|خمس", "bes|humus"), 6: ("سته|ست", "alti"),
    7: ("سبعه|سبع", "yedi"), 8: ("ثمانيه|ثماني|ثمان", "sekiz"), 9: ("تسعه|تسع", "dokuz"),
    10: ("عشره|عشر", r"on(?![a-z])|onu?ncu|onar|onda bir|osur|osr"), 20: ("عشرون|عشرين", "yirmi"),
    30: ("ثلاثون|ثلاثين", "otuz"), 40: ("اربعون|اربعين", "kirk"), 50: ("خمسون|خمسين", "elli"),
    60: ("ستون|ستين", "altmis"), 70: ("سبعون|سبعين", "yetmis"), 80: ("ثمانون|ثمانين", "seksen"),
    90: ("تسعون|تسعين", "doksan"), 100: ("ماءه|مءه|ماءتان|ماءتين|ماءتي", "yuz"),
    "ikinci": ("ثاني|ثانيه", "ikinci|obur|oteki|diger|2"), "üçüncü": ("ثالث|ثالثه", "ucuncu|3"),
    "dördüncü": ("رابع|رابعه", "dorduncu|4"), "beşinci": ("خامس|خامسه", "besinci|5"),
}
SAYI_ON = r"(?:^|(?<=\s))(?:[وف]?(?:[بكل]?ال|لل|[بلك])?)"


def sayi(b):
    ar, tr = ar_sade(b["ar"]).replace("لست ", " "), tr_yalin(DN.sub(" ", b["tr"]))
    dis = KOSELI.sub(" ", tr)  # köşeli ekteki sayı mütercimindir; Arapçadakinin yerini tutmaz
    yok, az = [], []
    for n, (da, dt) in SAYILAR.items():
        a = _say(SAYI_ON + f"(?:{da})(?:ه|ها|هم|هما|ا)?" + r"(?=\s|$)", ar)
        desen = rf"(?<![a-z])(?:{dt})" + (rf"|(?<!\d){n}(?!\d)" if isinstance(n, int) else "")
        t = _say(desen, dis)
        if a > t:
            (az if _say(desen, tr) else yok).append(f"{n} ({a}/{t})" if t else str(n))
    if yok:
        yield "sayı", KESIN, "Arapçadaki sayının Türkçesi yok: " + ", ".join(yok)
    if az:
        yield "sayı", IPUCU, "sayı Türkçede daha az geçiyor (Arapçada/Türkçede kaç kez): " + ", ".join(az)


INNEMA, ILLA = r" [وف]?[إا]نما(?= )", r" [وف]?إلا(?= )"
# "Ancak, …" cümle başında çoğunlukla "fakat" demektir; hasr sayılmaz (bk. hasr)
HASR_TR = (r"\bancak\b|yalniz|sadece|ibaret|olsa olsa|sirf|munhasir|(?:den|dan|ten|tan) baska|bir tek|"
           r"ya da (?:hic|degil)")
ISTISNA_TR = HASR_TR + (r"|disinda|haric|mustesna|istisna|(?:madik|medik|dik|duk|tik|tuk)ca\b|olmadan|baskasin|aksi takdirde|"
                        r"aksi halde|ne var ki|su var ki|asagisi|baska bir sey|(?<!m[iu] )\byoksa\b|yok(?:tur)? ki")


def hasr(b):
    ar = ar_yalin(b["ar"])
    tr = tr_yalin(re.sub(r"(^|[.!?:…][\"”’]?\s+)Ancak\b", r"\1Fakat", b["duz"]))
    n, m = _say(INNEMA, ar), _say(ILLA, ar)
    h, i = _say(HASR_TR, tr), _say(ISTISNA_TR, tr)
    i += min(_say(r" [وف]?إلا أن(?:ه|ها|هم|نا|ك|ي)?(?= )", ar), _say(r"fakat|bununla birlikte|su kadar var ki", tr))
    if n > h:
        yield "hasr", IPUCU, f"إنما {n}, Türkçede \"ancak, yalnız…\" {h}: {_baglam(INNEMA, ar)}"
    elif m and n + m > i:
        yield "istisna", IPUCU, f"إلا {m}" + (f" ve إنما {n}" if n else "") + f", Türkçede karşılığı {i}: {_baglam(ILLA, ar)}"


KULL = re.compile(r"(?<![\u0621-\u0652])(?:[وف]\u064E)?(?:[بلك][\u064B-\u0652]*)?(?:ال)?كُل[\u064B-\u0652]*"
                  r"(?:[اهمنك][\u064B-\u0652]*){0,3}(?![\u0621-\u0652])")
CEMI = r" [وف]?[بلك]?(?:ال)?(?:جميع|سائر|كافة|عامة)(?:ه|ها|هم|هما|هن|نا|ا)?(?= )"
HEPSI_TR = r"\bher|butun|\btum|\bhep|hicbir|hic bir|tamam|genel|diger|oteki|obur|topluca|birlikte"
KISMI = {  # Arapça: Türkçede bunlardan hiçbiri yoksa sorulur
    "بعض": (r" [وف]?[بلك]?(?:ال)?بعض(?:ه|ها|هم|هما|نا|ا)?(?= )", r"\bbaz|bir kism|bir kesim|\bkimi|birbir|\bbiri|bir bolum|birkac|bir kac|icinden"),
    "أكثر": (r" [وف]?[بلك]?(?:ال)?أكثر(?:ه|ها|هم)?(?= )", r"cog|\bcok|fazla|ekser|asar|asan|genellikle|en (?:ileri|buyu|ust)|olsa olsa"),
}


def niceleme(b):
    ar, tr = ar_yalin(b["ar"]), tr_yalin(b["duz"])
    harekeli = len(HAREKE.findall(b["ar"])) > len(ar) / 4
    n = (len(KULL.findall(b["ar"])) if harekeli else _say(r" [وف]?[بلك]?كل(?:ه|ها|هم|هما|نا|ا)?(?= )", ar)) + _say(CEMI, ar)
    t = _say(HEPSI_TR, tr)
    if n > t:
        yield "niceleme", IPUCU, f"كل, جميع, سائر {n}, Türkçede \"her, bütün, hepsi…\" {t}"
    for ad, (da, dt) in KISMI.items():
        if re.search(da, ar) and not re.search(dt, tr):
            yield "niceleme", IPUCU, f"{ad} var, Türkçede karşılığı görünmüyor: {_baglam(da, ar)}"


OLUMSUZ_AR = r" (?:[وفأ]?(?:لا|لم|لن|ليس|ليست|ليسوا|لست|لسنا|بلا|عدم|لئلا)(?:ه|ها|هم)?)(?= )"
GAYR_AR = r" (?:[وف]?[بل]?(?:من )?(?:غير|دون))(?:ه|ها|هم|هما)?(?= )"
# Türkçesi olumsuz olmayabilen kalıplar: "mutlaka", "en azından", "ya … ya da", "ne … ne de" (ولا + isim)
KALIP_AR = (r" [وف]?(?:لا|لم يكن|ليس) (?:من )?بد(?= )| [وف]?لا (?:محالة|سيما|غير|جرم|أقل)(?= )|"
            r" [وف]?(?:لا|لم|ليس|ليست) (?:يخلو|تخلو|يخل|تخل)(?= )| ولا (?![يتن][\u0621-\u064A]{2})[\u0621-\u064A]+")
_SON = r"(?![a-zçğıöşüâîû])"
OLUMSUZ_TR = re.compile("|".join((
    r"değil", r"\byok(?!sa\b)", r"(?<!m[ıiuü] )\byoksa\b", r"imkânsız", r"muhal", r"aksine", r"gayr", r"\bne\b[^.;:]*\bne\b",
    r"[a-zçğıöşüâîû](?<!yal)(?:sız|siz|suz|süz)(?:ca|ce|d[ıiuü]r|l[ıiuü][kğ]\w*|[ıiuü]n)?" + _SON,
    r"m[ıiuü]yor", r"(?<!\bna)m[ae]z(?:l[ae]r(?:s[ae]\w*)?|d[ıi]\w*|s[ae]\w*|ken|l[ıi][kğ]\w*|d[ae]n|s[ıi]n(?:[ıi]z)?|m[ıi]ş\w*)?" + _SON,
    r"m[ae](?:d[ıi]\w*|m[ıi]ş\w*|y[ae]n\w*|y[ae]c[ae]\w*|y[ıi]p|y[ıi]nc[ae]|y[ae]r[ae]k|y[ae]bil\w*|ks[ıi]z[ıi]n|m[ae]\w+|y[ıi]z|s[ıi]nl[ae]r)" + _SON,
    r"[a-zçğıöşüâîû]m[ae](?:s[ıi]n|d[ae]n|s[ae](?:[kmn]|yd[ıi]\w*|l[ae]r)?|y[ıi]n)" + _SON)))
GAYR_TR = r"başka|dışında|aşağı|daha az|diğer|öteki|hariç|yaln[ıi]z|\bancak\b|bilakis"


def _hasr_olumsuzlari(ar):
    """'لا … إلا' kalıbında إلا'dan önceki on iki kelimede kalan olumsuzluklar: Türkçede olumlu fiil ve "ancak" ile verilebilir."""
    w, n = ar.split(), 0
    for i, x in enumerate(w):
        if re.fullmatch(r"[وف]?إلا", x):
            n += len(re.findall(OLUMSUZ_AR, " " + " ".join(w[max(0, i - 12):i]) + " "))
    return n


def olumsuzluk(b):
    ar = ar_yalin(re.sub("[وف]?\u064E?لِمَ(?![\u0621-\u0652])", " ", b["ar"]))  # لِمَ: "niçin", olumsuzluk değil
    tr = KOSELI.sub(" ", b["duz"]).replace("İ", "i").replace("I", "ı").lower()  # köşeli ekteki olumsuzluk mütercimindir
    gayr = _say(GAYR_AR, ar)
    n = _say(OLUMSUZ_AR, ar) + gayr - min(gayr, _say(GAYR_TR, tr))
    esnek = _say(KALIP_AR, ar) + (_hasr_olumsuzlari(ar) if re.search(HASR_TR, tr_yalin(b["duz"])) else 0)
    t = len(OLUMSUZ_TR.findall(tr))
    if n - esnek > t:
        yield "olumsuzluk", IPUCU, f"olumsuzluk Arapçada en az {n - esnek}, Türkçede {t}: {_baglam(OLUMSUZ_AR, ar, 3)}"


KAD = r" [وف]?قد (?:لا )?ي[\u0621-\u064A]+(?= )"


def ihtimal(b):
    ar = ar_yalin(b["ar"])
    if re.search(KAD, ar) and not re.search(r"bazen|kimi|zaman zaman|[ae]bil|mumkun|\bbaz|vardir|olur ki|ihtimal|nadir|belki|cogu", tr_yalin(b["duz"])):
        yield "ihtimal", IPUCU, f"قد + muzâri (bazen, -ebilir) karşılığı görünmüyor: {_baglam(KAD, ar)}"


ADLAR = {  # hemzesi duran Arapça: sadeleşmiş Türkçe; "على" ile "علي" gibi karışanlar alınmadı
    "أب[ويا] بكر": "ebu ?bekir", "عثمان": "osman", "ابن عباس": "(?:ibn|b.) abbas", "ابن عمر": "(?:ibn|b.) omer",
    "ابن مسعود": "(?:ibn|b.) ?mes.?ud", "عائشة": "aise", "أم سلمة": "ummu seleme", "أب[ويا] هريرة": "ebu hureyre",
    "معاذ": "muaz", "أب[ويا] موسى": "ebu musa", "ابن الزبير": "zubeyr", "أب[ويا] حنيفة": "ebu hanife", "الشافعي": "safi",
    "أب[ويا] يوسف": "ebu yusuf", "ابن حنبل": "hanbel", "الغزالي": "gazal", "الجويني": "cuveyn", "الكرخي": "kerh",
    "جبريل": "cebrail|cibril", "إبليس": "iblis", "إبراهيم": "ibrahim", "عيسى": "isa|mesih", "فرعون": "firavn|firavun",
    "مكة": "mekke", "بغداد": "bagda[dt]",
}


def adlar(b):
    ar, tr = ar_yalin(b["ar"]), tr_yalin(b["duz"])
    eksik = [f"{_baglam(' [وف]?[بلك]?(?:' + da + ')(?= )', ar, 0).split('…')[0]} {n}/{_say(dt, tr)}" for da, dt in ADLAR.items()
             for n in [_say(" [وف]?[بلك]?(?:" + da + ")(?= )", ar)] if n and not re.search(dt, tr)]
    if eksik:
        yield "ad", IPUCU, "Türkçede geçmeyen ad (Arapçada/Türkçede kaç kez): " + ", ".join(eksik)


# ---------------------------------------------------------------- yalnız Türkçe cümle

KISALTMA = re.compile(r"\b(Hz|bk|no|vb|vd|çev|thk|yay|[bcsö])\. ")
CUMLE_SONU = re.compile(r"(?<=[.!?…])[\"”’]*\s+(?=[A-ZÇĞİÖŞÜÂÎÛ\"“‘\[(])")


def cumleler(t):
    """Düz Türkçeyi cümlelere ayırır; vefat yılı ve kaynak ayraçları sayılmasın diye çıkarılır, kısaltma cümleyi bölmez."""
    t = re.sub(r"\s*\((?:ö\.|no\.)[^)]*\)", "", t)
    t = re.sub(r"\s*\[[^\[\]]*(?:\d+\s*/\s*\d+|no\.)[^\[\]]*\]", "", t)
    return [c.strip() for c in CUMLE_SONU.split(KISALTMA.sub(r"\1 ", t)) if c.strip()]


ZAMIRLER = {
    "o": r"\b[Oo]\b(?![’'])(?! (?:hâlde|halde|zaman|takdirde|gün|iki|kişi|kimse|haber|şey|hüküm|tek|durumda|vakit|kadar|sıra))",
    "onu": r"\b[Oo]nu\b", "ona": r"\b[Oo]na\b", "onun": r"\b[Oo]nun\b", "ondan": r"\b[Oo]ndan\b", "onda": r"\b[Oo]nda\b",
    "onunla": r"\b[Oo]nunla\b", "onlar": r"\b[Oo]nlar(?:ı|a|ın|dan|da|la)?\b", "bunu": r"\b[Bb]un(?:u|a|dan|da)\b",
    "bunun": r"\b[Bb]unun\b(?! gibi| için| üzerine)", "bunlar": r"\b[Bb]unlar(?:ı|a|ın|dan|da)?\b",
    "kendisi": r"\b[Kk]endi(?:si|sine|sini|sinin|sinden|leri|lerine|lerini|lerinin)\b",
}
ISIM_FIIL = r"\w+(?:m[ae]s[ıi]|[dt][ıiuü]ğ[ıiuü])(?:n[ıi]n?|n[ae]|nd[ae]n?|yl[ae])?\b"
UZUN_CUMLE, KOSELI_COK, ZINCIR_COK = 45, 4, 6


def cumle_denetimi(b):
    """Zamir yığını, çok uzun cümle, köşeli ek yığını, isim-fiil zinciri: çeviri kokusunun mekanik izleri."""
    for c in cumleler(b["duz"]):
        ad = "“" + " ".join(c.split()[:9]) + "…”"
        dis = KOSELI.sub(" ", c)
        z = Counter({k: _say(d, dis) for k, d in ZAMIRLER.items()})
        top = sum(z.values())
        if (top >= 4 and len([1 for v in z.values() if v]) >= 3) or z["o"] >= 2:
            yield "zamir", IPUCU, f"{top} zamir ({', '.join(f'{k} {v}' for k, v in z.items() if v)}); kime döndüğü belli mi? {ad}", c
        n = _say(r"[^\W\d_]+", c)
        if n > UZUN_CUMLE:
            yield "uzun cümle", IPUCU, f"{n} kelime {ad}", c
        if _say(KOSELI, c) >= KOSELI_COK:
            yield "köşeli ek", IPUCU, f"{_say(KOSELI, c)} köşeli ek; cümle ekle ayakta duruyor olabilir {ad}", c
        if _say(ISIM_FIIL, c) >= ZINCIR_COK:
            yield "isim-fiil", IPUCU, f"{_say(ISIM_FIIL, c)} isim-fiil (-ması, -dığı) art arda {ad}", c


ZAMIRLE_BAS = re.compile(r"(?:O|Onu|Ona|Onun|Bunu|Buna|Bunun|Bunlar|Onlar|Kendisi)\b")


# ---------------------------------------------------------------- toplama

DENETIMLER = (saygi, ayet, sayi, hasr, niceleme, olumsuzluk, ihtimal, adlar)


def _uzunluk(birimler, k):
    """Türkçe/Arapça kelime oranı kitabın kendi ortasından çok sapan paragraflar: atlanmış ya da şişmiş olabilir."""
    def kelime_ar(s):
        def ac(m):
            metin = (k.ayetler.get(m.group(1).split("|")[0].strip()) or ("", ""))[0]
            return " " + (metin or "ك " * 12) + " "
        return _say("[\u0621-\u064A][\u0621-\u0652\u0670]*", re.sub(r"\{ayet:([^}]*)\}", ac, s))
    oran = []
    for b in birimler:
        a = kelime_ar(b["ar"])
        if a >= 15:
            oran.append((_say(r"[^\W\d_]+", " ".join(cumleler(KOSELI.sub(" ", b["duz"])))) / a, b))
    if len(oran) < 12:
        return []
    orta = statistics.median(o for o, _ in oran)
    return [(b, "uzunluk", IPUCU, f"Türkçe/Arapça kelime oranı {o:.2f}, kitabın ortası {orta:.2f}: "
             + ("cümle düşmüş olabilir" if o < orta else "fazla açılmış ya da eklenmiş olabilir"), "")
            for o, b in oran if o < orta * 0.62 or o > orta * 1.6]


def tamam_listesi(klasor):
    """sozluk.yaml'daki 'karsilastirma_tamam': bakılıp doğru bulunan ipuçları → [(denetim, Türkçe parça, kullanıldı)]."""
    from pathlib import Path

    import yaml
    yol = Path(klasor) / "sozluk.yaml"
    d = (yaml.safe_load(yol.read_text(encoding="utf-8")) or {}) if yol.exists() else {}
    out = []
    for x in d.get("karsilastirma_tamam") or []:
        ciftler = x.items() if isinstance(x, dict) else [str(x).partition(":")[::2]]
        out += [[tr_yalin(str(ad)).strip(), _iz(str(parca)), 0] for ad, parca in ciftler]
    return out


def karsilastir(k):
    """→ {"bulgular": [(birim adı, satır, denetim, işaret, açıklama)], "tamam": sayı, "bosta": [eşleşmeyen kayıtlar], "birim": n}"""
    dip = {fid: " ".join(m for _, m in ps) for fid, ps in k.dipnotlar.items()}
    kaynak = (k.kaynak_dosya.read_text(encoding="utf-8") if k.kaynak_dosya else "").splitlines()
    birimler = [b for b in ham_birimler(k) if b["tur"] != "ayet"]  # âyet kutusunun meali seçilmiş mealdir, bizim cümlemiz değil
    for b in birimler:
        b["duz"] = re.sub(r"\s+", " ", duz(b["tr"], k))
        b["dipnot"] = " ".join(dip.get(f, "") for f in DN.findall(b["tr"]))
        bas = re.sub(r"\s+", " ", b["tr"])[:60]
        b["satir"] = next((i for i, s in enumerate(kaynak[b["satir"] - 1:], b["satir"]) if s.strip() and bas.startswith(s.strip()[:60])), b["satir"])
    atifli = any(_ayetler_tr(b["tr"] + " " + b["dipnot"]) for b in birimler)
    ham = []
    for b in birimler:
        for d in DENETIMLER:
            if d is ayet and not atifli:  # kitapta (Sûre s/a) atfı hiç kullanılmamışsa karşılaştırılacak bir şey yok
                continue
            ham += [(b, *x, "") for x in d(b)]
        ham += [(b, *x) for x in cumle_denetimi(b)]
    ham += _uzunluk(birimler, k)
    tamam, bulgular, bakilmis = tamam_listesi(k.klasor), [], 0
    for b, denetim, isaret, aciklama, cumle in ham:
        metin = f" {_iz(cumle or b['duz'])} "
        kayit = next((t for t in tamam if t[0] == tr_yalin(denetim) and t[1] and f" {t[1]} " in metin), None)
        if kayit:
            kayit[2] += 1
            bakilmis += 1
        else:
            bulgular.append((b["ad"], b["satir"], denetim, isaret, aciklama))
    for fid, ps in k.dipnotlar.items():
        if ps and ZAMIRLE_BAS.match(duz(ps[0][1], k)):
            bulgular.append((f"dipnot {fid}", "", "dipnot", IPUCU, "zamirle başlıyor; okuyan dipnotu tek başına okur: neyden söz edildiğini yazın"))
    return {"bulgular": bulgular, "tamam": bakilmis, "bosta": [f"{t[0]}: {t[1]}" for t in tamam if not t[2]],
            "birim": len(birimler), "kaynak": kaynak_kiyasi(k)}


# ---------------------------------------------------------------- kitaptaki Arapça ile çekilen kaynak metin

KAYNAK_METIN = "arapca-metin.md"
BASLIK_EN_COK = 15  # bölümün başında, kitapta ayrı yazılan en çok bu kadar kelime başlıktır


def _kelimeler(s):
    return re.sub("[^\u0621-\u0652\u0670§]", " ", s).split()


def kaynak_kiyasi(k):
    """Kitaptaki iki dilli Arapça, klasördeki arapca-metin.md ile harekesine kadar aynı mı? Dosya yoksa None.
    → {"kelime": n, "ayet": n, "baslik": kitapta ayrı yazılmış kısa başlık sayısı, "fark": [(yer, tür, kitapta, kaynakta)]}"""
    yol = k.klasor / KAYNAK_METIN
    if not yol.exists():
        return None
    s = re.sub(r"<!--.*?-->", " ", yol.read_text(encoding="utf-8"), flags=re.S)
    s = re.sub(r"(?m)^#.*$", " ", s)
    ayet_k = re.findall(r"\{([^{}]*)\}", s)
    s = re.sub(r"\[[^\[\]]*:[^\[\]]*\]", " ", re.sub(r"\{[^{}]*\}", " § ", s))  # {âyet} [sûre: no]
    kaynakta = _kelimeler(s)
    kitapta, yer, ayet = [], [], []
    for b in k.bloklar:
        if b["tur"] != "paralel":
            continue
        ad = duz(b.get("tr_baslik") or "", k) or f"satır {b['satir']}"
        for i, p in enumerate(b["ar"], 1):
            for m in re.finditer(r"\{ayet:([^}]*)\}", p):
                ref = m.group(1).split("|")[0].strip()
                ayet.append((f"{ad} ¶{i}", ref, (k.ayetler.get(ref) or ("", ""))[0]))
            w = _kelimeler(re.sub(r"\{ayet:[^}]*\}", " § ", p))
            kitapta += w
            yer += [(ad, i, j) for j in range(len(w))]
    fark, baslik = [], 0
    for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, kitapta, kaynakta, autojunk=False).get_opcodes():
        if op == "equal" or a1 >= len(kitapta):  # kitabın bittiği yerden sonrası henüz çevrilmemiştir
            continue
        ad, i, j = yer[a1]
        if op == "insert" and i == 1 and j == 0 and b2 - b1 <= BASLIK_EN_COK:
            baslik += 1
            continue
        fark.append((f"{ad} ¶{i}", {"insert": "kitapta yok", "delete": "kaynakta yok"}.get(op, "farklı"),
                     " ".join(kitapta[a1:a2][:12]), " ".join(kaynakta[b1:b2][:12])))
    if kitapta.count("§") == len(ayet) and len(ayet_k) >= len(ayet):
        sade = lambda x: re.sub("[\\sاويء]", "", ar_sade(x))  # resm-i Osmânî ile imlâî yazım farkı sayılmasın
        for (a_yer, ref, a), b in zip(ayet, ayet_k):
            if a and difflib.SequenceMatcher(None, sade(a), sade(b), autojunk=False).ratio() < 0.9:
                fark.append((a_yer, f"âyet {ref}", a[:90], b[:90]))
    return {"kelime": len(kitapta), "ayet": len(ayet), "baslik": baslik, "fark": fark}


CUMLE_DENETIMLERI = ("zamir", "uzun cümle", "köşeli ek", "isim-fiil", "dipnot")


def rapor_satirlari(s):
    """Tahlil raporunun 'Mekanik karşılaştırma' bölümü."""
    b = s["bulgular"]
    t = ["## Mekanik karşılaştırma", "",
         "Arapça ile Türkçe paragraf paragraf sayılarak karşılaştırıldı. **✗** sayılabilen farktır, hemen bakın. **?** ipucudur: "
         "Arapçasını açın, cümle doğruysa dokunmayın; doğal Türkçeyi ipucunu susturmak için bozmayın. Bakılıp doğru bulunanı "
         "`sozluk.yaml` içindeki `karsilastirma_tamam` listesine yazın.", ""]
    ky = s.get("kaynak")
    if ky:
        t += [f"**Kitaptaki Arapça ile `{KAYNAK_METIN}`:** {ky['kelime']} kelime ve {ky['ayet']} âyet karşılaştırıldı, "
              + (f"{len(ky['fark'])} fark var:" if ky["fark"] else "fark yok.")
              + (f" Kitapta ayrı yazılmış {ky['baslik']} başlık sayılmadı." if ky["baslik"] else ""), ""]
        if ky["fark"]:
            t += ["| Yer | Tür | Kitapta | Kaynakta |", "|---|---|---|---|"]
            t += ["| " + " | ".join(x.replace("|", "/") for x in f) + " |" for f in ky["fark"]] + [""]
    if not b:
        t += ["Sayılabilen fark ve bakılmamış ipucu yok.", ""]
    for baslik, secim in () if not b else (("Arapça ile Türkçe arasında", [x for x in b if x[2] not in CUMLE_DENETIMLERI]),
                          ("Türkçe cümle", [x for x in b if x[2] in CUMLE_DENETIMLERI])):
        t += [f"### {baslik}: {len(secim)}", ""]
        if secim:
            t += ["| | Yer | Satır | Denetim | Bulgu |", "|---|---|---|---|---|"]
            t += [f"| {i} | {ad} | {satir} | {d} | {m.replace('|', '/')} |"
                  for ad, satir, d, i, m in sorted(secim, key=lambda x: x[3] != KESIN)]
            t.append("")
    if s["tamam"]:
        t += [f"Bakılıp doğru bulunmuş ipucu: {s['tamam']} (`karsilastirma_tamam`).", ""]
    if s["bosta"]:
        t += ["`karsilastirma_tamam` içinde artık hiçbir ipucuyla eşleşmeyen kayıtlar (metin değişmiş; yeniden bakın ya da silin): "
              + "; ".join(s["bosta"]), ""]
    return t
