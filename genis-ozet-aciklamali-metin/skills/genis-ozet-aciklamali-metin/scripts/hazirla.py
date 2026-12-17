# hazirla.py — tek komutla teslime hazırlık: denetim → Word derleme → doğrulama → PDF → önizleme → teslim özeti
# Kullanım: python3 -I hazirla.py [iş_klasörü] [ozet|metin|both] [--kaynak <dosya>] [--atla <regex>] [--zorla] [--pdfsiz]
#   iş_klasörü varsayılan "is": içerik is/icerik/, kaynak is/kaynak.txt (yalnızca Geniş Özet yapılıyorsa
#   is/kaynak_temiz.txt). Çıktılar: is/cikti/*.docx, is/pdf/*.pdf, is/onizleme/*.jpg, denetim raporu is/denetim.txt.
#   check.py kesin hata (✗) bulursa derlemeden durur; --zorla ile yine de derlenir (kaynak yoksa denetim atlanır).
#   Çıkış kodu: 0 = teslime hazır, 1 = bir adım başarısız, 2 = kesin hata var, derlenmedi.
import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

ap = argparse.ArgumentParser(description="Denetle, derle, doğrula, PDF'e çevir, önizleme üret.")
ap.add_argument("is_klasoru", nargs="?", default="is", help="çalışma klasörü (varsayılan: is)")
ap.add_argument("tur", nargs="?", default="both", choices=["ozet", "metin", "both"], help="hangi belge (varsayılan: ikisi)")
ap.add_argument("--kaynak", help="denetimin esas alacağı kaynak metin (varsayılan: is/kaynak.txt)")
ap.add_argument("--atla", help="check.py'nin atlayacağı satırların regex'i (sayfa başlıkları)")
ap.add_argument("--zorla", action="store_true", help="kesin hata olsa da derle")
ap.add_argument("--pdfsiz", action="store_true", help="PDF ve önizleme üretme")
a = ap.parse_args()

work = Path(a.is_klasoru).resolve()
icerik = work / "icerik"
show = lambda p: os.path.relpath(p) if str(Path(p).resolve()).startswith(os.getcwd() + os.sep) else str(p)
line = "=" * 70


def step(title):
    print(f"\n{line}\n{title}\n{line}", flush=True)


def run(cmd, **kw):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, **kw)
    except (OSError, subprocess.SubprocessError) as e:
        return subprocess.CompletedProcess(cmd, 1, "", f"{type(e).__name__}: {e}")


if not icerik.is_dir():
    sys.exit(f"İçerik klasörü yok: {show(icerik)}")
has_metin = any(icerik.glob("metin*.txt")) and a.tur != "ozet"
has_ozet = any(icerik.glob("ozet*.txt")) and a.tur != "metin"
if not (has_metin or has_ozet):
    sys.exit(f"{show(icerik)} içinde {'ozet' if a.tur == 'ozet' else 'metin' if a.tur == 'metin' else 'ozet ya da metin'}*.txt yok")

# ------------------------------------------------------------------ 1) denetim
step("1/5 DENETİM (check.py)")
if a.kaynak:
    kaynak = Path(a.kaynak)
else:
    adaylar = ([work / "kaynak_temiz.txt"] if not has_metin else []) + [work / "kaynak.txt", work / "kaynak_temiz.txt"]
    kaynak = next((p for p in adaylar if p.exists()), None)
errors = review = None
if kaynak is None or not kaynak.exists():
    if not a.zorla:
        sys.exit(f"Kaynak metin bulunamadı ({show(work / 'kaynak.txt')}). --kaynak ile ver; denetimsiz derlemek için --zorla.")
    print("Kaynak yok: denetim atlandı (--zorla).")
else:
    r = run([sys.executable, "-I", str(HERE / "check.py"), str(kaynak), str(icerik)] + ([a.atla] if a.atla else []))
    report = work / "denetim.txt"
    report.write_text(r.stdout + r.stderr, encoding="utf-8")
    if r.returncode not in (0, 2):
        print(r.stdout[-3000:] + r.stderr[-3000:])
        sys.exit("check.py çalışmadı (yukarıdaki hata).")
    out = r.stdout.splitlines()
    for i, x in enumerate(out):
        if x.startswith("✗"):
            print(x)
            for y in out[i + 1:]:
                if not y.startswith("    "):
                    break
                print(y)
        elif x.startswith("•"):
            print(x)
    sonuc = next((x for x in out if x.startswith("SONUÇ")), "SONUÇ: ?")
    errors = int((re.search(r"(\d+) kesin hata", sonuc) or [0, 0])[1])
    review = int((re.search(r"(\d+) incelenecek", sonuc) or [0, 0])[1])
    print(f"{sonuc}  → tam rapor: {show(report)}")
    if r.returncode == 2 and not a.zorla:
        print("\nKesin hatalar (✗) düzeltilmeden derlenmedi. Düzeltip yeniden çalıştır (yine de derlemek için --zorla).")
        sys.exit(2)

# ------------------------------------------------------------------ 2) derleme
step("2/5 DERLEME (build.js)")
node = shutil.which("node")
if not node:
    sys.exit("node bulunamadı: Node.js kur (https://nodejs.org) ya da ortamın paket yöneticisiyle yükle.")
env = os.environ.copy()
if not env.get("NODE_PATH"):
    npm = shutil.which("npm")
    root = run([npm, "root", "-g"], timeout=60).stdout.strip() if npm else ""
    if root:
        env["NODE_PATH"] = root
cikti = work / "cikti"
r = run([node, str(HERE / "build.js"), str(icerik), str(cikti), a.tur], env=env, timeout=900)
print((r.stdout + r.stderr).strip())
if r.returncode != 0:
    sys.exit("Derleme başarısız (yukarıdaki hata). İçerik satırını düzeltip yeniden çalıştır.")
built = [(Path(m.group(1)), m.group(2)) for m in re.finditer(r"^yazıldı: (.+?\.docx)  \((.*)\)$", r.stdout, re.M)]
docs = [d for d, _ in built]
if not docs:
    sys.exit("build.js belge yazmadı.")

# ------------------------------------------------------------------ 3) doğrulama
step("3/5 DOĞRULAMA (docx skill'inin validate.py'si)")


def find_validator():
    """docx skill'inin doğrulayıcısı: skill klasörlerinde sınırlı derinlikte aranır (ev dizini ya da / taranmaz)."""
    home = Path.home()
    roots = [Path("/mnt/skills"), home / ".claude" / "skills", home / ".claude" / "plugins", HERE.parents[1], HERE.parents[2]]
    want = os.path.join("docx", "scripts", "office")
    for root in dict.fromkeys(r.resolve() for r in roots if r.is_dir()):
        if root in (home.resolve(), Path("/")):
            continue
        depth0 = len(root.parts)
        for dirpath, dirnames, filenames in os.walk(root):
            if dirpath.endswith(want) and "validate.py" in filenames:
                return Path(dirpath) / "validate.py"
            dirnames[:] = [] if len(Path(dirpath).parts) - depth0 >= 8 else \
                [d for d in dirnames if not d.startswith(".") and d != "node_modules"]
    return None


validator = find_validator()
valid_note = ""
if not validator:
    valid_note = "docx doğrulayıcısı bulunamadı; doğrulama atlandı."
    print(valid_note)
else:
    for d in docs:
        r = run([sys.executable, "office/validate.py", str(d)], cwd=str(validator.parent.parent), timeout=300)
        msg = (r.stdout + r.stderr).strip()
        print(f"{d.name}: {msg.splitlines()[-1] if msg else r.returncode}")
        if r.returncode != 0:
            print(msg[-3000:])
            sys.exit(f"Doğrulama başarısız: {show(d)}. Hata satırını içerikte ya da build.js'te bul ve yeniden derle.")

# ------------------------------------------------------------------ 4) PDF
pdfs, pages, picks, pdf_notes = {}, {}, {}, []
if a.pdfsiz:
    print("\n(PDF ve önizleme istenmedi: --pdfsiz)")
else:
    step("4/5 PDF (to_pdf.py)")
    pdfdir = work / "pdf"
    r = run([sys.executable, "-I", str(HERE / "to_pdf.py"), *map(str, docs), "--outdir", str(pdfdir)], timeout=3600)
    print((r.stdout + r.stderr).strip())
    if r.returncode != 0:
        pdf_notes.append("PDF üretilemedi (yukarıdaki hata); yalnızca Word belgeleri teslim edilir ve bu kullanıcıya söylenir.")
    cur = None
    for x in r.stdout.splitlines():
        m = re.match(r"PDF: (.+?\.pdf)(?: · (\d+) sayfa)?$", x)
        if m:
            cur = Path(m.group(1))
            pdfs[cur.stem] = cur
            pages[cur.stem] = m.group(2)
        elif x.strip().startswith("incelenecek sayfalar:") and cur:
            picks[cur.stem] = re.findall(r"s\.(\d+) \(([^)]*)\)", x)
        elif x.startswith("Not: "):
            pdf_notes.append(x[5:])

# ------------------------------------------------------------------ 5) önizleme
sheets, singles = {}, {}
if pdfs:
    step("5/5 ÖNİZLEME (incelenecek sayfalar)")
    prev = work / "onizleme"
    prev.mkdir(parents=True, exist_ok=True)
    pdftoppm = shutil.which("pdftoppm")
    if not pdftoppm:
        pdf_notes.append("pdftoppm yok (poppler-utils): önizleme üretilmedi; PDF'i başka yolla görüntüle.")
    for stem, pdf in pdfs.items():
        if not pdftoppm:
            break
        for old in prev.glob(f"{stem}-*.jpg"):
            old.unlink()
        imgs = []
        for n, label in picks.get(stem, []):
            out = prev / f"{stem}-s{n}"
            if run([pdftoppm, "-jpeg", "-r", "70", "-f", n, "-l", n, "-singlefile", str(pdf), str(out)], timeout=120).returncode == 0:
                imgs.append((n, label, out.with_suffix(".jpg")))
        singles[stem] = imgs
        try:  # tek bakışta görmek için hepsi bir sayfada
            from PIL import Image, ImageDraw, ImageFont
            try:
                font = ImageFont.truetype("DejaVuSans.ttf", 15)
            except OSError:
                font = ImageFont.load_default()
            thumbs = []
            for n, label, p in imgs:
                im = Image.open(p).convert("RGB")
                im.thumbnail((460, 650))
                thumbs.append((f"s.{n} · {label.replace('✎ ', '')}", im))
            if thumbs:
                cols = min(4, len(thumbs))
                rows = (len(thumbs) + cols - 1) // cols
                w, h = 460, 650 + 22
                sheet = Image.new("RGB", (cols * w + (cols + 1) * 10, rows * h + (rows + 1) * 10), "#9a9a9a")
                draw = ImageDraw.Draw(sheet)
                for i, (cap, im) in enumerate(thumbs):
                    x, y = 10 + (i % cols) * (w + 10), 10 + (i // cols) * (h + 10)
                    sheet.paste(im, (x + (w - im.width) // 2, y + 22))
                    draw.text((x + 4, y + 3), cap[:60], fill="black", font=font)
                sheets[stem] = prev / f"{stem}-sayfalar.jpg"
                sheet.save(sheets[stem], quality=85)
        except Exception:
            pass
        print(f"{stem}: " + (f"{show(sheets[stem])} (tek bakış) · " if stem in sheets else "")
              + ", ".join(show(p) for _, _, p in imgs))

# ------------------------------------------------------------------ özet
print(f"\n{line}\nTESLİM ÖZETİ\n{line}")
for d, counts in built:
    stem = d.stem
    sayfa = f"{pages[stem]} sayfa · " if pages.get(stem) else ""
    print(f"Word : {show(d)}  ({sayfa}{counts})")
    if stem in pdfs:
        print(f"PDF  : {show(pdfs[stem])}")
    if stem in sheets or singles.get(stem):
        print(f"Bak  : {show(sheets[stem]) if stem in sheets else ', '.join(show(p) for _, _, p in singles[stem])}")
if errors is not None:
    print(f"Denetim: {errors} kesin hata · {review} incelenecek madde → {show(work / 'denetim.txt')}")
for n in ([valid_note] if valid_note else []) + pdf_notes:
    print(f"Not: {n}")
if pdfs:
    print("Önizlemeye bak (kapak, kutular, tablolar, Arapça, dipnotlar); sorun yoksa Word ve PDF dosyalarını teslim et.")
else:
    print("PDF üretilmedi: Word dosyalarını teslim et.")
