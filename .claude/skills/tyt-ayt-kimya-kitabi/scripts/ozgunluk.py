#!/usr/bin/env python3
"""Özgünlük taraması: yazdığımız sorular başka bir metne ya da birbirine benziyor mu?

  python3 ozgunluk.py <ünite klasörü> [<ünite klasörü> …] --kaynak <klasör ya da .txt> [--kaynak …]

Ünite: konu anlatımı (talim.json, mini_sinav.json, uc_sayfa.json) ya da soru bankası (testler/, baglam.json,
sarmal.json, denemeler/). Kaynak: karşılaştırılacak düz metinler, örneğin ÖSYM kitapçıklarının `pdftotext -layout`
çıktısı, MEB'in soru yazım kılavuzu, programın metni. Kaynak metinler telifli olabilir: depoya konmaz.

Beş bakış:
  1. aynı söz dizisi   ardışık 6 sözcük birebir aynı                       → KUSUR (çıkış kodu 2)
  2. yakın anlatım     sözcüklerin yalnız kökü aynı, 4'lü dizilerden 3+    → bak
  3. aynı olay         sorumuzun sözcüklerinin yarısı aynı kaynak sorusunda → bak
  4. aynı sayı takımı  aynı kaynak parçasıyla 4+ ortak sayı                → bak
  5. kendi içimizde    iki sorumuzun sözcükleri %30'dan çok ortak          → bak (aynı olay iki kez mi sorulmuş?)
Tepkime denklemi ve "aşağıdakilerden hangisi" gibi kalıp söz sayılmaz: denklem herkesindir, soru değil.
Aynı fikri bambaşka sözle kuran soruyu betik göremez; bağımsız çözene "tanıdık soru var mı?" diye de sor.
"""
import argparse, glob, itertools, json, os, re, sys

TR = str.maketrans("IİÂÎÛâîû", "ıiaiuaiu")
KALIP = ["yargılarından hangileri doğrudur", "ifadelerinden hangileri doğrudur", "aşağıdakilerden hangisinde", "aşağıdakilerden hangisi",
         "aşağıdakilerin hangisinde", "yukarıdaki bilgilere göre", "verilen bilgilere göre", "aşağıda verilen", "yukarıda verilen",
         "doğru verilmiştir", "doğru olarak", "olduğuna göre", "buna göre", "tabloya göre", "grafiğe göre", "ile ilgili",
         "hangisi doğrudur", "hangisi yanlıştır", "olarak verilmiştir", "aynı sıcaklık ve basınçta", "standart oluşum entalpisi", "kaç kj mol dür", "kaç kj dir", "kaç g mol dür"]
ATLA = {"neden", "cozum", "hesap", "dayanak", "resim", "konu", "basamak", "celdirici", "donus", "kume", "tur", "sanki", "kaynak",
        "dayanir", "alan", "dogru", "islem", "grafik", "sec", "akce", "taslak", "anlatim", "cevap", "sablon"}


def sade(t):
    t = re.sub(r"\{\{.*?\}\}", " ", str(t)); t = re.sub(r"</?su[bp]>", "", t); t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"[{}_^]", "", t).translate(TR).lower()
    return re.sub(r"\s+", " ", re.sub(r"[^0-9a-zçğıöşü,]+", " ", t).replace(", ", " ")).strip()


def sozcukler(t):
    t = " " + sade(t) + " "
    for k in KALIP:
        t = t.replace(" " + k + " ", " | ")
    return t.split()


def _soz(w):
    return len(w) > 2 and w.isalpha()


def diziler(w, n, en_az_soz, kok=None):
    """Ardışık n sözcük; içinde yeterince gerçek söz yoksa (denklem, sayı dizisi) sayılmaz."""
    o = {}
    for i in range(len(w) - n + 1):
        p = w[i:i + n]
        if "|" in p or sum(map(_soz, p)) < en_az_soz:
            continue
        o.setdefault(" ".join(x[:kok] if kok else x for x in p), i)
    return o


def sayilar(t):
    t = re.sub(r"[a-zçğıöşü]\d+", " ", sade(t))                 # formüldeki alt simge sayı değildir
    return {x for x in re.findall(r"\d+(?:,\d+)?", t) if "," in x or float(x) > 10}


def metin(x):
    if isinstance(x, dict):
        return [t for k, y in x.items() if k not in ATLA for t in metin(y)]
    if isinstance(x, list):
        return [t for y in x for t in metin(y)]
    return [str(x)] if isinstance(x, (str, int, float)) and not isinstance(x, bool) else []


def _sorular(x, ad, o):
    """json ağacındaki her "sorular" listesini bulur; ortak bağlam metni ayrı parça olur."""
    if isinstance(x, dict):
        if isinstance(x.get("sorular"), list):
            if x.get("metin"):
                o[f"{ad} · bağlam metni"] = " . ".join(metin({k: v for k, v in x.items() if k != "sorular"}))
            for i, s in enumerate(x["sorular"], 1):
                if isinstance(s, dict) and isinstance(s.get("sorular"), list):
                    _sorular(s, f"{ad}-{i}", o)
                else:
                    o[f"{ad}-{i}" if f"{ad}-{i}" not in o else f"{ad}-{i}'"] = " . ".join(metin(s))
        else:
            for k, y in x.items():
                _sorular(y, f"{ad} {k}" if re.fullmatch(r"\d+", k) else ad, o)
    elif isinstance(x, list):
        for i, y in enumerate(x, 1):
            _sorular(y, f"{ad} {i}" if len(x) > 1 else ad, o)


def unite(klasor):
    U = os.path.join(klasor, "uretec") if os.path.isdir(os.path.join(klasor, "uretec")) else klasor
    kisa = "/".join(os.path.abspath(klasor).split(os.sep)[-2:]); o = {}
    for f in sorted(glob.glob(U + "/testler/*.json") + glob.glob(U + "/denemeler/*.json")) + [os.path.join(U, a) for a in ("baglam.json", "sarmal.json", "talim.json", "mini_sinav.json", "uc_sayfa.json")]:
        if os.path.exists(f):
            _sorular(json.load(open(f, encoding="utf-8")), f"{kisa} {os.path.basename(f)[:-5]}", o)
    if not o:
        sys.exit(f"{klasor}: soru dosyası bulunamadı (uretec/testler, baglam, sarmal, talim, mini_sinav)")
    return o


def kaynaklar(yollar):
    o = {}
    for y in yollar:
        dosyalar = sorted(glob.glob(os.path.join(y, "**", "*.txt"), recursive=True)) if os.path.isdir(y) else [y]
        if not dosyalar:
            sys.exit(f"{y}: içinde .txt yok (PDF'i önce `pdftotext -layout` ile çevir)")
        for f in dosyalar:
            t = open(f, encoding="utf-8", errors="replace").read(); ad = os.path.basename(f)[:-4]
            if "\n### " in t or t.startswith("### "):           # soru soru ayrılmış metin
                for m in re.split(r"(?:^|\n)### ", t)[1:]:
                    o[f"{ad} · {m.splitlines()[0][:40]}"] = m.split("\n", 1)[-1]
            else:
                s = t.splitlines()
                for i in range(0, max(1, len(s)), 40):          # kırk satırlık, birbirine binen parçalar
                    o[f"{ad} · satır {i + 1}"] = "\n".join(s[i:i + 48])
    return o


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("unite", nargs="+"); a.add_argument("--kaynak", action="append", default=[])
    a = a.parse_args()
    B, S = {}, kaynaklar(a.kaynak)
    for u in a.unite:
        B.update(unite(u))
    bw, sw = {k: sozcukler(v) for k, v in B.items()}, {k: sozcukler(v) for k, v in S.items()}
    kusur = bak = 0
    print(f"{len(B)} soru ve metin · {len(S)} kaynak parçası")
    if not S:
        print("bak    kaynak verilmedi: yalnız kendi sorularımız karşılaştırıldı")

    ters = {}
    for k, w in sw.items():
        for d in diziler(w, 6, 4):
            ters.setdefault(d, k)
    for k, w in bw.items():
        v = sorted((i, d) for d, i in diziler(w, 6, 4).items() if d in ters)
        if v:
            kusur += 1; print(f"KUSUR  {k}: “{v[0][1]}”{f' ve {len(v) - 1} dizi daha' if len(v) > 1 else ''} ← {ters[v[0][1]]}")

    ters = {}
    for k, w in sw.items():
        for d in diziler(w, 4, 3, 5):
            ters.setdefault(d, set()).add(k)
    for k, w in bw.items():
        say = {}
        for d in diziler(w, 4, 3, 5):
            for x in ters.get(d, ()):
                say.setdefault(x, []).append(d)
        for x, v in sorted(say.items(), key=lambda y: -len(y[1]))[:2]:
            if len(v) >= 3:
                bak += 1; print(f"bak    {k} ~ {x}: {len(v)} yakın dizi · " + " / ".join(v[:3]))

    kume, sk = ({k: {x[:6] for x in w if _soz(x)} for k, w in v.items()} for v in (bw, sw))
    sik = {}
    for v in kume.values():
        for x in v:
            sik[x] = sik.get(x, 0) + 1
    yaygin = {x for x, n in sik.items() if n > max(6, len(kume) * .08)}      # her soruda geçen söz (ısı, enerji) benzerlik değildir
    kume = {k: v - yaygin for k, v in kume.items()}
    sk = {k: v for k, v in sk.items() if " · satır " not in k}                # yalnız soru soru ayrılmış kaynakta anlamlı
    sn = {k: sayilar(v) for k, v in S.items()}
    for k, v in kume.items():
        x, ortak = max(((x, v & b) for x, b in sk.items()), key=lambda y: len(y[1]), default=("", ()))
        if len(ortak) >= 6 and len(ortak) >= .5 * len(v):
            bak += 1; print(f"bak    {k} ~ {x}: aynı olay olabilir · {' '.join(sorted(ortak)[:9])}")
        x, ortak = max(((x, sayilar(B[k]) & b) for x, b in sn.items()), key=lambda y: len(y[1]) - (" · satır " in y[0]), default=("", ()))
        if len(ortak) >= (5 if " · satır " in x else 4):
            bak += 1; print(f"bak    {k} ~ {x}: aynı sayılar {', '.join(sorted(ortak)[:8])}")
    for p, q in itertools.combinations(kume, 2):
        x, y = kume[p], kume[q]
        if min(len(x), len(y)) >= 6 and len(x & y) / len(x | y) >= .30:
            bak += 1; print(f"bak    {p} ~ {q}: %{100 * len(x & y) / len(x | y):.0f} ortak sözcük · {' '.join(sorted(x & y)[:8])}")

    print(f"SONUÇ: {f'{kusur} metinde birebir söz dizisi var, değiştir' if kusur else 'birebir söz dizisi yok'} · bakılacak {bak} satır")
    sys.exit(2 if kusur else 0)


if __name__ == "__main__":
    main()
