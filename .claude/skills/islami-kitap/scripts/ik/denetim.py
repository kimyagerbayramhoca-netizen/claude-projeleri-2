# -*- coding: utf-8 -*-
"""Denetimler: yazım birliği, metin içi âyet atıfları, başlık sırası, saygı ifadeleri; PDF yazı tipi, dipnot ve sayfa denetimi."""
import re
import shutil
import subprocess
from collections import Counter, defaultdict
from itertools import count

from .satir import LUGAT_RE, duz
from .veri import AYET_SAYILARI, SURELER

# İki ayrı kelime olup yalnızca düzeltme işaretiyle ayrılanlar: birlikte görünmeleri yazım hatası değildir.
AYRI_KELIMELER = {"hala", "ala", "alem", "kar", "adet", "aşık", "hal", "dahi", "katil", "rahim", "sura", "kader",
                  "amin", "ilah", "evladı", "hakim", "hakime", "yar", "imam", "nasıl", "alim", "hüküm", "şura"}
SADE = str.maketrans({"â": "a", "î": "i", "û": "u", "ā": "a", "ī": "i", "ū": "u", "Â": "a", "Î": "i", "Û": "u",
                      "’": "'", "‘": "'"})
TR_BUYUK = str.maketrans({"İ": "i", "I": "ı"})
KELIME = re.compile(r"[A-Za-zÇĞİÖŞÜçğıöşüÂÎÛâîûĀāĪīŪūḤḥṢṣḌḍṬṭẒẓ’']+")
SAYGI_ELLE = re.compile(r"\((?:s\.?a\.?v\.?|sav|s\.a\.s\.?|a\.s\.m\.?|a\.s\.?|r\.a\.?|c\.c\.?|k\.s\.?|rh\.?a?\.?)\)", re.I)
METIN_ATIF = re.compile(r"\(\s*([A-ZÂÎÛÇĞİÖŞÜ][\w’'\-âîûāūī]*(?:\s[\w’'\-âîûāūī]+)?)\s+(\d{1,3})\s*/\s*(\d{1,3})(?:\s*[-–]\s*(\d{1,3}))?\s*\)")


AR_BOZUK = [(ad, re.compile(desen)) for ad, desen in (
    ("Farsça yâ (ی yerine ي ya da ى)", "[\u0621-\u064A]\u06CC|\u06CC[\u0621-\u0652]"),
    ("Farsça kâf (ک yerine ك)", "[\u0621-\u0652]\u06A9|\u06A9[\u0621-\u0652]"),
    ("kelime içinde uzatma çizgisi (tatvîl)", "[\u0621-\u0652]\u0640+[\u0621-\u064A]"),
    ("görünmez işaret", "[\u0621-\u0652][\u200B-\u200F\u202A-\u202E\u2066-\u2069\uFEFF]+[\u0621-\u0652]"),
    ("sunum biçimi harf (kopyalanan PDF'den)", "[\uFB50-\uFD3D\uFD50-\uFDCF\uFE70-\uFEFC]"))]


def _duz_tirnak(s):
    """Baştan sona Arapça satırdaki " ya da “ ”: dizgide yanlış yana bakar; Arapça metnin tırnağı « » işaretidir."""
    s = re.sub(r"\{[^{}]*\}|\[\^[^\]]*\]", "", s)
    return bool(re.search('["“”]', s) and re.search("[\u0621-\u064A]", s) and not re.search("[A-Za-zÇĞİÖŞÜçğıöşü]", s))


def _bosluklu_nokta(s):
    """Baştan sona Arapça satırda noktalama işaretinden önceki boşluk ("» ." gibi): işaret satır başına düşebilir."""
    s = re.sub(r"\{[^{}]*\}", "}", re.sub(r"\[\^[^\]]*\]", "", s))
    return bool(re.search(r"\s[.،؛:؟!](?=\s|$)", s) and re.search("[\u0621-\u064A]", s) and not re.search("[A-Za-zÇĞİÖŞÜçğıöşü]", s))


def _kucuk(s):
    return s.translate(TR_BUYUK).lower()


def _birlik(s):
    """Yazım birliği anahtarı: şapkasız, kesmesiz, küçük harfli kelime."""
    return _kucuk(s).translate(SADE).replace("'", "").replace("-", "")


def _sade(s):
    """Ad karşılaştırma anahtarı: ayrıca harf-i tarif (el-, en-…) atılır."""
    return re.sub(r"^(el|es|en|et|er|ez|eş|ed)(?=[a-zçğıöşü])", "", _birlik(s))


SURE_SADE = {_sade(ad): i + 1 for i, ad in enumerate(SURELER)}
SURE_SADE.update({"mumin": 40, "gafir": 40, "fussilet": 41, "hamimsecde": 41, "insan": 76, "dehr": 76,
                  "isra": 17, "beniisrail": 17, "tebbet": 111, "mesed": 111, "insirah": 94, "serh": 94,
                  "kiyame": 75, "kiyamet": 75, "tegabun": 64, "munafikun": 63, "alakal": 96})


def _tum_metin(k):
    parcalar = []
    for b in k.bloklar:
        if b["tur"] in ("p", "baslik"):
            parcalar.append(b["metin"])
        elif b["tur"] == "liste":
            parcalar.extend(b["ogeler"])
        elif b["tur"] == "tablo":
            for r in [b["baslik"]] + b["satirlar"]:
                parcalar.extend(r)
        elif b["tur"] == "paralel":
            parcalar.extend(o[1] for o in b["ogeler"] if o[0] == "tr")
            parcalar.extend(x for x in (b["tr_baslik"], b["kaynak"]) if x)
        elif b["tur"] == "kutu":
            for o in b["ogeler"]:
                if isinstance(o[1], str):
                    if o[0] != "tr" or not b.get("oto_meal"):
                        parcalar.append(o[1])
                else:
                    parcalar.extend(o[1])
            for a in ("kaynak", "baslik"):
                if b.get(a):
                    parcalar.append(b[a])
    for fid, ps in k.dipnotlar.items():
        for t, m in ps:
            parcalar.append(m)
    return parcalar


def _kokler(s):
    """Anlamlı kelimelerin ilk beş harfi: Türkçe ekler karşılaştırmayı bozmasın."""
    return {_birlik(w)[:5] for w in KELIME.findall(s) if len(w) >= 4}


def _tanimsiz_kavramlar(k):
    """İzahın "Kilit kavramlar" maddesinde tanım ilk cümlede geçmiyorsa okur onu ancak kitap sonundaki Lügatçe'de bulur."""
    bulgular, kavramlar = [], False
    for b in k.bloklar:
        if b["tur"] == "baslik":
            kavramlar = _birlik(b["metin"].strip()) == "kilit kavramlar"
        elif b["tur"] == "liste" and kavramlar:
            for oge in b["ogeler"]:
                ilk = _kokler(re.split(r"(?<=[^\s.]{3})[.](?=\s)", LUGAT_RE.sub(" ", oge), maxsplit=1)[0])
                eksik = []
                for m in LUGAT_RE.finditer(oge):
                    tanim = _kokler((m.group(2) or "").strip() or k.lugat.get(m.group(1).strip(), ""))
                    if tanim and len(tanim & ilk) * 3 < len(tanim):
                        eksik.append(m.group(1).strip())
                if eksik:
                    bulgular.append(f"satır {b['satir']}: kilit kavramın tanımı ilk cümlede yok, okur onu yalnız Lügatçe'de bulur → {', '.join(eksik)}")
    return bulgular


def denetle(k):
    bulgular = []
    metinler = _tum_metin(k)
    # 1) yazım birliği
    gruplar = defaultdict(Counter)
    for m in metinler:
        for w in KELIME.findall(duz(m, k)):
            if len(w) >= 3 and _birlik(w) not in AYRI_KELIMELER:
                gruplar[_birlik(w)][w.replace("’", "'")] += 1
    ayri_olabilir = []
    for sayac in gruplar.values():
        bicimler, ozel = Counter(), {}
        for w, n in sayac.items():
            anahtar = _kucuk(w).replace("'", "")
            bicimler[anahtar] += n
            ozel[anahtar] = ozel.get(anahtar, True) and w[0].isupper()  # hep büyük harfle: özel ad olabilir (Zeyd b. Sâbit)
        if len(bicimler) > 1:
            ornek = " / ".join(f"{w} ({n})" for w, n in bicimler.most_common(4))
            sonda = {w[:-1] for w in bicimler if w[-1] in "iî"}  # dini (dîn+i) / dinî: çoğu ayrı kelimedir
            if len(set(ozel.values())) > 1 or (len(sonda) == 1 and all(w[-1] in "iî" for w in bicimler)):
                ayri_olabilir.append(ornek)
            else:
                bulgular.append(f"yazım birliği: aynı kelime farklı yazılmış → {ornek}")
    if ayri_olabilir:
        bulgular.append("yazım birliği: şunlar ayrı kelime ya da özel ad olabilir, bir kez göz atın → " + "; ".join(ayri_olabilir))
    # Arapça karakter sağlığı: gözle görülmeyen, aramayı ve dizgiyi bozan harf ve işaretler
    for no, s in enumerate((k.kaynak_dosya.read_text(encoding="utf-8") if k.kaynak_dosya else "").splitlines(), 1):
        bozuk = [ad for ad, desen in AR_BOZUK if desen.search(s)]
        if _duz_tirnak(s):
            bozuk.append("düz tırnak (« » yazın)")
        if _bosluklu_nokta(s):
            bozuk.append("noktalamadan önce boşluk (bitişik yazın)")
        if bozuk:
            bulgular.append(f"satır {no}: Arapça metinde {', '.join(bozuk)}")
    # Arapça ile Türkçe arasında sayılabilen farklar (ayrıntısı ve ipuçları: tahlil komutu)
    from .karsilastir import KESIN, karsilastir
    bulgular += [f"satır {satir}: {d}: {m}" for _, satir, d, i, m in karsilastir(k)["bulgular"] if i == KESIN]
    # 2) elle yazılmış saygı ifadeleri
    elle = Counter()
    for m in metinler:
        for s in SAYGI_ELLE.findall(m):
            elle[s.lower()] += 1
    if elle:
        bulgular.append("saygı ifadeleri elle yazılmış: " + ", ".join(f"{s} ×{n}" for s, n in elle.most_common())
                        + " → {sav} {as} {ra} {rh} {cc} kullanın; biçim künyedeki saygi_bicimi ile tek elden ayarlanır")
    # 3) metin içindeki (Sûre s/a) atıfları
    for m in metinler:
        for at in METIN_ATIF.finditer(m):
            ad, s, a1, a2 = at.group(1), int(at.group(2)), int(at.group(3)), at.group(4)
            no = SURE_SADE.get(_sade(ad))
            if no is None:
                continue
            if no != s:
                bulgular.append(f"atıf hatası: '{at.group(0)}' — {ad} sûresi {no}. sûredir, {s} yazılmış")
            elif not (1 <= a1 <= AYET_SAYILARI[s - 1]) or (a2 and int(a2) > AYET_SAYILARI[s - 1]):
                bulgular.append(f"atıf hatası: '{at.group(0)}' — {ad} sûresi {AYET_SAYILARI[s - 1]} âyettir")
    # 4) başlık sırası
    onceki = izah_oncesi = 0
    for b in k.bloklar:
        if b["tur"] == "baslik" and b["kisim"] != "acilis":
            if b["seviye"] > onceki + 1 and onceki:
                bulgular.append(f"satır {b['satir']}: başlık seviyesi atlanmış ({'#' * onceki} → {'#' * b['seviye']})")
            onceki = b["seviye"]
        elif b["tur"] == "kisim":
            onceki = 0
        elif b["tur"] == "izah_bas":  # izah başlığı ikinci seviye sayılır: içindeki '###' atlama değildir
            izah_oncesi, onceki = onceki, 2
        elif b["tur"] == "izah_son":
            onceki = izah_oncesi
    if not any(b["tur"] == "baslik" and b["seviye"] == 1 for b in k.bloklar):
        bulgular.append("kitapta hiç '#' bölüm başlığı yok: içindekiler ve üst başlıklar boş kalır")
    # 5) kilit kavramlar: lugat işareti sayfada yalnız kelimeyi gösterir, tanım satır içinde de yazılmalıdır
    bulgular.extend(_tanimsiz_kavramlar(k))
    # 6) izahlar: kaynak defteri ve nakil uyarısı
    from . import defter
    dh, du = defter.denetle(k)
    k.hatalar.extend(dh)
    bulgular.extend(du)
    bulgular.extend(defter.kaynakca_denetle(k))
    for a in ("yazar", "yayinevi", "yil"):
        if not k.meta.get(a):
            bulgular.append(f"künye: '{a}' boş (iç kapak ve künye sayfasında eksik görünür)")
    return bulgular


def dipnot_denetle(k, bilgi, neyin="PDF'in"):
    """Sayfa altı dipnotların kesin hataları: metinde işareti olup kendisi basılmayan not; her bölümde (ya da sayfada: künyedeki
    dipnot_numara) 1'den başlayıp atlamadan gitmeyen numara; sayfanın altından taşan not. Numarası atlamayan kayıp da (bölümün
    son notu) işaretinden yakalanır."""
    out = []
    for b in bilgi["dipnotlar"] or []:
        basilan = {no for no, _ in b["notlar"]}
        kayip = {no for no, _, _ in b["isaretler"]} - basilan
        out += [f"kayıp dipnot: {neyin} {s}. sayfasında {no} numaralı işaret var, notun kendisi hiçbir sayfanın altında yok: {bas}"
                for no, s, bas in b["isaretler"] if no in kayip]
        out += [f"taşan dipnot: {neyin} {s}. sayfasında {no} numaralı not sayfa altına sığmıyor, sayfa numarasının üstüne ya da sayfanın dışına taşıyor"
                for no, s in b["tasanlar"]]
        for (no, s), sira in zip(b["notlar"], (x for x in count(1) if x not in kayip)):
            if no != sira:
                out.append(f"dipnot sırası bozuk: {neyin} {s}. sayfasının altında {sira} numaralı not beklenirken {no} numaralı not var")
                break
    return out


def pdf_denetle(yol, k, bilgi):
    out = []
    k.hatalar.extend(dipnot_denetle(k, bilgi))
    if bilgi["dipnotlar"] is None:
        out.append("dipnotlar denetlenemedi (WeasyPrint'in iç yapısı değişmiş): her işaretin notu sayfa altında mı, gözle bakın")
    kayan = [s for b in bilgi["dipnotlar"] or [] for no, s, _ in b["isaretler"] if dict(b["notlar"]).get(no, s) > s]
    if kayan:
        def yerler(sayfalar):
            s = sorted(set(sayfalar))
            return ", ".join(map(str, s[:12])) + ("…" if len(s) > 12 else "")
        ikiz = [s for (_, s), kac in Counter(n for b in bilgi["dipnotlar"] for n in b["notlar"]).items() if kac > 1]
        out.append(f"{len(kayan)} dipnot sayfasına sığmayıp sonraki sayfanın altına kaydı (işaretlerin PDF sayfası: {yerler(kayan)})"
                   + (f"; altında aynı numaradan iki not bulunan sayfalar: {yerler(ikiz)}" if ikiz else "")
                   + ("" if k.meta.get("dipnot_ayni_sayfada") else "; istenmiyorsa künyeye 'dipnot_ayni_sayfada: evet'"))
    if shutil.which("pdffonts"):
        p = subprocess.run(["pdffonts", str(yol)], capture_output=True, text=True)
        satirlar = p.stdout.splitlines()[2:]
        gomulmemis = [s.split()[0] for s in satirlar if len(s.split()) > 4 and s.split()[-5] == "no"]
        if gomulmemis:
            out.append("gömülmemiş yazı tipi: " + ", ".join(gomulmemis) + " (matbaa reddeder)")
        beklenen = {bilgi["yazi_tipi"].replace(" ", "").lower(), "amiri", "amiriquran", "qpchafs", "hafs",
                    str(bilgi.get("arapca_yazi_tipi") or "Amiri").replace(" ", "").lower()}
        yabanci = []
        for s in satirlar:
            ad = s.split()[0].split("+")[-1].replace("-", "").lower() if s.split() else ""
            if ad and not any(ad.startswith(b[:6]) for b in beklenen):
                yabanci.append(s.split()[0].split("+")[-1])
        if yabanci:
            out.append("yedek yazı tipine düşen karakterler var (" + ", ".join(sorted(set(yabanci))) +
                       "): metin yazı tipinde olmayan bir işaret kullanılmış olabilir; önizlemeye bakın")
    n = bilgi["sayfa"]
    if n % 2:
        out.append(f"sayfa sayısı tek ({n}): matbaa son sayfayı boş arka yüz olarak ekler")
    d = bilgi.get("duzen")
    cilt = d.cilt_kod if d else "amerikan"
    if n % 16 and cilt not in ("tel", "spiral"):
        out.append(f"{n} sayfa 16'lık formaya tam bölünmüyor (sonraki kat {n + (16 - n % 16)}); "
                   "matbaa isterse künyeye 'forma: 16' yazın, sona boş sayfa eklenir")
    if cilt == "tel" and n > 64:
        out.append(f"tel dikiş için {n} sayfa fazla (en çok ~64): 'cilt: amerikan' ya da 'cilt: iplik' seçin")
    if cilt in ("amerikan", "iplik") and n < 48:
        out.append(f"{n} sayfalık kitapta karton kapak sırtı çok ince olur; 'cilt: tel' daha uygun olabilir")
    if cilt == "sert" and n < 64:
        out.append(f"{n} sayfa sert kapak için ince; matbaayla görüşün ya da 'cilt: iplik' seçin")
    if cilt == "amerikan" and n > 480:
        out.append(f"{n} sayfalık kalın kitapta tutkallı sırt zorlanır; 'cilt: iplik' önerilir")
    return out


def onizleme_sayfalari(bilgi):
    n = bilgi["sayfa"]
    a = bilgi.get("ana_baslangic") or 1
    s = {1, 2, 3, 4, 5, a, a + 1, a + 2, a + 3}
    for p in list(bilgi.get("bolum_sayfalari", {}).values())[:6]:
        s.add(p)
    s.update({n // 2, n - 1, n})
    return sorted(x for x in s if 1 <= x <= n)
