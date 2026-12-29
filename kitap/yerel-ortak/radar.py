"""Radar: Sınav Radarı kutusundaki sıklığı gerçek sayımdan yazar (ORTAK EK; bütün kitaplar: 9, 10, TYT, AYT).

Veri: cikmis_sorular.json. ÖSYM'nin 2018–2026 TYT ve AYT kitapçıklarındaki 180 kimya sorusunun konusu, yılı, biçimi (soru metni yok).
Yöntem, kaynak adresleri ve yeni yılı ekleme: references/cikmis-sorular.md

Kurulum (ünitenin uretec/kur.py dosyası):
    import radar
    radar.bagla(u)

Şablon (uretec/sablon.html):
    <head> … {{radar-stil}} … </head>
    {{radar|10.1.2|Soruda <b>molekül</b> mü, <b>atom</b> mu isteniyor? Önce onun altını çiz.}}      kutunun tamamı
    {{radar|10.1.2+10.1.4|…}}            konular birlikte sayılır
    {{radar|10.1.2|…|uzat}}              dikey dizilimde kalan yeri doldurur (flex: 1)
    {{radar-sayi|9.2.1}}                 yalnız sayım satırı: elle kurulmuş kutudaki <span class="siklik">…</span> yerine
  Kod: ünite (10.1), konu (10.1.2) ya da kazanım (10.1.2.1). 9 ve 10 ile başlayan TYT'de, 11 ve 12 ile başlayan AYT'de sayılır.
  İpucu cümlesine sıklık yazma ("sık sorulur", "her yıl çıkar"): sıklığı veri yazar, denetim bu sözleri geri çevirir.

Denetim (uretec/dogrula.py):
    import radar
    radar.denetle(html)
Planlama:
    python3 yerel-ortak/radar.py            ünite ünite tablo (yıl yıl)
    python3 yerel-ortak/radar.py 10.1       ünitenin konuları, yılları, yargılı ve işlemli soru sayısı
"""
import json
import os
import re

DOSYA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cikmis_sorular.json")
SORU = {"TYT": range(8, 15), "AYT": range(15, 28)}         # kimya sorularının kitapçıktaki numaraları
# sayıma dayanmayan sıklık sözleri: ipucu cümlesinde geçemez
SIKLIK_SOZU = re.compile(r"\b(sık(ça)?\s+(sor|çık|gel|kar)|her\s+(yıl|sene|sınav)|en\s+çok\s+(sor|çık|gel)|mutlaka|kesin(likle)?\s+(sor|çık|gel)|"
                         r"garanti|çıkma\s+olasılığı|bekleniyor|favori)", re.I)


def _oku():
    with open(DOSYA, encoding="utf-8") as d:
        v = json.load(d)
    v["sorular"] = [dict(zip(("sinav", "yil", "no", "kazanim", "ikinci", "yargi", "islem"), r)) for r in v["sorular"]]
    return v


VERI = _oku()
YILLAR = sorted({r["yil"] for r in VERI["sorular"]})


def kodlar(kod):
    """"10.1.2+10.1.4" → ["10.1.2", "10.1.4"]; bilinmeyen kod hata verir."""
    out = [k.strip().rstrip(".") for k in str(kod).split("+")]
    for k in out:
        p = k.split(".")
        ust = ".".join(p[:3])
        if not (2 <= len(p) <= 4 and all(x.isdigit() for x in p)) or (ust not in VERI["konular"] if len(p) > 2 else k not in VERI["uniteler"]):
            raise KeyError(f"radar: bilinmeyen konu kodu “{k}” (örnek: 10.1 · 10.1.2 · 10.1.2.1; liste: python3 yerel-ortak/radar.py)")
    if len({sinav(k) for k in out}) > 1:
        raise ValueError(f"radar: {kod} hem TYT hem AYT konusu içeriyor; ayrı kutu yap")
    if any(a != b and (b + ".").startswith(a + ".") for a in out for b in out) or len(set(out)) < len(out):
        raise ValueError(f"radar: {kod} içinde aynı soru iki kez sayılır (biri öbürünün içinde)")
    return out


def sinav(kod):
    return "TYT" if kod.split(".")[0] in ("9", "10") else "AYT"


def sorular(kod, asil=True):
    """Kodun altındaki sorular (asıl kazanımına göre; asil=False: yalnız ikinci bilgi olarak geçenler)."""
    ks = kodlar(kod)
    alan = "kazanim" if asil else "ikinci"
    return [r for r in VERI["sorular"] if r["sinav"] == sinav(ks[0]) and any((r[alan] + ".").startswith(k + ".") for k in ks)]


def say(kod):
    """{"n": soru sayısı, "yillar": [soru çıkan yıllar], "yargi": yargılı, "islem": işlemli}"""
    r = sorular(kod)
    return {"n": len(r), "yillar": sorted({x["yil"] for x in r}), "yargi": sum(x["yargi"] for x in r), "islem": sum(x["islem"] for x in r)}


def _satir(kod):
    """Sayım satırı: “TYT’de 2 soru” ve dokuz yıl kutusu (soru çıkan yıllar dolu). Dar kutuda iki satıra bölünür."""
    ks, s = kodlar(kod), say(kod)
    nere = "bu üniteden " if all(k.count(".") == 1 for k in ks) else "bu konulardan " if len(ks) > 1 else ""
    metin = f"{sinav(ks[0])}’de {nere}<b>{s['n']} soru</b>" if s["n"] else f"{sinav(ks[0])}’de henüz <b>soru yok</b>"
    yil = "".join(f'<i{" class=" + chr(34) + "var" + chr(34) if y in s["yillar"] else ""}>{y % 100}</i>' for y in YILLAR)
    return f'<span class="rd-satir" data-radar="{kod}"><span class="rd-say">{metin}</span><span class="rd-yil">{yil}</span></span>'


def bagla(u):
    """Ünitenin kurucusuna {{radar|…}}, {{radar-sayi|…}}, {{radar-stil}} yer tutucularını ekler (u: kur_ortak.Unite)."""
    def kutu(kod, ipucu, uzat=""):
        kod = kod.replace(" ", "")
        if SIKLIK_SOZU.search(re.sub(r"<[^>]+>", "", ipucu)):
            u._uyar(f"radar {kod}: ipucuna sıklık yazılmış (“{re.sub('<[^>]+>', '', ipucu)[:60]}”); sıklığı veri yazar")
        ek = ' style="flex:1"' if uzat == "uzat" else ""
        return (f'<div class="hb hb-radar"{ek}><span class="kurdele"><span>{sinav(kodlar(kod)[0])}</span></span>{u.yt["hbi"]("radar")}'
                f'<div><b class="bas">Sınav radarı</b><p>{ipucu}</p></div>{_satir(kod)}</div>')

    u.yer_tutucu("radar", kutu)
    u.yer_tutucu("radar-sayi", lambda kod: _satir(kod.replace(" ", "")))
    u.yer_tutucu("radar-stil", lambda: f"<style>{STIL}</style>")


# ------------------------------------------------------------------ denetim
def veri_hatasi():
    """Veri dosyasının kendi içinde tutarlılığı: sorun listesi (boşsa temiz)."""
    hata, gor = [], set()
    for r in VERI["sorular"]:
        ad = f"{r['sinav']} {r['yil']}-{r['no']}"
        if (r["sinav"], r["yil"], r["no"]) in gor:
            hata.append(f"{ad} iki kez yazılmış")
        gor.add((r["sinav"], r["yil"], r["no"]))
        for alan in ("kazanim", "ikinci"):
            k = r[alan]
            if k and (not re.fullmatch(r"(9|10|11|12)\.\d+\.\d+\.\d+", k) or k.rsplit(".", 1)[0] not in VERI["konular"]):
                hata.append(f"{ad}: {alan} kodu yanlış ({k})")
        if r["sinav"] == "TYT" and r["kazanim"].split(".")[0] in ("11", "12"):
            hata.append(f"{ad}: TYT sorusuna AYT kazanımı yazılmış ({r['kazanim']})")
        if r["yargi"] not in (0, 1) or r["islem"] not in (0, 1):
            hata.append(f"{ad}: yargılı ve işlemli alanları 0 ya da 1 olmalı")
    for y in YILLAR:
        for s, nolar in SORU.items():
            eksik = [n for n in nolar if (s, y, n) not in gor]
            if eksik:
                hata.append(f"{s} {y}: eksik sorular {eksik} (yarım okunan yıl sayıma girmez)")
    if len(gor) != len(YILLAR) * sum(len(v) for v in SORU.values()):
        hata.append(f"soru sayısı {len(gor)}; olması gereken {len(YILLAR) * sum(len(v) for v in SORU.values())}")
    if YILLAR != list(range(YILLAR[0], YILLAR[-1] + 1)):
        hata.append(f"yıllar arasında boşluk var: {YILLAR}")
    return hata


def _kutular(html):
    """Sayfadaki bütün radar kutuları (iç içe div'ler sayılarak kesilir)."""
    out = []
    for b in re.finditer(r'<div class="hb hb-radar"', html):
        derinlik = 0
        for m in re.finditer(r"<(/?)div\b", html[b.start():]):
            derinlik += -1 if m.group(1) else 1
            if not derinlik:
                out.append(html[b.start():b.start() + m.end()])
                break
    return out


def denetle(html):
    """Basılan radar kutularını yeniden sayar; dogrula_ortak.kontrol satırları yazar."""
    from dogrula_ortak import kontrol
    h = veri_hatasi()
    kontrol(f"radar: veri tam ({len(VERI['sorular'])} soru, {YILLAR[0]}–{YILLAR[-1]}) {h or ''}", not h)
    ham = [tuple(r.values()) for r in VERI["sorular"]]
    for kod, metin, yil in re.findall(r'<span class="rd-satir" data-radar="([^"]+)"><span class="rd-say">(.*?)</span><span class="rd-yil">(.*?)</span></span>', html, re.S):
        s = "AYT" if re.match(r"1[12]\.", kod) else "TYT"                               # say() kullanılmadan, ham satırlardan
        bul = [r[1] for r in ham if r[0] == s and any(r[3] == k or r[3].startswith(k + ".") for k in kod.split("+"))]
        yazan = re.search(r"<b>(\d+) soru</b>", metin)
        isikli = [2000 + int(y) for y in re.findall(r'<i class="var">(\d\d)</i>', yil)]
        kontrol(f"radar {kod}: {len(bul)} soru, yıllar {sorted(set(bul)) or 'yok'}", (int(yazan.group(1)) if yazan else 0) == len(bul)
                and isikli == sorted(set(bul)) and yil.count("</i>") == len(YILLAR) and s in metin)
    kutular = _kutular(html)
    elle = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", k)).strip()[:70] for k in kutular if "data-radar=" not in k]
    kontrol(f"radar: {len(kutular)} kutunun hepsinde gerçek sayım var {elle or ''}", not elle)
    soz = [m.group(0) for k in kutular for p in re.findall(r"<p>(.*?)</p>", k, re.S) for m in [SIKLIK_SOZU.search(re.sub(r"<[^>]+>", "", p))] if m]
    kontrol(f"radar: ipuçlarında sayıma dayanmayan sıklık sözü yok {soz or ''}", not soz)


# ------------------------------------------------------------------ planlama tablosu
def tablo(kod=None):
    """Ünite (kod yoksa) ya da konu tablosu: satır satır metin."""
    def satir(k, ad):
        s, y = say(k), [r["yil"] for r in sorular(k)]
        return f"{k:<8}{ad[:46]:<48}{s['n']:>4}   " + " ".join(str(y.count(v)) if v in y else "·" for v in YILLAR) + f"   {s['yargi']:>3} {s['islem']:>3}"
    bas = f"{'':<8}{'':<48}{'soru':>4}   " + " ".join(str(v % 10) for v in YILLAR) + "   yarg işl"
    if kod:
        k = kodlar(kod)[0]
        ust = ".".join(k.split(".")[:2])
        return "\n".join([f"{sinav(k)} · {ust} {VERI['uniteler'][ust]}", bas] + [satir(a, b) for a, b in VERI["konular"].items() if a.startswith(ust + ".")])
    out = [bas]
    for s in SORU:
        hepsi = [r for r in VERI["sorular"] if r["sinav"] == s]
        out.append(f"{s}: {len(hepsi)} soru · yargılı {sum(r['yargi'] for r in hepsi)} · işlemli {sum(r['islem'] for r in hepsi)} · bugünkü programda "
                   f"olmayan {sum(not r['kazanim'] for r in hepsi)} · öbür sınavın konusu {sum(bool(r['kazanim']) and sinav(r['kazanim']) != s for r in hepsi)}")
        out += [satir(a, b) for a, b in VERI["uniteler"].items() if sinav(a) == s]
    return "\n".join(out)


STIL = """
.hb-radar { row-gap: 1.2mm; }
.hb-radar .rd-satir { grid-column: 1 / -1; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: .8mm 1.6mm; }
.hb-radar div > .rd-satir { margin-top: 1mm; justify-content: flex-start; }
.hb-radar .rd-say { font-size: 8.8pt; line-height: 1.1; font-weight: 700; color: var(--obs); white-space: nowrap; }
.hb-radar .rd-say b { font-weight: 900; color: var(--kob-k); }
.hb-radar .rd-yil { display: flex; gap: .5mm; }
.hb-radar .rd-yil i { width: 4.4mm; height: 4mm; border-radius: 1mm; border: .25mm solid var(--gum-k); background: var(--beyaz); color: var(--gum-k);
  display: grid; place-items: center; font-style: normal; font-size: 7pt; line-height: 1; font-weight: 900; padding-top: .2mm; }
.hb-radar .rd-yil i.var { background: var(--kob); border-color: var(--kob-k); color: #fff; }
html.fotokopi .hb-radar .rd-say b { color: #000; }
html.fotokopi .hb-radar .rd-yil i { border-color: #000; color: #000; background: #fff; }
html.fotokopi .hb-radar .rd-yil i.var { background: #000; color: #fff; }
"""


if __name__ == "__main__":
    import sys
    print(tablo(sys.argv[1] if len(sys.argv) > 1 else None))
    for _h in veri_hatasi():
        print("VERİ HATASI:", _h)
