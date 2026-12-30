# -*- coding: utf-8 -*-
"""Şâmile (shamela.ws) sayfaları: indirir, saklar, müellifin metnini muhakkikin dipnotundan ayırır.

Sayfalar kitabın yanındaki .onbellek/samile/ klasöründe durur; ikinci çalıştırma ağ istemez. Neşrin dizgisi ve
muhakkik notları telifli olabilir: klasör kendi .gitignore'uyla kurulur, depoya girmez.

Siteye yük bindirilmez: saniyede en çok iki istek gider, geçici hatada bütün istekler bekler. Site isteği reddederse (403, 429)
ya da art arda birkaç sayfada cevap vermezse indirme orada durur.
"""
import html
import os
import re
import shutil
import ssl
import subprocess
import threading
import time
import unicodedata
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

ADRES = re.compile(r"shamela\.ws/book/(\d{1,9})(?!\d)(?:/(\d{1,9})(?!\d))?")
ARALIK = 0.5              # iki istek arasında en az bu kadar saniye
BEKLE = (2, 6)            # geçici hatadan sonra yeniden denemeden önce beklenen saniyeler
EN_COK_BEKLE = 60         # sitenin Retry-After ile istediği bekleme bundan uzunsa beklenmez, durulur
EN_COK_DUSEN = 3          # art arda bu kadar sayfa alınamazsa durulur
RAKAM = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")
IC_SAYFA = re.compile(r"[ \t]*⦗[^⦗⦘\d]*(\d+)[^⦗⦘]*⦘[ \t]*")


class SamileHatasi(Exception):
    """Sayfa getirilemedi. yok: site 'böyle bir sayfa yok' dedi (bağlantı yanlış); değilse sayfaya bakılamamıştır."""
    def __init__(self, mesaj, yok=False):
        super().__init__(mesaj)
        self.yok = yok


@dataclass
class Sayfa:
    kitap: int
    no: int
    eser: str = ""        # Şâmile'deki kitap adı
    bolum: str = ""       # sayfanın içinde bulunduğu bab ya da fasıl
    cilt: int = None
    basili: int = None    # basılı nüshanın sayfa numarası
    govde: str = ""       # müellifin metni
    hamis: str = ""       # muhakkikin dipnotları
    ic: list = field(default_factory=list)  # [(govde içindeki yer, basılı sayfa)]: sayfa ortasında başlayan basılı sayfalar

    @property
    def url(self):
        return f"https://shamela.ws/book/{self.kitap}/{self.no}"

    @property
    def basililar(self):
        """Bu Şâmile sayfasında bulunan basılı sayfaların numaraları; ilki yazılmamışsa None"""
        return [self.basili, *(n for _, n in self.ic)]


def adresler(metin):
    """Metindeki Şâmile bağlantıları: [(kitap, sayfa)]; bağlantıda sayfa yoksa (kitap, None)"""
    return [(int(m[1]), int(m[2]) if m[2] else None) for m in ADRES.finditer(str(metin))]


def adres(link):
    return next(iter(adresler(link)), None)


def _istek(url):
    """→ (HTTP kodu, metin, Retry-After saniyesi ya da None). Bağlantı kurulamazsa kod 0, metin hatanın kendisidir."""
    try:
        ctx = ssl.create_default_context(cafile=os.environ.get("SSL_CERT_FILE") or os.environ.get("REQUESTS_CA_BUNDLE") or None)
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "islami-kitap"}), timeout=40, context=ctx) as r:
            return r.status, r.read().decode("utf-8", "replace"), None
    except urllib.error.HTTPError as e:
        bekle = (e.headers.get("Retry-After") or "").strip()
        return e.code, "", int(bekle) if bekle.isdigit() else None
    except Exception as e:  # noqa: BLE001
        hata, sertifika = str(e), isinstance(getattr(e, "reason", e), ssl.SSLCertVerificationError)
    if sertifika and shutil.which("curl"):  # Python sistemin sertifikalarını bulamamış olabilir; curl kendi yerinden okur
        p = subprocess.run(["curl", "-sSL", "--max-time", "40", "-A", "islami-kitap", "-w", "\n%{http_code}", url], capture_output=True)
        govde, _, kod = p.stdout.decode("utf-8", "replace").rpartition("\n")
        if p.returncode == 0 and kod.isdigit():
            return int(kod), govde, None
        hata = p.stderr.decode("utf-8", "replace").strip() or hata
    return 0, hata, None


def _duz(s):
    """Sayfanın HTML parçası → düz metin; satır sonları durur, kopyalama düğmeleri atılır."""
    s = re.sub(r"<a [^>]*\bbtn_tag\b.*?</a>", "", s, flags=re.S)
    s = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"</p>|<br\s*/?>", "\n", s)))
    s = re.sub(r"[^\S\n]+", " ", unicodedata.normalize("NFC", s))
    return re.sub(r" ?\n[ \n]*", "\n", s).strip()


def coz(kitap, no, ham):
    """Sayfanın HTML'i → Sayfa. Gövde ve basılı sayfa numarası sayfadan okunur; metin bulunamazsa ya da boşsa SamileHatasi."""
    bas = re.search(r"<title>(.*?)</title>", ham, re.S)
    g = re.search(r'<div class="nass"([^>]*)>(.*?)(?:</div>\s*)?<div id="appended_pages"', ham, re.S)
    if not bas or not g or f'data-page-id="{no}"' not in g[1]:
        raise SamileHatasi("sayfanın metni bulunamadı (Şâmile'nin sayfa düzeni değişmiş olabilir)")
    s = Sayfa(kitap, no)
    parca = [x.strip() for x in re.split(r"\s-(?=\s)", html.unescape(bas[1]))]
    while parca and re.match(r"^[جص]\s*\S+$", parca[0]):
        im, deger = parca[0][0], parca.pop(0)[1:].strip().translate(RAKAM)
        if deger.isdigit():  # "ج المقدمة": numarası yok
            setattr(s, "cilt" if im == "ج" else "basili", int(deger))
    if parca and parca[-1] == "المكتبة الشاملة":
        parca.pop()
    s.eser, s.bolum = (parca[0] if parca else "").removeprefix("كتاب "), " - ".join(parca[1:])
    govde, _, alt = g[2].partition("<hr")
    dipnot = r'<(p|div) class="hamesh"[^>]*>.*?</\1>'
    s.hamis = _duz("\n".join([m[0] for m in re.finditer(dipnot, govde, re.S)] + ["<hr" + alt if alt else ""]))
    govde = _duz(re.sub(dipnot, "", govde, flags=re.S))
    son, parcalar = 0, []
    for m in IC_SAYFA.finditer(govde):  # ⦗٢١١⦘: buradan sonrası basılı nüshanın 211. sayfasıdır
        parcalar += [govde[son:m.start()], " "]
        s.ic.append((sum(map(len, parcalar)), int(m[1].translate(RAKAM))))
        son = m.end()
    s.govde = "".join(parcalar) + govde[son:]
    if not s.govde.strip() and not s.hamis:
        raise SamileHatasi("sayfanın metni sitede boş: basılı nüshadan ya da başka neşirden bakın")
    return s


class Depo:
    """Şâmile sayfalarının önbelleği. getir() sayfayı önce klasörde arar, yoksa siteden indirip saklar."""

    def __init__(self, klasor, cevrimdisi=False):
        self.klasor = Path(klasor) / ".onbellek" / "samile"
        self.cevrimdisi = cevrimdisi
        self.dur = ""             # site isteği reddettiyse ya da cevap vermiyorsa sebebi: sonraki sayfalar istenmez
        self.sayfalar, self.hatalar = {}, {}
        self._sira, self._sonraki, self._dusen = threading.Lock(), 0.0, 0

    def _yol(self, kitap, no):
        return self.klasor / f"{kitap}-{no}.html"

    def var_mi(self, kitap, no):
        return self._yol(kitap, no).exists()

    def getir(self, kitap, no):
        """→ Sayfa; getirilemezse SamileHatasi. Aynı sayfa ikinci kez istenmez, hata da akılda tutulur."""
        a = (kitap, no)
        if a not in self.sayfalar:
            if a in self.hatalar:
                raise self.hatalar[a]
            try:
                self.sayfalar[a] = self._bul(kitap, no)
            except SamileHatasi as e:
                self.hatalar[a] = e
                raise
        return self.sayfalar[a]

    def _bul(self, kitap, no):
        yol = self._yol(kitap, no)
        if yol.exists():
            try:
                return coz(kitap, no, yol.read_text(encoding="utf-8"))
            except (UnicodeDecodeError, SamileHatasi):
                pass  # yarım kalmış ya da bozulmuş dosya
        if self.cevrimdisi:
            raise SamileHatasi("sayfa önbellekte yok ya da bozuk, çevrimdışı çalışılıyor")
        ham = self._indir(f"https://shamela.ws/book/{kitap}/{no}")
        sayfa = coz(kitap, no, ham)
        self.klasor.mkdir(parents=True, exist_ok=True)
        (self.klasor / ".gitignore").write_text("# Neşrin metni depoya girmez\n*\n", encoding="utf-8")
        gecici = yol.with_suffix(f".{threading.get_ident()}.tmp")
        bas = re.search(r"<title>.*?</title>", ham, re.S)[0]
        gecici.write_text(bas + ham[ham.index('<div class="nass"'):ham.index('<div id="appended_pages"')] + '<div id="appended_pages">',
                          encoding="utf-8")
        gecici.replace(yol)
        return sayfa

    def _beklet(self, sn):
        """Hiçbir sayfanın isteği sn saniyeden önce gitmez."""
        with self._sira:
            self._sonraki = max(self._sonraki, time.monotonic() + sn)

    def _indir(self, url):
        for bekle in (*BEKLE, None):
            with self._sira:
                time.sleep(max(0.0, self._sonraki - time.monotonic()))
                if self.dur:
                    raise SamileHatasi(self.dur)
                self._sonraki = time.monotonic() + ARALIK
            kod, metin, sonra = _istek(url)
            if kod in (200, 404):
                self._dusen = 0
            if kod == 200:
                return metin
            if kod == 404:
                raise SamileHatasi("Şâmile'de böyle bir sayfa yok (404)", yok=True)
            if kod == 403 or kod == 429 and (sonra is None or sonra > EN_COK_BEKLE or bekle is None):
                self.dur = f"site isteği reddetti (HTTP {kod}); bir süre sonra yeniden deneyin"
                raise SamileHatasi(self.dur)
            if bekle is not None:
                self._beklet(sonra if kod == 429 else bekle)
        sebep = f"HTTP {kod}" if kod else metin
        self._dusen += 1
        if self._dusen >= EN_COK_DUSEN:
            self.dur = f"site cevap vermiyor ({sebep}); bir süre sonra yeniden deneyin"
        raise SamileHatasi(f"shamela.ws'e ulaşılamadı ({sebep})")

    def indir(self, adresler, bildir=None):
        """Verilen sayfaları önceden getirir; hatalar akılda kalır, getir() onları yeniden verir."""
        eksik = [a for a in dict.fromkeys(adresler) if not self.var_mi(*a) and a not in self.hatalar]
        if self.cevrimdisi or not eksik:
            return

        def bir(a):
            try:
                self.getir(*a)
            except SamileHatasi:
                pass
        if bildir:
            bildir(0, len(eksik))
        with ThreadPoolExecutor(3) as havuz:
            for i, _ in enumerate(havuz.map(bir, eksik), 1):
                if bildir and i % 50 == 0 and i < len(eksik) and not self.dur:
                    bildir(i, len(eksik))
