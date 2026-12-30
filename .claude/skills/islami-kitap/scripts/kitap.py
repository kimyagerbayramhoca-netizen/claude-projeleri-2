#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""İslâmî kitap: kitap.md → baskıya hazır PDF + Word (.docx) + düz metin (.txt) + e-kitap (.epub) [+ kapak PDF].

Kullanım:
  python3 -I kitap.py yeni <klasör>                 # örnek kitap.md ile yeni çalışma klasörü
  python3 -I kitap.py denetle <kitap.md>            # yalnızca denetim (âyetleri de çözer)
  python3 -I kitap.py yap <kitap.md> [--bicim pdf,docx,txt,epub] [--kapak] [--kitapcik] [--onizleme] [--zorla]
  python3 -I kitap.py dene <kitap.md> [--sayfa 392-397] [--hepsi]  # bitmiş çıktıları açıp dener, değişen sayfaları resme dizer
  python3 -I kitap.py kapak <kitap.md> [--sayfa N]  # dış kapak (ön + sırt + arka, kesim paylı)
  python3 -I kitap.py sesli <kitap.md> [--ses dfki] [--kari alafasy]  # sesli kitap (M4B + MP3)
  python3 -I kitap.py web <kitap.md>                # etkileşimli web kitap (cikti/web/index.html)
  python3 -I kitap.py tahlil <kitap.md>             # ağır metin: terim sözlüğü, iktibas, tereddüt raporu
  python3 -I kitap.py mukabele <kitap.md>           # defterdeki Arapça alıntılar linkindeki sayfada aynen var mı
  python3 -I kitap.py onay <kitap.md> [--kaydet --tur izah --kisim "…" --uzman "…"]  # uzman onay kaydı

Çıktılar kitap.md'nin yanındaki cikti/ klasörüne yazılır.
"""
import argparse
import shutil
import subprocess
import sys
import time
from pathlib import Path

BURASI = Path(__file__).resolve().parent
sys.path.insert(0, str(BURASI))

from ik import dene, denetim, kaynak  # noqa: E402

SKILL = BURASI.parent


def dosya_adi(k):
    import re
    import unicodedata
    ad = k.meta["baslik"]
    ad = ad.translate(str.maketrans("çğıöşüÇĞİÖŞÜâîûÂÎÛ", "cgiosuCGIOSUaiuAIU"))
    ad = unicodedata.normalize("NFKD", ad).encode("ascii", "ignore").decode()
    ad = re.sub(r"[^A-Za-z0-9]+", "_", ad).strip("_")
    return ad or "kitap"


def yaz_bulgular(k, ek=None):
    bulgular = denetim.denetle(k) + (ek or [])
    for h in k.hatalar:
        print(f"  ✗ {h}")
    for u in k.uyarilar + bulgular:
        print(f"  • {u}")
    return len(k.hatalar)


def hatirlat(yol):
    print(f"\nGetirmeden önce: kitap.py dene {yol.name}  (aç, dene, hata varsa düzelt, sonra getir)")


def komut_yeni(a):
    hedef = Path(a.klasor)
    hedef.mkdir(parents=True, exist_ok=True)
    km = hedef / "kitap.md"
    if km.exists():
        print(f"{km} zaten var; dokunulmadı.")
        return 1
    shutil.copy(SKILL / "assets" / "sablon" / "kitap.md", km)
    print(f"Oluşturuldu: {km}")
    return 0


def komut_denetle(a):
    k = kaynak.oku(a.kitap, cevrimdisi=a.cevrimdisi)
    print(f"Denetim: {a.kitap}")
    n = yaz_bulgular(k)
    print(f"{'✗ ' + str(n) + ' kesin hata' if n else '✓ kesin hata yok'}; {len(k.uyarilar)} uyarı")
    return 1 if n else 0


def onizleme(pdf: Path, klasor: Path, sayfalar):
    if not shutil.which("pdftoppm"):
        return []
    klasor.mkdir(parents=True, exist_ok=True)
    for f in klasor.glob(pdf.stem + "-s*.png"):
        f.unlink()
    cikan = []
    for s in sayfalar:
        hedef = klasor / f"{pdf.stem}-s{s:03d}"
        subprocess.run(["pdftoppm", "-r", "70", "-f", str(s), "-l", str(s), "-png", "-singlefile", str(pdf), str(hedef)], capture_output=True)
        if Path(str(hedef) + ".png").exists():
            cikan.append(Path(str(hedef) + ".png"))
    try:
        from PIL import Image
        if cikan:
            resimler = [Image.open(c) for c in cikan]
            w = max(r.width for r in resimler)
            h = max(r.height for r in resimler)
            sutun = 4
            satir = (len(resimler) + sutun - 1) // sutun
            tuval = Image.new("RGB", (sutun * (w + 12) + 12, satir * (h + 12) + 12), (180, 180, 180))
            for i, r in enumerate(resimler):
                tuval.paste(r, (12 + (i % sutun) * (w + 12), 12 + (i // sutun) * (h + 12)))
            tablo = klasor / f"{pdf.stem}-sayfalar.png"
            tuval.save(tablo)
            return [tablo] + cikan
    except ImportError:
        pass
    return cikan


def komut_yap(a):
    t0 = time.time()
    yol = Path(a.kitap).resolve()
    iz = dene.kaynak_izi(yol)
    k = kaynak.oku(yol, cevrimdisi=a.cevrimdisi)
    print(f"Denetim: {yol.name}")
    n = yaz_bulgular(k)
    if n and not a.zorla:
        print(f"\n✗ {n} kesin hata var; derlenmedi. Düzeltip yeniden çalıştırın (yalnızca görünüşe bakmak için --zorla).")
        return 1
    bicimler = [b.strip().lower() for b in a.bicim.split(",") if b.strip()]
    cikti = yol.parent / "cikti"
    cikti.mkdir(exist_ok=True)
    ad = dosya_adi(k)
    ozet = []
    pdf_bilgi = None
    kesin = {}

    def kaydet():
        dene.kaydet(cikti, [f for f in cikti.glob(ad + "*") if f.is_file() and f.stat().st_mtime >= t0 - 1], iz, kesin)

    def basilmaz(dosya, hatalar):
        """Üretilen PDF'in kesin hatalarını özete ve dene'nin kaydına yazar. Hata varsa ve --zorla denmediyse derleme burada durur."""
        ozet.extend(f"       ✗ {h}" for h in hatalar)
        kesin[dosya.name] = hatalar
        if not hatalar or a.zorla:
            return False
        kaydet()
        print("\n" + "\n".join(ozet))
        print(f"\n✗ Son yazılan PDF'te {len(hatalar)} kesin hata var: bu dosya basılmaz. Gerisi üretilmedi (yalnızca görünüşe bakmak için --zorla).")
        return True

    if "pdf" in bicimler:
        from ik import pdf
        hedef = cikti / f"{ad}.pdf"
        pdf_bilgi = pdf.uret(k, hedef)
        dz = pdf_bilgi['duzen']
        ozet.append(f"PDF  : {hedef}  ({pdf_bilgi['sayfa']} sayfa, boy {dz.adi()}, {dz.cilt['ad']}, "
                    f"metin yazı tipi {pdf_bilgi['yazi_tipi']})")
        for nt in pdf_bilgi["notlar"]:
            ozet.append(f"       not: {nt}")
        for b in denetim.pdf_denetle(hedef, k, pdf_bilgi):
            ozet.append(f"       • {b}")
        if basilmaz(hedef, k.hatalar[n:]):
            return 1
        if a.onizleme:
            secili = denetim.onizleme_sayfalari(pdf_bilgi)
            resimler = onizleme(hedef, yol.parent / "onizleme", secili)
            if resimler:
                ozet.append(f"       önizleme: {resimler[0]}")
    if "docx" in bicimler or "word" in bicimler:
        from ik import word
        hedef = cikti / f"{ad}.docx"
        bilgi = word.uret(k, hedef, pdf_bilgi)
        ozet.append(f"Word : {hedef}  ({bilgi['bolum']} bölüm, {bilgi['dipnot']} dipnot, gömülü yazı tipleri: {', '.join(bilgi['gomulu']) or 'yok'})")
        for nt in bilgi["notlar"]:
            ozet.append(f"       not: {nt}")
    if "txt" in bicimler:
        from ik import metin
        hedef = cikti / f"{ad}.txt"
        bilgi = metin.uret(k, hedef)
        ozet.append(f"TXT  : {hedef}  ({bilgi['satir']} satır, UTF-8)")
    if "epub" in bicimler:
        from ik import epub
        hedef = cikti / f"{ad}.epub"
        bilgi = epub.uret(k, hedef)
        ozet.append(f"EPUB : {hedef}  ({bilgi['bolum']} bölüm, {bilgi['boyut'] / 1024 / 1024:.1f} MB, "
                    f"{'kapak resimli' if bilgi['kapak'] else 'kapaksız'})")
        for nt in bilgi["notlar"]:
            ozet.append(f"       not: {nt}")
    if a.kitapcik:
        from ik import kitapcik
        hedef = cikti / f"{ad}_kitapcik.pdf"
        bilgi = kitapcik.uret(k, hedef, k.meta.get("kitapcik_kagit") or "a4", k.meta.get("kitapcik_deste") or 0)
        ozet.append(f"Kitapçık: {hedef}  ({bilgi['sayfa']} sayfa → {bilgi['kagit']} yaprak {str(k.meta.get('kitapcik_kagit') or 'a4').upper()}, "
                    f"katlanınca {bilgi['kitap_olcu'][0]}×{bilgi['kitap_olcu'][1]} mm"
                    + (f", {bilgi['deste']} deste" if bilgi["deste"] > 1 else "") + ")")
        ozet.append("       yazdırırken: çift taraflı, KISA kenardan çevir, gerçek boyut (%100); yaprakları sırayla üst üste koyup ortadan katla, sırttan zımbala")
        if basilmaz(hedef, denetim.dipnot_denetle(k, bilgi, "kitapçığın")):  # sayfaları ayrı dizilir, ayrı sınanır
            return 1
    if a.kapak:
        from ik import kapak
        sayfa = pdf_bilgi["sayfa"] if pdf_bilgi else None
        hedef = cikti / f"{ad}_kapak.pdf"
        bilgi = kapak.uret(k, hedef, sayfa)
        ozet.append(f"Kapak: {hedef}  (sırt {bilgi['sirt']:.1f} mm, açık ölçü {bilgi['gen']:.1f}×{bilgi['yuk']:.1f} mm kesim payı dahil)")
        for nt in bilgi["notlar"]:
            ozet.append(f"       not: {nt}")
    kaydet()
    print("\n" + "\n".join(ozet))
    print(f"\nSüre: {time.time() - t0:.1f} sn")
    hatirlat(yol)
    return 0


def komut_sesli(a):
    """Sesli kitap: bölüm işaretli M4B + bölüm bölüm MP3 (yapay Türkçe ses, âyetlerde kârî tilâveti)."""
    from ik import sesli
    t0 = time.time()
    yol = Path(a.kitap).resolve()
    iz = dene.kaynak_izi(yol)
    k = kaynak.oku(yol, cevrimdisi=a.cevrimdisi)
    n = yaz_bulgular(k)
    if n and not a.zorla:
        print(f"\n✗ {n} kesin hata var; seslendirilmedi.")
        return 1
    cikti = yol.parent / "cikti"
    cikti.mkdir(exist_ok=True)
    hedef = cikti / f"{dosya_adi(k)}.m4b"
    print("Seslendiriliyor (ilk kullanımda ses modeli ~63 MB indirilir)…", flush=True)
    b = sesli.uret(k, hedef, ses=a.ses, kari=a.kari, tilavet=not a.tilavetsiz, mp3=not a.mp3siz)
    dk, sn = divmod(int(b["sure"]), 60)
    print(f"Sesli kitap: {hedef}  ({dk} dk {sn} sn, {b['bolum']} bölüm işaretli; ses {b['ses']}"
          + (f", tilâvet {b['kari']}" if b["kari"] else "") + ")")
    if b["mp3"]:
        print(f"MP3  : {b['mp3'][0].parent}/  ({len(b['mp3'])} dosya)")
    for nt in b["notlar"]:
        print(f"       not: {nt}")
    print(f"\nSüre: {time.time() - t0:.1f} sn")
    dene.kaydet(cikti, [hedef], iz)
    hatirlat(yol)
    return 0


def komut_web(a):
    """Etkileşimli web kitap: cikti/web/index.html (+ ses/)."""
    from ik import web
    t0 = time.time()
    yol = Path(a.kitap).resolve()
    iz = dene.kaynak_izi(yol)
    k = kaynak.oku(yol, cevrimdisi=a.cevrimdisi)
    n = yaz_bulgular(k)
    if n and not a.zorla:
        print(f"\n✗ {n} kesin hata var; web kitap üretilmedi.")
        return 1
    cikti = yol.parent / "cikti"
    cikti.mkdir(exist_ok=True)
    m4b = cikti / f"{dosya_adi(k)}.m4b"
    b = web.uret(k, cikti / "web", tilavet=not a.tilavetsiz, kari=a.kari, sesli_dosya=None if a.anlatimsiz else m4b)
    print(f"Web  : {b['dosya']}  ({b['bolum']} bölüm, {b['boyut'] / 1024 / 1024:.1f} MB; "
          f"{b['tilavet']} âyet tilâveti; sesli anlatım {'var' if b['sesli'] else 'yok (önce: kitap.py sesli)'})")
    for nt in b["notlar"]:
        print(f"       not: {nt}")
    print("       index.html tek başına açılır; ses için ses/ klasörüyle birlikte taşıyın ya da yayımlayın.")
    print(f"\nSüre: {time.time() - t0:.1f} sn")
    dene.kaydet(cikti, [Path(b["dosya"])], iz)
    hatirlat(yol)
    return 0


def komut_dene(a):
    """Önce aç, kendin dene, hata varsa düzelt, sonra getir: ilk iki adımın mekanik kısmı."""
    t0 = time.time()
    yol = Path(a.kitap).resolve()
    secili = []
    for p in (a.sayfa or "").replace("–", "-").split(","):
        if p.strip():
            bas, _, son = p.partition("-")
            secili += range(int(bas), int(son or bas) + 1)
    k = kaynak.oku(yol, cevrimdisi=True)
    r = dene.dene(k, yol, dosya_adi(k), secili, a.hepsi)
    print("\n".join(r.satirlar))
    if r.resimler:
        print("\nŞimdi aç ve bak:\n" + "\n".join(f"  {f}" for f in r.resimler))
    print(f"\n{'✗ ' + str(r.hata) + ' hata: düzelt, yeniden üret, yeniden dene' if r.hata else '✓ mekanik hata yok; resimlere bakmadan getirme'}"
          f"  ({time.time() - t0:.0f} sn)")
    return 1 if r.hata else 0


def komut_kapak(a):
    from ik import kapak
    yol = Path(a.kitap).resolve()
    iz = dene.kaynak_izi(yol)
    k = kaynak.oku(yol, cevrimdisi=a.cevrimdisi)
    cikti = yol.parent / "cikti"
    cikti.mkdir(exist_ok=True)
    sayfa = a.sayfa
    if not sayfa:
        pdfler = sorted(cikti.glob(f"{dosya_adi(k)}.pdf"))
        if pdfler:
            try:
                from pypdf import PdfReader
                sayfa = len(PdfReader(str(pdfler[0])).pages)
            except ImportError:
                import re
                import subprocess
                o = subprocess.run(["pdfinfo", str(pdfler[0])], capture_output=True, text=True).stdout
                m = re.search(r"Pages:\s+(\d+)", o)
                sayfa = int(m.group(1)) if m else None
    hedef = cikti / f"{dosya_adi(k)}_kapak.pdf"
    bilgi = kapak.uret(k, hedef, sayfa)
    dene.kaydet(cikti, [hedef], iz)
    print(f"Kapak: {hedef}  (sırt {bilgi['sirt']:.1f} mm; açık ölçü {bilgi['gen']:.1f}×{bilgi['yuk']:.1f} mm)")
    for nt in bilgi["notlar"]:
        print(f"  not: {nt}")
    return 0


def komut_kontrol(a):
    """Gerekli kütüphaneleri ve yazı tiplerini denetler; eksik Python paketlerini kurar."""
    import importlib
    import shutil
    import subprocess
    from ik.dipnot import SURUM
    eksik = []
    for modul, paket in (("weasyprint", "weasyprint"), ("docx", "python-docx"), ("pyphen", "pyphen"),
                         ("yaml", "pyyaml"), ("PIL", "pillow"), ("pypdf", "pypdf"), ("fontTools", "fonttools"), ("segno", "segno")):
        try:
            importlib.import_module(modul)
        except ImportError:
            eksik.append(paket if paket != "weasyprint" else f"{paket}=={SURUM}.*")  # dipnot düzeltmesi bu sürüm içindir
    if eksik:
        print("Kuruluyor:", " ".join(eksik))
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", *eksik])
    from ik.yazitipi import YaziTipleri
    yt = YaziTipleri("Gentium Book Plus")
    print(f"Metin yazı tipi : {yt.metin}")
    print(f"Kur'ân hattı    : {'KFGQPC Hafs (Medine Mushafı)' if yt.qpc else 'Amiri Quran (Hafs indirilemedi)'}")
    print("Arapça          : Amiri (künyede arapca_yazi_tipi ile Scheherazade New; ikisi de skill içinde)")
    for arac, ne, pk in (("pdftoppm", "önizleme", "poppler-utils"), ("pdffonts", "yazı tipi denetimi", "poppler-utils"),
                         ("soffice", "Word dosyasını gözle kontrol", "libreoffice-writer")):
        durum = "var" if shutil.which(arac) else f"yok → apt-get install {pk}"
        print(f"{arac:<16}: {durum} ({ne})")
    for nt in yt.notlar:
        print("not:", nt)
    return 0


def komut_kaynaklar(a):
    """Hadis, âlim sözü, dua ve alıntıların kaynak raporu: Şâmile ile tek tek doğrulamak için kontrol listesi."""
    from ik.satir import duz
    yol = Path(a.kitap).resolve()
    k = kaynak.oku(yol, cevrimdisi=a.cevrimdisi)
    turler = {"hadis": "Hadis", "soz": "Söz", "dua": "Dua", "alinti": "Alıntı", "siir": "Şiir"}
    satirlar = []
    kisa = lambda s, n=70: (s[:n] + "…") if len(s) > n else s  # noqa: E731
    for b in k.bloklar:
        if b["tur"] == "paralel":  # iki dilli kutu: Arapça asıl metin kaynağıyla doğrulanır
            satirlar.append((str(b["satir"]), "İki dilli metin", duz(b.get("tr_baslik") or "", k),
                             kisa(" ".join(b["ar"])), kisa(duz(" ".join(b["tr"]), k)), b.get("kaynak") or ""))
            continue
        if b["tur"] != "kutu" or b["kutu"] not in turler:
            continue
        ar = " ".join(o[1] for o in b["ogeler"] if o[0] == "ar")
        tr = " ".join(o[1] if isinstance(o[1], str) else " / ".join(o[1]) for o in b["ogeler"] if o[0] in ("tr", "misra", "beyit"))
        yer = "açılış" if b["kisim"] == "acilis" else str(b["satir"])
        satirlar.append((yer, turler[b["kutu"]], duz(b.get("baslik") or "", k), kisa(ar), kisa(duz(tr, k)), b.get("kaynak") or ""))
    cikti = yol.parent / "cikti"
    cikti.mkdir(exist_ok=True)
    rapor = cikti / "kaynak-raporu.md"
    t = [f"# Kaynak raporu: {k.meta['baslik']}", "",
         "Her satırı Şâmile'de (shamela_find) arayıp doğrulayın: metin kaynaktakiyle aynı mı, kitap/bab/numara doğru mu, "
         "sıhhat hükmü varsa kime ait? Sonucu son sütuna yazın (✓ doğru, ✗ düzelt, ? bulunamadı).", "",
         "| # | Satır | Tür | Başlık / Kişi | Arapça (başı) | Türkçe (başı) | Kaynak | Doğrulama |",
         "|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(satirlar, 1):
        hucre = [x.replace("|", "\\|") for x in r]
        eksik = " ⚠ kaynak yok" if not r[5] else ""
        t.append(f"| {i} | {hucre[0]} | {hucre[1]} | {hucre[2]} | {hucre[3]} | {hucre[4]} | {hucre[5]}{eksik} | |")
    if not satirlar:
        t.append("| – | | | | | | Kitapta hadis, söz, dua ya da alıntı kutusu yok. | |")
    rapor.write_text("\n".join(t) + "\n", encoding="utf-8")
    sayim = {}
    for r in satirlar:
        sayim[r[1]] = sayim.get(r[1], 0) + 1
    print(f"Rapor: {rapor}")
    print("  " + (", ".join(f"{v} {a.replace('İ', 'i').lower()}" for a, v in sayim.items()) or "doğrulanacak nakil yok"))
    kaynaksiz = [r for r in satirlar if not r[5] and r[1] != "Şiir"]
    if kaynaksiz:
        print(f"  • {len(kaynaksiz)} nakilde kaynak yazılmamış: satır " + ", ".join(r[0] for r in kaynaksiz))
    return 0


def komut_tahlil(a):
    """Tercüme denetimi: sözlük terimleri karşılanmış mı, tutarlı mı; iktibas adayları; tereddüt listesi."""
    from ik import tahlil
    yol = Path(a.kitap).resolve()
    k = kaynak.oku(yol, cevrimdisi=a.cevrimdisi)
    for h in k.hatalar:
        print(f"  ✗ {h}")
    s = tahlil.tahlil(k, cevrimdisi=a.cevrimdisi)
    cikti = yol.parent / "cikti"
    cikti.mkdir(exist_ok=True)
    rapor = cikti / "tahlil-raporu.md"
    say = tahlil.rapor_yaz(k, s, rapor)
    print(f"Rapor: {rapor}")
    print(f"  {say['birim']} birim, {say['terim']} terim eşleşmesi; {say['eksik']} terim karşılıksız, "
          f"{say['tutarsiz']} terim tutarsız, {say['tercih']} tercih/kalıp ifadesi, "
          f"{say['iktibas']} iktibas adayı, {say['tereddut']} tereddüt")
    if say["nispet"]:
        print(f"  • izahta müellife nispet: {say['nispet']} terimin Arapçası açıklanan metinde yok; raporun "
              "'İzahta müellife nispet' bölümüne bakın")
    if say["kesin"] or say["ipucu"]:
        print(f"  • mekanik karşılaştırma: {say['kesin']} sayılabilen fark (✗), {say['ipucu']} ipucu (?); raporun "
              "'Mekanik karşılaştırma' bölümüne bakın, bakılıp doğru bulunanı sozluk.yaml'a yazın")
    if say["kaynak"]:
        ky = say["kaynak"]
        print(f"  {'✗' if ky['fark'] else '✓'} kitaptaki Arapça ile arapca-metin.md: {ky['kelime']} kelime, {ky['ayet']} âyet, "
              + (f"{len(ky['fark'])} fark (raporda)" if ky["fark"] else "fark yok"))
    if say["eksik"] or say["tutarsiz"] or say["tereddut"]:
        print("  • Raporu okuyun: ✗ satırları ya düzeltin ya bilinçli tercihse kitap klasöründeki sozluk.yaml'a işleyin.")
    return 0


def komut_mukabele(a):
    """Mukabele: kaynak defterindeki her Arapça alıntı, linkindeki Şâmile sayfasıyla harf harf karşılaştırılır."""
    from ik import mukabele
    return mukabele.komut(Path(a.kitap).resolve(), a.defter, a.cevrimdisi)


def komut_onay(a):
    """Uzman onayı: kısımların durumunu listeler; --kaydet ile bir kısmın onayını (güncel özetiyle) yazar."""
    from ik import onay
    yol = Path(a.kitap).resolve()
    k = kaynak.oku(yol, cevrimdisi=True)
    if a.kaydet:
        if not (a.kisim and a.tur and a.uzman):
            print("--kaydet için --tur, --kisim ve --uzman gerekir")
            return 1
        try:
            r = onay.kaydet(k, a.tur, a.kisim, a.uzman, "duzeltme" if a.duzeltme else "onaylandi", a.not_ or "")
        except ValueError as e:
            print(f"✗ {e}")
            return 1
        print(f"Kaydedildi: {r['tur']} · {r['kisim']} · {r['uzman']} · {r['durum']} · özet {r['ozet']}")
        k = kaynak.oku(yol, cevrimdisi=True)
    if onay.yok_mu(k):
        print("Künyede 'uzman_onayi: yok': kitap uzman onayı olmadan yayımlanacak (bilinçli beyan). TASLAK işareti "
              "basılmaz; künyede " + ("uzman beyanı var." if onay.beyan_var_mi(k) else "standart beyan otomatik eklenir."))
    elif not onay.gerekli_mi(k):
        print("Not: künyede 'uzman_onayi: gerekli' yok; onay kaydı tutulur ama çıktılara TASLAK işareti basılmaz.")
    satirlar = onay.durumlar(k)
    if not satirlar:
        print("Onaya tabi kısım yok.")
        return 0
    isaret = {"onaylı": "✓", "değişti": "!", "düzeltme": "✗", "bekliyor": "·"}
    for b, r, d in satirlar:
        ek = f" — {r.get('uzman')}, {r.get('tarih')}" if r else ""
        print(f"  {isaret[d]} [{b['tur']}] {b['kisim']} (satır {b['satir']}, özet {b['ozet']}): {d}{ek}")
    n = sum(1 for x in satirlar if x[2] == "onaylı")
    if onay.yok_mu(k):
        print(f"{n}/{len(satirlar)} kısım onaylı; uzman_onayi: yok olduğu için kitap TASLAK sayılmaz")
    else:
        print(f"{n}/{len(satirlar)} kısım onaylı" + ("" if n == len(satirlar) else "; kitap TASLAK sayılır"))
    return 0


def komut_boylar(a):
    from ik.duzen import boy_listesi
    print(boy_listesi())
    return 0


def main():
    p = argparse.ArgumentParser(description="İslâmî kitap: kitap.md → baskıya hazır PDF, Word, TXT ve EPUB")
    alt = p.add_subparsers(dest="komut", required=True)
    y = alt.add_parser("yeni")
    y.add_argument("klasor")
    y.set_defaults(f=komut_yeni)
    d = alt.add_parser("denetle")
    d.add_argument("kitap")
    d.add_argument("--cevrimdisi", action="store_true")
    d.set_defaults(f=komut_denetle)
    b = alt.add_parser("yap")
    b.add_argument("kitap")
    b.add_argument("--bicim", default="pdf,docx,txt,epub")
    b.add_argument("--kapak", action="store_true")
    b.add_argument("--onizleme", action="store_true")
    b.add_argument("--kitapcik", action="store_true", help="evde yazdırmak için A4'e 2'li kitapçık PDF'i de üret")
    b.add_argument("--zorla", action="store_true")
    b.add_argument("--cevrimdisi", action="store_true")
    b.set_defaults(f=komut_yap)
    dn = alt.add_parser("dene", help="bitmiş çıktıları okuyucu gibi açıp dener; değişen sayfaları resme dizer")
    dn.add_argument("kitap")
    dn.add_argument("--sayfa", help="yalnız bu PDF sayfalarına yakından bak: 392-397 ya da 12,40-43")
    dn.add_argument("--hepsi", action="store_true", help="değişeni değil, bütün sayfaları resme diz")
    dn.set_defaults(f=komut_dene)
    c = alt.add_parser("kapak")
    c.add_argument("kitap")
    c.add_argument("--sayfa", type=int)
    c.add_argument("--cevrimdisi", action="store_true")
    c.set_defaults(f=komut_kapak)
    kt = alt.add_parser("kontrol", help="bağımlılıkları ve yazı tiplerini denetler")
    kt.set_defaults(f=komut_kontrol)
    kr = alt.add_parser("kaynaklar", help="hadis, söz, dua ve alıntıların doğrulama listesini çıkarır")
    kr.add_argument("kitap")
    kr.add_argument("--cevrimdisi", action="store_true")
    kr.set_defaults(f=komut_kaynaklar)
    sl = alt.add_parser("sesli", help="sesli kitap: M4B (bölüm işaretli) + bölüm bölüm MP3")
    sl.add_argument("kitap")
    sl.add_argument("--ses", default="dfki", help="Piper Türkçe ses: dfki (kadın) | fahrettin | fettah")
    sl.add_argument("--kari", default="alafasy", help="âyet tilâveti: alafasy | husari | minsavi | abdulbasit | sudeys")
    sl.add_argument("--tilavetsiz", action="store_true", help="âyetlerde tilâvet koyma, yalnız meali oku")
    sl.add_argument("--mp3siz", action="store_true", help="bölüm bölüm MP3 üretme")
    sl.add_argument("--zorla", action="store_true")
    sl.add_argument("--cevrimdisi", action="store_true")
    sl.set_defaults(f=komut_sesli)
    w = alt.add_parser("web", help="etkileşimli web kitap (içindekiler, arama, dipnot, tilâvet, sesli anlatım)")
    w.add_argument("kitap")
    w.add_argument("--kari", default="alafasy")
    w.add_argument("--tilavetsiz", action="store_true")
    w.add_argument("--anlatimsiz", action="store_true", help="sesli kitap varsa bile anlatımı ekleme")
    w.add_argument("--zorla", action="store_true")
    w.add_argument("--cevrimdisi", action="store_true")
    w.set_defaults(f=komut_web)
    th = alt.add_parser("tahlil", help="ağır metin tercümesi: terim, tercih kalıbı, iktibas ve tereddüt raporu")
    th.add_argument("kitap")
    th.add_argument("--cevrimdisi", action="store_true")
    th.set_defaults(f=komut_tahlil)
    mk = alt.add_parser("mukabele", help="kaynak defterindeki Arapça alıntıları linkindeki Şâmile sayfasıyla harf harf karşılaştırır")
    mk.add_argument("kitap", help="kitap.md (kitapta basılan Arapça da sınanır) ya da yalnız defterin kendisi (.yaml)")
    mk.add_argument("--defter", action="append", help="defter başka yerdeyse yolu (birden çok kez verilebilir)")
    mk.add_argument("--cevrimdisi", action="store_true", help="yalnız daha önce indirilmiş sayfalarla karşılaştır")
    mk.set_defaults(f=komut_mukabele)
    on = alt.add_parser("onay", help="uzman onayı: kısımların durumu; --kaydet ile onay yazar")
    on.add_argument("kitap")
    on.add_argument("--kaydet", action="store_true", help="bir kısmın onayını yaz (yalnız uzman onay verdiyse)")
    on.add_argument("--tur", choices=["tercume", "izah", "bolum"])
    on.add_argument("--kisim", help="kısmın adı, listede göründüğü gibi")
    on.add_argument("--uzman", help="onaylayan uzmanın adı")
    on.add_argument("--duzeltme", action="store_true", help="onay yerine düzeltme isteği kaydet")
    on.add_argument("--not", dest="not_", help="uzmanın notu")
    on.set_defaults(f=komut_onay)
    bl = alt.add_parser("boylar", help="kitap boylarını ve cilt türlerini listeler")
    bl.set_defaults(f=komut_boylar)
    a = p.parse_args()
    sys.exit(a.f(a))


if __name__ == "__main__":
    main()
