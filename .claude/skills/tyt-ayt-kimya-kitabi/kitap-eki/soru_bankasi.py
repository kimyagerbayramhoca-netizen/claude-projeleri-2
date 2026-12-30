"""Soru bankası: durak testleri, bağlam testi, sarmal test, denemeler, cevap anahtarı ve çözümler (ORTAK EK; TYT ve AYT).

Test sayfası sınav gibi sadedir: beyaz zemin, siyah yazı, kitabın tek vurgu rengi (TYT kehribar, AYT kobalt). Oyun ögeleri yalnız
ünitenin açılışındadır. Sayfaları, süreleri, soru sayılarını ve konu anlatımının sayfa numaralarını plan verir (uretec/unite.json);
yazar yalnız soruları yazar. Soruların yüksekliği gerçek tarayıcıda ölçülür, sorular sütunlara sırayla dağıtılır, artan yer
çalışma alanı olarak soruların altına bölünür (işlemli soruya iki kat).

Kurulum: skill'deki sb_kur.py klasörü açar (kur.py, dogrula.py, unite.json, ÖRNEK sorular). Üç tür klasör vardır:
  tyt-soru/09-mol-kavrami    ünite: açılış 2 sayfa, durak testleri, bağlam testi, sarmal test
  tyt-soru/90-denemeler      denemeler
  tyt-soru/99-cozumler       kitabın sonu: cevap anahtarı ve çözümler; yazılmış ünitelerden ve denemelerden kendiliğinden toplanır

Dosyalar (uretec/): unite.json plandan gelir, elle değiştirilmez.
  testler/9-4.json   {"sorular": [soru, …]}                                          durak testi (kod 9.4; 6.5A için 6-5a.json)
  sarmal.json        {"sorular": [soru, …]}            her soruda "kaynak": "8.2"     eski ünitelerle karışık
  baglam.json        {"baglamlar": [{"baslik", "metin", "tablo" | "grafik" | "resim", "sabit", "sorular": [4 soru]}, …]}
  denemeler/3.json   {"sorular": [soru, …]}            her soruda "kaynak"; araya bağlam da girer: {"metin", "tablo" …, "sorular": [2–3 soru]}
  harita.json        ünitenin akıl haritası (akil_haritasi.py biçimi); konu anlatımındakiyle aynı dosyadır

Soru: {
  "basamak": "cirak" | "kalfa" | "usta",
  "konu": "10.1.2",               öğrenme çıktısının kodu (plan.py durak kartında yazar)
  "sablon": 9,                    ÖSYM şablonunun numarası, 1–17 (osym-sablonlari.md); dağılımı sablon_say.py sayar
  "islem": true,                  sayısal işlem gerekiyorsa
  "metin": "…",                   kısa bağlam (Usta sorusunda metin, tablo ya da grafik zorunlu)
  "tablo": {"bas": ["Element", "Kütle (g)"], "satir": [["Fe", "56"], …]},   "grafik": {…cizge.py…},   "resim": "<svg…> ya da {{yer-tutucu}}",
  "soru": "Bilgi cümlesi. Buna göre … kaçtır?",        son soru cümlesi kendiliğinden kalın basılır
  "yargilar": [{"metin", "dogru": true, "hesap" | "dayanak": "konu anlatımından söz"}],  "son": "yargılarından hangileri doğrudur?"
                                  cevabı kendi metninde yazan soruda "dayanak": ["metin", "söz"]
  "sabit": "H = 1, O = 16 g/mol",                      sorunun sonunda ayraç içinde yazar
  "siklar": {"A": {"metin" | "kume": ["I", "III"], "dogru": true, "hesap", "neden", "sanki"}, …},
  "sutunlar": ["Atom", "Molekül"],                     şıklar tablo gibiyse: her şıkkın metni "2 | 1" biçiminde yazılır
  "cozum": "…",                   çözüm sayfasında yazan metin
  "celdirici": "B",               en çok seçilecek yanlış şık: nedeni çözüme eklenir
  "ek": "kuantum sayıları",       programdan çıkmış bilgi soruluyorsa (testte en çok bir soru; yanında "ek" yazar)
  "kaynak": "8.2",                sarmal ve denemede: sorunun durağı
  "ka": 11,                       sarmal ve denemede: aranan bilgi durağın ilk sayfasında değilse konu anlatımı sayfası (dönüş şeridinde yazar)
  "dayanir": "bağlamdan aynen söz"  bağlam sorusunda: cevabın bağlamda dayandığı yer
}
hesap, neden, sanki, sec ve yargı kuralları talim.py'deki "test" türüyle aynıdır. Metinlerde kısa yazım geçer: {H2O}, 10^23, N_A.
Denklem: <span class="denk sat">{CH4}(g) + 2{O2}(g) → {CO2}(g) + 2{H2O}(g)</span> ayrı satıra, <span class="denk">…</span> satır içine basılır ("→" yalnız bu yazı tipinde vardır).
Üçlü bağ "≡" ile yazılır (N≡N); kurucu onu çizer. Satır satır verilen çözüm (hata avı): <div class="cz-sat"><div><i>1.</i><span>…</span></div>…</div>.
Görsel (tablo, grafik, resim) metnin altına, metni olmayan ya da yargılı soruda "soru"nun altına basılır. "Tabloda", "grafikte" yaz, "yukarıdaki" deme.
Dayanak burada düz sözdür; betik onu <kitap>/<tyt|ayt>-yerel/<ünite>/unite.html içinde arar. Ünite daha yazılmadıysa kaç sözün aranamadığını bildirir.

uretec/kur.py:      u = KO.Unite(__file__, {}); SB.bagla(u); u.calistir()
uretec/dogrula.py:  SB.denetle(__file__, sayfa_oku(__file__)); D.sonuc()
Yerleşim denetimi:  node yerel-ortak/sb_olc.js unite.html [ogretmen]
Cevapsız metin:     python3 yerel-ortak/soru_bankasi.py <ünite klasörü> [9.4 B9 …]     soruları anahtarı görmeden çözecek kişiye ya da ajana verilir
"""
import glob
import hashlib
import itertools
import json
import math
import os
import re
import subprocess
import sys
import tempfile

import sayfa_duzeni as SD
import talim as TL

ORTAK = os.path.dirname(os.path.abspath(__file__))
HARF = "ABCDE"
SEVIYE = {"cirak": (1, "Çırak"), "kalfa": (2, "Kalfa"), "usta": (3, "Usta")}
RENK = {"TYT": "tyt", "AYT": "ayt"}

# ---- sayfa ölçüleri (mm). İç kenar (cilt) 15, dış kenar 12; sütun 88,5; ara 6
IC, DIS, ARA = 15.0, 12.0, 6.0
EN = 210 - IC - DIS
SUTUN = (EN - ARA) / 2
UST_SOL, UST_SAG = 33.5, 20.0            # sütunların başladığı yer: başlıklı sayfa, devam sayfası
SERIT, DIP = 270.0, 266.5                # alt şeridin üstü, sütunların bittiği yer
PAY = 4.0                                # iki soru arasında en az boşluk
COZUM_EN = (EN - 2 * 5.0) / 3            # çözüm sayfası: üç sütun, 5 mm ara
COZUM_UST, COZUM_DIP = 21.0, 281.0
AN_BAS, AN_SATIR, AN_ARA = 9.0, 9.2, 5.0  # cevap anahtarı: ünite başlığı, test satırı, üniteler arası (stildeki .an yükseklikleriyle aynı)


# ================================================================== veri
def _json(yol):
    with open(yol, encoding="utf-8") as fp:
        return json.load(fp)


def dosya_adi(kod):
    """Test 6.5A → 6-5a.json"""
    return kod.replace(".", "-").lower() + ".json"


def oku(uretec):
    """unite.json ve yanındaki soru dosyaları. Her testin "sorular" listesi numaralanır; dosyası yoksa liste boş, "yok": True."""
    v = _json(os.path.join(uretec, "unite.json"))
    v["uretec"] = uretec
    for t in v.get("testler", []):
        yol = os.path.join(uretec, *t["dosya"].split("/"))
        w = _json(yol) if os.path.exists(yol) else {"yok": True}
        t.update({k: w[k] for k in ("taslak", "yok") if k in w})
        liste, t["baglamlar"] = [], []
        for x in w.get("sorular", []) + w.get("baglamlar", []):
            if "sorular" in x:                                  # bağlam ve ona bağlı sorular
                x.update(ilk=len(liste) + 1, son=len(liste) + len(x["sorular"]))
                if t["tur"] == "deneme":                        # denemede metin, ilk sorusunun üstünde durur (ÖSYM kitapçığındaki gibi)
                    x["sorular"][0]["baglam"] = x
                t["baglamlar"].append(x)
                liste += x["sorular"]
            else:
                liste.append(x)
        for i, s in enumerate(liste, 1):
            s.update(no=i, tur="test", kimlik=f'{t["kod"]}-{i}')
            s.setdefault("basamak", "usta")
        t["sorular"] = liste
    return v


def cevaplar(t):
    """Testin anahtarı: "ACDB…"; işaretsiz ya da çift işaretli soru "?" olur."""
    d = [TL.dogru_harf(s) for s in t["sorular"]]
    return "".join(x[0] if len(x) == 1 else "?" for x in d)


def yazilmis(t):
    return bool(t["sorular"]) and not t.get("taslak") and not t.get("yok")


def topla(uretec):
    """Kitap sonu için: komşu klasörlerdeki bütün testler, kitaptaki sırayla."""
    kok, o = os.path.dirname(os.path.dirname(uretec)), []
    for ad in sorted(os.listdir(kok)):
        yol = os.path.join(kok, ad, "uretec", "unite.json")
        if os.path.exists(yol) and _json(yol)["tur"] in ("unite", "deneme"):
            o.append(oku(os.path.dirname(yol)))
            for t in o[-1]["testler"]:
                t["unite"] = f'{o[-1]["no"]}. {o[-1]["ad"]}' if o[-1]["tur"] == "unite" and o[-1]["no"] else o[-1]["ad"]
    return sorted(o, key=lambda v: (v["tur"] == "deneme", v.get("no", 0)))


# ================================================================== parçalar
def _kok(metin):
    """Son soru cümlesini kalın yazar: "Bilgi. Buna göre kaçtır?" → "Bilgi. <b class="kok">Buna göre kaçtır?</b>" """
    p = re.split(r"(?<=[.!?:])\s+", metin.strip())
    n = max((i for i, x in enumerate(p) if "?" in x), default=None)
    if n is None:
        return metin
    p[n] = f'<b class="kok">{p[n]}</b>'
    return " ".join(p)


_GIRIS = re.compile(r"(?:^|(?<=[.!?:])\s+|(?<=</span>)\s*)([^.!?:<>]{3,70}[,:])\s*$")


def _giris(metin):
    """Öncüllü soruda görsel, yargıları açan son sözün üstüne basılır: "Bilgi. Buna göre," → ("Bilgi.", "Buna göre,").
    Görsel ikisinin arasına girmezse "Buna göre, [resim] I. …" diye cümle bölünür."""
    m = _GIRIS.search(metin.strip())
    return (metin.strip()[:m.start()].strip(), m.group(1)) if m else (metin, "")


def _nokta(n):
    """Seviye noktaları: 1 Çırak, 2 Kalfa, 3 Usta."""
    return '<span class="sb-nokta">' + "".join('<i class="d"></i>' if i < n else "<i></i>" for i in range(3)) + "</span>"


_BIRIM = re.compile(r"(\d) (?=(?:mg|kg|km|mm|nm|pm|mmHg|dk|sa|m|kJ|J|M|V|A|F|C|ppm|molekül|moldür|elektron|saat|gün|hafta|yıl|L|mL|g|mol)\b)")


_DEGER = re.compile(r"(\((?:g|s|k|suda)\)|\}|\b[A-Z][A-Za-z]{0,3}) (?=[−+]\d)")          # {CO2}(g) −394 · ZnO −351: ad ile değeri
_KUTLE = re.compile(r"(\}|\b[A-Z][a-z]?): (?=\d)")                                         # (S: 32) · ({NaHCO3}: 84 g/mol)
_DELTA = re.compile(r"(ΔH(?:<sub>[^<]{1,8}</sub>)?°?) = (?=[−+]?\d)")                     # "ΔH° =" satır sonunda kalmasın


def yapistir(metin):
    """Birim sayısından, değer adından, işlemin ilk sayısı "ΔH° ="den ayrılmasın."""
    return _DELTA.sub("\\1\u00a0=\u00a0", _KUTLE.sub("\\1:\u00a0", _DEGER.sub("\\1\u00a0", _BIRIM.sub("\\1\u00a0", metin))))


def islem_yaz(metin):
    """Dar sütunda işlemler yalnız "=", "+" ve "−" işaretinden önce bölünsün; çarpma ve bölme hiç bölünmesin."""
    def yaz(m):
        return re.sub(r" ([+−=]) ", " \\1\u00a0", re.sub(r" ([·÷]) ", "\u00a0\\1\u00a0", m.group(0)))
    return re.sub(r"\((I{1,3}) (doğru|yanlış)\)", "(\\1\u00a0\\2)", TL._ISLEM.sub(yaz, metin))


# üçlü bağ işareti (≡) kitabın yazı tiplerinde yok: üç çizgi olarak çizilir. Bağ yazımı (N≡N, C–H) satır sonunda bölünmez
_UCBAG = '<svg class="ucbag" viewBox="0 0 12 10"><path d="M1 1.6H11M1 5H11M1 8.4H11" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'


_EL = "(?:Si|Cl|Br|At|H|C|N|O|F|S|P|I)"


def _ucbag(html):
    html = re.sub(rf"\b({_EL}–{_EL})\b", r'<span class="nw">\1</span>', html)
    return re.sub(r"([A-Z][a-z]?)≡([A-Z][a-z]?)", lambda m: f'<span class="nw">{m.group(1)}{_UCBAG}{m.group(2)}</span>', html).replace("≡", _UCBAG)


class _Yapi(TL._Yapi):
    """Soru, bağlam ve çözüm parçalarını kurar."""

    def __init__(self, u, z, v):
        super().__init__(u, z)
        self.v, c = v, self.c
        self.c = lambda metin: _ucbag(c(yapistir(metin)))

    # ---- soru
    def tablo_kutusu(self, t):
        bas = "".join(f"<th>{self.c(x)}</th>" for x in t["bas"])
        sat = "".join("<tr>" + "".join(f"<td>{self.c(h)}</td>" for h in r) + "</tr>" for r in t["satir"])
        dip = f'<p class="sb-dip">{self.c(t["not"])}</p>' if t.get("not") else ""
        return f'<table class="sb-tablo"><thead><tr>{bas}</tr></thead><tbody>{sat}</tbody></table>{dip}'

    def gorsel(self, s):
        o = self.tablo_kutusu(s["tablo"]) if s.get("tablo") else ""
        if s.get("grafik"):
            import cizge
            o += f'<div class="sb-gorsel">{cizge.cizge(s["grafik"])}</div>'
        if s.get("resim"):
            o += f'<div class="sb-gorsel">{self.u._cozumle(s["resim"])}</div>'
        return o

    def siklar(self, s, dizi):
        dogru = TL.dogru_harf(s)
        isaret = lambda h: " data-dogru" if h in dogru else ""
        if s.get("sutunlar"):
            bas = "".join(f"<span>{self.c(x)}</span>" for x in s["sutunlar"])
            sat = "".join(f'<div class="sik"{isaret(h)}><b>{h}</b>' + "".join(f"<span>{self.c(x.strip())}</span>" for x in s["siklar"][h]["metin"].split("|")) + "</div>" for h in s["siklar"])
            return f'<div class="siklar tab" style="--n:{len(s["sutunlar"])}"><div class="sik-bas"><i></i>{bas}</div>{sat}</div>'
        ic = "".join(f'<div class="sik"{isaret(h)}><b>{h}</b><span>{self.c(TL.sik_metni(s, h))}</span></div>' for h in s["siklar"])
        return f'<div class="siklar {dizi}" data-dizi>{ic}</div>'

    def soru(self, s, dizi="s5", sade=False):
        """sade: denemede yalnız numara; seviye noktaları ve tekrar kutuları sınavda olmadığı için konmaz."""
        ek = '<em class="sb-ek">ek</em>' if s.get("ek") else ""
        yan = "" if sade else _nokta(SEVIYE[s["basamak"]][0]) + ek + '<span class="sb-tekrar"><i></i>1g<i></i>1h<i></i>1a</span>'
        o = [self.sutun_baglami(s["baglam"])] if s.get("baglam") else []
        o.append(f'<div class="sb-kunye"><b class="sb-no">{s["no"]}</b>{yan}</div>')
        if s.get("metin"):
            o.append('<div class="sb-metin">' + "".join(f"<p>{self.c(p)}</p>" for p in s["metin"].split("\n")) + "</div>")
        g, p = self.gorsel(s), lambda metin: f"<p>{self.c(metin)}</p>" if metin else ""
        sabit = f' <span class="sb-sabit">({s["sabit"]})</span>' if s.get("sabit") else ""     # satıra sığmazsa bütün olarak alta iner
        soru, son = s.get("soru", ""), s.get("son") or ("yargılarından hangileri doğrudur?" if s.get("yargilar") else None)
        if son:                               # bilgi, görsel, "Buna göre,", yargılar, en sonda soru cümlesi
            soru, giris = _giris(soru) if g else (soru, "")
            yargi = "".join(f"<li><b>{r}.</b>{self.c(y['metin'])}</li>" for r, y in zip(TL.ROMA, s.get("yargilar", [])))
            o.append(p(soru) + g + p(giris) + (f'<ol class="sb-yargi">{yargi}</ol>' if yargi else "") + p(f'<b class="kok">{son}</b>{sabit}'))
        elif s.get("metin"):                  # kısa bağlam görseliyle biter, soru ondan sonra gelir
            o.append(g + p(_kok(soru) + sabit))
        else:
            o.append(p(_kok(soru) + sabit) + g)
        o.append(self.siklar(s, dizi))
        return f'<div class="sb-soru{" islem" if s.get("islem") else ""}" data-soru="{s["kimlik"]}">{"".join(o)}</div>'

    # ---- bağlam kutusu
    def sabit(self, b):
        """Bağlamın bütün sorularında kullanılan sabitler: kutunun altında tek satır."""
        return f'<p class="bb-sabit">({self.c(b["sabit"])})</p>' if b.get("sabit") else ""

    def sutun_baglami(self, b):
        """Denemede bağlam: sütun genişliğinde kutu, ilk sorusuyla birlikte taşınır."""
        a, z = b["ilk"], b["son"]
        ad = f"{a} ve {z}. sorular" if z == a + 1 else f"{a}–{z}. sorular"
        metin = "".join(f"<p>{self.c(p)}</p>" for p in b["metin"].split("\n"))
        return f'<div class="sb-baglam dar"><div class="bb-bas"><b>{ad}</b><span>aşağıdaki metne bağlıdır</span></div><div class="bb-ic">{metin}{self.gorsel(b)}</div>{self.sabit(b)}</div>'

    def baglam(self, b, i, cok):
        g = self.gorsel(b)
        metin = "".join(f"<p>{self.c(p)}</p>" for p in b["metin"].split("\n"))
        yan = " yan" if g and b.get("yer", "yan") == "yan" else ""
        return (f'<div class="sb-baglam"><div class="bb-bas"><b>{f"{i}. bağlam" if cok else "Bağlam"}</b><h3>{self.c(b["baslik"])}</h3>'
                f'<span>{b["ilk"]}–{b["son"]}. sorular bu metne bağlıdır</span></div><div class="bb-ic{yan}"><div>{metin}</div>{f"<div>{g}</div>" if g else ""}</div>{self.sabit(b)}</div>')

    # ---- çözüm
    def cozum(self, s):
        """Yargılı soruda çözüm zaten her yargıyı söyler; çeldirici satırı yalnız öteki sorularda basılır."""
        h, cel = (TL.dogru_harf(s) + ["?"])[0], s.get("celdirici")
        neden = s["siklar"].get(cel, {}).get("neden") if cel and not s.get("yargilar") else None
        o = f'<p><b class="cz-no">{s["no"]}</b><b class="cz-harf">{h}</b>{self.c(islem_yaz(s.get("cozum", "")))}</p>'
        if neden:
            o += f'<p class="cz-cel"><b>{cel}</b>{self.c(islem_yaz(neden))}</p>'
        return f'<div class="cz" data-cozum="{s["kimlik"]}">{o}</div>'


# ================================================================== ölçme ve dağıtma
def _olc(u, bloklar, stil):
    """bloklar: [(kimlik, tür, html)], tür: soru · baglam · cozum. {kimlik: (yükseklik mm, şık dizilişi)}. Ölçü içeriğe göre saklanır."""
    if not bloklar:
        return {}
    en = {"soru": SUTUN, "baglam": EN, "cozum": COZUM_EN}
    renk = RENK[u.sb["sinav"]]
    ic = "".join(f'<div class="olc" data-olc="{k}" style="width:{en[t]:.3f}mm">{h}</div>' for k, t, h in bloklar)
    kok = "file://" + os.path.abspath(u.klasor).replace(os.sep, "/") + "/"
    sayfa = (f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><base href="{kok}"><link rel="stylesheet" href="file://{ORTAK}/stil.css"><style>{stil}</style></head>'
             f'<body>{u.yt["defs"]()}<section class="sayfa sb {renk}" style="height:auto;overflow:visible">{ic}</section></body></html>')
    ozet = hashlib.sha1(sayfa.encode())
    for ad in ("stil.css", "sb_olc.js"):                       # stil ya da ölçme yolu değişirse eski ölçü kullanılmaz
        with open(os.path.join(ORTAK, ad), "rb") as fp:
            ozet.update(fp.read())
    ozet = ozet.hexdigest()[:20]
    klasor = os.path.join(tempfile.gettempdir(), "sb-olcu")
    os.makedirs(klasor, exist_ok=True)
    sakla = os.path.join(klasor, ozet + ".json")
    if not os.path.exists(sakla):
        girdi = os.path.join(klasor, ozet + ".html")
        with open(girdi, "w", encoding="utf-8") as fp:
            fp.write(sayfa)
        r = subprocess.run(["node", os.path.join(ORTAK, "sb_olc.js"), "olc", girdi, sakla], capture_output=True, text=True)
        os.remove(girdi)
        if r.returncode or not os.path.exists(sakla):
            raise RuntimeError(f"sorular ölçülemedi (sb_olc.js): {(r.stderr or r.stdout)[-600:]}")
    return {k: tuple(x) for k, x in _json(sakla).items()}


def dagit(boylar, agirlik, kaplar, pay=PAY):
    """Soruları sırasını bozmadan sütunlara böler. Dönen: (her sütundaki soru sayısı, en dolu sütunda artan yer mm).
    Artan yer eksi ise sığmıyor demektir. En dar sütunu en ferah yapan bölme seçilir; ona yakınsa sayıları eşit olan."""
    n, k = len(boylar), len(kaplar)
    if n < k:
        return [1] * n + [0] * (k - n), min(kap - b for b, kap in zip(boylar, kaplar))
    en_iyi = None
    for kesik in itertools.combinations(range(1, n), k - 1):
        s = [0, *kesik, n]
        art = [kap - sum(boylar[a:b]) - pay * (b - a - 1) for a, b, kap in zip(s, s[1:], kaplar)]
        sayi = [b - a for a, b in zip(s, s[1:])]
        puan = min(x / sum(agirlik[a:b]) for x, a, b in zip(art, s, s[1:])) - .8 * (max(sayi) - min(sayi))
        if en_iyi is None or puan > en_iyi[0]:
            en_iyi = (puan, sayi, min(art))
    return en_iyi[1], en_iyi[2]


NASIL = ('<div class="cz-nasil"><b>Nasıl okunur?</b> Dairedeki harf doğru şıktır. Altındaki çizgili satır, en çok seçilen yanlış şıkkın hangi yanılgıdan doğduğunu söyler: '
         'sen de onu işaretlediysen konu anlatımı kitabını aç; sayfası testin altında yazar.</div>')


# ================================================================== sayfalar
class _Kitap:
    """unite.json'daki bütün sayfaları sırayla kurar."""

    def __init__(self, u, z, v):
        self.u, self.v, self.y = u, v, _Yapi(u, z, v)
        self.sayfalar, self.bilgi = [], {}             # bilgi: {test kodu: [sütunlardaki soru sayıları, en dolu sütunda artan yer mm]}
        self.olcu = {}

    # ---- çerçeve
    def ekle(self, ic, cls=""):
        """Sayfayı numarasıyla ekler; ic(sol mu) → HTML."""
        n = len(self.sayfalar) + 1
        no = self.u.sayfa_no(n)
        sol = no % 2 == 0
        v = self.v
        alt = (f'<footer class="alt sb-alt"><span class="no"><b>{no}</b></span><span>{v["kitap"]}</span><span class="sb-konu">{self.y.c(v["ad"] if v["tur"] != "unite" else str(v["no"]) + ". " + v["ad"])}</span></footer>')
        self.sayfalar.append(f'<section class="sayfa s{n} sb {RENK[v["sinav"]]} {"sol" if sol else "sag"} {cls}">{ic(sol) if callable(ic) else ic}{alt}</section>')
        return no

    def bas(self, t):
        ust = f'{self.v["no"]}. {self.v["ad"]}' if self.v["tur"] == "unite" else self.v["ad"]
        a, b = t["etiket"].rsplit(" ", 1)
        return (f'<header class="sb-bas"><div class="sb-kod"><small>{a}</small>{b}</div><div class="sb-ad"><span>{self.y.c(ust)}</span><h2>{self.y.c(t["ad"])}</h2></div>'
                f'<div class="sb-sure"><b>{t["soru"]} soru</b><b>{t["sure"]} dk</b></div></header>')

    def devam(self, t):
        return f'<div class="sb-devam"><b>{t["etiket"]}</b><span>{self.y.c(t["ad"])}</span></div>'

    # ---- alt şeritler
    TARIH = '<span class="sb-tarih">Çözdüğün gün<i></i></span>'

    def lejant(self, kisa=False):
        """Seviye noktalarının ve tekrar kutularının açıklaması. kisa: yanında net kutuları da varsa."""
        soz = "yanlışını 1&nbsp;gün, 1&nbsp;hafta, 1&nbsp;ay sonra yeniden çöz." if kisa else "yanlış yaptığın soruyu 1&nbsp;gün, 1&nbsp;hafta ve 1&nbsp;ay sonra yeniden çöz, kutusunu işaretle."
        seviye = "".join(f"<span>{_nokta(n)} {ad}</span>" for n, ad in SEVIYE.values())
        return f'<div class="sb-lejant">{seviye}<p><b>1g, 1h, 1a:</b> {soz}</p>{"" if kisa else self.TARIH}</div>'

    def net(self):
        return '<div class="sb-net"><span>Doğru</span><span>Yanlış</span><span class="son">Net</span></div>'

    @staticmethod
    def _ka(d):
        """Durağın konu anlatımı sayfası; dört sayfalık durakta anlatım sayfalarının aralığı: 30–32."""
        return f'{d["ka"]}–{d["ka_son"]}' if d.get("ka_son") else str(d["ka"])

    def don(self, t):
        d = next((x for x in self.v["duraklar"] if x["kod"] == t["durak"]), None) if t.get("durak") else None
        s = f'konu anlatımı kitabı s. {self._ka(d)}' if d else "konu anlatımı kitabı s. " + " ".join(f'<i>{self._ka(x)} <small>({x["kod"]})</small>{"" if x is self.v["duraklar"][-1] else " ·"}</i>' for x in self.v["duraklar"])
        return f'<div class="sb-don{"" if d else " cok"}"><span>Yanlışın varsa aç:</span><b>{s}</b></div>'

    def pusula(self, t):
        """Sarmal ve denemede: hangi soru hangi duraktan. Soruların yanında yazmaz, çünkü ipucu olur."""
        o = ""
        for s in t["sorular"]:
            ad, ka = self.v["kaynak"].get(s.get("kaynak"), ("?", "?"))
            o += f'<span data-pusula="{s["no"]}"><b>{s["no"]}</b>{s.get("kaynak", "?")} <i>s. {s.get("ka", ka)}</i></span>'
        return f'<div class="sb-pusula"><em>Yanlışın varsa konu anlatımı kitabını aç</em><div style="--k:{math.ceil(len(t["sorular"]) / 2)}">{o}</div></div>'

    def serit(self, *ic):
        return f'<div class="sb-serit">{"".join(ic)}</div>'

    # ---- test: sorular ölçülür, sütunlara dağıtılır
    def _soru(self, s, t):
        return self.y.soru(s, self.olcu[s["kimlik"]][1], t["tur"] == "deneme")

    def _sutunlar(self, t, sorular, sayi, ust):
        """Bir sayfanın iki sütunu. ust: sütunların başladığı yer (mm)."""
        o, i = "", 0
        for n in sayi:
            o += f'<div class="sb-sutun">{"".join(self._soru(s, t) for s in sorular[i:i + n])}</div>'
            i += n
        return f'<div class="sb-sutunlar" style="top:{ust:.2f}mm;bottom:{297 - DIP:.2f}mm">{o}</div>'

    def _dagit(self, t, sorular, kaplar):
        b = [self.olcu[s["kimlik"]][0] for s in sorular]
        sayi, bos = dagit(b, [2 if s.get("islem") else 1 for s in sorular], kaplar)
        e = self.bilgi.setdefault(t["kod"], [[], math.inf])
        e[0] += sayi
        e[1] = min(e[1], bos)
        if bos < 0:
            self.u._uyar(f'{t["etiket"]} sayfaya sığmıyor: en dolu sütunda {-bos:.0f} mm fazla; metni kısalt, şıkları tek satıra indir ya da resmi küçült')
        return sayi

    def test(self, t):
        """Durak testi, sarmal test ve sayfaları iki olan deneme: karşılıklı iki sayfa, dört sütun."""
        if not t["sorular"]:
            for i in range(t["sayfalik"]):
                self.ekle((self.bas(t) if i == 0 else self.devam(t)) + f'<p class="sb-yok">uretec/{t["dosya"]} daha yazılmadı</p>')
            return
        if t["tur"] == "baglam":
            return self.baglamli(t)
        tek = t["sayfalik"] == 1
        kaplar = [DIP - UST_SOL] * 2 + ([] if tek else [DIP - UST_SAG] * 2)
        sayi, s = self._dagit(t, t["sorular"], kaplar), t["sorular"]
        ilk = sum(sayi[:2])
        karisik = t["tur"] in ("sarmal", "deneme")
        if tek:
            self.ekle(self.bas(t) + self._sutunlar(t, s, sayi, UST_SOL) + self.serit(self.pusula(t), self.net()))
            return
        self.ekle(self.bas(t) + self._sutunlar(t, s[:ilk], sayi[:2], UST_SOL) + self.serit(self.pusula(t) if karisik else self.lejant()))
        self.ekle(self.devam(t) + self._sutunlar(t, s[ilk:], sayi[2:], UST_SAG) + self.serit(self.don(t) if not karisik else self.lejant(True) if t["tur"] == "sarmal" else self.TARIH, self.net()))

    def baglamli(self, t):
        """Her sayfada bir bağlam ve ona bağlı sorular; öğrenci metne dönmek için sayfa çevirmez."""
        cok = len(t["baglamlar"]) > 1
        for i, b in enumerate(t["baglamlar"], 1):
            ilk = i == 1
            ust, boy = (UST_SOL if ilk else UST_SAG), self.olcu[f'{t["kod"]}-b{i}'][0]
            bas = ust + boy + 4.5
            sayi = self._dagit(t, b["sorular"], [DIP - bas] * 2)
            kutu = f'<div class="sb-ust" style="top:{ust:.2f}mm">{self.y.baglam(b, i, cok)}</div>'
            son = i == len(t["baglamlar"])
            serit = self.serit(self.don(t), self.net()) if son else self.serit(self.lejant())
            self.ekle((self.bas(t) if ilk else self.devam(t)) + kutu + self._sutunlar(t, b["sorular"], sayi, bas) + serit)

    # ---- açılış
    def hud(self):
        v = self.v
        return (f'<header class="hud"><span class="logo"><svg viewBox="0 0 24 24"><use href="#logo-yildiz"/></svg>Kimya Rotası {v["sinav"]}</span>'
                f'<span class="yer">Soru bankası · <b>{v["no"]}. ünite</b></span></header>{self.u.yt["cini"]()}')

    def yil_cizgesi(self):
        """Sınavda bu ünite: yıl yıl çıkan soru sayısı (koyu: konusu yeni programda aynen var, açık: bir bölümü var)."""
        y = self.v["yillar"]
        en, boy, alt = 88.0, 30.0, 24.0
        cok = max(max(a + b for a, b in y.values()), 1)
        adim, bir = en / len(y), min((alt - 5) / cok, 6)
        o = [f'<path d="M0 {alt} H{en}" stroke="var(--obs)" stroke-width=".4"/>']
        for i, (yil, (tam, kis)) in enumerate(y.items()):
            x, w = adim * i + adim * .22, adim * .56
            for j in range(tam + kis):
                o.append(f'<rect x="{x:.2f}" y="{alt - bir * (j + 1) + .4:.2f}" width="{w:.2f}" height="{bir - .5:.2f}" rx=".5" fill="{"var(--sb)" if j < tam else "var(--sb-a)"}" stroke="var(--sb-k)" stroke-width=".3"/>')
            o.append(f'<text x="{x + w / 2:.2f}" y="{alt - bir * (tam + kis) - 1.2:.2f}" text-anchor="middle" font-family="Nunito" font-weight="900" font-size="3.1" fill="var(--obs)">{tam + kis}</text>')
            o.append(f'<text x="{x + w / 2:.2f}" y="{alt + 4.4:.2f}" text-anchor="middle" font-family="Nunito" font-weight="800" font-size="2.9" fill="var(--ko)">{yil}</text>')
        return f'<svg class="sb-yil" viewBox="0 0 {en} {boy}" role="img" aria-label="Yıllara göre çıkmış soru sayısı">{"".join(o)}</svg>'

    def merdiven(self):
        """Net merdiveni: her test bir sütun, her kutu bir net; öğrenci netini boyar."""
        t = self.v["testler"]
        cok = max(x["soru"] for x in t)
        o = ""
        for x in t:
            kutu = "".join(f'<i class="{"" if i <= x["soru"] else "yok"}">{i if i % 2 == 0 and i <= x["soru"] else ""}</i>' for i in range(cok, 0, -1))
            ad = {"baglam": "Bağlam", "sarmal": "Sarmal"}.get(x["tur"], x["kod"])
            o += f'<div>{kutu}<b>{ad}</b></div>'
        return f'<div class="sb-merdiven">{o}</div>'

    def acilis(self):
        import harita
        import mini_sinav as MS
        v, y = self.v, self.u.yt
        self.ekle(f'{y["zemin"]()}{self.hud()}<main class="ic sb-ac"><div class="sb-acb">{y["rozet"](str(v["no"]), "-", "keh" if v["sinav"] == "TYT" else "kob")}'
                  f'<div><span class="ust">{v["no"]}. ünite · hatırlatma haritası</span><h1{" class=uzun" if len(v["ad"]) > 30 else ""}>{self.y.c(v["ad"])}</h1></div>'
                  f'<div class="balon">Önce haritaya bak. Sonra kitabı kapat, dalları aklından say. Miyav!</div>{y["av"]("pamuk")}</div>'
                  f'<div class="sb-harita">{harita.ciz(self.u, False, 186, 226)}</div></main>', "sb-acilis")
        sat = ""
        for t in v["testler"]:
            sat += (f'<tr data-plan="{t["kod"]}"><td><b>{t["etiket"]}</b></td><td>{self.y.c(t["ad"])}</td><td>{t["sayfa"]}</td><td>{t["soru"]}</td><td>{t["sure"]}</td>'
                    '<td class="yaz"></td><td class="yaz"></td><td class="yaz"></td><td class="yaz son"></td></tr>')
        hazir, don = MS.net_araligi(v["testler"][0]["soru"])
        from kur_ortak import sayi_eki
        n = v["testler"][0]["soru"]
        tam, kis = (sum(x[i] for x in v["yillar"].values()) for i in (0, 1))
        ilk, son = list(v["yillar"])[0], list(v["yillar"])[-1]
        nerede = ", ".join(f"{s}’de {k}" for s, k in v.get("sinavlar", {}).items() if k) or str(tam + kis)          # konusu öbür sınavdan gelen soru var: hangisinde çıktığı yazar
        cumle = (f"{ilk}–{son} arasında {'' if v['no'] else 'bu konulardan '}{nerede} soru çıktı." if tam + kis else "Bu konu sınava yeni giriyor: bugüne kadar soru çıkmadı.")
        ac = f'<p>{cumle} {"Koyu kutu, konusu yeni programda aynen süren; açık kutu, bir bölümü süren soru." if kis else ""}</p>'
        self.ekle(f'{y["zemin"]()}{self.hud()}<main class="ic sb-ac"><div class="sb-acb iki"><div><span class="ust">Test planı</span><h1>Netini yaz, <em>yükselişini gör</em></h1></div>{y["av"]("yusuf")}</div>'
                  f'<div class="kart"><table class="sb-plan"><thead><tr><th>Test</th><th>Konu</th><th>Sayfa</th><th>Soru</th><th>Süre (dk)</th><th>Tarih</th><th>Doğru</th><th>Yanlış</th><th>Net</th></tr></thead><tbody>{sat}</tbody></table>'
                  '<p class="sb-formul"><b>Net</b> = doğru − yanlış ÷ 4</p></div>'
                  f'<div class="sb-ikili"><div class="kart"><span class="et">Sınavda bu ünite</span>{self.yil_cizgesi()}{ac}</div>'
                  f'<div class="kart"><span class="et">Nasıl çalışılır?</span><ol class="sb-yol"><li><b>Durağı bitir</b>, aynı numaralı testi aç. Süre tut.</li>'
                  f'<li><b>Yanlışını bul.</b> Çözüm bu kitabın sonunda; testin altında konu anlatımı kitabının sayfası yazar.</li>'
                  f'<li><b>Aralıklı tekrar et:</b> yanlış soruyu 1&nbsp;gün, 1&nbsp;hafta, 1&nbsp;ay sonra yeniden çöz.</li></ol></div></div>'
                  f'<div class="kart sb-mk"><div class="sb-mb"><span class="et">Net merdiveni</span><span>Netin kadar kutuyu boya. {n} soruda <b>{hazir} ve üstü</b>: sıradaki durağa geç. <b>{don}’{sayi_eki(don, "den")} az</b>: anlatımı yeniden oku.</span></div>{self.merdiven()}</div></main>', "sb-acilis")

    # ---- kitabın sonu
    def anahtar(self, testler, sayfa):
        """Cevap anahtarı ünite ünite: bir ünite iki sütuna bölünmez, sütunlar olabildiğince eşit dolar."""
        kume = [(ad, list(ts)) for ad, ts in itertools.groupby(testler, key=lambda t: t["unite"])]
        boy = [AN_BAS + AN_SATIR * len(ts) for _, ts in kume]

        def doldur(kap):
            sut, dolu = [[]], 0.0
            for k, b in zip(kume, boy):
                if sut[-1] and dolu + AN_ARA + b > kap:
                    sut.append([])
                    dolu = 0.0
                dolu += b + (AN_ARA if sut[-1] else 0)
                sut[-1].append(k)
            return sut
        kap = max(boy, default=0)
        while len(doldur(kap)) > 3 * sayfa:
            kap += 2
        if kap > COZUM_DIP - 23:
            self.u._uyar(f"cevap anahtarı {sayfa} sayfaya sığmıyor (sütun {kap:.0f} mm); plan_veri.py'deki \"anahtar\" sayfasını artır")
        sut = doldur(kap)

        def satir(t):
            c = cevaplar(t)
            return f'<div class="an" data-an="{t["kod"]}"><b>{t["etiket"].split()[0] if t["tur"] in ("baglam", "sarmal") else t["etiket"].split()[-1]}</b><span>{"".join(f"<i>{c[i:i + 5]}</i>" for i in range(0, len(c), 5))}</span></div>'
        def unite(ad, ts):
            uzun = ' class="uzun"' if len(ad) > 30 else ""
            return f'<div class="an-unite"><h3{uzun}>{self.y.c(ad)}</h3>{"".join(map(satir, ts))}</div>'
        for p in range(sayfa):
            ic = "".join('<div class="an-sutun">' + "".join(unite(*k) for k in x) + "</div>" for x in sut[3 * p:3 * p + 3])
            self.ekle(f'<div class="cz-bas"><h2>Cevap anahtarı</h2><span>Harfler beşer beşer yazılır: 1–5, 6–10, 11–15. sorular</span></div><div class="an-kap">{ic}</div>', "son")

    def cozumler(self, testler):
        """Çözümler üç sütuna sırayla dökülür; test başlığı ilk çözümünden ayrılmaz."""
        akis = [(testler[0], NASIL, self.olcu["cz-nasil"][0])] if testler else []
        for t in testler:
            for i, s in enumerate(t["sorular"]):
                bas = f'<h3 class="cz-test">{t["etiket"]}<span>{self.y.c(t["ad"])}</span></h3>' if i == 0 else ""
                akis.append((t, bas + self.y.cozum(s), self.olcu["cz-" + s["kimlik"]][0]))
        kap, sutunlar, dolu = COZUM_DIP - COZUM_UST, [[]], 0.0             # test başlığı ilk çözümüyle aynı blokta ölçülür
        for t, h, boy in akis:
            if sutunlar[-1] and dolu + boy > kap:
                sutunlar.append([])
                dolu = 0.0
            sutunlar[-1].append((t, h))
            dolu += boy
        for i in range(0, len(sutunlar), 3):
            uc = sutunlar[i:i + 3]
            ilk, son = uc[0][0][0]["etiket"], uc[-1][-1][0]["etiket"]
            ic = "".join(f'<div class="cz-sutun">{"".join(h for _, h in s)}</div>' for s in uc)
            self.ekle(f'<div class="cz-bas"><h2>Çözümler</h2><span>{ilk}{" – " + son if son != ilk else ""}</span></div><div class="cz-kap">{ic}</div>', "son")

    # ---- hepsi
    def kur(self, stil):
        v, y = self.v, self.y
        if v["tur"] == "son":
            hepsi = [t for w in topla(v["uretec"]) for t in w["testler"]]
            testler = [t for t in hepsi if yazilmis(t)]
            v["_testler"], v["_eksik"] = testler, [t["etiket"] for t in hepsi if not yazilmis(t)]
            blok = [("cz-nasil", "cozum", NASIL)]
            for t in testler:
                for i, s in enumerate(t["sorular"]):
                    bas = f'<h3 class="cz-test">{t["etiket"]}<span>{y.c(t["ad"])}</span></h3>' if i == 0 else ""
                    blok.append(("cz-" + s["kimlik"], "cozum", bas + y.cozum(s)))
            self.olcu = _olc(self.u, blok, stil)
            self.anahtar(testler, v["anahtar"])
            self.cozumler(testler)
            return "".join(self.sayfalar)
        blok = [(s["kimlik"], "soru", y.soru(s, sade=t["tur"] == "deneme")) for t in v["testler"] for s in t["sorular"]]
        blok += [(f'{t["kod"]}-b{i}', "baglam", y.baglam(b, i, len(t["baglamlar"]) > 1)) for t in v["testler"] if t["tur"] == "baglam" for i, b in enumerate(t["baglamlar"], 1)]
        self.olcu = _olc(self.u, blok, stil)
        if v["tur"] == "unite":
            self.acilis()
        for t in v["testler"]:
            self.test(t)
        return "".join(self.sayfalar)


# ================================================================== bağlama
def bagla(u, zengin=None):
    """Kurucuya {{sb-stil}} ve {{sb-sayfalar}} yer tutucularını ekler (u: kur_ortak.Unite). Basılan numaralar plandan başlar."""
    if zengin is None:
        import kur_ortak
        zengin = kur_ortak.zengin
    v = oku(u.uretec)
    u.sb = v
    if not os.environ.get("YEREL_SAYFA_BASLANGIC"):
        u.baslangic = v["bas"]

    def sayfalar():
        k = _Kitap(u, zengin, oku(u.uretec))                  # --fotokopi ikinci kez kurar: her kurulum temiz veriden
        html = k.kur(STIL)
        bek = v.get("sayfa")
        if bek and v["tur"] != "son" and len(k.sayfalar) != bek:
            u._uyar(f"{len(k.sayfalar)} sayfa kuruldu, planda {bek}")
        return html

    u.yer_tutucu("sb-stil", lambda: f"<style>{STIL}</style>")
    u.yer_tutucu("sb-sayfalar", sayfalar)
    return v


# ================================================================== denetim
# yeni programda hiç geçmeyen sözler (program metninde arandı, sıfır sonuç): yalnız "ek" soruda geçebilir
DIS_SOZ = ("kuantum say", "hess yasa", "nernst", "molalite", "kısmi basınç", "gerçek gaz", "sabit oran", "katlı oran", "simya", "tampon çözelti", "hidroliz",
           "amfoter", "soy metal", "tollens", "optik izomer", "asimetrik karbon", "anorganik", "izobar", "balon joje", "emülsiyon", "süspansiyon")
OLUMSUZ = re.compile(r"\b(yanlıştır|değildir|olamaz|söylenemez|beklenmez|gösterilemez|bulunmaz|gerçekleşmez|kullanılmaz|içermez|etkilemez|değişmez|gerekmez|yapılmaz|"
                     r"yapılamaz|ulaşılamaz|çıkarılamaz|hesaplanamaz|bilinemez|uygun olmaz|doğru olmaz|etki etmez|yer almaz)\b")
HEPSI = re.compile(r"\b(hepsi|hiçbiri|yukarıdakiler|tümü)\b", re.I)


def duz(metin):
    """Karşılaştırma için düz metin: etiketsiz, kısa yazımsız, küçük harfli."""
    return re.sub(r"[{}_^]", "", SD.sade(metin or ""))


def soru_metni(s, siklar=True):
    """Öğrencinin gördüğü bütün metin (nedenler ve çözüm hariç)."""
    t = s.get("tablo", {})
    p = [s.get("metin", ""), s.get("soru", "")] + [y["metin"] for y in s.get("yargilar", [])] + [s.get("son", "")] + [str(h) for r in [t.get("bas", [])] + t.get("satir", []) for h in r]
    return " ".join(p + ([x.get("metin", "") for x in s["siklar"].values()] if siklar else []))


def kok_cumlesi(s):
    if s.get("son"):
        return s["son"]
    m = re.search(r'<b class="kok">(.*?)</b>\s*(?:[^<]*)$', _kok(s.get("soru", "")), re.S)
    return m.group(1) if m else s.get("soru", "")


def cevap_dengesi(harfler):
    ust = math.ceil(len(harfler) / 5) + 1
    return max(harfler.count(h) for h in HARF) <= ust and not any(harfler[i] == harfler[i + 1] == harfler[i + 2] for i in range(len(harfler) - 2)), ust


_GORSEL = r"(?:tablo|çizelge|grafi[kğ]|şekil|şekl(?!inde)|görsel|resi?m|çizim|diyagram)(?!\w*l[ea]rd[ea]n\b)\w*"        # "aşağıdaki grafiklerden hangisi" şıkları anlatır
_YON = re.compile(rf"\b(yukarı|aşağı|yan)daki(?: (?!hangi|göre\b|\w+l[ea]rd[ea]n\b|\w+[ıiuü]n\b)[\w’'–-]+){{0,3}}? {_GORSEL}"           # "yukarıdaki tepkimenin grafiği" görseli göstermez
                  rf"|\b(yukarı|aşağı|yan)da(?: (?!hangi|göre\b)[\w’'–-]+){{0,3}}? {_GORSEL}|\b{_GORSEL}(?: \w+)? (yukarı|aşağı|yan)da\b")


def gorselli(x):
    return bool(x and any(x.get(a) for a in ("tablo", "grafik", "resim")))


def _yon_denetle(k, s, kontrol, baglam=None):
    """"Yukarıdaki tablo", "aşağıdaki grafik" sözü görselin basıldığı yere uyuyor mu? Basım sırası (_Yapi.soru): yargılı soruda
    görsel "Buna göre," sözünün üstünde, ondan önceki bilginin altındadır; metni olmayan soruda sorunun altında, metinli soruda metinle sorunun arasındadır. Bağlamın görseli hep yukarıda kalır."""
    ust = {"yukarıda"} if gorselli(baglam) else set()
    alt = "aşağıda" if s.get("yargilar") or s.get("son") or not s.get("metin") else "yukarıda"
    soru = [(s.get("soru"), alt)]
    if s.get("yargilar") or s.get("son"):
        bilgi, giris = _giris(s.get("soru", ""))
        soru = [(bilgi, "aşağıda"), (giris, "yukarıda")]
    for metin, yer in [(s.get("metin"), "aşağıda"), *soru, (s.get("son"), "yukarıda")] + [(y["metin"], "yukarıda") for y in s.get("yargilar", [])]:
        _yon_uyar(k, metin, ust | ({yer} if gorselli(s) else set()), kontrol)


def _yon_uyar(k, metin, yerler, kontrol):
    for m in _YON.finditer(duz(metin)):
        if next(g for g in m.groups() if g) + "da" not in yerler:
            kontrol(f"{k}: “{m.group(0)}” diyor ama " + (f"görsel {', '.join(sorted(yerler))} basılıyor" if yerler else "tablo, grafik ya da resim yok")
                    + "; yön söyleme, “tabloda”, “grafikte” yaz", False)


def _ka_arayan(uretec, v):
    """Sözlü bilginin dayanağını konu anlatımı kitabında arar. Dönen: (ara, özet). ara(ad, [ünite no, söz], kontrol) TL.bilgi_denetle'ye verilir.
    Konu anlatımının o ünitesi daha yazılmadıysa söz aranamaz; özet() kaç sözün açıkta kaldığını BİLGİ satırıyla yazar."""
    kitap, metin, acik, basili = os.path.dirname(os.path.dirname(os.path.dirname(uretec))), {}, {}, {}

    def sayfalar(no):
        if no not in metin:
            yol = sorted(glob.glob(os.path.join(kitap, v["sinav"].lower() + "-yerel", f"{no:02d}-*", "unite.html")))
            html = open(yol[0], encoding="utf-8").read() if yol else ""
            metin[no] = {SD.ad(html, n): SD.sade(s) for n, s in SD.sayfalar(html).items()}
            basili[no] = set(SD.basili(html).values())
        return metin[no]

    def ara(ad, dayanak, kontrol):
        no, soz = dayanak
        if not sayfalar(no):
            acik.setdefault(no, []).append(ad)
            print(f"ELLE  {ad} ← konu anlatımına girecek “{soz}”")
            return True
        yer = next((s for s, x in sayfalar(no).items() if SD.sade(soz) in x), None) if len(soz) >= 8 else None
        if not yer:
            return kontrol(f"{ad}: dayanak sözü konu anlatımının {no}. ünitesinde YOK ya da 8 harften kısa: “{soz}”; sözü sayfadan aynen al", False)
        print(f"ELLE  {ad} ← konu anlatımı {yer} “{soz}”")
        return kontrol(f"{ad}: dayanağı konu anlatımının {yer} sayfasında yazıyor “{soz}”", True)

    def ozet():
        if acik:
            no = [f"{n}." for n in sorted(acik)]
            print(f"     BİLGİ: konu anlatımının {', '.join(no[:-1]) + ' ve ' * (len(no) > 1) + no[-1]} ünitesi daha yazılmadı, {sum(map(len, acik.values()))} dayanak sözü aranamadı: "
                  "bunlar o üniteye girecek cümlelerdir; doğruluğunu danışmana kaynakla denetlet, ünite yazılınca denetimi yinele")
    ara.basili = lambda no: sayfalar(no) and basili[no] or set()             # o ünitenin basılı sayfa numaraları
    return ara, ozet


def _soru_denetle(k, s, t, v, h, kontrol, yakin, ara):
    durak = s.get("kaynak") or t.get("durak")                            # bağlam sorusunda konusu bu olan ilk durak; ünite numarası aynıdır
    unite = int(durak.split(".")[0]) if durak else v["no"]
    baglam = s.get("baglam") or next((b for b in t["baglamlar"] if b["ilk"] <= s["no"] <= b["son"]), None)
    _yon_denetle(k, s, kontrol, baglam)
    kendi = duz(" ".join([(baglam or {}).get("metin", ""), soru_metni(s)]))
    if s.get("ka") and v["kaynak"].get(f"{unite}.1", ("", 0))[1] in ara.basili(unite):      # konu anlatımı kendi sayfa numarasıyla kurulmuşsa
        kontrol(f"{k}: dönüş sayfası s.{s['ka']}, konu anlatımının {unite}. ünitesinde", s["ka"] in ara.basili(unite))

    def bul(ad, dayanak, kontrol):
        """["metin", "söz"]: cevabı sorunun ya da bağlamın kendi metninde yazan soru; söz orada aranır, konu anlatımında değil."""
        if dayanak[0] != "metin":
            return ara(ad, dayanak, kontrol)
        soz = duz(dayanak[1])
        print(f"ELLE  {ad} ← sorunun kendi metni “{dayanak[1]}”")
        return kontrol(f"{ad}: dayanağı sorunun kendi metninde yazıyor “{dayanak[1]}”", len(soz) >= 8 and soz in kendi)

    s = json.loads(json.dumps({a: x for a, x in s.items() if a != "baglam"}))
    for x in s.get("yargilar", []) + list(s["siklar"].values()):        # "dayanak": "söz" → [konu anlatımının ünitesi, söz]
        if isinstance(x.get("dayanak"), str):
            x["dayanak"] = [unite, x["dayanak"]]
    harf = TL.test_denetle(k, s, h, kontrol, yakin, bul)
    kontrol(f"{k}: çözümü yazılmış", len(duz(s.get("cozum"))) >= 12)
    cel = s.get("celdirici")
    kontrol(f"{k}: en çok seçilecek yanlış şık yazılmış ({cel})", cel in s["siklar"] and cel != harf and bool(s["siklar"][cel].get("neden")))
    if s.get("islem"):
        kontrol(f"{k}: işlemli soruda cevap hesapla denetleniyor", any(x.get("hesap") for x in s.get("yargilar", [])) or bool(s["siklar"].get(harf, {}).get("hesap")))
    esit = TL._esitlikler(s.get("cozum", ""))
    for e in esit + [e for x in s["siklar"].values() for e in TL._esitlikler(x.get("neden", ""))]:
        kontrol(f"{k}: yazılan işlem “{e}”", TL._esit_mi(e))
    d = s["siklar"].get(harf, {})
    if esit and d.get("metin") and TL.sayi(d["metin"]) is not None:
        son = [TL.islem_sonucu(e) for e in esit]
        kontrol(f"{k}: çözümdeki işlem doğru şıkka varıyor ({d['metin']})", any(yakin(x, TL.sayi(d["metin"])) for x in son))
    if s.get("islem") and s["basamak"] == "usta" and t["tur"] != "deneme" and not s.get("yargilar") and len(esit) < 2:      # denemede seviye basılmaz
        print(f"     BİLGİ: {k}: Usta sorunun çözümünde tek işlem var; Kalfa say ya da bir adım daha iste")
    metin, kok = soru_metni(s), kok_cumlesi(s)
    if "atom kütle" in duz(kok):
        kontrol(f"{k}: atom kütlesi g/mol ile sorulmuyor (g/mol, mol kütlesinin birimidir)", not re.search(r"atom kütle\w*(?:(?!mol kütle)[^.?!])*g/mol", duz(kok)))
    kontrol(f"{k}: şıklarda “hepsi, hiçbiri” yok", not any(HEPSI.search(x.get("metin", "")) for x in s["siklar"].values()))
    m = OLUMSUZ.search(duz(kok))
    if m:
        kontrol(f"{k}: olumsuz söz “{m.group(1)}” altı çizili (<u>…</u>)", "<u>" in kok)
    if not s.get("ek"):
        dis = [w for w in DIS_SOZ if w in duz(metin).replace("anorganik kimya", "")]      # dal adı 9.1.1'de öğretilir
        kontrol(f"{k}: yeni programda olmayan söz yok {dis or ''}" + ("" if not dis else "; soruyu değiştir ya da \"ek\" yaz"), not dis)
    if "normal şart" in duz(metin) and re.search(r"\b(l|litre|hacim|hacmi)\b", duz(metin)):
        kontrol(f"{k}: normal şartlarda gaz hacmi soruluyor, ideal gaz notu var", "ideal" in duz(metin))
    if "N_A" in metin or "N<sub>A" in metin:
        kontrol(f"{k}: N_A yazan soru “Avogadro sayısı”nı da yazıyor", "avogadro" in duz(metin))
    if TL.sayi(d.get("metin", "")) is None and not s.get("yargilar") and not s.get("sutunlar"):
        boy = {a: len(duz(x.get("metin", ""))) for a, x in s["siklar"].items()}
        if harf and boy[harf] > 24 and boy[harf] > 1.45 * max(b for a, b in boy.items() if a != harf):
            print(f"     BİLGİ: {k}: doğru şık ötekilerden belirgin uzun ({boy[harf]} harf); uzunluğu ipucu olur, dengele")
    return harf


def benzerleri_yaz(kokler, esik=.8):
    """Yalnız sayısı değişmiş ya da neredeyse aynı kalmış sorular (BİLGİ). kokler: [(ad, soru metni)]. Ardışık kelime çiftleri karşılaştırılır."""
    cift, yer, bulunan = [], {}, []
    for i, (_, metin) in enumerate(kokler):
        k = re.sub(r"\d+(?:,\d+)?", "#", re.sub(r"[^\w\s#]", " ", metin)).split()
        c = set(zip(k, k[1:])) if len(k) >= 8 else set()
        cift.append(c)
        ortak = {}
        for x in c:
            for j in yer.get(x, ()):
                ortak[j] = ortak.get(j, 0) + 1
            yer.setdefault(x, []).append(i)
        bulunan += [(kokler[j][0], kokler[i][0]) for j, n in ortak.items() if n / (len(c) + len(cift[j]) - n) >= esik]
    if bulunan:
        print(f"     BİLGİ: {len(bulunan)} soru çifti neredeyse aynı (belki yalnız sayısı farklı), birini değiştir: " + "; ".join(f"{a} ile {b}" for a, b in bulunan[:5]) + (" …" if len(bulunan) > 5 else ""))
    return bulunan


def _ele_verme(t, kontrol):
    """Bir sorunun cevabı aynı testte başka bir sorunun metninde yazıyorsa öğrenci onu görüp işaretler. Yalnız ayırt edici sayılara bakar: üç ve üstü anlamlı rakam."""
    veren = []
    for a in t["sorular"]:
        d = a["siklar"].get((TL.dogru_harf(a) + ["A"])[0], {}).get("metin", "")
        if TL.sayi(d) is not None and len(re.sub(r"\D", "", d.split("·10")[0]).strip("0")) >= 3:
            veren += [(a["no"], s["no"], d) for s in t["sorular"] if s is not a and re.search(rf"(?<![\d,]){re.escape(duz(d))}(?![\d,])", duz(soru_metni(s, False)))]
    kontrol(f"{t['etiket']}: hiçbir sorunun cevabı başka bir sorunun metninde yazmıyor " + "; ".join(f"{a}. sorunun cevabı ({d}) {b}. soruda" for a, b, d in veren), not veren)


def _karisim(t, v, kontrol):
    """Durak testinin karışımı plandaki hedefe uyuyor mu?"""
    s, p = t["sorular"], t["plan"]
    ad = t["etiket"]
    sira = [SEVIYE[x["basamak"]][0] for x in s]
    kontrol(f"{ad}: seviyeler sırayla {tuple(sira.count(i) for i in (1, 2, 3))} (Çırak, Kalfa, Usta hedefi {tuple(p['seviye'])})", sira == sorted(sira) and [sira.count(i) for i in (1, 2, 3)] == p["seviye"])
    onc, isl = sum(bool(x.get("yargilar")) for x in s), sum(bool(x.get("islem")) for x in s)
    kontrol(f"{ad}: {onc} öncüllü soru (hedef {p['oncullu']} ± {p['sapma']})", abs(onc - p["oncullu"]) <= p["sapma"])
    kontrol(f"{ad}: {isl} işlemli soru (hedef {p['islemli']} ± {p['sapma']})", abs(isl - p["islemli"]) <= p["sapma"])
    bos = [x["no"] for x in s if x["basamak"] == "usta" and not any(x.get(a) for a in ("metin", "tablo", "grafik", "resim"))]
    kontrol(f"{ad}: Usta soruları kısa bir metne, tabloya ya da grafiğe bağlı {bos or ''}", not bos)
    ek = [x["no"] for x in s if x.get("ek")]
    kontrol(f"{ad}: programdan çıkmış bilgi en çok bir “ek” soruda {ek or ''}", len(ek) <= 1)
    d = next(x for x in v["duraklar"] if x["kod"] == t["durak"])
    if d["cikti"]:
        dis = [(x["no"], x.get("konu")) for x in s if x.get("konu") not in d["cikti"]]
        kontrol(f"{ad}: her sorunun konusu durağın öğrenme çıktısı {dis or ''}", not dis)


def _baglam_denetle(t, kontrol):
    ad = t["etiket"]
    kontrol(f"{ad}: {len(t['baglamlar'])} bağlam, her birinde 2–5 soru", len(t["baglamlar"]) >= 1 and all(2 <= len(b["sorular"]) <= 5 for b in t["baglamlar"]))
    for i, b in enumerate(t["baglamlar"], 1):
        kutu = duz(" ".join([b.get("baslik", ""), b["metin"]] + [str(h) for r in [b.get("tablo", {}).get("bas", [])] + b.get("tablo", {}).get("satir", []) for h in r]))
        if t["tur"] != "deneme":                                 # denemede bağlam sütundadır, görseli metnin altına iner
            _yon_uyar(f"{ad} {i}. bağlam", b["metin"], {"yanda" if b.get("yer", "yan") == "yan" else "aşağıda"} if gorselli(b) else set(), kontrol)
        else:
            _yon_uyar(f"{ad} {b['ilk']}–{b['son']}. soruların metni", b["metin"], {"aşağıda"} if gorselli(b) else set(), kontrol)
        if b.get("grafik") or b.get("resim"):
            kutu += " " + duz(re.sub(r"[\[\]\",]", " ", json.dumps([b.get("grafik"), b.get("resim")], ensure_ascii=False)))
        for s in b["sorular"]:
            soz = duz(s.get("dayanir", ""))
            kontrol(f"{ad} {s['no']}. soru: bağlamdaki şu söze dayanıyor “{soz[:50]}”", len(soz) >= 3 and soz in kutu)
        for a in b["sorular"]:                                   # bir sorunun cevabı ötekinin metninde yazmasın
            d = a["siklar"].get((TL.dogru_harf(a) + ["A"])[0], {}).get("metin", "")
            if TL.sayi(d) is None or len(re.sub(r"\D", "", d)) < 2:
                continue
            veren = [s["no"] for s in b["sorular"] if s is not a and re.search(rf"(?<![\d,]){re.escape(duz(d))}(?![\d,])", duz(soru_metni(s, False)))]
            kontrol(f"{ad} {a['no']}. sorunun cevabı ({d}) başka bir sorunun metninde yazmıyor {veren or ''}", not veren)


def _test_denetle(t, v, html, isaret, anahtar, kokler, kontrol, yakin, h, ara):
    """Tek testin bütün denetimleri; doğru harfleri anahtar'a, soru metinlerini kokler'e yazar."""
    ad = t["etiket"]
    if t.get("yok"):
        return kontrol(f"{ad}: uretec/{t['dosya']} yazılmış", False)
    if t.get("taslak"):
        return kontrol(f"{ad}: sorular hâlâ ÖRNEK; kendi sorularını yaz, sonra uretec/{t['dosya']} içindeki \"taslak\" satırını sil", False)
    SD.taslak_mi(ad, {"s": [{k: x for k, x in s.items() if k != "baglam"} for s in t["sorular"]], "b": [{k: x for k, x in b.items() if k != "sorular"} for b in t["baglamlar"]]}, kontrol)
    kontrol(f"{ad}: {len(t['sorular'])} soru (plan {t['soru']})", len(t["sorular"]) == t["soru"])
    for s in t["sorular"]:
        k = f"{ad} · {s['no']}"
        anahtar[s["kimlik"]] = _soru_denetle(k, s, t, v, h, kontrol, yakin, ara)
        kokler.append((k, duz(soru_metni(s, False))))
    _ele_verme(t, kontrol)
    c = cevaplar(t)
    olur, ust = cevap_dengesi(c)
    kontrol(f"{ad}: cevap harfleri dengeli ({c}; bir harf en çok {ust} kez, üst üste en çok iki)", olur)
    if t["tur"] == "durak":
        _karisim(t, v, kontrol)
    if t["tur"] == "baglam" or t["baglamlar"]:
        _baglam_denetle(t, kontrol)
    if t["tur"] in ("sarmal", "deneme"):
        yok = [(s["no"], s.get("kaynak")) for s in t["sorular"] if s.get("kaynak") not in v["kaynak"]]
        kontrol(f"{ad}: her sorunun durağı planda var {yok or ''}", not yok)
    if t["tur"] == "deneme" and sorted(str(s.get("kaynak")) for s in t["sorular"]) != sorted(t["dagilim"]):
        print(f"     BİLGİ: {ad}: durakları plandakinden farklı (plan: {', '.join(t['dagilim'])}); on deneme birlikte bütün kitabı tarar, değiştirdiğini öteki denemede dengele")
    if t["tur"] == "sarmal" and not yok:
        say = [sum(int(s["kaynak"].split(".")[0]) in us for s in t["sorular"]) for us, _ in t["dagilim"]]
        kontrol(f"{ad}: dağılım {say} (plan {[n for _, n in t['dagilim']]}: bu ünite, önceki, eskiler)", say == [n for _, n in t["dagilim"]])
    if html:
        farkli = [s["no"] for s in t["sorular"] if isaret.get(s["kimlik"]) != [anahtar[s["kimlik"]]]]
        kontrol(f"{ad}: sayfadaki işaretler cevaplarla aynı {farkli or ''}", not farkli)
        if t["tur"] in ("sarmal", "deneme"):
            pus = {int(a): (b, int(c)) for a, b, c in re.findall(r'<span data-pusula="(\d+)"><b>\d+</b>([\d.]+) <i>s\. (\d+)</i>', _test_metni(html, t))}
            kontrol(f"{ad}: durak tablosu sorularla aynı", pus == {s["no"]: (s["kaynak"], s.get("ka", v["kaynak"][s["kaynak"]][1])) for s in t["sorular"]})


def denetle(dogrula_dosyasi, html=None):
    """Bütün testleri denetler; dogrula_ortak.kontrol satırları, sonda test test sonuç (TESTLER) yazar."""
    from dogrula_ortak import D, isaretli_dogrular, kontrol, yakin
    h = TL.hesap_makinesi()
    uretec = os.path.dirname(os.path.abspath(dogrula_dosyasi))
    v = oku(uretec)
    bas = SD.basili(html)
    if html:
        no = list(bas.values())
        kontrol(f"sayfalar {no[0]}–{no[-1]} atlamadan, plandaki yerinde (s. {v['bas']})", no == list(range(v["bas"], v["bas"] + len(no))))
    if v["tur"] == "son":
        return _son_denetle(uretec, v, html, kontrol)
    isaret, anahtar = isaretli_dogrular(html) if html else {}, {}
    if html:
        kontrol(f"{len(bas)} sayfa (plan {v['sayfa']})", len(bas) == v["sayfa"])
    kokler, durum, (ara, aranamayan) = [], [], _ka_arayan(uretec, v)
    for t in v["testler"]:
        n = len(D.hata)
        _test_denetle(t, v, html, isaret, anahtar, kokler, kontrol, yakin, h, ara)
        n = len(D.hata) - n
        durum.append(f"{t['etiket']} " + ("YAZILMADI" if t.get("yok") else "ÖRNEK" if t.get("taslak") else f"{n} HATA" if n else "temiz"))
    if v["tur"] == "unite":
        eksik = sorted({c for d in v["duraklar"] for c in d["cikti"]} - {s.get("konu") for t in v["testler"] if yazilmis(t) for s in t["sorular"]})
        yazili = all(yazilmis(t) for t in v["testler"] if t["tur"] == "durak")
        if yazili:
            kontrol(f"ünitenin her öğrenme çıktısı en az bir soruda {eksik or ''}", not eksik)
        n, d = TL.oncul_deseni([s for t in v["testler"] if yazilmis(t) for s in t["sorular"]])
        if n >= 8:
            kontrol(f"öncüller cevabı kalıpla ele vermiyor: {n} öncüllü soruda I {d[0]}, II {d[1]}, III {d[2]} kez doğru (her biri {math.ceil(n / 4)}–{int(n * .75)} olmalı; birkaç soruda öncüllerin yerini değiştir)", TL.desen_dengeli(n, d))
        kontrol("açılıştaki hatırlatma haritası yazılmış (uretec/harita.json)", os.path.exists(os.path.join(uretec, "harita.json"))
                and "ÖRNEK" not in json.dumps(_json(os.path.join(uretec, "harita.json")), ensure_ascii=False))
        kitap = os.path.dirname(os.path.dirname(os.path.dirname(uretec)))
        for yol in glob.glob(os.path.join(kitap, v["sinav"].lower() + "-yerel", f"{v['no']:02d}-*", "uretec", "harita.json")):
            if os.path.exists(os.path.join(uretec, "harita.json")) and _json(yol) != _json(os.path.join(uretec, "harita.json")):
                print("     BİLGİ: hatırlatma haritası konu anlatımındakinden farklı; oradaki uretec/harita.json değiştiyse buraya yeniden kopyala")
        if html:
            plan = {k: int(s) for k, s in re.findall(r'<tr data-plan="([^"]+)"><td>.*?</td><td>.*?</td><td>(\d+)</td>', html)}
            yer = {t["kod"]: next((bas[n] for n, x in SD.sayfalar(html).items() if f'data-soru="{t["kod"]}-1"' in x), None) for t in v["testler"]}
            kontrol("test planındaki sayfa numaraları testlerin yeriyle aynı", all(yer[k] in (None, s) for k, s in plan.items()) and len(plan) == len(v["testler"]))
    benzerleri_yaz(kokler)
    aranamayan()
    print("TESTLER  " + " · ".join(durum))
    return anahtar


def _test_metni(html, t):
    """Testin bulunduğu sayfaların HTML'i."""
    return "".join(s for s in SD.sayfalar(html).values() if f'data-soru="{t["kod"]}-' in s)


def _son_denetle(uretec, v, html, kontrol):
    """Kitabın sonu: anahtar ve çözümler, testlerin kendi dosyalarıyla aynı mı?"""
    hepsi = [t for w in topla(uretec) for t in w["testler"]]
    testler = [t for t in hepsi if yazilmis(t)]
    kontrol(f"kitabın sonunda {len(testler)} testin anahtarı ve çözümü var", bool(testler))
    benzerleri_yaz([(f"{t['etiket']} · {s['no']}", duz(soru_metni(s, False))) for t in testler for s in t["sorular"]])
    if not html:
        return {}
    an = {k: re.sub(r"</?i>", "", c) for k, c in re.findall(r'data-an="([^"]+)"><b>.*?</b><span>(.*?)</span>', html)}
    kontrol("cevap anahtarı testlerle aynı", an == {t["kod"]: cevaplar(t) for t in testler})
    cz = dict(re.findall(r'data-cozum="([^"]+)"><p><b class="cz-no">\d+</b><b class="cz-harf">([A-E?])</b>', html))
    kontrol(f"{len(cz)} çözümün harfi anahtarla aynı", cz == {s["kimlik"]: c for t in testler for s, c in zip(t["sorular"], cevaplar(t))})
    eksik = [t["etiket"] for t in hepsi if not yazilmis(t)]
    if eksik:
        print(f"     BİLGİ: {len(eksik)} test daha yazılmadığı için anahtarda ve çözümlerde yok: {', '.join(eksik[:12])}{' …' if len(eksik) > 12 else ''}")
    else:
        n = len(SD.sayfalar(html)) - v["anahtar"]
        kontrol(f"çözümler {n} sayfaya sığıyor (planda {v['cozum']})", n <= v["cozum"])
        if n < v["cozum"]:
            print(f"     BİLGİ: çözümler plandan {v['cozum'] - n} sayfa kısa; artan sayfa not sayfası olur ya da plan_veri.py'deki KURAL[\"soru\"][\"cozum_sayfada\"] yükseltilir")
    return an


# ================================================================== cevapsız metin
def _kor_gorsel(x):
    """Tablo, grafik ve resmin düz yazısı; grafik, çizildiği sayılarla yazılır."""
    o, g = [], x.get("grafik")
    if x.get("tablo"):
        o += ["   | " + " | ".join(str(h) for h in r) for r in [x["tablo"]["bas"], *x["tablo"]["satir"]]] + ([f'   {x["tablo"]["not"]}'] if x["tablo"].get("not") else [])
    if g:
        yaz = lambda *n: "(" + "; ".join(f"{x:g}".replace(".", ",") if isinstance(x, (int, float)) else str(x) for x in n) + ")"
        veri = [f'{e.get("ad", "eğri")}: ' + " ".join(yaz(*n) for n in e["nokta"]) for e in g.get("egriler", [])]
        veri += [f"{ad}: " + " ".join(yaz(*n) for n in g[k]) for k, ad in (("kilavuz", "eksenlere inen çizgi"), ("noktalar", "işaretli nokta"), ("bolgeler", "bölge"), ("sutunlar", "sütun")) if g.get(k)]
        o.append(f'   [grafik: {" – ".join(a for a in (g.get("x_ad"), g.get("y_ad")) if a)}] {"; ".join(veri)}')
    if x.get("resim"):
        o.append("   [resim: sayfanın görüntüsüne bak]")
    return o


def kor_metin(t):
    """Testin cevapsız düz metni: şıkların nedeni, çözüm ve anahtar yoktur; soruyu anahtarı görmeden çözecek kişiye ya da ajana verilir."""
    temiz = lambda x: re.sub(r"<[^>]+>", "", re.sub(r"</?u>", "_", re.sub(r"<sub>(.*?)</sub>", r"_\1", re.sub(r"<sup>(.*?)</sup>", r"^\1", x))))
    o = [f'{t["etiket"].upper()} · {t["ad"]} ({t["soru"]} soru, {t["sure"]} dk)']
    baglam = {b["ilk"]: b for b in t["baglamlar"]}
    for s in t["sorular"]:
        b = baglam.get(s["no"])
        if b:
            o += ["", f'--- {b["ilk"]}–{b["son"]}. soruların metni: {b.get("baslik", "")}'.rstrip(": "), b["metin"], *_kor_gorsel(b)] + ([f'({b["sabit"]})'] if b.get("sabit") else [])
        o += ["", f'{s["no"]}) [{SEVIYE[s["basamak"]][1]}]']
        o += [f"   {x}" for x in s.get("metin", "").split("\n") if x] + _kor_gorsel(s) + ([f'   {s["soru"]}'] if s.get("soru") else [])
        o += [f'      {r}. {y["metin"]}' for r, y in zip(TL.ROMA, s.get("yargilar", []))]
        o += [f'   {s.get("son") or "yargılarından hangileri doğrudur?"}'] if s.get("yargilar") or s.get("son") else []
        o += [f'   ({s["sabit"]})'] if s.get("sabit") else []
        o += [f'      sütunlar: {" | ".join(s["sutunlar"])}'] if s.get("sutunlar") else []
        o.append("      " + "   ".join(f"{h}) {TL.sik_metni(s, h)}" for h in s["siklar"]))
    return temiz("\n".join(o)) + "\n"


# ================================================================== stil (ortak stil.css'e dokunmadan)
STIL = TL.DUZELTME + """
.sb { --ko: #2E2E2E; --gr: #5C5C5C; --sb: #F0A21A; --sb-k: #8C5500; --sb-a: #FFF0CF; --sb-y: #1B1D26; --sl: 12mm; --sg: 15mm; }
.sb.ayt { --sb: #2B50B5; --sb-k: #1B3584; --sb-a: #E6ECFB; --sb-y: #FFFFFF; }
.sayfa.sb { background: #fff; } .sb.sag { --sl: 15mm; --sg: 12mm; }
.sb-bas { position: absolute; left: var(--sl); right: var(--sg); top: 12.6mm; height: 17.4mm; display: grid; grid-template-columns: auto minmax(0, 1fr) auto; gap: 3.6mm; align-items: center; border-bottom: .55mm solid var(--obs); padding-bottom: 2.4mm; }
.sb-kod { background: var(--sb); color: var(--sb-y); border-radius: 2.6mm; height: 14mm; padding: .9mm 3.6mm 0; display: flex; align-items: center; gap: 1.8mm; font-family: var(--baslik); font-weight: 800; font-size: 21pt; line-height: 1; white-space: nowrap; }
.sb-kod small { font-size: 11.5pt; }
.sb-ad { min-width: 0; } .sb-ad span { display: block; font-size: 8.4pt; font-weight: 800; color: var(--sb-k); }
.sb-ad h2 { font-family: var(--baslik); font-weight: 800; font-size: 18pt; line-height: 1.04; margin-top: .4mm; color: var(--obs); }
.sb-sure { border: .4mm solid var(--obs); border-radius: 2mm; height: 14mm; min-width: 24mm; padding: 0 2.6mm; display: grid; align-content: center; justify-items: center; gap: .5mm; font-size: 9.6pt; line-height: 1.15; white-space: nowrap; }
.sb-sure b { font-weight: 900; }
.sb-devam { position: absolute; left: var(--sl); right: var(--sg); top: 12.4mm; height: 5.4mm; display: flex; justify-content: flex-end; align-items: baseline; gap: 2mm; border-bottom: .3mm solid var(--obs); font-size: 8.4pt; font-weight: 700; color: var(--ko); }
.sb-devam b { font-weight: 900; color: var(--sb-k); }
.sb-sutunlar { position: absolute; left: var(--sl); right: var(--sg); display: grid; grid-template-columns: 1fr 1fr; column-gap: 6mm; }
.sb-sutunlar::before { content: ""; position: absolute; left: calc(50% - .12mm); top: 0; bottom: 0; width: .25mm; background: #C4CFD5; }
.sb-sutun { display: flex; flex-direction: column; min-width: 0; min-height: 0; }
.sb-ust { position: absolute; left: var(--sl); right: var(--sg); }
.sb-soru { flex: 1 0 auto; min-width: 0; } .sb-soru.islem { flex-grow: 2; } .sb-soru + .sb-soru { padding-top: 4mm; }
.olc .sb-soru { display: block; } .olc:has(> .cz-nasil) { display: flow-root; }
.sb-kunye { display: flex; align-items: center; gap: 1.8mm; height: 5.8mm; margin-bottom: 1.3mm; }
.sb-no { min-width: 6.6mm; height: 5.8mm; padding: .7mm 1.2mm 0; border: .4mm solid var(--obs); border-radius: 1.5mm; display: grid; place-items: center; font-family: var(--baslik); font-weight: 800; font-size: 11pt; line-height: 1; background: #fff; }
.sb-nokta { display: inline-flex; gap: .75mm; vertical-align: .1mm; } .sb-nokta i { width: 2mm; height: 2mm; border-radius: 50%; border: .3mm solid var(--sb-k); background: #fff; } .sb-nokta i.d { background: var(--sb-k); }
.sb-ek { font-style: normal; font-weight: 900; font-size: 7pt; line-height: 1; border: .3mm solid var(--sb-k); color: var(--sb-k); border-radius: 1mm; padding: .5mm 1.2mm .4mm; }
.sb-tekrar { margin-left: auto; display: flex; align-items: center; font-size: 7pt; font-weight: 800; line-height: 1; color: var(--gr); }
.sb-tekrar i { width: 3mm; height: 3mm; border: .3mm solid var(--gr); border-radius: .5mm; margin: 0 .7mm 0 2mm; background: #fff; }
.sb-soru p, .sb-soru li { font-size: 9.7pt; line-height: 1.36; font-weight: 600; color: #000; } .sb-soru p + p { margin-top: 1mm; }
.sb-soru p b { font-weight: 900; } .sb-soru p b.kok { font-weight: 800; } .sb-soru u, .sb-baglam u { text-decoration-thickness: .28mm; text-underline-offset: .55mm; }
.sb-sabit { font-weight: 600; white-space: normal; display: inline-block; max-width: 100%; }
.denk { font-family: var(--baslik); font-weight: 700; letter-spacing: .01em; white-space: nowrap; } .denk.sat { display: block; margin: .5mm 0; }
.nw { white-space: nowrap; } svg.ucbag { display: inline-block; width: .72em; height: .6em; vertical-align: .02em; margin: 0 .04em 0 -.02em; }
.cz-sat { display: grid; gap: .9mm; } .cz-sat div { display: grid; grid-template-columns: 6mm 1fr; align-items: baseline; border: .3mm solid #C4CFD5; border-radius: 1.4mm; padding: .7mm 1.6mm; font-size: 9.7pt; font-weight: 600; line-height: 1.32; } .cz-sat i { font-style: normal; font-weight: 900; }
.sb-metin { border-left: .9mm solid var(--sb); padding-left: 2.4mm; margin-bottom: 1.6mm; }
.sb-gorsel { margin: 1.6mm 0; display: flex; justify-content: center; } .sb-gorsel svg, .sb-gorsel img { display: block; max-width: 100%; }
.sb-yargi { list-style: none; margin: 1.1mm 0; display: grid; gap: .5mm; } .sb-yargi li { position: relative; padding-left: 6.6mm; } .sb-yargi li b { position: absolute; left: 0; font-weight: 900; }
.sb-tablo { border-collapse: collapse; margin: 1.6mm auto; min-width: 64%; font-size: 9.2pt; line-height: 1.25; color: #000; }
.sb-tablo th { font-weight: 900; background: var(--sb-a); border-bottom: .4mm solid var(--sb-k); padding: .9mm 2.4mm .7mm; } .sb-tablo td { font-weight: 600; border-bottom: .2mm solid #B9C6CC; padding: .8mm 2.4mm .6mm; }
.sb-tablo th, .sb-tablo td { text-align: center; } .sb-tablo th:first-child, .sb-tablo td:first-child { text-align: left; } p.sb-dip { font-size: 8.4pt; }
.sb .siklar { display: grid; gap: 1.1mm 2mm; margin-top: 1.9mm; }
.sb .siklar.s5 { grid-template-columns: repeat(5, auto); justify-content: space-between; } .sb .siklar.s3 { grid-template-columns: repeat(3, 1fr); } .sb .siklar.s2 { grid-template-columns: repeat(2, 1fr); } .sb .siklar.s1 { grid-template-columns: 1fr; gap: .8mm; }
.sb .sik { display: grid; grid-template-columns: 4.7mm minmax(0, 1fr); column-gap: 1.3mm; align-items: start; border: 0; border-radius: 0; padding: 0; background: none; font-size: 9.7pt; font-weight: 600; line-height: 1.32; white-space: normal; color: #000; }
.sb .siklar.s5 .sik, .sb .siklar.s3 .sik, .sb .siklar.s2 .sik { white-space: nowrap; grid-template-columns: 4.7mm auto; justify-content: start; }
.sb .sik b { display: grid; place-items: center; width: 4.7mm; height: 4.7mm; margin: 0; border: .3mm solid var(--ko); border-radius: 50%; background: #fff; font-size: 7.8pt; font-weight: 900; line-height: 1; }
.sb .siklar.tab { grid-template-columns: 1fr; gap: 0; } .sb .siklar.tab > div { display: grid; grid-template-columns: 4.7mm repeat(var(--n), 1fr); column-gap: 2mm; align-items: center; padding: .55mm 0; } .sb .siklar.tab > div + div { border-top: .2mm solid #D5DEE2; }
.sb .siklar.tab span { text-align: center; } .sb .sik-bas { font-size: 9pt; font-weight: 900; line-height: 1.2; }
.sb-baglam { background: var(--sb-a); border-radius: 3mm; padding: 3mm 4mm 3.4mm; }
.bb-bas { display: flex; align-items: center; gap: 2.4mm; margin-bottom: 1.6mm; } .bb-bas b { background: var(--sb); color: var(--sb-y); border-radius: 1.4mm; padding: .9mm 2mm .7mm; font-size: 8.4pt; font-weight: 900; line-height: 1; white-space: nowrap; }
.bb-bas h3 { font-family: var(--baslik); font-weight: 800; font-size: 13pt; line-height: 1.05; padding-top: .5mm; } .bb-bas span { margin-left: auto; font-size: 8.4pt; font-weight: 800; color: var(--sb-k); white-space: nowrap; }
.bb-ic p { font-size: 9.9pt; line-height: 1.4; font-weight: 600; color: #000; } .bb-ic p + p { margin-top: 1.2mm; } .bb-ic p b { font-weight: 900; }
.bb-ic.yan { display: grid; grid-template-columns: 1fr auto; gap: 5mm; align-items: center; } .bb-ic.yan > div:last-child { background: #fff; border-radius: 2mm; padding: 1.6mm 2.4mm; max-width: 92mm; } .bb-ic .sb-gorsel, .bb-ic .sb-tablo { margin: 0; } .bb-ic:not(.yan) > div + div { margin-top: 1.6mm; }
.bb-sabit { margin-top: 1.6mm; font-size: 9.2pt; line-height: 1.25; font-weight: 700; color: var(--ko); }
.sb-baglam.dar { padding: 2.2mm 2.8mm 2.4mm; border-radius: 2.2mm; margin-bottom: 2.4mm; } .sb-baglam.dar .bb-bas { margin-bottom: 1.1mm; } .sb-baglam.dar .bb-bas span { margin-left: 0; } .sb-baglam.dar .bb-ic p { font-size: 9.5pt; line-height: 1.34; } .sb-baglam.dar .sb-gorsel, .sb-baglam.dar .sb-tablo { margin: 1.4mm auto 0; } .sb-baglam.dar .sb-tablo { background: #fff; }
.sb-serit { position: absolute; left: var(--sl); right: var(--sg); top: 270mm; height: 12mm; display: flex; gap: 3mm; align-items: stretch; justify-content: flex-end; }
.sb-lejant { flex: 1; display: flex; align-items: center; gap: 3mm; border-top: .3mm solid #C4CFD5; font-size: 8pt; font-weight: 800; color: var(--ko); line-height: 1.2; } .sb-lejant > span { white-space: nowrap; } .sb-lejant p { font-weight: 700; flex: 1; } .sb-lejant b { font-weight: 900; }
.sb-tarih { display: flex; align-items: flex-end; gap: 1.4mm; font-size: 8pt; font-weight: 800; line-height: 1.2; color: var(--ko); } .sb-serit > .sb-tarih { padding-bottom: 1mm; } .sb-tarih i { width: 17mm; height: 5mm; border-bottom: .3mm dotted var(--obs); }
.sb-don { flex: 1; background: var(--sb-a); border-radius: 2.4mm; padding: 0 4mm; display: flex; align-items: center; gap: 2.4mm; font-size: 9.4pt; line-height: 1.2; } .sb-don span { font-weight: 800; color: var(--sb-k); white-space: nowrap; } .sb-don b { font-weight: 900; font-size: 11pt; } .sb-don small { font-size: 8.4pt; font-weight: 800; color: var(--ko); } .sb-don.cok b { font-size: 9.4pt; } .sb-don i { font-style: normal; white-space: nowrap; }
.sb-net { display: flex; gap: 2mm; flex: none; } .sb-net span { width: 18.5mm; border: .4mm solid var(--obs); border-radius: 2mm; background: #fff; font-size: 7.6pt; font-weight: 900; line-height: 1; padding: 1.2mm 1.6mm; color: var(--ko); } .sb-net .son { border-color: var(--sb-k); border-width: .6mm; color: var(--sb-k); }
.sb-pusula { flex: 1; min-width: 0; background: var(--sb-a); border-radius: 2.4mm; padding: 0 3mm; display: grid; grid-template-columns: 27mm 1fr; gap: 2.6mm; align-items: center; } .sb-pusula em { font-style: normal; font-weight: 900; font-size: 7.8pt; line-height: 1.14; color: var(--sb-k); }
.sb-pusula > div { display: grid; grid-template-columns: repeat(var(--k), auto); justify-content: space-between; gap: 1mm 1.6mm; } .sb-pusula span { font-size: 8pt; font-weight: 700; line-height: 1.1; white-space: nowrap; color: #000; } .sb-pusula span b { display: inline-block; min-width: 4mm; font-weight: 900; color: var(--sb-k); margin-right: .9mm; } .sb-pusula i { font-style: normal; color: var(--ko); }
.alt.sb-alt { left: var(--sl); right: var(--sg); bottom: 5.4mm; justify-content: flex-start; gap: 3mm; letter-spacing: .02em; text-transform: none; font-size: 8pt; font-weight: 800; color: var(--ko); } .sag .alt.sb-alt { flex-direction: row-reverse; }
.sb-alt .no { width: auto; height: auto; margin: 0; display: block; } .sb-alt .no b { display: block; background: var(--sb); color: var(--sb-y); border-radius: 1.6mm; min-width: 10mm; text-align: center; padding: 1.1mm 2mm .5mm; font-size: 11.5pt; line-height: 1; }
.sb-konu { color: var(--sb-k); } .sb-yok { position: absolute; left: 30mm; right: 30mm; top: 130mm; text-align: center; font-weight: 900; font-size: 12pt; color: var(--mer-k); }
.sb.sb-acilis .ic { left: 11mm; right: 11mm; top: 15mm; bottom: 15.4mm; gap: 3mm; }
.sb-acb { display: grid; grid-template-columns: 17mm auto 1fr 13mm; gap: 3mm; align-items: center; } .sb-acb > svg.durak-rozet { width: 17mm; height: 17mm; } .sb-acb > svg.av { width: 13mm; height: 13mm; } .sb-acb.iki { grid-template-columns: 1fr 15mm; } .sb-acb.iki > svg.av { width: 15mm; height: 15.6mm; }
.sb-acb .ust { display: block; font-size: 8pt; font-weight: 900; letter-spacing: .08em; text-transform: uppercase; color: var(--sb-k); } .sb-acb h1 { font-family: var(--baslik); font-weight: 800; font-size: 24pt; line-height: 1; margin-top: .8mm; } .sb-acb h1 em { font-style: normal; color: var(--sb-k); }
.sb-acb .balon { justify-self: end; max-width: 74mm; background: var(--sb-a); border: .35mm dashed var(--sb-k); border-radius: 3mm 3mm .5mm 3mm; padding: 1.6mm 3mm; font-size: 9.6pt; line-height: 1.24; font-weight: 700; }
.sb-acb h1.uzun { font-size: 16pt; white-space: nowrap; }          /* uzun ünite adı tek satırda kalır; ikinci satır haritanın yerini yerdi */
.sb-harita { flex: 1 1 auto; min-height: 0; background: #fff; border: var(--cz) solid var(--obs); border-radius: var(--r); display: grid; place-items: center; overflow: hidden; } .sb-harita > svg { display: block; width: 186mm; height: 226mm; }
.sb-plan { width: 100%; border-collapse: collapse; font-size: 9.6pt; line-height: 1.2; } .sb-plan th { font-size: 8.2pt; font-weight: 900; color: var(--sb-k); text-align: center; padding: 0 1mm 1.2mm; border-bottom: .4mm solid var(--sb-k); } .sb-plan td { text-align: center; font-weight: 700; padding: 1.75mm 1mm 1.4mm; border-bottom: .2mm solid #B9C6CC; white-space: nowrap; }
.sb-plan th:nth-child(-n+2), .sb-plan td:nth-child(-n+2) { text-align: left; } .sb-plan td b { font-weight: 900; } .sb-plan td.yaz { border-left: .2mm solid #B9C6CC; width: 16mm; } .sb-plan td.son { background: var(--sb-a); } p.sb-formul { font-size: 8.8pt; font-weight: 700; text-align: right; margin-top: 1.4mm; } .sb-formul b { font-weight: 900; color: var(--sb-k); }
.sb-ikili { display: grid; grid-template-columns: 1fr 1fr; gap: 3.4mm; } .sb.sb-acilis .et { color: var(--sb-k); } .sb-yil { width: 100%; height: auto; display: block; margin-top: 1mm; } .sb-ikili .kart > p { font-size: 9.2pt; line-height: 1.3; font-weight: 700; margin-top: 1mm; }
.sb-yol { list-style: none; counter-reset: a; display: grid; gap: 1.7mm; margin-top: 1.6mm; } .sb-yol li { counter-increment: a; position: relative; min-height: 5.8mm; padding-left: 8mm; font-size: 9.6pt; line-height: 1.3; font-weight: 600; } .sb-yol li b { font-weight: 900; } .sb-yol li::before { content: counter(a); position: absolute; left: 0; top: .1mm; width: 5.6mm; height: 5.6mm; border-radius: 50%; background: var(--sb); color: var(--sb-y); display: grid; place-items: center; padding-top: .5mm; font-family: var(--baslik); font-weight: 800; font-size: 10pt; line-height: 1; }
.sb-mk { flex: 1 1 auto; min-height: 0; display: flex; flex-direction: column; } .sb-mb { display: flex; align-items: baseline; gap: 3mm; font-size: 9.2pt; font-weight: 700; line-height: 1.25; } .sb-mb .et { flex: none; } .sb-mb b { font-weight: 900; }
.sb-merdiven { flex: 1; min-height: 40mm; display: grid; grid-auto-flow: column; grid-auto-columns: 1fr; gap: 2.4mm; margin-top: 2mm; } .sb-merdiven > div { display: flex; flex-direction: column; gap: .7mm; max-width: 26mm; width: 100%; justify-self: center; } .sb-merdiven i { flex: 1; min-height: 2.6mm; border: .3mm solid var(--sb-k); border-radius: .8mm; background: #fff; font-style: normal; font-size: 7pt; font-weight: 800; line-height: 1; color: var(--gr); display: grid; place-items: center; } .sb-merdiven i.yok { border-color: transparent; background: none; } .sb-merdiven b { font-size: 8.8pt; font-weight: 900; text-align: center; line-height: 1.2; margin-top: .6mm; }
.cz-bas { position: absolute; left: var(--sl); right: var(--sg); top: 12.2mm; height: 6.8mm; display: flex; align-items: baseline; justify-content: space-between; border-bottom: .5mm solid var(--obs); } .cz-bas h2 { font-family: var(--baslik); font-weight: 800; font-size: 13.5pt; line-height: 1; color: var(--sb-k); } .cz-bas span { font-size: 8.6pt; font-weight: 800; color: var(--ko); }
.cz-kap { position: absolute; left: var(--sl); right: var(--sg); top: 21mm; height: 260mm; display: grid; grid-template-columns: repeat(3, 1fr); column-gap: 5mm; } .cz-sutun { min-width: 0; }
.cz-test { font-family: var(--baslik); font-weight: 800; font-size: 10.4pt; line-height: 1.1; background: var(--sb-a); border-radius: 1.4mm; padding: 1.1mm 2mm .6mm; margin-bottom: 1.4mm; display: flow-root; } .cz-test span { font-family: var(--govde); font-size: 8.2pt; font-weight: 800; margin-left: 1.8mm; color: var(--sb-k); }
.cz-nasil { border: .3mm solid var(--sb-k); border-radius: 1.8mm; padding: 1.4mm 2.2mm 1.2mm; margin-bottom: 2.4mm; font-size: 8.4pt; line-height: 1.32; font-weight: 700; color: var(--ko); display: flow-root; } .cz-nasil b { font-weight: 900; color: var(--sb-k); }
.cz { padding-bottom: 1.7mm; } .cz p { font-size: 8.8pt; line-height: 1.32; font-weight: 600; color: #000; } .cz p b { font-weight: 900; } .cz .cz-no { margin-right: 1mm; color: var(--sb-k); } .cz .cz-harf { display: inline-block; min-width: 3.8mm; text-align: center; border: .3mm solid var(--obs); border-radius: 50%; font-size: 7.6pt; line-height: 3.5mm; margin-right: 1.4mm; }
.cz p.cz-cel { font-size: 8.4pt; color: var(--ko); padding-left: 2.2mm; border-left: .5mm solid var(--sb); margin-top: .5mm; } .cz .cz-cel b { margin-right: 1.2mm; color: var(--sb-k); }
.an-kap { position: absolute; left: var(--sl); right: var(--sg); top: 23mm; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); column-gap: 6mm; } .an-sutun { min-width: 0; } .an-unite + .an-unite { margin-top: 5mm; }
.an-unite h3 { height: 9mm; display: flex; align-items: center; background: var(--sb-a); border-radius: 1.6mm; padding: .6mm 2.4mm 0; font-family: var(--baslik); font-weight: 800; font-size: 10.6pt; line-height: 1; white-space: nowrap; overflow: hidden; } .an-unite h3.uzun { font-size: 9pt; white-space: normal; line-height: 1.02; }
.an { height: 9.2mm; display: grid; grid-template-columns: 17mm 1fr; align-items: center; border-bottom: .2mm solid #C4CFD5; padding: .5mm 0 0 1mm; font-size: 9.8pt; line-height: 1; } .an > b { font-weight: 900; font-size: 9.2pt; color: var(--sb-k); white-space: nowrap; } .an span { display: flex; gap: 1.8mm; } .an i { font-style: normal; font-weight: 800; letter-spacing: .08em; }
html.ogretmen .sayfa.sb:not(.sb-acilis)::after { top: 3mm; }
html.ogretmen .sb .sik[data-dogru] { background: none; box-shadow: none; color: var(--ogr); font-weight: 900; letter-spacing: -.035em; } html.ogretmen .sb .sik[data-dogru] > b { background: var(--ogr); border-color: var(--ogr); color: #fff; }
html.fotokopi .sb { --sb: #DADADA; --sb-k: #000; --sb-a: #F1F1F1; --sb-y: #000; } html.fotokopi .sb-nokta i { border-color: #000; }
"""


if __name__ == "__main__":
    if len(sys.argv) < 2 or not os.path.exists(os.path.join(sys.argv[1], "uretec", "unite.json")):
        sys.exit("python3 soru_bankasi.py <soru bankası ünitesinin klasörü> [9.4 B9 …]   yazılmış testlerin cevapsız metnini basar")
    secili = [t for t in oku(os.path.join(sys.argv[1], "uretec"))["testler"] if yazilmis(t) and (len(sys.argv) < 3 or t["kod"] in sys.argv[2:])]
    print("\n\n".join(kor_metin(t) for t in secili) or "Yazılmış test yok (ÖRNEK sorular basılmaz).")
