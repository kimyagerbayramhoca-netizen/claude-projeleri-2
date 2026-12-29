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


def bagla(u):
    """Basılan numarayı şablondaki sıradan verir; {{notlar}} ve {{notlar-stil}} yer tutucularını ekler (u: kur_ortak.Unite)."""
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
    u.yer_tutucu("notlar", lambda: notlar(u))
    u.yer_tutucu("notlar-stil", lambda: f"<style>{STIL}</style>")
    return sira


# ------------------------------------------------------------------ denetim
def aralik(n):
    """[7, 8, 9, 12] → "7–9, 12" """
    o = []
    for x in sorted(n):
        if o and x == o[-1][1] + 1:
            o[-1][1] = x
        else:
            o.append([x, x])
    return ", ".join(str(a) if a == b else f"{a}–{b}" for a, b in o)


def denetle(html):
    """Basılan numaralar 1'den başlayıp atlamadan gidiyor mu; sayfa göndermeleri doğru mu? Sağı solu değişen sayfaları yazar."""
    from dogrula_ortak import kontrol
    if not html:
        return {}
    b, s = basili(html), sayfalar(html)
    no = list(b.values())
    kontrol(f"sayfa düzeni: {len(no)} sayfa, numaralar {no[0]}–{no[-1]} atlamadan", no == list(range(no[0], no[0] + len(no))))
    kendi = [n for n in b if not ek_mi(s[n])]
    kontrol(f"sayfa düzeni: ünitenin kendi {len(kendi)} sayfası eski sırasında", kendi == sorted(kendi))
    donen = [b[n] for n in kendi if (b[n] - n) % 2]
    if donen:
        print(f"     BİLGİ: sağı solu değişen sayfalar (basılan numara) {aralik(donen)}. Karşılıklı durması gereken iki sayfa ayrıldıysa "
              "önlerine bir 3B ya da Notlar sayfası daha ekle.")
    return b


STIL = """
.notlar-sayfa .not-kutu { position: absolute; left: 11mm; right: 11mm; top: 17mm; bottom: 16mm; z-index: 2; }
.notlar-sayfa .not-bas { display: flex; align-items: baseline; gap: 2.4mm; font-family: var(--baslik); font-weight: 800; font-size: 17pt; color: var(--gol-k); }
.notlar-sayfa .not-bas svg { width: 7mm; height: 7mm; align-self: center; color: var(--gol-k); }
.notlar-sayfa .not-bas small { font-family: var(--govde); font-size: 9pt; font-weight: 700; color: var(--soluk); }
.notlar-sayfa svg.not-cizgi { position: absolute; left: 0; top: 14mm; width: 188mm; height: 232mm; }
.notlar-sayfa svg.not-pamuk { position: absolute; right: 0; bottom: 0; width: 24mm; height: 27.4mm; }
"""
