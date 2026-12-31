#!/usr/bin/env python3
"""Sorularımızın ÖSYM şablonlarına dağılımı: kitap, sınavın payına ne kadar yakın?

  python3 sablon_say.py <kitap ya da ünite klasörü> [<klasör> …] [--yaz]

Çoktan seçmeli her soruda "sablon": 1–17 alanı okunur (tarifi `references/osym-sablonlari.md`). Bakılan dosyalar:
uretec/ altındaki talim.json, mini_sinav.json, testler/, baglam.json, sarmal.json, denemeler/. "taslak" dosya atlanır.
Hedef tek testte değil kitabın bütününde tutturulur; bir ünitenin konusu bir şablona uymuyorsa zorlanmaz.
--yaz: hangi şablondan hangi dosyada kaç soru var, onu da döker.

HATA (çıkış kodu 1): şablonu yazılmamış ya da 1–17 dışında olan soru; öncüllü soruya öncüllü olmayan şablon, ya da tersi.
bak: şıkların beşi de sayıyken sayı ailesi dışında (ya da tersi) şablon. ÖSYM'de de 180 sorunun 2'sinde böyle; gerekçen varsa kalır.
"""
import json, re, sys
from collections import Counter
from pathlib import Path

VERI = json.loads((Path(__file__).resolve().parent.parent / "kitap-eki/osym_kodlari.json").read_text(encoding="utf-8"))
OSYM = [dict(zip(VERI["alanlar"], x)) for x in VERI["sorular"]]
AILE = {"öncüllü": range(1, 6), "beş yargı": range(6, 8), "seçme, eşleştirme, sıralama": range(8, 13), "sayı, bağıntı": range(13, 18)}


def aile(n):
    return next((a for a, r in AILE.items() if n in r), None)


def duz(x):
    return re.sub(r"<[^>]+>|[{}]", "", str(x)).strip()


def sayi_mi(s):
    """Beş şıkkın beşi de sayı mı (birim olabilir)?"""
    m = [duz(x.get("metin", "")) if isinstance(x, dict) else duz(x) for x in s["siklar"].values()]
    return len(m) == 5 and all(re.fullmatch(r"[+\-−–]?\s?\d[\d.,\s·×/^\-−]*\s?[%\w/·°]{0,8}", y) for y in m)


def sorular(d, ust=False):
    """Bir dosyadaki çoktan seçmeli sorular; taslak bölümler atlanır."""
    if isinstance(d, dict):
        if d.get("taslak"):
            return
        if "siklar" in d:
            yield d
        else:
            for v in d.values():
                yield from sorular(v)
    elif isinstance(d, list):
        for v in d:
            yield from sorular(v)


def topla(klasor):
    """[(sınav, dosya, sıra, soru)] — klasör kitap, ünite ya da uretec olabilir."""
    cik = []
    for u in sorted({p.parent for a in ("unite.json", "meta.json") for p in Path(klasor).rglob(f"uretec/{a}")} | ({Path(klasor)} if (Path(klasor) / "kur.py").exists() else set())):
        sinav = next((v for a, k in (("unite.json", "sinav"), ("meta.json", "sinif")) if (u / a).exists() for v in [json.loads((u / a).read_text(encoding="utf-8")).get(k)] if v), "?")
        for p in [u / "talim.json", u / "mini_sinav.json", *sorted((u / "testler").glob("*.json")), u / "baglam.json", u / "sarmal.json", *sorted((u / "denemeler").glob("*.json"))]:
            if p.exists():
                cik += [(str(sinav), f"{u.parent.parent.name}/{u.parent.name}/{p.name}", i, s) for i, s in enumerate(sorular(json.loads(p.read_text(encoding="utf-8"))), 1)]
    return cik


def main(arg):
    yaz, klasor = "--yaz" in arg, [a for a in arg if not a.startswith("--")]
    if not klasor:
        print(__doc__); return 2
    hepsi = [x for k in klasor for x in topla(k)]
    if not hepsi:
        print("soru bulunamadı: klasörde uretec/unite.json ya da uretec/meta.json olmalı"); return 2
    hata, bak = [], []
    for sinav, dosya, i, s in hepsi:
        n, ad = s.get("sablon"), f"{dosya} {i}. soru"
        if n is None: hata.append(f"{ad}: \"sablon\" yazılmamış"); continue
        if type(n) is not int or not aile(n): hata.append(f"{ad}: şablon {n!r}, 1 ile 17 arasında tam sayı olmalı"); continue
        if (aile(n) == "öncüllü") != bool(s.get("yargilar")): hata.append(f"{ad}: soru {'öncüllü' if s.get('yargilar') else 'öncüllü değil'}, şablon {n} {VERI['sablon'][str(n)]}")
        elif sayi_mi(s) != (aile(n) == "sayı, bağıntı") and sayi_mi(s): bak.append(f"{ad}: beş şık da sayı, şablon {n} {VERI['sablon'][str(n)]}")
    for sinav in dict.fromkeys(x[0] for x in hepsi):
        biz = Counter(s["sablon"] for a, _, _, s in hepsi if a == sinav and type(s.get("sablon")) is int and aile(s["sablon"]))
        os_ = Counter(q["sablon"] for q in OSYM if q["sinav"] == sinav)
        n, m = sum(biz.values()), sum(os_.values())
        print(f"\n{sinav} · {sum(x[0] == sinav for x in hepsi)} çoktan seçmeli soru")
        if not n or not m: print("  karşılaştırılamadı" + ("" if m else ": ÖSYM verisi yalnız TYT ve AYT için var")); continue
        print(f"  {'':30}{'bizde':>12}{'ÖSYM':>8}   sınavın payına göre")
        for a, r in AILE.items():
            b, o = sum(biz[k] for k in r), sum(os_[k] for k in r)
            f = b - round(n * o / m)
            print(f"  {a:30}{b:>5} (%{100 * b / n:.0f})".ljust(44) + f"{'%' + format(100 * o / m, '.0f'):>8}   " + ("yakın" if abs(f) <= max(1, .05 * n) else f"{abs(f)} soru {'fazla' if f > 0 else 'eksik'}"))
        print("  şablon (bizde / sınavın payıyla): " + " · ".join(f"{k}: {biz[k]}/{round(n * os_[k] / m)}" for k in range(1, 18)))
        bos = [k for k in range(1, 18) if not biz[k] and os_[k]]
        if bos: print("  hiç kullanılmayan: " + ", ".join(f"{k} {VERI['sablon'][str(k)]}" for k in bos))
        if yaz:
            for d in dict.fromkeys(x[1] for x in hepsi if x[0] == sinav):
                print(f"    {d}: " + " ".join(f"{s.get('sablon', '?')}" for a, e, _, s in hepsi if e == d))
    if any(x[0] == "AYT" for x in hepsi):
        print("\nAYT notu: sınavda şıkları sayı olan 46 sorunun 20'si yeni programda hesabı yapılmayan konulardandı; 2028 listesi çıkınca sayı payı yenilenir.")
    for b, l in (("bak ", bak), ("HATA", hata)):
        for x in l[:20]: print(f"{b} {x}")
        if len(l) > 20: print(f"{b} … {len(l) - 20} satır daha")
    print("SONUÇ: " + (f"{len(hata)} hata" if hata else "temiz"))
    return 1 if hata else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
