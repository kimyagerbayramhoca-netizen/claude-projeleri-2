# -*- coding: utf-8 -*-
"""Mukabele: kaynak defterindeki her Arapça alıntı, linkindeki Şâmile sayfasıyla harf harf karşılaştırılır.

Defterin öbür denetimi (ik/defter.py) kayıt tam mı diye bakar; bu, kayıt doğru mu diye bakar:

  ✓  alıntının her parçası bağlanan sayfada tam kelimelerle ve aynı harflerle var; yazılan cilt ve sayfa da tutuyor
  ✗  alıntının bir kelimesi ya da sayısı sayfadakinden başka (fark gösterilir), sözü müellif değil muhakkik söylüyor
     (dipnotta), söz bağlanmamış komşu sayfada, cilt ya da sayfa başka, bağlantı ölü
  ?  hükmü insana kalan: yazım, hareke ya da saygı ifadesi farkı; sözün hemen önünde kalan olumsuzluk, hemen ardındaki
     istisna ya da şart (komşu sayfada olsa da); yarım kelime; yerini göstermeyecek kadar kısa alıntı ya da parça; yerin
     okunamayan ya da alıntısı olmayan kısmı; dizgi hatası düzeltmesinin yazılmamış dayanağı; Şâmile'dekine benzemeyen ad
  –  bakılamadı: sayfa açılamadı ya da kaynak Şâmile'de değil. Geçti sayılmaz.

Noktalama, boşluk, dipnot rakamı ve [sûre: âyet] karşılaştırmada sayılmaz; hareke ancak iki tarafta da yazılıysa. "…" atlanan yeri
gösterir. Alıntının içindeki Türkçe köşeli not ([neşirde böyle; …]) alıntıdan sayılmaz.

Kaydın iki alanı burada okunur:

    dizgi_hatasi: "الفررع = الفروع"      # Şâmile'nin dizgi hatası = doğrusu; birden çoksa liste. Yazı sayfada bir kez geçmeli.
    denetim: "basılı nüshada s. 253, Şâmile'de 231"   # farkın açıklaması; düzeltmenin dayanağı; Şâmile dışı kaynağın nasıl doğrulandığı

`denetim` notu bir bulguyu ancak onu anıyorsa kapatır: kelime farkında kelimeyi, yer farkında yeri ("s. 231", "II. cilt",
"nr. 8"). Metindeki kelime ve sayı farkını, dipnottaki sözü ve bağlanmamış sayfayı hiçbir not kapatmaz.

Kitapta basılan Arapça da sınanır: kutunun sözü, altında yazılan eserin ve yerin defterde kayıtlı sayfasında aranır; satır içindeki
ibareler defterin bütün sayfalarında.

Bu denetim yalnız sözün orada olduğunu gösterir. Tercümenin doğruluğuna, sözün bağlamına ve kime ait olduğuna bakmaz.
Metin ik/esle.py'de eşleştirilir, kaynağın yazılışı ik/atif.py'de okunur, sayfalar ik/samile.py'de indirilir.
"""
import math
import re
import time
import unicodedata
from collections import Counter
from dataclasses import dataclass, field
from difflib import SequenceMatcher
from pathlib import Path
from typing import NamedTuple

from .atif import anilanlar, atif_coz, roma_yaz, yer_anahtari, yer_coz, yer_yaz
from .ayet import AR_RAKAM
from .defter import DEFTER_ADI, HARFITARIF, _tr, anahtar, defter_oku
from .esle import (GECIS_F, SAYGILI, SINIR, YINELEME_F, Metin, ayri_cumle, bul, cevre, esler, fark_yaz, gevsek, hizala,
                   ince_farklar, kelimeler, kirp, ortasindan, parcalar, sade, sayi_farki, ust_numara)
from .kaynak import arapca_mi
from .samile import ARALIK, Depo, Sayfa, SamileHatasi, adres, adresler
from .satir import AR, AR_IBARE
from .veri import SAYGI

KESIN, IPUCU, YOK, TAMAM = "✗", "?", "–", "✓"
AZ_BENZER = 0.5   # alıntının yarısı bile sayfada bulunamıyorsa bağlantı ya da alıntı yanlıştır; kelime farkı sayılmaz


# ---------------------------------------------------------------- bulgular ve defterdeki açıklamaları

class Bulgu(NamedTuple):
    isaret: str
    metin: str            # " → " ardında ne yapılacağı yazar; bulgu kapanınca o kısım düşer
    anahtar: tuple = ()   # her kümesinden biri denetim notunda geçerse bulgu kapanır; boşsa hiçbir not kapatmaz


@dataclass
class Sonuc:
    """Defterdeki bir kaydın ya da kitapta basılan bir kutunun denetimi"""
    ad: str
    parca: int
    linkler: list = field(default_factory=list)
    bulgular: list = field(default_factory=list)
    eser: tuple = ()          # (defterdeki ad, Şâmile'deki ad, kitap numarası)
    kabul: str = ""           # bir farkı açıklayan ya da Şâmile dışı kaynağın nasıl doğrulandığını söyleyen not
    defterle: bool = False    # kutu yalnız defterdeki alıntıyla karşılaştırıldı: kaynağı Şâmile'de değil

    @property
    def durum(self):
        return next((i for i in (KESIN, YOK, IPUCU) if any(b.isaret == i for b in self.bulgular)), TAMAM)


def _kokler(soz):
    """Sözün notta aranacak kelimeleri. Baştaki و ve ف atılır; saygı ifadesi bir bütündür."""
    return tuple(SAYGILI + gevsek(k.yazi) if k.harf == SAYGILI else re.sub("^[وف](?=.)", "", sade(k.yazi)) for k in kelimeler(soz))


def _adindan(eser):
    """Eser adının notta aranacak kelimeleri; في, من gibi kısa kelimeler ad yerine geçmez."""
    return tuple(k for k in _kokler(eser) if len(k) > 2)


def acikla(bulgular, notu):
    """Kaydın denetim notu, andığı bulguları kapatır → (bulgular, bir şeyi kapattıysa not). Anahtar türleri: Arapça kelime ("المذهب"),
    cilt "c2", sayfa "s45", numara "n8", başka sayı "73", Şâmile sayfası "7/10", kişi adı "ad:serahsi"."""
    if not notu:
        return bulgular, ""
    anilan = {*_kokler(notu), *anilanlar(notu), *(f"{k}/{n}" for k, n in adresler(notu)), *("ad:" + x for x in re.findall(r"[^\W\d_]+", _tr(notu)))}
    saygi = [x for x in anilan if x[:1] == SAYGILI]
    gecer = lambda x: x in anilan or any(x.startswith(y) or y.startswith(x) for y in saygi)  # noqa: E731
    out, kapandi = [], ""
    for b in bulgular:
        if b.anahtar and all(any(map(gecer, secenek)) for secenek in b.anahtar):
            b, kapandi = Bulgu(TAMAM, b.metin.partition(" → ")[0]), notu
        elif b.anahtar:
            b = b._replace(metin=b.metin + " (denetim notu bunu anmıyor)")
        out.append(b)
    return out, kapandi


# ---------------------------------------------------------------- yer (cilt, sayfa, hadis numarası)

def _icinde(n, araliklar):
    return n is not None and any(a <= n <= b for a, b in araliklar)


def _sayfada(cilt, n, sayfalar):
    """Basılı sayfa, verilen [(cilt, aralıklar)] yerlerinden birinde mi? İki yandan birinde cilt yoksa yalnız sayfaya bakılır."""
    return any(_icinde(n, a) and (None in (c, cilt) or c == cilt) for c, a in sayfalar)


def _uclari(araliklar):
    return sorted({n for a in araliklar for n in a})


def _tutan(m, sayfalar, numaralar):
    """→ metindeki bir yer, yazılan sayfada (sayfa yazılmamışsa yazılan numaranın altında) mı diyen işlev"""
    def tutar(yer):
        s, n = m.nerede(yer)
        return _sayfada(s.cilt, n, sayfalar) if sayfalar else _icinde(ust_numara(m, yer), numaralar)
    return tutar


def _degen(m, yerler, kitaplar):
    """Bulunan parçaların bu kitaplarda değdiği yerler → (basılı sayfalar [(cilt, [(ilk, son)])], üstlerindeki numaralar [(ilk, son)])"""
    sayfalar, numaralar = [], []
    for y in yerler:
        (s, a), (_, b) = m.nerede(y.bas), m.nerede(y.son)
        if s.kitap in kitaplar:
            sayfalar += [(s.cilt, [(a, b)])] if a and b else []
            ust = [n for n in (ust_numara(m, y.bas), ust_numara(m, y.son)) if n]
            numaralar += [(ust[0], ust[-1])] if ust else []
    return sayfalar, numaralar


def yer_denetle(yer, m, yerler, kitap):
    """Kayıttaki yer, sözün Şâmile'deki yeri mi? yerler: alıntının bulunan parçaları; kitap: yerin ait olduğu neşir. → [Bulgu]"""
    cilt, araliklar, numaralar, kalan = yer_coz(yer)
    out, uclar = [], [m.nerede(p) for y in yerler for p in (y.bas, y.son)]   # parçaların başı ve sonu: (Sayfa, basılı no)
    for s, n in {s.url: (s, n) for s, n in uclar if s.kitap != kitap}.values():
        out.append(Bulgu(IPUCU, f"alıntının bir kısmı başka neşirden: {s.eser}, {yer_yaz(s.cilt, n)} ({s.url})", ((f"s{n}", *_adindan(s.eser)),)))
    if kalan and (araliklar or numaralar):  # ikinci yer ayrı kayıt ister
        out.append(Bulgu(IPUCU, f"yerin «{kalan}» kısmı sınanmadı", yer_anahtari(kalan)))
    sayfalar, ustteki = _degen(m, yerler, {kitap})
    if numaralar and yerler:
        gorulen = _uclari(ustteki)
        ustunde = f" (üstündeki numara: {', '.join(map(str, gorulen))})" if gorulen else ""
        for n in _uclari(numaralar):
            if not _icinde(n, ustteki):
                out.append(Bulgu(IPUCU, f"{n} numarası sözün üstünde görünmüyor{ustunde}", (tuple(f"n{x}" for x in gorulen or [n]),)))
        dis = [n for n in gorulen if not _icinde(n, numaralar)]
        if dis and len(dis) < len(gorulen):
            out.append(Bulgu(IPUCU, f"alıntının bir kısmı başka numaranın altında: {', '.join(map(str, dis))}", (tuple(f"n{x}" for x in dis),)))
    if numaralar and not araliklar:
        return out
    asil = [s for s in m.sayfalar if s.kitap == kitap]
    hepsi = sorted({(s.cilt, n) for s, n in uclar if s.kitap == kitap} if yerler else {(s.cilt, s.basili) for s in asil}, key=lambda x: (x[0] or 0, x[1] or 0))
    no = lambda liste: (tuple(f"s{n}" for _, n in liste),)  # noqa: E731
    if not araliklar:
        return out + [Bulgu(IPUCU, "yer sayfa numarası olarak okunamadı: söz Şâmile'de " + "; ".join(yer_yaz(*x) for x in hepsi), no(hepsi))]
    ciltler = sorted({s.cilt for s in asil if s.cilt})
    ciltleri, cno = ", ".join(map(roma_yaz, ciltler)), (tuple(f"c{c}" for c in ciltler or [cilt]),)
    if cilt and not ciltler:
        out.append(Bulgu(IPUCU, "cilt sınanamadı: Şâmile'de cilt numarası yok", cno))
    elif cilt and cilt not in ciltler:
        out.append(Bulgu(KESIN, f"cilt uymuyor: kayıtta {roma_yaz(cilt)}, Şâmile'de {ciltleri}", cno))
    elif not cilt and ciltler and ciltler[-1] > 1:  # tek ciltlik kitapta da «ج1» yazabilir
        out.append(Bulgu(IPUCU, f"cilt yazılmamış (Şâmile'de {ciltleri}. cilt)", cno))
    if any(n is None for _, n in hepsi):
        return out + [Bulgu(IPUCU, "basılı sayfa numarası Şâmile'de yok: sayfa sınanamadı", (tuple(f"s{n}" for n in _uclari(araliklar)),))]
    yaz = lambda liste: "; ".join(yer_yaz(*x) for x in liste) if len(ciltler) > 1 else "s. " + ", ".join(str(n) for _, n in liste)  # noqa: E731
    cilt = cilt if cilt in ciltler else None
    dis = [x for x in hepsi if not _sayfada(*x, [(cilt, araliklar)])]
    if dis and len(dis) == len(hepsi):
        return out + [Bulgu(KESIN, f"sayfa uymuyor: {'alıntı' if yerler else 'bağlantı'} {yaz(dis)}, kayıtta {yer}", no(dis))]
    if dis:
        out.append(Bulgu(IPUCU, f"alıntının bir kısmı başka sayfada: {yaz(dis)} (kayıtta {yer})", no(dis)))
    if yerler and (bos := [n for n in _uclari(araliklar) if not _sayfada(cilt, n, sayfalar)]):
        out.append(Bulgu(IPUCU, f"s. {', '.join(map(str, bos))} için alıntı yok" + (f" (alıntı {yaz(hepsi)})" if hepsi else ""), tuple((f"s{n}",) for n in bos)))
    return out


# ---------------------------------------------------------------- alıntının parçaları

def parcalari_ara(par, m, tutar, depo=None, sirali=False, soyleyen=None):
    """Alıntının parçalarını sayfada arar → (bulunan yerler, bulgular). tutar(yer): orası yazılan sayfa mı; söz birkaç yerde
    geçiyorsa o seçilir. depo: verilirse bağlanmamış komşu sayfaya da bakılır. sirali: parçalar sayfadaki sırada olmalı (basılan
    alıntıda "A … B", B'nin A'dan sonra geldiğini söyler; defterde ise parçalar kitapta kullanıldıkları sırayla durabilir)."""
    bulunan, bulgu, once, sirasiz = [], [], -1, False   # bulunan: her parça için (Yer ya da None, farkları, eşleşen kelimeler)
    for p in par:
        y, fark, cift = bul(p, m, lambda y: (not tutar(y.bas), y.bas <= once)), None, None
        if y:
            cift = esler(p, m, y)
            fark = ince_farklar(cift)
        elif (fark := hizala(p, m)) and _adi_konur(fark):
            y, cift, fark = fark.yer, fark.esler, fark.farklar + ince_farklar(fark.esler)
        bulunan.append((y, fark, cift))
        if y:
            sirasiz |= y.bas <= once
            once = y.son
    yerler = [y for y, *_ in bulunan]
    for i, (p, (y, fark, cift)) in enumerate(zip(par, bulunan)):
        hangi = f"{i + 1}. parça: " if len(par) > 1 else ""
        if y:
            bunun = [*_farklar(fark), *_sayilar(p, m, cift), *_uclar(m, y, list(filter(None, yerler)), depo, soyleyen)]
            if len(kelimeler(p)) <= 2 and ayri_cumle(m, y, list(filter(None, yerler[:i] + yerler[i + 1:]))):
                bunun.append(Bulgu(IPUCU, f"«{p}» iki kelimeyi geçmiyor, alıntının öbür parçalarından ayrı cümlede: başka bir sözden olabilir",
                                   tuple((x,) for x in _kokler(p))))
        else:
            bunun = [Bulgu(KESIN, _bulunamadi(p, m, fark, depo))]
        bulgu += [b._replace(metin=hangi + b.metin) for b in bunun]
    if sirasiz and sirali:
        bulgu.append(Bulgu(IPUCU, "alıntının parçaları sayfadakinden başka sırada"))
    return list(filter(None, yerler)), bulgu


def _adi_konur(h):
    """Her farkın türü belli (yazım, saygı ifadesi, …): söz değişmemiş."""
    return all(f.tur for f in h.farklar)


def _farklar(farklar):
    """Türü belli farklar → her türden bir Bulgu"""
    for tur in dict.fromkeys(f.tur for f in farklar):
        bunlar = [f for f in farklar if f.tur == tur]
        ne = "، ".join(f"«{kirp(f.sayfada)}»" for f in bunlar) if tur in (YINELEME_F, GECIS_F) else fark_yaz(bunlar)
        yield Bulgu(IPUCU, f"{tur}: {ne}" + " (alıntıda yeri … ile gösterilmeli)" * (tur == GECIS_F),
                    () if tur == GECIS_F else tuple(_kokler(" ".join(k.yazi for k in f.sozde + f.sayfada)) for f in bunlar))


def _sayilar(p, m, cift):
    eksik, fazla = sayi_farki(p, m, cift)
    if eksik:
        yield Bulgu(KESIN, f"alıntıdaki sayı sayfanın bu yerinde yok: {', '.join(eksik)}" + f" (sayfada {', '.join(fazla)})" * bool(fazla))
    elif fazla:
        yield Bulgu(IPUCU, f"sayfadaki sayı alıntıda yok: {', '.join(fazla)}", tuple((n,) for n in fazla))


def _uclar(m, y, yerler, depo, soyleyen):
    """Sözün iki ucu: yarım kelime, hemen önündeki olumsuzluk, hemen ardındaki istisna ya da şart. Söz sayfanın ilk ya da son
    kelimesine değiyorsa bağlanmamış komşu sayfaya bakılır."""
    if yarim := ortasindan(m, y):
        yield Bulgu(IPUCU, "alıntı kelimenin ortasından kesiliyor; sayfada " + "، ".join(f"«{k}»" for k in yarim), tuple(map(_kokler, yarim)))
    komsu = ["", ""]
    for i, a in enumerate(m.acik_uclar(y) if depo else ()):
        try:
            komsu[i] = depo.getir(*a).govde if a else ""
        except SamileHatasi as e:
            if not e.yok:  # öyle bir sayfa yoksa kitap orada başlıyor ya da bitiyordur
                yield Bulgu(IPUCU, f"söz sayfanın {('ilk', 'son')[i]} kelimesine değiyor, {('önceki', 'sonraki')[i]} sayfaya bakılamadı: "
                                   f"shamela.ws/book/{a[0]}/{a[1]}: {e}", ((f"{a[0]}/{a[1]}",),))
    onde, ardinda = cevre(m, y, yerler, *komsu)
    if onde and not (soyleyen and sade(onde).endswith("قيل")):
        yield Bulgu(IPUCU, f"sözün hemen önünde «{onde}» var" + " (önceki sayfanın sonunda)" * bool(komsu[0]), (_kokler(onde),))
    if ardinda:
        yield Bulgu(IPUCU, f"söz «{ardinda}» diye sürüyor" + " (sonraki sayfada)" * bool(komsu[1]), (_kokler(ardinda)[:1],))


def _bulunamadi(p, m, h, depo):
    """Sayfanın metninde olmayan söz için açıklama: dipnotta mı, komşu sayfada mı, kelimesi mi değişmiş?"""
    soz = f"«{kirp(kelimeler(p))}»"
    if bul(p, Metin(m.sayfalar, "hamis")):
        return f"söz müellifin metninde değil, muhakkikin dipnotunda: {soz}"
    bagli = {(s.kitap, s.no) for s in m.sayfalar}
    for kitap, no, yon in [(k, n + d, d) for k, n in bagli for d in (1, -1) if n + d > 0 and (k, n + d) not in bagli] if depo else ():
        try:
            ek = depo.getir(kitap, no)
        except SamileHatasi:
            continue
        genis = Metin([*m.sayfalar, ek])
        if (yeni := hizala(p, genis)) and _adi_konur(yeni) and all(f.tur != GECIS_F for f in yeni.farklar):
            yazi = "sonraki" if yon > 0 else "önceki"
            return f"söz {yazi} sayfaya taşıyor ya da orada: {yer_yaz(ek.cilt, ek.basili)} ({ek.url}) linke eklenmeli: {soz}"
    return "sayfada aynen yok: " + fark_yaz(h.farklar) if h and h.oran >= AZ_BENZER else f"sayfada yok, benzeri de yok: {soz}"


# ---------------------------------------------------------------- eser adı

_SES = {h: g[0] for g in "bpب tdتدطض sثسص şش cçجچ hحخه zذزظ rر fف kqقك gğغ lل mم nن".split() for h in g}
_EK_KELIME = {"el", "es", "eş", "en", "er", "et", "ed", "ez", "ve", "fi", "fî", "ila", "ilâ", "ala", "alâ", "an", "min", "li", "bi"}


def _iskeletler(ad):
    """Eser adındaki kelimelerin ünsüzleri; iki alfabede de aynı çıkar: Milel ve الملل → ml, Keşf ve كشف → kşf. Ünlüler, v ve y düşer, çift
    ünsüz teke iner. ة okunmayabilir (sîre, sîretü), ض ise d ya da z olur (kadı, Riyâz): ikisi de denenir."""
    s = re.sub(r"['’‘ʿʾ](?:[lnsştdrz][-–])?", lambda m: " " * (len(m[0]) > 1), str(ad).replace("İ", "i").replace("I", "ı").lower())
    k = [w for w in re.findall(r"[^\W\d_]+", s) if w not in _EK_KELIME and not sade(w)]
    for w in (re.sub("^(?:[وفبك]?ال|و?لل)(?=..)", "", sade(x.yazi)) for x in kelimeler(s) if len(sade(x.yazi)) > 1):  # tek harf (ط، ت) neşri gösterir
        k += [w, w.replace("ة", "ت"), w.replace("ض", "ز")]
    ses = lambda h: _SES.get(h) or _SES.get(unicodedata.normalize("NFD", h)[0], "")  # noqa: E731
    return {i for w in k if (i := re.sub(r"(.)\1+", r"\1", "".join(map(ses, w))))}


COK_GECEN = _iskeletler("kitâb usûl fıkh şerh muhtasar tefsîr kur'ân")


def ad_benzer(ad, arapca):
    """Defterdeki eser adı Şâmile'deki adı andırıyor mu: ayırt edici bir kelimesi ortak mı?"""
    a = _iskeletler(ad)
    a = {x for x in a if len(x) > 1 and x not in COK_GECEN} or a  # tek ünsüzlü ad (el-Ümm) ve bu kelimeler ancak başkası yoksa sayılır
    return any(SequenceMatcher(None, x, z).ratio() >= 0.85 for x in a for z in _iskeletler(arapca))


# ---------------------------------------------------------------- bir kayıt

def kayit_adi(r):
    return ", ".join(str(r[a]) for a in ("yazar", "eser", "yer") if r.get(a))


def notu(r):
    return str(r.get("denetim") or "").strip()


def linkler(r):
    """link alanı bir bağlantı, liste ya da virgülle ayrılmış birkaç bağlantı olabilir."""
    x = r.get("link")
    return [y for z in (x if isinstance(x, list) else [x]) for y in re.split(r"[\s,;]+(?=https?:)", str(z or "").strip()) if y]


def adresli(r):
    """Kaydın Şâmile'deki sayfaları: [(kitap, sayfa)]"""
    return [a for x in linkler(r) for a in adresler(x) if a[1]]


def duzeltmeler(r):
    """dizgi_hatasi alanı → ([(yanlış, doğru)], okunamayan yazılar)"""
    x = r.get("dizgi_hatasi") or []
    cift, bozuk = [], []
    for y in re.split(r"[;؛\n]", x) if isinstance(x, str) else x if isinstance(x, list) else [x]:
        a, _, b = (z.strip() for z in str(y).partition("="))
        if sade(a) and sade(b) and "=" not in b:
            cift.append((a, b))
        elif str(y).strip():
            bozuk.append(str(y).strip())
    return cift, bozuk


def _duzeltme_bulgulari(cift, bozuk, gecen):
    """gecen: her yanlış yazının bağlanan sayfalarda kaç kez geçtiği. Düzeltme sözü değiştirebilir: dayanağı notta yazılmalı."""
    for y in bozuk:
        yield Bulgu(IPUCU, f"dizgi_hatasi okunamadı (yanlış = doğru): «{y[:40]}»")
    for (y, d), n in zip(cift, gecen):
        if n == 1:
            a, b = set(_kokler(y)), set(_kokler(d))
            yield Bulgu(IPUCU, f"sayfada «{y}» yazılı, «{d}» diye okundu → nereye bakılarak düzeltildiği denetim notuna yazılmalı", (tuple(a ^ b or a),))
        else:
            yield Bulgu(IPUCU, f"dizgi_hatasi: «{y}» sayfada " + (f"{n} yerde geçiyor, hangisi olduğu komşu kelimesiyle yazılmalı" if n else "yok, düzeltme boşta"))


def sayfalari(r, depo):
    """Kaydın Şâmile sayfaları, dizgi hataları düzeltilmiş; biri bile açılamadıysa []"""
    try:
        x = [depo.getir(*a) for a in adresli(r)]
    except SamileHatasi:
        return []
    cift = duzeltmeler(r)[0]
    return Metin(x, duzelt=cift).sayfalar if cift else x


def birlesik(kayitlar, depo):
    """Kayıtların Şâmile sayfaları, her biri bir kez; bir kayıtta dizgi hatası düzeltilmişse o hâliyle"""
    out = {s.url: s for r in kayitlar for s in sayfalari(r, depo)}
    out.update((s.url, s) for r in kayitlar if duzeltmeler(r)[0] for s in sayfalari(r, depo))
    return list(out.values())


def kayit_dene(r, depo, sorulan=None):
    """Defterin bir kaydı → Sonuc. sorulan: adı karşılaştırılmış eserler; her eserin adı bir kez sorulur."""
    link, par = linkler(r), parcalar(r.get("alinti"))
    s, hedef, sayfalar = Sonuc(kayit_adi(r), len(par), link), [a for x in link for a in adresler(x)], []
    if not link or not par:
        s.bulgular = [Bulgu(YOK, "karşılaştırılamadı: " + " ve ".join(["link yok"] * (not link) + ["alıntı yok"] * (not par)))]
        return s
    if not hedef:
        s.kabul = notu(r)
        s.bulgular = [Bulgu(YOK, f"Şâmile'de değil: {s.kabul}" if s.kabul else "Şâmile'de değil ve nasıl doğrulandığı yazılmamış (denetim: …)")]
        return s
    for kitap, no in hedef:
        try:
            if no is None:
                raise SamileHatasi("bağlantıda sayfa numarası yok", yok=True)
            sayfalar.append(depo.getir(kitap, no))
        except SamileHatasi as e:
            s.bulgular.append(Bulgu(KESIN if e.yok else YOK, f"shamela.ws/book/{kitap}/{no or ''}: {e}"))
    if s.bulgular:
        return s
    cift, bozuk = duzeltmeler(r)
    m = Metin(sayfalar, duzelt=cift)
    cilt, araliklar, numaralar, _ = yer_coz(r.get("yer"))
    yazilan = [(cilt, araliklar)] if araliklar else []
    # Bağlantılar iki neşre gidiyorsa yer, yazılan sayfayı tutan neşre göredir; hiçbiri tutmuyorsa ilkine.
    asil = next((x for x in m.sayfalar if any(_sayfada(x.cilt, n, yazilan) for n in x.basililar)), m.sayfalar[0])
    yerler, bulgu = parcalari_ara(par, m, _tutan(m, yazilan, numaralar), depo, soyleyen=r.get("soyleyen"))
    uzun = max(len(kelimeler(p)) for p in par)
    if uzun <= (3 if len(par) > 1 else 2):
        bulgu.append(Bulgu(IPUCU, f"alıntı yerini göstermeyecek kadar kısa: en uzun parçası {uzun} kelime", (_kokler(" ".join(par)),)))
    bulgu += yer_denetle(r.get("yer"), m, yerler, asil.kitap)
    bulgu += _duzeltme_bulgulari(cift, bozuk, m.gecen)
    degen = {asil.kitap, *(m.nerede(y.bas)[0].kitap for y in yerler)}
    for x in {x.kitap: x for x in m.sayfalar if x.kitap not in degen}.values() if yerler else ():
        bulgu.append(Bulgu(IPUCU, f"bağlantı, alıntının hiçbir parçası bulunmayan bir kitaba da gidiyor: {x.eser} ({x.url})", ((f"{x.kitap}/{x.no}", *_adindan(x.eser)),)))
    eser = str(r.get("eser") or "").strip()
    s.eser = (", ".join(str(r[a]) for a in ("yazar", "eser") if r.get(a)), asil.eser, asil.kitap)
    if asil.eser and (sorulan is None or (eser, asil.kitap) not in sorulan) and not ad_benzer(eser, asil.eser):
        bulgu.append(Bulgu(IPUCU, f"eser adı Şâmile'dekine benzemiyor: «{asil.eser}»", (_adindan(asil.eser),)))
    if sorulan is not None:
        sorulan.add((eser, asil.kitap))
    s.bulgular, s.kabul = acikla(bulgu, notu(r))
    return s


# ---------------------------------------------------------------- kitapta basılan Arapça

DIPNOT = re.compile(r"\[\^([^\]]+)\]")
ISARETLER = ((re.compile(r"\{\{([^}|]+)(?:\|[^}]+)?\}\}"), r"\1"),                    # {{terim|dizin adı}}
             (re.compile(r"\{(?:ayet|kuran):[^}]*\}"), " … "),                       # âyet Mushaf hattıyla gelir, ayrıca denetlenir
             (re.compile(rf"\{{teredd[uü]t:[^}}]*\}}|{DIPNOT.pattern}|\*+"), " "),
             (re.compile(rf"(?<=[{AR}])\s*\d+(?=\s*[{AR}])"), lambda m: m[0].translate(AR_RAKAM)),  # Latin rakamı ibareyi ikiye bölmesin
             (re.compile(r"\{(?:ar|lugat):([^}|]*)(?:\|[^}]*)?\}"), lambda m: m[1].translate(AR_RAKAM)),
             (re.compile(r"\{(%s)\}" % "|".join(SAYGI)), lambda m: SAYGI[m[1]][2]))
ALINTI_OLMAYABILIR = {"ortala", "arapca", "kavram", "not", "uyari"}  # kaynağı ancak dipnotta yazılır; yazılmamışsa Arapçası satır içi ibare sayılır
BESMELE = gevsek("بسم الله الرحمن الرحيم")


def kitaptan(s):
    """kitap.md'deki satır → işaretlerinden arınmış metin (âyet yerine '…')."""
    for desen, yeni in ISARETLER:
        s = desen.sub(yeni, s or "")
    return s


def _satirlari(b):
    """Kutunun satırları ya da listenin maddeleri: [(kaynaktaki yazı, işaretlerinden arınmışı, kutunun Arapça satırı mı)]"""
    out = []
    for o in b.get("ogeler", []):
        for x in [o] if isinstance(o, str) else [o[1]] if isinstance(o[1], str) else o[1]:
            y = kitaptan(x)
            out.append((x, y, not isinstance(o, str) and arapca_mi(y)))
    return out


class Kutu(NamedTuple):
    satir: int
    tur: str
    ad: str       # raporda görünen: başlığı ve kaynağı
    kaynak: str   # altında yazılan kaynak; yazılmamışsa içindeki dipnotlar, o da yoksa başlığı
    metin: str
    alinti: bool  # kaynağı yazılmış ya da türü gereği alıntı


def kutulari(k):
    """Kitaptaki Arapça kutular. Âyet kutusu ayrıca denetlenir; iki dilli bölüm eserin kendi metnidir, arapca-metin.md ile
    karşılaştırılır (tahlil): ikisi de girmez."""
    for b in k.bloklar:
        if b["tur"] != "kutu" or b["kutu"] == "ayet" or b["kisim"] == "acilis":
            continue
        satirlar = _satirlari(b)
        metin = " ".join(y for _, y, ar in satirlar if ar)
        if parcalar(metin):
            ad = ", ".join(x for x in (b.get("baslik"), b.get("kaynak")) if x)
            notlar = [p[1] for x, *_ in satirlar for no in DIPNOT.findall(x) for p in k.dipnotlar.get(no, [])]
            yield Kutu(b["satir"], b["kutu"], ad.replace("*", ""), b.get("kaynak") or "; ".join(notlar) or ad, metin,
                       bool(notlar) or b["kutu"] not in ALINTI_OLMAYABILIR)


def _kisi(ad):
    return [HARFITARIF.sub("", x) for x in _tr(ad).split()]


def _ayni_kisi(x, z):
    """Biri öbürünün kısa yazılışı mı: Serahsî / Şemsüleimme es-Serahsî, İbn Hacer / İbn Hacer el-Askalânî"""
    a, b = _kisi(x), _kisi(z)
    return bool(a and b) and (a[-1] in b or b[-1] in a)


def _ayni_eser(a, r):
    """Kutuda yazılan kaynak kaydın eseri mi? Eser adı defterdekiyle aynı yazılmış olmalı: metin ile şerhi karışmasın. Eseri
    yazılmamış kaynak ("Müslim, …") yazarının ya da eserin adıyla bulunur."""
    ad = lambda x: anahtar(x, "")[0]  # noqa: E731
    return ad(a.eser) == ad(r.get("eser")) if a.eser else (
        ad(a.yazar) == ad(r.get("eser")) or _ayni_kisi(a.yazar, r.get("yazar") or r.get("eser")))


def _yeri_tutar(a, yer):
    """Kutuda yazılan yer kaydın yeriyle kesişiyor mu? Karşılaştırılacak sayfa ya da numara yoksa True."""
    cilt, araliklar, numaralar, _ = yer_coz(yer)
    kesisir = lambda x, z: any(a <= d and c <= b for a, b in x for c, d in z)  # noqa: E731
    return (not (a.yerler and araliklar) or any(kesisir(x, araliklar) and (None in (c, cilt) or c == cilt) for c, x in a.yerler)) and (
        not (a.numaralar and numaralar) or kesisir(a.numaralar, numaralar))


def _kutu_yeri(ilgili, m, yerler):
    """Kutunun altında yazılan yer, sözün bulunduğu yer mi? ilgili: [(atıf, kaydının gittiği kitaplar)]. Sayfada numara yoksa
    sorulmaz: kaydın kendisinde sorulur. → [Bulgu]"""
    hepsi, dis = {}, {}   # {yazılışı: notta aranacak anahtarı}
    for p in (p for y in yerler for p in (y.bas, y.son)):
        s, n = m.nerede(p)
        burada = [a for a, kitaplar in ilgili if s.kitap in kitaplar]
        sayfalar, numaralar = [y for a in burada for y in a.yerler], [y for a in burada for y in a.numaralar]
        no = n if sayfalar else ust_numara(m, p) if numaralar else None
        if no:
            x, uyar = (yer_yaz(s.cilt, n), _sayfada(s.cilt, n, sayfalar)) if sayfalar else (f"nr. {no}", _icinde(no, numaralar))
            for y in (hepsi, dis) if not uyar else (hepsi,):
                y[x] = f"{'s' if sayfalar else 'n'}{no}"
    if not dis:
        return []
    nerede = ", ".join(dis) + (" sayfasında" if next(iter(dis.values()))[0] == "s" else " altında")
    return [Bulgu(KESIN, f"kutuda yazılan yer uymuyor: söz {nerede}", (tuple(dis.values()),)) if len(dis) == len(hepsi) else
            Bulgu(IPUCU, f"kutuda yazılan yer sözün bir kısmını tutmuyor: o kısım {nerede}", (tuple(dis.values()),))]


def _yazar_farki(a, kk, kayitlar):
    """Kutuda yazılan yazar, eserin defterdeki yazarı mı? kk: sözün bulunduğu kayıtlar. Söz kutunun öbür kaynağındaysa bu eserin bütün
    kayıtlarına bakılır; aynı adlı iki eser olabilir, birinin yazarı olması yeter. → [Bulgu]"""
    yazarlari = lambda liste: list(dict.fromkeys(str(r["yazar"]) for r in liste if r.get("yazar") and _ayni_eser(a, r)))  # noqa: E731
    burada, hepsi = yazarlari(kk), yazarlari(kayitlar)
    baska = [y for y in burada or hepsi if not _ayni_kisi(a.yazar, y)]
    if not (a.eser and a.yazar) or not burada and len(baska) < len(hepsi):
        return []
    return [Bulgu(IPUCU, f"kutuda yazar «{a.yazar}», defterde «{y}»", (tuple("ad:" + z for x in (a.yazar, y) for z in _kisi(x)[-1:]),)) for y in baska]


def _sinanmayan(ilgili, kayitlar, m, yerler):
    """Kutuda yazılan, ama ne sözün değdiği ne de defterde kaydı olan yerler → [Bulgu]"""
    yazi = lambda x: re.sub(r"\W+", " ", _tr(x)).strip()  # noqa: E731
    for a, kitaplar in ilgili:
        kayitli = [r for r in kayitlar if _ayni_eser(a, r)]
        yerleri = [yer_coz(r.get("yer")) for r in kayitli]
        sayfalar, numaralar = _degen(m, yerler, kitaplar)
        sayfalar, numaralar = sayfalar + [(c, x) for c, x, _, _ in yerleri], numaralar + [n for _, _, x, _ in yerleri for n in x]
        acik = [yer_yaz(c, n) for c, x in a.yerler for n in _uclari(x) if not _sayfada(c, n, sayfalar)]
        acik += [f"nr. {n}" for n in _uclari(a.numaralar) if not _icinde(n, numaralar)]
        aynen = any(yazi(r.get("yer")) and yazi(r.get("yer")) in yazi(a.yazi) for r in kayitli)
        if not aynen:  # yer defterdeki gibi yazılmışsa okunamayan kısmı kayıtta sorulur
            acik += [a.kalan] if a.kalan else [a.yazi] if re.search(r"\d", a.yazi) and not (a.yerler or a.numaralar) else []
        if acik:
            ad = "" if len(ilgili) == 1 else (a.eser or a.yazar) + ", "
            yield Bulgu(IPUCU, f"kutuda yazılan «{ad}{'; '.join(acik)}» sınanmadı: söz orada görülmedi, defterde de kaydı yok", yer_anahtari(" ".join(acik)))


def basilan_dene(k, kayitlar, depo):
    """Kitaptaki her Arapça alıntı, altında yazılan yerin defterde kayıtlı sayfalarında aranır. → [Sonuc]"""
    out, metinler = [], {}

    def metni(kk):
        """Kayıtların sayfaları; sayfasına bakılamayan kaydın defterdeki alıntısı"""
        a = tuple(map(id, kk))
        if a not in metinler:
            metinler[a] = Metin([*birlesik(kk, depo), *(Sayfa(0, 0, govde=f"\n{SINIR}\n".join(parcalar(r.get("alinti")))) for r in kk if not sayfalari(r, depo))])
        return metinler[a]

    def bak(kutu, atiflar, kk, yeri, komsu=None):
        """Kutunun sözü bu kayıtların sayfalarında → ((bulunmayan parça, ✗, ? sayısı), bulgular, farkı açıklayan not)"""
        m, par = metni(kk), parcalar(kutu.metin)
        ilgili = [(a, {x for r in kk if _ayni_eser(a, r) for x, _ in adresli(r)}) for a in atiflar]
        burada = [a for a, kitaplar in ilgili if kitaplar]
        yerler, bulgu = parcalari_ara(par, m, _tutan(m, [y for a in burada for y in a.yerler], [n for a in burada for n in a.numaralar]), komsu,
                                      sirali=True, soyleyen=any(r.get("soyleyen") for r in kk))
        if yeri:
            yer = _kutu_yeri(ilgili, m, yerler)
            bulgu += [b for a in atiflar for b in _yazar_farki(a, kk, kayitlar)] + yer
            bulgu += [] if any(b.isaret == KESIN for b in yer) else _sinanmayan(ilgili, kayitlar, m, yerler)
        bulgu, neden = acikla(bulgu, " ".join(filter(None, map(notu, kk))))
        return (len(par) - len(yerler), *(sum(b.isaret == i for b in bulgu) for i in (KESIN, IPUCU))), bulgu, neden

    for kutu in kutulari(k):
        if not kutu.alinti:
            continue
        s, atiflar = Sonuc(f"satır {kutu.satir}, {kutu.tur}: {kutu.ad or 'kaynağı yazılmamış'}", len(parcalar(kutu.metin))), atif_coz(kutu.kaynak)
        out.append(s)
        aday = [r for r in kayitlar if any(_ayni_eser(a, r) for a in atiflar)]
        yerli = [r for r in aday if any(_ayni_eser(a, r) and _yeri_tutar(a, r.get("yer")) for a in atiflar)]
        puani = lambda kk, yeri: (bak(kutu, atiflar, kk, yeri)[0], not all(map(adresli, kk)))  # noqa: E731
        secim, yeri = min(([r] for r in yerli), key=lambda kk: puani(kk, True), default=None), True
        if secim and puani(secim, True)[0][0]:
            secim = yerli  # söz birkaç kayda dayanıyor olabilir: "I, 12, 45"
        if not secim or puani(secim, True)[0][0]:  # yazılan yerin kaydında yok: defterin öbür kayıtlarında mı?
            oteki = min(([r] for r in aday + kayitlar), key=lambda kk: puani(kk, False), default=None)  # eşitlikte aynı eserin kaydı
            if oteki and not puani(oteki, False)[0][0]:
                secim, yeri = oteki, False
        if not secim:
            ne = "kaynağın bu yeri defterde kayıtlı değil" if aday else "kaynağın defterde kaydı yok"
            s.bulgular = [Bulgu(YOK, f"{ne}: kutudaki Arapça sınanamadı")]
            continue
        _, s.bulgular, s.kabul = bak(kutu, atiflar, secim, yeri, depo)
        s.linkler = list(dict.fromkeys(x for r in secim for x in linkler(r)))
        for r in secim:
            if adresli(r) and not sayfalari(r, depo):
                s.bulgular.append(Bulgu(YOK, "sayfa açılamadı: yalnız defterdeki alıntıyla karşılaştırıldı"))
            elif not adresli(r):
                s.defterle = True
                s.bulgular.append(Bulgu(TAMAM if notu(r) else YOK, "Şâmile'de değil" + " ve nasıl doğrulandığı yazılmamış" * (not notu(r))
                                        + ": yalnız defterdeki alıntıyla karşılaştırıldı"))
        if not yeri:
            s.bulgular.append(Bulgu(IPUCU, ("söz defterde başka yerde kayıtlı: " if aday else "kutuda yazılan eserin defterde kaydı yok, söz şu kayıtta: ") + kayit_adi(secim[0])))
    return out


def ibareler(k):
    """Satır içinde ve kaynağı yazılmamış kutularda geçen, en az iki kelimelik Arapça ibareler: [(yer, ibare)]"""
    def metinler():
        for b in k.bloklar:
            if b.get("kisim") == "acilis":
                continue
            yield b["satir"], kitaptan(b.get("metin"))
            yield from ((b["satir"], y) for _, y, ar in _satirlari(b) if not ar)  # Arapça satır kutunun kendisidir
            if b["tur"] == "tablo":
                yield from ((b["satir"], kitaptan(h)) for r in [b["baslik"], *b["satirlar"]] for h in r)
        for no, paragraflar in k.dipnotlar.items():
            yield from ((f"[^{no}]", kitaptan(p[1])) for p in paragraflar)
    hepsi = [(yer, m[0]) for yer, metin in metinler() for m in AR_IBARE.finditer(metin)]
    hepsi += [(x.satir, x.metin) for x in kutulari(k) if not x.alinti]
    return [(yer, p) for yer, soz in hepsi for p in parcalar(soz) if len(kelimeler(p)) > 1 and gevsek(p) != BESMELE]


def ibare_dene(k, kayitlar, sonuclar, depo):
    """İbareler defterin sayfalarında, uyan ya da Şâmile dışı kayıtların alıntısında ya da eserin kendi metninde tam kelimelerle geçiyor mu?
    → (aynen geçenlerin sayısı, [(yer, ibare, fark)] yazım ya da hareke farkıyla geçenler, [(yer, ibare, bulunduysa farkı)] bulunamayanlar)"""
    ek = [p for r, s in zip(kayitlar, sonuclar) if s.durum == TAMAM or not adresli(r) for p in parcalar(r.get("alinti"))]
    ek += [kitaptan(x) for b in k.bloklar if b["tur"] == "paralel" for x in b["ar"]]
    m = Metin([*birlesik(kayitlar, depo), *(Sayfa(0, 0, govde=x) for x in ek)])
    aynen, yazim, yok = 0, [], []
    for yer, p in ibareler(k):
        y = bul(p, m)
        cift = esler(p, m, y) if y else []
        eksik, fazla = sayi_farki(p, m, cift) if y else ([], [])
        if y is None or ortasindan(m, y) or eksik or fazla:
            yok.append((yer, p, f"kaynakta sayısı {', '.join(fazla) or 'yok'}" if eksik or fazla else ""))
        elif fark := ince_farklar(cift):
            yazim.append((yer, p, fark_yaz(fark)))
        else:
            aynen += 1
    return aynen, yazim, yok


# ---------------------------------------------------------------- defterin tamamı

def defterler(yol, secilen=None):
    """--defter ile verilenler; yoksa kitabın klasöründeki ve denetim/ altındaki defter."""
    if secilen:
        return [Path(x).resolve() for x in secilen]
    if yol.suffix in (".yaml", ".yml"):
        return [yol]
    return [p for p in (yol.parent / DEFTER_ADI, yol.parent / "denetim" / DEFTER_ADI) if p.exists()]


def dene(kayitlar, depo, bildir=None):
    depo.indir([a for r in kayitlar for a in adresli(r)], bildir)
    sorulan = set()
    return [kayit_dene(r, depo, sorulan) for r in kayitlar]


def say(sonuclar):
    c = Counter(s.durum for s in sonuclar)
    return c[TAMAM], c[KESIN], c[IPUCU], c[YOK]


def rapor_yaz(yol, kaynaklar, sonuclar, kutular, ibare):
    """Bulguların tamamı, uyan kayıtlar ve defterdeki eser adlarının Şâmile'deki karşılıkları."""
    hucre = lambda x: str(x).replace("|", "\\|").replace("\n", " ")  # noqa: E731
    bag = lambda s: " ".join(f"[{'/'.join(map(str, adres(x))) if adres(x) and adres(x)[1] else i}]({x})"  # noqa: E731
                             for i, x in enumerate(s.linkler, 1))
    yeri = lambda y: f"{'dipnot' if str(y).startswith('[^') else 'satır'} {y}"  # noqa: E731
    t = [f"# Mukabele raporu: {', '.join(kaynaklar)}", "",
         f"{time.strftime('%Y-%m-%d')} · {len(sonuclar)} kayıt, {sum(s.parca for s in sonuclar)} alıntı parçası. "
         "Karşılaştırma harf harftir; noktalama ve boşluk sayılmaz, hareke ancak iki tarafta da yazılıysa karşılaştırılır.", "",
         "Bu rapor yalnız sözün gösterilen yerde bulunduğunu söyler. Tercümenin doğruluğuna, sözün bağlamına ve kime ait "
         "olduğuna bakmaz.", ""]
    for isaret, baslik in ((KESIN, "Düzeltilecekler"), (IPUCU, "Bakılacaklar"), (YOK, "Şâmile'den bakılamayanlar")):
        for ad, liste in (("defter", sonuclar), ("kitapta basılan Arapça", kutular)):
            secim = [s for s in liste if s.durum == isaret]
            if secim:
                t += [f"## {isaret} {baslik} ({ad}): {len(secim)}", ""]
                for s in secim:
                    t += [f"- **{hucre(s.ad)}** {bag(s)}".strip()] + [f"  - {b.isaret} {b.metin}" for b in s.bulgular]
                t.append("")
    _, yazim, yok = ibare or (0, [], [])
    if yok:
        t += [f"## {IPUCU} Satır içinde, kaynağı defterde görülmeyen ibareler: {len(yok)}", "",
              *(f"- {yeri(y)}: {p}" + f" ({neden})" * bool(neden) for y, p, neden in yok), ""]
    if yazim:
        t += [f"## {IPUCU} Satır içinde, kaynağından başka yazılmış ibareler: {len(yazim)}", "", *(f"- {yeri(y)}: {f}" for y, _, f in yazim), ""]
    for ad, liste in (("Defterde uyanlar", sonuclar), ("Kitapta basılan Arapçadan uyanlar", kutular)):
        secim = [s for s in liste if s.durum == TAMAM]
        if secim:
            t += [f"## {TAMAM} {ad}: {len(secim)}", "", "| Kayıt | Parça | Sayfa | Not |", "|---|---|---|---|"]
            t += [f"| {hucre(s.ad)} | {s.parca} | {bag(s)} | {hucre('; '.join([b.metin for b in s.bulgular] + [s.kabul] * bool(s.kabul)))} |"
                  for s in secim] + [""]
    eserler = Counter(s.eser for s in sonuclar if s.eser)
    if eserler:
        t += ["## Eserler: defterdeki ad ve bağlantının gittiği kitap", "",
              "Yanlış yazarın adı ya da başka bir kitaba giden bağlantı burada görünür; bir kez gözle karşılaştırın.", "",
              "| Defterde | Şâmile'de | Kitap | Kayıt |", "|---|---|---|---|"]
        t += [f"| {hucre(a)} | {hucre(b)} | {no} | {n} |" for (a, b, no), n in sorted(eserler.items(), key=lambda x: (_tr(x[0][0]), x[0][2]))]
        t.append("")
    yol.parent.mkdir(exist_ok=True)
    yol.write_text("\n".join(t), encoding="utf-8")


def yazdir(sonuclar, en_cok=20):
    """✗ bulguların hepsi, ötekilerin ilk en_cok tanesi."""
    for isaret in (KESIN, IPUCU, YOK):
        secim = [s for s in sonuclar if s.durum == isaret and not (isaret == YOK and s.kabul)]
        for s in secim if isaret == KESIN else secim[:en_cok]:
            print(f"  {isaret} {s.ad}")
            for b in s.bulgular:
                print(f"      {b.isaret} {b.metin}" if len(s.bulgular) > 1 else f"      {b.metin}")
        if isaret != KESIN and len(secim) > en_cok:
            print(f"  {isaret} … ve {len(secim) - en_cok} tane daha (raporda)")


def _ilerleme(i, n):
    if i:
        print(f"  … {i}/{n} sayfa indi", flush=True)
    elif n > 50:
        print(f"  … {n} sayfa inecek, yaklaşık {math.ceil(n * ARALIK / 60)} dakika. Yarıda kalırsa yeniden çalıştırın: inenler saklanır.", flush=True)


def komut(yol, secilen=None, cevrimdisi=False):
    """kitap.py mukabele: defteri (varsa kitapta basılan Arapçayı da) sınar, raporu yazar. → çıkış kodu"""
    if not yol.exists():
        print(f"✗ dosya bulunamadı: {yol}")
        return 1
    t0, dosyalar = time.time(), defterler(yol, secilen)
    klasor = yol.parent.parent if yol.suffix != ".md" and yol.parent.name == "denetim" else yol.parent
    eksik = [d for d in dosyalar if not d.exists()]
    if not dosyalar or eksik:
        print(f"✗ kaynak defteri bulunamadı: {', '.join(map(str, eksik)) or DEFTER_ADI + ' ne ' + str(yol.parent) + ' klasöründe ne denetim/ altında var'}")
        return 1
    adlar = [d.name if d.parent == klasor else f"{d.parent.name}/{d.name}" for d in dosyalar]
    hatalar, kayitlar = [], []
    for d in dosyalar:
        kayitlar += defter_oku(d, hatalar)
    if not kayitlar:
        hatalar.append(f"{', '.join(adlar)}: kayıt yok (kayitlar: altında - eser: … maddeleri olmalı)")
    for h in hatalar:
        print(f"  {KESIN} {h}")
    depo = Depo(klasor, cevrimdisi)
    print(f"Mukabele: {', '.join(adlar)}, {len(kayitlar)} kayıt")
    sonuclar, kutular, ibare = dene(kayitlar, depo, _ilerleme), [], None
    if yol.suffix == ".md":
        from .kaynak import oku
        k = oku(yol, cevrimdisi=True)
        kutular, ibare = basilan_dene(k, kayitlar, depo), ibare_dene(k, kayitlar, sonuclar, depo)
    yazdir(sonuclar)
    uyan, hata, bak, yok = say(sonuclar)
    gozle = sum(1 for s in sonuclar if s.durum == YOK and s.kabul)
    yok -= gozle
    acik = sum(1 for s in sonuclar if s.durum == TAMAM and s.kabul)
    isaret = lambda hata, yok, bak: KESIN if hata else YOK if yok else IPUCU if bak else TAMAM  # noqa: E731
    print(f"{isaret(hata or hatalar, yok, bak)} defter: {uyan} kayıt sayfasında aynen var"
          + (f" ({acik} tanesinin farkı defterde açıklanmış)" if acik else "") + f", {hata} uymuyor, {bak} bakılacak"
          + (f", {gozle} Şâmile dışı (notu var, burada bakılmadı)" if gozle else "") + (f", {yok} KAYDA BAKILAMADI" if yok else ""))
    if kutular or ibare and any(ibare):
        if kutular:
            print("Kitapta basılan Arapça:")
            yazdir(kutular)
        k_uyan, k_hata, k_bak, k_yok = say(kutular)
        defterle = sum(1 for s in kutular if s.durum == TAMAM and s.defterle)
        aynen, yazim, bulunmayan = ibare
        print(f"{isaret(k_hata, k_yok, k_bak or yazim or bulunmayan)} kitap: {k_uyan - defterle} kutu kaynağıyla aynı"
              + f", {defterle} kutu Şâmile dışı (yalnız defterdeki alıntıyla aynı)" * bool(defterle) + f", {k_hata} uymuyor, {k_bak} bakılacak, "
              f"{k_yok} sınanamadı; satır içi {aynen} ibare kaynakta var, " + f"{len(yazim)} ibare yazım ya da hareke farkıyla var, " * bool(yazim)
              + f"{len(bulunmayan)} ibare bulunamadı")
        hata, yok = hata + k_hata, yok + k_yok
    rapor = klasor / "cikti" / "mukabele-raporu.md"
    rapor_yaz(rapor, adlar, sonuclar, kutular, ibare)
    print(f"Rapor: {rapor}  ({time.time() - t0:.0f} sn)")
    return 1 if hata or hatalar or yok else 0


def hatirlat(klasor):
    """denetle ve yap için, ağsız: elde sayfası olan kayıtlardan uymayanlar ve henüz mukabele edilmemiş kayıt sayısı."""
    depo, uyarilar, bekleyen, kayitlar = Depo(klasor, cevrimdisi=True), [], 0, []
    for d in defterler(Path(klasor) / "kitap.md"):
        hatalar = []
        kayitlar += defter_oku(d, hatalar)
        if d.parent.name == "denetim":  # ana defterin okunamadığını denetle zaten kesin hata olarak söyler
            uyarilar += [f"denetim/{h}" for h in hatalar]
    for r in kayitlar:
        if not parcalar(r.get("alinti")):
            continue
        if not all(depo.var_mi(*a) for a in adresli(r)):
            bekleyen += 1
            continue
        s = kayit_dene(r, depo)
        if s.durum == KESIN:
            uyarilar.append(f"mukabele: {s.ad}: " + "; ".join(b.metin for b in s.bulgular if b.isaret == KESIN))
    if len(uyarilar) > 5:
        uyarilar[5:] = [f"mukabele: uymayan {len(uyarilar) - 5} kayıt daha var"]
    if bekleyen:
        uyarilar.append(f"{DEFTER_ADI}: {bekleyen} alıntı linkindeki sayfayla karşılaştırılmadı: kitap.py mukabele <kitap.md>")
    return uyarilar
