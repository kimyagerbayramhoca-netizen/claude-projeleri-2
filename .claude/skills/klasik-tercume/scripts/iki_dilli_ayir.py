#!/usr/bin/env python3
"""İki dilli (Arapça-Türkçe) basılı tercümenin PDF'ini incelemeye hazırlar.

TYEK gibi baskılarda bir sayfa Türkçe, karşı sayfa Arapçadır. `pdftotext`
Türkçeyi düzgün, Arapçayı bozuk çıkarır. Bu betik:

  1. `pdftotext -layout` ile metni çıkarır,
  2. her sayfanın başına `##### S.<n>` işareti koyar (PDF sayfa no),
  3. Latin harfi Arap harfinden çok olan sayfaları Türkçe sayar ve ayrı yazar,
  4. sayfa sayılarını ve "NOTLAR" başlığının geçtiği sayfaları bildirir.

Kullanım:
    iki_dilli_ayir.py KITAP.pdf CIKTI_KLASORU [--ad c1]

Çıktılar (CIKTI_KLASORU içinde, ad varsayılanı PDF adıdır):
    <ad>-tum.txt   bütün sayfalar, sayfa işaretli
    <ad>-tr.txt    yalnız Türkçe sayfalar, sayfa işaretli (grep ve sayım için)

Arapçayı bu dosyalardan okuma: sayfanın görüntüsüne bak (Read aracı, `pages`)
ya da neşri Şâmile'den al. Çıktılar telifli metindir; depoya konmaz,
scratchpad'de kalır.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

LATIN = re.compile(r"[A-Za-zÇŞĞÜÖİçşğüöıâîûÂÎÛ]")
ARAP = re.compile(r"[\u0600-\u06FF]")


def main() -> int:
    arg = sys.argv[1:]
    if len(arg) < 2 or arg[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if arg and arg[0] in ("-h", "--help") else 2
    pdf, klasor = Path(arg[0]), Path(arg[1])
    ad = arg[arg.index("--ad") + 1] if "--ad" in arg else pdf.stem
    klasor.mkdir(parents=True, exist_ok=True)
    try:
        ham = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], check=True,
                             capture_output=True).stdout.decode("utf-8", "replace")
    except FileNotFoundError:
        print("pdftotext bulunamadı (poppler-utils kurulu olmalı).", file=sys.stderr)
        return 2
    sayfalar = ham.split("\f")
    if sayfalar and not sayfalar[-1].strip():
        sayfalar.pop()
    tum, tr, notlar = [], [], []
    n_tr = n_ar = n_bos = 0
    for no, metin in enumerate(sayfalar, 1):
        blok = f"##### S.{no}\n{metin}"
        tum.append(blok)
        lat, ar = len(LATIN.findall(metin)), len(ARAP.findall(metin))
        if lat == ar == 0:
            n_bos += 1
        elif lat > ar:
            n_tr += 1
            tr.append(blok)
            if re.search(r"^\s*NOTLAR\s*$", metin, re.M):
                notlar.append(no)
        else:
            n_ar += 1
    (klasor / f"{ad}-tum.txt").write_text("\n".join(tum), encoding="utf-8")
    (klasor / f"{ad}-tr.txt").write_text("\n".join(tr), encoding="utf-8")
    print(f"{pdf.name}: {len(sayfalar)} sayfa; Türkçe {n_tr}, Arapça {n_ar}, boş/görsel {n_bos}.")
    if notlar:
        print(f"'NOTLAR' başlığı: S.{', S.'.join(map(str, notlar))} (cilt sonu notları buradan başlıyor olabilir).")
    print(f"Yazıldı: {klasor / (ad + '-tum.txt')}, {klasor / (ad + '-tr.txt')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
