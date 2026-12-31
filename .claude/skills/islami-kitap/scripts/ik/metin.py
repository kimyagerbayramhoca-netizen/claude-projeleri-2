# -*- coding: utf-8 -*-
"""Düz metin (.txt, UTF-8): e-kitap, web, sesli okuma, çeviri ve arşiv için.

Her paragraf tek satır; başlıklar altı çizili; dipnotlar [1] biçiminde, her bölümün sonunda toplanır;
Arapça ve Kur'ân metni kendi satırında, âyet ﴿ ﴾ içinde ve kaynağıyla.
"""
import re
from pathlib import Path

from . import kaynak as kaynakmod
from .satir import buyuk_harf, duz, tipografi
from .veri import MEALLER, OKUNUS

GEN = 72


class MetinYazar:
    def __init__(self, k):
        self.k = k
        self.satirlar = []
        self.notlar = []          # bölüm sonu dipnotları
        self.sayac = 0
        self.kullanilan = {}
        self.surekli = str(k.meta.get("dipnot_numara")) == "surekli"

    def dn(self, fid):
        if fid not in self.k.dipnotlar:
            return ""
        if fid in self.kullanilan:
            return f"[{self.kullanilan[fid]}]"
        self.sayac += 1
        self.kullanilan[fid] = self.sayac
        parcalar = [duz(m, self.k) for _, m in self.k.dipnotlar[fid]]
        self.notlar.append(f"[{self.sayac}] " + parcalar[0] + "".join("\n    " + p for p in parcalar[1:]))
        return f"[{self.sayac}]"

    def d(self, metin):
        return duz(metin, self.k, self.dn)

    def yaz(self, *s):
        self.satirlar.extend(s)

    def bos(self):
        if self.satirlar and self.satirlar[-1] != "":
            self.satirlar.append("")

    def baslik(self, metin, isaret):
        self.bos()
        self.yaz(metin, isaret * min(len(metin), GEN), "")

    def notlari_bosalt(self):
        if self.notlar:
            self.bos()
            self.yaz("-" * 20)
            self.yaz(*self.notlar)
            self.yaz("")
            self.notlar = []

    def kutu(self, b):
        tur = b["kutu"]
        og = b["ogeler"]

        def dn():  # kutunun metninden sonra çağrılır: numara okuma sırasına göre artsın
            return self.dn(b["dipnot"]) if b.get("dipnot") else ""

        kaynak_kutuda = self.k.meta["kaynak_yeri"] != "dipnot" or b["kisim"] == "acilis"
        self.bos()
        if tur == "ayet":
            ar = (b.get("arapca") or ("", ""))[0]
            if ar:
                self.yaz("﴿" + ar + "﴾")
            for o in og:
                if o[0] == "okunus":
                    self.yaz("Okunuşu: " + self.d(o[1]))
            trler = [o for o in og if o[0] == "tr"]
            for i, o in enumerate(trler):
                metin = self.d(o[1])
                if not metin.lstrip().startswith(("“", '"')):
                    metin = f"“{metin}”"
                self.yaz(metin + (dn() if i == len(trler) - 1 else ""))
            if b.get("atif"):
                ek = f', {b["meal_kaynak"]}' if b.get("meal_kaynak") else ""
                self.yaz(f'({b["atif"].goster(self.k.meta["yazim"])}{ek})')
                if self.k.meta.get("ayet_karekod") is True and b["kisim"] != "acilis":
                    from . import karekod
                    self.yaz(f"Tilâvet: {karekod.ayet_adresi(b['atif'])}")
            self.yaz("")
            return
        etiket = {"hadis": "Hadis", "soz": "Söz", "kavram": "Kavram", "dua": "Dua", "not": "Not", "uyari": "Dikkat",
                  "alinti": "Alıntı", "siir": "Şiir"}.get(tur)
        bas = self.d(b["baslik"]) if b.get("baslik") and tur in ("kavram", "dua", "not", "uyari", "soz") else ""
        if tur == "soz" and bas:
            bas = f"{bas}:"
        if etiket and tur not in ("ortala", "arapca"):
            self.yaz(f"[{etiket}{(': ' + bas) if bas and tur != 'soz' else ''}]")
        if tur == "soz" and bas:
            self.yaz(bas)
        trler = [i for i, o in enumerate(og) if o[0] in ("tr", "okunus", "misra", "beyit")]
        son = trler[-1] if trler else None
        for i, o in enumerate(og):
            ek = dn if (i == son and not kaynak_kutuda) else lambda: ""
            if o[0] == "ar":
                self.yaz(self.d(o[1]))
            elif o[0] == "okunus":
                self.yaz("Okunuşu: " + self.d(o[1]) + ek())
            elif o[0] == "tr":
                on = "Anlamı: " if tur == "dua" and any(x[0] == "okunus" for x in og) else ""
                self.yaz(on + self.d(o[1]) + ek())
            elif o[0] == "beyit":
                self.yaz(self.d(o[1][0]) + "   " + self.d(o[1][1]) + ek())
            elif o[0] == "misra":
                self.yaz(self.d(o[1]) + ek())
            elif o[0] == "bosluk":
                self.yaz("")
        if son is None and b.get("dipnot") and not kaynak_kutuda:
            self.yaz(dn())
        if kaynak_kutuda and b.get("kaynak"):
            self.yaz("— " + self.d(b["kaynak"]))
        self.yaz("")

    def blok(self, b):
        t = b["tur"]
        if t == "p":
            self.yaz(self.d(b["metin"]), "")
        elif t == "ar":
            self.yaz(self.d(b["metin"]), "")
        elif t == "baslik":
            et = (tipografi(b["etiket"]) + ": ") if b.get("etiket") else ""
            self.baslik(et + self.d(b["metin"]), "=" if b["seviye"] == 1 else "-" if b["seviye"] == 2 else "·")
        elif t == "liste":
            for j, o in enumerate(b["ogeler"], 1):
                self.yaz((f"{j}. " if b["sirali"] else "• ") + self.d(o))
            self.yaz("")
        elif t == "tablo":
            for r in [b["baslik"]] + b["satirlar"]:
                self.yaz(" | ".join(self.d(c) for c in r))
            self.yaz("")
        elif t == "besmele":
            self.yaz(self.k.ayetler.get("1:1@1-4", ("\uFDFD", ""))[0], "")
        elif t == "ayrac":
            self.yaz("* * *", "")
        elif t == "resim":
            if b.get("aciklama"):
                self.yaz(f"[Resim: {self.d(b['aciklama'])}]", "")
        elif t == "harita":
            from . import harita
            self.yaz(f"[Harita: {self.d(b['aciklama'])}]" if b["aciklama"] else "[Harita]", *harita.dokum(self.k, b), "")
        elif t == "kutu":
            self.kutu(b)
        elif t == "izah_bas":
            self.baslik("İZAH" + (": " + self.d(b["baslik"]) if b.get("baslik") else ""), "~")
        elif t == "izah_son":
            self.yaz("~" * 24, "")
        elif t == "paralel":
            if b.get("tr_baslik") or b.get("ar_baslik"):
                self.yaz(" · ".join(x for x in (self.d(b.get("tr_baslik") or ""), self.d(b.get("ar_baslik") or "")) if x))
            for metin in b["ar"]:
                self.yaz(self.d(metin))
            son = len(b["tr"]) - 1
            for j, metin in enumerate(b["tr"]):
                self.yaz(self.d(metin) + (self.dn(b["dipnot"]) if j == son and b.get("dipnot") else ""))
            self.yaz("")
        elif t == "karekod":
            self.yaz((self.d(b["aciklama"]) + ": " if b["aciklama"] else "") + b["adres"], "")

    def acilis(self):
        for b in self.k.bloklar:
            if b["kisim"] == "acilis":
                self.blok(b)
        self.bos()
        self.yaz("* * *", "")

    def kur(self):
        m = self.k.meta
        if self.k.acilis and m["acilis_yeri"] == "ilk":
            self.acilis()
        self.yaz(buyuk_harf(tipografi(m["baslik"])))
        if m["alt_baslik"]:
            self.yaz(tipografi(m["alt_baslik"]))
        if m["yazar"]:
            self.yaz("", tipografi(m["yazar"]))
        for et, an in (("Hazırlayan", "hazirlayan"), ("Çeviren", "cevirmen"), ("Editör", "editor")):
            if m[an]:
                self.yaz(f"{et}: {m[an]}")
        alt = ", ".join(str(x) for x in (m["yayinevi"], m["sehir"], m["yil"]) if x)
        if alt:
            self.yaz(alt)
        if m["isbn"]:
            self.yaz(f"ISBN: {m['isbn']}")
        if self.k.meal_kullanildi:
            self.yaz(f"Âyet mealleri: {self.k.meal_satiri()}")
        if self.k.okunus_kullanildi:
            self.yaz(f"Âyet okunuşları: {OKUNUS[1]}")
        if self.k.acilis and m["acilis_yeri"] != "ilk":
            self.yaz("")
            self.acilis()
        if m["ithaf"]:
            self.yaz("", tipografi(m["ithaf"]))
        self.yaz("", "")
        for bol in kaynakmod.bolumler(self.k):
            bb = bol["baslik"]
            if bb is None and not bol["bloklar"]:
                continue
            if bb:
                self.bos()
                self.yaz("")
                et = (tipografi(bb["etiket"]) + ": ") if bb.get("etiket") else ""
                self.baslik(et + self.d(bb["metin"]), "=")
            for b in bol["bloklar"]:
                self.blok(b)
            if not self.surekli:
                self.notlari_bosalt()
                self.sayac = 0 if str(self.k.meta.get("dipnot_numara")) != "surekli" else self.sayac
                self.kullanilan = {}
        self.notlari_bosalt()
        if self.k.lugat:
            self.bos()
            self.yaz("")
            self.baslik(tipografi(m["lugatce_baslik"]), "=")
            for _, ogeler in kaynakmod.lugat_listesi(self.k):
                for kelime, anlam in ogeler:
                    self.yaz(f"{tipografi(kelime)}: {self.d(anlam)}")
        metin = "\n".join(self.satirlar)
        metin = re.sub(r"\n{3,}", "\n\n", metin).strip() + "\n"
        return metin


def uret(k, hedef: Path):
    y = MetinYazar(k)
    s = y.kur()
    hedef.parent.mkdir(parents=True, exist_ok=True)
    hedef.write_text(s, encoding="utf-8")
    return {"satir": s.count("\n")}
