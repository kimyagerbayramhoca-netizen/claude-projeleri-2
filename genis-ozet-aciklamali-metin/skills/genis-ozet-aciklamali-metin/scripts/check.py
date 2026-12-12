# check.py — teslimden önce içerik denetimi: eksik cümle, dipnot, yapı, âyet atfı, isim, sayı, biçim
# Kullanım: python3 -I check.py <kaynak.txt> <içerik_klasörü> ["atlanacak satır regex'i"]
#   metin*.txt varsa Açıklamalı Tam Metin, ozet*.txt varsa Geniş Özet denetlenir (ikisi de varsa ikisi de).
#   <kaynak.txt>: kitaptan çıkarılan metin. Yalnızca Geniş Özet yapılıyorsa temizlenmiş metin verilir.
#   Geniş Özet denetimi, metin*.txt varsa kaynak yerine onu (temiz kitap metni + dipnotlar) esas alır.
#   "•" ile başlayan her bulgu tek tek incelenir: gerçekten eksik ya da yanlış olan düzeltilir, yanlış
#   alarm olduğu görülen geçilir. Çıktının sonundaki SONUÇ satırı incelenecek madde sayısını verir.
import glob
import os
import re
import sys
import unicodedata
from collections import Counter

src_path, cdir = sys.argv[1], sys.argv[2]
skip = re.compile(sys.argv[3] if len(sys.argv) > 3 else r"^\s*\d+\s*\||\|\s*\d+\s*$")  # OCR sayfa başlığı: "12| ..." / "...|13"
natural = lambda p: [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", p)]
ESC = "\x01"
AR = re.compile("[؀-ۿݐ-ݿࢠ-ࣿﭐ-﷿ﹰ-﻿]")
LATIN = re.compile(r"[A-Za-zÇĞİÖŞÜçğıöşüÂÎÛâîû]")
FOUND = 0


def load(pattern):
    out = []
    for f in sorted(glob.glob(os.path.join(cdir, pattern)), key=natural):
        for i, line in enumerate(open(f, encoding="utf-8-sig"), 1):
            line = line.rstrip("\r\n")
            if line.strip():
                tag, _, rest = line.replace("\\|", ESC).partition("|")
                out.append((f"{os.path.basename(f)}:{i}", tag.strip(), rest, line))
    return out


un = lambda s: s.replace(ESC, "|")
flds = lambda rest: [un(x) for x in rest.split("|")]
short = lambda s, n=110: " ".join(s.split())[:n]


def norm(t):  # karşılaştırma biçimi: işaretsiz, küçük harf, yalnız harf-rakam
    t = re.sub(r"-\s*\n?", "", t)
    t = unicodedata.normalize("NFKD", t)
    t = "".join(c for c in t if not unicodedata.combining(c)).lower().replace("ı", "i")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", t)).strip()


def light(t):  # âyet atfı için: işaretsiz, büyük/küçük harf ve noktalama korunur
    t = unicodedata.normalize("NFKD", t)
    t = "".join(c for c in t if not unicodedata.combining(c)).replace("ı", "i")
    return re.sub(r"[’'ʼ`]", "", t)


def sentences(text):  # cümle sayısı ("Hz.", "b.", "r.a." gibi kısaltmalar cümle sonu sayılmaz)
    ends = [m for m in re.finditer(r"(\S+?)[.!?…]+(?=\s+[A-ZÇĞİÖŞÜÂÎÛ])", text)
            if len(re.sub(r"[^A-Za-zÇĞİÖŞÜçğıöşüÂÎÛâîû]", "", m.group(1))) > 3]
    return len(ends) + 1


def report(title, items, limit=40):
    global FOUND
    if not items:
        print(f"✓ {title}: yok")
        return
    FOUND += len(items)
    print(f"• {title}: {len(items)}")
    for x in items[:limit] if limit else items:
        print("    " + x)
    if limit and len(items) > limit:
        print(f"    … ve {len(items) - limit} tane daha")


# ---------------------------------------------------------------- sûreler ve âyet atıfları
SURE = """Fâtiha:7;Bakara:286;Âl-i İmrân:200:ali imran,al imran,alu imran;Nisâ:176;Mâide:120;En'âm:165;A'râf:206;
Enfâl:75;Tevbe:129:bera;Yûnus:109;Hûd:123;Yûsuf:111;Ra'd:43;İbrâhîm:52;Hicr:99;Nahl:128;İsrâ:111;Kehf:110;Meryem:98;
Tâhâ:135:ta-ha;Enbiyâ:112;Hac:78:hacc;Mü'minûn:118;Nûr:64;Furkân:77;Şuarâ:227;Neml:93;Kasas:88;Ankebût:69;Rûm:60;
Lokmân:34;Secde:30;Ahzâb:73;Sebe':54;Fâtır:45;Yâsîn:83:ya-sin;Sâffât:182;Sâd:88;Zümer:75;Mü'min:85:gafir;Fussilet:54;
Şûrâ:53;Zuhruf:89;Duhân:59;Câsiye:37;Ahkâf:35;Muhammed:38;Fetih:29:feth;Hucurât:18;Kâf:45;Zâriyât:60;Tûr:49;Necm:62;
Kamer:55;Rahmân:78;Vâkıa:96;Hadîd:29;Mücâdele:22;Haşr:24;Mümtehine:13:mumtehina;Saf:14;Cuma:11;Münâfikûn:11;
Teğâbün:18;Talâk:12;Tahrîm:12;Mülk:30;Kalem:52;Hâkka:52;Meâric:44;Nûh:28;Cin:28;Müzzemmil:20;Müddessir:56;Kıyâme:40;
İnsân:31:dehr;Mürselât:50;Nebe':40;Nâziât:46;Abese:42;Tekvîr:29;İnfitâr:19;Mutaffifîn:36;İnşikâk:25;Bürûc:22;Târık:17;
A'lâ:19;Gâşiye:26;Fecr:30;Beled:20;Şems:15;Leyl:21;Duhâ:11;İnşirâh:8:serh;Tîn:8;Alak:19;Kadr:5;Beyyine:8;
Zilzâl:8:zelzele;Âdiyât:11;Kâria:11;Tekâsür:8;Asr:3;Hümeze:9;Fîl:5;Kureyş:4;Mâûn:7;Kevser:3;Kâfirûn:6;Nasr:3;
Tebbet:5:leheb,mesed;İhlâs:4;Felak:5;Nâs:6"""
squash = lambda s: re.sub(r"[\s\-]+", "", s).lower()
SNAME, SCOUNT, ALIAS = {}, {}, {}
for i, item in enumerate(SURE.replace("\n", "").split(";"), 1):
    name, cnt, *alias = item.split(":")
    SNAME[i], SCOUNT[i] = name, int(cnt)
    for v in [light(name).lower()] + (alias[0].split(",") if alias else []):
        ALIAS[squash(v)] = i
assert len(SNAME) == 114 and sum(SCOUNT.values()) == 6236
_variants = sorted({light(SNAME[i]).lower() for i in SNAME} | {a for item in SURE.replace("\n", "").split(";")
                    for a in (item.split(":")[2].split(",") if item.count(":") == 2 else [])}, key=len, reverse=True)
# Sûre adı büyük harfle başlamalı ("Tûr 52/3" evet, "bu tür 3 kısımdır" hayır); harf eşleşmesi büyük/küçük duyarsız
NAMES = "(?=[A-Z])(?i:" + "|".join(re.sub(r"(?:\\ |\\-|\s|-)+", r"[\\s\\-]*", re.escape(v)) for v in _variants) + ")"
PFX = r"(?:[Ee][lnsdtrz]\s*-\s*)?"
RANGE = r"(?:\s*-\s*(\d{1,3}))?"
PAT_A = re.compile(rf"(?<![\d/])(\d{{1,3}})\s*/\s*{PFX}({NAMES})(?![A-Za-z])\s*[,:]?\s*(\d{{1,3}}){RANGE}")
PAT_B = re.compile(rf"(?<![A-Za-z]){PFX}({NAMES})(?![A-Za-z])(?:\s+[Ss]uresi)?\s*[,:]?\s*(\d{{1,3}})\s*[/:]\s*(\d{{1,3}}){RANGE}")
PAT_C = re.compile(rf"(?<![A-Za-z]){PFX}({NAMES})(?![A-Za-z])(?:\s+[Ss]uresi(?:nin)?)?\s*[,:]?\s*(\d{{1,3}})(?!\s*[\d/:]){RANGE}")
PAT_D = re.compile(rf"(?<![\d/])(\d{{1,3}})\s*[/:]\s*(\d{{1,3}}){RANGE}")


def sure_of(name):
    return ALIAS.get(squash(name))


def ayah_refs(text, box=False, quoted=None):
    """Metindeki âyet atıfları: (başlangıçlar, kapsanan âyetler, tutarsız atıflar).
    quoted bir küme verilirse, meali ya da lafzı tırnakla hemen yanında aktarılan âyetler oraya eklenir."""
    t = light(text)
    starts, cover, bad = set(), set(), []

    def add(s, a1, a2, shown, m, strict=True):
        a1 = int(a1)
        a2 = int(a2) if a2 and int(a2) >= a1 else a1
        if not (1 <= a1 <= SCOUNT[s]):
            if strict:
                bad.append(f"{shown} → {SNAME[s]} sûresi {SCOUNT[s]} âyettir")
            return
        starts.add((s, a1))
        cover.update((s, a) for a in range(a1, min(a2, SCOUNT[s]) + 1))
        if quoted is not None and is_quoted(t, m.start(), m.end()):
            quoted.add((s, a1))

    for m in PAT_A.finditer(t):
        s = sure_of(m.group(2))
        if s and int(m.group(1)) != s:
            bad.append(f"{short(m.group(0), 40)} → {SNAME[s]} {s}. sûredir")
        elif s:
            add(s, m.group(3), m.group(4), m.group(0), m)
    for m in PAT_B.finditer(t):
        s = sure_of(m.group(1))
        if s and int(m.group(2)) != s:
            bad.append(f"{short(m.group(0), 40)} → {SNAME[s]} {s}. sûredir")
        elif s:
            add(s, m.group(3), m.group(4), m.group(0), m)
    for m in PAT_C.finditer(t):
        s = sure_of(m.group(1))
        if s:
            add(s, m.group(2), m.group(3), m.group(0), m, strict=False)
    if box:
        for m in PAT_D.finditer(t):
            s = int(m.group(1))
            if 1 <= s <= 114:
                add(s, m.group(2), m.group(3), m.group(0), m)
    return starts, cover, bad


def is_quoted(t, a, b):
    """Atfın hemen önünde tırnak kapanıyor ya da hemen ardından tırnak açılıyorsa âyetin kendisi aktarılıyordur:
    '"…bir günah yoktur" (Bakara 2/198)', '… (Bakara 2/198): "…"', 'Bakara sûresinin 198. âyetinde "…"'."""
    before = t[max(0, a - 160):a]
    k = max(before.rfind('"'), before.rfind("”"), before.rfind("»"))
    if k >= 0 and len(before[k + 1:].split()) <= 4:
        return True
    after = re.split(r"(?<=[.!?])\s", t[b:b + 160], maxsplit=1)[0]
    k = min([i for i in (after.find('"'), after.find("“"), after.find("«")) if i >= 0], default=-1)
    return k >= 0 and len(after[:k].split()) <= 4


fmt_ref = lambda r: f"{SNAME[r[0]]} {r[0]}/{r[1]}"

# ---------------------------------------------------------------- isimler ve sayılar
STOP = set("""allah hz hazret hazreti kuran kur resulullah rasulullah peygamber nebi resul islam musluman muslumanlar arap
arapca turkce bkz bk krs age agm agy vd vb sav as ra bu su ve ile ancak fakat cunku eger hicri miladi cilt sayfa
ebu ebi ibn bin bint ummu umm abdullah muhammed ahmed ali omer rab rabb rabbi hak hakk tanri kitap sunnet cennet
cehennem""".split())
# Türkçe çekim ve yapım ekleri (işaretsiz biçimde): "Hevâzinliler" → "hevazin", "Araptırlar" → "arap"
SUFFIX = sorted("""liler lilar lular luler lerin larin lerden lardan lerce larca leri lari ler lar dirler dirlar tirler
tirlar durlar turlar dir dur tir tur deki daki teki taki yle yla nin nun in un li lu de da te ta den dan ten tan nde nda
ce ca e a i u ye ya yi yu si su""".split(),
                key=len, reverse=True)
WORD = re.compile(r"[A-Za-zÂÎÛâîûÇĞİÖŞÜçğıöşüÊêÔô][\wÂÎÛâîûÇĞİÖŞÜçğıöşü’'ʼ\-]*")
OPENERS = set('.!?:;"“”«»(—–…*[')


def proper_names(text):
    """Cümle başı olmayan büyük harfli kelimeler (ek ve "el-" gibi takılar atılmış hâlde)."""
    found = Counter()
    shown = {}
    for line in text.split("\n"):
        for m in WORD.finditer(line):
            w = m.group(0)
            if not w[0].isupper():
                continue
            before = line[:m.start()].rstrip()
            if not before or before[-1] in OPENERS:
                continue
            base = re.split(r"[’'ʼ]", w)[0].strip("-")
            base = re.sub(r"^(?:[EeIi][lnsdtrzş]|İ[lnsdtrzş])-", "", base)
            n = norm(base).replace(" ", "")
            if len(n) < 3 or stems(n) & STOP or re.fullmatch(r"[ivxlcdm]+", n):
                continue
            found[n] += 1
            shown.setdefault(n, base)
    return found, shown


def stems(n, floor=3):  # kelime ve eklerinden arındırılmış kökleri
    out, cur = {n}, n
    for _ in range(3):
        s = next((s for s in SUFFIX if cur.endswith(s) and len(cur) - len(s) >= floor), None)
        if not s:
            break
        cur = cur[:-len(s)]
        out.add(cur)
    return out


def present(n, haystack):  # ek farkına dayanıklı arama: kelime başında, kök ya da kelimenin kendisi
    return any((" " + s) in haystack for s in stems(n, floor=4))


def numbers(text):
    text = re.sub(r"(?<=\d)[.,](?=\d{3}\b)", "", text)
    return set(re.findall(r"\d+", text))


def without_arabic(s):
    return AR.sub(" ", s)


# ======================================================================
#  AÇIKLAMALI TAM METİN
# ======================================================================
M = load("metin*.txt")
FN = [x for x in load("dipnotlar.txt") if x[1] == "FN"]
fn_text = lambda r: un(r.split("|", 1)[1]) if "|" in r else ""
src_raw = open(src_path, encoding="utf-8-sig").read()
src = "\n".join(line for line in src_raw.split("\n") if not skip.search(line))

if M:
    print("=" * 70 + "\nAÇIKLAMALI TAM METİN\n" + "=" * 70)
    # 1) Kaynaktaki her cümle metinde var mı (kelime çifti örtüşmesi)
    body = [un(r) for (_, t, r, _) in M if t in ("H1", "H2", "S", "P", "L")] + [fn_text(r) for (_, _, r, _) in FN]
    mw = norm(" ".join(body)).split()
    grams = set(zip(mw, mw[1:]))
    # noktalamaya yapışık dipnot rakamı ("denir.1 Haber") cümleleri birleştirmesin; ";" de cümle parçası ayırır
    plain = re.sub(r"(?<=[.,;:!?\"”»)\]])\d{1,3}(?=\s|$)", "", src)
    sents = [s.strip() for s in re.split(r"(?<=[.?!:;])\s+", plain) if len(s.strip()) > 20]
    flag = []
    for s in sents:
        w = norm(s).split()
        if len(w) < 4:
            continue
        bg = list(zip(w, w[1:]))
        cov = sum(g in grams for g in bg) / len(bg)
        if cov < 0.45:
            flag.append(f"{cov:.2f} | {short(s, 170)}")
    print(f"kaynak cümle: {len(sents)}")
    report("kaynakta olup metinde bulunamayan cümle (✎ ile kurulan cümleler normaldir; gerçekten eksik olanı ekle)", flag, limit=None)

    # 2) Dipnotlar: işaretler 1..N sıralı mı, her işaretin metni var mı
    refs = [int(x) for x in re.findall(r"\[\^(\d+)\]", " ".join(x[3] for x in M))]
    defs = [int(r.split("|", 1)[0]) for (_, _, r, _) in FN if r.split("|", 1)[0].strip().isdigit()]
    print(f"dipnot işareti: {len(refs)} | dipnot metni: {len(defs)}")
    fn_bad = []
    if refs != list(range(1, len(refs) + 1)):
        k = next((i for i, (a, b) in enumerate(zip(refs, range(1, len(refs) + 1))) if a != b), len(refs))
        fn_bad.append(f"işaretler 1..N sırasında değil (belge boyunca baştan numarala); ilk sapma {k + 1}. işarette: [^{refs[k] if k < len(refs) else '?'}]")
    fn_bad += [f"metni olmayan işaret: [^{n}]" for n in sorted(set(refs) - set(defs))]
    fn_bad += [f"işareti olmayan dipnot: FN|{n}" for n in sorted(set(defs) - set(refs))]
    fn_bad += [f"iki kez tanımlı dipnot: FN|{n}" for n, c in Counter(defs).items() if c > 1]
    report("dipnot sorunu", fn_bad)

    # 3) Her paragraf grubunun altında açıklama var mı
    pend, bad = [], []
    for (w, t, r, line) in M + [("son", "H1", "SON", "")]:
        if t in ("P", "L"):
            pend.append((w, t, line))
        elif t == "A":
            n_p = sum(1 for x in pend if x[1] == "P")
            words = sum(len(x[2].split()) for x in pend)
            if not pend:
                bad.append(f"{w}: önünde paragraf olmayan açıklama")
            elif len(pend) > 6 or n_p > 2 or words > 320:
                bad.append(f"{pend[0][0]}: {n_p} paragraf, {len(pend)} satır ({words} kelime) tek açıklamayla geçilmiş — "
                           "her paragrafın ya da sıkı bağlı kısa grubun altında açıklama olmalı")
            pend = []
        elif t in ("H1", "H2", "SOZLUK") and pend:
            bad.append(f"{pend[0][0]}: açıklamasız: {short(pend[0][2], 80)}")
            pend = []
    report("yapı sorunu", bad)

    # 4) Biçim
    known = {"OUT", "HEADER", "COVER", "GUIDE", "TOC", "H1", "H2", "S", "P", "L", "AR", "AYET", "A", "N", "SOZLUK", "TERIM"}
    lint = [f"{w}: bilinmeyen etiket {t!r}" for (w, t, _, _) in M if t not in known]
    for (w, t, r, line) in M:
        text = un(r)
        if t in ("H1", "H2", "S", "P", "L", "A", "TERIM") and AR.search(text):
            lint.append(f"{w}: Arapça satır içinde ({t}) — AR, AYET ya da N satırına taşı")
        if t in ("AR", "AYET") and LATIN.search(flds(r)[0]):
            lint.append(f"{w}: {t} satırında Latin harf — yalnızca Arapça ibare girer")
        if t == "AYET" and re.search("[﴾﴿]", text):
            lint.append(f"{w}: ﴿ ﴾ işaretlerini derleyici ekler; içerikten çıkar")
        if t == "N" and AR.search(text.split("||")[0]):
            lint.append(f"{w}: ✎ notunun Türkçe kısmında Arapça — Arapça ibare '||' ile ayrı alana yazılır")
        if t == "A":
            a = text.strip()
            if not re.match(r"\*\*(Yani|Kısacası)\*\*", a):
                lint.append(f"{w}: açıklama **Yani** (ya da **Kısacası**) ile başlamıyor")
            if "**Örneğin**" not in a:
                lint.append(f"{w}: açıklamada **Örneğin** yok")
            if a.startswith("(") or a.endswith(")"):
                lint.append(f"{w}: açıklama parantezini derleyici ekler; içerikten çıkar")
    report("biçim sorunu", lint)

# ======================================================================
#  GENİŞ ÖZET
# ======================================================================
O = load("ozet*.txt")
if O:
    print("=" * 70 + "\nGENİŞ ÖZET\n" + "=" * 70)
    if M:
        ref_text = "\n".join([un(r) for (_, t, r, _) in M if t in ("H1", "H2", "S", "P", "L")] + [fn_text(r) for (_, _, r, _) in FN])
        print("dayanak: metin*.txt + dipnotlar.txt")
    else:
        ref_text = src
        print(f"dayanak: {os.path.basename(src_path)}")
    ref_text = without_arabic(ref_text)

    # Özetin Türkçe metni (Arapça alanlar ve kaynak satırları hariç), satır bilgisiyle
    parts = []  # (yer, etiket, metin)
    for (w, t, r, _) in O:
        f = flds(r)
        if t in ("INTRO", "B1", "B2", "SORU", "CLOSE"):
            parts.append((w, t, un(r)))
        elif t in ("TABLE", "ROW"):
            parts += [(w, t, c) for c in f]
        elif t == "KAVRAM":
            parts.append((w, t, "|".join(f[1:])))
        elif t == "SOZ":
            parts.append((w, t, f[1] if len(f) > 1 else ""))
        elif t in ("KURAN", "HADIS"):
            parts.append((w, t, f[2] if len(f) > 2 else ""))
        elif t == "AKIL":
            parts += [(w, t, x) for x in un(r).split("||")]
    all_ozet = " ".join(without_arabic(un(r)) for (_, t, r, _) in O if t not in ("OUT", "HEADER", "COVER"))
    hay_ozet = " " + norm(all_ozet) + " "
    hay_src = " " + norm(ref_text) + " "

    # 1) Uzunluk: Geniş Özet ayrıntılıdır; kaynağın çok altında kalması atlanmış içerik işaretidir
    ow = len(" ".join(x[2] for x in parts if x[1] not in ("AKIL", "SORU")).split())  # tekrar amaçlı eklentiler sayılmaz
    sw = len(ref_text.split())
    ratio = ow / sw if sw else 0
    print(f"özet: {ow} kelime | dayanak: {sw} kelime | oran: %{ratio * 100:.0f} (geniş özette beklenen %65–85)")
    if sw and ratio < 0.55:
        report("özet kısa görünüyor", [f"oran %{ratio * 100:.0f}: atlanmış konu, görüş ya da rivâyet var mı bak"])
    elif sw and ratio > 1.0:
        report("özet kaynaktan uzun", [f"oran %{ratio * 100:.0f}: kutudaki metin maddelerde tekrar edilmiş ya da kaynakta "
                                       "olmayan açıklama eklenmiş olabilir (çok kısa kaynakta kutular oranı doğal olarak artırır)"])

    # 2) Âyetler: kaynakta meali ya da lafzı aktarılan her âyet özette KURAN kutusuna girer; yalnızca atıf olarak
    #    geçenler (parafraz + parantez içi atıf) en azından bir maddede atfıyla anılır
    src_quoted = set()
    src_starts, src_cover, src_bad = ayah_refs(ref_text, quoted=src_quoted)
    box_starts, box_cover, box_bad = set(), set(), []
    for (w, t, r, _) in O:
        if t == "KURAN":
            f = flds(r)
            st, cov, bad = ayah_refs(f[0] + " " + (f[3] if len(f) > 3 else ""), box=True)
            box_starts |= st
            box_cover |= cov
            box_bad += [f"{w}: {b}" for b in bad]
            if not cov:
                box_bad.append(f"{w}: KURAN kutusunda okunabilir sûre/âyet atfı yok (ör. 4/Nisâ, 59)")
    _, text_cover, _ = ayah_refs(" ".join(without_arabic(x[2]) for x in parts))
    print(f"kaynaktaki âyet atfı: {len(src_starts)} (meali/lafzı aktarılan: {len(src_quoted)}) | özetteki âyet kutusu: {len(box_starts)}")
    report("kaynakta meali ya da lafzı aktarılıp özette KURAN kutusu olmayan âyet (kutuya Arapçasıyla girer)",
           [fmt_ref(r) for r in sorted(src_quoted - box_cover)])
    report("kaynakta atıf olarak geçip özette hiç anılmayan âyet (ilgili maddeye parantez içinde atfıyla ekle)",
           [fmt_ref(r) for r in sorted(src_starts - src_quoted - box_cover - text_cover)])
    report("kaynakta tutarsız âyet atfı (kitaptaki atfı kontrol et; doğrusu ✎ notla belirtilir)", src_bad)
    report("KURAN kutusu atıf sorunu", box_bad)
    if src_starts:
        report("kaynakta atfı bulunamayan âyet kutusu (kaynakta atıfsız geçiyorsa normaldir; geçmiyorsa çıkar)",
               [fmt_ref(r) for r in sorted(box_starts - src_cover)])

    # 3) İsimler: kaynakta geçip özette hiç anılmayan özel isim → atlanmış görüş/rivâyet olabilir
    names, shown = proper_names(ref_text)
    miss = [(n, c) for n, c in names.most_common() if not present(n, hay_ozet)]
    report("kaynakta geçip özette hiç anılmayan isim (kişi, yer, eser, fırka)", [f"{shown[n]} ({c})" for n, c in miss], limit=60)

    # 4) Sadakat: özette olup kaynakta bulunamayan sayı ve isim → uydurma ya da yanlış aktarım olabilir
    src_nums = numbers(ref_text)
    loose = []
    for (w, t, text) in parts:
        text = without_arabic(text)
        nums = sorted({n for n in numbers(text) if len(n) >= 2 and n not in src_nums}, key=lambda x: int(x))
        nm, sh = proper_names(text)
        unknown = [sh[n] for n in nm if not present(n, hay_src)]
        if nums or unknown:
            loose.append(f"{w}: {', '.join(nums + unknown)} | {short(text, 90)}")
    report("özette olup kaynakta bulunamayan sayı/isim (kaynakta ara; yoksa düzelt ya da çıkar)", loose, limit=80)

    # 5) Yapı ve biçim
    known = {"OUT", "HEADER", "COVER", "LEGEND", "TOC", "H1", "H2", "INTRO", "B1", "B2", "KURAN", "HADIS", "KAVRAM", "SOZ",
             "TABLE", "ROW", "ENDTABLE", "NOTE", "AKIL", "SORU", "SRCH", "SRC", "CLOSE"}
    LABEL = re.compile(r"^\**[^.!?:\"“(*]{1,38}\**:\**\s")
    SPEECH = re.compile(r"(ki|der|dedi|demiş|şöyle|söyler|söyledi|buyurdu|buyurur|sordu|cevap verdi|şudur|şunlardır|şöyledir)\**:\s", re.I)
    lint, table_cols = [], None
    for k, (w, t, r, line) in enumerate(O):
        f = flds(r)
        text = un(r)
        if t not in known:
            lint.append(f"{w}: bilinmeyen etiket {t!r}")
        if "[^" in text:
            lint.append(f"{w}: dipnot işareti — Geniş Özet'te dipnot yok; bilgiyi B2 ya da KAVRAM yap")
        if t == "H2" and (k + 1 >= len(O) or O[k + 1][1] != "INTRO"):
            lint.append(f"{w}: H2'den sonra INTRO yok")
        if t == "INTRO" and sentences(text) > 1:
            lint.append(f"{w}: INTRO tek cümle olmalı")
        if t in ("B1", "B2"):
            if LABEL.match(text) and not SPEECH.search(text.split(":")[0].rstrip("*") + ": "):
                lint.append(f"{w}: 'Etiket: içerik' kalıbı — tam cümle yap: {short(text, 60)}")
            if not re.search(r"[.!?…:;)\]”\"»*]\s*$", text):
                lint.append(f"{w}: madde tam cümleyle bitmiyor: …{text.strip()[-40:]}")
        if t in ("H1", "H2", "INTRO", "B1", "B2", "TABLE", "ROW", "SORU", "AKIL", "SRC", "CLOSE") and AR.search(text):
            lint.append(f"{w}: Arapça harf ({t}) — Arapça yalnızca KURAN/HADIS kutusuna ya da NOTE'un '||' alanına girer")
        if t == "KAVRAM" and (AR.search("|".join(f[1:])) or not f[0].startswith("💡 KAVRAM · ")):
            lint.append(f"{w}: KAVRAM biçimi: KAVRAM|💡 KAVRAM · TERİM|tanım (Arapça harf olmadan)")
        if t == "SOZ" and (not f[0].startswith("💬 ") or AR.search("|".join(f[1:]))):
            lint.append(f"{w}: SOZ biçimi: SOZ|💬 KİMİN SÖZÜ|\"söz\"|kaynak (Arapça harf olmadan)")
        if t in ("KURAN", "HADIS"):
            if len(f) != 4:
                lint.append(f"{w}: {t} 4 alan ister, {len(f)} var")
                continue
            label, ar, tr, ref = f
            if not label.startswith("📖 " if t == "KURAN" else "📜 "):
                lint.append(f"{w}: {t} etiketi {'📖' if t == 'KURAN' else '📜'} ile başlamalı")
            if not ar.strip():
                lint.append(f"{w}: {t} kutusunda Arapça yok (yalnızca hiçbir kaynakta bulunamadıysa boş kalır; kaynak satırında belirtilir)")
            elif LATIN.search(ar):
                lint.append(f"{w}: {t} Arapça alanında Latin harf (alanlar kaymış olabilir)")
            if re.search("[﴾﴿«»]", ar):
                lint.append(f"{w}: {t} Arapçasında ﴿ ﴾ / « » işareti — derleyici ekler; çıkar")
            if AR.search(tr):
                lint.append(f"{w}: {t} Türkçe alanında Arapça harf")
            if not ref.strip():
                lint.append(f"{w}: {t} kaynak satırı boş")
        if t == "TABLE":
            table_cols = len(f)
            if table_cols < 2:
                lint.append(f"{w}: TABLE en az iki başlık ister")
        if t == "ROW":
            if table_cols is None:
                lint.append(f"{w}: TABLE olmadan ROW")
            elif len(f) != table_cols:
                lint.append(f"{w}: ROW {len(f)} hücre, başlık {table_cols} — içerikteki düz '|' için '\\|' yaz")
        if t == "ENDTABLE":
            table_cols = None
        if t == "SRC" and " — " not in text:
            lint.append(f"{w}: SRC biçimi: Müellif — Eser")
    tags = [x[1] for x in O]
    if table_cols is not None:
        lint.append("kapanmamış TABLE (ENDTABLE yok)")
    for need in ("COVER", "LEGEND", "SRCH", "CLOSE"):
        if need not in tags:
            lint.append(f"{need} satırı yok")
    report("biçim sorunu", lint)

    # 6) Kaynaklar listesi: metinde italik geçen her eser KAYNAKLAR'da olmalı (metin*.txt varsa)
    if M:
        src_list = " " + norm(" ".join(un(r) for (_, t, r, _) in O if t == "SRC")) + " "
        works = Counter()
        for line in [x[3] for x in M] + [x[3] for x in FN]:
            for m in re.finditer(r"(?<!\*)\*([^*]{3,80})\*(?!\*)", line):
                works[m.group(1).strip()] += 1
        report("metinde geçip KAYNAKLAR'da olmayan eser", [f"{k} ({c})" for k, c in works.most_common()
                                                          if norm(k) and (" " + norm(k)) not in src_list])
        # 7) Bölüm başlıkları: metindeki her H1 özette karşılık bulmalı
        heads = " " + norm(" ".join(un(r) for (_, t, r, _) in O if t in ("H1", "H2"))) + " "
        lost = []
        for (w, t, r, _) in M:
            if t == "H1":
                words = [x for x in norm(re.sub(r"\|\s*ss?\.\s*\d.*$", "", un(r))).split() if len(x) >= 4 and x not in STOP]
                if words and not any(present(x, heads) for x in words):
                    lost.append(f"{w}: {short(un(r), 80)}")
        report("metindeki bölüm başlığı özette görünmüyor", lost)

if not M and not O:
    sys.exit(f"İçerik bulunamadı: {cdir} içinde metin*.txt ya da ozet*.txt yok")
print("=" * 70)
print(f"SONUÇ: {FOUND} incelenecek madde" if FOUND else "SONUÇ: incelenecek bir şey yok")
