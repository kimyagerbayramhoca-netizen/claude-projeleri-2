# to_pdf.py — .docx'i LibreOffice ile PDF'e çevirir: İÇİNDEKİLER ve alanlar güncellenir, H1/H2 başlıkları PDF yer imi
#   olur, sayfa sayısı yazılır. Yazı tipleri PDF'e gömülür; PDF her cihazda aynı görünür.
#   Âyetler için KFGQPC Hafs yazı tipi aranır: kurulu değilse Kur'an yazı tipi kaynağından (QuranHub) bir kez indirilip
#   ~/.cache/genis-ozet/fonts altında saklanır. İndirilemezse âyetler Amiri Quran ile basılır. Word belgesi değişmez.
# Kullanım: python3 -I to_pdf.py <belge.docx> [<belge2.docx> ...] [--outdir <klasör>]
#   --outdir verilmezse PDF, .docx'in yanına yazılır.
import glob
import importlib.util
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import zipfile
from pathlib import Path

HAFS = "KFGQPC HafsEx1 Uthmanic Script"  # build.js'in âyetler için yazdığı ad
QPC_FAMILY = "KFGQPC HAFS Uthmanic Script"  # quran.com QPC metninin yazı tipi (Uthmanic Hafs V22)
QPC_URL = "https://quranhub.b-cdn.net/quran/fonts/qpc-hafs/regular/qpc-hafs.ttf"

args = sys.argv[1:]
outdir = None
if "--outdir" in args:
    i = args.index("--outdir")
    outdir = os.path.abspath(args[i + 1])
    del args[i:i + 2]
docs = [os.path.abspath(a) for a in args]
if not docs or any(not d.lower().endswith(".docx") or not os.path.isfile(d) for d in docs):
    sys.exit("Kullanım: python3 -I to_pdf.py <belge.docx> [...] [--outdir <klasör>]")
if outdir:
    os.makedirs(outdir, exist_ok=True)
pdf_of = lambda d: os.path.join(outdir or os.path.dirname(d), Path(d).stem + ".pdf")


def has_font(name):
    try:
        out = subprocess.run(["fc-list", ":", "family"], capture_output=True, text=True, timeout=30).stdout
    except (OSError, subprocess.SubprocessError):
        return True  # denetlenemiyor: uyarma
    return any(name.lower() in line.lower() for line in out.splitlines())


def qpc_font_dir():
    """QPC Hafs yazı tipinin klasörü: önbellekte yoksa indirilir (yalnızca bu bilgisayarda kullanılır). Olmazsa None."""
    cache = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "genis-ozet" / "fonts"
    ttf = cache / "qpc-hafs.ttf"
    if not ttf.exists():
        try:
            cache.mkdir(parents=True, exist_ok=True)
            part = ttf.with_suffix(".part")
            curl = shutil.which("curl")
            if curl:
                subprocess.run([curl, "-fsSL", "--max-time", "40", "-o", str(part), QPC_URL], check=True,
                               capture_output=True, timeout=60)
            else:
                import urllib.request
                with urllib.request.urlopen(QPC_URL, timeout=40) as r:
                    part.write_bytes(r.read(6_000_000))
            data = part.read_bytes()
            if len(data) < 100_000 or data[:4] not in (b"\x00\x01\x00\x00", b"OTTO", b"true"):
                part.unlink(missing_ok=True)
                return None
            part.replace(ttf)
        except Exception:
            return None
    return str(cache)


def soffice_env():
    """docx skill'inin yardımcısı varsa onu kullan (kapalı AF_UNIX soketleri için ara katman ekler)."""
    roots = ["/mnt/skills", os.path.expanduser("~/.claude"), "/root/.claude"]
    for root in roots:
        for helper in glob.glob(os.path.join(root, "**", "docx", "scripts", "office", "soffice.py"), recursive=True):
            try:
                spec = importlib.util.spec_from_file_location("docx_soffice_helper", helper)
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                return mod.get_soffice_env()
            except Exception:
                continue
    env = os.environ.copy()
    env["SAL_USE_VCLPLUGIN"] = "svp"
    return env


notes = []
tmp = tempfile.mkdtemp(prefix="to_pdf_")
env = soffice_env()

# Yazı tipi yedekleri (yalnızca bu dönüşüm için): Hafs yoksa Amiri Quran; Segoe yerine Noto/DejaVu
if not has_font("Amiri"):
    notes.append("Amiri yüklü değil: hadis ve Arapça satırlar yedek yazı tipiyle basıldı "
                 "(kurmak için: apt-get install -y fonts-hosny-amiri).")
aliases = [("Segoe UI Emoji", ["Noto Color Emoji"]), ("Segoe UI Symbol", ["DejaVu Sans", "Noto Sans Symbols2"])]
extra_dirs = []
if not has_font(HAFS):
    qdir = None if has_font(QPC_FAMILY) else qpc_font_dir()
    if has_font(QPC_FAMILY) or qdir:
        extra_dirs += [qdir] if qdir else []
        aliases.append((HAFS, [QPC_FAMILY, "Amiri Quran"]))
    else:
        aliases.append((HAFS, ["Amiri Quran", "Amiri"]))
        notes.append("KFGQPC Hafs yazı tipi bulunamadı ve indirilemedi: PDF'te âyetler Amiri Quran ile basıldı "
                     "(âyet numaraları süslü halka içinde değil, düz rakamla görünür). Word belgesi değişmez.")
conf = os.path.join(tmp, "fonts.conf")
with open(conf, "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0"?>\n<!DOCTYPE fontconfig SYSTEM "fonts.dtd">\n<fontconfig>\n')
    base = os.environ.get("FONTCONFIG_FILE") or "/etc/fonts/fonts.conf"
    f.write(f'  <include ignore_missing="yes">{base}</include>\n')
    for d in extra_dirs:
        f.write(f"  <dir>{d}</dir>\n")
    for fam, prefs in aliases:
        f.write(f'  <alias binding="same"><family>{fam}</family><prefer>'
                + "".join(f"<family>{p}</family>" for p in prefs) + "</prefer></alias>\n")
    f.write("</fontconfig>\n")
env["FONTCONFIG_FILE"] = conf
profile = Path(tmp, "profile").as_uri()
soffice = shutil.which("soffice") or shutil.which("libreoffice")
if not soffice:
    sys.exit("LibreOffice (soffice) bulunamadı; PDF üretilemiyor.")


def has_toc(path):
    try:
        with zipfile.ZipFile(path) as z:
            return "TOC \\" in z.read("word/document.xml").decode("utf-8", "ignore")
    except (OSError, KeyError, zipfile.BadZipFile):
        return False


def pdf_pages(path):
    try:
        out = subprocess.run(["pdfinfo", path], capture_output=True, text=True, timeout=60).stdout
        return next((int(l.split()[-1]) for l in out.splitlines() if l.startswith("Pages:")), None)
    except (OSError, subprocess.SubprocessError, ValueError):
        return None


def via_uno():
    """İÇİNDEKİLER'i ve alanları güncelleyerek dışa aktar. Başarısızsa None döner."""
    try:
        import uno
        from com.sun.star.beans import PropertyValue
    except ImportError:
        return None

    def pv(n, v):
        p = PropertyValue()
        p.Name, p.Value = n, v
        return p

    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    proc = subprocess.Popen([soffice, f"-env:UserInstallation={profile}", "--headless", "--invisible", "--norestore",
                             "--nologo", "--nodefault", f"--accept=socket,host=127.0.0.1,port={port};urp;"],
                            env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    done = {}
    desktop = None
    try:
        local = uno.getComponentContext()
        resolver = local.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", local)
        ctx = None
        for _ in range(90):
            try:
                ctx = resolver.resolve(f"uno:socket,host=127.0.0.1,port={port};urp;StarOffice.ComponentContext")
                break
            except Exception:
                if proc.poll() is not None:
                    return None
                time.sleep(1)
        if ctx is None:
            return None
        desktop = ctx.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)
        for d in docs:
            doc = desktop.loadComponentFromURL(uno.systemPathToFileUrl(d), "_blank", 0, (pv("Hidden", True),))
            for _ in range(2):  # ikinci tur: içindekiler eklendikten sonra kayan sayfa numaraları oturur
                idx = doc.getDocumentIndexes()
                for k in range(idx.getCount()):
                    idx.getByIndex(k).update()
                doc.refresh()
            doc.getTextFields().refresh()
            pages = doc.getCurrentController().getPropertyValue("PageCount")
            filt = uno.Any("[]com.sun.star.beans.PropertyValue", tuple([
                pv("ExportBookmarks", True), pv("EmbedStandardFonts", True), pv("UseTaggedPDF", True)]))
            doc.storeToURL(uno.systemPathToFileUrl(pdf_of(d)), (pv("FilterName", "writer_pdf_Export"), pv("FilterData", filt)))
            doc.close(True)
            done[d] = pages
        return done
    except Exception as e:
        notes.append(f"LibreOffice uzaktan denetimi yarıda kaldı ({type(e).__name__}); düz dönüşüme geçildi.")
        return None
    finally:
        try:
            if desktop is not None:
                desktop.terminate()
        except Exception:
            pass
        try:
            proc.wait(timeout=30)
        except subprocess.TimeoutExpired:
            proc.kill()


result = via_uno()
if result is None or len(result) != len(docs):
    rest = [d for d in docs if not result or d not in result]
    for d in rest:
        r = subprocess.run([soffice, f"-env:UserInstallation={profile}", "--headless", "--convert-to", "pdf",
                            "--outdir", os.path.dirname(pdf_of(d)), d], env=env, capture_output=True, text=True, timeout=600)
        if r.returncode != 0 or not os.path.exists(pdf_of(d)):
            sys.exit(f"PDF üretilemedi: {d}\n{r.stderr[-800:]}")
    result = dict(result or {}, **{d: pdf_pages(pdf_of(d)) for d in rest})
    if any(has_toc(d) for d in rest):
        notes.append("Düz dönüşüm kullanıldı: PDF'teki İÇİNDEKİLER boş kalmış olabilir (Word belgeyi açarken günceller).")

MARKS = [("âyet", r"KUR.ÂN-I KERÎM ·|﴿"), ("hadis", r"HADİS-İ ŞERÎF ·"), ("kavram", r"KAVRAM ·"), ("söz", r"💬\s+(?!SÖZ\s)\S"),
         ("açıklama", r"\(Yani\b"), ("✎ not", r"düzeltme:"), ("Arapça satır", "[؀-ۿ]{3,}"),
         ("içindekiler", r"İÇİNDEKİLER"), ("akılda kalacaklar", r"AKILDA KALACAKLAR"), ("kaynaklar", r"^\s*KAYNAKLAR\s*$")]


def review_pages(pdf):
    """Görsel incelemeye değer sayfalar: kapak, ilk içerik sayfası, her öğe türünün ilk geçtiği sayfa, son sayfa."""
    import re
    try:
        text = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True, timeout=120).stdout
    except (OSError, subprocess.SubprocessError):
        return ""
    pages = text.split("\f")
    while pages and not pages[-1].strip():
        pages.pop()
    if not pages:
        return ""
    picks = {1: "kapak"}
    if len(pages) > 1:
        picks.setdefault(2, "ilk içerik")
    for label, pat in MARKS:
        rx = re.compile(pat, re.M)
        p = next((i for i, t in enumerate(pages[1:], 2) if rx.search(t)), None)
        if p:
            picks[p] = picks[p] + ", " + label if p in picks else label
    picks.setdefault(len(pages), "son")
    return " · ".join(f"s.{p} ({picks[p]})" for p in sorted(picks))


for d in docs:
    n = result.get(d)
    print(f"PDF: {pdf_of(d)}" + (f" · {n} sayfa" if n else ""))
    pages = review_pages(pdf_of(d))
    if pages:
        print(f"  incelenecek sayfalar: {pages}")
for n in notes:
    print("Not: " + n)
shutil.rmtree(tmp, ignore_errors=True)
