"""Üretim paketine eksik NTC CPL satırlarını ekler; yalnız CPL.csv ve OKUBENI.md değişir."""
import re, sys, zipfile
from pathlib import Path

kaynak, hedef, y0, ekler, sayi_eski, sayi_yeni, notu = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4], sys.argv[5], sys.argv[6], sys.argv[7]
ekler = [e.split(":") for e in ekler.split(",")]  # REF:x:y:rot (kicad koordinatı)
zin = zipfile.ZipFile(kaynak)
kart = zin.read("uretim_paketi/proje.kicad_pcb").decode()
with zipfile.ZipFile(hedef, "w") as zout:
    for bilgi in zin.infolist():
        veri = zin.read(bilgi)
        if bilgi.filename == "uretim_paketi/CPL.csv":
            metin = veri.decode("utf-8")
            nl = "\r\n" if "\r\n" in metin else "\n"
            satirlar = metin.rstrip("\r\n").split(nl)
            yeni = []
            for ref, x, y, rot in ekler:
                assert f'"{ref}"' in kart and not any(s.startswith(ref + ",") for s in satirlar)
                yeni.append(f"{ref},{float(x) - 100:.4f}mm,{y0 - float(y):.4f}mm,Top,{int(float(rot))}")
            # önek sırasını koru: NTC satırları ilk Q satırından önce
            i = next(k for k, s in enumerate(satirlar) if re.match(r"Q\d", s))
            satirlar[i:i] = yeni
            veri = (nl.join(satirlar) + nl).encode("utf-8")
        elif bilgi.filename == "uretim_paketi/OKUBENI.md":
            metin = veri.decode("utf-8")
            if sayi_eski != "-":
                assert metin.count(sayi_eski) == 1
                metin = metin.replace(sayi_eski, sayi_yeni)
            veri = (metin.rstrip("\n") + "\n\n" + notu.replace("\\n", "\n") + "\n").encode("utf-8")
        zout.writestr(bilgi, veri, compress_type=bilgi.compress_type)
print("yazıldı:", hedef)
