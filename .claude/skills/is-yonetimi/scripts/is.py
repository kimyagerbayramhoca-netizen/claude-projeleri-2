#!/usr/bin/env python3
"""İş klasörü yöneticisi.

Kullanım:
  python3 is.py yeni "<iş başlığı>" [--etiket a,b] [--durum aktif]
  python3 is.py liste [--durum aktif|beklemede|tamamlandi]
  python3 is.py dizin            # isler/README.md dizinini yeniden üretir
  python3 is.py durum <klasör> <aktif|beklemede|tamamlandi>

Her iş: isler/<YYYY-AA-GG>-<kisa-ad>/IS.md  (başında --- ile ayrılmış künye)
Yalnızca Python standart kütüphanesi kullanır.
"""
import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path

DURUMLAR = ("aktif", "beklemede", "tamamlandi")
DURUM_ETIKET = {"aktif": "🟢 Aktif", "beklemede": "🟡 Beklemede", "tamamlandi": "✅ Tamamlandı"}
TR = str.maketrans("çğıöşüÇĞİÖŞÜâîûÂÎÛ", "cgiosuCGIOSUaiuAIU")


def kok_bul() -> Path:
    try:
        out = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True)
        return Path(out.stdout.strip())
    except (OSError, subprocess.CalledProcessError):
        return Path.cwd()


def kisa_ad(baslik: str) -> str:
    s = re.sub("['\u2019`]", "", baslik).translate(TR).lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return "-".join(s.split("-")[:6]) or "is"


def kunye_oku(md: Path) -> dict:
    metin = md.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", metin, re.S)
    k = {}
    if m:
        for satir in m.group(1).splitlines():
            if ":" in satir:
                a, d = satir.split(":", 1)
                k[a.strip()] = d.strip()
    return k


def kunye_yaz(md: Path, anahtar: str, deger: str) -> None:
    metin = md.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", metin, re.S)
    if not m:
        sys.exit(f"künye bulunamadı: {md}")
    govde = m.group(1)
    if re.search(rf"^{anahtar}:", govde, re.M):
        govde = re.sub(rf"^{anahtar}:.*$", f"{anahtar}: {deger}", govde, flags=re.M)
    else:
        govde += f"\n{anahtar}: {deger}"
    md.write_text(f"---\n{govde}\n---\n" + metin[m.end():], encoding="utf-8")


def isler(kok: Path):
    for md in sorted((kok / "isler").glob("*/IS.md")):
        if md.parent.name.startswith("_"):
            continue
        yield md, kunye_oku(md)


def dizin(kok: Path) -> Path:
    satirlar = []
    sayac = {d: 0 for d in DURUMLAR}
    kayitlar = list(isler(kok))
    # aktif üstte; her grup içinde en yeni güncellenen üstte
    kayitlar.sort(key=lambda x: x[1].get("guncelleme", ""), reverse=True)
    kayitlar.sort(key=lambda x: DURUMLAR.index(x[1].get("durum")) if x[1].get("durum") in DURUMLAR else 0)
    for md, k in kayitlar:
        d = k.get("durum", "aktif")
        sayac[d] = sayac.get(d, 0) + 1
        satirlar.append(f"| {DURUM_ETIKET.get(d, d)} | [{k.get('baslik', md.parent.name)}]({md.parent.name}/IS.md) "
                        f"| {k.get('guncelleme', '')} | {k.get('etiketler', '')} |")
    ozet = " · ".join(f"{DURUM_ETIKET[d]}: {sayac.get(d, 0)}" for d in DURUMLAR)
    icerik = (
        "# İşler\n\n"
        "Her iş kendi klasöründe durur; işin bütün bağlamı o klasördeki `IS.md` dosyasındadır.\n"
        "Bu dizin `python3 .claude/skills/is-yonetimi/scripts/is.py dizin` ile otomatik üretilir; elle düzenlemeyin.\n\n"
        f"{ozet}\n\n"
        "| Durum | İş | Son güncelleme | Etiketler |\n|---|---|---|---|\n"
        + ("\n".join(satirlar) if satirlar else "| — | Henüz iş yok | | |") + "\n"
    )
    hedef = kok / "isler" / "README.md"
    hedef.write_text(icerik, encoding="utf-8")
    return hedef


def yeni(kok: Path, baslik: str, etiket: str, durum: str) -> Path:
    bugun = dt.date.today().isoformat()
    klasor = kok / "isler" / f"{bugun}-{kisa_ad(baslik)}"
    if klasor.exists():
        sys.exit(f"zaten var: {klasor}")
    sablon = kok / "isler" / "_sablon" / "IS.md"
    if not sablon.exists():
        sys.exit(f"şablon yok: {sablon}")
    metin = sablon.read_text(encoding="utf-8")
    for a, d in {"{{BASLIK}}": baslik, "{{TARIH}}": bugun, "{{ETIKETLER}}": etiket, "{{DURUM}}": durum}.items():
        metin = metin.replace(a, d)
    klasor.mkdir(parents=True)
    (klasor / "IS.md").write_text(metin, encoding="utf-8")
    dizin(kok)
    return klasor


def main():
    ap = argparse.ArgumentParser(description="İş klasörü yöneticisi")
    alt = ap.add_subparsers(dest="komut", required=True)
    y = alt.add_parser("yeni", help="yeni iş klasörü aç")
    y.add_argument("baslik")
    y.add_argument("--etiket", default="")
    y.add_argument("--durum", default="aktif", choices=DURUMLAR)
    l = alt.add_parser("liste", help="işleri listele")
    l.add_argument("--durum", choices=DURUMLAR)
    alt.add_parser("dizin", help="isler/README.md dizinini yeniden üret")
    d = alt.add_parser("durum", help="bir işin durumunu değiştir")
    d.add_argument("klasor")
    d.add_argument("yeni_durum", choices=DURUMLAR)
    a = ap.parse_args()
    kok = kok_bul()

    if a.komut == "yeni":
        k = yeni(kok, a.baslik, a.etiket, a.durum)
        print(f"açıldı: {k.relative_to(kok)}/IS.md")
    elif a.komut == "liste":
        bulundu = False
        for md, k in isler(kok):
            if a.durum and k.get("durum") != a.durum:
                continue
            bulundu = True
            print(f"{DURUM_ETIKET.get(k.get('durum', ''), k.get('durum', '?')):14} {md.parent.name:55} {k.get('baslik', '')}")
        if not bulundu:
            print("iş yok")
    elif a.komut == "dizin":
        print(f"yazıldı: {dizin(kok).relative_to(kok)}")
    elif a.komut == "durum":
        md = kok / "isler" / Path(a.klasor).name / "IS.md"
        if not md.exists():
            sys.exit(f"bulunamadı: {md}")
        kunye_yaz(md, "durum", a.yeni_durum)
        kunye_yaz(md, "guncelleme", dt.date.today().isoformat())
        dizin(kok)
        print(f"{md.parent.name}: {a.yeni_durum}")


if __name__ == "__main__":
    main()
