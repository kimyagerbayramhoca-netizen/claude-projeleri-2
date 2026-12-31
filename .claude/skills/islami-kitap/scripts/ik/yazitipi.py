# -*- coding: utf-8 -*-
"""Yazı tipleri ve Türkçe heceleme.

- Metin: künyedeki yazi_tipi (varsayılan Gentium Book Plus: Türkçe + â î û + transkripsiyon harfleri ḥ ṣ ʿ ʾ;
  skill içinde gelir: assets/fonts, ilk kullanımda ~/.local/share/fonts altına tanıtılır).
  Kurulu değilse bir kez `apt-get install fonts-sil-gentiumplus` denenir; olmazsa Linux Libertine O,
  Noto Serif, DejaVu Serif sırasıyla kullanılır.
- Arapça: Amiri; künyede arapca_yazi_tipi ile Scheherazade New (ikisi de skill'le gelir: assets/fonts) ya da
  bilgisayarda kurulu başka bir yazı tipi. Âyetler, süs ve âyet ayraçları bundan etkilenmez.
- Kur'an: KFGQPC HAFS Uthmanic Script (quran.com'un Mushaf metniyle birebir uyumlu). İlk kullanımda indirilir,
  ~/.cache/islami-kitap içinde saklanır; indirilemezse Amiri Quran (assets/fonts) kullanılır.
"""
import os
import re
import shutil
import subprocess
from pathlib import Path

SKILL = Path(__file__).resolve().parents[2]
FONTS = SKILL / "assets" / "fonts"
CACHE = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "islami-kitap"
QPC_URL = "https://quranhub.b-cdn.net/quran/fonts/qpc-hafs/regular/qpc-hafs.ttf"
AR_HARF = re.compile("[\u0621-\u064a]")
QPC_AILE = "KFGQPC HAFS Uthmanic Script"
ARAPCA = {"amiri": "Amiri", "scheherazade": "Scheherazade New", "scheherazadenew": "Scheherazade New"}  # skill'le gelenler
YEDEK_METIN = ["Gentium Book Plus", "Gentium Plus", "Linux Libertine O", "Noto Serif", "DejaVu Serif"]

TR_SESLI = "aeıioöuüâîûāīū"
TR_SESSIZ = "bcçdfgğhjklmnprsştvyzqwxḥṣḍṭẓḳġ"


def _fc_dosya(aile: str, stil: str):
    if not shutil.which("fc-match"):
        return None
    p = subprocess.run(["fc-match", "-f", "%{family}|%{file}", f"{aile}:style={stil}"], capture_output=True, text=True)
    if p.returncode != 0 or "|" not in p.stdout:
        return None
    aileler, dosya = p.stdout.rsplit("|", 1)
    if aile.lower() not in [a.strip().lower() for a in aileler.split(",")]:
        return None
    return dosya


def kurulu_mu(aile: str) -> bool:
    return _fc_dosya(aile, "Regular") is not None


def _paketten_kur(aile: str) -> bool:
    """Skill'le gelen yazı tipini (assets/fonts/<Aile>-*.ttf) kullanıcının yazı tipi klasörüne kopyalayıp tanıtır."""
    dosyalar = sorted(FONTS.glob(aile.replace(" ", "") + "-*.ttf"))
    if not dosyalar:
        return False
    hedef = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share")) / "fonts" / "islami-kitap"
    hedef.mkdir(parents=True, exist_ok=True)
    for f in dosyalar:
        if not (hedef / f.name).exists():
            shutil.copy(f, hedef / f.name)
    if shutil.which("fc-cache"):
        subprocess.run(["fc-cache", "-f", str(hedef)], capture_output=True)
    return kurulu_mu(aile)


def _apt(paket: str):
    if shutil.which("apt-get") and hasattr(os, "geteuid") and os.geteuid() == 0:
        subprocess.run(["apt-get", "install", "-y", "-q", paket], capture_output=True, timeout=300)


class YaziTipleri:
    def __init__(self, istenen: str, arapca: str = None):
        self.notlar = []
        self.metin = None
        adaylar = [istenen] + [a for a in YEDEK_METIN if a != istenen]
        if not kurulu_mu(istenen) and not _paketten_kur(istenen) and istenen.startswith("Gentium"):
            if not _paketten_kur("Gentium Book Plus"):
                _apt("fonts-sil-gentiumplus")
        for a in adaylar:
            if kurulu_mu(a):
                self.metin = a
                break
        if self.metin is None:
            self.metin = "serif"
            self.notlar.append("Uygun metin yazı tipi bulunamadı; sistemin serif yazı tipi kullanıldı.")
        elif self.metin != istenen:
            self.notlar.append(f"'{istenen}' kurulu değil; metin yazı tipi olarak '{self.metin}' kullanıldı.")
        self.metin_dosyalari = {s: _fc_dosya(self.metin, s) for s in ("Regular", "Italic", "Bold", "Bold Italic")}
        self.amiri = {"Regular": str(FONTS / "Amiri-Regular.ttf"), "Bold": str(FONTS / "Amiri-Bold.ttf")}
        self.amiri_quran = str(FONTS / "AmiriQuran.ttf")
        self.arapca, self.arapca_dosyalari = self._arapca(str(arapca or "Amiri").strip())
        self.qpc = self._qpc()
        if not self.qpc:
            self.notlar.append("KFGQPC Hafs yazı tipi indirilemedi: âyetler Amiri Quran ile dizildi (âyet numaraları halkasız).")

    def _arapca(self, istenen):
        """Arapça metnin yazı tipi → (aile, {"Regular": yol, "Bold": yol}): önce skill'le gelenler, sonra kurulu olanlar."""
        aile = ARAPCA.get(istenen.replace(" ", "").lower(), istenen)
        if aile == "Amiri":
            return aile, self.amiri
        skillden = {s: FONTS / f"{aile.replace(' ', '')}-{s}.ttf" for s in ("Regular", "Bold")}
        dosya = {s: str(y) if y.exists() else _fc_dosya(aile, s) for s, y in skillden.items()}
        if dosya["Regular"]:
            return aile, {"Regular": dosya["Regular"], "Bold": dosya["Bold"] or dosya["Regular"]}
        self.notlar.append(f"'{istenen}' bulunamadı; Arapça metin Amiri ile dizildi.")
        return "Amiri", self.amiri

    def arapca_css(self, url=None):
        """Amiri dışında bir Arapça yazı tipi seçildiyse şablonun sonuna eklenen kurallar: aile ve varsa o aileye özel
        ölçüler (assets/arapca/<Aile>.css). url verilirse yazı tipi dosyaları da tanıtılır (PDF)."""
        if self.arapca == "Amiri":
            return ""
        yuz = "".join(f'@font-face {{ font-family: "{self.arapca}"; font-weight: {k}; src: url("{url(self.arapca_dosyalari[s])}"); }}\n'
                      for s, k in (("Regular", "normal"), ("Bold", "bold"))) if url else ""
        olcu = SKILL / "assets" / "arapca" / f"{self.arapca.replace(' ', '')}.css"
        return ("\n" + yuz + f'.ar-i, .ar-p, .dn-ar, aside.dipnot .dn-ar, table.ar-beyit td, .pseg.ar p {{ font-family: "{self.arapca}", "Amiri", serif; }}\n'
                + (olcu.read_text(encoding="utf-8") if olcu.exists() else ""))

    def _qpc(self):
        CACHE.mkdir(parents=True, exist_ok=True)
        hedef = CACHE / "qpc-hafs.ttf"
        if hedef.exists() and hedef.stat().st_size > 100_000:
            return str(hedef)
        sistem = _fc_dosya(QPC_AILE, "Regular")
        if sistem:
            return sistem
        try:
            if shutil.which("curl"):
                subprocess.run(["curl", "-sSfL", "--max-time", "60", "-o", str(hedef), QPC_URL], check=True, capture_output=True)
            else:
                import urllib.request
                urllib.request.urlretrieve(QPC_URL, hedef)
            if hedef.stat().st_size > 100_000:
                return str(hedef)
        except Exception:  # noqa: BLE001
            pass
        if hedef.exists():
            hedef.unlink()
        return None


def heceleme_sozlugu() -> Path:
    """Türkçe heceleme kalıpları (Liang biçimi): her sessiz, kendisinden sonra sesli geliyorsa yeni heceyi başlatır;
    yan yana iki sesli arasında hece biter (sa-at, şi-ir). Kesme işaretinin iki yanında bölünmez."""
    yol = CACHE / "hyph_tr_TR.dic"
    if yol.exists():
        return yol
    CACHE.mkdir(parents=True, exist_ok=True)
    kaliplar = set()
    for c in TR_SESSIZ:
        for v in TR_SESLI:
            kaliplar.add(f"1{c}{v}")
    for v1 in TR_SESLI:
        for v2 in TR_SESLI:
            kaliplar.add(f"{v1}1{v2}")
    for ap in ("'", "’"):
        kaliplar.add(f"2{ap}2")
        for c in TR_SESSIZ:
            kaliplar.add(f"{ap}2{c}")
    yol.write_text("UTF-8\n" + "\n".join(sorted(kaliplar)) + "\n", encoding="utf-8")
    return yol


def hecelemeyi_kaydet():
    try:
        import pyphen
    except ImportError:
        return False
    yol = heceleme_sozlugu()
    for k in ("tr", "tr_TR", "tr-TR"):
        pyphen.LANGUAGES[k] = yol
    # "İ".lower() iki karakter verir (i + birleşik nokta) ve bölme yerleri kayar: önce düz i'ye çevir.
    if not getattr(pyphen.HyphDict.positions, "_tr", False):
        asil = pyphen.HyphDict.positions

        def positions(self, word):
            return asil(self, word.replace("İ", "i"))
        positions._tr = True
        pyphen.HyphDict.positions = positions
    return True


def yaslamayi_duzelt():
    """Yaslanan Arapça satır kenardan taşmasın. WeasyPrint satırı doğru ölçer, sonra yaslamak için boşluklara ayrı nitelik
    koyar; Amiri'nin boşluğun iki yanındaki harfleri birbirine yaklaştıran ayarı ("أنه كان", "جماعة كثيرة") o yerde düşer
    ve satır 1,3 mm uzar. Yaslanmış satır yeniden ölçülür, fark kelime aralarından alınır; satır bölünmesi değişmez."""
    try:
        from weasyprint.formatting_structure.boxes import TextBox
        from weasyprint.layout import inline
        from weasyprint.text.line_break import Layout, line_size
        asil, bosluk_say = inline.add_word_spacing, inline.count_expandable_spaces
    except (ImportError, AttributeError):  # WeasyPrint'in iç adları değişmiş: düzeltmesiz diz
        return False
    if getattr(asil, "_duzeltilmis", False):
        return True

    def add_word_spacing(context, box, aralik, x):
        x = asil(context, box, aralik, x)
        n = bosluk_say(box) if isinstance(box, TextBox) and AR_HARF.search(box.text) else 0
        for _ in range(2 if n else 0):
            duzen = Layout(box.style, aralik)
            duzen.set_text(box.text, justify=True)
            fark = line_size(duzen.get_first_line()[0], box.style)[0] - box.width
            duzen.deactivate()
            box.pango_layout = duzen
            if abs(fark) < 0.05:
                break
            aralik -= fark / n
        return x
    add_word_spacing._duzeltilmis = True
    add_word_spacing._asil = asil
    inline.add_word_spacing = add_word_spacing
    return True
