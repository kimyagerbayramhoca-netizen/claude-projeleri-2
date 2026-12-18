#!/usr/bin/env python3
"""Teslim kapısı: müşteriye gidecek bir işi otomatik kontrollerden geçirir.

Kullanım:
  python3 teslim_kontrol.py --is isler/<iş-klasörü> [--tur yazilim|belge|pcb ...] [--proje <yol>]
  python3 teslim_kontrol.py --tur pcb --proje uretim_paketi.zip          # iş klasörü olmadan tek denetim

Sonuçlar:
  GEÇTİ  kontrol başarılı
  KALDI  kesin hata: düzeltilmeden teslim edilmez
  UYARI  bakılmalı; gerekçesiyle kabul edilebilir
  ELLE   otomatik kontrol edilemez; insan gözüyle bakılır

Çıkış kodu: 0 = KALDI yok (teslim edilebilir), 2 = en az bir KALDI, 1 = betik hatası.
Rapor: --is verildiyse <iş-klasörü>/TESLIM_KONTROL.md (ya da --rapor).
Yalnızca Python standart kütüphanesi; PDF için poppler-utils (pdfinfo, pdffonts) kullanılır.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from dataclasses import dataclass, field
from pathlib import Path

GECTI, KALDI, UYARI, ELLE = "GEÇTİ", "KALDI", "UYARI", "ELLE"
ISARET = {GECTI: "✅", KALDI: "❌", UYARI: "⚠️", ELLE: "👁️"}
TURLER = ("yazilim", "belge", "pcb")

ATLANAN_KLASORLER = {".git", "node_modules", "__pycache__", ".venv", "venv", "env", "dist", "build",
                     "target", ".pytest_cache", ".mypy_cache", ".next", ".tox", "vendor"}
METIN_UZANTILARI = {".md", ".txt", ".csv", ".json", ".html", ".htm", ".xml", ".yml", ".yaml", ".toml", ".ini",
                    ".cfg", ".py", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".go", ".rs", ".java", ".kt",
                    ".c", ".h", ".cpp", ".hpp", ".cs", ".php", ".rb", ".swift", ".dart", ".sh", ".sql", ".css",
                    ".scss", ".vue", ".svelte", ".env", ".properties", ".gradle", ".tex", ".rst", ""}
EN_BUYUK_METIN = 5 * 1024 * 1024

YER_TUTUCU = re.compile(r"\b(TODO|FIXME|TBD|XXX)\b|lorem ipsum|\{\{\s*[A-Za-z_]+\s*\}\}", re.I)  # teslim-kontrol: yoksay
SIR_KESIN = [
    ("AWS erişim anahtarı", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),  # teslim-kontrol: yoksay
    ("Özel anahtar", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |ENCRYPTED )?PRIVATE KEY-----")),  # teslim-kontrol: yoksay
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,}\b")),  # teslim-kontrol: yoksay
    ("API anahtarı (sk-)", re.compile(r"\bsk-(?:ant-|proj-)?[A-Za-z0-9_\-]{24,}\b")),  # teslim-kontrol: yoksay
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9\-]{10,}\b")),  # teslim-kontrol: yoksay
    ("Google API anahtarı", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),  # teslim-kontrol: yoksay
    ("Stripe gizli anahtar", re.compile(r"\b(?:sk|rk)_live_[0-9A-Za-z]{20,}\b")),  # teslim-kontrol: yoksay
]
YOKSAY = "teslim-kontrol: yoksay"  # bu işareti taşıyan satır yer tutucu/sır taramasından muaf
SIR_SUPHELI = re.compile(r"(?i)\b(password|passwd|parola|sifre|şifre|secret|api[_-]?key|access[_-]?token)\b"  # teslim-kontrol: yoksay
                         r"\s*[:=]\s*[\"'][^\"'\s]{8,}[\"']")  # teslim-kontrol: yoksay


# --------------------------------------------------------------------------- rapor

@dataclass
class Satir:
    kategori: str
    kontrol: str
    sonuc: str
    ayrinti: str = ""


@dataclass
class Rapor:
    satirlar: list[Satir] = field(default_factory=list)

    def ekle(self, kategori: str, kontrol: str, sonuc: str, ayrinti: str = "") -> None:
        self.satirlar.append(Satir(kategori, kontrol, sonuc, ayrinti.strip()))

    def say(self, sonuc: str) -> int:
        return sum(1 for s in self.satirlar if s.sonuc == sonuc)

    @property
    def teslim_edilebilir(self) -> bool:
        return self.say(KALDI) == 0

    def markdown(self, baslik: str, turler: list[str]) -> str:
        karar = ("✅ **TESLİM EDİLEBİLİR**: kesin hata yok. Uyarı ve elle kontrol satırlarına yine de bakın."
                 if self.teslim_edilebilir else
                 f"❌ **TESLİM EDİLEMEZ**: {self.say(KALDI)} kesin hata var. Düzeltip kontrolü yeniden çalıştırın.")
        sat = [f"# Teslim kontrolü: {baslik}", "",
               f"Tarih: {dt.datetime.now().strftime('%Y-%m-%d %H:%M')} · Türler: {', '.join(['genel'] + turler)}", "",
               karar, "",
               f"{ISARET[GECTI]} {self.say(GECTI)} geçti · {ISARET[KALDI]} {self.say(KALDI)} kaldı · "
               f"{ISARET[UYARI]} {self.say(UYARI)} uyarı · {ISARET[ELLE]} {self.say(ELLE)} elle", "",
               "| | Alan | Kontrol | Ayrıntı |", "|---|---|---|---|"]
        sira = {KALDI: 0, UYARI: 1, ELLE: 2, GECTI: 3}
        for s in sorted(self.satirlar, key=lambda x: sira[x.sonuc]):
            ayr = s.ayrinti.replace("|", "\\|").replace("\n", "<br>")
            sat.append(f"| {ISARET[s.sonuc]} | {s.kategori} | {s.kontrol} | {ayr} |")
        sat += ["", "_Bu rapor `teslim-kontrolu` skill'inin betiğiyle üretildi. Otomatik kontrol hatasızlığı "
                "garanti etmez; ELLE satırları teslimden önce insan gözüyle kontrol edilmelidir._", ""]
        return "\n".join(sat)


# --------------------------------------------------------------------------- yardımcılar

def calistir(komut: list[str], cwd: Path | None = None, zaman: int = 600) -> tuple[int, str]:
    try:
        p = subprocess.run(komut, cwd=cwd, capture_output=True, text=True, timeout=zaman)
        return p.returncode, (p.stdout + p.stderr)
    except FileNotFoundError:
        return 127, f"komut bulunamadı: {komut[0]}"
    except subprocess.TimeoutExpired:
        return 124, f"zaman aşımı ({zaman} sn)"


def son_satirlar(metin: str, n: int = 6) -> str:
    satirlar = [s for s in metin.strip().splitlines() if s.strip()]
    return "\n".join(satirlar[-n:])


def dosyalar(kok: Path):
    """kök altındaki dosyalar; bağımlılık/derleme klasörleri atlanır."""
    if kok.is_file():
        yield kok
        return
    for yol in sorted(kok.rglob("*")):
        if any(p in ATLANAN_KLASORLER for p in yol.relative_to(kok).parts[:-1]):
            continue
        if yol.is_file():
            yield yol


def metin_oku(yol: Path) -> str | None:
    if yol.suffix.lower() not in METIN_UZANTILARI or yol.stat().st_size > EN_BUYUK_METIN:
        return None
    try:
        return yol.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return None


def yer_tutucu_bul(metin: str) -> list[tuple[int, str]]:
    return [(i, s.strip()[:80]) for i, s in enumerate(metin.splitlines(), 1)
            if YER_TUTUCU.search(s) and YOKSAY not in s]


def sir_bul(metin: str) -> tuple[list[tuple[int, str]], list[int]]:
    """(kesin bulgular [(satır, tür)], şüpheli satır numaraları)."""
    kesin, supheli = [], []
    for i, s in enumerate(metin.splitlines(), 1):
        if YOKSAY in s:
            continue
        for ad, desen in SIR_KESIN:
            if desen.search(s):
                kesin.append((i, ad))
        if SIR_SUPHELI.search(s):
            supheli.append(i)
    return kesin, supheli


def teslim_listesi(is_md: str) -> tuple[list[str], list[str], list[str]]:
    """IS.md 'Teslim edilecekler' bölümü: (işaretli, işaretsiz, boş maddeler)."""
    m = re.search(r"^## Teslim edilecekler\s*$(.*?)(?=^## |\Z)", is_md, re.M | re.S)
    isaretli, isaretsiz, bos = [], [], []
    if not m:
        return isaretli, isaretsiz, bos
    for s in m.group(1).splitlines():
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


def bolum_maddeleri(is_md: str, baslik: str) -> list[str]:
    m = re.search(rf"^## {re.escape(baslik)}\s*$(.*?)(?=^## |\Z)", is_md, re.M | re.S)
    if not m:
        return []
    govde = re.sub(r"<!--.*?-->", "", m.group(1), flags=re.S)
    return [re.sub(r"^\s*(?:[-*]|\d+\.)\s*", "", s).strip() for s in govde.splitlines()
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


def pdffonts_gomulu_degil(cikti: str) -> list[str]:
    """pdffonts çıktısından gömülü olmayan yazı tiplerinin adları (son 5 sütun: emb sub uni object ID)."""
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


def bom_tasarimcilari(bom_yolu: Path) -> tuple[set[str], list[str]]:
    """BOM'daki designator kümesi ve LCSC kodu sorunlu satırlar ('R1,R2 (doğrulanmamış: C123?)')."""
    tasarimcilar, eksik_lcsc = set(), []
    with bom_yolu.open(encoding="utf-8-sig", newline="") as f:
        okuyucu = csv.DictReader(f)
        alanlar = {a.lower().strip(): a for a in (okuyucu.fieldnames or [])}
        d_alan = alanlar.get("designator") or alanlar.get("reference") or alanlar.get("references")
        l_alan = next((alanlar[a] for a in alanlar if "lcsc" in a), None)
        if not d_alan:
            raise ValueError(f"Designator sütunu yok ({', '.join(okuyucu.fieldnames or [])})")
        for satir in okuyucu:
            refs = [r for r in re.split(r"[,\s;]+", satir.get(d_alan) or "") if r]
            tasarimcilar.update(refs)
            if l_alan is not None:
                kod = (satir.get(l_alan) or "").strip()
                sorun = lcsc_sorunu(kod)
                if sorun:
                    eksik_lcsc.append(f"{','.join(refs) or '?'} ({sorun}{': ' + kod if kod and kod != '?' else ''})")
    return tasarimcilar, eksik_lcsc


def cpl_tasarimcilari(cpl_yolu: Path) -> set[str]:
    with cpl_yolu.open(encoding="utf-8-sig", newline="") as f:
        okuyucu = csv.DictReader(f)
        alanlar = {a.lower().strip(): a for a in (okuyucu.fieldnames or [])}
        d_alan = alanlar.get("designator") or alanlar.get("ref") or alanlar.get("reference")
        if not d_alan:
            raise ValueError(f"Designator sütunu yok ({', '.join(okuyucu.fieldnames or [])})")
        return {(s.get(d_alan) or "").strip() for s in okuyucu if (s.get(d_alan) or "").strip()}


# --------------------------------------------------------------------------- kontroller

def kontrol_genel(r: Rapor, is_klasoru: Path) -> None:
    K = "Genel"
    is_md_yolu = is_klasoru / "IS.md"
    if not is_md_yolu.exists():
        r.ekle(K, "IS.md var", KALDI, f"bulunamadı: {is_md_yolu}")
        return
    is_md = is_md_yolu.read_text(encoding="utf-8")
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

    cikti = is_klasoru / "ciktilar"
    dosya_listesi = list(dosyalar(cikti)) if cikti.is_dir() else []
    if not dosya_listesi:
        r.ekle(K, "ciktilar/ klasörü", KALDI, "teslim dosyası yok (ciktilar/ boş ya da yok)")
        return
    r.ekle(K, "ciktilar/ klasörü", GECTI, f"{len(dosya_listesi)} dosya")
    dosya_kontrolleri(r, K, cikti, dosya_listesi)


def dosya_kontrolleri(r: Rapor, K: str, kok: Path, dosya_listesi: list[Path]) -> None:
    bos, bozuk_ad, yer, sir_kesin, sir_sup, env = [], [], [], [], [], []
    for d in dosya_listesi:
        ad = str(d.relative_to(kok)) if d != kok else d.name
        boyut = d.stat().st_size
        if boyut == 0:
            bos.append(f"{ad} (0 bayt)")
        elif boyut < 100:
            try:
                icerik = d.read_bytes().decode("utf-8", "ignore")
                if re.search(r"404|not found", icerik, re.I):
                    bos.append(f"{ad} ({boyut} bayt, '{icerik.strip()[:30]}')")
            except OSError:
                pass
        if not d.name.isascii() or " " in d.name:
            bozuk_ad.append(ad)
        if d.name == ".env" or (d.name.startswith(".env.") and not d.name.endswith((".example", ".sample", ".template"))):
            env.append(ad)
        metin = metin_oku(d)
        if metin is None:
            continue
        for satir, ornek in yer_tutucu_bul(metin)[:3]:
            yer.append(f"{ad}:{satir} «{ornek}»")
        kesin, supheli = sir_bul(metin)
        sir_kesin += [f"{ad}:{s} ({tur})" for s, tur in kesin]
        sir_sup += [f"{ad}:{s}" for s in supheli]

    r.ekle(K, "Boş/bozuk dosya", KALDI if bos else GECTI, "; ".join(bos[:10]) or "yok")
    r.ekle(K, "Yer tutucu metin (TODO, FIXME, lorem ipsum, {{…}})", KALDI if yer else GECTI,  # teslim-kontrol: yoksay
           "; ".join(yer[:10]) or "yok")
    r.ekle(K, "Sızan gizli anahtar", KALDI if sir_kesin else GECTI, "; ".join(sir_kesin[:10]) or "yok")
    if sir_sup:
        r.ekle(K, "Şüpheli parola/anahtar ataması", UYARI, "; ".join(sir_sup[:10]))
    if env:
        r.ekle(K, ".env dosyası", KALDI, "teslim paketinde gerçek ortam dosyası var: " + ", ".join(env))
    if bozuk_ad:
        r.ekle(K, "Dosya adları (Türkçe karakter/boşluk)", UYARI,
               "bazı sistemlerde sorun çıkarır: " + "; ".join(bozuk_ad[:10]))


def kontrol_belge(r: Rapor, kok: Path) -> None:
    K = "Belge"
    tum = list(dosyalar(kok)) if kok.exists() else []
    pdfler = [d for d in tum if d.suffix.lower() == ".pdf"]
    ofis = [d for d in tum if d.suffix.lower() in (".docx", ".xlsx", ".pptx")]
    if not (pdfler or ofis):
        r.ekle(K, "Belge çıktısı", UYARI, "PDF/DOCX/XLSX/PPTX bulunamadı")
    for d in pdfler:
        kod, cikti = calistir(["pdfinfo", str(d)], zaman=60)
        if kod == 127:
            r.ekle(K, f"{d.name}: açılıyor", ELLE, "pdfinfo kurulu değil (apt-get install poppler-utils)")
            continue
        m = re.search(r"^Pages:\s+(\d+)", cikti, re.M)
        if kod != 0 or not m or int(m.group(1)) == 0:
            r.ekle(K, f"{d.name}: açılıyor", KALDI, son_satirlar(cikti, 3) or "sayfa yok")
            continue
        r.ekle(K, f"{d.name}: açılıyor", GECTI, f"{m.group(1)} sayfa")
        kod, cikti = calistir(["pdffonts", str(d)], zaman=60)
        if kod == 0:
            eksik = pdffonts_gomulu_degil(cikti)
            r.ekle(K, f"{d.name}: yazı tipleri gömülü", KALDI if eksik else GECTI,
                   ("gömülü değil (başka cihazda farklı görünür): " + ", ".join(eksik)) if eksik else "hepsi gömülü")
    for d in ofis:
        try:
            with zipfile.ZipFile(d) as z:
                bozuk = z.testzip()
                tamam = "[Content_Types].xml" in z.namelist() and bozuk is None
            r.ekle(K, f"{d.name}: dosya yapısı", GECTI if tamam else KALDI,
                   "geçerli Office paketi" if tamam else f"bozuk ya da eksik ({bozuk or '[Content_Types].xml yok'})")
        except zipfile.BadZipFile:
            r.ekle(K, f"{d.name}: dosya yapısı", KALDI, "zip/Office biçiminde değil")
    if pdfler or ofis:
        r.ekle(K, "Sayfa görüntüsü kontrolü", ELLE, "kapak, tablolar, Arapça/özel karakterler, taşma: önizlemeye bakıldı mı?")
        r.ekle(K, "Kaynakla karşılaştırma", ELLE, "eksik bölüm, yanlış aktarım, uydurma isim/sayı yok mu?")


def test_komutu(proje: Path) -> tuple[list[str], str] | None:
    pj = proje / "package.json"
    if pj.exists():
        try:
            test = json.loads(pj.read_text(encoding="utf-8")).get("scripts", {}).get("test", "")
        except json.JSONDecodeError:
            test = ""
        if test and "no test specified" not in test:
            return ["npm", "test", "--silent"], "npm test"
    if (proje / "go.mod").exists():
        return ["go", "test", "./..."], "go test"
    if (proje / "Cargo.toml").exists():
        return ["cargo", "test", "--quiet"], "cargo test"
    py_isareti = any((proje / a).exists() for a in ("pyproject.toml", "pytest.ini", "setup.cfg", "tox.ini", "tests"))
    if py_isareti or any(proje.rglob("test_*.py")) or any(proje.rglob("*_test.py")):
        return [sys.executable, "-m", "pytest", "-q"], "pytest"
    return None


def kontrol_yazilim(r: Rapor, proje: Path, is_md: str | None, test_zaman: int) -> None:
    K = "Yazılım"
    if not proje.is_dir():
        r.ekle(K, "Proje klasörü", KALDI, f"bulunamadı: {proje}")
        return
    r.ekle(K, "Proje klasörü", GECTI, str(proje))

    readme = next((p for p in proje.iterdir() if p.name.lower().startswith("readme")), None)
    if not readme:
        r.ekle(K, "README", KALDI, "kurulum ve kullanım anlatılmadan teslim edilmez")
    else:
        m = readme.read_text(encoding="utf-8", errors="ignore").lower()
        eksik = [ad for ad, desen in (("kurulum", r"kurulum|install"), ("kullanım", r"kullan|usage"))
                 if not re.search(desen, m)]
        r.ekle(K, "README", UYARI if eksik else GECTI,
               ("eksik bölüm: " + ", ".join(eksik)) if eksik else readme.name)

    lisans = next((p for p in proje.iterdir() if p.name.lower().startswith(("license", "licence", "lisans"))), None)
    r.ekle(K, "Lisans / devir", GECTI if lisans else UYARI,
           lisans.name if lisans else "LICENSE yok: müşteriyle kullanım/devir şartları yazılı olmalı")

    kilit = [a for a in ("package-lock.json", "yarn.lock", "pnpm-lock.yaml", "bun.lockb", "poetry.lock", "uv.lock",
                         "Pipfile.lock", "go.sum", "Cargo.lock", "composer.lock", "Gemfile.lock") if (proje / a).exists()]
    req = proje / "requirements.txt"
    if req.exists():
        satirlar = [s.strip() for s in req.read_text(encoding="utf-8", errors="ignore").splitlines()
                    if s.strip() and not s.strip().startswith(("#", "-"))]
        serbest = [s for s in satirlar if "==" not in s]
        if serbest:
            r.ekle(K, "Bağımlılık sürümleri sabit", UYARI, "requirements.txt'te '==' olmayan: " + ", ".join(serbest[:8]))
        else:
            kilit.append("requirements.txt (==)")
    bagimlilik_var = any((proje / a).exists() for a in ("package.json", "pyproject.toml", "requirements.txt",
                                                         "go.mod", "Cargo.toml", "composer.json", "Gemfile"))
    if bagimlilik_var and not kilit:
        r.ekle(K, "Bağımlılık sürümleri sabit", UYARI, "kilit dosyası yok: müşteride farklı sürümler kurulabilir")
    elif kilit:
        r.ekle(K, "Bağımlılık sürümleri sabit", GECTI, ", ".join(kilit))

    dosya_kontrolleri(r, K, proje, list(dosyalar(proje)))

    tk = test_komutu(proje)
    if tk is None:
        r.ekle(K, "Otomatik testler", KALDI, "test bulunamadı (npm test / pytest / go test / cargo test)")  # teslim-kontrol: yoksay
    else:
        komut, ad = tk
        if ad == "npm test" and not (proje / "node_modules").exists():
            kurulum = ["npm", "ci"] if (proje / "package-lock.json").exists() else ["npm", "install"]
            kod, cikti = calistir(kurulum, cwd=proje, zaman=test_zaman)
            if kod != 0:
                r.ekle(K, "Bağımlılık kurulumu", KALDI, son_satirlar(cikti))
        kod, cikti = calistir(komut, cwd=proje, zaman=test_zaman)
        if ad == "pytest" and kod == 5:
            r.ekle(K, f"Otomatik testler ({ad})", KALDI, "pytest hiç test toplamadı")
        else:
            r.ekle(K, f"Otomatik testler ({ad})", GECTI if kod == 0 else KALDI, son_satirlar(cikti, 4))

    kod, cikti = calistir(["git", "status", "--porcelain", "--", "."], cwd=proje, zaman=60)
    if kod == 0 and cikti.strip():
        r.ekle(K, "Commit edilmemiş değişiklik", UYARI, son_satirlar(cikti, 5))

    if is_md is not None:
        kabul = [m for m in bolum_maddeleri(is_md, "Kabul kriterleri") if m]
        r.ekle(K, "Kabul kriterleri yazılı", GECTI if kabul else KALDI,
               f"{len(kabul)} kriter" if kabul else "IS.md'de 'Kabul kriterleri' yok: neyin teslim edildiği ölçülemez")
    r.ekle(K, "Her kabul kriterinin testi var", ELLE, "kriter → test eşlemesi IS.md'de yazılı mı?")
    r.ekle(K, "Kod incelemesi ve güvenlik incelemesi", ELLE, "/code-review ve (girdi/ağ/ödeme varsa) /security-review yapıldı mı?")
    r.ekle(K, "Temiz ortamda kurulum", ELLE, "README adımları sıfırdan bir ortamda denendi mi?")


def kontrol_pcb(r: Rapor, paket: Path) -> None:
    K = "PCB"
    gecici = None
    if paket.is_file() and paket.suffix.lower() == ".zip":
        gecici = Path(tempfile.mkdtemp(prefix="teslim_pcb_"))
        with zipfile.ZipFile(paket) as z:
            z.extractall(gecici)
        paket = gecici
    try:
        if not paket.is_dir():
            r.ekle(K, "Üretim paketi", KALDI, f"bulunamadı: {paket}")
            return
        tum = list(dosyalar(paket))
        adlar = {d: d.name.lower().replace("-", "_") for d in tum}

        def bul(*desenler):
            return [d for d, a in adlar.items() if any(re.search(x, a) for x in desenler)]

        gerekli = {"F_Cu": (r"f_cu\.g", r"\.gtl$"), "B_Cu": (r"b_cu\.g", r"\.gbl$"), "F_Mask": (r"f_mask\.g", r"\.gts$"),
                   "B_Mask": (r"b_mask\.g", r"\.gbs$"), "F_SilkS": (r"f_silks\.g", r"\.gto$"),
                   "Edge_Cuts": (r"edge_cuts\.g", r"\.gm1$", r"\.gko$")}
        eksik = [k for k, d in gerekli.items() if not bul(*d)]
        r.ekle(K, "Gerber katmanları", KALDI if eksik else GECTI,
               ("eksik: " + ", ".join(eksik)) if eksik else ", ".join(gerekli))
        kart = next(iter(bul(r"\.kicad_pcb$")), None)
        if kart:
            ic = sorted(set(re.findall(r'^\s*\(\d+\s+"(In\d+)\.Cu"', kart.read_text(encoding="utf-8", errors="ignore"), re.M)))
            ic_eksik = [k for k in ic if not bul(rf"{k.lower()}_cu\.g")]
            if ic:
                r.ekle(K, f"İç katmanlar ({len(ic) + 2} katmanlı kart)", KALDI if ic_eksik else GECTI,
                       ("Gerber'i eksik: " + ", ".join(ic_eksik)) if ic_eksik else ", ".join(ic))
        delik = bul(r"\.drl$", r"\.xln$", r"\.exc$")
        r.ekle(K, "Delik dosyası (Excellon)", GECTI if delik else KALDI, ", ".join(d.name for d in delik) or "yok")

        bom = next(iter(bul(r"^bom.*\.csv$")), None)
        cpl = next(iter(bul(r"^(cpl|pos|position|pick).*\.csv$")), None)
        r.ekle(K, "BOM", GECTI if bom else KALDI, bom.name if bom else "BOM*.csv yok")
        r.ekle(K, "CPL (dizgi)", GECTI if cpl else UYARI, cpl.name if cpl else "CPL yok: yalnız elle montaj yapılacaksa kabul")
        if cpl and not bul(r"f_paste\.g", r"\.gtp$"):
            r.ekle(K, "Pasta katmanı (F_Paste)", KALDI, "SMD dizgi var ama F_Paste Gerber'i yok")
        if bom:
            try:
                bom_kume, eksik_lcsc = bom_tasarimcilari(bom)
                if eksik_lcsc:
                    r.ekle(K, "LCSC kodları", UYARI,
                           f"{len(eksik_lcsc)} BOM satırı siparişte MPN ile eşleştirilmeli: " + "; ".join(eksik_lcsc))
                else:
                    r.ekle(K, "LCSC kodları", GECTI, "hepsi C+rakam biçiminde")
                if cpl:
                    cpl_kume = cpl_tasarimcilari(cpl)
                    yok = sorted(cpl_kume - bom_kume)
                    r.ekle(K, "CPL ⊂ BOM", KALDI if yok else GECTI,
                           ("BOM'da olmayan: " + ", ".join(yok[:15])) if yok else f"{len(cpl_kume)} parçanın hepsi BOM'da")
            except (ValueError, csv.Error, UnicodeDecodeError) as e:
                r.ekle(K, "BOM/CPL okunabilir", KALDI, str(e))

        modeller = bul(r"\.step$", r"\.stp$", r"\.wrl$")
        kucuk = [f"{d.name} ({d.stat().st_size} B)" for d in modeller if d.stat().st_size < 1000]
        if modeller:
            r.ekle(K, "3D model dosyaları", KALDI if kucuk else GECTI,
                   ("boş/indirme hatası: " + ", ".join(kucuk)) if kucuk else f"{len(modeller)} model")

        dj = next(iter(bul(r"^dogrulama\.json$")), None)
        if dj:
            try:
                v = json.loads(dj.read_text(encoding="utf-8"))
                d = v.get("denetim", {})
                drc = d.get("kicad_drc", {})
                drc_tamam = not drc.get("ihlal") and drc.get("baglantisiz_ped", 1) == 0
                r.ekle(K, "DRC kanıtı (dogrulama.json)", GECTI if drc_tamam else KALDI,
                       f"ihlal={drc.get('ihlal')}, bağlantısız ped={drc.get('baglantisiz_ped')}")
                erc = str(d.get("erc", ""))
                r.ekle(K, "ERC kanıtı (dogrulama.json)", GECTI if re.search(r"\b0 hata\b", erc) else UYARI, erc[:120] or "yok")
            except (json.JSONDecodeError, AttributeError) as e:
                r.ekle(K, "dogrulama.json okunabilir", KALDI, str(e))
        else:
            r.ekle(K, "DRC/ERC kanıtı", ELLE, "dogrulama.json yok: KiCad DRC/ERC raporu pakette mi?")
        r.ekle(K, "JLC önizlemesi", ELLE, "CPL dönüşleri ve polarite JLC dizgi önizlemesinde kontrol edildi mi?")
    finally:
        if gecici:
            shutil.rmtree(gecici, ignore_errors=True)


# --------------------------------------------------------------------------- ana

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Teslim kapısı")
    ap.add_argument("--is", dest="is_klasoru", help="iş klasörü (isler/<...>)")
    ap.add_argument("--tur", action="append", choices=TURLER, default=None,
                    help="iş türü; birden çok kez verilebilir. Verilmezse IS.md etiketlerinden çıkarılır")
    ap.add_argument("--proje", help="yazılım projesi klasörü ya da PCB üretim paketi (klasör/zip)")
    ap.add_argument("--rapor", help="rapor dosyası (varsayılan: <iş>/TESLIM_KONTROL.md)")
    ap.add_argument("--test-zaman", type=int, default=900, help="test komutu zaman aşımı, sn")
    a = ap.parse_args(argv)
    if not a.is_klasoru and not a.tur:
        ap.error("--is ya da --tur gerekli")

    r = Rapor()
    is_klasoru = Path(a.is_klasoru).resolve() if a.is_klasoru else None
    is_md = None
    baslik = "tek denetim"
    if is_klasoru:
        if (is_klasoru / "IS.md").exists():
            is_md = (is_klasoru / "IS.md").read_text(encoding="utf-8")
            baslik = kunye(is_md).get("baslik", is_klasoru.name)
        kontrol_genel(r, is_klasoru)

    turler = list(a.tur or [])
    if not turler and is_md:
        etiketler = {e.strip().lower() for e in kunye(is_md).get("etiketler", "").split(",")}
        turler = [t for t in TURLER if t in etiketler]

    for tur in turler:
        if tur == "belge":
            kontrol_belge(r, Path(a.proje).resolve() if a.proje else (is_klasoru / "ciktilar" if is_klasoru else Path(".")))
        elif tur == "yazilim":
            proje = Path(a.proje).resolve() if a.proje else (is_klasoru / "kod" if is_klasoru else Path("."))
            kontrol_yazilim(r, proje, is_md, a.test_zaman)
        elif tur == "pcb":
            paket = Path(a.proje).resolve() if a.proje else (is_klasoru / "ciktilar" if is_klasoru else Path("."))
            kontrol_pcb(r, paket)

    md = r.markdown(baslik, turler)
    hedef = Path(a.rapor) if a.rapor else (is_klasoru / "TESLIM_KONTROL.md" if is_klasoru else None)
    if hedef:
        hedef.write_text(md, encoding="utf-8")
    print(md)
    if hedef:
        print(f"rapor: {hedef}")
    return 0 if r.teslim_edilebilir else 2


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(1)
