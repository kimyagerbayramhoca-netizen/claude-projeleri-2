#!/usr/bin/env python3
"""Mütercim Âsım Efendi'nin Kâmûs Tercümesi'nde (TYEK neşri, 6 cilt) kelime arar.

    python3 -I kamus_ara.py mezheb               madde başı ("[el-mezheb]")
    python3 -I kamus_ara.py --metin "fürû'da"    maddelerin içinde geçen söz
    python3 -I kamus_ara.py --resim "I, 407"     basılı sayfanın görüntüsü (kesin okuma bundan yapılır)
Seçenekler: --cok 5 (en çok sonuç) · --cevre 500 (gösterilecek harf) · --klasor DİZİN (dosyaların yeri)

Madde başı neşirdeki okunuşuyla yazılır: firkat, millet, va'd, imâmet, ictihâd. Şapka, kesme işareti ve ı/i, u/ü, s/ş
ayrımı aranırken yok sayılır. İlk çalıştırmada altı PDF (47 MB) archive.org'dan iner; curl ve poppler-utils gerekir.
Metin katmanı yalnız yer bulmak içindir. Neşir telif altındadır: metni depoya konmaz, kısa alıntı künyesiyle verilir."""
import argparse
import pathlib
import re
import subprocess
import sys
import urllib.parse
from concurrent.futures import ThreadPoolExecutor

KOK = "https://archive.org/download/kamusul-muhit-tercumesi-el-okyanus-06/"
CILT = ["I", "II", "III", "IV", "V", "VI"]
FARK = [-2, 1080, 2112, 3066, 4052, 5024]  # basılı sayfa = PDF sayfası + fark (ciltler tek numarayla sürer)
# Neşrin çeviriyazı tipindeki işaretlerin sade karşılığı (ḳ, ḥ, ʿ, ʾ, ṭ, ṣ, ġ, ḫ, s̱, ẕ, ḍ, ẓ)
HARF = str.maketrans({"…": "k", "√": "h", "¡": "'", "™": "'", "†": "t", "§": "s", "π": "g", "«": "h", "&": "s",
                      "≠": "z", "∂": "d", "@": "z", "¢": "K", "◊": "H", "∏": "G"})
SADE = str.maketrans({**dict(zip("âîûêôāīūıİIüÜöÖşŞçÇğĞ", "aiueoaiuiiiuuoossccgg")), **dict.fromkeys("'’‘ʿʾ")})


def sade(metin):
    return metin.translate(SADE).lower()


def hazirla(klasor):
    klasor.mkdir(parents=True, exist_ok=True)

    def cilt(n):
        pdf, txt = klasor / f"{n}.pdf", klasor / f"{n}.txt"
        if not pdf.exists():
            ad = urllib.parse.quote(f"KâmûsulMuhîtTercümesi el Okyânûs 0{n}.pdf")
            yarim = pdf.with_suffix(".yarim")
            subprocess.run(["curl", "-fsSL", "--retry", "2", "--max-time", "170", "-o", str(yarim), KOK + ad], check=True)
            yarim.rename(pdf)
        if not txt.exists():
            subprocess.run(["pdftotext", str(pdf), str(txt)], check=True)
        return txt.read_text(encoding="utf-8", errors="replace").split("\f")[:-1]
    with ThreadPoolExecutor(6) as havuz:
        return list(havuz.map(cilt, range(1, 7)))


def duzelt(sayfa):
    t = re.sub(r"[\u064b-\u0652\u202a-\u202e]", "", sayfa).translate(HARF)
    t = re.sub(r"(?<=[^\W\d_])-\n(?=[a-zçğıöşüâîû])", "", t)  # satır sonunda bölünen kelime
    return re.sub(r"\s+", " ", t)


def resim(klasor, ciltler, aranan):
    m = re.fullmatch(r"\s*([IV]+)[\s,/]+(\d+)\s*", aranan)
    if not m or m.group(1) not in CILT:
        sys.exit('Sayfa "I, 407" biçiminde yazılır.')
    n = CILT.index(m.group(1))
    pdf, son = int(m.group(2)) - FARK[n], len(ciltler[n])
    if not 1 <= pdf <= son:
        sys.exit(f"{m.group(1)}. cilt {max(1, 1 + FARK[n])}–{son + FARK[n]}. sayfalardır.")
    cikti = klasor / f"{m.group(1)}-{m.group(2)}"
    subprocess.run(["pdftoppm", "-r", "130", "-f", str(pdf), "-l", str(pdf), "-singlefile", "-png",
                    str(klasor / f"{n + 1}.pdf"), str(cikti)], check=True)
    print(f"{cikti}.png")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("aranan")
    p.add_argument("--metin", action="store_true")
    p.add_argument("--resim", action="store_true")
    p.add_argument("--cok", type=int, default=5)
    p.add_argument("--cevre", type=int, default=500)
    p.add_argument("--klasor", type=pathlib.Path, default=pathlib.Path.home() / ".cache/kamus-tercumesi")
    a = p.parse_args()
    ciltler = hazirla(a.klasor)
    if a.resim:
        return resim(a.klasor, ciltler, a.aranan)
    aranan = r"\s+".join(re.escape(x) for x in sade(a.aranan).split())
    desen = re.compile(aranan if a.metin else rf"e[a-z]{{1,2}}-{aranan}\s*\]")
    sayi = 0
    for n, sayfalar in enumerate(ciltler):
        for i, sayfa in enumerate(sayfalar, 1):
            t = duzelt(sayfa)
            s = sade(t)
            if not desen.search(s):
                continue
            yer = [k for k, h in enumerate(t) for _ in sade(h)]  # sade metindeki harfin asıl metindeki yeri
            for m in desen.finditer(s):
                sayi += 1
                if sayi <= a.cok:
                    print(f"{CILT[n]}, {i + FARK[n]} (PDF {i}): …{t[max(0, yer[m.start()] - 40):yer[m.end() - 1] + a.cevre]}…\n")
    print(f"{sayi} yer" + (f" (ilk {a.cok} tanesi gösterildi)" if sayi > a.cok else ""))


if __name__ == "__main__":
    main()
