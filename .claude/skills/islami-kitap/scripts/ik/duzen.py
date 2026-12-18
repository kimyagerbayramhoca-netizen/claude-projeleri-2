# -*- coding: utf-8 -*-
"""Sayfa ölçüleri ve cilt: kitap boyu (ad ya da ölçü), kenar boşlukları, punto, cilt türü.

PDF, Word ve kapak üreticileri hepsini buradan alır. Boy adları Türkiye'de matbaa ve yayınevlerinin
kullandığı adlardır; ölçüler kesim (son) ölçüsüdür, en x boy, mm.
"""
import re

# ad → (en, boy, açıklama)
BOYLAR = {
    "mini":   (100, 140, "Dua/cüz kitapçığı, cebe sığan küçük risâle"),
    "cep":    (110, 170, "Cep boy: dua, zikir, kısa risâle"),
    "kucuk":  (125, 195, "Küçük boy: ilmihal özeti, hikâye, gençlik kitabı"),
    "roman":  (135, 210, "Normal (roman) boy: telif ve tercüme kitapların çoğu, varsayılan"),
    "genis":  (140, 210, "Geniş roman boy: biraz daha geniş satırlı okuma kitabı"),
    "a5":     (148, 210, "A5: kurum ve dernek yayınları, ders notu"),
    "15x23":  (150, 230, "Ara boy: ders kitabı, şerh"),
    "orta":   (160, 240, "Orta boy: ilmî eser, tefsir/hadis şerhi, tez kitabı"),
    "ders":   (170, 240, "Ders/akademik boy"),
    "b5":     (176, 250, "B5: ansiklopedik eser, kaynak kitap"),
    "buyuk":  (195, 275, "Büyük boy: albüm, hat/mimari kitabı, büyük ilmihal"),
    "kare":   (200, 200, "Kare: çocuk kitabı"),
    "a4":     (210, 297, "A4: çalışma kitabı, form"),
}
ESANLAMLI = {
    "normal": "roman", "standart": "roman", "romanboy": "roman", "normalkitap": "roman", "13.5x21": "roman",
    "13,5x21": "roman", "135x210": "roman", "kitap": "roman",
    "cepboy": "cep", "11x17": "cep", "11x18": "cep", "duakitapcigi": "mini", "10x14": "mini",
    "kucukboy": "kucuk", "12.5x19.5": "kucuk", "12,5x19,5": "kucuk",
    "genisroman": "genis", "14x21": "genis",
    "ortaboy": "orta", "ilmi": "orta", "akademik": "orta", "16x24": "orta",
    "17x24": "ders", "buyukboy": "buyuk", "19.5x27.5": "buyuk", "19,5x27,5": "buyuk", "album": "buyuk",
    "cocuk": "kare",
}

# cilt türü: iç kenar (cilt payı) çarpanı, ek iç pay (mm), zorunlu forma katı, kapak düzeni
CILTLER = {
    "amerikan": dict(ad="Amerikan cilt (karton kapak, tutkallı sırt)", ic=0.135, ic_ek=0, forma=2, kapak="sirtli",
                     not_="En yaygın, en ekonomik cilt. 48 sayfanın altında sırt çok incelir."),
    "iplik":    dict(ad="İplik dikişli amerikan cilt (karton kapak)", ic=0.125, ic_ek=0, forma=16, kapak="sirtli",
                     not_="Formalar iplikle dikilir; kitap tam açılır, uzun ömürlüdür. Sayfa sayısı 16'nın katı olur."),
    "sert":     dict(ad="Sert kapak (mukavva ciltli, iplik dikişli)", ic=0.125, ic_ek=0, forma=16, kapak="sert",
                     not_="Kapak mukavvaya kaplanır, kitap bloğundan her yönde taşar. Şömiz (toz ceketi) eklenebilir."),
    "tel":      dict(ad="Tel dikiş (ortadan zımbalı)", ic=0.11, ic_ek=0, forma=4, kapak="tel",
                     not_="İnce kitapçıklar için (en çok ~64 sayfa). Sayfa sayısı 4'ün katı olur, sırt yoktur."),
    "spiral":   dict(ad="Spiral cilt", ic=0.10, ic_ek=8, forma=2, kapak="ayri",
                     not_="Delikler için iç kenara 8 mm eklenir; kitap düz açılır. Ön ve arka kapak ayrı sayfadır."),
}
CILT_ESANLAMLI = {
    "karton": "amerikan", "kartonkapak": "amerikan", "amerikancilt": "amerikan", "normal": "amerikan",
    "tutkal": "amerikan", "paperback": "amerikan", "ince": "amerikan",
    "iplikli": "iplik", "iplikdikis": "iplik", "ipliklikarton": "iplik", "dikisli": "iplik",
    "sertkapak": "sert", "ciltli": "sert", "cilt": "sert", "mukavva": "sert", "hardcover": "sert",
    "bez": "sert", "bezcilt": "sert", "deri": "sert", "lux": "sert", "luks": "sert",
    "teldikis": "tel", "zimba": "tel", "brosur": "tel", "kitapcik": "tel",
}


def _sade(s):
    s = str(s).lower().strip()
    for a, b in (("ı", "i"), ("ş", "s"), ("ğ", "g"), ("ü", "u"), ("ö", "o"), ("ç", "c"), ("â", "a"), ("î", "i"),
                 ("û", "u"), ("×", "x"), ("cm", "")):
        s = s.replace(a, b)
    return re.sub(r"[\s_\-]+", "", s)


def cilt_bul(s):
    k = _sade(s or "amerikan")
    k = CILT_ESANLAMLI.get(k, k)
    if k not in CILTLER:
        raise ValueError(f"cilt anlaşılamadı: '{s}'. Seçenekler: " + ", ".join(CILTLER))
    return k


def boy_listesi():
    satirlar = ["Kitap boyları (künyede  boyut: <ad>  ya da  boyut: 14x20):", ""]
    for ad, (g, y, a) in BOYLAR.items():
        olcu = f"{g / 10:g} x {y / 10:g} cm"
        satirlar.append(f"  {ad:<7} {olcu:<16} {a}")
    satirlar += ["", "Cilt türleri (künyede  cilt: <ad>):", ""]
    for ad, c in CILTLER.items():
        satirlar.append(f"  {ad:<9} {c['ad']}")
        satirlar.append(f"            {c['not_']}")
    return "\n".join(satirlar)


class Duzen:
    def __init__(self, meta):
        g, y, ad = self.boyut(str(meta.get("boyut") or "roman"))
        self.gen, self.yuk = g, y
        self.ad = ad
        self.cilt_kod = cilt_bul(meta.get("cilt"))
        self.cilt = CILTLER[self.cilt_kod]
        k = meta.get("kenar")
        if k:
            parca = [float(x) for x in re.split(r"[,\s]+", str(k).strip("[] ")) if x]
            if len(parca) != 4:
                raise ValueError("kenar: 'üst alt iç dış' biçiminde dört sayı (mm) olmalı, ör. 18 20 19 14")
            self.ust, self.alt, self.ic, self.dis = parca
        else:
            self.ust = round(y * 0.085, 1)
            self.alt = round(y * 0.10, 1)
            self.ic = round(g * self.cilt["ic"] + self.cilt["ic_ek"], 1)
            self.dis = round(g * 0.10, 1)
        p = meta.get("punto")
        if p:
            self.punto = float(p)
        else:
            self.punto = 9.5 if g <= 105 else 10 if g <= 125 else 10.5 if g <= 150 else 11 if g <= 180 else 11.5
        self.satir = float(meta.get("satir_araligi") or 1.42)
        self.tasma = float(meta.get("tasma") or 0)
        self.icerik_yuk = self.yuk - self.ust - self.alt
        self.icerik_gen = self.gen - self.ic - self.dis
        f = int(meta.get("forma") or 0)
        z = self.cilt["forma"]
        # cilt türünün gerektirdiği kat (tel: 4, iplik/sert: 16) künyedeki değerle uyumlu olmalı
        self.forma = max(f, z) if (not f or not z or max(f, z) % min(f, z) == 0) else f * z

    @staticmethod
    def boyut(s):
        """'roman', 'cep boy', 'A5', '13.5x21', '140x200mm' → (en_mm, boy_mm, ad)"""
        k = _sade(s)
        for ek in ("boyu", "boy"):
            if k.endswith(ek) and k[: -len(ek)] in BOYLAR:
                k = k[: -len(ek)]
        k = ESANLAMLI.get(k, k)
        if k in BOYLAR:
            g, y, _ = BOYLAR[k]
            return g, y, k
        m = re.fullmatch(r"(\d+(?:[.,]\d+)?)x(\d+(?:[.,]\d+)?)(mm)?", k)
        if not m:
            raise ValueError(f"boyut anlaşılamadı: '{s}'. Ad (cep, roman, orta, buyuk, a5 …) ya da ölçü "
                             "(13.5x21, 140x200mm) yazın; liste için: kitap.py boylar")
        a, b = float(m.group(1).replace(",", ".")), float(m.group(2).replace(",", "."))
        if not m.group(3) and a < 50 and b < 50:
            a, b = a * 10, b * 10
        for ad, (g, y, _) in BOYLAR.items():
            if (g, y) == (a, b):
                return a, b, ad
        return a, b, f"{a / 10:g}x{b / 10:g}"

    def adi(self):
        if self.ad in BOYLAR:
            return f"{self.ad} ({self.gen / 10:g} x {self.yuk / 10:g} cm)"
        return f"{self.gen / 10:g} x {self.yuk / 10:g} cm"
