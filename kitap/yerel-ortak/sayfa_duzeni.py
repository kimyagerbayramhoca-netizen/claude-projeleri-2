"""Sayfa düzeni: hazır üniteye araya sayfa ekleme ve Notlar sayfası (ORTAK EK; bütün kitaplar: 9, 10, TYT, AYT).

Araya sayfa girince var olan hiçbir numara elle değişmez. Şablondaki "sN" sayfanın KİMLİĞİDİR ve hep aynı kalır; sayfada basılan
numara ise sayfanın SIRASIDIR. Altbilgi, "s. 12'ye dön" göndermeleri, harita etiketleri ve durak tablosu sıradan hesaplanır.

Kurulum (ünitenin uretec/kur.py dosyası; u kurulduktan hemen sonra, öteki eklerden ÖNCE):
    import sayfa_duzeni
    sayfa_duzeni.bagla(u)            # yalnız bütün sayfaları şablonda olan ünitede; tek tek yazılan ünitede çağrılmaz

Şablon (uretec/sablon.html): yeni sayfa, ünitede kullanılmamış bir numarayla (son numaradan sonrası) istenen yere yazılır:
    <section class="sayfa s2">…</section>                                  1. durak            basılan numara 2
    <section class="sayfa s17">{{zemin}}{{hud|17}}…{{talim|17}}…</section>  1. durağın talimi    3
    <section class="sayfa s3">…</section>                                  2. durak            4  (kimliği 3 kalır)
  Notlar sayfası (sayfa sayısını tamamlar, sağı solu düzeltir); stili {{notlar-stil}}, <head> içine:
    <section class="sayfa s23 notlar-sayfa">{{zemin}}{{hud|23}}{{cini}}{{notlar}}{{alt|23}}</section>
  SAYFA ve SIMDI sözlüklerine (kur.py) yeni kimlikler de yazılır. Akçe vermeyen sayfanın çubuğu, ardından gelen sayfanınkiyle
  aynıdır; noktası (SIMDI) kendi durağınınkidir. Çubuk ya da nokta geri giderse kurulum uyarır.

Json dosyalarındaki numaralar da kimliktir: talim.json {"17": {"anlatim": 2, …}}, mini_sinav.json "sayfalar": {"24": […], "25": […]}.

Denetim (uretec/dogrula.py): ünitenin kendi sayımları ek sayfaları görmesin diye sayfa metni eksiz okunur:
    html = sayfa_duzeni.eksiz(sayfa_oku(__file__))          # ünitenin kendi satırı; SABLON okunuyorsa o da: eksiz(SABLON)
    …
    ek_html = sayfa_oku(__file__); sayfa_duzeni.denetle(ek_html); talim.denetle(__file__, ek_html) …
  meta.json "sayfa_sayisi" ünitenin kendi sayfa sayısıdır, ek sayfalarla değişmez (kitabı birleştiren betik PDF'ten sayar).
"""
import html as _html
import os
import re

SAYFA = re.compile(r'<section class="sayfa s(\d+)\b[^"]*"[^>]*>.*?</section>', re.S)
EK = ('class="ic talim', 'class="ic uc-ic"', "cark-sayfa", "notlar-sayfa")      # talim ve mini sınav · 3B · çark · notlar


# ------------------------------------------------------------------ sayfa metni
def sayfalar(html):
    """{kimlik: sayfanın HTML'i}, basıldıkları sırayla."""
    return {int(m.group(1)): m.group(0) for m in SAYFA.finditer(html or "")}


def basili(html):
    """{kimlik: altbilgide basılan numara}. Sayfada olmayan kimlik için .get(n, n) kullan."""
    o = {}
    for n, s in sayfalar(html).items():
        m = re.search(r'<footer class="alt.*?<span class="no">.*?<b>(\d+)</b>', s, re.S)
        o[n] = int(m.group(1)) if m else n
    return o


def ad(html, no):
    """Denetim iletilerinde sayfanın adı: "s.5"; json'daki kimliği başkaysa "s.5 (kimlik 17)"."""
    b = basili(html).get(int(no), int(no))
    return f"s.{b}" if b == int(no) else f"s.{b} (kimlik {no})"


def komsu(html, no, adim=1):
    """Basılan numarası `no`nunkinden `adim` sonra (−1: önce) olan sayfanın HTML'i; yoksa ""."""
    b = basili(html)
    return next((s for n, s in sayfalar(html).items() if b[n] == b.get(int(no), int(no)) + adim), "")


def ek_mi(sayfa):
    """Bu modüllerden gelen bir sayfa mı? (hem unite.html hem sablon.html sayfasını tanır)"""
    return any(x in sayfa for x in EK) or bool(re.search(r"\{\{(talim|uc-sayfa|mini-sinav|cark-on|cark-arka|notlar)[|}]", sayfa))


def eksiz(html):
    """Ek sayfaları (talim, 3B, mini sınav, çark, notlar) çıkarılmış metin: ünitenin kendi sayımları için."""
    return SAYFA.sub(lambda m: "" if ek_mi(m.group(0)) else m.group(0), html) if html else html


_BLOK = re.compile(r"<(?:br|/p|/div|/li|/td|/th|/h\d|/tr|/text|/b|/small)\b[^>]*>")


def sade(metin):
    """Karşılaştırma için düz metin: etiketsiz, tek boşluklu, küçük harfli (Türkçe İ/I)."""
    metin = _html.unescape(re.sub(r"<[^>]+>", "", _BLOK.sub(" ", metin)))
    return re.sub(r"\s+", " ", metin.replace("İ", "i").replace("I", "ı").lower()).replace(" ,", ",").replace(" .", ".").strip()


def geciyor(html, no, alinti):
    """`no` kimlikli sayfada bu cümle ya da sözcük öbeği geçiyor mu?"""
    return sade(alinti) in sade(sayfalar(html).get(int(no), ""))


# ------------------------------------------------------------------ bağlama
def notlar(u):
    """Çizgili Notlar sayfası (kitap çerçevesindekiyle aynı çizim)."""
    satir = "".join(f'<path d="M0 {i * 8.6:.1f} H188" stroke="#BFD3D8" stroke-width=".3"/>' for i in range(1, 27))
    return (f'<div class="not-kutu"><div class="not-bas">{u.yt["ikon"]("kitap")}Notlar <small>Yolda aklına gelenler, sorular, kendi örneklerin</small></div>'
            f'<svg class="not-cizgi" viewBox="0 0 188 232" preserveAspectRatio="none">{satir}</svg>'
            '<svg class="not-pamuk" viewBox="0 0 140 160"><use href="#pamuk-kitap"/></svg></div>')


NOKTA = {"d": 2.6, "hul": 2.6, "yan": 2.2, "kale": 3.4}                       # üst şeritteki işaretlerin eni (mm); araları 1,25


def serit(u):
    """Üst şerit: uzun yer adında ("Pamukkale–Afyon yolu · 6. durak · Afyon çarşısı") akçe kutusu ve çubuğu sayfanın sağından taşıp
    kesiliyordu. Sığmayan sayfada rota adı yazılmaz, yer adı kalır. bagla(u) çağırır; tek tek yazılan ünitede serit(u) yalnız çağrılır."""
    from cizim.katla import genislik
    from kur_ortak import tr_buyuk
    with open(os.path.join(u.uretec, "sablon.html"), encoding="utf-8") as fp:
        s = fp.read()
    kural = lambda kalip, yoksa: float((re.search(kalip, s) or [0, yoksa])[1])                    # ünitenin stili çubuğu ya da araları daraltmış olabilir
    cubuk, ara = kural(r"\.hud \.akce \.bar \{[^}]*?width: ([\d.]+)mm", 16), kural(r"\.hud \{[^}]*?gap: ([\d.]+)mm", 4)
    en = lambda x, boy, font, aralik: genislik(tr_buyuk(x), boy, font) + len(x) * aralik * boy
    pt = 25.4 / 72
    logo, akce = 6.6 + en(u.sinif_adi, 9.6 * pt, "baloo", .02), 38.0 + cubuk
    nokta = sum(NOKTA[t] for t in u.hud_noktalar) + 1.25 * (len(u.hud_noktalar) - 1)
    bos = 188 - 3 * ara - logo - nokta - akce + 7                               # sağdaki 11 mm'lik payın 7'si kullanılabilir: kesime 4 mm kalır
    asil, rota = u.hud, f"{u.hud_rota} · "

    def hud(no, tur=""):
        h = asil(no, tur)
        m = re.search(r'<span class="yer">(.*?)</span><span class="noktalar">', h)
        if tur or not m or en(_html.unescape(re.sub(r"<[^>]+>", "", m.group(1))), 7.6 * pt, "nunito9", .07) <= bos:
            return h
        return h.replace(f'<span class="yer">{rota}', '<span class="yer">', 1)

    u.yer_tutucu("hud", hud)


def bagla(u):
    """Basılan numarayı şablondaki sıradan verir, üst şeridi sığdırır; {{notlar}} ve {{notlar-stil}} yer tutucularını ekler (u: kur_ortak.Unite)."""
    with open(os.path.join(u.uretec, "sablon.html"), encoding="utf-8") as fp:
        kimlik = [int(n) for n in re.findall(r'<section class="sayfa s(\d+)\b', fp.read())]
    iki = sorted({n for n in kimlik if kimlik.count(n) > 1})
    if iki:
        raise ValueError(f"sablon.html: aynı kimlik iki sayfada {iki}; yeni sayfaya kullanılmamış bir numara ver (sıradaki: s{max(kimlik) + 1})")
    kunyesiz = [n for n in kimlik if n not in u.sayfa_kunye]
    if kunyesiz:
        raise KeyError(f"kur.py SAYFA sözlüğünde yok: {kunyesiz}; her yeni sayfanın üst şerit yazısı, altbilgisi ve akçe çubuğu yazılır")
    sira = {n: i for i, n in enumerate(kimlik, 1)}

    def sayfa_no(n):
        if int(n) not in sira:
            raise KeyError(f"s.{n} şablonda yok (gönderme {{{{sayfa|{n}}}}} ya da meta.json durağı); var olan kimlikler: {kimlik}")
        return sira[int(n)] + u.baslangic - 1

    u.sayfa_no = sayfa_no
    for ad, deger in (("akçe çubuğu", {n: u.sayfa_kunye[n][2] for n in kimlik}), ("ilerleme noktası (SIMDI)", {n: u.simdi.get(n, -1) for n in kimlik})):
        for a, b in zip(kimlik, kimlik[1:]):
            if deger[b] < deger[a] and (ad[0] == "a" or deger[b] >= 0):
                u._uyar(f"{ad} geri gidiyor: s{a} {deger[a]} → s{b} {deger[b]} (kur.py)")
    serit(u)
    u.yer_tutucu("notlar", lambda: notlar(u))
    u.yer_tutucu("notlar-stil", lambda: f"<style>{STIL}</style>")
    return sira


# ------------------------------------------------------------------ denetim
def _metinler(v):
    """json verisindeki bütün metinler."""
    if isinstance(v, str):
        yield v
    for x in v.values() if isinstance(v, dict) else v if isinstance(v, list) else ():
        yield from _metinler(x)


def taslak_mi(ad, v, kontrol):
    """ek_kur.py örnek soruları "taslak": true ile yazar, her örnek metinde ÖRNEK sözü geçer. İkisinden biri durdukça denetim hata
    verir: örnek soru, başlık ya da kutu basılamaz."""
    if v.get("taslak"):
        return kontrol(f"{ad}: sorular hâlâ ÖRNEK; kendi sorularını yaz, sonra json'daki \"taslak\" satırını sil", False)
    kalan = [re.sub(r"<[^>]+>", "", m) for m in _metinler(v) if "ÖRNEK" in m]
    if kalan:
        kontrol(f"{ad}: {len(kalan)} yerde ÖRNEK yazı kalmış; ilki “{kalan[0][:44]}”", False)


def _yer(sayfa):
    """Üst şeritteki yer adı, "1/2" gibi bölüm yazısı olmadan: aynı yerdeki iki sayfa birlikte okunur."""
    m = re.search(r'<span class="yer">(.*?)</span>', sayfa, re.S)
    return re.sub(r"[ ·]*\d/\d", "", sade(m.group(1))) if m else sayfa


def denetle(html):
    """Basılan numaralar atlamadan gidiyor mu; katlanan sayfaların arkası yerinde mi? Karşı karşıya olup ayrılan sayfaları yazar."""
    from dogrula_ortak import kontrol
    if not html:
        return {}
    b, s = basili(html), sayfalar(html)
    no = list(b.values())
    kontrol(f"sayfa düzeni: {len(no)} sayfa, numaralar {no[0]}–{no[-1]} atlamadan", no == list(range(no[0], no[0] + len(no))))
    kimlik = list(b)
    for i, n in enumerate(kimlik):                    # katlanan yaprak: ön yüz sağ (tek) sayfa, arka yüz hemen ardındaki sayfa
        ard = s[kimlik[i + 1]] if i + 1 < len(kimlik) else ""
        if "kose-on-alt" in s[n]:
            kontrol(f"sayfa düzeni: s.{b[n]} köşesi katlanıyor; sağ sayfada, arkasında cevap köşesi var", b[n] % 2 == 1 and "kose-arka-alt" in ard)
        if "kat-alt" in s[n]:
            kontrol(f"sayfa düzeni: s.{b[n]} kat sayfası; sağ sayfada, arkasında kendi sayfası var", b[n] % 2 == 1 and kimlik[i + 1:i + 2] == [n + 1])
    kendi = [n for n in kimlik if not ek_mi(s[n])]
    if kendi != sorted(kendi):
        print(f"     BİLGİ: ünitenin kendi sayfalarından bazıları yer değiştirmiş (şablondaki sıra: {', '.join(f's{n}' for n in kendi)}).")
    ayri = [f"s.{b[n]} ve s.{b[m]}" for n, m in zip(kimlik, kimlik[1:])
            if m == n + 1 and n % 2 == 0 and b[n] % 2 and n in kendi and m in kendi and _yer(s[n]) == _yer(s[m])]
    if ayri:
        print(f"     BİLGİ: birlikte okunan iki sayfa eskiden karşı karşıyaydı, şimdi sayfa çevirmek gerekiyor: {', '.join(ayri)}. "
              "Önlerine tek bir sayfa ekle ya da araya giren tek sayfayı ünitenin sonuna al.")
    return b


STIL = """
.notlar-sayfa .not-kutu { position: absolute; left: 11mm; right: 11mm; top: 17mm; bottom: 16mm; z-index: 2; }
.notlar-sayfa .not-bas { display: flex; align-items: baseline; gap: 2.4mm; font-family: var(--baslik); font-weight: 800; font-size: 17pt; color: var(--gol-k); }
.notlar-sayfa .not-bas svg { width: 7mm; height: 7mm; align-self: center; color: var(--gol-k); }
.notlar-sayfa .not-bas small { font-family: var(--govde); font-size: 9pt; font-weight: 700; color: var(--soluk); }
.notlar-sayfa svg.not-cizgi { position: absolute; left: 0; top: 14mm; width: 188mm; height: 232mm; }
.notlar-sayfa svg.not-pamuk { position: absolute; right: 0; bottom: 0; width: 24mm; height: 27.4mm; }
"""
