# -*- coding: utf-8 -*-
"""Ağır metin (akaid, kelâm, fıkıh, usûl, mantık, belâgat) tercümesi için tahlil raporu.

Tercümeyi yapan da denetleyen de insandır (ya da Claude); bu modül yalnızca mekanik kısmı üstlenir:
  1. Terim sözlüğü: Arapçada geçen ıstılahın Türkçede sözlükteki karşılıklardan biriyle verilip verilmediği,
     ve aynı terimin kitap boyunca hep aynı karşılıkla çevrilip çevrilmediği.
  2. Tercih ve şerh kalıpları (el-esah, fî'z-zâhir, kîle, fe-in kîle…): her biri anlamıyla listelenir.
  3. İktibas taraması: Arapçada Kur'ân'dan en az dört kelimelik bir parça var mı (gizli alıntılar).
  4. Tereddüt işaretleri: {tereddut:…} notları (baskıda görünmez) satır numarasıyla toplanır.
  5. Mekanik karşılaştırma (karsilastir.py): salât, sayı, âyet yeri, hasr, olumsuzluk… Arapça ile Türkçede eşit mi;
     belirsiz zamir ve çok uzun cümle var mı.

Sözlükler: assets/sozluk/*.yaml (taslak; uzman onayı gerekir). Kitap klasöründeki sozluk.yaml
aynı biçimde yazılır ve ortak sözlüğün önüne geçer: kullanıcının düzeltmeleri buraya işlenir.
"""
import json
import re
from pathlib import Path

SOZLUK_KLASORU = Path(__file__).resolve().parents[2] / "assets" / "sozluk"
KURAN_YOLU = Path.home() / ".local/share/islami-kitap/kuran-sade.json"
KURAN_URL = "https://api.alquran.cloud/v1/quran/quran-simple-clean"
IKTIBAS_EN_AZ = 4  # kelime

HAREKE = re.compile("[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]")
AR_HARF_DISI = re.compile("[^\u0621-\u064A ]+")
TEREDDUT_RE = re.compile(r"\{teredd[uü]t:([^}]*)\}")
TR_KUCUK = str.maketrans({"İ": "i", "I": "ı", "â": "a", "î": "i", "û": "u", "Â": "a", "Î": "i", "Û": "u",
                          "’": "", "'": "", "‘": ""})


def ar_sade(s: str) -> str:
    """Harekesiz, elif/yâ/tâ-i merbûta birliği sağlanmış, yalnız harf ve boşluktan oluşan Arapça."""
    s = HAREKE.sub("", s or "")
    s = s.translate(str.maketrans({"أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا", "ى": "ي", "ة": "ه", "ؤ": "ء", "ئ": "ء"}))
    s = AR_HARF_DISI.sub(" ", s)
    return re.sub(r"\s+", " ", s).strip()


def tr_sade(s: str) -> str:
    s = (s or "").translate(TR_KUCUK).lower()
    return re.sub(r"\s+", " ", s)


# ---------------------------------------------------------------- sözlük

class Terim:
    def __init__(self, d: dict, alan: str):
        self.ar = [x for x in _liste(d.get("ar")) if x]
        self.tr = [x for x in _liste(d.get("tr")) if x]
        self.tanim = str(d.get("tanim") or "").strip()
        self.not_ = str(d.get("not") or "").strip()
        self.belirsiz = bool(d.get("belirsiz"))
        self.kaynak = str(d.get("kaynak") or "").strip()
        self.alan = alan
        self.tur = str(d.get("tur") or "terim")
        self.desenler = [_ar_desen(ar_sade(a)) for a in self.ar]
        sade = {}
        for t in self.tr:  # "islâm" ile "islam" aynı karşılıktır: şapkasız biçimi bir kez say
            sade.setdefault(tr_sade(t), t)
        self.tr_desenler = [(t, re.compile(r"(?<![a-zçğıöşü])" + _tr_govde(st))) for st, t in sade.items()]

    @property
    def ad(self):
        return self.ar[0]


YUMUSAMA = {"k": "[kğ]", "p": "[pb]", "t": "[td]", "ç": "[çc]"}


def _tr_govde(st: str) -> str:
    """Türkçe karşılığın deseni; sondaki sert ünsüz yumuşayabilir: ortak → ortağı, vâcip → vâcibi."""
    if len(st) > 2 and st[-1] in YUMUSAMA:
        return re.escape(st[:-1]) + YUMUSAMA[st[-1]]
    return re.escape(st)


def _liste(x):
    if x is None:
        return []
    if isinstance(x, (list, tuple)):
        return [str(i).strip() for i in x]
    return [s.strip() for s in str(x).split(",")]


ONEK = r"(?:[وف]?(?:[بك]?ال|لل|[بلك])?)"
SONEK = r"(?:ه|ها|هما|هم|هن|ك|كم|نا|ي|ات|ون|ين|ان|يه|يا|ا)?"  # sondaki ا: tenvin elifi (مستعملا)


def _ar_desen(t: str):
    govde = r"\s+(?:ال)?".join(re.escape(p) for p in t.split())  # ماء مطلق ↔ الماء المطلق
    if t.endswith("ه"):  # tâ-i merbûta: صفه → صفته / صفتها
        govde = f"(?:{govde}|{govde[:-1]}ت(?=ه|ها|هم|هما|ي|ك|نا))"
    return re.compile(rf"(?:^|(?<=\s)){ONEK}{govde}{SONEK}(?=\s|$)")


def sozluk_yukle(alanlar=None, kitap_klasoru=None):
    """Ortak sözlükler (assets/sozluk) + kitabın kendi sozluk.yaml'ı. Kitabınki aynı terimi geçersiz kılar."""
    import yaml
    terimler, adlar = {}, {}
    dosyalar = sorted(SOZLUK_KLASORU.glob("*.yaml"))
    istenen = {a.strip().lower() for a in alanlar} if alanlar else set()
    if alanlar:
        dosyalar = [f for f in dosyalar if f.stem in istenen or f.stem == "kaliplar"]
    dosyalar = [f for f in dosyalar if f.stem != "genel" or "genel" in istenen]  # yalnız izah sınaması ister
    yerel = Path(kitap_klasoru) / "sozluk.yaml" if kitap_klasoru else None
    if yerel and yerel.exists():
        dosyalar.append(yerel)
    for f in dosyalar:
        d = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        alan = d.get("alan") or ("kitap" if f == yerel else f.stem)
        adlar[alan] = d.get("ad") or alan
        for t in d.get("terimler") or []:
            terim = Terim(t, alan)
            if not terim.ar:
                continue
            if f == yerel:  # kitabın terimi, ortak sözlükte aynı yazılışı taşıyan terimlerden o yazılışı alır
                yeni = {ar_sade(a) for a in terim.ar}
                for k, eski in list(terimler.items()):
                    kalan = [a for a in eski.ar if ar_sade(a) not in yeni]
                    if len(kalan) == len(eski.ar):
                        continue
                    del terimler[k]
                    if kalan:
                        eski.ar, eski.desenler = kalan, [_ar_desen(ar_sade(a)) for a in kalan]
                        terimler[ar_sade(kalan[0])] = eski
            terimler[ar_sade(terim.ar[0])] = terim
    return list(terimler.values()), adlar


# ---------------------------------------------------------------- Kur'ân

def kuran_yukle(cevrimdisi=False):
    if KURAN_YOLU.exists():
        return json.loads(KURAN_YOLU.read_text(encoding="utf-8"))
    if cevrimdisi:
        return None
    from .ayet import _indir
    try:
        d = _indir(KURAN_URL)
    except Exception:  # noqa: BLE001
        return None
    v = {f"{s['number']}:{a['numberInSurah']}": a["text"] for s in d["data"]["surahs"] for a in s["ayahs"]}
    KURAN_YOLU.parent.mkdir(parents=True, exist_ok=True)
    KURAN_YOLU.write_text(json.dumps(v, ensure_ascii=False), encoding="utf-8")
    return v


class KuranDizini:
    def __init__(self, veri: dict):
        self.ayet = {k: ar_sade(v).split() for k, v in veri.items()}
        self.dizin = {}
        n = IKTIBAS_EN_AZ
        for k, kel in self.ayet.items():
            for i in range(len(kel) - n + 1):
                self.dizin.setdefault(tuple(kel[i:i + n]), []).append((k, i))

    def tara(self, metin: str):
        """[(arapça parça, 'sûre:âyet', kelime sayısı, aynı uzunlukta geçtiği yer sayısı)]: en uzun eşleşmeler, çakışmasız."""
        kel = ar_sade(metin).split()
        n, i, sonuc = IKTIBAS_EN_AZ, 0, []
        while i <= len(kel) - n:
            en_iyi = None
            for k, j in self.dizin.get(tuple(kel[i:i + n]), []):
                a = self.ayet[k]
                u = n
                while i + u < len(kel) and j + u < len(a) and kel[i + u] == a[j + u]:
                    u += 1
                if not en_iyi or u > en_iyi[2]:
                    en_iyi = [" ".join(kel[i:i + u]), k, u, 1]
                elif u == en_iyi[2]:
                    en_iyi[3] += 1
            if en_iyi:
                sonuc.append(tuple(en_iyi))
                i += en_iyi[2]
            else:
                i += 1
        return sonuc


# ---------------------------------------------------------------- tahlil

def ham_birimler(k):
    """Tahlil birimleri, işaretleri duran ham metinle: iki dilli kutularda paragraf çiftleri (sayılar eşitse), yoksa
    bütün kutu. Her birim: {"ad", "satir", "ar", "tr", "tur"}; tur "paralel" ya da kutunun adı (hadis, dua…)."""
    from .satir import duz
    for b in k.bloklar:
        if b["tur"] == "paralel":
            ad = duz(b.get("tr_baslik") or "", k) or f"satır {b['satir']}"
            ciftler = list(zip(b["ar"], b["tr"])) if len(b["ar"]) == len(b["tr"]) else []
            if len(ciftler) > 1:
                for i, (a, t) in enumerate(ciftler, 1):
                    yield {"ad": f"{ad} ¶{i}", "satir": b["satir"], "ar": a, "tr": t, "tur": "paralel"}
            else:
                yield {"ad": ad, "satir": b["satir"], "ar": " ".join(b["ar"]), "tr": " ".join(b["tr"]), "tur": "paralel"}
        elif b["tur"] == "kutu":
            ar = " ".join(o[1] for o in b["ogeler"] if o[0] == "ar" and isinstance(o[1], str))
            tr = " ".join(o[1] for o in b["ogeler"] if o[0] == "tr" and isinstance(o[1], str))
            if ar and tr:
                ad = duz(b.get("baslik") or "", k) or f"{b['kutu']} (satır {b['satir']})"
                yield {"ad": ad, "satir": b["satir"], "ar": ar, "tr": tr, "tur": b["kutu"]}


def birimler(k):
    """ham_birimler'in (ad, satır, Arapça, düz Türkçe) biçimi: terim ve iktibas taraması bunu kullanır."""
    from .satir import duz
    for b in ham_birimler(k):
        yield b["ad"], b["satir"], b["ar"], duz(b["tr"], k)


def tahlil(k, cevrimdisi=False):
    alanlar = k.meta.get("sozluk")
    alanlar = _liste(alanlar) if alanlar else None
    terimler, alan_adlari = sozluk_yukle(alanlar, k.klasor)
    kv = kuran_yukle(cevrimdisi)
    kd = KuranDizini(kv) if kv else None
    sonuc = {"birimler": [], "kullanim": {}, "alanlar": alan_adlari, "kuran": bool(kd), "terim_sayisi": len(terimler)}
    for ad, satir, ar, tr in birimler(k):
        a_s, t_s = " " + ar_sade(ar) + " ", tr_sade(tr)
        adaylar = []
        for t in terimler:
            m = next((m for d in t.desenler for m in [d.search(a_s)] if m), None)
            if m:
                adaylar.append((t, m))
        # Uzun terim kısasını örter: واجب الوجود varken ayrıca واجب sayılmaz.
        adaylar = [(t, m) for t, m in adaylar
                   if not any(o is not m and o.start() <= m.start() and m.end() <= o.end()
                              and (o.end() - o.start()) > (m.end() - m.start()) for _, o in adaylar)]
        bulunan = []
        for t, m in sorted(adaylar, key=lambda x: x[1].start()):
            karsilik = [ad_ for ad_, d in t.tr_desenler if d.search(t_s)]
            bulunan.append((t, m.group(0).strip(), karsilik))
            if t.tur == "terim" and karsilik:
                sonuc["kullanim"].setdefault(t.ad, []).append((ad, frozenset(karsilik)))
        iktibas = kd.tara(ar) if kd else []
        sonuc["birimler"].append({"ad": ad, "satir": satir, "terimler": bulunan, "iktibas": iktibas})
    sonuc["nispet"] = nispet_tara(k)
    ham = (k.kaynak_dosya.read_text(encoding="utf-8") if k.kaynak_dosya else "").splitlines()
    sonuc["tereddut"] = [(i, m.group(1).strip()) for i, s in enumerate(ham, 1) for m in TEREDDUT_RE.finditer(s)]
    from .karsilastir import karsilastir  # karsilastir bu modülün araçlarını kullanır; döngü olmasın diye burada
    sonuc["karsilastirma"] = karsilastir(k)
    return sonuc


# ---------------------------------------------------------------- izahta müellife nispet

CUMLE = re.compile(r"(?<=[.!?…])\s+(?=[A-ZÇĞİÖŞÜÂÎÛ\"“«(*])")
KAYNAKLI = re.compile(r"\([^()]*\d[^()]*\)|\bs\.\s*\d|\(bk\.")
MUELLIF_BOLUMLERI = ("ne yapıyor", "ne yapiyor", "akış", "akis")


def muellif_adi(k):
    """İzahta müellifi anan kısa ad: künyedeki 'muellif_kisa', yoksa yazarın son kelimesi (el-Gazâlî → Gazâlî)."""
    ad = str(k.meta.get("muellif_kisa") or "").strip()
    if not ad:
        son = (str(k.meta.get("yazar") or "").split() or [""])[-1]
        ad = re.sub(r"^(?:el|es|en|et|er|ez|eş|ed|ed)[-‑]", "", son)
    return ad


def _teknik_bicimler(t):
    """Terimin teknik yazılışları: ilk karşılık ve onun yazım çeşitleri. "gerekçe" gibi gündelik eş anlamlılar sayılmaz."""
    if not t.tr:
        return []
    ana = tr_sade(t.tr[0])[:4]
    return [(tr, d) for tr, d in t.tr_desenler if len(tr) > 3 and tr_sade(tr)[:4] == ana]


def _kitap_sozlugu(klasor):
    import yaml
    yol = Path(klasor) / "sozluk.yaml"
    return (yaml.safe_load(yol.read_text(encoding="utf-8")) or {}) if yol.exists() else {}


def serbest_kelimeler(klasor):
    """Kitabın sozluk.yaml'ındaki 'izah_serbest' listesi: izahta müellife nispet edilse de sorulmayan kelimeler."""
    return {tr_sade(x) for x in _liste(_kitap_sozlugu(klasor).get("izah_serbest"))}


def izah_bicimleri(klasor):
    """Kitabın sozluk.yaml'ındaki 'izah_bicimleri': aynı kelimenin öteki biçimleri (باطل: [بطلان]). Yalnız izah
    sınamasında sayılır; tercüme taramasına katılsa eş yazımlılar (تحريمة "tahrîme" ↔ "haram") yanlış alarm verirdi."""
    d = _kitap_sozlugu(klasor).get("izah_bicimleri") or {}
    return {ar_sade(str(a)): _liste(b) for a, b in d.items()}


def nispet_tara(k):
    """İzahta müellife nispet edilen cümlelerde geçen terimin Arapçası, izahın açıkladığı iki dilli metinde var mı?

    Müellife nispet edilen cümle: "Ne yapıyor?" ve "Akış" altındaki her cümle; öteki alt başlıklarda müellifin adı
    geçen cümle. "Bize göre" içeren birim ve parantezli kaynak ya da sayfa atfı taşıyan cümle sayılmaz. "Sıradaki"
    diye başlayan not kutusu bir sonraki iki dilli kısımla karşılaştırılır.
    Dönen: [(izah, satır, Türkçe terim, [beklenen Arapça], cümle)]
    """
    from .defter import izah_bolgeleri, metin_birimleri
    from .satir import duz
    bolgeler = izah_bolgeleri(k)
    if not bolgeler:
        return []
    alanlar = [f.stem for f in SOZLUK_KLASORU.glob("*.yaml") if f.stem != "kaliplar"]
    terimler, _ = sozluk_yukle(alanlar, k.klasor)
    serbest, oteki = serbest_kelimeler(k.klasor), izah_bicimleri(k.klasor)
    bicimler = {}  # Türkçe yazılış → (desen, [Arapça desenler], [Arapça yazılışlar])
    for t in terimler:
        if t.tur != "terim" or t.belirsiz:
            continue
        for tr, d in _teknik_bicimler(t):
            st = tr_sade(tr)
            if st in serbest:
                continue
            if re.search("[âîû]", tr.lower()):  # şapkalı yazılış şapkasıyla aranır: hâdis ≠ hadis
                d = re.compile(r"(?<![a-zçğıöşüâîû])" + re.escape(tr.lower().replace("’", "'")))
            g = bicimler.setdefault(st, (tr, d, [], []))
            ek = [b for a in t.ar for b in oteki.get(ar_sade(a), [])]
            g[2].extend(t.desenler + [_ar_desen(ar_sade(b)) for b in ek])
            g[3].extend(a for a in t.ar + ek if a not in g[3])
    ad = tr_sade(muellif_adi(k))
    out = []

    def ar_metni(p):
        return " " + ar_sade(" ".join(p["ar"])) + " " if p else ""

    for bolge in bolgeler:
        if not bolge["paralel"]:
            continue
        onceki, sonraki = ar_metni(bolge["paralel"]), ar_metni(bolge.get("sonraki"))
        gorulen = set()
        for satir, ham, alt, blok in metin_birimleri(bolge, blok_da=True):
            duz_ = duz(ham, k)
            if "bize göre" in tr_sade(duz_):
                continue
            sirada = blok["tur"] == "kutu" and tr_sade(blok.get("baslik") or "").startswith("sıradaki")
            ar = sonraki if sirada else onceki
            if not ar:
                continue
            muellif_bolumu = tr_sade(alt).startswith(MUELLIF_BOLUMLERI) and not sirada
            if not muellif_bolumu and KAYNAKLI.search(duz_):
                continue  # "Neden önemli?" gibi bölümlerde kaynak gösterilmiş paragraf başka âlimin sözünü aktarır
            for cumle in CUMLE.split(duz_):
                c = tr_sade(cumle)
                c_sapkali = cumle.replace("İ", "i").replace("I", "ı").lower().replace("’", "'")
                if KAYNAKLI.search(cumle) or not (muellif_bolumu or (ad and ad in c)):
                    continue
                ar_c = sonraki if ("sonraki kısım" in c and sonraki) else ar
                # aynı yerde daha uzun bir yazılış varsa (icmâlî ⊃ icmâ) kısası sayılmaz
                eslesen = [(m.start(), m.end(), st, m.string) for st, (tr, d, _, _) in bicimler.items()
                           for m in d.finditer(c_sapkali if re.search("[âîû]", tr.lower()) else c)]
                eslesen = [e[:3] for e in eslesen if _kelime_sonu(e[3], e[1]) and not any(
                    o[0] <= e[0] and e[1] < o[1] and o[3] is e[3] for o in eslesen)]
                for _, _, st in eslesen:
                    tr, _, desenler, arlar = bicimler[st]
                    if (bolge["baslik"], st) in gorulen or any(d.search(ar_c) for d in desenler):
                        continue
                    gorulen.add((bolge["baslik"], st))
                    out.append((bolge["baslik"] + (" (sıradaki kısım notu)" if sirada else ""), satir, tr, arlar,
                                cumle.strip()))
    return out


TR_EKLER = ("", "ı", "i", "u", "ü", "a", "e", "ın", "in", "un", "ün", "nın", "nin", "nun", "nün", "yı", "yi", "yu",
            "yü", "ya", "ye", "da", "de", "ta", "te", "dan", "den", "tan", "ten", "la", "le", "yla", "yle", "lar", "ler",
            "ları", "leri", "dır", "dir", "dur", "dür", "tır", "tir", "tur", "tür", "sı", "si", "su", "sü", "ları",
            "nı", "ni", "nu", "nü", "na", "ne", "nda", "nde", "ndan", "nden", "yla", "ıyla", "iyle", "uyla", "üyle",
            "ının", "inin", "unun", "ünün", "ına", "ine", "una", "üne", "ını", "ini", "unu", "ünü", "ıdır", "idir",
            "sıyla", "siyle", "larını", "lerini", "larına", "lerine", "ndır", "ndir", "dır.", "lardır", "lerdir")


def _kelime_sonu(c, son):
    """Eşleşmeden sonra kelime ya bitiyor ya bilinen bir ekle devam ediyor mu (icmâ-lî gibi yapım eki değil)?"""
    m = re.match(r"[a-zçğıöşüâîû’']*", c[son:])
    ek = m.group(0).lstrip("’'") if m else ""
    return ek in TR_EKLER or len(ek) > 6


def rapor_yaz(k, s, yol: Path):
    from .karsilastir import rapor_satirlari
    from .veri import sure_adi
    kars = s["karsilastirma"]
    kesin = sum(1 for x in kars["bulgular"] if x[3] == "✗")
    t = [f"# Tahlil raporu: {k.meta['baslik']}", "",
         "Bu rapor tercümenin mekanik denetimidir; doğruluk hükmü vermez. Her ✗ ve ? satırını metne dönerek inceleyin, "
         "her tercih ifadesinin Türkçede ağırlığıyla (zayıf görüş, sahih görüş, fetvâ) karşılandığını görün, "
         "iktibas adaylarını dipnotta kaynağıyla gösterin.", "",
         f"Sözlükler: {', '.join(s['alanlar'].values())} ({s['terim_sayisi']} terim). "
         + ("Kur'ân taraması: açık." if s["kuran"] else "Kur'ân taraması: kapalı (metin indirilemedi)."), ""]
    eksik = sum(1 for b in s["birimler"] for x in b["terimler"] if not x[2] and not x[0].belirsiz)
    tercih = sum(1 for b in s["birimler"] for x in b["terimler"] if x[0].tur != "terim")
    ikt = sum(len(b["iktibas"]) for b in s["birimler"])
    # "kadîm (ezelî)" gibi aynı birimde terim + açıklama tutarsızlık sayılmaz; bir birimde yalnız A,
    # başka birimde yalnız B kullanılmışsa (ortak karşılık yoksa) sayılır.
    tutarsiz = {}
    for a, kul in s["kullanim"].items():
        if any(not (x[1] & y[1]) for i, x in enumerate(kul) for y in kul[i + 1:]):
            say = {}
            for _, kume in kul:
                for kar in kume:
                    say[kar] = say.get(kar, 0) + 1
            tutarsiz[a] = say
    t += ["## Özet", "",
          f"- Birim: {len(s['birimler'])}",
          f"- Karşılığı bulunamayan terim: {eksik}",
          f"- Tercih ve şerh kalıbı: {tercih}",
          f"- İktibas adayı: {ikt}",
          f"- Birden çok karşılıkla çevrilen terim: {len(tutarsiz)}",
          f"- Tereddüt işareti: {len(s['tereddut'])}",
          f"- İzahta müellife nispet edilip Arapçada karşılığı bulunmayan terim: {len(s.get('nispet') or [])}",
          f"- Mekanik karşılaştırma: {kesin} sayılabilen fark (✗), {len(kars['bulgular']) - kesin} ipucu (?)", ""]
    if s.get("nispet"):
        t += ["## İzahta müellife nispet", "",
              f"Aşağıdaki terimler izahta {muellif_adi(k)}'ye nispet edilen bir cümlede geçiyor (\"Ne yapıyor?\", \"Akış\" ya da "
              "müellifin adının geçtiği cümle), fakat Arapça karşılığı izahın açıkladığı iki dilli metinde yok. Kelime "
              "müellifin değil açıklayanınsa cümleyi buna göre kurun (\"*Bize göre:*\" ya da başka bir kaynağa nispet); "
              "müellifin başka bir yerdeki sözüyse sayfasını verin.", "",
              "| İzah | Satır | Türkçe | Beklenen Arapça | Cümle |", "|---|---|---|---|---|"]
        for iz, satir, tr, ar, cumle in s["nispet"]:
            kisa = cumle if len(cumle) < 160 else cumle[:157] + "…"
            t.append(f"| {iz} | {satir} | {tr} | {'، '.join(ar)} | {kisa.replace('|', '/')} |")
        t.append("")
    if s["tereddut"]:
        t += ["## Tereddütler", "", "| Satır | Not |", "|---|---|"]
        t += [f"| {n} | {m.replace('|', '/')} |" for n, m in s["tereddut"]]
        t.append("")
    if tutarsiz:
        t += ["## Terim tutarlılığı", "", "Aynı Arapça terim bir yerde bir karşılıkla, başka bir yerde ortak hiçbir karşılık olmadan başka bir karşılıkla çevrilmiş. Bilinçli değilse birini seçin ya da ilk geçtiği yerde ikisini birlikte verin.", ""]
        for a, v in tutarsiz.items():
            t.append(f"- **{a}**: " + "; ".join(f"{kar} ({n} birim)" for kar, n in v.items()))
        t.append("")
    t += rapor_satirlari(kars)
    t += ["## Birim birim", ""]
    for b in s["birimler"]:
        t += [f"### {b['ad']} (satır {b['satir']})", ""]
        terim = [x for x in b["terimler"] if x[0].tur == "terim"]
        kalip = [x for x in b["terimler"] if x[0].tur != "terim"]
        if terim:
            t += ["| Arapça | Terim | Türkçede | Tanım |", "|---|---|---|---|"]
            for tm, bicim, kar in terim:
                durum = ("✓ " + ", ".join(kar)) if kar else ("? (" if tm.belirsiz else "✗ (") + "beklenen: " + ", ".join(tm.tr) + ")"
                tanim = tm.tanim + (f" *Not:* {tm.not_}" if tm.not_ else "")
                t.append(f"| {bicim} | {tm.ad} | {durum} | {tanim.replace('|', '/')} |")
            t.append("")
        if kalip:
            t.append("**Tercih ve şerh kalıpları:**")
            for tm, bicim, kar in kalip:
                d = "✓" if kar else "✗"
                t.append(f"- {bicim} → {tm.tanim} (Türkçede: {d} {', '.join(kar) if kar else 'beklenen: ' + ', '.join(tm.tr)})"
                         + (f" *Not:* {tm.not_}" if tm.not_ else ""))
            t.append("")
        if b["iktibas"]:
            t.append("**İktibas adayları:**")
            for parca, ref, n, kac in b["iktibas"]:
                su, ay = ref.split(":")
                ek = f"; Kur'ân'da {kac} yerde geçen bir kalıp, telmih olabilir" if kac > 1 else ""
                t.append(f"- {parca} → {sure_adi(int(su))} {su}/{ay} ({n} kelime{ek})")
            t.append("")
        if not (terim or kalip or b["iktibas"]):
            t += ["Sözlükte eşleşen terim ve iktibas yok.", ""]
    yol.write_text("\n".join(t) + "\n", encoding="utf-8")
    return {"birim": len(s["birimler"]), "terim": sum(len(b["terimler"]) for b in s["birimler"]),
            "eksik": eksik, "tercih": tercih, "iktibas": ikt, "tutarsiz": len(tutarsiz), "tereddut": len(s["tereddut"]),
            "nispet": len(s.get("nispet") or []), "kesin": kesin, "ipucu": len(kars["bulgular"]) - kesin,
            "kaynak": kars["kaynak"]}
