#!/usr/bin/env python3
"""Âyet atıflarında sûre adı ile sûre numarasının uyuşup uyuşmadığını denetler.

Kullanım:
    python3 -I sure_kontrol.py dosya1.md [dosya2.txt ...]

"el-Bakara 2/255", "Âl-i İmrân 3/7", "Tâhâ 20/39", "(en-Nisâ 4/93)" gibi
atıfları bulur; ad ile numara birbirini tutmuyorsa satır numarasıyla yazar.
Hangisinin yanlış olduğunu söylemez: metindeki âyete bakıp karar verilir.
Çıkış kodu: tutarsızlık varsa 1, yoksa 0.

Bu betik Şerhu'l-Mevâkıf ve el-Fasl tercümelerinin incelemesinde yazıldı;
iki eserin notlarında 19 tutarsız atıf buldu (ör. "eş-Şûrâ 26/20" → Şuarâ).
"""
import re
import sys
import unicodedata

ADLAR = [
    "Fâtiha", "Bakara", "Âl-iİmrân", "Nisâ", "Mâide", "En'âm", "A'râf", "Enfâl",
    "Tevbe", "Yûnus", "Hûd", "Yûsuf", "Ra'd", "İbrâhîm", "Hicr", "Nahl", "İsrâ",
    "Kehf", "Meryem", "Tâhâ", "Enbiyâ", "Hacc", "Mü'minûn", "Nûr", "Furkân",
    "Şuarâ", "Neml", "Kasas", "Ankebût", "Rûm", "Lokmân", "Secde", "Ahzâb",
    "Sebe'", "Fâtır", "Yâsîn", "Sâffât", "Sâd", "Zümer", "Mü'min", "Fussilet",
    "Şûrâ", "Zuhruf", "Duhân", "Câsiye", "Ahkâf", "Muhammed", "Fetih", "Hucurât",
    "Kâf", "Zâriyât", "Tûr", "Necm", "Kamer", "Rahmân", "Vâkıa", "Hadîd",
    "Mücâdele", "Haşr", "Mümtehine", "Saf", "Cuma", "Münâfikûn", "Teğâbün",
    "Talâk", "Tahrîm", "Mülk", "Kalem", "Hâkka", "Meâric", "Nûh", "Cin",
    "Müzzemmil", "Müddessir", "Kıyâme", "İnsan", "Mürselât", "Nebe'", "Nâziât",
    "Abese", "Tekvîr", "İnfitâr", "Mutaffifîn", "İnşikâk", "Burûc", "Târık",
    "A'lâ", "Gâşiye", "Fecr", "Beled", "Şems", "Leyl", "Duhâ", "İnşirâh", "Tîn",
    "Alak", "Kadr", "Beyyine", "Zilzâl", "Âdiyât", "Kâria", "Tekâsür", "Asr",
    "Hümeze", "Fîl", "Kureyş", "Mâûn", "Kevser", "Kâfirûn", "Nasr", "Tebbet",
    "İhlâs", "Felak", "Nâs",
]
# Aynı sûrenin başka adları
OBUR_ADLAR = {
    "gafir": 40, "hamimsecde": 41, "beniisrail": 17, "beraet": 9, "dehr": 76,
    "sarh": 94, "mesed": 111, "leheb": 111, "cinn": 72, "feth": 48, "saff": 61,
    "tegabun": 64, "zilzal": 99, "zelzele": 99, "ihlas": 112, "mutaffifin": 83,
    "tatfif": 83, "muminun": 23, "mumin": 40, "sebe": 34, "nebe": 78,
}


def anahtar(ad: str) -> str:
    ad = unicodedata.normalize("NFD", ad.lower())
    ad = "".join(c for c in ad if c.isalpha() and not unicodedata.combining(c))
    return ad.replace("ı", "i")


SIRA = {anahtar(ad): i + 1 for i, ad in enumerate(ADLAR)}
SIRA.update(OBUR_ADLAR)

ATIF = re.compile(
    r"(?:\b(?:el|en|er|es|et|ez|eş|ed|ec)-)?"
    r"([A-ZÇŞĞÜÖİÂÎÛ][\w’‘'\-]*(?: [İI]mr[âa]n)?)"
    r"\s(\d{1,3})\s?/\s?\d{1,3}"
)


def denetle(yol: str) -> int:
    hata = 0
    with open(yol, encoding="utf-8") as f:
        for no, satir in enumerate(f, 1):
            for m in ATIF.finditer(satir):
                ad, sayi = m.group(1), int(m.group(2))
                beklenen = SIRA.get(anahtar(ad))
                if beklenen and beklenen != sayi:
                    hata += 1
                    print(f"{yol}:{no}: \"{m.group(0)}\" → {ad} {beklenen}. sûredir; "
                          f"{sayi}. sûre başka bir sûre. Metindeki âyete bakıp adı ya da numarayı düzeltin.")
    return hata


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    toplam = sum(denetle(y) for y in sys.argv[1:])
    print(f"Toplam tutarsız atıf: {toplam}")
    return 1 if toplam else 0


if __name__ == "__main__":
    sys.exit(main())
