# -*- coding: utf-8 -*-
"""kitap.md ayrıştırıcı: künye (YAML) + metin → Kitap nesnesi.

Biçimin tamamı: references/kaynak-bicimi.md
"""
import re
from pathlib import Path

from . import ayet as ayetmod
from .satir import boru_bol
from .veri import MEAL_ESANLAM, MEALLER, OKUNUS

VARSAYILAN = {
    "baslik": "Adsız Kitap", "alt_baslik": "", "yazar": "", "hazirlayan": "", "cevirmen": "",
    "editor": "", "tashih": "", "kapak_tasarim": "", "sayfa_duzeni": "",
    "yayinevi": "", "dizi": "", "yayin_no": "", "sertifika": "", "matbaa": "", "matbaa_sertifika": "",
    "isbn": "", "baski": "1. Baskı", "yil": "", "sehir": "", "adres": "", "iletisim": "", "telif": "",
    "kunye_ek": [], "ithaf": "", "besmele_sayfasi": True, "icindekiler": True, "icindekiler_konular": False,
    "boyut": "roman", "cilt": "amerikan", "kenar": None, "punto": None, "satir_araligi": 1.42,
    "yazi_tipi": "Gentium Book Plus", "word_yazi_tipi": None, "arapca_yazi_tipi": "Amiri",
    "renk": "siyah", "vurgu_rengi": "#1F4E5F",
    "tasma": 3, "kesim_isareti": True, "bolum_sag_sayfa": True,
    "dipnot_numara": "bolum", "dipnot_ayni_sayfada": None, "kaynak_yeri": "dipnot", "meal": "diyanet", "yazim": "diyanet", "okunus": False, "ayet_karekod": False,
    "saygi_bicimi": "kisaltma", "forma": 0, "dizin": None, "ust_baslik": True,
    "arka_kapak": "", "barkod_yeri": True, "kapak_rengi": "#1F3A33", "kapak_yazi_rengi": "#F3E9D2", "kapak_resmi": "",
    "kapak_desen": "yok", "kapak_desen_boyu": 16, "kapak_desen_koyuluk": 0.16, "kapak_desen_alani": "kenar",
    "acilis_sayfasi": True, "acilis_yeri": "ilk", "acilis_dosyasi": "",
    "lugatce": True, "lugatce_baslik": "Lügatçe", "paralel_sira": "tr-ar", "muellif_kisa": "", "uzman_onayi": "", "sozluk": "", "kitapcik_kagit": "a4", "kitapcik_deste": 0,
    "kagit_gramaj": 70, "kagit_hacim": 1.25, "sirt_ek": 0.0,
    "mukavva": 2.5, "katlama_payi": 15, "oluk": 7, "somiz": False, "somiz_kulak": 80, "somiz_on_kulak": "", "somiz_arka_kulak": "", "sirt_yonu": "",
}

EVET = {"evet", "e", "true", "yes", "1", "açık", "acik", "var"}
HAYIR = {"hayır", "hayir", "h", "false", "no", "0", "kapalı", "kapali", "yok"}

KUTULAR = {"ayet", "hadis", "soz", "kavram", "dua", "siir", "alinti", "not", "uyari", "ortala", "arapca", "paralel"}
KUTU_ESANLAM = {"âyet": "ayet", "söz": "soz", "şiir": "siir", "alıntı": "alinti", "uyarı": "uyari",
                "arapça": "arapca", "ortali": "ortala", "ortalı": "ortala", "kuran": "ayet",
                "iki_dilli": "paralel", "ikidilli": "paralel", "metin_tercume": "paralel", "tercume": "paralel",
                "şerh": "izah", "serh": "izah", "açıklama": "izah", "aciklama": "izah", "îzah": "izah"}

AR_HARF = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF]")
HARF = re.compile(r"[^\W\d_]", re.U)
ETIKET_OKUNUS = re.compile(r"^(okunuşu|okunuş|okunusu|okunus|telaffuzu)\s*:\s*", re.I)
ETIKET_ANLAM = re.compile(r"^(anlamı|anlami|meali|meâli|mealî|tercümesi|tercumesi|türkçesi|turkcesi)\s*:\s*", re.I)
KISIM_RE = re.compile(r"^==\s*(ÖN|ON|ANA|ANA METİN|ANA METIN|METİN|METIN|SON)\b.*==\s*$", re.I)
DIPNOT_TANIM = re.compile(r"^\[\^([^\]\s]+)\]:\s*(.*)$")
DIPNOT_CAGRI = re.compile(r"\[\^([^\]\s]+)\]")
INLINE_AYET = re.compile(r"\{ayet:([^}|]+)(?:\|([^}]*))?\}")


def telif_metni(m):
    """Künyenin telif satırı: yazılmışsa o, yoksa standart metin. Boş bırakılan yılın virgülü basılmaz."""
    if m["telif"]:
        return m["telif"]
    if not (m["yayinevi"] or m["yazar"]):
        return ""
    kim = ", ".join(str(x) for x in (m["yayinevi"] or m["hazirlayan"] or m["cevirmen"] or m["yazar"], m["yil"]) if x)
    return (f"© {kim}{'' if kim.endswith('.') else '.'} Bu kitabın bütün yayın hakları saklıdır. Kaynak gösterilerek "
            "yapılacak kısa alıntılar dışında yayıncının izni olmaksızın hiçbir yolla çoğaltılamaz.")


def arapca_mi(metin: str) -> bool:
    """Harflerinin %60'ından çoğu Arapça olan paragraf Arapçadır (sağdan sola dizilir). Uzun Arapça alıntı taşıyan ama
    Türkçe cümleyle başlayan paragraf (okuma dipnotu gibi) Arapça sayılmaz."""
    harfler = HARF.findall(metin)
    if not harfler:
        return False
    oran = sum(1 for h in harfler if AR_HARF.match(h)) / len(harfler)
    if oran <= 0.6:
        return False
    if oran > 0.9:
        return True
    ilk = HARF.search(re.sub(r"\{[^}]*\}|\[[^\]]*\]", " ", metin))
    return bool(ilk and AR_HARF.match(ilk.group(0)))


def _deger(v):
    if isinstance(v, str):
        s = v.strip()
        if s.lower() in EVET:
            return True
        if s.lower() in HAYIR:
            return False
        return s
    return v


def meal_kodu(s):
    """'Elmalılı', 'elmalili meali', 'Diyanet' → MEALLER anahtarı; değilse None."""
    t = str(s or "").replace("İ", "i").replace("I", "ı").lower()
    for a, b in (("ı", "i"), ("â", "a"), ("î", "i"), ("û", "u"), ("ş", "s"), ("ç", "c"), ("ğ", "g"), ("ü", "u"), ("ö", "o")):
        t = t.replace(a, b)
    t = re.sub(r"\b(meali|mealı|isleri|baskanligi)\b", "", t)
    t = re.sub(r"[^a-z]", "", t)
    if t in MEALLER:
        return t
    for parca, kod in MEAL_ESANLAM:
        if parca in t:
            return kod
    return None


def okunus_mu(s):
    t = str(s or "").replace("İ", "i").lower()
    for a, b in (("ı", "i"), ("ş", "s"), ("ü", "u")):
        t = t.replace(a, b)
    return re.sub(r"[^a-z]", "", t) in ("okunus", "okunuslu", "ceviriyazi", "ceviriyazili", "transkripsiyon")


def _yaml(metin: str, hatalar):
    try:
        import yaml  # type: ignore
        d = yaml.safe_load(metin) or {}
        if not isinstance(d, dict):
            raise ValueError("künye bir anahtar: değer listesi olmalı")
        return d
    except ImportError:
        pass
    except Exception as e:  # noqa: BLE001
        hatalar.append(f"kitap.md künye (YAML) okunamadı: {e}")
        return {}
    d, son = {}, None
    for satir in metin.splitlines():
        if not satir.strip() or satir.lstrip().startswith("#"):
            continue
        if satir.startswith((" ", "\t")) and son and satir.strip().startswith("- "):
            d.setdefault(son, [])
            if isinstance(d[son], list):
                d[son].append(satir.strip()[2:].strip().strip('"'))
            continue
        if ":" in satir:
            k, v = satir.split(":", 1)
            son = k.strip()
            v = v.strip()
            if v[:1] in ('"', "'") and v.find(v[0], 1) > 0:
                v = v[1:v.find(v[0], 1)]
            else:
                v = re.split(r"\s+#", v, maxsplit=1)[0].strip()
            d[son] = v if v else []
    return d


class Kitap:
    def __init__(self):
        self.meta = dict(VARSAYILAN)
        self.bloklar = []          # sırayla blok sözlükleri
        self.dipnotlar = {}        # id -> [paragraf, ...]
        self.hatalar = []          # derlemeyi durduran
        self.uyarilar = []         # incelenmesi gereken
        self.ayetler = {}          # atıf metni -> (arapça, tür)
        self.klasor = Path(".")
        self.kaynak_dosya = None
        self.meal_kullanildi = False
        self.mealler = []          # otomatik eklenen meallerin adları (künye satırı için)
        self.okunus_kullanildi = False  # otomatik âyet okunuşu (çeviriyazı) eklendi mi
        self.lugat = {}            # {lugat:kelime|anlam} → kelime: anlam (kitap sonunda Lügatçe)
        self.acilis = False        # açılış sayfası eklendi mi

    # yardımcılar
    def basliklar(self, seviye=2):
        return [b for b in self.bloklar if b["tur"] == "baslik" and b["seviye"] <= seviye]

    def m(self, k):
        return self.meta.get(k)

    def meal_satiri(self):
        return ", ".join(self.mealler)


def oku(yol, depo=None, cevrimdisi=False) -> Kitap:
    yol = Path(yol)
    k = Kitap()
    k.klasor = yol.parent
    k.kaynak_dosya = yol
    ham = yol.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    satirlar = ham.split("\n")
    i = 0
    if satirlar and satirlar[0].strip() == "---":
        try:
            son = satirlar.index("---", 1)
        except ValueError:
            k.hatalar.append("kitap.md: künye '---' ile başlıyor ama kapanan '---' yok")
            son = 0
        if son:
            meta = _yaml("\n".join(satirlar[1:son]), k.hatalar)
            for a, v in meta.items():
                a2 = str(a).strip().lower().replace("ı", "i").replace("ş", "s").replace("ç", "c").replace("ğ", "g").replace("ü", "u").replace("ö", "o")
                if a2 not in VARSAYILAN:
                    k.uyarilar.append(f"künye: bilinmeyen anahtar '{a}' (yok sayıldı)")
                    continue
                v = _deger(v) if isinstance(VARSAYILAN[a2], bool) or VARSAYILAN[a2] is None else (str(v) if isinstance(v, (int, float)) and isinstance(VARSAYILAN[a2], str) else v)
                if isinstance(VARSAYILAN[a2], str) and isinstance(v, bool):
                    v = 'evet' if v else 'hayır'
                k.meta[a2] = v
            i = son + 1
    if k.meta["dipnot_ayni_sayfada"] not in (True, False):  # yazılmamış: numara sayfa sayfaysa kayan not, sayfanın aynı numaralı notuyla karışır
        k.meta["dipnot_ayni_sayfada"] = k.meta["dipnot_numara"] == "sayfa"
    _acilis(k)
    _govde(k, satirlar, i)
    _kaynaklari_bagla(k)
    if depo is None:
        depo = ayetmod.AyetDeposu(k.klasor, cevrimdisi=cevrimdisi)
    _ayetleri_coz(k, depo)
    depo.kaydet()
    _dipnot_denetle(k)
    _lugat_topla(k)
    from . import onay as onaymod
    onaymod.uygula(k)
    n = len(re.findall(r"\{teredd[uü]t:", ham))
    if n:
        son = ("Uzman onayı olmadan yayımlanacağı için bunları okuyucuya görünen bir dipnota çevirin "
               "(\"bu cümle iki türlü okunabilir: …\")." if onaymod.yok_mu(k) else "Uzman bakmadan yayımlamayın.")
        k.uyarilar.append(f"{n} tereddüt işareti ({{tereddut:…}}) var: baskıda görünmez; 'tahlil' raporunda listelenir. "
                          + son)
    return k


def konu_basliklari(k):
    """Künyede `icindekiler_konular: evet` ise İçindekiler'e giren iki dilli kutular: {(kısım, satır): kimlik}.
    Bölümünün adını aynen tekrar eden başlık listeye ikinci kez girmez."""
    if k.meta.get("icindekiler_konular") is not True:
        return {}
    out, bolum = {}, ""
    for b in k.bloklar:
        if b["tur"] == "baslik" and b["seviye"] == 1:
            bolum = DIPNOT_CAGRI.sub("", b["metin"]).strip()
        elif b["tur"] == "paralel" and b.get("tr_baslik") and b["kisim"] != "acilis":
            if DIPNOT_CAGRI.sub("", b["tr_baslik"]).strip() != bolum:
                out[(b["kisim"], b["satir"])] = f"konu-{b['kisim']}{b['satir']}"
    return out


def tum_metinler(k: Kitap):
    """Kitaptaki bütün satır içi metinler (paragraf, başlık, liste, tablo, kutu, dipnot)."""
    for b in k.bloklar:
        for a in ("metin", "baslik", "kaynak", "aciklama", "tr_baslik", "ar_baslik"):
            if isinstance(b.get(a), str):
                yield b.get("satir"), b[a]
        for o in b.get("ogeler", []):
            if isinstance(o, str):
                yield b.get("satir"), o
            elif isinstance(o, tuple):
                for x in ([o[1]] if isinstance(o[1], str) else o[1]):
                    yield b.get("satir"), x
        if b["tur"] == "tablo":
            for r in [b["baslik"]] + b["satirlar"]:
                for c in r:
                    yield b.get("satir"), c
    for fid, ps in k.dipnotlar.items():
        for p in ps:
            yield f"[^{fid}]", p[1]


def _lugat_topla(k: Kitap):
    """{lugat:kelime|anlam} işaretlerini toplar; aynı kelimeye farklı anlam verilmişse uyarır."""
    from .satir import LUGAT_RE
    for yer, metin in tum_metinler(k):
        for m in LUGAT_RE.finditer(metin or ""):
            kelime, anlam = m.group(1).strip(), (m.group(2) or "").strip()
            if not anlam:
                if kelime not in k.lugat:
                    k.lugat[kelime] = ""
                continue
            if k.lugat.get(kelime) and k.lugat[kelime] != anlam:
                k.uyarilar.append(f"satır {yer}: '{kelime}' Lügatçe'de iki farklı anlamla geçiyor; ilki kullanıldı")
                continue
            k.lugat[kelime] = anlam
    for kelime, anlam in list(k.lugat.items()):
        if not anlam:
            k.hatalar.append(f"{{lugat:{kelime}}}: anlamı hiçbir yerde yazılmamış ({{lugat:{kelime}|anlamı}} biçiminde en az bir kez yazın)")
            del k.lugat[kelime]
    gorulen = {}  # yalnız büyük/küçük harfle ayrılan maddeler Lügatçe'de iki kez çıkar
    for kelime in k.lugat:
        ilk = gorulen.setdefault(kelime.replace("İ", "i").replace("I", "ı").lower(), kelime)
        if ilk != kelime:
            k.uyarilar.append(f"Lügatçe: '{ilk}' ile '{kelime}' yalnız büyük/küçük harfle ayrılıyor; aynı kavramsa tek yazımda birleştirin")
    if k.meta.get("lugatce") is False:
        k.lugat = {}


def lugat_listesi(k: Kitap):
    """[(harf, [(kelime, anlam), …]), …] Türkçe alfabe sırasıyla."""
    from .satir import buyuk_harf, tr_sira
    out = []
    for kelime in sorted(k.lugat, key=tr_sira):
        ilk = buyuk_harf(kelime[:1]).replace("Â", "A").replace("Î", "İ").replace("Û", "U")
        if not out or out[-1][0] != ilk:
            out.append((ilk, []))
        # Madde başları tek biçimde: metinde cümle ortasında geçtiği için küçük yazılan kelime de sözlükte büyük harfle başlar
        # ("kesbî" → "Kesbî", "va'd" → "Va'd"); yalnız harf-i tarifli ad ("el-Fusûl", "er-Risâle") olduğu gibi kalır.
        bas = kelime if re.match(r"[ea]\w-", kelime) else buyuk_harf(kelime[:1]) + kelime[1:]
        out[-1][1].append((bas, k.lugat[kelime]))
    return out


def _govde(k: Kitap, satirlar, i, kisim="metin", onek="b"):
    n = len(satirlar)
    paragraf = []
    p_bas = 0
    sayac = {"b": 0}
    izah_acik = 0   # açık '::: izah' bölgesinin satırı (0: kapalı)

    def p_bitir():
        nonlocal paragraf
        if paragraf:
            metinler = [s.strip() for s in paragraf]
            if all(arapca_mi(s) for s in metinler):
                k.bloklar.append({"tur": "ar", "metin": " ".join(metinler), "kisim": kisim, "satir": p_bas})
            else:
                k.bloklar.append({"tur": "p", "metin": " ".join(metinler), "kisim": kisim, "satir": p_bas})
            paragraf = []

    while i < n:
        satir = satirlar[i]
        s = satir.strip()
        no = i + 1
        if not s:
            p_bitir()
            i += 1
            continue
        if s.startswith("<!--"):
            p_bitir()
            while i < n and "-->" not in satirlar[i]:
                i += 1
            i += 1
            continue
        m = KISIM_RE.match(s)
        if m:
            p_bitir()
            w = m.group(1).upper()
            kisim = "on" if w in ("ÖN", "ON") else "son" if w == "SON" else "metin"
            k.bloklar.append({"tur": "kisim", "kisim": kisim, "satir": no})
            i += 1
            continue
        m = DIPNOT_TANIM.match(s)
        if m and not satir.startswith((" ", "\t")):
            p_bitir()
            fid, ilk = m.group(1), m.group(2)
            parcalar = [[ilk]] if ilk else [[]]
            i += 1
            while i < n:
                t = satirlar[i]
                if t.startswith(("    ", "\t")) and t.strip():
                    parcalar[-1].append(t.strip())
                    i += 1
                elif not t.strip() and i + 1 < n and satirlar[i + 1].startswith(("    ", "\t")) and satirlar[i + 1].strip():
                    parcalar.append([])
                    i += 1
                else:
                    break
            paralar = []
            for grup in parcalar:
                tr, ar = [], []
                for x in grup:
                    if arapca_mi(x):
                        if tr:
                            paralar.append(("p", " ".join(tr)))
                            tr = []
                        ar.append(x)
                    else:
                        if ar:
                            paralar.append(("ar", " ".join(ar)))
                            ar = []
                        tr.append(x)
                if tr:
                    paralar.append(("p", " ".join(tr)))
                if ar:
                    paralar.append(("ar", " ".join(ar)))
            if fid in k.dipnotlar:
                k.hatalar.append(f"satır {no}: [^{fid}] dipnotu iki kez tanımlanmış")
            k.dipnotlar[fid] = [p for p in paralar if p[1]]
            continue
        if s == ":::" and izah_acik:
            p_bitir()
            k.bloklar.append({"tur": "izah_son", "bas": izah_acik, "kisim": kisim, "satir": no})
            izah_acik = 0
            i += 1
            continue
        m = re.match(r"^:::\s*([^\s|]+)\s*(.*)$", s)
        if m and s != ":::":
            p_bitir()
            tur = m.group(1).lower()
            tur = KUTU_ESANLAM.get(tur, tur)
            arg = boru_bol(m.group(2)) if m.group(2).strip() else []
            if tur == "izah":
                # Bölge: içi olağan biçimde ayrıştırılır (alt başlık, liste, tablo, resim, kutu); tek ':::' kapatır.
                if izah_acik:
                    k.hatalar.append(f"satır {no}: satır {izah_acik}'deki '::: izah' kapatılmadan yeni izah açılmış")
                    k.bloklar.append({"tur": "izah_son", "bas": izah_acik, "kisim": kisim, "satir": no})
                k.bloklar.append({"tur": "izah_bas", "baslik": " | ".join(arg), "kisim": kisim, "satir": no})
                izah_acik = no
                i += 1
                continue
            if tur == "paralel" and izah_acik:
                k.hatalar.append(f"satır {no}: '::: paralel' izah içinde olamaz (satır {izah_acik}'deki izahı ':::' ile kapatın)")
            icerik = []
            i += 1
            kapandi = False
            while i < n:
                if satirlar[i].strip() == ":::":
                    kapandi = True
                    i += 1
                    break
                if re.match(r"^:::\s*\S", satirlar[i].strip()):
                    break
                icerik.append(satirlar[i])
                i += 1
            if not kapandi:
                k.hatalar.append(f"satır {no}: '::: {tur}' kutusu ':::' ile kapatılmamış")
            if tur not in KUTULAR:
                k.hatalar.append(f"satır {no}: bilinmeyen kutu türü '::: {tur}' (geçerli: {', '.join(sorted(KUTULAR | {'izah'}))})")
                continue
            k.bloklar.append(_kutu(k, tur, arg, icerik, no, kisim))
            continue
        m = re.match(r"^(#{1,3})\s+(.*?)\s*$", s)
        if m:
            p_bitir()
            sev = len(m.group(1))
            if sev == 1 and izah_acik:
                k.hatalar.append(f"satır {no}: satır {izah_acik}'deki '::: izah' bölüm başlığından önce ':::' ile kapatılmalı")
                k.bloklar.append({"tur": "izah_son", "bas": izah_acik, "kisim": kisim, "satir": no})
                izah_acik = 0
            metin = m.group(2)
            icindekiler = True
            if metin.endswith("{-}"):
                icindekiler = False
                metin = metin[:-3].strip()
            etiket = ""
            if sev == 1:
                *once, metin = boru_bol(metin, 1)
                etiket = "".join(once)
                if re.search(r"[{}*\\]|\[\^", etiket):
                    k.hatalar.append(f"satır {no}: bölüm etiketinde dipnot ve biçim işareti basılmaz: '{etiket}' (| işaretinden sonraki başlığa yazın)")
            sayac["b"] += 1
            k.bloklar.append({"tur": "baslik", "seviye": sev, "etiket": etiket, "metin": metin,
                              "id": f"{onek}{sayac['b']}", "toc": icindekiler and kisim != "acilis", "kisim": kisim, "satir": no})
            i += 1
            continue
        low = s.lower()
        if low in ("[sayfa]", "[yeni sayfa]", "\\newpage", "[sayfa sonu]"):
            p_bitir()
            k.bloklar.append({"tur": "sayfa", "kisim": kisim, "satir": no})
            i += 1
            continue
        if low in ("[bos-sayfa]", "[boş sayfa]", "[bos sayfa]", "[boş-sayfa]"):
            p_bitir()
            k.bloklar.append({"tur": "bos", "kisim": kisim, "satir": no})
            i += 1
            continue
        m = re.fullmatch(r"\[\s*(?:karekod|kare kod|qr)\s*:?\s*(\S+)\s*(?:\|\s*(.*?))?\s*\]", s, re.I)
        if m:
            p_bitir()
            adres = m.group(1)
            if not re.match(r"^(https?://|mailto:|tel:)", adres):
                k.hatalar.append(f"satır {no}: kare kod adresi http(s):// ile başlamalı: {adres}")
            k.bloklar.append({"tur": "karekod", "adres": adres, "aciklama": (m.group(2) or "").strip(), "kisim": kisim, "satir": no})
            i += 1
            continue
        if low == "[besmele]":
            p_bitir()
            k.bloklar.append({"tur": "besmele", "kisim": kisim, "satir": no})
            i += 1
            continue
        m = re.fullmatch(r"!\[(.*?)\]\((.+?)\)(?:\{(\d{1,3})%?\})?", s)
        if m:
            p_bitir()
            yol = (k.klasor / m.group(2)).resolve()
            if not yol.exists():
                k.hatalar.append(f"satır {no}: resim bulunamadı: {m.group(2)}")
            k.bloklar.append({"tur": "resim", "yol": str(yol), "aciklama": m.group(1).strip(),
                              "genislik": int(m.group(3) or 70), "kisim": kisim, "satir": no})
            i += 1
            continue
        if re.fullmatch(r"(\*\s*){3}|-{3,}|❖", s):
            p_bitir()
            k.bloklar.append({"tur": "ayrac", "kisim": kisim, "satir": no})
            i += 1
            continue
        if re.match(r"^([-•]|\d+[.)])\s+", s):
            p_bitir()
            sirali = bool(re.match(r"^\d", s))
            ogeler = []
            bas = no
            while i < n:
                t = satirlar[i]
                mm = re.match(r"^\s*([-•]|\d+[.)])\s+(.*)$", t)
                if mm and (bool(re.match(r"\d", mm.group(1))) == sirali):
                    ogeler.append(mm.group(2).strip())
                    i += 1
                elif t.strip() and t.startswith(("  ", "\t")) and ogeler:
                    ogeler[-1] += " " + t.strip()
                    i += 1
                else:
                    break
            k.bloklar.append({"tur": "liste", "sirali": sirali, "ogeler": ogeler, "kisim": kisim, "satir": bas})
            continue
        if s.startswith(">"):
            p_bitir()
            satirlar_q = []
            while i < n and satirlar[i].strip().startswith(">"):
                satirlar_q.append(satirlar[i].strip()[1:].strip())
                i += 1
            k.bloklar.append(_kutu(k, "alinti", [], satirlar_q, no, kisim))
            continue
        if s.startswith("|"):
            p_bitir()
            satirlar_t = []
            while i < n and satirlar[i].strip().startswith("|"):
                satirlar_t.append(satirlar[i].strip())
                i += 1
            hucreler = []
            for t in satirlar_t:
                if re.fullmatch(r"\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?", t):
                    continue
                hucreler.append(boru_bol(t.strip().strip("|")))
            if hucreler:
                genislik = len(hucreler[0])
                for j, r in enumerate(hucreler[1:], 1):
                    if len(r) != genislik:
                        k.hatalar.append(f"satır {no}: tablonun {j + 1}. satırında {len(r)} hücre var, başlıkta {genislik}")
                k.bloklar.append({"tur": "tablo", "baslik": hucreler[0], "satirlar": hucreler[1:], "kisim": kisim, "satir": no})
            continue
        if not paragraf:
            p_bas = no
        paragraf.append(satir)
        i += 1
    p_bitir()
    if izah_acik:
        k.hatalar.append(f"satır {izah_acik}: '::: izah' bölgesi ':::' ile kapatılmamış")
        k.bloklar.append({"tur": "izah_son", "bas": izah_acik, "kisim": kisim, "satir": n})


def _paralel(k, arg, icerik, no, kisim):
    """::: paralel Türkçe başlık | Arapça başlık | kaynak
    Arapça paragraflar, sonra '---' satırı, sonra Türkçe paragraflar. '---' yoksa diller kendiliğinden ayrılır."""
    def paragraflar(satirlar):
        out, g = [], []
        for t in satirlar:
            if t.strip():
                g.append(t.strip())
            elif g:
                out.append(" ".join(g))
                g = []
        if g:
            out.append(" ".join(g))
        return out
    ayrac = next((j for j, t in enumerate(icerik) if t.strip() == "---"), None)
    if ayrac is not None:
        ar, tr = paragraflar(icerik[:ayrac]), paragraflar(icerik[ayrac + 1:])
    else:
        hepsi = paragraflar(icerik)
        ar = [p for p in hepsi if arapca_mi(p)]
        tr = [p for p in hepsi if not arapca_mi(p)]
    b = {"tur": "paralel", "kisim": kisim, "satir": no, "ar": ar, "tr": tr,
         "tr_baslik": arg[0] if arg else "", "ar_baslik": arg[1] if len(arg) > 1 else "",
         "kaynak": arg[2] if len(arg) > 2 else "", "ogeler": [("ar", x) for x in ar] + [("tr", x) for x in tr]}
    if not ar or not tr:
        k.hatalar.append(f"satır {no}: '::: paralel' kutusunda {'Arapça' if not ar else 'Türkçe'} kısım yok "
                         "(Arapça paragraflar, '---', Türkçe paragraflar)")
    for p in ar:
        if not arapca_mi(p):
            k.uyarilar.append(f"satır {no}: paralel kutunun Arapça kısmında Arapça olmayan paragraf var: {p[:40]}…")
    if b["ar_baslik"] and not arapca_mi(b["ar_baslik"]):
        k.uyarilar.append(f"satır {no}: paralel kutunun ikinci argümanı Arapça başlık olmalı: {b['ar_baslik']}")
    return b


def _kutu(k, tur, arg, icerik, no, kisim):
    if tur == "paralel":
        return _paralel(k, arg, icerik, no, kisim)
    b = {"tur": "kutu", "kutu": tur, "arg": arg, "ogeler": [], "kisim": kisim, "satir": no, "kaynak": ""}
    gruplar, g = [], []
    for t in icerik:
        if t.strip():
            g.append(t.strip())
        elif g:
            gruplar.append(g)
            g = []
    if g:
        gruplar.append(g)
    for grup in gruplar:
        if tur == "siir":
            for t in grup:
                if "||" in t:
                    b["ogeler"].append(("beyit", [x.strip() for x in t.split("||", 1)]))
                else:
                    b["ogeler"].append(("misra", t))
            b["ogeler"].append(("bosluk", ""))
            continue
        tr, ar = [], []

        def bosalt():
            if ar:
                b["ogeler"].append(("ar", " ".join(ar)))
                ar.clear()
            if tr:
                metin = " ".join(tr)
                if ETIKET_OKUNUS.match(metin):
                    b["ogeler"].append(("okunus", ETIKET_OKUNUS.sub("", metin)))
                elif ETIKET_ANLAM.match(metin):
                    b["ogeler"].append(("tr", ETIKET_ANLAM.sub("", metin)))
                else:
                    b["ogeler"].append(("tr", metin))
                tr.clear()

        for t in grup:
            if arapca_mi(t):
                if tr:
                    bosalt()
                ar.append(t)
            else:
                if ar:
                    bosalt()
                if ETIKET_OKUNUS.match(t) or ETIKET_ANLAM.match(t):
                    bosalt()
                tr.append(t)
        bosalt()
    if b["ogeler"] and b["ogeler"][-1][0] == "bosluk":
        b["ogeler"].pop()

    if tur == "ayet":
        if not arg:
            k.hatalar.append(f"satır {no}: '::: ayet' kutusunda atıf yok (ör. ::: ayet 2:255)")
            b["atif"] = None
        else:
            try:
                b["atif"] = ayetmod.Atif(arg[0])
            except ayetmod.AyetHatasi as e:
                k.hatalar.append(f"satır {no}: {e}")
                b["atif"] = None
        b["okunus_iste"] = any(okunus_mu(a) for a in arg[1:])
        arg = [arg[0]] + [a for a in arg[1:] if not okunus_mu(a)] if arg else arg
        b["meal_kaynak"] = arg[1] if len(arg) > 1 else ""
        kod = meal_kodu(b["meal_kaynak"])
        if kod:  # '::: ayet 20:25-28 | elmalili' → bu kutuya o meal otomatik gelir
            b["meal_sec"] = kod
            b["meal_kaynak"] = MEALLER[kod][1]
    elif tur in ("hadis", "alinti"):
        b["kaynak"] = arg[0] if arg else ""
    elif tur in ("soz", "dua"):
        b["baslik"] = arg[0] if arg else ""
        b["kaynak"] = arg[1] if len(arg) > 1 else ""
    elif tur == "siir":
        b["kaynak"] = arg[0] if arg else ""
    elif tur in ("kavram", "not", "uyari"):
        b["baslik"] = arg[0] if arg else ""
    if tur == "hadis" and not b["kaynak"]:
        k.hatalar.append(f"satır {no}: hadisin kaynağı yazılmamış (::: hadis Buhârî, Îmân, 1). Kaynaksız hadis basılmaz.")
    if tur in ("hadis", "dua") and not any(o[0] == "ar" for o in b["ogeler"]):
        k.uyarilar.append(f"satır {no}: {tur} kutusunda Arapça metin yok (Şâmile'den bulunup eklenmesi önerilir)")
    if tur not in ("ayet",) and not b["ogeler"]:
        k.hatalar.append(f"satır {no}: '::: {tur}' kutusu boş")
    return b


ACILIS_VARSAYILAN = Path(__file__).resolve().parents[2] / "assets" / "acilis.md"


def _acilis(k: Kitap):
    """Açılış sayfası (besmele, niyet hadisi, dualar): kitabın klasöründeki acilis.md, künyedeki
    acilis_dosyasi ya da skill'in assets/acilis.md dosyası. Bloklar 'acilis' kısmına girer."""
    if not k.meta.get("acilis_sayfasi"):
        return
    yol = None
    if k.meta.get("acilis_dosyasi"):
        yol = (k.klasor / str(k.meta["acilis_dosyasi"])).resolve()
        if not yol.exists():
            k.hatalar.append(f"künye: acilis_dosyasi '{k.meta['acilis_dosyasi']}' bulunamadı")
            return
    elif (k.klasor / "acilis.md").exists() and (k.klasor / "acilis.md").resolve() != Path(k.kaynak_dosya).resolve():
        yol = k.klasor / "acilis.md"
    else:
        yol = ACILIS_VARSAYILAN
    if not yol.exists():
        return
    h0, u0 = len(k.hatalar), len(k.uyarilar)
    satirlar = yol.read_text(encoding="utf-8-sig").replace("\r\n", "\n").split("\n")
    _govde(k, satirlar, 0, kisim="acilis", onek="ac")
    for liste, bas in ((k.hatalar, h0), (k.uyarilar, u0)):
        for j in range(bas, len(liste)):
            liste[j] = f"açılış sayfası ({yol.name}) " + liste[j]
    k.bloklar = [b for b in k.bloklar if b["tur"] != "kisim" or b.get("kisim") != "acilis"]
    if any(b["kisim"] == "acilis" for b in k.bloklar):
        k.acilis = True
        k.acilis_dosya = yol
        yer = _sade_anahtar(k.meta.get("acilis_yeri"))
        k.meta["acilis_yeri"] = "kunye_sonrasi" if yer.startswith(("kunye", "sonra", "ickapak")) else "ilk"


def _sade_anahtar(s):
    t = str(s or "").replace("İ", "i").lower()
    for a, b in (("ı", "i"), ("ş", "s"), ("ç", "c"), ("ğ", "g"), ("ü", "u"), ("ö", "o")):
        t = t.replace(a, b)
    return re.sub(r"[\s\-]+", "_", t.strip())


def _kaynaklari_bagla(k: Kitap):
    """kaynak_yeri: dipnot ise kutuların kaynağını otomatik dipnota çevirir."""
    if k.meta["kaynak_yeri"] != "dipnot":
        return
    n = 0
    for b in k.bloklar:
        if b["tur"] == "paralel" and b.get("kaynak"):
            n += 1
            k.dipnotlar[f"__k{n}"] = [("p", b["kaynak"].rstrip(".") + ".")]
            b["dipnot"] = f"__k{n}"
            continue
        if b["tur"] != "kutu" or b["kisim"] == "acilis":  # açılış sayfasında kaynak kutunun altında kalır
            continue
        if b["kutu"] == "ayet":
            if b.get("atif"):
                metin = b["atif"].goster(k.meta["yazim"]) + "."
                if b.get("meal_kaynak"):
                    metin = b["atif"].goster(k.meta["yazim"]) + " (" + b["meal_kaynak"] + ")."
            else:
                continue
        elif b.get("kaynak"):
            metin = b["kaynak"].rstrip(".") + "."
        else:
            continue
        n += 1
        fid = f"__k{n}"
        k.dipnotlar[fid] = [("p", metin)]
        b["dipnot"] = fid


def _ayetleri_coz(k: Kitap, depo):
    meal_adi = meal_kodu(k.meta.get("meal")) or "yok"
    if str(k.meta.get("meal") or "yok").strip().lower() not in ("yok", "hayır", "hayir", "false", "") and meal_adi == "yok":
        k.hatalar.append(f"künye: meal '{k.meta.get('meal')}' tanınmadı (geçerli: {', '.join(MEALLER)}, yok)")

    def coz(ref):
        if ref in k.ayetler:
            return k.ayetler[ref]
        try:
            atif = ayetmod.Atif(ref)
            ar, yazi = depo.arapca(atif)
            k.ayetler[ref] = (_tek_no_sil(ar, atif), yazi)
        except ayetmod.AyetHatasi as e:
            k.hatalar.append(f"{{ayet:{ref}}}: {e}")
            k.ayetler[ref] = ("", "qpc")
        return k.ayetler[ref]

    def tara(metin, yer):
        for m in INLINE_AYET.finditer(metin or ""):
            ref = m.group(1).strip()
            asil, _ = coz(ref)
            if m.group(2) and asil and not ayetmod.parca_mi(m.group(2), asil):
                k.uyarilar.append(f"{yer}: {{ayet:{ref}|…}} içindeki Arapça bu âyette bulunamadı; atfı ya da metni kontrol edin")

    if k.meta.get("besmele_sayfasi") or any(b["tur"] == "besmele" for b in k.bloklar):
        try:
            k.ayetler["1:1@1-4"] = depo.arapca(ayetmod.Atif("1:1@1-4"))
        except ayetmod.AyetHatasi:
            k.ayetler["1:1@1-4"] = ("\uFDFD", "amiri")
    for b in k.bloklar:
        yer = f"satır {b.get('satir', '?')}"
        if b["tur"] in ("p", "ar"):
            tara(b["metin"], yer)
        elif b["tur"] == "liste":
            for o in b["ogeler"]:
                tara(o, yer)
        elif b["tur"] == "paralel":
            for o in b["ogeler"]:
                tara(o[1], yer)
        elif b["tur"] == "kutu":
            for o in b["ogeler"]:
                if isinstance(o[1], str):
                    tara(o[1], yer)
            if b["kutu"] == "ayet" and b.get("atif"):
                atif = b["atif"]
                try:
                    asil, yazi = depo.arapca(atif)
                except ayetmod.AyetHatasi as e:
                    k.hatalar.append(f"{yer}: {e}")
                    continue
                verilen = [o[1] for o in b["ogeler"] if o[0] == "ar"]
                if verilen:
                    if not ayetmod.parca_mi(" ".join(verilen), asil):
                        k.uyarilar.append(f"{yer}: '::: ayet {atif.ham}' içine yazılan Arapça mushaftaki metinle uyuşmuyor. "
                                          "Arapçayı silin (derleyici mushaf metnini kendisi koyar) ya da @kelime aralığı kullanın.")
                    b["arapca"] = (" ".join(verilen), "elle")
                else:
                    b["arapca"] = (_tek_no_sil(asil, atif), yazi)
                kutu_meali = b.get("meal_sec") or meal_adi
                if not any(o[0] == "tr" for o in b["ogeler"]) and kutu_meali != "yok":
                    try:
                        meal = depo.meal(atif, kutu_meali)
                    except ayetmod.AyetHatasi as e:
                        k.hatalar.append(f"{yer}: meal alınamadı: {e}")
                        meal = ""
                    if meal:
                        if atif.k_bas:
                            k.uyarilar.append(f"{yer}: '{atif.ham}' kısmi âyet; otomatik meal âyetin tamamını veriyor, meali kısaltın")
                        try:
                            tas = depo.meal_tasiyor(atif, kutu_meali)
                        except ayetmod.AyetHatasi:
                            tas = None
                        if tas:
                            k.uyarilar.append(f"{yer}: {MEALLER[kutu_meali][1]} {atif.sure}:{tas[0]}-{tas[1]} âyetlerini tek cümlede "
                                              f"çeviriyor; otomatik meal '{atif.ham}' aralığından uzun. Meali kutuya yazın "
                                              "(meal kaynağıyla: ::: ayet … | … meali) ya da başka meal seçin")
                        if (meal.count('"') + meal.count("“") + meal.count("”")) % 2:
                            meal = meal.rstrip() + '"'  # aralık, mealdeki konuşmanın ortasında bitiyor: tırnağı kapat
                        if not meal.lstrip().startswith(('"', "“")):
                            meal = meal.replace('"', "'").replace("“", "‘").replace("”", "’")  # dış tırnak “ ” olur, içteki ‘ ’
                        b["ogeler"].append(("tr", meal))
                        b["oto_meal"] = True
                        k.meal_kullanildi = True
                        if MEALLER[kutu_meali][1] not in k.mealler:
                            k.mealler.append(MEALLER[kutu_meali][1])
                if (b.get("okunus_iste") or k.meta.get("okunus") is True) and b["kisim"] != "acilis" \
                        and not any(o[0] == "okunus" for o in b["ogeler"]):
                    if atif.k_bas:
                        k.uyarilar.append(f"{yer}: '{atif.ham}' kısmi âyet; okunuş yalnız tam âyete eklenir (gerekirse 'Okunuşu:' satırını elle yazın)")
                    else:
                        try:
                            ok = depo.okunus(atif)
                        except ayetmod.AyetHatasi as e:
                            k.uyarilar.append(f"{yer}: okunuş alınamadı: {e}")
                            ok = ""
                        if ok:
                            b["ogeler"].insert(0, ("okunus", ok))
                            b["oto_okunus"] = True
                            k.okunus_kullanildi = True
                b["ogeler"] = [o for o in b["ogeler"] if o[0] != "ar"]
    for fid, paralar in k.dipnotlar.items():
        for p in paralar:
            tara(p[1], f"[^{fid}]")


def _tek_no_sil(metin, atif):
    """Tek âyette sondaki âyet numarası atılır (atıf zaten dipnotta/kutuda); ardışık âyetlerde numaralar kalır."""
    if atif.bas == atif.son:
        return re.sub(r"\s*[٠-٩]+\s*$", "", metin)
    return metin


def _dipnot_denetle(k: Kitap):
    cagrilar = []

    def topla(metin):
        cagrilar.extend(DIPNOT_CAGRI.findall(metin or ""))

    for b in k.bloklar:
        if b["tur"] in ("p", "ar"):
            topla(b["metin"])
        elif b["tur"] == "liste":
            for o in b["ogeler"]:
                topla(o)
        elif b["tur"] == "tablo":
            for r in [b["baslik"]] + b["satirlar"]:
                for c in r:
                    topla(c)
        elif b["tur"] == "kutu":
            for o in b["ogeler"]:
                if isinstance(o[1], str):
                    topla(o[1])
                else:
                    for x in o[1]:
                        topla(x)
        elif b["tur"] == "baslik":
            topla(b["metin"])
        elif b["tur"] == "paralel":
            for o in b["ogeler"]:
                topla(o[1])
            topla(b["tr_baslik"])
            topla(b["ar_baslik"])
    for c in cagrilar:
        if c not in k.dipnotlar:
            k.hatalar.append(f"[^{c}] dipnot çağrısı var ama '[^{c}]: …' tanımı yok")
    sayim = {}
    for c in cagrilar:
        sayim[c] = sayim.get(c, 0) + 1
    for c, s in sayim.items():
        if s > 1:
            k.hatalar.append(f"[^{c}] dipnotu {s} kez çağrılmış; her dipnot bir kez kullanılır")
    for fid in k.dipnotlar:
        if not fid.startswith("__k") and fid not in sayim:
            k.uyarilar.append(f"[^{fid}] tanımlanmış ama metinde çağrılmamış")


def bolumler(k: Kitap):
    """Blokları bölümlere ayırır: her '#' başlığı ve her kısım değişimi yeni bölüm başlatır."""
    out = []
    cur = None
    for b in k.bloklar:
        if b["tur"] == "kisim":
            cur = None
            continue
        if b["kisim"] == "acilis":
            continue
        if b["tur"] == "baslik" and b["seviye"] == 1:
            cur = {"kisim": b["kisim"], "baslik": b, "bloklar": []}
            out.append(cur)
            continue
        if cur is None or cur["kisim"] != b["kisim"]:
            cur = {"kisim": b["kisim"], "baslik": None, "bloklar": []}
            out.append(cur)
        cur["bloklar"].append(b)
    return out
