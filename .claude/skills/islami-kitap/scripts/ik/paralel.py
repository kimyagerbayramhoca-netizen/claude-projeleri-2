# -*- coding: utf-8 -*-
"""İki dilli karşılıklı sayfa düzeni (PDF): sol sayfada Türkçe, sağ sayfada Arapça asıl metin
(künyede `paralel_sira: ar-tr` ise tersi: sol sayfa Arapça, sağ sayfa Türkçe).

`::: paralel` kutuları art arda geldiğinde bir "koşu" oluşur. Her çiftin iki yüzünün yüksekliği önce ayrı bir
ölçüm belgesinde ölçülür (dipnotlar dahil); çiftler, iki yüz de sayfaya sığacak şekilde açılımlara (sol+sağ sayfa)
yerleştirilir. Basılan PDF denetlenir: bir yüz taşıp eşleşme kaydıysa o koşu daha sıkı yerleştirilip yeniden dizilir.
"""
import html
import re

E = html.escape
PX_MM = 25.4 / 96
DN_PAYI = 6.0   # dipnot alanı çizgisi ve boşluğu (mm), sayfa başına bir kez


def kosular(bloklar):
    """Bölüm bloklarını [('tek', blok) | ('kosu', [blok, …])] listesine çevirir."""
    out = []
    for b in bloklar:
        if b["tur"] == "paralel":
            if out and out[-1][0] == "kosu":
                out[-1][1].append(b)
            else:
                out.append(("kosu", [b]))
        else:
            out.append(("tek", b))
    return out


def anahtar(b):
    return f"{b['kisim']}{b['satir']}" + (f"p{b['parca']}" if b.get("parca") else "")


def _sinif(b, dil):
    s = f"pseg {dil}"
    if b.get("parca"):
        if b["parca"] > 1:
            s += " devam"
        if not b.get("son_parca"):
            s += " surer"
    return s


def bol(k, d, olcum, sinir=1.0, bozuk=None):
    """Bir sayfadan uzun olan ve iki dilde paragraf sayısı eşit olan çiftleri paragraf çiftlerine böler
    (her parça ayrı ölçülür; planla() sığan parçaları yine aynı açılımda birleştirir). Bölündüyse True.
    Sayfaya kıl payı sığan çift önce bölünmeden dizilir (yoksa son paragrafı ikinci açılımda tek kalır); basılan
    sayfada taştıysa koşusunun anahtarı `bozuk` ile ve %3 payla (sinir=0.97) yeniden çağrılır, o zaman bölünür."""
    secili = None if bozuk is None else {anahtar(b) for b0, kosu in _tum_kosular(k) if anahtar(b0) in bozuk for b in kosu}
    yeni, degisti = [], False
    for b in k.bloklar:
        if (b["tur"] == "paralel" and not b.get("parca") and len(b["ar"]) == len(b["tr"]) > 1
                and (secili is None or anahtar(b) in secili)):
            ht, ha, nt, na = olcum.get(anahtar(b), (0, 0, False, False))
            if max(ht + (DN_PAYI if nt else 0), ha + (DN_PAYI if na else 0)) > d.icerik_yuk * sinir:
                n = len(b["tr"])
                for j in range(n):
                    c = dict(b, ar=[b["ar"][j]], tr=[b["tr"][j]], parca=j + 1, son_parca=(j == n - 1))
                    if j:
                        c["tr_baslik"] = c["ar_baslik"] = ""
                    if j < n - 1:
                        c["dipnot"] = None
                    yeni.append(c)
                degisti = True
                continue
        yeni.append(b)
    if degisti:
        k.bloklar = yeni
    return degisti


def yuz_tr(y, b):
    """Türkçe yüz (varsayılan sol sayfa)."""
    from .kaynak import konu_basliklari
    p = []
    if b.get("tr_baslik"):
        kid = konu_basliklari(y.k).get((b["kisim"], b["satir"]))  # İçindekiler'e giren konu başlığının kimliği
        ek = f' konu" id="{kid}' if kid else ""
        p.append(f'<p class="p-baslik{ek}">{y.ic(b["tr_baslik"])}</p>')
    son = len(b["tr"]) - 1
    for j, metin in enumerate(b["tr"]):
        dn = y.dipnot(b["dipnot"]) if (j == son and b.get("dipnot")) else ""
        p.append(f"<p>{y.ic(metin)}{dn}</p>")
    return f'<div class="{_sinif(b, "tr")}">{"".join(p)}</div>'


def yuz_ar(y, b):
    """Arapça yüz (varsayılan sağ sayfa)."""
    p = []
    if b.get("ar_baslik"):
        p.append(f'<p class="p-baslik">{y.ic(b["ar_baslik"])}</p>')
    for metin in b["ar"]:
        p.append(f"<p>{y.ic(metin)}</p>")
    return f'<div class="{_sinif(b, "ar")}" lang="ar" dir="rtl">{"".join(p)}</div>'


def arapca_once(k):
    """Künyede `paralel_sira: ar-tr` ise sol sayfa Arapça, sağ sayfa Türkçe olur (varsayılan tr-ar)."""
    s = str((k.meta or {}).get("paralel_sira") or "tr-ar").strip().lower().replace(" ", "")
    return s.startswith(("ar", "arapça", "arapca"))


def sira_metni(k):
    return "sol sayfa Arapça, sağ sayfa Türkçe" if arapca_once(k) else "sol sayfa Türkçe, sağ sayfa Arapça"


def kosu_html(y, kosu, plan):
    acilimlar = plan.get(anahtar(kosu[0])) or [[i] for i in range(len(kosu))]
    sol_f, sag_f = (yuz_ar, yuz_tr) if arapca_once(y.k) else (yuz_tr, yuz_ar)
    out = []
    for j, ac in enumerate(acilimlar):
        sid = f"pk{anahtar(kosu[0])}x{j}"
        sol = "".join(sol_f(y, kosu[i]) for i in ac)
        sag = "".join(sag_f(y, kosu[i]) for i in ac)
        out.append(f'<div class="p-sol" id="{sid}l">{sol}<div class="p-son" id="{sid}le"></div></div>'
                   f'<div class="p-sag" id="{sid}r">{sag}<div class="p-son" id="{sid}re"></div></div>')
    return f'<div class="paralel-kos">{"".join(out)}</div>'


def olc(k, yt, d):
    """Her paralel kutunun iki yüzünün yüksekliği (mm) ve dipnot taşıyıp taşımadığı: {anahtar: (tr, ar, dn_tr, dn_ar)}.
    Dipnotlar basılan sayfadaki gibi metnin altında ölçülür. Paragrafın ortasına konursa her biri satırı böler, yükseklik
    olduğundan fazla çıkar ve sığan bir çift boş yere iki açılıma bölünür."""
    import weasyprint

    from .pdf import HtmlYazar

    class OlcumYazar(HtmlYazar):
        def dipnot(self, fid):
            paralar = self.k.dipnotlar.get(fid)
            if not paralar or fid in self.kullanilan_dn:
                return ""
            self.kullanilan_dn.add(fid)
            self.altta.append(" ".join(self.ic(m) for _, m in paralar))
            return '<span class="dn-ara">00</span>'

    bloklar = [b for b in k.bloklar if b["tur"] == "paralel" and b["kisim"] != "acilis"]
    if not bloklar:
        return {}
    y = OlcumYazar(k, yt, d)
    govde = []
    for n, b in enumerate(bloklar):
        for yon, f in (("t", yuz_tr), ("a", yuz_ar)):
            y.altta = []
            yuz = f(y, b)
            dipnotlar = "".join(f'<div class="dn-olc">00. {x}</div>' for x in y.altta)
            govde.append(f'<section class="olc"><div class="o-isaret" id="o{n}{yon}0"></div>{yuz}{dipnotlar}'
                         f'<div class="o-isaret" id="o{n}{yon}1"></div></section>')
    css = y.css() + (f"@page olcum {{ size: {d.gen}mm 3000mm; margin: 0 {d.dis}mm 0 {d.ic}mm; bleed: 0; marks: none;"
                     " @top-center { content: none; } @bottom-center { content: none; } }"
                     ".olc { page: olcum; break-before: page; } "
                     ".dn-olc { font-size: 8.4pt; line-height: 1.32; text-align: justify; text-indent: 0; hyphens: auto; }")
    sayfa = f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(govde)}</body></html>'
    belge = weasyprint.HTML(string=sayfa, base_url=str(k.klasor)).render()
    konum = {}
    for s in belge.pages:
        for a, kutu in s.anchors.items():
            yy = kutu[1]
            konum[a] = yy
    sonuc = {}
    for n, b in enumerate(bloklar):
        h = {}
        for yon in ("t", "a"):
            y0, y1 = konum.get(f"o{n}{yon}0"), konum.get(f"o{n}{yon}1")
            h[yon] = (y1 - y0) * PX_MM if (y0 is not None and y1 is not None) else d.icerik_yuk
        dn_t = bool(b.get("dipnot")) or "[^" in "".join(b["tr"])
        dn_a = "[^" in "".join(b["ar"])
        sonuc[anahtar(b)] = (h["t"], h["a"], dn_t, dn_a)
    return sonuc


def _giris(b):
    """Parça iki noktayla mı bitiyor ("Buna cevap iki yöndendir:")? Ardından gelecek şeyi haber verir, ondan ayrılmaz."""
    return any(re.sub(r"\[\^[^\]]*\]", "", b[dil][-1]).rstrip().endswith(":") for dil in ("tr", "ar"))


def planla(k, d, olcum, carpan):
    """Koşuları açılımlara böler. carpan: {koşu anahtarı: sayfa yüksekliğinin kullanılacak oranı}."""
    plan, notlar = {}, []
    for b0, kosu in _tum_kosular(k):
        key = anahtar(b0)
        cap = d.icerik_yuk * carpan.get(key, 0.97)

        def yuk(parcalar):
            """Aynı açılıma konan parçaların Türkçe ve Arapça yüksekliği (dipnot alanı bir kez sayılır)."""
            olculer = [olcum.get(anahtar(kosu[i]), (cap, cap, False, False)) for i in parcalar]
            return tuple(sum(o[n] for o in olculer) + (DN_PAYI if any(o[n + 2] for o in olculer) else 0) for n in (0, 1))

        acilimlar, cur = [], []
        for i, b in enumerate(kosu):
            if cur and max(yuk(cur + [i])) > cap:
                n = len(cur)
                while n > 1 and _giris(kosu[cur[n - 1]]):  # giriş cümlesi açılımın sonunda tek kalmasın
                    n -= 1
                if max(yuk(cur[n:] + [i])) > cap:
                    n = len(cur)
                acilimlar.append(cur[:n])
                cur = cur[n:]
            yt_, ya_ = yuk(cur + [i])
            if not cur and (yt_ > d.icerik_yuk or ya_ > d.icerik_yuk):
                taraf = "Türkçe" if yt_ > d.icerik_yuk else "Arapça"
                notlar.append(f"satır {b['satir']}: paralel kutunun {taraf} yüzü bir sayfadan uzun "
                              f"({max(yt_, ya_):.0f} mm > {d.icerik_yuk:.0f} mm); bu açılımda karşılıklı hiza bozulur. "
                              "Uzun paragrafı bölün; iki dilde paragraf sayısı eşitse kutu paragraf paragraf otomatik bölünür.")
            cur.append(i)
        if cur:
            acilimlar.append(cur)
        plan[key] = acilimlar
    return plan, notlar


def _tum_kosular(k):
    from . import kaynak as kaynakmod
    for bol in kaynakmod.bolumler(k):
        for tur, x in kosular(bol["bloklar"]):
            if tur == "kosu":
                yield x[0], x


def denetle(k, belge, plan):
    """Basılan belgede her açılımın sol yüzü tek bir sol sayfada, sağ yüzü onun karşısındaki sağ sayfada mı?
    Bozuk koşuların anahtarlarını döndürür."""
    konum = {}
    for i, s in enumerate(belge.pages):
        for a in s.anchors:
            konum.setdefault(a, i)
    bozuk = set()
    for key, acilimlar in plan.items():
        for j in range(len(acilimlar)):
            sid = f"pk{key}x{j}"
            l0, l1, r0, r1 = (konum.get(sid + x) for x in ("l", "le", "r", "re"))
            if None in (l0, l1, r0, r1) or not (l0 == l1 and r0 == r1 == l0 + 1 and l0 % 2 == 1):
                bozuk.add(key)
    return bozuk
