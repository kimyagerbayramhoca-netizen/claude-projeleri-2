#!/usr/bin/env python3
"""Teslim kapısı: müşteriye gidecek bir işi otomatik kontrollerden geçirir.

İlke: tanıyamadığım ya da sayamadığım şeyi geçirmem.

Kullanım:
  python3 teslim_kontrol.py --is isler/<iş-klasörü> [--tur yazilim|belge|pcb|genel ...] [--proje <yol>]
  python3 teslim_kontrol.py --tur pcb --proje uretim_paketi.zip          # iş klasörü olmadan tek denetim

Sonuç satırları:
  GEÇTİ  kontrol başarılı
  KALDI  kesin hata: düzeltilmeden teslim edilmez
  UYARI  bakılmalı; gerekçesi IS.md "Kararlar"a yazılarak kabul edilebilir
  ELLE   makine kontrol edemez; IS.md "## Elle kontroller" altında [x] ile onaylanınca GEÇTİ sayılır

Çıkış kodu: 0 = teslim edilebilir · 3 = koşullu (otomatik kontroller geçti, elle onay bekleyen var)
            2 = kesin hata var · 1 = betik hatası
Rapor: --is verildiyse <iş-klasörü>/TESLIM_KONTROL.md (ya da --rapor).
Yalnızca Python standart kütüphanesi; PDF için poppler-utils (pdfinfo, pdffonts, pdftotext).
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tarfile
import tempfile
import zipfile
import zlib
import html
from dataclasses import dataclass, field
from pathlib import Path

GECTI, KALDI, UYARI, ELLE = "GEÇTİ", "KALDI", "UYARI", "ELLE"
ISARET = {GECTI: "✅", KALDI: "❌", UYARI: "⚠️", ELLE: "👁️"}
TURLER = ("yazilim", "belge", "pcb", "genel")
TR = str.maketrans("çğıöşüÇĞİÖŞÜâîûÂÎÛ", "cgiosuCGIOSUaiuAIU")
ESANLAM = {
    "yazilim": {"yazilim", "kod", "program", "uygulama", "bot", "web", "api", "otomasyon", "betik", "script", "software"},
    "belge": {"belge", "kitap", "ozet", "rapor", "dokuman", "metin", "makale", "ceviri", "sunum", "document"},
    "pcb": {"pcb", "kicad", "devre", "elektronik", "kart", "gerber"},
    "genel": {"genel"},
}

ATLANAN_KLASORLER = {".git", "node_modules", "__pycache__", ".venv", "venv", "env", "dist", "build", "target",
                     ".pytest_cache", ".mypy_cache", ".next", ".tox", "vendor", ".gradle", ".idea", ".vscode"}
YASAK_PAKET_ICERIGI = {".git", "node_modules", "__pycache__", ".venv", "venv", ".pytest_cache", ".mypy_cache", ".tox"}
KOD_UZANTILARI = {".py", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".go", ".rs", ".java", ".kt", ".kts", ".c", ".h",
                  ".cpp", ".hpp", ".cs", ".php", ".rb", ".swift", ".dart", ".sh", ".bash", ".ps1", ".bat", ".cmd",
                  ".sql", ".css", ".scss", ".vue", ".svelte", ".lua", ".pl", ".r", ".ex", ".exs", ".gradle",
                  ".json", ".yml", ".yaml", ".toml", ".ini", ".cfg", ".conf", ".properties", ".tf", ".tfvars",
                  ".ipynb", ".xml", ".env", ".pem", ".key", ".crt", ".html", ".htm", ".log", ""}
BELGE_METIN_UZANTILARI = {".md", ".txt", ".csv", ".tex", ".rst"}
METIN_UZANTILARI = KOD_UZANTILARI | BELGE_METIN_UZANTILARI
OFIS = {".docx", ".xlsx", ".pptx"}
BOS_SERBEST = {"__init__.py", ".gitkeep", ".keep", "py.typed", ".nojekyll", "conftest.py", "requirements.txt",
               "requirements-dev.txt", "requirements-test.txt", ".gitignore"}
ARSIV_ZIP = {".zip"}
ARSIV_TAR = (".tar", ".tar.gz", ".tgz", ".tar.bz2", ".tbz2", ".tar.xz", ".txz")
ARSIV_TANIMSIZ = {".7z", ".rar", ".gz", ".bz2", ".xz", ".zst", ".lz", ".cab", ".arj"}
ARSIV_DERINLIK = 3
ANAHTAR_DOSYALARI = {".p12", ".pfx", ".jks", ".keystore", ".ppk", ".kdbx"}
ANAHTAR_ADLARI = re.compile(r"^id_(rsa|dsa|ecdsa|ed25519)$")
EN_BUYUK_METIN = 5 * 1024 * 1024
ZIP_EN_BUYUK = 2 * 1024 ** 3
ZIP_EN_COK_DOSYA = 50_000

YOKSAY = "teslim-kontrol: yoksay"  # bu işareti taşıyan satır yer tutucu/sır taramasından muaf; raporda sayılır
YT_KOD = re.compile(r"(?:^|\s)(?:#|//|/\*|\*|<!--|--|;)\s*.*?\b(TODO|FIXME|XXX|TBD)\b")  # teslim-kontrol: yoksay
YT_BELGE = re.compile(r"\b(TODO|FIXME|TBD)\b")  # teslim-kontrol: yoksay
YT_ORTAK = [re.compile(r"lorem ipsum", re.I), re.compile(r"\{\{\s*[A-Z][A-Z0-9_]*\s*\}\}")]  # teslim-kontrol: yoksay
YT_BELGE_SABLON = re.compile(r"\{\{[^{}\n]{1,60}\}\}|\[\[[^\[\]\n]{1,40}\]\]")  # teslim-kontrol: yoksay
ALAN_HATASI = re.compile(r"Error! (?:Reference source not found|Bookmark not defined)|"  # teslim-kontrol: yoksay
                         r"Hata! (?:Başvuru kaynağı bulunamadı|Yer işareti tanımlanmamış)")  # teslim-kontrol: yoksay
SIR_KESIN = [
    ("AWS erişim anahtarı", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),  # teslim-kontrol: yoksay
    ("Özel anahtar", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |ENCRYPTED |PGP )?PRIVATE KEY(?: BLOCK)?-----")),  # teslim-kontrol: yoksay
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,}\b")),  # teslim-kontrol: yoksay
    ("GitLab token", re.compile(r"\bglpat-[A-Za-z0-9_\-]{20,}\b")),  # teslim-kontrol: yoksay
    ("npm token", re.compile(r"\bnpm_[A-Za-z0-9]{36}\b")),  # teslim-kontrol: yoksay
    ("API anahtarı (sk-)", re.compile(r"\bsk-(?:ant-|proj-)?[A-Za-z0-9_\-]{24,}\b")),  # teslim-kontrol: yoksay
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9\-]{10,}\b")),  # teslim-kontrol: yoksay
    ("Google API anahtarı", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),  # teslim-kontrol: yoksay
    ("Stripe gizli anahtar", re.compile(r"\b(?:sk|rk)_live_[0-9A-Za-z]{20,}\b")),  # teslim-kontrol: yoksay
    ("Telegram bot token", re.compile(r"\b\d{8,10}:[A-Za-z0-9_\-]{35}\b")),  # teslim-kontrol: yoksay
    ("PyPI token", re.compile(r"\bpypi-AgE[A-Za-z0-9_\-]{50,}")),  # teslim-kontrol: yoksay
    ("JWT", re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}")),  # teslim-kontrol: yoksay
]
SIR_ANAHTAR = r"(?:password|passwd|pwd|parola|sifre|şifre|secret|token|api[_-]?key|apikey|access[_-]?token|auth[_-]?token|client[_-]?secret|private[_-]?key)"  # teslim-kontrol: yoksay
SIR_SUPHELI = [
    re.compile(rf"(?i)(?<![A-Za-z])[\"']?(?:[A-Za-z0-9]+[_\-])*{SIR_ANAHTAR}(?:[_\-][A-Za-z0-9]+)*[\"']?\s*[:=]\s*[\"']([^\"'\s]{{8,}})[\"']"),  # teslim-kontrol: yoksay
    re.compile(r"^\s*(?:export\s+)?[A-Z0-9_]*(?:PASSWORD|PASSWD|SECRET|TOKEN|API_?KEY)[A-Z0-9_]*\s*=\s*([^\s\"'#$]{8,})\s*$"),  # teslim-kontrol: yoksay
    re.compile(r"\b[a-z][a-z0-9+.\-]*://[^\s:/@]+:([^\s@/]{3,})@"),  # teslim-kontrol: yoksay
]
YER_TUTUCU_DEGER = re.compile(r"(?i)^(?:.*change.?me.*|your[\-_ ].*|.*example.*|.*ornek.*|.*örnek.*|x{3,}.*|\*+|<.*>|\$\{.*\}|"
                              r"\{\{.*\}\}|%\(.*\)s|.*placeholder.*|.*dummy.*|.*sahte.*|test\w{0,4}|password\d*|secret|\.{3,})$")  # teslim-kontrol: yoksay


# =========================================================================== rapor

@dataclass
class Satir:
    kategori: str
    kontrol: str
    sonuc: str
    ayrinti: str = ""


@dataclass
class Rapor:
    satirlar: list[Satir] = field(default_factory=list)
    elle_onayli: set[str] = field(default_factory=set)
    iz: str = ""  # teslim edilen dosyaların parmak izi: elle onay bu sürüme bağlıdır

    def elle_adi(self, kontrol: str) -> str:
        return f"{kontrol} [iz:{self.iz}]" if self.iz else kontrol

    def ekle(self, kategori: str, kontrol: str, sonuc: str, ayrinti: str = "") -> None:
        if sonuc == ELLE and normal(self.elle_adi(kontrol)) in self.elle_onayli:
            sonuc, ayrinti = GECTI, "elle onaylandı (IS.md 'Elle kontroller')"
        self.satirlar.append(Satir(kategori, kontrol, sonuc, ayrinti.strip()))

    def say(self, sonuc: str) -> int:
        return sum(1 for s in self.satirlar if s.sonuc == sonuc)

    @property
    def teslim_edilebilir(self) -> bool:
        return self.say(KALDI) == 0 and self.say(ELLE) == 0

    def cikis_kodu(self) -> int:
        return 2 if self.say(KALDI) else (3 if self.say(ELLE) else 0)

    def markdown(self, baslik: str, turler: list[str]) -> str:
        kod = self.cikis_kodu()
        karar = {
            0: "✅ **TESLİM EDİLEBİLİR**: kesin hata yok, elle kontroller onaylı. Uyarıların gerekçesi IS.md'de olmalı.",
            3: f"🟡 **KOŞULLU**: otomatik kontroller geçti; {self.say(ELLE)} elle kontrol onay bekliyor. "
               "Kontrolleri gerçekten yapıp aşağıdaki satırları IS.md'ye [x] ile ekleyin, kapıyı yeniden çalıştırın.",
            2: f"❌ **TESLİM EDİLEMEZ**: {self.say(KALDI)} kesin hata var. Düzeltip kapıyı yeniden çalıştırın.",
        }[kod]
        sat = [f"# Teslim kontrolü: {baslik}", "",
               f"Tarih: {dt.datetime.now().strftime('%Y-%m-%d %H:%M')} · Türler: {', '.join(turler) or '—'}", "",
               karar, "",
               f"{ISARET[GECTI]} {self.say(GECTI)} geçti · {ISARET[KALDI]} {self.say(KALDI)} kaldı · "
               f"{ISARET[UYARI]} {self.say(UYARI)} uyarı · {ISARET[ELLE]} {self.say(ELLE)} elle onay bekliyor", "",
               "| | Alan | Kontrol | Ayrıntı |", "|---|---|---|---|"]
        sira = {KALDI: 0, UYARI: 1, ELLE: 2, GECTI: 3}
        for s in sorted(self.satirlar, key=lambda x: sira[x.sonuc]):
            ayr = s.ayrinti.replace("|", "\\|").replace("\n", "<br>")
            sat.append(f"| {ISARET[s.sonuc]} | {s.kategori} | {s.kontrol} | {ayr} |")
        bekleyen = [s for s in self.satirlar if s.sonuc == ELLE]
        if bekleyen:
            sat += ["", "**IS.md'ye eklenecek bölüm** (kontrolü yaptıktan sonra `[x]` yapın):", "", "```",
                    "## Elle kontroller"] + [f"- [ ] {self.elle_adi(s.kontrol)}" for s in bekleyen] + ["```",
                    "_[iz:…] teslim dosyalarının parmak izidir; dosyalar değişirse onay yeniden istenir._"]
        sat += ["", "_Bu rapor `teslim-kontrolu` skill'inin betiğiyle üretildi. Otomatik kontrol hatasızlığı "
                "garanti etmez; yalnızca tanımlı kontrolleri yapar._", ""]
        return "\n".join(sat)


# =========================================================================== yardımcılar

def normal(s: str) -> str:
    return re.sub(r"\s+", " ", s.translate(TR).lower()).strip()


def calistir(komut: list[str], cwd: Path | None = None, zaman: int = 600, env: dict | None = None) -> tuple[int, str]:
    try:
        p = subprocess.run(komut, cwd=cwd, capture_output=True, text=True, timeout=zaman, env=env)
        return p.returncode, (p.stdout or "") + (p.stderr or "")
    except FileNotFoundError:
        return 127, f"komut bulunamadı: {komut[0]}"
    except subprocess.TimeoutExpired:
        return 124, f"zaman aşımı ({zaman} sn)"


def son_satirlar(metin: str, n: int = 6) -> str:
    satirlar = [s for s in metin.strip().splitlines() if s.strip()]
    return "\n".join(satirlar[-n:])


def dosyalar(kok: Path, atla: bool = True):
    """kök altındaki normal dosyalar (sembolik bağlar hariç). atla=True: bağımlılık/derleme klasörleri atlanır."""
    if kok.is_file() and not kok.is_symlink():
        yield kok
        return
    for kokdizin, dizinler, adlar in os.walk(kok):
        if atla:
            dizinler[:] = sorted(d for d in dizinler if d not in ATLANAN_KLASORLER)
        else:
            dizinler.sort()
        for ad in sorted(adlar):
            yol = Path(kokdizin) / ad
            if not yol.is_symlink() and yol.is_file():
                yield yol


def sembolik_baglar(kok: Path) -> list[tuple[Path, bool]]:
    """(bağ, kök dışını gösteriyor mu)"""
    sonuc = []
    if not kok.is_dir():
        return sonuc
    for kokdizin, dizinler, adlar in os.walk(kok):
        for ad in dizinler + adlar:
            yol = Path(kokdizin) / ad
            if yol.is_symlink():
                try:
                    hedef = yol.resolve()
                    disarida = not str(hedef).startswith(str(kok.resolve()) + os.sep)
                except OSError:
                    disarida = True
                sonuc.append((yol, disarida))
    return sonuc


def metin_oku(yol: Path) -> str | None:
    if yol.suffix.lower() not in METIN_UZANTILARI or yol.stat().st_size > EN_BUYUK_METIN:
        return None
    try:
        return yol.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return None


def belge_metni(yol: Path) -> str | None:
    """PDF ya da Office dosyasının düz metni; çıkarılamazsa None."""
    uz = yol.suffix.lower()
    if uz == ".pdf":
        kod, cikti = calistir(["pdftotext", "-q", str(yol), "-"], zaman=120)
        return cikti if kod == 0 else None
    if uz in OFIS:
        try:
            with zipfile.ZipFile(yol) as z:
                parcalar = [n for n in z.namelist() if re.match(
                    r"(word/(document|header\d*|footer\d*|footnotes|endnotes)|ppt/slides/slide\d+|xl/sharedStrings)\.xml$", n)]
                xml = "\n".join(z.read(n).decode("utf-8", "ignore") for n in parcalar)
        except (zipfile.BadZipFile, KeyError, OSError, EOFError, ValueError, zlib.error):
            return None
        # paragraf/satır sonu → yeni satır; run'lara bölünmüş kelimeler ayraçsız birleşir
        xml = re.sub(r"</(?:w:p|a:p|si)>|<w:br\s*/>|<w:tab\s*/>|<w:cr\s*/>", "\n", xml)
        metin = html.unescape(re.sub(r"<[^>]+>", "", xml))
        return "\n".join(re.sub(r"[ \t]+", " ", s).strip() for s in metin.splitlines() if s.strip())
    return None


def belge_sorunlari(yol: Path) -> list[str]:
    """Office dosyasında müşteriye gitmemesi gereken iz: yorumlar, izlenen değişiklikler."""
    sorunlar = []
    try:
        with zipfile.ZipFile(yol) as z:
            adlar = z.namelist()
            if any(re.match(r"(word/comments\w*|ppt/comments/.+|xl/comments\d*)\.xml$", n) for n in adlar):
                sorunlar.append("yorum/iç not var")
            for n in adlar:
                if re.match(r"word/(document|header\d*|footer\d*)\.xml$", n):
                    if re.search(r"<w:(ins|del|moveFrom|moveTo)\b", z.read(n).decode("utf-8", "ignore")):
                        sorunlar.append("izlenen değişiklik (kabul/ret edilmemiş) var")
                        break
    except (zipfile.BadZipFile, OSError, EOFError, ValueError, zlib.error):
        sorunlar.append("açılamadı")
    return sorunlar


TABAN14 = re.compile(r"^(Helvetica|Arial|Times|Courier|Symbol|ZapfDingbats)([-,].*)?$|^Times-Roman$", re.I)


def taban14_mu(ad: str) -> bool:
    """PDF'in standart 14 yazı tipinden mi (her okuyucuda bulunur; gömülmemesi kesin hata değildir)."""
    return "+" not in ad and bool(TABAN14.match(ad))


def yer_tutucu_bul(metin: str, kip: str = "belge") -> list[tuple[int, str]]:
    """kip='kod': işaretler yalnız yorumda aranır; kip='belge': her yerde. Ortak: lorem, büyük harfli şablon alanı."""
    sonuc = []
    for i, s in enumerate(metin.splitlines(), 1):
        if YOKSAY in s:
            continue
        if (YT_KOD.search(s) if kip == "kod" else (YT_BELGE.search(s) or YT_BELGE_SABLON.search(s))) \
                or any(d.search(s) for d in YT_ORTAK) or ALAN_HATASI.search(s):
            sonuc.append((i, s.strip()[:80]))
    return sonuc


def sir_bul(metin: str) -> tuple[list[tuple[int, str]], list[int]]:
    """(kesin bulgular [(satır, tür)], şüpheli satır numaraları)."""
    kesin, supheli = [], []
    for i, s in enumerate(metin.splitlines(), 1):
        if YOKSAY in s:
            continue
        once = len(kesin)
        for ad, desen in SIR_KESIN:
            if desen.search(s):
                kesin.append((i, ad))
        if len(kesin) > once:
            continue  # satır zaten kesin bulgu
        for desen in SIR_SUPHELI:
            m = desen.search(s)
            if m and not YER_TUTUCU_DEGER.search(m.group(1)):
                supheli.append(i)
                break
    return kesin, supheli


def yoksay_sayisi(metin: str) -> int:
    return sum(1 for s in metin.splitlines() if YOKSAY in s)


def bolum(is_md: str, baslik: str) -> str:
    m = re.search(rf"^## {re.escape(baslik)}\s*$(.*?)(?=^## |\Z)", is_md, re.M | re.S)
    return re.sub(r"<!--.*?-->", "", m.group(1), flags=re.S) if m else ""


def teslim_listesi(is_md: str) -> tuple[list[str], list[str], list[str]]:
    """IS.md 'Teslim edilecekler' bölümü: (işaretli, işaretsiz, boş maddeler)."""
    isaretli, isaretsiz, bos = [], [], []
    for s in bolum(is_md, "Teslim edilecekler").splitlines():
        mm = re.match(r"\s*[-*]\s*\[( |x|X)\]\s*(.*)$", s)
        if not mm:
            continue
        metin = mm.group(2).strip()
        if not metin:
            bos.append(s)
        elif mm.group(1).lower() == "x":
            isaretli.append(metin)
        else:
            isaretsiz.append(metin)
    return isaretli, isaretsiz, bos


def elle_onaylilar(is_md: str) -> set[str]:
    return {normal(m.group(1)) for m in re.finditer(r"^\s*[-*]\s*\[[xX]\]\s*(.+?)\s*$",
                                                    bolum(is_md, "Elle kontroller"), re.M)}


def bolum_maddeleri(is_md: str, baslik: str) -> list[str]:
    return [re.sub(r"^\s*(?:[-*]|\d+\.)\s*", "", s).strip() for s in bolum(is_md, baslik).splitlines()
            if re.match(r"\s*(?:[-*]|\d+\.)\s*\S", s)]


def kunye(is_md: str) -> dict:
    m = re.match(r"^---\n(.*?)\n---\n", is_md, re.S)
    k = {}
    if m:
        for s in m.group(1).splitlines():
            if ":" in s:
                a, d = s.split(":", 1)
                k[a.strip()] = d.strip()
    return k


DOSYA_ADI = re.compile(r"(?<![\w.\-])([\w.\-]+\.(?:pdf|docx|xlsx|pptx|zip|csv|png|jpe?g|svg|html|txt|md|epub|apk|exe|"
                       r"msi|dmg|stl|step|stp|gbr|drl|tar\.gz|tgz))\b", re.I)


def istenen_dosyalar(maddeler: list[str]) -> list[str]:
    """işaretli maddelerde adı geçen dosyalar: `ters tırnak` içi tam ad, diğerlerinde yolun son bileşeni."""
    adlar = []
    for madde in maddeler:
        for tirnak in re.findall(r"`([^`]+)`", madde):
            son = tirnak.strip().rstrip("/").split("/")[-1]
            if "." in son:
                adlar.append(son)
        for m in DOSYA_ADI.finditer(re.sub(r"`[^`]*`", " ", madde)):
            adlar.append(m.group(1))
    return sorted(set(adlar))


def pdffonts_gomulu_degil(cikti: str) -> list[str]:
    """pdffonts çıktısından gömülü olmayan yazı tipleri (son 5 sütun: emb sub uni object ID)."""
    eksik, basladi = [], False
    for s in cikti.splitlines():
        if s.startswith("----"):
            basladi = True
            continue
        if not basladi or not s.strip():
            continue
        t = s.split()
        if len(t) >= 6 and t[-5] == "no":
            eksik.append(t[0])
    return eksik


def lcsc_sorunu(kod: str) -> str | None:
    """LCSC kodunun sorunu: None = geçerli (C + rakam)."""
    kod = kod.strip()
    if not kod or kod == "?":
        return "boş"
    if "?" in kod:
        return "doğrulanmamış"
    if not re.fullmatch(r"C\d+", kod):
        return "biçim dışı"
    return None


def _csv_satirlari(yol: Path) -> tuple[list[dict], dict]:
    with yol.open(encoding="utf-8-sig", newline="") as f:
        okuyucu = csv.DictReader(f)
        satirlar = list(okuyucu)
        alanlar = {a.lower().strip(): a for a in (okuyucu.fieldnames or [])}
    return satirlar, alanlar


def bom_tasarimcilari(bom_yolu: Path) -> tuple[set[str], list[str]]:
    """BOM'daki designator kümesi ve LCSC kodu sorunlu satırlar ('R1,R2 (doğrulanmamış: C123?)')."""
    satirlar, alanlar = _csv_satirlari(bom_yolu)
    d_alan = alanlar.get("designator") or alanlar.get("reference") or alanlar.get("references")
    l_alan = next((alanlar[a] for a in alanlar if "lcsc" in a), None)
    if not d_alan:
        raise ValueError(f"BOM'da Designator sütunu yok ({', '.join(alanlar.values())})")
    tasarimcilar, eksik_lcsc = set(), []
    for satir in satirlar:
        refs = [r for r in re.split(r"[,\s;]+", satir.get(d_alan) or "") if r]
        tasarimcilar.update(refs)
        if l_alan is not None:
            kod = (satir.get(l_alan) or "").strip()
            sorun = lcsc_sorunu(kod)
            if sorun:
                eksik_lcsc.append(f"{','.join(refs) or '?'} ({sorun}{': ' + kod if kod and kod != '?' else ''})")
    return tasarimcilar, eksik_lcsc


def bom_denetle(bom_yolu: Path) -> tuple[list[str], bool]:
    """(birden çok satırda geçen designator'lar, LCSC sütunu var mı)."""
    satirlar, alanlar = _csv_satirlari(bom_yolu)
    d_alan = alanlar.get("designator") or alanlar.get("reference") or alanlar.get("references")
    sayac: dict[str, int] = {}
    for satir in satirlar:
        for ref in {x for x in re.split(r"[,\s;]+", satir.get(d_alan) or "") if x}:
            sayac[ref] = sayac.get(ref, 0) + 1
    return sorted(k for k, v in sayac.items() if v > 1), any("lcsc" in a for a in alanlar)


def cpl_denetle(cpl_yolu: Path) -> tuple[set[str], list[str]]:
    """CPL designator kümesi ve satır sorunları (yinelenen, bozuk katman/dönüş/konum)."""
    satirlar, alanlar = _csv_satirlari(cpl_yolu)
    d_alan = alanlar.get("designator") or alanlar.get("ref") or alanlar.get("reference")
    if not d_alan:
        raise ValueError(f"CPL'de Designator sütunu yok ({', '.join(alanlar.values())})")
    katman = alanlar.get("layer") or alanlar.get("side")
    donus = alanlar.get("rotation") or alanlar.get("rot")
    x = alanlar.get("mid x") or alanlar.get("posx") or alanlar.get("x")
    y = alanlar.get("mid y") or alanlar.get("posy") or alanlar.get("y")
    kume, sorunlar, gorulen = set(), [], set()
    sayi = re.compile(r"^-?\d+(\.\d+)?(mm|mil)?$", re.I)
    for satir in satirlar:
        ref = (satir.get(d_alan) or "").strip()
        if not ref:
            continue
        if ref in gorulen:
            sorunlar.append(f"{ref}: yinelenen satır")
        gorulen.add(ref)
        kume.add(ref)
        if katman and (satir.get(katman) or "").strip().lower() not in ("top", "bottom", "t", "b"):
            sorunlar.append(f"{ref}: katman '{satir.get(katman)}'")
        for ad, alan in (("dönüş", donus), ("X", x), ("Y", y)):
            if alan and not sayi.match((satir.get(alan) or "").strip()):
                sorunlar.append(f"{ref}: {ad} '{satir.get(alan)}'")
    return kume, sorunlar


def kart_parcalari(kart_metni: str) -> tuple[set[str], set[str]]:
    """kicad_pcb'den (dizgiye girmesi gereken SMD parçalar, delikli parçalar); exclude_from_pos_files hariç."""
    smd, delikli = set(), set()
    for blok in re.split(r"\n\s*\(footprint ", kart_metni)[1:]:
        m = re.search(r'\(fp_text reference "([^"]+)"|\(property "Reference" "([^"]+)"', blok)
        if not m:
            continue
        ref = m.group(1) or m.group(2)
        attr = re.search(r"\(attr ([^)]*)\)", blok)
        a = attr.group(1).split() if attr else []
        if "exclude_from_pos_files" in a or "dnp" in a:
            continue
        (smd if "smd" in a else delikli).add(ref)
    return smd, delikli


# =========================================================================== zip açma

def arsiv_turu(yol: Path) -> str | None:
    ad = yol.name.lower()
    if ad.endswith(".zip"):
        return "zip"
    if ad.endswith(ARSIV_TAR):
        return "tar"
    if yol.suffix.lower() in ARSIV_TANIMSIZ:
        return "tanimsiz"
    return None


class Calisma:
    """Geçici klasörleri ve açılmış arşivleri yönetir."""

    def __init__(self, r: Rapor):
        self.r = r
        self.gecici: list[Path] = []
        self.acilan: dict[Path, Path | None] = {}

    def temizle(self):
        for g in self.gecici:
            shutil.rmtree(g, ignore_errors=True)

    def gecici_klasor(self, onek: str) -> Path:
        g = Path(tempfile.mkdtemp(prefix=onek))
        self.gecici.append(g)
        return g

    def arsiv_ac(self, z: Path, K: str = "Genel") -> Path | None:
        """zip ya da tar arşivini güvenli açar; açılan kök (tek üst klasör varsa onun içi) ya da None (KALDI yazılır)."""
        if z in self.acilan:
            return self.acilan[z]
        self.acilan[z] = None
        tur = arsiv_turu(z)
        hedef = self.gecici_klasor("teslim_arsiv_")
        try:
            if tur == "zip":
                with zipfile.ZipFile(z) as zf:
                    bilgiler = zf.infolist()
                    toplam = sum(b.file_size for b in bilgiler)
                    if len(bilgiler) > ZIP_EN_COK_DOSYA or toplam > ZIP_EN_BUYUK:
                        self.r.ekle(K, f"{z.name}: arşiv boyutu", KALDI, f"{len(bilgiler)} dosya, {toplam} bayt: sınırı aşıyor")
                        return None
                    bozuk = zf.testzip()
                    if bozuk:
                        self.r.ekle(K, f"{z.name}: açılıyor", KALDI, f"bozuk üye: {bozuk}")
                        return None
                    bag = [b.filename for b in bilgiler if stat.S_ISLNK(b.external_attr >> 16)]
                    if bag:
                        self.r.ekle(K, f"{z.name}: sembolik bağ", KALDI, "arşivde sembolik bağ: " + ", ".join(bag[:5]))
                    for b in bilgiler:
                        if not stat.S_ISLNK(b.external_attr >> 16):
                            zf.extract(b, hedef)  # zipfile mutlak yolları ve '..' bileşenlerini temizler
            elif tur == "tar":
                with tarfile.open(z) as tf:
                    uyeler = tf.getmembers()
                    toplam = sum(u.size for u in uyeler)
                    if len(uyeler) > ZIP_EN_COK_DOSYA or toplam > ZIP_EN_BUYUK:
                        self.r.ekle(K, f"{z.name}: arşiv boyutu", KALDI, f"{len(uyeler)} dosya, {toplam} bayt: sınırı aşıyor")
                        return None
                    bag = [u.name for u in uyeler if u.issym() or u.islnk()]
                    if bag:
                        self.r.ekle(K, f"{z.name}: sembolik bağ", KALDI, "arşivde bağ: " + ", ".join(bag[:5]))
                    tf.extractall(hedef, members=[u for u in uyeler if u.isfile() or u.isdir()], filter="data")
            else:
                self.r.ekle(K, f"{z.name}: açılıyor", KALDI, "tanınmayan arşiv biçimi")
                return None
        except (zipfile.BadZipFile, tarfile.TarError, OSError, RuntimeError, NotImplementedError, EOFError,
                ValueError, zlib.error) as e:
            self.r.ekle(K, f"{z.name}: açılıyor", KALDI, f"arşiv açılamadı: {type(e).__name__}: {e}")
            return None
        icerik = list(hedef.iterdir())
        kok = icerik[0] if len(icerik) == 1 and icerik[0].is_dir() else hedef
        self.acilan[z] = kok
        return kok

    def zip_ac(self, z: Path, K: str = "Genel") -> Path | None:
        return self.arsiv_ac(z, K)


def arsiv_kokleri(cal: Calisma, kok: Path, K: str = "Genel", derinlik: int = 0) -> list[tuple[str, Path]]:
    """kök altındaki arşivleri (iç içe olanlar dahil, ARSIV_DERINLIK'e kadar) açar: [(ad!, açılmış kök)]."""
    sonuc = []
    for d in dosyalar(kok, atla=False):
        tur = arsiv_turu(d)
        if tur is None:
            continue
        if tur == "tanimsiz":
            cal.r.ekle(K, f"{d.name}: arşiv", KALDI, "bu arşiv biçimi açılamıyor, içeriği denetlenemedi: zip olarak teslim edin")
            continue
        if derinlik >= ARSIV_DERINLIK:
            cal.r.ekle(K, f"{d.name}: arşiv", KALDI, f"{ARSIV_DERINLIK} kattan derin iç içe arşiv: içeriği denetlenmedi")
            continue
        acik = cal.arsiv_ac(d, K)
        if acik:
            sonuc.append((f"{d.name}!", acik))
            sonuc += arsiv_kokleri(cal, acik, K, derinlik + 1)
    return sonuc


def teslim_kokleri(cal: Calisma, cikti: Path, K: str = "Genel") -> list[tuple[str, Path]]:
    """(görünen ad, kök) listesi: ciktilar/ ve içindeki her arşivin açılmış hali."""
    return [("ciktilar", cikti)] + arsiv_kokleri(cal, cikti, K)


# =========================================================================== kontroller: genel

def dosya_kontrolleri(r: Rapor, K: str, kokler: list[tuple[str, Path]], paket: bool = False) -> None:
    """boş/bozuk, yer tutucu, sır, anahtar dosyası, .env, ad, sembolik bağ, yasak içerik, yoksay sayımı."""
    bos, bozuk_ad, yer, sir_kesin, sir_sup, env, anahtar, yasak, baglar, yoksay = ([] for _ in range(10))
    for etiket, kok in kokler:
        zip_ici = etiket.endswith("!")
        for bag, disarida in sembolik_baglar(kok):
            baglar.append(f"{etiket}/{bag.relative_to(kok)}" + (" → dışarı" if disarida else ""))
        if zip_ici or paket:
            for kd, dizinler, _ in os.walk(kok):
                for d in dizinler:
                    if d in YASAK_PAKET_ICERIGI:
                        yasak.append(f"{etiket}/{Path(kd, d).relative_to(kok)}/")
        for d in dosyalar(kok, atla=not (zip_ici or paket)):
            if arsiv_turu(d):
                continue  # arşivler ayrıca açılıp taranır (açılamayanlar KALDI olarak raporlanır)
            ad = f"{etiket}/{d.relative_to(kok)}" if d != kok else d.name
            boyut = d.stat().st_size
            if boyut == 0 and d.name not in BOS_SERBEST:
                bos.append(f"{ad} (0 bayt)")
            elif boyut < 100:
                icerik = d.read_bytes().decode("utf-8", "ignore")
                if re.search(r"404|not found", icerik, re.I):
                    bos.append(f"{ad} ({boyut} bayt, '{icerik.strip()[:30]}')")
            if not d.name.isascii() or " " in d.name:
                bozuk_ad.append(ad)
            if d.name == ".env" or (d.name.startswith(".env.") and not d.name.endswith((".example", ".sample", ".template"))):
                env.append(ad)
            if d.suffix.lower() in ANAHTAR_DOSYALARI or ANAHTAR_ADLARI.match(d.name):
                anahtar.append(ad)
            if any(p in YASAK_PAKET_ICERIGI for p in d.relative_to(kok).parts[:-1]):
                continue  # paket içindeki bağımlılık klasörleri yukarıda 'yasak' olarak raporlandı
            metin = metin_oku(d)
            if metin is None:
                continue
            kip = "belge" if d.suffix.lower() in BELGE_METIN_UZANTILARI else "kod"
            for satir, ornek in yer_tutucu_bul(metin, kip)[:3]:
                yer.append(f"{ad}:{satir} «{ornek}»")
            kesin, supheli = sir_bul(metin)
            sir_kesin += [f"{ad}:{s} ({tur})" for s, tur in kesin]
            sir_sup += [f"{ad}:{s}" for s in supheli]
            n = yoksay_sayisi(metin)
            if n:
                yoksay.append(f"{ad} ({n})")

    r.ekle(K, "Boş/bozuk dosya", KALDI if bos else GECTI, "; ".join(bos[:10]) or "yok")
    r.ekle(K, "Yer tutucu metin", KALDI if yer else GECTI, "; ".join(yer[:10]) or "yok")
    r.ekle(K, "Sızan gizli anahtar", KALDI if sir_kesin else GECTI, "; ".join(sir_kesin[:10]) or "yok")
    if sir_sup:
        r.ekle(K, "Şüpheli parola/anahtar", UYARI, "değer gerçekse koddan çıkarılmalı: " + "; ".join(sir_sup[:10]))
    if anahtar:
        r.ekle(K, "Anahtar/sertifika dosyası", KALDI, ", ".join(anahtar[:10]))
    if env:
        r.ekle(K, ".env dosyası", KALDI, "gerçek ortam dosyası teslim edilmez (.env.example kullanın): " + ", ".join(env))
    if yasak:
        r.ekle(K, "Pakette olmaması gereken klasör", KALDI, ", ".join(yasak[:10]))
    if baglar:
        r.ekle(K, "Sembolik bağ", KALDI, "teslimde sembolik bağ olmaz: " + "; ".join(baglar[:10]))
    if bozuk_ad:
        r.ekle(K, "Dosya adları (Türkçe karakter/boşluk)", UYARI,
               "bazı sistemlerde sorun çıkarır: " + "; ".join(bozuk_ad[:10]))
    if yoksay:
        r.ekle(K, "Yoksay işaretli satırlar", UYARI,
               "taramadan muaf tutulan satırlar; her birinin gerekçesi IS.md 'Kararlar'da olmalı: " + "; ".join(yoksay[:10]))


def kontrol_genel(r: Rapor, cal: Calisma, is_klasoru: Path, is_md: str | None) -> list[tuple[str, Path]]:
    K = "Genel"
    if is_md is None:
        r.ekle(K, "IS.md var", KALDI, f"bulunamadı: {is_klasoru / 'IS.md'}")
        return []
    k = kunye(is_md)
    r.ekle(K, "IS.md künyesi", GECTI if k.get("baslik") else KALDI,
           k.get("baslik", "künye (--- ... ---) eksik ya da 'baslik' yok"))

    isaretli, isaretsiz, bos = teslim_listesi(is_md)
    if not (isaretli or isaretsiz):
        r.ekle(K, "Teslim listesi", KALDI, "IS.md 'Teslim edilecekler' bölümünde madde yok: ne teslim edildiği belirsiz")
    elif isaretsiz:
        r.ekle(K, "Teslim listesi", KALDI, "tamamlanmamış: " + "; ".join(isaretsiz))
    else:
        r.ekle(K, "Teslim listesi", GECTI, f"{len(isaretli)} maddenin hepsi işaretli")
    if bos:
        r.ekle(K, "Teslim listesinde boş madde", UYARI, f"{len(bos)} boş '[ ]' satırı silinmeli")

    acik = [m for m in bolum_maddeleri(is_md, "Açık sorular") if m]
    if acik:
        r.ekle(K, "Açık sorular", UYARI, "yanıtlanmamış olabilir: " + "; ".join(acik[:5]))
    borc = [m[3:].strip() for m in bolum_maddeleri(is_md, "Doğrulanacaklar") if m.startswith("[ ]") and m[3:].strip()]
    if borc:
        r.ekle(K, "Doğrulanacaklar", UYARI, f"{len(borc)} bilgi doğrulanmadı: " + "; ".join(borc[:5]))

    cikti = is_klasoru / "ciktilar"
    if not cikti.is_dir() or not any(dosyalar(cikti)):
        r.ekle(K, "ciktilar/ klasörü", KALDI, "teslim dosyası yok (ciktilar/ boş ya da yok)")
        return []
    kokler = teslim_kokleri(cal, cikti)
    sayi = sum(1 for _, kok in kokler for _ in dosyalar(kok, atla=False))
    r.ekle(K, "ciktilar/ klasörü", GECTI, f"{sayi} dosya ({len(kokler) - 1} arşiv açıldı)")

    # teslim listesindeki dosya adları gerçekten ciktilar/ (ya da arşivlerin) içinde mi?
    adlar = {p.name.lower() for _, kok in kokler for p in dosyalar(kok, atla=False)}
    isteneler = istenen_dosyalar(isaretli)

    def var_mi(a: str) -> bool:
        a = a.lower()
        return any(n == a or (n.endswith(a) and not n[-len(a) - 1].isalnum()) for n in adlar)
    yok = [a for a in isteneler if not var_mi(a)]
    if isteneler:
        r.ekle(K, "Listelenen dosyalar ciktilar/ içinde", KALDI if yok else GECTI,
               ("bulunamadı: " + ", ".join(yok)) if yok else f"{len(isteneler)} dosya bulundu")

    dosya_kontrolleri(r, K, kokler)
    return kokler


# =========================================================================== kontroller: belge

def kontrol_belge(r: Rapor, kokler: list[tuple[str, Path]]) -> None:
    K = "Belge"
    pcb_kokleri = {kok for _, kok in pcb_paketleri(kokler)}  # PCB paketindeki şema/montaj PDF'leri PCB'ye aittir
    tum = [(e, kok, d) for e, kok in kokler if kok not in pcb_kokleri for d in dosyalar(kok, atla=False)]
    belgeler = [(e, kok, d) for e, kok, d in tum if d.suffix.lower() in {".pdf"} | OFIS]
    if not belgeler:
        r.ekle(K, "Belge çıktısı", KALDI, "PDF/DOCX/XLSX/PPTX bulunamadı (tür 'belge' ama belge yok)")
        return
    if shutil.which("pdfinfo") is None and any(d.suffix.lower() == ".pdf" for _, _, d in belgeler):
        r.ekle(K, "PDF araçları", KALDI, "pdfinfo/pdffonts/pdftotext kurulu değil: apt-get install -y poppler-utils")
        return
    arapca = False
    for e, kok, d in belgeler:
        ad = f"{e}/{d.relative_to(kok)}"
        if d.suffix.lower() == ".pdf":
            kod, cikti = calistir(["pdfinfo", str(d)], zaman=60)
            m = re.search(r"^Pages:\s+(\d+)", cikti, re.M)
            if kod != 0 or not m or int(m.group(1)) == 0:
                r.ekle(K, f"{ad}: açılıyor", KALDI, son_satirlar(cikti, 3) or "sayfa yok")
                continue
            r.ekle(K, f"{ad}: açılıyor", GECTI, f"{m.group(1)} sayfa")
            kod, cikti = calistir(["pdffonts", str(d)], zaman=60)
            eksik = pdffonts_gomulu_degil(cikti) if kod == 0 else ["(pdffonts çalışmadı)"]
            kesin = [f for f in eksik if not taban14_mu(f)]
            r.ekle(K, f"{ad}: yazı tipleri gömülü", KALDI if kesin else (UYARI if eksik else GECTI),
                   ("gömülü değil (başka cihazda farklı görünür): " + ", ".join(kesin)) if kesin else
                   ("yalnız standart PDF yazı tipleri gömülü değil (görünüm okuyucuya göre biraz değişebilir): "
                    + ", ".join(eksik)) if eksik else "hepsi gömülü")
        else:
            try:
                with zipfile.ZipFile(d) as z:
                    tamam = "[Content_Types].xml" in z.namelist() and z.testzip() is None
            except zipfile.BadZipFile:
                tamam = False
            r.ekle(K, f"{ad}: dosya yapısı", GECTI if tamam else KALDI,
                   "geçerli Office paketi" if tamam else "bozuk ya da Office biçiminde değil")
            if not tamam:
                continue
            iz = belge_sorunlari(d)
            r.ekle(K, f"{ad}: yorum / izlenen değişiklik", KALDI if iz else GECTI,
                   ("; ".join(iz) + ": müşteriye gitmeden temizlenmeli") if iz else "yok")
        metin = belge_metni(d)
        if metin is None:
            r.ekle(K, f"{ad}: metin okunabiliyor", KALDI, "metin çıkarılamadı (taranmış görüntü mü?)")
            continue
        if len(metin.strip()) < 20:
            r.ekle(K, f"{ad}: metin okunabiliyor", UYARI, "neredeyse hiç metin yok (yalnız görüntü olabilir)")
        bulgu = yer_tutucu_bul(metin, "belge")
        r.ekle(K, f"{ad}: yer tutucu / alan hatası", KALDI if bulgu else GECTI,
               "; ".join(f"«{o}»" for _, o in bulgu[:5]) or "yok")
        kesin, supheli = sir_bul(metin)
        if kesin or supheli:
            r.ekle(K, f"{ad}: belge metninde gizli bilgi", KALDI if kesin else UYARI,
                   "; ".join(tur for _, tur in kesin) or f"{len(supheli)} şüpheli parola/anahtar satırı")
        arapca = arapca or bool(re.search(r"[\u0600-\u06FF]", metin))
    r.ekle(K, "Sayfa görüntüleri kontrol edildi", ELLE, "kapak, tablolar, taşma, boş sayfa, bozuk karakter")
    r.ekle(K, "Kaynakla karşılaştırıldı", ELLE, "eksik bölüm, yanlış aktarım, uydurma isim/sayı yok")
    r.ekle(K, "Kaynak künyesi ve alıntı/telif kontrolü", ELLE, "yazar-eser-baskı bilgisi var; uzun birebir alıntı yok")
    if arapca:
        r.ekle(K, "Arapça metin yönü ve harf bitişmesi kontrol edildi", ELLE, "Arapça karakter bulundu")


# =========================================================================== kontroller: yazılım

def proje_kokleri(kok: Path) -> list[tuple[str, Path]]:
    """(tür, klasör): npm/go/cargo/python proje kökleri; bağımlılık klasörleri atlanır."""
    bulunan: list[tuple[str, Path]] = []
    py_kokler: list[Path] = []
    for kd, dizinler, adlar in os.walk(kok):
        dizinler[:] = sorted(d for d in dizinler if d not in ATLANAN_KLASORLER)
        k = Path(kd)
        a = set(adlar)
        if "package.json" in a:
            bulunan.append(("npm", k))
        if "go.mod" in a:
            bulunan.append(("go", k))
        if "Cargo.toml" in a:
            bulunan.append(("cargo", k))
        if a & {"pyproject.toml", "pytest.ini", "setup.cfg", "tox.ini", "setup.py"}:
            py_kokler.append(k)
    test_py = [p for p in dosyalar(kok) if re.match(r"(test_.*|.*_test)\.py$", p.name)]
    for t in test_py:
        if not any(str(t).startswith(str(pk) + os.sep) for pk in py_kokler):
            py_kokler.append(kok)
            break
    py_kokler = sorted(set(py_kokler), key=lambda p: len(p.parts))
    secilen: list[Path] = []
    for pk in py_kokler:
        if not any(str(pk).startswith(str(s) + os.sep) for s in secilen):
            secilen.append(pk)
    bulunan += [("pytest", pk) for pk in secilen]
    return bulunan


SAHTE_NPM_TEST = re.compile(r"^\s*(echo\b.*|exit\s+0|true|:)\s*$|--passWithNoTests|no test specified|"
                            r"\|\|\s*(true|exit\s+0|:|echo\b)|;\s*(true|exit\s+0)\s*$", re.I)


def sayilari_oku(tur: str, cikti: str) -> tuple[int | None, int]:
    """(geçen test sayısı ya da okunamadıysa None, atlanan)"""
    def topla(desen):
        return sum(int(x) for x in re.findall(desen, cikti, re.M))
    if tur == "pytest":
        m = re.findall(r"(\d+) passed", cikti)
        return (int(m[-1]) if m else (0 if re.search(r"no tests ran|collected 0 items|\d+ (?:skipped|deselected|xfailed)", cikti) else None),
                int((re.findall(r"(\d+) skipped", cikti) or [0])[-1]) + int((re.findall(r"(\d+) xfailed", cikti) or [0])[-1]))
    if tur == "go":
        return len(re.findall(r"^\s*--- PASS", cikti, re.M)), len(re.findall(r"^\s*--- SKIP", cikti, re.M))
    if tur == "cargo":
        if "test result:" not in cikti:
            return None, 0
        return topla(r"test result: \w+\. (\d+) passed"), topla(r"(\d+) ignored")
    # npm: jest / vitest / node --test / mocha / tap
    desenler = [r"^\s*Tests:\s+(?:\d+ \w+, )*(\d+) passed", r"^\s*Tests\s+(?:\d+ \w+ \| )*(\d+) passed", r"^\s*[#ℹ] pass (\d+)",
                r"^\s*(\d+) passing", r"^# pass\s+(\d+)"]
    for d in desenler:
        if re.search(d, cikti, re.M):
            atlanan = topla(r"(\d+) skipped") + topla(r"^\s*[#ℹ] skip(?:ped)? (\d+)") + topla(r"(\d+) pending")
            return topla(d), atlanan
    return None, 0


def hata_sayisi(tur: str, cikti: str) -> int:
    """çıktıda bildirilen kırık test sayısı (çıkış kodu 0 olsa bile)."""
    def topla(desen):
        return sum(int(x) for x in re.findall(desen, cikti, re.M))
    if tur == "go":
        return len(re.findall(r"^\s*--- FAIL", cikti, re.M))
    return (topla(r"(\d+) failed") + topla(r"^\s*[#ℹ] fail (\d+)") + topla(r"^\s*(\d+) failing")
            + topla(r"(\d+) errors?\b(?! during)") * (tur == "pytest"))


def python_kurulum_adimlari(kok: Path) -> list[list[str]]:
    """temiz ortama kurulacaklar (pip argümanları): requirements dosyaları, gerçek paket tanımı, test eklentileri."""
    adimlar = []
    for ad in ("requirements.txt", "requirements-dev.txt", "requirements-test.txt", "requirements_dev.txt",
               "requirements_test.txt", "dev-requirements.txt", "test-requirements.txt"):
        if (kok / ad).is_file():
            adimlar.append(["-r", str(kok / ad)])
    pyproject = kok / "pyproject.toml"
    metin = pyproject.read_text(encoding="utf-8", errors="ignore") if pyproject.is_file() else ""
    if re.search(r"^\[(project|tool\.poetry)\]", metin, re.M) or (kok / "setup.py").is_file():
        ekler = []
        bolum_m = re.search(r"^\[project\.optional-dependencies\](.*?)(?=^\[|\Z)", metin, re.M | re.S)
        if bolum_m:
            ekler = [e for e in ("test", "tests", "testing", "dev") if re.search(rf"^\s*{e}\s*=", bolum_m.group(1), re.M)]
        adimlar.append([f"{kok}[{','.join(ekler)}]" if ekler else str(kok)])
    return adimlar


def python_ortami(cal: Calisma, kok: Path, temiz: bool, zaman: int) -> tuple[str | None, str]:
    """pytest için python yolu. temiz=True: geçici sanal ortama bağımlılıklar sıfırdan kurulur;
    temiz=False: varsa projenin .venv'i, yoksa sistem Python'u."""
    if not temiz:
        for v in (".venv", "venv"):
            aday = kok / v / "bin" / "python"
            if aday.exists():
                return str(aday), f"projenin {v} ortamı"
        return sys.executable, "sistem Python'u"
    adimlar = python_kurulum_adimlari(kok)
    if not adimlar:
        return sys.executable, "sistem Python'u (projenin bağımlılık dosyası yok)"
    ortam = cal.gecici_klasor("teslim_venv_") / "v"
    kod, cikti = calistir([sys.executable, "-m", "venv", str(ortam)], zaman=300)
    if kod != 0:
        return None, "sanal ortam kurulamadı: " + son_satirlar(cikti, 3)
    py = str(ortam / "bin" / "python")
    pip = [py, "-m", "pip", "install", "-q", "--disable-pip-version-check"]
    for adim in adimlar + [["pytest"]]:
        kod, cikti = calistir(pip + adim, cwd=kok, zaman=zaman)
        if kod != 0:
            return None, f"bağımlılıklar temiz ortama kurulamadı ({' '.join(adim)}): " + son_satirlar(cikti, 4)
    return py, "temiz sanal ortam (bağımlılıklar sıfırdan kuruldu)"


def testleri_calistir(r: Rapor, cal: Calisma, K: str, tur: str, kok: Path, etiket: str, temiz: bool,
                      zaman: int) -> str:
    """sonucu rapora yazar ve döndürür; npm projesinde test betiği hiç yoksa 'betiksiz' döner (karar çağırana kalır)."""
    ad = f"Otomatik testler ({tur}, {etiket})"
    ortam_notu = ""
    if tur == "npm":
        try:
            test = json.loads((kok / "package.json").read_text(encoding="utf-8")).get("scripts", {}).get("test", "")
        except (json.JSONDecodeError, OSError, UnicodeDecodeError, AttributeError) as e:
            r.ekle(K, ad, KALDI, f"package.json okunamadı: {e}")
            return KALDI
        if not test:
            return "betiksiz"
        if SAHTE_NPM_TEST.search(test):
            r.ekle(K, ad, KALDI, f"gerçek test komutu yok ya da hata gizleniyor: \"test\": \"{test}\"")
            return KALDI
        if temiz or not (kok / "node_modules").exists():
            kurulum = ["npm", "ci"] if (kok / "package-lock.json").exists() else ["npm", "install"]
            kod, cikti = calistir(kurulum, cwd=kok, zaman=zaman)
            if kod != 0:
                r.ekle(K, ad, KALDI, "bağımlılık kurulumu başarısız: " + son_satirlar(cikti, 4))
                return KALDI
            ortam_notu = f" · {' '.join(kurulum)} ile temiz kurulum"
        komut = ["npm", "test"]
    elif tur == "go":
        komut = ["go", "test", "-v", "./..."]
    elif tur == "cargo":
        komut = ["cargo", "test"]
    else:
        py, ortam_notu = python_ortami(cal, kok, temiz, zaman)
        if py is None:
            r.ekle(K, ad, KALDI, ortam_notu)
            return KALDI
        komut = [py, "-m", "pytest", "-q", "-rs", "-p", "no:cacheprovider"]
        ortam_notu = f" · {ortam_notu}"
    kod, cikti = calistir(komut, cwd=kok, zaman=zaman)
    gecen, atlanan = sayilari_oku(tur, cikti)
    kirik = hata_sayisi(tur, cikti)
    if kod != 0:
        sonuc, ayr = KALDI, f"çıkış kodu {kod}: " + son_satirlar(cikti, 5)
    elif kirik:
        sonuc, ayr = KALDI, f"çıkış kodu 0 ama çıktıda {kirik} kırık test var: " + son_satirlar(cikti, 4)
    elif gecen is None:
        sonuc, ayr = KALDI, ("geçen test sayısı okunamadı; test aracının özet satırı (ör. '12 passed') görünmeli: "
                             + son_satirlar(cikti, 3))
    elif gecen == 0:
        sonuc, ayr = KALDI, "hiç test çalışmadı (0 geçen)"
    else:
        sonuc, ayr = GECTI, f"{gecen} test geçti" + (f", {atlanan} atlandı" if atlanan else "") + ortam_notu
    r.ekle(K, ad, sonuc, ayr)
    if gecen and atlanan:
        r.ekle(K, f"Atlanan testler ({etiket})", UYARI, f"{atlanan} test atlandı/xfail: her birinin gerekçesi olmalı")
    if tur == "go" and "[no test files]" in cikti:
        paketler = re.findall(r"^\?\s+(\S+)\s+\[no test files\]", cikti, re.M)
        r.ekle(K, f"Testsiz Go paketleri ({etiket})", UYARI, ", ".join(paketler[:10]))
    return sonuc


YAZILIM_IZLERI = ("package.json", "go.mod", "Cargo.toml", "pyproject.toml", "requirements.txt", "setup.py")


def yazilim_paketi_mi(kok: Path) -> bool:
    return any((kok / a).is_file() for a in YAZILIM_IZLERI) or bool(proje_kokleri(kok))


def ilk_dosya(kok: Path, onekler: tuple[str, ...]) -> Path | None:
    return next((p for p in sorted(kok.iterdir()) if p.is_file() and p.name.lower().startswith(onekler)), None)


def yazilim_birimi(r: Rapor, cal: Calisma, K: str, etiket: str, hedef: Path, paket: bool, temiz: bool,
                   test_zaman: int) -> None:
    """tek bir yazılım birimini (teslim paketi ya da kod/ klasörü) denetler."""
    on = f" ({etiket})"
    readme = ilk_dosya(hedef, ("readme", "benioku", "okubeni"))
    if not readme:
        r.ekle(K, "README" + on, KALDI, "kurulum ve kullanım anlatılmadan teslim edilmez")
    else:
        m = readme.read_text(encoding="utf-8", errors="ignore").lower()
        eksik = [ad for ad, desen in (("kurulum", r"kurulum|install"), ("kullanım", r"kullan|usage"))
                 if not re.search(desen, m)]
        r.ekle(K, "README" + on, KALDI if eksik else GECTI, ("eksik bölüm: " + ", ".join(eksik)) if eksik else readme.name)
    lisans = ilk_dosya(hedef, ("license", "licence", "lisans", "copying"))
    r.ekle(K, "Lisans / devir" + on, GECTI if lisans else UYARI,
           lisans.name if lisans else "LICENSE yok: müşteriyle kullanım/devir şartları yazılı olmalı")

    kokler = proje_kokleri(hedef)
    for tur, kok in kokler:
        kilitler = {"npm": ("package-lock.json", "yarn.lock", "pnpm-lock.yaml", "bun.lockb"), "go": ("go.sum",),
                    "cargo": ("Cargo.lock",), "pytest": ("poetry.lock", "uv.lock", "Pipfile.lock", "pdm.lock")}[tur]
        kilit = [a for a in kilitler if (kok / a).exists()]
        if tur == "pytest" and (kok / "requirements.txt").is_file():
            satirlar = [s.strip() for s in (kok / "requirements.txt").read_text(encoding="utf-8", errors="ignore").splitlines()
                        if s.strip() and not s.strip().startswith(("#", "-"))]
            serbest = [s for s in satirlar if "==" not in s]
            if serbest:
                r.ekle(K, f"Bağımlılık sürümleri sabit ({kok.name})", UYARI, "'==' olmayan: " + ", ".join(serbest[:8]))
            else:
                kilit.append("requirements.txt (==)")
        bagimlilik = tur != "pytest" or bool(python_kurulum_adimlari(kok))
        if tur == "go" and not re.search(r"^require", (kok / "go.mod").read_text(encoding="utf-8", errors="ignore"), re.M):
            bagimlilik = False
        if tur == "npm":
            try:
                pj = json.loads((kok / "package.json").read_text(encoding="utf-8"))
                bagimlilik = bool(pj.get("dependencies") or pj.get("devDependencies"))
            except (json.JSONDecodeError, OSError, UnicodeDecodeError, AttributeError):
                pass
        if bagimlilik and not kilit:
            r.ekle(K, f"Bağımlılık sürümleri sabit ({kok.name})", UYARI, "kilit dosyası yok: müşteride farklı sürümler kurulabilir")

    if not kokler:
        r.ekle(K, "Otomatik testler" + on, KALDI, "test bulunamadı (npm test / pytest / go test / cargo test)")  # teslim-kontrol: yoksay
        return
    taban = hedef
    if paket:
        # paket temiz bir kopyada test edilir: içinde node_modules/.venv yoktur, bağımlılıklar sıfırdan kurulur
        taban = cal.gecici_klasor("teslim_temiz_") / "paket"
        shutil.copytree(hedef, taban, symlinks=True)
        kokler = [(t, taban / k.relative_to(hedef)) for t, k in kokler]
        temiz = True
    sonuclar = []
    for tur, kok in kokler:
        alt = str(kok.relative_to(taban))
        ad = etiket if alt == "." else f"{etiket}/{alt}"
        sonuclar.append((tur, ad, testleri_calistir(r, cal, K, tur, kok, ad, temiz, test_zaman)))
    gecen_var = any(s == GECTI for _, _, s in sonuclar)
    for tur, ad, s in sonuclar:
        if s == "betiksiz":
            r.ekle(K, f"Otomatik testler ({tur}, {ad})", UYARI if gecen_var else KALDI,
                   "package.json'da test betiği yok" + (" (araç paketi olabilir; testler başka kökte geçti)"
                                                         if gecen_var else ""))


def kontrol_yazilim(r: Rapor, cal: Calisma, proje: Path, is_md: str | None, test_zaman: int,
                    paket_kokleri: list[tuple[str, Path]] | None = None, temiz: bool = True) -> None:
    K = "Yazılım"
    paketler = [(e, k) for e, k in (paket_kokleri or []) if yazilim_paketi_mi(k)]
    if paketler:
        r.ekle(K, "Denetlenen", GECTI, "müşteriye giden paket(ler): " + ", ".join(e for e, _ in paketler)
               + " · testler her paketin temiz kopyasında koşar")
        for etiket, hedef in paketler:
            yazilim_birimi(r, cal, K, etiket, hedef, True, True, test_zaman)
    elif proje.is_dir():
        r.ekle(K, "Denetlenen", GECTI, str(proje))
        r.ekle(K, "Teslim paketi (zip)", UYARI, "ciktilar/ içinde yazılım paketi yok: müşteriye ne gidecek?")
        dosya_kontrolleri(r, K, [("kod", proje)])
        yazilim_birimi(r, cal, K, "kod", proje, False, temiz, test_zaman)
    else:
        r.ekle(K, "Proje klasörü", KALDI, f"bulunamadı: {proje} (ve ciktilar/ içinde yazılım paketi yok)")
        return

    if proje.is_dir() and paketler:
        kod_dosyalari = {p.name for p in dosyalar(proje) if not p.name.startswith(".env")}
        paket_dosyalari = {p.name for _, h in paketler for p in dosyalar(h)}
        eksik = sorted(kod_dosyalari - paket_dosyalari)
        if eksik:
            r.ekle(K, "kod/ ↔ paket", UYARI, f"kod/'da olup hiçbir pakette olmayan {len(eksik)} dosya: " + ", ".join(eksik[:8]))
    if proje.is_dir():
        kod, cikti = calistir(["git", "status", "--porcelain", "--", "."], cwd=proje, zaman=60)
        if kod == 0 and cikti.strip():
            r.ekle(K, "Commit edilmemiş değişiklik", UYARI, son_satirlar(cikti, 5))

    if is_md is not None:
        kabul = [m for m in bolum_maddeleri(is_md, "Kabul kriterleri") if m]
        r.ekle(K, "Kabul kriterleri yazılı", GECTI if kabul else KALDI,
               f"{len(kabul)} kriter" if kabul else "IS.md'de 'Kabul kriterleri' yok: neyin teslim edildiği ölçülemez")
        tablo = [s for s in bolum(is_md, "Kriter → test").splitlines()
                 if s.strip().startswith("|") and not re.match(r"^\s*\|[\s\-|:]+\|\s*$", s)][1:]
        if kabul:
            r.ekle(K, "Kriter → test tablosu", GECTI if len(tablo) >= len(kabul) else KALDI,
                   f"{len(tablo)} satır / {len(kabul)} kriter")
    r.ekle(K, "Kod incelemesi yapıldı (/code-review)", ELLE, "engelleyici bulgu kalmadı")
    r.ekle(K, "Güvenlik incelemesi yapıldı (/security-review) ya da gereksiz", ELLE,
           "girdi, ağ, dosya, ödeme, kimlik doğrulama varsa zorunlu")
    r.ekle(K, "Kriter → test eşlemesi doğrulandı", ELLE, "her kabul kriteri gerçekten ilgili testle sınanıyor")


# =========================================================================== kontroller: PCB

GERBER_KATMAN = {"F_Cu": (r"f_cu\.g", r"\.gtl$"), "B_Cu": (r"b_cu\.g", r"\.gbl$"), "F_Mask": (r"f_mask\.g", r"\.gts$"),
                 "B_Mask": (r"b_mask\.g", r"\.gbs$"), "F_SilkS": (r"f_silks\.g", r"\.gto$"),
                 "Edge_Cuts": (r"edge_cuts\.g", r"\.gm1$", r"\.gko$")}
GERBER_UZANTI = re.compile(r"\.(gbr|gtl|gbl|gts|gbs|gto|gbo|gtp|gbp|gm1|gko|g\d+)$", re.I)


def pcb_paketleri(kokler: list[tuple[str, Path]]) -> list[tuple[str, Path]]:
    paketler = []
    for e, kok in kokler:
        if any(GERBER_UZANTI.search(d.name) for d in dosyalar(kok, atla=False)):
            paketler.append((e, kok))
    return paketler


def ihlal_sayisi(v) -> int | None:
    """DRC ihlal alanı: sayı, liste ya da {tür: sayı} sözlüğü olabilir; okunamazsa None."""
    if isinstance(v, bool):
        return None
    if isinstance(v, int):
        return v
    if isinstance(v, list):
        return len(v)
    if isinstance(v, dict):
        try:
            return sum(len(x) if isinstance(x, list) else int(x) for x in v.values())
        except (TypeError, ValueError):
            return None
    return None


def kontrol_pcb(r: Rapor, kokler: list[tuple[str, Path]]) -> None:
    paketler = pcb_paketleri(kokler)
    if not paketler:
        r.ekle("PCB", "Üretim paketi", KALDI, "Gerber dosyası bulunamadı (ciktilar/ ya da içindeki zip'lerde)")
        return
    for etiket, paket in paketler:
        K = f"PCB ({etiket})" if len(paketler) > 1 else "PCB"
        tum = list(dosyalar(paket, atla=False))
        adlar = {d: d.name.lower().replace("-", "_") for d in tum}

        def bul(*desenler):
            return [d for d, a in adlar.items() if any(re.search(x, a) for x in desenler)]

        gerberler = [d for d in tum if GERBER_UZANTI.search(d.name)]
        klasorler = sorted({str(d.parent.relative_to(paket)) for d in gerberler})
        if len(klasorler) > 1:
            r.ekle(K, "Gerber'ler tek klasörde", KALDI, "birden çok klasörde Gerber var (eski kopya?): " + ", ".join(klasorler))
        eksik, cift = [], []
        for katman, desen in GERBER_KATMAN.items():
            n = len(bul(*desen))
            if n == 0:
                eksik.append(katman)
            elif n > 1:
                cift.append(katman)
        r.ekle(K, "Gerber katmanları", KALDI if eksik or cift else GECTI,
               "; ".join(filter(None, ["eksik: " + ", ".join(eksik) if eksik else "",
                                       "birden çok dosya: " + ", ".join(cift) if cift else ""])) or ", ".join(GERBER_KATMAN))
        bozuk = []
        for g in gerberler:
            icerik = g.read_bytes().decode("ascii", "ignore")
            if "%FS" not in icerik or "M02*" not in icerik:
                bozuk.append(f"{g.name} ({g.stat().st_size} B)")
        for g in bul(*GERBER_KATMAN["Edge_Cuts"]):
            if not re.search(r"D0?1\*", g.read_bytes().decode("ascii", "ignore")):
                bozuk.append(f"{g.name} (kart dış hattı çizimi yok)")
        r.ekle(K, "Gerber içerikleri", KALDI if bozuk else GECTI,
               ("bozuk/kesik: " + "; ".join(bozuk)) if bozuk else f"{len(gerberler)} dosya: %FS ve M02* var")

        kart = next(iter(bul(r"\.kicad_pcb$")), None)
        kart_metni = kart.read_text(encoding="utf-8", errors="ignore") if kart else ""
        if kart:
            ic = sorted(set(re.findall(r'^\s*\(\d+\s+"(In\d+)\.Cu"', kart_metni, re.M)))
            ic_eksik = [k for k in ic if not bul(rf"{k.lower()}_cu\.g")]
            if ic:
                r.ekle(K, f"İç katmanlar ({len(ic) + 2} katmanlı kart)", KALDI if ic_eksik else GECTI,
                       ("Gerber'i eksik: " + ", ".join(ic_eksik)) if ic_eksik else ", ".join(ic))

        delikler = bul(r"\.drl$", r"\.xln$", r"\.exc$")
        if not delikler:
            r.ekle(K, "Delik dosyası (Excellon)", KALDI, "yok")
        else:
            bozuk_d = [d.name for d in delikler if not ("M48" in (t := d.read_bytes().decode("ascii", "ignore")) and "M30" in t)]
            r.ekle(K, "Delik dosyası (Excellon)", KALDI if bozuk_d else GECTI,
                   ("bozuk/kesik (M48/M30 yok): " + ", ".join(bozuk_d)) if bozuk_d else ", ".join(d.name for d in delikler))
            if "np_thru_hole" in kart_metni:
                metinler = " ".join(d.read_bytes().decode("ascii", "ignore") for d in delikler)
                npth_var = any("npth" in d.name.lower() for d in delikler) or re.search(r"MixedPlating|NonPlated", metinler)
                r.ekle(K, "Kaplamasız delikler (NPTH)", GECTI if npth_var else KALDI,
                       "NPTH dosyası ya da MixedPlating drl var" if npth_var else "kartta NPTH delik var ama delik dosyası yok")

        bom = next(iter(bul(r"^bom.*\.csv$")), None)
        cpl = next(iter(bul(r"^(cpl|pos|position|pick).*\.csv$")), None)
        r.ekle(K, "BOM", GECTI if bom else KALDI, bom.name if bom else "BOM*.csv yok")
        r.ekle(K, "CPL (dizgi)", GECTI if cpl else UYARI, cpl.name if cpl else "CPL yok: yalnız elle montaj yapılacaksa kabul")
        if cpl and not bul(r"f_paste\.g", r"\.gtp$"):
            r.ekle(K, "Pasta katmanı (F_Paste)", KALDI, "SMD dizgi var ama F_Paste Gerber'i yok")
        if bom:
            try:
                bom_kume, eksik_lcsc = bom_tasarimcilari(bom)
                yinelenen, lcsc_sutunu = bom_denetle(bom)
                r.ekle(K, "BOM satırları", KALDI if yinelenen else GECTI,
                       ("birden çok satırda geçen parça: " + ", ".join(yinelenen[:15])) if yinelenen
                       else f"{len(bom_kume)} parça, yinelenen yok")
                if not lcsc_sutunu:
                    r.ekle(K, "LCSC kodları", UYARI, "BOM'da LCSC sütunu yok: fabrika parçaları MPN ile eşleştirmeli")
                elif eksik_lcsc:
                    r.ekle(K, "LCSC kodları", UYARI,
                           f"{len(eksik_lcsc)} BOM satırı siparişte MPN ile eşleştirilmeli: " + "; ".join(eksik_lcsc))
                else:
                    r.ekle(K, "LCSC kodları", GECTI, "hepsi C+rakam biçiminde")
                if cpl:
                    cpl_kume, cpl_sorun = cpl_denetle(cpl)
                    yok = sorted(cpl_kume - bom_kume)
                    r.ekle(K, "CPL ⊂ BOM", KALDI if yok else GECTI,
                           ("BOM'da olmayan: " + ", ".join(yok[:15])) if yok else f"{len(cpl_kume)} parçanın hepsi BOM'da")
                    r.ekle(K, "CPL satırları", KALDI if cpl_sorun else GECTI,
                           "; ".join(cpl_sorun[:12]) or "yinelenen yok; katman, dönüş, konum geçerli")
                    if kart:
                        smd, _ = kart_parcalari(kart_metni)
                        dizilmeyen = sorted((smd & bom_kume) - cpl_kume)
                        r.ekle(K, "BOM'daki SMD parçalar CPL'de", KALDI if dizilmeyen else GECTI,
                               ("dizgi konumu yok (fabrika yerleştiremez): " + ", ".join(dizilmeyen)) if dizilmeyen
                               else f"{len(smd & bom_kume)} SMD parçanın hepsi CPL'de")
                    else:
                        r.ekle(K, "BOM'daki SMD parçalar CPL'de doğrulandı", ELLE, "kicad_pcb pakette yok: otomatik karşılaştırılamadı")
            except (ValueError, csv.Error, UnicodeDecodeError, OSError) as e:
                r.ekle(K, "BOM/CPL okunabilir", KALDI, str(e))

        modeller = bul(r"\.step$", r"\.stp$", r"\.wrl$")
        kucuk = [f"{d.name} ({d.stat().st_size} B)" for d in modeller if d.stat().st_size < 1000]
        if modeller:
            r.ekle(K, "3D model dosyaları", KALDI if kucuk else GECTI,
                   ("boş/indirme hatası: " + ", ".join(kucuk)) if kucuk else f"{len(modeller)} model")

        dj = next(iter(bul(r"^dogrulama\.json$")), None)
        if not dj:
            r.ekle(K, "DRC/ERC kanıtı", KALDI, "dogrulama.json yok: KiCad DRC ve ERC sonucu pakette olmalı")
        else:
            try:
                v = json.loads(dj.read_bytes().decode("utf-8-sig"))
                d = v.get("denetim", {}) if isinstance(v, dict) else {}
                drc = d.get("kicad_drc", {}) if isinstance(d, dict) else {}
                drc = drc if isinstance(drc, dict) else {}
                ihlal = ihlal_sayisi(drc.get("ihlal"))
                ped = drc.get("baglantisiz_ped")
                dolgu = drc.get("dolgu_guncel", True)
                drc_tamam = ihlal == 0 and ped == 0 and dolgu is True
                r.ekle(K, "DRC kanıtı", GECTI if drc_tamam else KALDI,
                       f"ihlal: {'okunamadı' if ihlal is None else ihlal}" + (f" {drc.get('ihlal')}" if ihlal else "")
                       + f", bağlantısız ped: {ped if ped is not None else 'yok'}"
                       + ("" if dolgu is True else ", bakır dolgular güncel değil"))
                erc = str(d.get("erc", "")) if isinstance(d, dict) else ""
                hata = re.search(r"(\d+)\s*hata", erc)
                r.ekle(K, "ERC kanıtı", GECTI if hata and int(hata.group(1)) == 0 else KALDI, erc[:120] or "yok")
                ozet = v.get("kicad_pcb_sha256") if isinstance(v, dict) else None
                if ozet and kart:
                    gercek = hashlib.sha256(kart.read_bytes()).hexdigest()
                    r.ekle(K, "Kanıt güncel (kart özeti)", GECTI if gercek == ozet else KALDI,
                           "kart dosyası kanıttaki sürümle aynı" if gercek == ozet else "kart, DRC/ERC'den sonra değişmiş")
                else:
                    r.ekle(K, "Kanıt güncel (kart özeti)", UYARI,
                           "dogrulama.json'da kicad_pcb_sha256 yok: kanıtın bu kart sürümüne ait olduğu doğrulanamıyor")
            except (json.JSONDecodeError, UnicodeDecodeError, AttributeError, TypeError, ValueError) as e:
                r.ekle(K, "dogrulama.json okunabilir", KALDI, f"{type(e).__name__}: {e} (UTF-8 JSON olmalı)")

        aciklama = bul(r"^(okubeni|readme).*\.(md|txt|pdf)$")
        if not aciklama:
            r.ekle(K, "Üretim açıklaması", UYARI, "OKUBENI/README yok: katman, kalınlık, bakır, yüzey kaplaması yazılı olmalı")
        else:
            m = aciklama[0].read_text(encoding="utf-8", errors="ignore") if aciklama[0].suffix != ".pdf" else ""
            eksik_p = [ad for ad, desen in (("katman", r"katman|layer"), ("kalınlık", r"\d(?:\.\d+)?\s*mm"),
                                             ("bakır", r"\boz\b|µm|um\b"), ("yüzey", r"ENIG|HASL|OSP|kaplama"))
                       if not re.search(desen, m, re.I)]
            r.ekle(K, "Üretim parametreleri yazılı", UYARI if eksik_p else GECTI,
                   ("eksik: " + ", ".join(eksik_p)) if eksik_p else aciklama[0].name)
        on = f" ({etiket})" if len(paketler) > 1 else ""
        r.ekle(K, "JLC dizgi önizlemesi kontrol edildi (dönüş, polarite)" + on, ELLE, "")
        r.ekle(K, "BOM stok ve fiyatının kontrol tarihi yazıldı" + on, ELLE, "")


# =========================================================================== türler ve ana akış

def turleri_belirle(is_md: str | None, kokler: list[tuple[str, Path]], is_klasoru: Path | None) -> list[str]:
    turler = []
    if is_md:
        etiketler = {normal(e) for e in kunye(is_md).get("etiketler", "").split(",") if e.strip()}
        for tur, kume in ESANLAM.items():
            if etiketler & kume:
                turler.append(tur)
    pcb_kokleri = {kok for _, kok in pcb_paketleri(kokler)}
    if pcb_kokleri:
        turler.append("pcb")
    for etiket, kok in kokler:
        if etiket.endswith("!") and yazilim_paketi_mi(kok):
            turler.append("yazilim")
        if kok in pcb_kokleri:
            continue  # PCB paketindeki şema/montaj PDF'leri belge türü eklemez
        for d in dosyalar(kok, atla=False):
            uz = d.suffix.lower()
            if uz in {".pdf"} | OFIS:
                turler.append("belge")
                break
    if is_klasoru and (is_klasoru / "kod").is_dir() and "yazilim" not in turler:
        turler.append("yazilim")
    return [t for t in TURLER if t in turler]


def parmak_izi(yollar: list[Path]) -> str:
    """teslim dosyalarının kısa özeti: dosya eklenir, silinir ya da değişirse değişir."""
    h = hashlib.sha256()
    for kok in yollar:
        for d in dosyalar(kok, atla=False):
            h.update(str(d.relative_to(kok) if d != kok else d.name).encode())
            with d.open("rb") as f:
                for parca in iter(lambda: f.read(1 << 20), b""):
                    h.update(parca)
    return h.hexdigest()[:10] if yollar else ""


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Teslim kapısı")
    ap.add_argument("--is", dest="is_klasoru", help="iş klasörü (isler/<...>)")
    ap.add_argument("--tur", action="append", choices=TURLER, default=None,
                    help="iş türü; birden çok kez verilebilir. Verilmezse IS.md etiketlerinden ve içerikten çıkarılır")
    ap.add_argument("--proje", help="yazılım projesi klasörü ya da PCB/belge paketi (klasör ya da zip)")
    ap.add_argument("--rapor", help="rapor dosyası (varsayılan: <iş>/TESLIM_KONTROL.md)")
    ap.add_argument("--test-zaman", type=int, default=900, help="kurulum/test komutu zaman aşımı, sn")
    ap.add_argument("--temiz-ortam-yok", action="store_true",
                    help="testleri temiz ortam kurmadan mevcut ortamda koştur (yalnız hızlı deneme için)")
    a = ap.parse_args(argv)
    if not a.is_klasoru and not a.tur:
        ap.error("--is ya da --tur gerekli")

    is_klasoru = Path(a.is_klasoru).resolve() if a.is_klasoru else None
    hedef = Path(a.rapor) if a.rapor else (is_klasoru / "TESLIM_KONTROL.md" if is_klasoru else None)
    if hedef and hedef.exists():
        hedef.unlink()  # eski rapor, bu çalıştırma yarıda kalırsa yanıltmasın
    r = Rapor()
    cal = Calisma(r)
    try:
        is_md = None
        baslik = "tek denetim"
        kokler: list[tuple[str, Path]] = []
        if is_klasoru:
            if (is_klasoru / "IS.md").exists():
                is_md = (is_klasoru / "IS.md").read_text(encoding="utf-8")
                baslik = kunye(is_md).get("baslik", is_klasoru.name)
                r.elle_onayli = elle_onaylilar(is_md)
        proje = Path(a.proje).resolve() if a.proje else None
        r.iz = parmak_izi([x for x in (is_klasoru / "ciktilar" if is_klasoru else None, proje) if x and x.exists()])
        if is_klasoru:
            kokler = kontrol_genel(r, cal, is_klasoru, is_md)

        ek_kokler: list[tuple[str, Path]] = []
        if proje and proje.is_file() and arsiv_turu(proje):
            if arsiv_turu(proje) == "tanimsiz":
                r.ekle("Genel", f"{proje.name}: arşiv", KALDI, "bu arşiv biçimi açılamıyor: zip olarak verin")
            else:
                acik = cal.arsiv_ac(proje)
                if acik:
                    ek_kokler = [(f"{proje.name}!", acik)] + arsiv_kokleri(cal, acik)
        elif proje and proje.is_dir():
            ek_kokler = [(proje.name, proje)] + arsiv_kokleri(cal, proje)
        elif proje:
            r.ekle("Genel", "--proje", KALDI, f"bulunamadı ya da tanınmadı: {proje}")

        turler = list(dict.fromkeys(a.tur or turleri_belirle(is_md, kokler, is_klasoru)))
        if not turler:
            r.ekle("Genel", "İş türü", KALDI, "belirlenemedi: IS.md etiketlerine yazilim / belge / pcb / genel ekleyin "
                   "ya da --tur verin")
        else:
            r.ekle("Genel", "İş türü", GECTI, ", ".join(turler))

        cikti_ici = is_klasoru and proje and str(proje).startswith(str(is_klasoru / "ciktilar") + os.sep)
        if ek_kokler and not cikti_ici and not (proje.is_dir() and "yazilim" in turler):
            dosya_kontrolleri(r, "Genel", ek_kokler, paket=proje.is_file())
        for tur in turler:
            if tur == "belge":
                kontrol_belge(r, ek_kokler or kokler)
            elif tur == "pcb":
                kontrol_pcb(r, ek_kokler or kokler)
            elif tur == "yazilim":
                kod = proje if proje and proje.is_dir() else (is_klasoru / "kod" if is_klasoru else Path("."))
                paket = [k for k in (ek_kokler if proje and proje.is_file() else kokler) if k[0].endswith("!")]
                kontrol_yazilim(r, cal, kod, is_md, a.test_zaman, paket, temiz=not a.temiz_ortam_yok)

        md = r.markdown(baslik, turler)
        if hedef:
            hedef.write_text(md, encoding="utf-8")
        print(md)
        if hedef:
            print(f"rapor: {hedef}")
        return r.cikis_kodu()
    except Exception as e:  # beklenmeyen hata: geçti sanılacak bir rapor bırakma
        import traceback
        traceback.print_exc()
        if hedef:
            hedef.write_text(f"# Teslim kontrolü\n\n❌ **BETİK HATASI**: kontrol tamamlanamadı ({type(e).__name__}: {e}). "
                             "Teslim edilemez; hatayı düzeltip yeniden çalıştırın.\n", encoding="utf-8")
        return 1
    finally:
        cal.temizle()


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(1)
