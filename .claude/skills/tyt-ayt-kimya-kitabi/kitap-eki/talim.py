"""Talim: durağın KARŞI SAYFASINA alıştırma (ORTAK EK; bütün kitaplar: 9, 10, TYT, AYT).

Solda (çift sayfa) anlatım, sağda (tek sayfa) kolaydan zora 6–8 soru. Üç basamak: Çırak (tek adım), Kalfa (iki adım),
Usta (TYT ya da AYT düzeyi). Cevaplar sağ alt köşe öne katlanınca görünür; yanlış şıkların nedeni ters yazılıdır.

Sorular ünitenin uretec/talim.json dosyasındadır ve TEK KAYNAKTIR: sayfa, köşedeki cevap listesi, çeldirici nedenleri,
öğretmen nüshasının kırmızıları ve denetim aynı veriden çıkar. Ortak dosyaların (stil.css, kur_ortak.py …) hiçbiri değişmez.

Kurulum (ünitenin uretec/kur.py dosyası):
    import talim
    u = KO.Unite(__file__, SAYFA, SIMDI)
    talim.bagla(u)

Şablon (uretec/sablon.html):
    <head> … {{talim-stil}} … </head>
    <section class="sayfa s3">{{zemin}}{{hud|3}}{{cini}}{{talim|3}}{{alt|3|kose-on}}</section>       tam sayfa (tek numara)
    <section class="sayfa s4"> … {{talim-kose|3}}{{alt|4|kose-arka}}</section>                       cevaplar (hemen arkası)
  Yarım sayfa düzeni (sayfada başka kartlar da varsa): {{talim-basamak|3|cirak|kalfa}} · {{talim-rontgen|3}} ·
  {{talim-kose-on|3}}. Sayfanın sağ alt 64 × 64 mm'si ve arka sayfanın sol alt 64 × 64 mm'si boş kalır.
  Arka sayfada köşe açılamıyorsa: talim.json'da "cevap": "ters" → cevaplar aynı sayfada ters yazılı kutuda ({{alt|3}}, köşe yok).
  Hazır üniteye araya sayfa eklerken numaralar kimliktir ve kaymaz: önce sayfa_duzeni.py'yi oku.

Katlama denemesi (tek yaprak, arkalı önlü): python3 yerel-ortak/talim.py <ünite klasörü> 3 → katlama-03.html; sonra render.js.

Denetim (uretec/dogrula.py):
    import talim
    talim.denetle(__file__, html)      # hesaplar, dayanaklar, tek doğru şık, çeldirici nedenleri, şık sırası, köşeye sığma, akçe
Yerleşim (üst üste binen kutular): node yerel-ortak/ek_olc.js unite.html

talim.json: {"3": {"ust", "baslik", "rozet", "anlatim": 2, "akce": 50, "basamaklar": [{"ad": "cirak", "akce": 5, "sorular": […]}…],
  "donus": [{"sorular": [1, 4], "baslik": "Köprü"}…] (yanlış yapan nereye dönecek: "baslik" anlatım sayfasındaki bir başlığın
  aynısıdır; başka bir söz yazacaksan "ara": "sayfada aynen geçen söz" ekle; dört sayfalık durakta başlık başka anlatım
  sayfasındaysa "sayfa": o sayfanın kimliği; ifadeleri iki ayrı kutuya dayanan soru iki başlıkta geçebilir), "sabit": "N_A = 6,02·10^23" (sayfadaki bütün sorularda geçen sabitler ya da
  atom kütleleri; başlıkta yazar)}}. "akce": 0 → bonus sayfa: akçe yazılmaz, ünitenin toplamı değişmez (basamaklarda "akce" gerekmez).
  Soru türleri ("tur"):
    dy      ifadeler: [{"metin", "dogru": true, "hesap"}]                          doğru mu, yanlış mı
    tablo   sutunlar: […], satirlar: [["12,04·10^23", {"bos": "2", "hesap"}] …]     boş hücreleri doldur
    kisa    cevap, birim, hesap (isteğe bağlı: resim)                              kısa cevap, çözüm alanı
    sirala  ogeler: [{"ad": "I", "metin", "resim", "hesap"}], cevap: ["III", …]     çoktan aza sırala (verilerden yalnız birine
            bakmak doğru sırayı vermemeli; denetlenir)
    test    siklar: {"A": {"metin", "hesap", "neden"} …, "dogru": true}            beş şık; ya da
            yargilar: [{"metin", "dogru", "hesap"}] + siklar: {"A": {"kume": ["I"], "neden"} …}; neden, o şıkta yanlış
            değerlendirilen yargıların hepsini anar ("I yanlış, II doğru: …"); hepsi tek bir yanılgıdan doğuyorsa
            "sanki": [yargıların yanılgıyla hesabı …] yazılır ve o hesabın tam bu şıkka vardığı denetlenir
            "sec": "en büyük" (ya da "en küçük"): şıkların hesabı ölçülen niceliktir, doğru şık en büyüğüdür; sözlü şıkta hesap,
            ifadenin doğru olup olmadığını verir. "dizilis": "tek" (şıklar alt alta) ya da "iki" (iki sütun)
  "test" türünde "sablon": ÖSYM şablonunun numarası, 1–17 (osym-sablonlari.md); dağılımı sablon_say.py sayar.
  Ortak alanlar: et (başlık), soru, resim ({{yer-tutucu}} olabilir), kose (köşedeki kısa cevap; yoksa cevaptan yazılır),
  "alan": "yok" (hesapsız, sözlü soruda çözüm alanı basılmaz) ya da "tek" (tek satırlık işlem: alan 7 mm’ye inebilir; öbürlerinde en az 10 mm),
  yanilgi: {"cevap", "neden"} (açık uçlu soruda sık yapılan yanlış). Metinlerde kur_ortak.zengin kısa yazımı geçer.
  hesap: Python ifadesi; NA, M, mk("CO2"), atom("CO2"), formul("CO2"), yakin(a, b), Z("Fe"), periyot("Fe"), grup("Fe") (1–18),
  grupAB("Fe") ("8B"), sinif("Si") ("yarı metal"), all, any, range kullanılabilir. Sonuç, sayfadaki sayıyla karşılaştırılır; yanlış şıkların hesabı
  da yazılır, böylece her çeldiricinin gerçek bir hatadan doğduğu denetlenir.
  dayanak: hesaplanamayan (sözlü) bilgide hesap yerine yazılır: "dayanak": [2, "su moleküllerinin kutupları"] → bu söz kitabın o
  sayfasında (kimliği 2) geçmelidir; söz, bilginin DOĞRUSUNU söyler. "1 == 1" gibi hiçbir şey hesaplamayan hesap hatadır.
  Dayanakla bağlanan her madde denetimde ELLE satırıyla listelenir: betik sözün geçtiğini görür, sözün o bilgiyi kanıtladığını görmez.
"""
import ast
import json
import os
import re

import sayfa_duzeni as SD
from cizim import katla as KC
from cizim.renkler import OBS, OBS2, KEH, KEH_A, KEH_K, GOL_K, KOB, MER
from cizim.temel import f

BASAMAK = {"cirak": ("Çırak", "tek adım"), "kalfa": ("Kalfa", "iki adım"), "usta": ("Usta", None)}
SIRA = ("cirak", "kalfa", "usta")
ROZET_RENK = {"cirak": "gol", "kalfa": "keh", "usta": "kob"}
NO_RENK = {"cirak": GOL_K, "kalfa": KEH_K, "usta": KOB}
PAMUK = {"kose": "Önce çöz, sonra <b>köşeyi katla</b>. Miyav!", "ters": "Önce çöz, sonra <b>kitabı çevir</b>. Miyav!"}
KOSE = 64.0                                  # köşe karesi (mm); katla.KOSE_A ile aynı
KOSE_YAZI, KOSE_SOL, KOSE_UST = 3.9, 6.0, 13.6    # cevap yazısı (mm), sol boşluk, ilk satırın taban çizgisi
KOSE_PAY = 2.2                               # yazı ile kat çizgisi arasındaki en az pay (mm)
TASMA = 4.0                                  # köşe rengi kesim çizgisinin bu kadar dışına uzar (mm); bıçak kayarsa beyaz kalmasın


# ------------------------------------------------------------------ veri

def oku(uretec):
    yol = os.path.join(uretec, "talim.json")
    with open(yol, encoding="utf-8") as fp:
        veri = json.load(fp)
    for v in veri.values():
        n = 0
        for b in v["basamaklar"]:
            for s in b["sorular"]:
                n += 1
                s["no"], s["basamak"] = n, b["ad"]
        v["sayi"] = n
    return veri


def sorular(v, *adlar):
    return [s for b in v["basamaklar"] if not adlar or b["ad"] in adlar for s in b["sorular"]]


def nedenli_sorular(v):
    """Ters yazılı kutuda nedeni bulunan sorular, bulunma ekiyle: 4–8’de · ardışık değilse 4, 5 ve 7’de."""
    from kur_ortak import sayi_eki
    n = [s["no"] for s in sorular(v) if s.get("yanilgi") or s["tur"] == "test"]
    ardisik = len(n) > 2 and n[-1] - n[0] == len(n) - 1
    metin = f"{n[0]}–{n[-1]}" if ardisik else " ve ".join(x for x in (", ".join(map(str, n[:-1])), str(n[-1])) if x)
    return f"{metin}’{sayi_eki(n[-1])}"


def kume_metni(kume):
    """["I"] → Yalnız I · ["I", "III"] → I ve III · ["I", "II", "III"] → I, II ve III"""
    return f"Yalnız {kume[0]}" if len(kume) == 1 else ", ".join(kume[:-1]) + " ve " + kume[-1]


def sik_metni(s, h):
    x = s["siklar"][h]
    return x.get("metin") or kume_metni(x["kume"])


def dogru_harf(s):
    """Doğru şık: yargılı soruda yargıların kümesinden, ötekilerde "dogru": true işaretinden."""
    if s.get("yargilar"):
        dogru = [ad for ad, y in zip(ROMA, s["yargilar"]) if y["dogru"]]
        return [h for h, x in s["siklar"].items() if x["kume"] == dogru]
    return [h for h, x in s["siklar"].items() if x.get("dogru")]


ROMA = ("I", "II", "III", "IV")


def oncul_deseni(liste):
    """(öncüllü soru sayısı, [I, II, III kaçında doğru]). Bir öncül hep doğru çıkarsa öğrenci soruyu okumadan şık eler."""
    o = [s["yargilar"] for s in liste if len(s.get("yargilar") or ()) == 3]
    return len(o), [sum(bool(y[i]["dogru"]) for y in o) for i in range(3)]


def desen_dengeli(n, d):
    return all(n / 4 <= x <= n * .75 for x in d)


def kose_cevabi(s):
    """Sorunun köşede görünen kısa cevabı."""
    if s.get("kose"):
        return s["kose"]
    t = s["tur"]
    if t == "dy":
        return ", ".join(f'{h} {"D" if i["dogru"] else "Y"}' for h, i in zip("abcd", s["ifadeler"]))
    if t == "tablo":
        return "; ".join(h["bos"] for r in s["satirlar"] for h in r if isinstance(h, dict))      # nokta çarpma sanılmasın
    if t == "sirala":
        return " > ".join(s["cevap"])
    if t == "test":
        return dogru_harf(s)[0]
    return f'{s["cevap"]} {s.get("birim", "")}'.strip()


def kose_yazimi(metin):
    """kur_ortak.zengin kısa yazımı → katla.yazi yazımı: 10^24 → 10^{24} · {CO2} → CO_2"""
    metin = re.sub(r"\{([A-Z][A-Za-z0-9()]*)\}", lambda m: re.sub(r"(\d+)", r"_{\1}", m.group(1)), metin)
    return re.sub(r"\^([-−+]?\d+)", lambda m: "^{" + m.group(1).replace("-", "−") + "}", metin)


_BINLIK = re.compile(r"(?<=\d)[ \u00a0](?=\d{3}(?!\d))")                 # 10 800: binlik boşluğu
_SAY = r"\d+(?: \d{3}(?!\d))*(?:,\d+)?(?:·10\^[-−]?\d+)?"
_ISR = rf"(?:−?{_SAY}|\(−{_SAY}\))"                                       # eksi sayı: −98 ya da (−394)
_ISLEM = re.compile(rf"{_ISR}(?: [·+−÷=≈] {_ISR})+(?: (?:mol|g|L|mL|tane|kJ)\b)?")


_BIRIM = re.compile(r"(\d) (?=(?:mol|g|L|mL|cm|tane|atom|atm|akçe|kat|kJ)\b|°C)")


_SABIT = re.compile(r"\b([A-Z][a-z]?|N<sub>A</sub>|sayısı) = (?=\d)")


def bagla_birim(metin):
    """Sayı ile birimi, verilen sabitler ve binlikler satır sonunda ayrılmasın: 2 mol → 2&nbsp;mol · S = 32 → S&nbsp;=&nbsp;32 · 10 800."""
    return _SABIT.sub(r"\1&nbsp;=&nbsp;", _BIRIM.sub(r"\1&nbsp;", _BINLIK.sub("&nbsp;", metin)))


def bolunmez(metin):
    """Kısa işlemleri (0,2 · 3 = 0,6 mol) satır sonunda bölünmeyecek kutuya alır."""
    return _ISLEM.sub(lambda m: f'<span class="n">{m.group(0)}</span>', metin)


# ------------------------------------------------------------------ köşe: arka yüzde yan dönük basılan cevap listesi

def kose_yerlesim(v, a=KOSE):
    """Köşe listesinin satırları: [(soru, metin, taban y, yazı x, kullanılabilir en, metnin eni)] (katlı görünüm, mm)."""
    s = sorular(v)
    son = a - KOSE_SOL - 5.2 - KOSE_PAY - 6.2              # son satırda en az 6,2 mm yazı yeri kalsın
    adim = min(5.6, (son - 1.0 - KOSE_UST) / max(1, len(s) - 1))
    out = []
    for i, q in enumerate(s):
        y = KOSE_UST + i * adim
        m = kose_yazimi(kose_cevabi(q))
        en = a - (y + 1.0) - (KOSE_SOL + 5.2) - KOSE_PAY
        out.append((q, m, y, KOSE_SOL + 5.2, en, KC.genislik(m, KOSE_YAZI)))
    return out


def kose_liste(v, a=KOSE):
    """Cevap listesi, katlı görünüm koordinatında (p sağa, q aşağı; dik açı sol üstte, p + q ≤ a)."""
    o = [f'<path d="M0 0 H{f(a)} L0 {f(a)} Z" fill="{KEH_A}"/>', KC._cip(KOSE_SOL, 5.2, "CEVAPLAR", KEH, OBS)[0],
         '<use href="#pamuk-bas-gulen" x="42" y="2.4" width="9.4" height="9.2"/>']
    for q, m, y, x, en, _ in kose_yerlesim(v, a):
        o.append(f'<circle cx="{f(KOSE_SOL + 1.9, 2)}" cy="{f(y - 1.35, 2)}" r="1.9" fill="{NO_RENK[q["basamak"]]}"/>')
        o.append(KC.yazi(str(q["no"]), KOSE_SOL + 1.9, y - .3, 2.9, "#FFFFFF", "baloo", "orta")[0])
        o.append(KC.yazi(m, x, y, KOSE_YAZI, OBS, "baloo", en=en)[0])
    return "".join(o)


def kose_arka(v, a=KOSE):
    """Arka yüz, sol alt köşe: liste translate(0 a) rotate(-90) ile basılır (katla.kose_arka ile aynı geometri)."""
    t = f(a + TASMA)
    return (f'<svg class="kose-svg arka" viewBox="0 0 {f(a)} {f(a)}" data-serbest="" data-talim-kose="">'
            f'<path d="M{f(-TASMA)} {f(-TASMA)} V{t} H{t} Z" fill="{KEH_A}"/>'
            f'<g transform="translate(0 {f(a)}) rotate(-90)">{kose_liste(v, a)}</g>'
            f'<path d="M0 0 L{f(a)} {f(a)}" stroke="{MER}" stroke-width=".55" stroke-dasharray="2.2 1.5"/></svg>')


def kose_on(v):
    """Ön yüz: ortak köşe çizimi, cevap sayısıyla."""
    svg = KC.kose_on()
    for eski, yeni in ((">Köşeyi katlayınca<", ">Önce çöz, sonra katla:<"),
                       (">cevap burada belirir.<", f'>{v["sayi"]} cevap burada belirir.<'),
                       (">cevap arka yüzde<", ">cevaplar arka yüzde<")):
        svg = svg.replace(eski, yeni)
    a, t = f(KOSE), f(KOSE + TASMA)
    ucgen = f'<path d="M{a} 0 V{a} H0 Z" fill="{KEH_A}"/>'
    if ucgen not in svg:
        raise ValueError("katla.kose_on çizimi değişmiş: taşma payı eklenemedi")
    return svg.replace(ucgen, f'<path d="M{t} {f(-TASMA)} V{t} H{f(-TASMA)} Z" fill="{KEH_A}"/>')


# ------------------------------------------------------------------ sayfa parçaları

class _Yapi:
    def __init__(self, u, z):
        self.u, self.z = u, z
        self.c = lambda metin: u._cozumle(bagla_birim(z(metin)))          # kısa yazım + {{yer-tutucu}} + bölünmez birim

    # ---- küçük parçalar
    def resim(self, s, cls="tl-resim"):
        return f'<span class="{cls}">{self.u._cozumle(s["resim"])}</span>' if s.get("resim") else ""

    def sag_resim(self, s):
        """Sağa yaslı resim: yazı yanından ve altından akar."""
        return self.resim(s, "tl-resim sag")

    def cevap_satiri(self, ic):
        return f'<div class="tl-cevap"><span>Cevap</span>{ic}</div>'

    def alan(self, s):
        """Çözüm alanı: "alan" yazılmamışsa tam boy; "tek" tek satırlık işlem; "yok" sözlü soru."""
        t = s.get("alan", "")
        return "" if t == "yok" else f'<div class="karalama tl-alan{" tek" if t == "tek" else ""}"></div>'

    # ---- soru türleri
    def dy(self, s):
        o = []
        for h, i in zip("abcd", s["ifadeler"]):
            d, y = (" data-dogru", "") if i["dogru"] else ("", " data-dogru")
            o.append(f'<li><b>{h}</b><span>{self.c(i["metin"])}</span><span class="tl-dy"><i{d}>D</i><i{y}>Y</i></span></li>')
        return f'<ul class="tl-ifade">{"".join(o)}</ul>'

    def tablo(self, s):
        bas = "".join(f"<th>{self.c(x)}</th>" for x in s["sutunlar"])
        sat = "".join("<tr>" + "".join(f'<td class="bos"><span class="ogr">{self.c(h["bos"])}</span></td>' if isinstance(h, dict)
                                       else f"<td>{self.c(h)}</td>" for h in r) + "</tr>" for r in s["satirlar"])
        return f'<table class="tl-tablo"><tr>{bas}</tr>{sat}</table>'

    def kisa(self, s):
        return (self.alan(s) +
                self.cevap_satiri(f'<i class="bosluk"><span class="ogr">{self.c(s["cevap"])}</span></i><b>{self.c(s.get("birim", ""))}</b>'))

    def sirala(self, s):
        og = "".join(f'<div><b>{x["ad"]}</b>{self.resim(x)}<span>{self.c(x["metin"])}</span>'
                     f'<small><i class="bosluk"><span class="ogr">{self.c(x["ara"])}</span></i>{self.c(s["ara_birim"])}</small></div>' for x in s["ogeler"])
        kutu = '<em>&gt;</em>'.join(f'<i class="bosluk"><span class="ogr">{x}</span></i>' for x in s["cevap"])
        return f'<div class="tl-ogeler">{og}</div><div class="tl-cevap tl-sira"><span>Cevap</span>{kutu}</div>'

    def test(self, s):
        dogru = dogru_harf(s)
        sik = "".join(f'<div class="sik"{" data-dogru" if h in dogru else ""}><b>{h}</b>{self.c(sik_metni(s, h))}</div>' for h in s["siklar"])
        soru = f'<p class="soru">{self.c(s["soru"])}</p>'
        if s.get("yargilar"):                 # kök tam genişlikte, resim yargıların yanında
            govde = (soru + self.sag_resim(s) + '<ul class="yargi">' +
                     "".join(f'<li><b>{r}.</b>{self.c(y["metin"])}</li>' for r, y in zip(ROMA, s["yargilar"])) + "</ul>"
                     f'<p class="soru">{self.c(s.get("son", "yargılarından hangileri doğrudur?"))}</p>')
        else:
            govde = self.sag_resim(s) + soru
        dizi = f' {s["dizilis"]}' if s.get("dizilis") else ""            # uzun şıklar: "tek" (alt alta) ya da "iki" (iki sütun)
        return f'<div class="tl-kok">{govde}</div>{self.alan(s)}<div class="siklar{dizi}">{sik}</div>'

    # ---- kart
    def kart(self, s, no):
        bas = (f'<div class="tl-kb">{self.u.yt["sno"](str(s["no"]), ROZET_RENK[s["basamak"]])}<span class="et">{self.c(s["et"])}</span></div>')
        govde = getattr(self, s["tur"])(s)
        if s["tur"] != "test" and s.get("soru"):
            govde = f'<div class="tl-kok">{self.sag_resim(s)}<p class="soru">{self.c(s["soru"])}</p></div>{govde}'
        return f'<div class="kart tl-soru {s["tur"]}" data-soru="S{no}-{s["no"]}">{bas}{govde}</div>'

    def basamaklar(self, v, no, *adlar):
        o = []
        for b in v["basamaklar"]:
            if adlar and b["ad"] not in adlar:
                continue
            ad, alt = BASAMAK[b["ad"]]
            alt = b.get("alt") or alt or "sınav düzeyi"
            odul = f'<i>her soru +{b["akce"]} akçe</i>' if b.get("akce") else ""
            serit = f'<div class="tl-serit"><span><b>{ad}</b>{self.c(alt)}{odul}</span></div>'
            kart = "".join(self.kart(s, no) for s in b["sorular"])
            o.append(f'<div class="tl-basamak {b["ad"]} k{len(b["sorular"])}">{serit}<div class="tl-kartlar">{kart}</div></div>')
        return "".join(o)

    def bas(self, v):
        sabit = f'<span class="cip"><span>{self.c(v["sabit"])}</span></span>' if v.get("sabit") else ""
        odul = f'<span class="cip akce">+{v["akce"]} akçe</span>' if v.get("akce") else '<span class="cip">bonus</span>'
        return (f'<div class="tl-bas">{self.u.yt["rozet"](v["rozet"], "-")}<div><span class="ust">{self.c(v["ust"])}</span><h2>{self.c(v["baslik"])}</h2></div>'
                f'<div class="tl-cipler">{odul}{sabit}</div>'
                f'<div class="balon tl-pamuk">{self.c(v.get("pamuk") or PAMUK[v.get("cevap", "kose")])}</div>{self.u.yt["av"]("pamuk")}</div>')

    def rontgen(self, v):
        """Ters yazılı 'neden yanlış' kutusu: açık uçlu soruların sık yanlışı + testlerin her yanlış şıkkı."""
        o = []
        for s in sorular(v):
            if s.get("yanilgi"):
                y = s["yanilgi"]
                o.append(f'<p><b>{s["no"]}</b>“{self.c(y["cevap"])}” dediysen {self.c(bolunmez(y["neden"]))}</p>')
            if s["tur"] == "test":
                neden = {}
                for h, x in s["siklar"].items():
                    if x.get("neden"):
                        neden.setdefault(x["neden"], []).append(h)
                for n, h in neden.items():
                    o.append(f'<p><b>{s["no"]} {", ".join(h)}</b>{self.c(bolunmez(n))}</p>')
        if not o:                             # açık uçlu soruların yanılgısı da yazılmamışsa kutu konmaz
            return ""
        ikon = self.u.yt["kikon"]("rontgen")
        return (f'<div class="kart kirec-z tl-rontgen"><div class="tl-rb"><span class="et mer">{ikon}Çeldirici röntgeni</span>'
                f'<em>{nedenli_sorular(v)} yanlışın mı var? Kitabı ters çevir, nedenini oku.</em></div><div class="tl-ters">{"".join(o)}</div></div>')

    def skor(self, v):
        cok = any(d.get("sayfa") for d in v["donus"])            # dört sayfalık durak: her başlık kendi sayfasıyla yazılır
        yer = lambda d: f's.&nbsp;{self.u.yt["sayfa"](d.get("sayfa", v["anlatim"]))} ' if cok else ""  # noqa: E731
        don = " · ".join(f'<span class="n"><b>{", ".join(map(str, d["sorular"]))}</b> {yer(d)}{self.c(d["baslik"])}</span>' for d in v["donus"])
        bas = "Yanlışın varsa dön:" if cok else f'Yanlışın varsa s. {self.u.yt["sayfa"](v["anlatim"], "e")} dön:'
        return (f'<div class="tl-skor"><div class="tl-say">Doğru <i></i> / {v["sayi"]}</div>'
                f'<p>{bas}<br>{don}</p></div>')

    def ters_cevaplar(self, v):
        """Köşesi katlanmayan sayfada: cevaplar ters yazılı kutuda ("cevap": "ters")."""
        o = "".join(f'<p><b>{s["no"]}</b>{self.c(kose_cevabi(s))}</p>' for s in sorular(v))
        return f'<div class="kart kirec-z tl-rontgen tl-cevaplar"><div class="tl-rb"><span class="et">Cevaplar</span></div><div class="tl-ters">{o}</div></div>'


# ------------------------------------------------------------------ bağlama

def bagla(u, zengin=None):
    """Ünitenin kurucusuna talim yer tutucularını ekler (u: kur_ortak.Unite)."""
    if zengin is None:
        import kur_ortak
        zengin = kur_ortak.zengin
    veri = oku(u.uretec)
    y = _Yapi(u, zengin)

    def v(no):
        if str(no) not in veri:
            raise KeyError(f"talim.json'da s.{no} yok (var olanlar: {', '.join(veri)})")
        return veri[str(no)]

    def tam(no):
        u._sag_sayfa_denetle("talim sayfası")
        w = v(no)
        ust = f'<main class="ic talim esnek" style="bottom:66mm">{y.bas(w)}{y.basamaklar(w, no)}</main>'
        kutu = '<div class="kose-ic talim{}" style="left:11mm;{};top:233.4mm;bottom:15.6mm">{}</div>'
        if w.get("cevap") == "ters":
            return ust + kutu.format(" tl-iki", "right:11mm", f'<div class="tl-sol">{y.skor(w)}{y.rontgen(w)}</div>{y.ters_cevaplar(w)}')
        return ust + kutu.format("", "width:131.5mm", y.skor(w) + y.rontgen(w)) + kose_on(w)

    def arka(no):
        if v(no).get("cevap") == "ters":
            u._uyar(f"talim s.{no} cevapları sayfada ters yazılı; s.{u.simdiki}'deki köşe gereksiz")
        if u.simdiki is not None and u.sayfa_no(u.simdiki) != u.sayfa_no(no) + 1:
            u._uyar(f"talim s.{u.sayfa_no(no)} cevapları s.{u.sayfa_no(u.simdiki)}'de: köşenin arkası hemen sonraki sayfa (s.{u.sayfa_no(no) + 1}) olmalı")
        return kose_arka(v(no))

    u.yer_tutucu("talim", tam)
    u.yer_tutucu("talim-basamak", lambda no, *ad: f'<div class="talim tl-blok">{y.basamaklar(v(no), no, *ad)}</div>')
    u.yer_tutucu("talim-rontgen", lambda no: f'<div class="talim">{y.rontgen(v(no))}</div>')
    u.yer_tutucu("talim-kose-on", lambda no: kose_on(v(no)))
    u.yer_tutucu("talim-kose", arka)
    u.yer_tutucu("talim-stil", lambda: f"<style>{STIL}</style>")
    return veri


# ------------------------------------------------------------------ denetim

_SAYI = re.compile(r"^\s*([−-]?\d+(?:,\d+)?)(?:\s*·\s*10\^([−-]?\d+))?\s*$")


def sayi(metin):
    """'2,709·10^23' → 2.709e23 · '0,1' → .1 · '10 800' → 10800.0 · sayı değilse None."""
    m = _SAYI.match(_BINLIK.sub("", metin))
    if not m:
        return None
    return float(m.group(1).replace("−", "-").replace(",", ".")) * 10.0 ** int((m.group(2) or "0").replace("−", "-"))


def _yaz(x):
    """4.5 → 4,5 · 6.0 → 6 (sayfa yazımı)."""
    return f"{x:.4f}".rstrip("0").rstrip(".").replace(".", ",")


def _nedenler(v):
    for s in sorular(v):
        if s.get("yanilgi"):
            yield s["yanilgi"]["neden"]
        for x in s.get("siklar", {}).values():
            if x.get("neden"):
                yield x["neden"]


def _esitlikler(metin):
    """Metindeki "a · b + c = d" ve "a ÷ b ≈ c" biçimli işlemler (binlik boşluğu atılmış)."""
    return [m.group(0) for m in _ISLEM.finditer(_BINLIK.sub("", metin)) if re.search("[=≈]", m.group(0))]


def _deger(y):
    """"4 · (−394)" → −1576.0 · "1,2·10^24 ÷ 2" → 6e23. Yalnız sayı ve dört işlem."""
    y = re.sub(r"\s*(mol|g|L|mL|tane|kJ)\s*$", "", y).strip()
    y = re.sub(r"·10\^([−-]?)(\d+)", lambda m: f"e{'-' if m.group(1) else ''}{m.group(2)}", y)
    y = y.replace("−", "-").replace(",", ".").replace("·", "*").replace("÷", "/")
    if not re.fullmatch(r"[\de.+\-*/() ]+", y):
        raise ValueError(y)
    return float(eval(y, {"__builtins__": {}}))


def islem_sonucu(islem):
    """"3 · 852 = 2556 kJ" → 2556.0 (son eşitliğin sağındaki değer)."""
    return _deger(re.split("[=≈]", islem)[-1])


def _esit_mi(islem):
    """Eşitliğin yanları birbirini tutuyor mu? "=" tam eşitlik ister; "≈" sağdaki sayının yuvarlama payını kabul eder."""
    yan = re.split(r"([=≈])", islem)
    deger = [_deger(y) for y in yan[::2]]
    for sol, isaret, sag, yazi in zip(deger, yan[1::2], deger[1:], yan[2::2]):
        ondalik = re.search(r",(\d+)", yazi)
        pay = 1e-9 * max(1.0, abs(sol)) if isaret == "=" else max(.51 * 10.0 ** -(len(ondalik.group(1)) if ondalik else 0), .015 * abs(sol))
        if abs(sol - sag) > pay:
            return False
    return len(deger) > 1


def _kestirmeler(hesaplar, h):
    """Sıralama sorusunda verilerin yalnız birine bakan kısa yollar: "3 * atom('O2')" → ilk çarpan, son çarpan … tek başına.
    Bunlardan biri doğru sırayı verirse öğrenci işlemi yapmadan doğruya ulaşır ve soru bir şey ölçmez."""
    parca = [re.split(r" ([*/]) ", x) for x in hesaplar]
    n = len(parca[0])
    if n == 1 or any(len(p) != n for p in parca):      # biçimler farklıysa denetle() ayrıca hata yazar
        return
    for i in range(0, n, 2):
        yield f"{i // 2 + 1}. çarpana ({', '.join(p[i] for p in parca)})", [h(p[i]) if i == 0 or p[i - 1] == "*" else 1 / h(p[i]) for p in parca]


SIMGE = ("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag "
         "Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U "
         "Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og").split()
SOY_Z = (0, 2, 10, 18, 36, 54, 86, 118)


def Z(e):
    """Atom numarası: Z("Fe") → 26 (sayı verilirse kendisi)."""
    return e if isinstance(e, int) else SIMGE.index(e) + 1


def periyot(e):
    return next(p for p, son in enumerate(SOY_Z) if Z(e) <= son)


def grup(e):
    """1–18; kitaptaki tabloda olduğu gibi 57–71 ve 89–103 üçüncü gruptadır."""
    z, p = Z(e), periyot(e)
    bas, son = z - SOY_Z[p - 1], SOY_Z[p] - z                # soy gazdan uzaklığı (önceki, sonraki)
    return 18 - son if z == 2 or p > 1 and bas > 2 and son < 6 else bas if bas <= 2 or p < 6 else max(3, bas - 14)


def grupAB(e):
    g = grup(e)
    return f"{g}A" if g <= 2 else f"{g - 10}A" if g >= 13 else f"{8 if g in (9, 10) else g if g < 9 else g - 10}B"


def sinif(e):
    """metal · ametal · yarı metal · soy gaz · belirsiz (kitabın periyodik tablosundaki sınıflar, 9/04 tablo_veri.py)."""
    s = SIMGE[Z(e) - 1]
    for ad, kume in (("yarı metal", "B Si Ge As Sb Te"), ("ametal", "H C N O F P S Cl Se Br I"), ("soy gaz", "He Ne Ar Kr Xe Rn Og"), ("belirsiz", "Po At Nh Fl Mc Lv Ts")):
        if s in kume.split():
            return ad
    return "metal"


def hesap_alani():
    """"hesap" ifadelerinde kullanılabilen adlar (talim, mini sınav, 3B sayfası)."""
    from dogrula_ortak import NA, M, mk, atom_sayisi, formul, yakin
    return dict(NA=NA, M=M, mk=mk, atom=atom_sayisi, formul=formul, yakin=yakin, Z=Z, periyot=periyot, grup=grup, grupAB=grupAB, sinif=sinif,
                __builtins__={"abs": abs, "sum": sum, "round": round, "min": min, "max": max, "all": all, "any": any, "range": range})


def hesap_makinesi():
    alan = hesap_alani()

    def hesapla(ifade):
        try:
            return eval(ifade, dict(alan))
        except Exception as e:                # yazım yanlışı: ham Python iletisi yerine hangi ifade olduğu yazılır
            raise SystemExit(f"HATA  “{ifade}” hesaplanamadı ({type(e).__name__}: {e}); kullanılabilen adlar: soru-yazimi.md, \"Her bilgi bir şeye bağlanır\"") from None
    return hesapla


def bos_hesap(ifade):
    """Hiçbir işlem yapmayan ve hiçbir veriye bakmayan ifade: "1 == 1", "True", "6 not in (6,)", "18 < 19". Her zaman aynı sonucu
    verir, yani yazdığı bilgiyi denetlemez."""
    arac = {"yakin", "abs", "sum", "round", "min", "max", "all", "any", "range", "True", "False"}
    try:
        dugum = list(ast.walk(ast.parse(ifade.strip(), mode="eval")))
    except SyntaxError:
        return False                          # hesap_makinesi ifadeyi iletiyle geri çevirir
    arac |= {n.id for c in dugum if isinstance(c, ast.comprehension) for n in ast.walk(c.target) if isinstance(n, ast.Name)}      # döngünün kendi değişkeni veri değildir
    return not any(isinstance(x, ast.BinOp) or isinstance(x, ast.Name) and x.id not in arac for x in dugum)


def bilgi_denetle(ad, x, olur, h, kontrol, html=None):
    """Tek bir bilginin denetimi (talim, mini sınav, 3B sayfası ortak). x["hesap"] gerçekten bir şey hesaplar ve sonucu `olur`
    işlevinden geçer; sözlü bilgide x["dayanak"] = [sayfa kimliği, "söz"]: söz kitabın o sayfasında geçer, satır ELLE diye listelenir."""
    if x.get("hesap"):
        if bos_hesap(x["hesap"]):
            return kontrol(f"{ad}: “{x['hesap']}” hiçbir şey hesaplamıyor; veriden hesapla ya da \"dayanak\": [sayfa, \"söz\"] yaz", False)
        return kontrol(f"{ad} · {x['hesap']}", bool(olur(h(x["hesap"]))))
    if x.get("dayanak"):
        if callable(html):                    # soru bankası: sözü konu anlatımı kitabında arayan işlev
            return html(ad, x["dayanak"], kontrol)
        no, soz = x["dayanak"]
        s, var = SD.ad(html, no), html is None or len(soz) >= 8 and SD.geciyor(html, no, soz)
        print(f"ELLE  {ad} ← {s} “{soz}”")
        return html is None or kontrol(f"{ad}: dayanağı {s} sayfasında yazıyor “{soz}”" if var else
                                       f"{ad}: dayanak sözü {s} sayfasında YOK ya da 8 harften kısa: “{soz}”; sözü sayfadan aynen al", var)
    return kontrol(f"{ad}: ne hesabı var ne dayanağı", False)


def test_denetle(k, s, h, kontrol, yakin, html=None):
    """Beş şıklı sorunun denetimi (talim ve mini sınav ortak): tek doğru şık, her çeldiricinin nedeni ve hesabı, şık sırası.
    h: hesap ifadesini değerlendiren işlev. Doğru şıkkın harfini döndürür."""
    dogru = dogru_harf(s)
    kontrol(f"{k}: tek doğru şık {dogru}", len(dogru) == 1)
    kontrol(f"{k}: A–E beş şık, metinleri ayrı", list(s["siklar"]) == list("ABCDE") and len({sik_metni(s, a) for a in s["siklar"]}) == 5)
    kontrol(f"{k}: her yanlış şıkkın nedeni var", all(x.get("neden") for a, x in s["siklar"].items() if a not in dogru)
            and not any(s["siklar"][a].get("neden") for a in dogru))
    if s.get("yargilar"):
        dizi = [[ROMA.index(r) for r in x["kume"]] for x in s["siklar"].values()]
        kontrol(f"{k}: yargılı şıklar sırayla (önce tekler, sonra ikililer; I ve II, II ve III’ten önce)", dizi == sorted(dizi, key=lambda x: (len(x), x)))
        for r, x in zip(ROMA, s["yargilar"]):
            bilgi_denetle(f"{k}: {r}. yargı {'D' if x['dogru'] else 'Y'}", x, lambda d, x=x: bool(d) == x["dogru"], h, kontrol, html)
        for a, x in s["siklar"].items():
            if a in dogru or not dogru:
                continue
            fark = [r for r in ROMA if (r in x["kume"]) != (r in s["siklar"][dogru[0]]["kume"])]
            if x.get("sanki"):                # tek yanılgı: o yanılgıyla hesaplayan tam bu şıkka varıyor
                kontrol(f"{k} {a}: yanılgıyla hesaplayan {x['kume']} buluyor", [r for r, e in zip(ROMA, x["sanki"]) if h(e)] == x["kume"])
            else:
                kontrol(f"{k} {a}: neden, yanlış değerlendirilen yargıların hepsini anıyor {fark}",
                        all(re.search(rf"\b{r}\b", x["neden"]) for r in fark))
    elif s.get("sec"):                        # "en büyük" ya da "en küçük" sorusu: şıkların hesabı ölçülen niceliktir
        d = {a: h(x["hesap"]) for a, x in s["siklar"].items()}
        en = {"en büyük": max, "en küçük": min}[s["sec"]](d.values())
        kontrol(f"{k}: {s['sec']} {dogru} { {a: round(v, 4) for a, v in d.items()} }", [a for a, v in d.items() if yakin(v, en)] == dogru)
    else:
        deger = [sayi(x["metin"]) for x in s["siklar"].values()]
        if all(d is not None for d in deger):
            kontrol(f"{k}: şıklar küçükten büyüğe", deger == sorted(deger))
            for a, x in s["siklar"].items():
                if a in dogru:
                    bilgi_denetle(f"{k} {a}: {x['metin']}", x, lambda d, x=x: yakin(sayi(x["metin"]), d), h, kontrol, html)
                elif x.get("hesap"):          # yanlış şıkta tek sayı da olur: öğrenci verilen sayıyı olduğu gibi yazar
                    kontrol(f"{k} {a}: {x['metin']} = {x['hesap']}", yakin(sayi(x["metin"]), h(x["hesap"])))
        else:                                 # sözlü şıklar: hesap, ifadenin doğru olup olmadığını verir; doğru şıkta hesap ya da dayanak şart
            for a, x in s["siklar"].items():
                if a in dogru or x.get("hesap") or x.get("dayanak"):
                    bilgi_denetle(f"{k} {a}: {'D' if a in dogru else 'Y'}", x, lambda d, a=a: bool(d) == (a in dogru), h, kontrol, html)
    return dogru[0] if dogru else None


def denetle(dogrula_dosyasi, html=None):
    """Bütün talim sayfalarını denetler; dogrula_ortak.kontrol satırları yazar. html: unite.html metni (işaretler için)."""
    from dogrula_ortak import yakin, kontrol, isaretli_dogrular
    h = hesap_makinesi()
    veri = oku(os.path.dirname(os.path.abspath(dogrula_dosyasi)))
    anahtar, bas = {}, SD.basili(html)
    for no, v in veri.items():
        sag, sol = bas.get(int(no), int(no)), bas.get(int(v["anlatim"]), int(v["anlatim"]))          # basılan numaralar
        t = f"talim {SD.ad(html, no)}"
        yan = sag % 2 == 1 and sol == sag - 1
        kontrol(f"{t}: anlatımının karşısında, sağ sayfada (anlatım s.{sol})" + ("" if yan else f"; talim, anlatımın HEMEN ardındaki tek numaralı sayfa "
                f"olmalı: şablonda s{v['anlatim']}'nin arkasına yaz, araya sayfa ekleme sayfa_duzeni.py'de"), yan)
        kontrol(f"{t}: {v['sayi']} soru (6–8)", 6 <= v["sayi"] <= 8)
        SD.taslak_mi(t, v, kontrol)
        adlar = [b["ad"] for b in v["basamaklar"]]
        kontrol(f"{t}: basamaklar sırayla {adlar}", adlar == [a for a in SIRA if a in adlar] and len(adlar) >= 2)
        toplam = sum(b.get("akce", 0) * len(b["sorular"]) for b in v["basamaklar"])
        kontrol(f"{t}: akçe {toplam} == {v['akce']}" + ("" if toplam else " (bonus)"), toplam == v["akce"])
        adres = sorted(n for d in v["donus"] for n in d["sorular"])
        kontrol(f"{t}: her sorunun dönüş adresi var, en çok iki {adres}", set(adres) == set(range(1, v["sayi"] + 1)) and all(adres.count(n) <= 2 for n in adres))
        for s in sorular(v):
            k = f"S{no}-{s['no']}"
            if s["tur"] == "dy":
                for i in s["ifadeler"]:
                    bilgi_denetle(f"{k}: “{i['metin'][:48]}…” {'D' if i['dogru'] else 'Y'}", i, lambda d, i=i: bool(d) == i["dogru"], h, kontrol, html)
            elif s["tur"] == "tablo":
                for x in (x for r in s["satirlar"] for x in r if isinstance(x, dict)):
                    bilgi_denetle(f"{k}: {x['bos']}", x, lambda d, x=x: sayi(x["bos"]) is not None and yakin(sayi(x["bos"]), d), h, kontrol, html)
            elif s["tur"] == "kisa":
                bilgi_denetle(f"{k}: {s['cevap']} {s.get('birim', '')}".rstrip(), s, lambda d, s=s: sayi(s["cevap"]) is not None and yakin(sayi(s["cevap"]), d), h, kontrol, html)
            elif s["tur"] == "sirala":
                d = {x["ad"]: h(x["hesap"]) for x in s["ogeler"]}
                for x in s["ogeler"]:
                    kontrol(f"{k} {x['ad']}: {x['ara']} {s['ara_birim']} = {x['hesap']}", yakin(sayi(x["ara"]), h(x["hesap"])))
                kontrol(f"{k}: sıra {' > '.join(s['cevap'])} {d}", sorted(d, key=lambda a: -d[a]) == s["cevap"] and len(set(d.values())) == len(d))
                kontrol(f"{k}: hesaplar aynı biçimde (1 mol için de “1 * …” yazılır)", len({len(re.split(r" [*/] ", x["hesap"])) for x in s["ogeler"]}) == 1)
                for ad, deger in _kestirmeler([x["hesap"] for x in s["ogeler"]], h):
                    sira = sorted(range(len(deger)), key=lambda i: -deger[i])
                    kontrol(f"{k}: yalnız {ad} bakan doğru sırayı bulamıyor", [s["ogeler"][i]["ad"] for i in sira] != s["cevap"] or len(set(deger)) < len(deger))
            if s.get("yanilgi", {}).get("hesap"):
                y = s["yanilgi"]
                m = sayi(re.sub(r"\s*(mol|g|L|mL|tane|atom|kJ|kJ/mol)$", "", y["cevap"]))
                kontrol(f"{k}: yanılgı {y['cevap']} = {y['hesap']}, doğru cevaptan farklı", yakin(m, h(y["hesap"])) and not (s.get("hesap") and yakin(m, h(s["hesap"]))))
            if s.get("alan") == "yok":
                hesapli = [x for x in [s] + s.get("yargilar", []) + list(s.get("siklar", {}).values()) if x.get("hesap")]
                kontrol(f"{k}: çözüm alanı yalnız hesapsız soruda kaldırılmış", not hesapli)
            if s["tur"] == "test":
                anahtar[k] = test_denetle(k, s, h, kontrol, yakin, html)
        for metin in _nedenler(v):
            for e in _esitlikler(metin):
                kontrol(f"{t}: neden metnindeki işlem “{e}”", _esit_mi(e))
        for q, m, _, _, en, w in ([] if v.get("cevap") == "ters" else kose_yerlesim(v)):
            kontrol(f"{t}: {q['no']}. cevap köşeye sığıyor ({w:.1f} ≤ {en:.1f} mm)", w <= en)
        if html:
            for d in v["donus"]:
                b, syf = d.get("ara") or d["baslik"], int(d.get("sayfa") or v["anlatim"])
                var, yer = SD.geciyor(html, syf, b), bas.get(syf, syf)
                kontrol(f"{t}: dönüş adresi “{b}” " + (f"s.{yer} sayfasında var" if var else f"s.{yer} sayfasında YOK; \"baslik\" o sayfadaki bir başlığın aynısı olur "
                                                       "(başka söz için \"ara\" ekle)"), var)
                kontrol(f"{t}: dönüş sayfası s.{yer} bu talimden hemen önceki sayfalarda", sag - 5 <= yer < sag)
            arka = SD.komsu(html, no)
            if arka and v.get("cevap") != "ters":
                kontrol(f"{t}: cevap köşesi hemen arkadaki sayfada", "data-talim-kose" in arka)
    if html:
        isaret = isaretli_dogrular(html)
        for k, a in anahtar.items():
            kontrol(f"sayfada {k}: işaret {isaret.get(k)} == ['{a}']", isaret.get(k) == [a])
    return anahtar


# ------------------------------------------------------------------ stil (ortak stil.css'e dokunmadan; renkler tokenlardan)

# İki kitapta da gereken düzeltmeler (soru_bankasi.py de kullanır).
# vurgu: saydamlıktan renge geçen zemin, bazı PDF okuyucularda sözcüğün ortasında ince koyu çizgi bırakıyor; saydamsız, boyu kısaltılmış düz zemin bırakmaz
# ghs, isaret: fotokopide dolgular açılır (fotokopi.py); piktogramın içi koyu kalmazsa seçilmez
DUZELTME = """
.vurgu { background: linear-gradient(#FFD978, #FFD978) 0 86.7% / 100% 40% no-repeat; }
html.fotokopi .vurgu { background: linear-gradient(#E2E2E2, #E2E2E2) 0 86.7% / 100% 40% no-repeat; }
html.fotokopi svg.ghs [fill="#CCCCCC"], html.fotokopi .ghs-ic [fill="#CCCCCC"], html.fotokopi svg.isaret [fill="#CCCCCC"], html.fotokopi .isaret-ic [fill="#CCCCCC"] { fill: #1A1A1A; }
html.fotokopi :is(svg.isaret, .isaret-ic) :is([fill="#D9D9D9"], [fill="#DBDBDB"], [fill="#DDDDDD"]) { fill: #5A5A5A; }
html.fotokopi .ok-uc { fill: #333; }
.uc-gri { display: none; } html.fotokopi .uc-renkli { display: none; } html.fotokopi .uc-gri { display: inline; }
"""

STIL = DUZELTME + """
.sayfa > svg.kose-svg { overflow: visible; }
.talim { --tl: var(--gol-k); --tl-a: var(--gol-a); }
.talim.ic { gap: 2.1mm; }
.tl-bas { display: grid; grid-template-columns: 12mm auto 1fr auto 11mm; gap: 2.4mm; align-items: center; padding-bottom: 1mm; border-bottom: .4mm solid var(--gol-a); }
.tl-bas > svg.durak-rozet { width: 12mm; height: 12mm; }
.tl-bas .ust { display: block; font-size: 7.8pt; font-weight: 900; letter-spacing: .07em; text-transform: uppercase; color: var(--gol-k); }
.tl-bas h2 { font-family: var(--baslik); font-weight: 800; font-size: 18pt; line-height: 1.02; margin-top: .3mm; white-space: nowrap; }
.tl-bas h2 em { font-style: normal; color: var(--gol); }
.tl-cipler { display: flex; flex-direction: column; align-items: flex-start; gap: .9mm; } .tl-cipler .cip { white-space: nowrap; margin: 0; }
.tl-pamuk { background: var(--keh-a); border: var(--cz-i) dashed var(--keh-k); border-radius: 3mm; border-bottom-right-radius: .5mm; padding: 1mm 2.6mm; font-size: 9.8pt; line-height: 1.2; }
.tl-bas > svg.av { width: 11mm; height: 11mm; }
.tl-blok { display: flex; flex-direction: column; gap: 2.1mm; }
.tl-basamak { display: grid; grid-template-columns: 9.6mm 1fr; gap: 1.9mm; }
.talim.ic > .tl-basamak { flex: 1 0 auto; } .talim.ic > .tl-basamak.usta { flex-grow: 4; }
.tl-basamak.cirak { --tl: var(--gol-k); --tl-a: var(--gol-a); }
.tl-basamak.kalfa { --tl: var(--keh-k); --tl-a: var(--keh-a); }
.tl-basamak.usta { --tl: var(--kob-k); --tl-a: var(--kob-a); }
.tl-serit { border: var(--cz) solid var(--obs); border-radius: 3mm; background: var(--tl-a); display: grid; place-items: center; }
.tl-serit > span { writing-mode: vertical-rl; transform: rotate(180deg); white-space: nowrap; font-size: 8pt; font-weight: 900; color: var(--obs-2); line-height: 1; }
.tl-serit b { font-family: var(--baslik); font-weight: 800; font-size: 13.5pt; color: var(--tl); margin-bottom: 1.2mm; }
.tl-serit i { font-style: normal; font-weight: 800; color: var(--tl); margin-top: 1.8mm; }
.tl-kartlar { display: grid; gap: 2.3mm; }
.tl-basamak.k3 .tl-kartlar { grid-template-columns: repeat(3, 1fr); }
.tl-basamak.k2 .tl-kartlar { grid-template-columns: repeat(2, 1fr); }
.kart.tl-soru { padding: 1.5mm 2.4mm 2mm; display: flex; flex-direction: column; min-width: 0; }
.tl-kb { display: flex; align-items: center; gap: 1.5mm; margin-left: -.8mm; }
.tl-kb svg.sno { width: 8.2mm; height: 8.2mm; flex: none; }
.tl-kb .et { color: var(--tl); font-size: 7.6pt; }
.tl-soru .soru { font-weight: 700; font-size: 9.8pt; line-height: 1.27; }
.tl-soru .soru b { font-weight: 900; }
.tl-soru .n, .tl-skor .n { white-space: nowrap; }
.tl-kok { display: flow-root; margin-top: .7mm; }
.tl-resim { display: grid; place-items: center; }
.tl-resim.sag { display: block; float: right; margin: 0 0 .6mm 1.8mm; }
.tl-resim > svg { display: block; height: auto; }
.tl-alan { flex: 1 1 auto; min-height: 9mm; margin-top: 1.2mm; }
.tl-alan::after { content: "çözüm"; }
.tl-alan.tek { min-height: 7mm; }
.tl-soru:not(:has(> .tl-alan)) > .tl-cevap, .tl-soru:not(:has(> .tl-alan)) > .tl-kok + .siklar { margin-top: auto; }
.tl-cevap { display: flex; align-items: center; gap: 1.4mm; margin-top: 1.5mm; border: var(--cz) solid var(--obs); border-radius: 2.2mm; background: #fff; height: 7.2mm; padding: 0 2mm; font-size: 10pt; font-weight: 900; white-space: nowrap; }
.tl-cevap > span:first-child { font-size: 7.2pt; letter-spacing: .08em; text-transform: uppercase; color: var(--gum-k); }
.tl-cevap .bosluk { flex: 1; height: 5.2mm; border-bottom: .3mm dotted var(--obs-2); font-style: normal; }
.tl-cevap em { font-style: normal; font-family: var(--baslik); font-size: 12pt; line-height: 1; }
.tl-sira .bosluk { text-align: center; }
.tl-ifade { list-style: none; margin-top: 1mm; flex: 1; display: flex; flex-direction: column; justify-content: space-evenly; }
.tl-ifade li { display: grid; grid-template-columns: 3mm 1fr auto; gap: 1.2mm; align-items: center; font-size: 9.6pt; line-height: 1.22; padding: .9mm 0; }
.tl-ifade li + li { border-top: .3mm dashed var(--cizgi); }
.tl-ifade li > b { color: var(--tl); font-weight: 900; }
.tl-dy { display: flex; gap: 1mm; }
.tl-dy i { width: 5.4mm; height: 5.4mm; border: .35mm solid var(--obs); border-radius: 50%; display: grid; place-items: center; font-style: normal; font-weight: 900; font-size: 8.4pt; line-height: 1; background: #fff; }
.tl-tablo { width: 100%; border-collapse: separate; border-spacing: 0; margin-top: 1.4mm; flex: 1; border: .35mm solid var(--obs); border-radius: 2.2mm; overflow: hidden; }
.tl-tablo th { background: var(--tl-a); font-size: 8.4pt; line-height: 1.12; font-weight: 900; padding: 1mm 1mm; color: var(--obs); }
.tl-tablo td { font-size: 10.4pt; font-weight: 800; text-align: center; padding: 1mm; border-top: .3mm solid var(--cizgi); width: 50%; white-space: nowrap; background: #fff; }
.tl-tablo td + td, .tl-tablo th + th { border-left: .3mm solid var(--cizgi); }
.tl-tablo td.bos { background: var(--kirec); position: relative; }
.tl-tablo td.bos::before { content: ""; position: absolute; left: 4mm; right: 4mm; bottom: 1.6mm; border-bottom: .3mm dotted var(--obs-2); }
.tl-ogeler { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1.2mm; margin: 1mm 0 1.2mm; flex: 1; }
.tl-ogeler > div { border: .3mm solid var(--obs-2); border-radius: 2.2mm; background: var(--tl-a); text-align: center; padding: .6mm .4mm .7mm; font-size: 9.2pt; line-height: 1.14; font-weight: 700; display: flex; flex-direction: column; align-items: center; }
.tl-ogeler b { align-self: flex-start; margin-left: 1mm; font-family: var(--baslik); font-size: 11pt; line-height: 1; height: 3.6mm; color: var(--tl); }
.tl-ogeler .tl-resim { flex: 1 1 10.4mm; min-height: 10.4mm; width: 100%; }
.tl-ogeler small { font-size: 8.4pt; font-weight: 800; line-height: 1.1; margin-top: auto; padding-top: .5mm; display: flex; flex-direction: column; align-items: center; width: 100%; }
.tl-ogeler small .bosluk { width: 11mm; height: 5.4mm; border: .3mm solid var(--obs-2); border-radius: 1.2mm; background: #fff; margin-bottom: .5mm; font-style: normal; }
.tl-soru ul.yargi { margin: .7mm 0; font-size: 9.6pt; line-height: 1.26; }
.tl-soru ul.yargi li { padding-left: 5.4mm; } .tl-soru ul.yargi li + li { margin-top: .3mm; }
.tl-soru ul.yargi li b { color: var(--tl); font-weight: 900; }
.tl-soru .siklar { gap: 1.1mm 1.2mm; margin-top: 1.4mm; }
.tl-soru .sik { padding: .5mm 1.4mm .5mm .7mm; font-size: 9.6pt; } .tl-soru .sik b { vertical-align: .2mm; }
.tl-skor { display: grid; grid-template-columns: auto 1fr; gap: .9mm 2.4mm; align-items: center; }
.tl-say { border: var(--cz) solid var(--obs); border-radius: 2.6mm; background: var(--keh-a); padding: 1.1mm 2.2mm; font-family: var(--baslik); font-weight: 800; font-size: 11.5pt; white-space: nowrap; display: flex; align-items: center; gap: 1.2mm; height: 9mm; }
.tl-say i { display: inline-block; width: 8mm; height: 6mm; background: #fff; border: .35mm solid var(--obs); border-radius: 1.4mm; }
.kose-ic .tl-skor p { font-size: 9pt; line-height: 1.24; font-weight: 700; color: var(--obs-2); }
.tl-skor p b { color: var(--mer-k); font-weight: 900; }
.kose-ic > .kart.tl-rontgen, .tl-sol > .kart.tl-rontgen { flex: 1 1 auto; min-height: 0; padding: 1.4mm 2.4mm 1.5mm; display: flex; flex-direction: column; border-style: dashed; box-shadow: none; }
.tl-rb { display: flex; align-items: center; justify-content: space-between; gap: 2mm; border-bottom: .3mm dashed var(--cizgi); padding-bottom: .8mm; }
.tl-rb .et { font-size: 7.6pt; } .tl-rb .et svg { width: 4mm; height: 4mm; }
.tl-rb em { font-style: normal; font-size: 8.2pt; font-weight: 800; color: var(--mer-k); }
.tl-ters { transform: rotate(180deg); columns: 2; column-gap: 3.4mm; flex: 1; column-fill: balance; margin-top: .8mm; }
.kose-ic .tl-ters p { font-size: 8.4pt; line-height: 1.19; font-weight: 700; break-inside: avoid; padding-bottom: .5mm; }
.tl-ters p b { color: var(--mer-k); font-weight: 900; margin-right: 1.2mm; } .tl-ters .n { white-space: nowrap; }
.kose-ic.tl-iki { display: grid; grid-template: minmax(0, 1fr) / 1fr 45mm; gap: 2.4mm; }
.tl-sol { display: flex; flex-direction: column; gap: 2.2mm; min-width: 0; min-height: 0; }
.kose-ic .tl-cevaplar .tl-ters { columns: 1; } .kose-ic .tl-cevaplar .tl-ters p { font-size: 9.2pt; font-weight: 800; padding-bottom: .4mm; }
html.ogretmen .tl-dy i[data-dogru] { border-color: var(--ogr); background: var(--ogr); color: #fff; }
html.ogretmen .tl-tablo td.bos .ogr { position: static; }
html.ogretmen .tl-sira .bosluk > .ogr, html.ogretmen .tl-ogeler .bosluk > .ogr { left: 0; right: 0; text-align: center; }
html.fotokopi .tl-serit, html.fotokopi .tl-ogeler > div, html.fotokopi .tl-tablo th, html.fotokopi .tl-say { background: #F1F1F1; }
html.fotokopi .tl-serit b, html.fotokopi .tl-serit i, html.fotokopi .tl-kb .et, html.fotokopi .tl-ifade li > b, html.fotokopi .tl-ogeler b, html.fotokopi .tl-soru ul.yargi li b, html.fotokopi .tl-ters p b, html.fotokopi .tl-rb em { color: #000; }
html.fotokopi .tl-tablo td.bos, html.fotokopi .tl-rontgen { background: #fff; }
"""


# ------------------------------------------------------------------ katlama denemesi: tek yaprak, ön yüz talim, arka yüz cevap köşesi

def katlama_denemesi(unite, no):
    """<ünite>/katlama-NN.html: 1. sayfa talim (şablondaki hâli), 2. sayfa yalnız cevap köşesi. Arkalı önlü, uzun kenardan basılır."""
    import importlib.util
    yol = os.path.join(os.path.abspath(unite), "uretec", "kur.py")
    spec = importlib.util.spec_from_file_location("unite_kur", yol)
    kur = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(kur)
    u = kur.u
    with open(os.path.join(u.uretec, "sablon.html"), encoding="utf-8") as fp:
        sablon = fp.read()
    bas = sablon[:sablon.index("<section")]
    on = re.search(rf'<section class="sayfa s{no}\b.*?</section>', sablon, re.S).group(0)
    arka = (f'<section class="sayfa s{no + 1}"><div style="position:absolute;left:76mm;right:20mm;top:240mm;font-size:11pt;line-height:1.5">'
            f'<b>Katlama denemesi, arka yüz.</b><br>Yaprağı arkalı önlü, uzun kenardan çevirerek bas. Kitapta bu yüzde sonraki durak vardır; '
            f'yalnız sol alt köşe cevaplara ayrılır.</div>{{{{talim-kose|{no}}}}}</section>')
    u.simdiki = None
    ust = u._cozumle(bas)
    u.simdiki = no
    on = u._cozumle(on)
    u.simdiki = no + 1
    html = ust + on + u._cozumle(arka) + "\n</body>\n</html>\n"
    hedef = os.path.join(os.path.abspath(unite), f"katlama-{no:02d}.html")
    with open(hedef, "w", encoding="utf-8") as fp:
        fp.write(html)
    return hedef


if __name__ == "__main__":
    import sys
    if len(sys.argv) != 3:
        raise SystemExit("kullanım: python3 yerel-ortak/talim.py <ünite klasörü> <talim sayfası>")
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    print(katlama_denemesi(sys.argv[1], int(sys.argv[2])))
