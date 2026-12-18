# -*- coding: utf-8 -*-
"""Âyet metni: atıf çözümleme, quran.com'dan Mushaf (KFGQPC Hafs) metni ve meal çekme, önbellek, doğrulama.

Âyetin Arapçası hiçbir zaman ezberden yazılmaz: derleme sırasında buradan gelir.
Önbellek: <kitap klasörü>/.onbellek/ayetler.json (ağ yoksa bu dosya elle de doldurulabilir:
{"2:255": {"qpc": "<metin ve sonda Arapça âyet no>"}} ya da {"2:255": {"uthmani": "..."}}).
"""
import html
import json
import os
import re
import shutil
import ssl
import subprocess
import urllib.request
from pathlib import Path

from .veri import AYET_SAYILARI, MEALLER, OKUNUS, sure_adi

API = "https://api.quran.com/api/v4/verses/by_key/{k}?fields=text_qpc_hafs{t}"
API2 = "https://api.alquran.cloud/v1/surah/{s}/{e}"  # bir sûrenin bütün âyetleri, tek istekte
AR_RAKAM = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")
REF_RE = re.compile(r"^\s*(\d{1,3})\s*[:/]\s*(\d{1,3})(?:\s*[-–]\s*(\d{1,3}))?(?:\s*@\s*(\d{1,3})(?:\s*[-–]\s*(\d{1,3}))?)?\s*$")


class AyetHatasi(Exception):
    pass


class Atif:
    """2:255 · 2:255-257 · 2:255@1-6 (âyetin 1-6. kelimeleri)"""

    def __init__(self, metin: str):
        m = REF_RE.match(metin or "")
        if not m:
            raise AyetHatasi(f"âyet atfı anlaşılamadı: '{metin}' (beklenen: 2:255, 2:255-257 ya da 2:255@1-6)")
        self.sure = int(m.group(1))
        self.bas = int(m.group(2))
        self.son = int(m.group(3) or m.group(2))
        self.k_bas = int(m.group(4)) if m.group(4) else None
        self.k_son = int(m.group(5) or m.group(4)) if m.group(4) else None
        if not 1 <= self.sure <= 114:
            raise AyetHatasi(f"sûre numarası 1-114 arasında olmalı: '{metin}'")
        enfazla = AYET_SAYILARI[self.sure - 1]
        if not (1 <= self.bas <= self.son <= enfazla):
            raise AyetHatasi(f"{sure_adi(self.sure)} sûresi {enfazla} âyettir: '{metin}' geçersiz")
        if self.k_bas and self.bas != self.son:
            raise AyetHatasi(f"kelime aralığı (@) yalnızca tek âyette kullanılır: '{metin}'")
        self.ham = metin.strip()

    def anahtarlar(self):
        return [f"{self.sure}:{a}" for a in range(self.bas, self.son + 1)]

    def goster(self, yazim="diyanet") -> str:
        a = f"{self.bas}" if self.bas == self.son else f"{self.bas}-{self.son}"
        return f"{sure_adi(self.sure, yazim)} {self.sure}/{a}".replace("-", "–")


def _indir(url: str) -> dict:
    hata = None
    try:
        ctx = ssl.create_default_context(cafile=os.environ.get("SSL_CERT_FILE") or os.environ.get("REQUESTS_CA_BUNDLE") or None)
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "islami-kitap"}), timeout=25, context=ctx) as r:
            return json.load(r)
    except Exception as e:  # noqa: BLE001
        hata = e
    if shutil.which("curl"):
        p = subprocess.run(["curl", "-sSfL", "--max-time", "25", url], capture_output=True, text=True)
        if p.returncode == 0:
            return json.loads(p.stdout)
        hata = p.stderr.strip() or hata
    raise AyetHatasi(f"quran.com'a ulaşılamadı ({hata}). Önbelleği elle doldurun ya da ağ erişimini açın.")


TAG_RE = re.compile(r"<sup[^>]*>.*?</sup>|<[^>]+>", re.S)


class AyetDeposu:
    def __init__(self, klasor: Path, cevrimdisi=False):
        self.yol = Path(klasor) / ".onbellek" / "ayetler.json"
        self.veri = {}
        if self.yol.exists():
            self.veri = json.loads(self.yol.read_text(encoding="utf-8"))
        self.cevrimdisi = cevrimdisi
        self.degisti = False

    def kaydet(self):
        if self.degisti:
            self.yol.parent.mkdir(parents=True, exist_ok=True)
            self.yol.write_text(json.dumps(self.veri, ensure_ascii=False, indent=1), encoding="utf-8")
            self.degisti = False

    def _surenin(self, anahtar: str, edisyon: str):
        """alquran.cloud baskısını sûrenin tamamı için indirip önbelleğe yazar."""
        if self.cevrimdisi:
            raise AyetHatasi(f"{anahtar} ({edisyon}) önbellekte yok ve çevrimdışı çalışılıyor")
        sure = anahtar.split(":")[0]
        try:
            ayetler = _indir(API2.format(s=sure, e=edisyon))["data"]["ayahs"]
        except AyetHatasi as e:
            raise AyetHatasi(str(e).replace("quran.com", "alquran.cloud"))
        for a in ayetler:
            k = f"{sure}:{a['numberInSurah']}"
            self.veri.setdefault(k, {})[f"meal:{edisyon}"] = re.sub(r"\s+", " ", html.unescape(a["text"])).strip()
        self.degisti = True

    def _getir(self, anahtar: str, meal_id=None):
        kayit = self.veri.get(anahtar, {})
        if isinstance(meal_id, str):  # alquran.cloud: önce Arapçayı (quran.com), sonra sûrenin mealini al
            kayit = self._getir(anahtar)
            if f"meal:{meal_id}" not in kayit:
                self._surenin(anahtar, meal_id)
                kayit = self.veri[anahtar]
            return kayit
        gerek = ("qpc" not in kayit and "uthmani" not in kayit) or (meal_id and f"meal:{meal_id}" not in kayit)
        if gerek:
            if self.cevrimdisi:
                raise AyetHatasi(f"{anahtar} önbellekte yok ve çevrimdışı çalışılıyor")
            t = f"&translations={meal_id}" if meal_id else ""
            v = _indir(API.format(k=anahtar, t=t))["verse"]
            kayit["qpc"] = v["text_qpc_hafs"].replace("۞", "").strip()
            for tr in v.get("translations") or []:
                temiz = html.unescape(TAG_RE.sub("", tr["text"])).strip()
                kayit[f"meal:{tr['resource_id']}"] = re.sub(r"\s+", " ", temiz)
            self.veri[anahtar] = kayit
            self.degisti = True
        return kayit

    def arapca(self, atif: Atif):
        """(metin, yazı türü) döner; yazı türü 'qpc' (KFGQPC Hafs yazı tipi) ya da 'uthmani' (Amiri Quran)."""
        parcalar, tur = [], "qpc"
        for k in atif.anahtarlar():
            kayit = self._getir(k)
            if "qpc" in kayit:
                parcalar.append(kayit["qpc"])
            else:
                tur = "uthmani"
                no = k.split(":")[1].translate(AR_RAKAM)
                parcalar.append(kayit["uthmani"].strip() + " " + no)
        metin = " ".join(parcalar)
        if atif.k_bas:
            kelimeler = metin.split()
            if kelimeler and re.fullmatch(r"[٠-٩]+", kelimeler[-1]):
                kelimeler = kelimeler[:-1]
            if atif.k_son > len(kelimeler):
                raise AyetHatasi(f"{atif.ham}: âyet {len(kelimeler)} kelime, {atif.k_son}. kelime yok")
            metin = " ".join(kelimeler[atif.k_bas - 1: atif.k_son])
        return metin, tur

    def meal(self, atif: Atif, meal_adi: str):
        if meal_adi not in MEALLER:
            return None
        mid = MEALLER[meal_adi][0]
        parcalar = []
        for k in atif.anahtarlar():
            t = html.unescape(self._getir(k, mid).get(f"meal:{mid}", "")).strip()
            # Bazı meallerde (Diyanet) birkaç âyet tek cümlede çevrilir ve aynı metin her âyette tekrarlanır
            if t and (not parcalar or parcalar[-1] != t):
                if parcalar and not re.search(r"[.!?…:]['\"”’]?$", parcalar[-1]) and t[:1].isupper() \
                        and not re.match(r"(Allah|Rabb|Hz\.|Musa|İsa|Harun|Kur|\w+['’])", t):
                    t = ("i" if t[0] == "İ" else "ı" if t[0] == "I" else t[0].lower()) + t[1:]
                parcalar.append(t)
        return " ".join(parcalar).strip()

    def okunus(self, atif: Atif):
        """Âyetin Türkçe çeviriyazısı (okunuşu). Ayın harfi için kullanılan ` işareti ʿ olarak basılır."""
        eid = OKUNUS[0]
        parcalar = []
        for k in atif.anahtarlar():
            t = self._getir(k, eid).get(f"meal:{eid}", "").strip()
            if t:
                parcalar.append(t.replace("`", "ʿ"))
        return " ".join(parcalar)

    def meal_tasiyor(self, atif: Atif, meal_adi: str):
        """Meal, istenen aralığın dışındaki âyetlerle ortak tek cümle mi? Öyleyse (bas, son) kapsamını döndürür."""
        if meal_adi not in MEALLER:
            return None
        mid = MEALLER[meal_adi][0]

        def m(no):
            if no < 1 or no > AYET_SAYILARI[atif.sure - 1]:
                return None
            return html.unescape(self._getir(f"{atif.sure}:{no}", mid).get(f"meal:{mid}", "")).strip()

        bas, son = atif.bas, atif.son
        ilk, sonuncu = m(bas), m(son)
        while bas > 1 and ilk and m(bas - 1) == ilk:
            bas -= 1
        while sonuncu and m(son + 1) == sonuncu:
            son += 1
        return (bas, son) if (bas, son) != (atif.bas, atif.son) else None


# --- Doğrulama: elle yazılmış Arapça, gerçekten o âyetin parçası mı? ---
_HAREKE = re.compile(r"[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640\u08D3-\u08FF\u06E5\u06E6]")
_UZUN = str.maketrans("", "", "اٱأإآءؤئوىيۥۦ ")


def iskelet(metin: str) -> str:
    """Hareke, uzatma ve imlâ farklarını (mushaf hattı / imlâî yazım) yok sayan ünsüz iskeleti."""
    m = _HAREKE.sub("", metin)
    m = m.replace("ة", "ه").replace("ک", "ك").replace("ی", "ي")
    m = re.sub(r"[٠-٩0-9﴾﴿()«»۝.,،؛:!?\-]", "", m)
    return m.translate(_UZUN)


def parca_mi(yazilan: str, asil: str) -> bool:
    a, b = iskelet(yazilan), iskelet(asil)
    return bool(a) and a in b
