# -*- coding: utf-8 -*-
"""Sesli kitap: kitap.md → bölüm işaretli M4B (Apple Books, Android sesli kitap uygulamaları) + bölüm bölüm MP3.

Türkçe metin yerel bir yapay ses (Piper, tr_TR-dfki-medium) ile okunur; âyet kutularının yerine seçilen
kârînin tilâveti (everyayah.com, âyet âyet MP3) girer, ardından meali okunur. Hadis, söz ve duaların Arapçası
okunmaz (Türkçe ses Arapçayı doğru telaffuz edemez); Türkçesi ve dualarda okunuşu okunur. Dipnotlar okunmaz.
"""
import re
import shutil
import subprocess
import tempfile
import urllib.request
import wave
from pathlib import Path

from . import kaynak as kaynakmod
from .satir import duz, tipografi
from .veri import sure_adi

SES_KLASORU = Path.home() / ".local/share/islami-kitap/piper"
SESLER = {
    "dfki": ("tr_TR-dfki-medium", "https://huggingface.co/rhasspy/piper-voices/resolve/main/tr/tr_TR/dfki/medium/"),
}
KARILER = {
    "alafasy": ("Alafasy_128kbps", "Mişârî Râşid el-Afâsî"),
    "husari": ("Husary_128kbps", "Mahmûd Halîl el-Husarî"),
    "minsavi": ("Minshawy_Murattal_128kbps", "Muhammed Sıddîk el-Minşâvî"),
    "abdulbasit": ("Abdul_Basit_Murattal_192kbps", "Abdülbâsıt Abdüssamed"),
    "sudeys": ("Abdurrahmaan_As-Sudais_192kbps", "Abdurrahman es-Sudeys"),
}
TILAVET = "https://everyayah.com/data/{kari}/{sure:03d}{ayet:03d}.mp3"
ARAPCA = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF﴾﴿«»]+")
KISALTMA = [
    (r"\bHz\.", "Hazreti"), (r"\bb\. ", "bin "), (r"\bbnt\. ", "binti "), (r"\bvb\.", "ve benzeri"),
    (r"\bvs\.", "vesaire"), (r"\bbk\.", "bakınız"), (r"\bnr\. ?", "numara "), (r"\bs\. (?=\d)", "sayfa "),
    (r"\bc\. (?=\d)", "cilt "), (r"\bö\. (?=\d)", "ölüm "), (r"\bh\. (?=\d)", "hicrî "), (r"\bm\. (?=\d)", "milâdî "),
    (r"\ba\.g\.e\.", "aynı eser"), (r"\by\.y\.", "yayın yeri yok"),
]


def _indir(url, hedef: Path):
    hedef.parent.mkdir(parents=True, exist_ok=True)
    gecici = hedef.with_suffix(hedef.suffix + ".part")
    with urllib.request.urlopen(url, timeout=120) as r, open(gecici, "wb") as f:
        shutil.copyfileobj(r, f)
    gecici.rename(hedef)


def ses_modeli(ad="dfki"):
    """Piper Türkçe ses modelini (ilk kullanımda ~63 MB) indirir; .onnx yolunu döndürür."""
    dosya, adres = SESLER.get(ad, SESLER["dfki"])
    onnx = SES_KLASORU / f"{dosya}.onnx"
    for son in (".onnx", ".onnx.json"):
        p = SES_KLASORU / f"{dosya}{son}"
        if not p.exists():
            _indir(adres + dosya + son, p)
    return onnx


def piper_kur():
    try:
        import piper  # noqa: F401
        return True
    except ImportError:
        r = subprocess.run([__import__("sys").executable, "-m", "pip", "install", "-q", "piper-tts"],
                           capture_output=True, text=True)
        return r.returncode == 0


def _roma(r):
    d = {"I": 1, "V": 5, "X": 10, "L": 50}
    n = 0
    for i, c in enumerate(r):
        v = d[c]
        n += -v if i + 1 < len(r) and d[r[i + 1]] > v else v
    return n


def konusma(metin: str) -> str:
    """Yapay sesin okuyacağı metin: Arapça harfler, köşeli/süslü işaretler çıkar; kısaltmalar açılır."""
    s = ARAPCA.sub(" ", metin)
    s = re.sub(r"\b([IVXL]+), ?(\d+)", lambda m: f"cilt {_roma(m.group(1))}, sayfa {m.group(2)}", s)
    for d, y in KISALTMA:
        s = re.sub(d, y, s)
    s = s.replace("’", "'").replace("“", '"').replace("”", '"').replace("…", ".")
    s = re.sub(r"\[\d+\]", "", s)
    s = re.sub(r"\(\s*\)", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


class Bolum:
    def __init__(self, ad):
        self.ad = ad
        self.parcalar = []  # ("s", metin) | ("t", (sure, ayet)) | ("b", saniye) | ("i", alt bölüm adı)

    def isaret(self, ad):
        ad = konusma(ad)
        if ad:
            self.parcalar.append(("i", ad))

    def soyle(self, metin, ara=0.35):
        m = konusma(metin)
        if m and re.search(r"\w", m):
            self.parcalar.append(("s", m))
            if ara:
                self.parcalar.append(("b", ara))

    def bekle(self, sn):
        self.parcalar.append(("b", sn))


class Senaryo:
    """Kitabı okunacak parçalara çevirir."""

    def __init__(self, k, tilavet=True):
        self.k = k
        self.tilavet = tilavet
        self.yazim = k.meta.get("yazim", "diyanet")

    def d(self, metin):
        return duz(metin, self.k)

    def ayet(self, bl, b):
        atif = b.get("atif")
        trler = [o[1] for o in b["ogeler"] if o[0] == "tr"]
        if atif and self.tilavet and not atif.k_bas:
            for a in range(atif.bas, atif.son + 1):
                bl.parcalar.append(("t", (atif.sure, a)))
                bl.bekle(0.5)
            if trler:
                bl.soyle("Meâli:", 0.2)
        for t in trler:
            bl.soyle(self.d(t))
        if atif:
            a = f"{atif.bas}" if atif.bas == atif.son else f"{atif.bas} ile {atif.son}"
            bl.soyle(f"{sure_adi(atif.sure, self.yazim)} sûresi, âyet {a}.", 0.6)

    def kutu(self, bl, b):
        tur = b["kutu"]
        if tur == "ayet":
            return self.ayet(bl, b)
        if tur in ("arapca",):
            return
        og = b["ogeler"]
        bas = b.get("baslik") or ""
        if tur == "soz" and bas:
            bl.soyle(self.d(bas) + " şöyle der:", 0.2)
        elif tur in ("dua", "kavram", "not", "uyari") and bas:
            bl.soyle(self.d(bas) + ".", 0.3)
        okunus_var = any(o[0] == "okunus" for o in og)
        for o in og:
            if o[0] == "okunus":
                bl.soyle("Okunuşu: " + self.d(o[1]))
            elif o[0] == "tr":
                bl.soyle(("Anlamı: " if tur == "dua" and okunus_var else "") + self.d(o[1]))
            elif o[0] == "misra":
                bl.soyle(self.d(o[1]), 0.5)
            elif o[0] == "beyit":
                bl.soyle(self.d(o[1][0]), 0.3)
                bl.soyle(self.d(o[1][1]), 0.6)
        if b.get("kaynak") and tur in ("hadis", "soz", "dua"):
            bl.soyle("Kaynak: " + self.d(b["kaynak"]) + ".", 0.6)
        bl.bekle(0.4)

    def blok(self, bl, b):
        t = b["tur"]
        if t == "p":
            bl.soyle(self.d(b["metin"]))
        elif t == "baslik":
            if b["seviye"] == 2:
                bl.isaret(self.d(b["metin"]))
            bl.bekle(0.6)
            bl.soyle(self.d(b["metin"]) + ".", 0.7)
        elif t == "liste":
            for j, o in enumerate(b["ogeler"], 1):
                bl.soyle((f"{j}. " if b["sirali"] else "") + self.d(o), 0.3)
        elif t == "tablo":
            for r in b["satirlar"]:
                bl.soyle(", ".join(f"{self.d(h)}: {self.d(c)}" for h, c in zip(b["baslik"], r)) + ".", 0.3)
        elif t == "besmele":
            if self.tilavet:
                bl.parcalar.append(("t", (1, 1)))
                bl.bekle(0.6)
        elif t == "ayrac":
            bl.bekle(1.4)
        elif t == "kutu":
            self.kutu(bl, b)
        elif t == "izah_bas":
            bl.bekle(0.8)
            bl.soyle("Açıklama" + (": " + self.d(b["baslik"]) if b.get("baslik") else "") + ".", 0.6)
        elif t == "izah_son":
            bl.soyle("Açıklamanın sonu.", 0.4)
            bl.bekle(0.8)
        elif t == "paralel":
            if b.get("tr_baslik"):
                bl.isaret(self.d(b["tr_baslik"]))
                bl.bekle(0.5)
                bl.soyle(self.d(b["tr_baslik"]) + ".", 0.6)
            for metin in b["tr"]:
                bl.soyle(self.d(metin))
            if b.get("kaynak"):
                bl.soyle("Kaynak: " + self.d(b["kaynak"]) + ".", 0.6)
            bl.bekle(0.8)

    def kur(self, ses_adi, kari_adi):
        m = self.k.meta
        bolumler = []
        g = Bolum("Giriş")
        if self.tilavet:
            g.parcalar.append(("t", (1, 1)))
            g.bekle(0.8)
        g.soyle(tipografi(m["baslik"]) + ".", 0.5)
        if m["alt_baslik"]:
            g.soyle(tipografi(m["alt_baslik"]) + ".", 0.5)
        if m["yazar"]:
            g.soyle(tipografi(m["yazar"]) + ".", 0.5)
        if m.get("cevirmen"):
            g.soyle("Çeviren: " + tipografi(m["cevirmen"]) + ".", 0.4)
        g.soyle("Bu sesli kitap yapay sesle okunmuştur." + (f" Âyetleri {kari_adi} okumaktadır." if self.tilavet else ""), 1.0)
        bolumler.append(g)
        for bol in kaynakmod.bolumler(self.k):
            bb = bol["baslik"]
            if bb is None and not bol["bloklar"]:
                continue
            ad = (tipografi(bb["etiket"]) + ": " if bb and bb.get("etiket") else "") + (self.d(bb["metin"]) if bb else "Giriş")
            bl = Bolum(ad)
            if bb:
                bl.soyle(ad + ".", 0.9)
            for b in bol["bloklar"]:
                self.blok(bl, b)
            if bb is None and bolumler and len(bolumler) == 1 and not any(p[0] in "st" for p in bl.parcalar):
                continue
            bolumler.append(bl)
        return bolumler


def _tilavet(kari, sure, ayet, onbellek: Path, td: Path, hz):
    """Âyet tilâvetini indirir (önbellekli), ses modeliyle aynı biçimde WAV'a çevirir; yoksa None."""
    mp3 = onbellek / kari / f"{sure:03d}{ayet:03d}.mp3"
    if not mp3.exists():
        try:
            _indir(TILAVET.format(kari=kari, sure=sure, ayet=ayet), mp3)
        except Exception:  # noqa: BLE001
            return None
    out = td / f"t{sure}_{ayet}.wav"
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), "-ac", "1", "-ar", str(hz), "-sample_fmt", "s16",
                        str(out)], capture_output=True)
    return out if r.returncode == 0 else None


def uret(k, hedef: Path, ses="dfki", kari="alafasy", tilavet=True, mp3=True):
    if not shutil.which("ffmpeg"):
        raise RuntimeError("ffmpeg bulunamadı (apt-get install ffmpeg)")
    if not piper_kur():
        raise RuntimeError("piper-tts kurulamadı (pip install piper-tts)")
    import warnings
    warnings.filterwarnings("ignore", category=DeprecationWarning)
    try:
        from piper_tts import PiperVoice
    except ImportError:
        from piper import PiperVoice
    onnx = ses_modeli(ses)
    voice = PiperVoice.load(str(onnx))
    kari_kod, kari_adi = KARILER.get(kari, KARILER["alafasy"])
    eski = k.meta.get("saygi_bicimi")
    k.meta["saygi_bicimi"] = "acik"  # (s.a.v.) yerine "sallallâhu aleyhi ve sellem" okunsun
    try:
        bolumler = Senaryo(k, tilavet).kur(ses, kari_adi)
    finally:
        k.meta["saygi_bicimi"] = eski
    onbellek = k.klasor / ".onbellek" / "tilavet"
    notlar, eksik_tilavet = [], 0
    hedef.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        hz, sure_toplam, isaretler, wavlar = None, 0.0, [], []
        for i, bl in enumerate(bolumler):
            yol = td / f"b{i:03d}.wav"
            ic_isaret = []  # (kare, ad)
            with wave.open(str(yol), "wb") as w:
                ilk = True
                kare = 0
                for tur, deger in bl.parcalar:
                    if tur == "i":
                        ic_isaret.append((kare, deger))
                        continue
                    if tur == "s":
                        gec = td / "s.wav"
                        with wave.open(str(gec), "wb") as sw:
                            voice.synthesize_wav(deger, sw)
                        with wave.open(str(gec), "rb") as r:
                            if ilk:
                                w.setparams(r.getparams())
                                hz = r.getframerate()
                                ilk = False
                            w.writeframes(r.readframes(r.getnframes()))
                            kare += r.getnframes()
                    elif tur == "b":
                        if ilk:
                            continue
                        w.writeframes(b"\x00\x00" * int(hz * deger))
                        kare += int(hz * deger)
                    elif tur == "t":
                        t = _tilavet(kari_kod, deger[0], deger[1], onbellek, td, hz or voice.config.sample_rate)
                        if not t:
                            eksik_tilavet += 1
                            continue
                        with wave.open(str(t), "rb") as r:
                            if ilk:
                                w.setparams(r.getparams())
                                hz = r.getframerate()
                                ilk = False
                            w.writeframes(r.readframes(r.getnframes()))
                            kare += r.getnframes()
                if ilk:  # boş bölüm
                    w.setparams((1, 2, voice.config.sample_rate, 0, "NONE", "not compressed"))
                    hz = voice.config.sample_rate
                w.writeframes(b"\x00\x00" * int((hz or 22050) * 1.2))
            with wave.open(str(yol), "rb") as r:
                sn = r.getnframes() / r.getframerate()
            if sn < 1.5:
                continue
            noktalar = [(0.0, bl.ad)] + [(f / hz, ad) for f, ad in ic_isaret if f / hz > 2.0]
            for j, (bas, ad) in enumerate(noktalar):
                son = noktalar[j + 1][0] if j + 1 < len(noktalar) else sn
                isaretler.append((ad, sure_toplam + bas, sure_toplam + son))
            wavlar.append((bl.ad, yol))
            sure_toplam += sn
        # tek M4B, bölüm işaretli
        liste = td / "liste.txt"
        liste.write_text("".join(f"file '{p}'\n" for _, p in wavlar), encoding="utf-8")
        meta = [";FFMETADATA1", f"title={_ff(k.meta['baslik'])}", f"artist={_ff(k.meta.get('yazar') or '')}",
                f"album={_ff(k.meta['baslik'])}", "genre=Audiobook",
                f"comment={_ff('Yapay sesle okunmuştur (Piper ' + SESLER.get(ses, SESLER['dfki'])[0] + ')' + ('; tilâvet: ' + kari_adi if tilavet else ''))}"]
        for ad, bas, son in isaretler:
            meta += ["[CHAPTER]", "TIMEBASE=1/1000", f"START={int(bas * 1000)}", f"END={int(son * 1000)}", f"title={_ff(ad)}"]
        mf = td / "meta.txt"
        mf.write_text("\n".join(meta) + "\n", encoding="utf-8")
        komut = ["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(liste), "-i", str(mf)]
        resim = _kapak_jpg(k, td)
        if resim:
            komut += ["-i", str(resim), "-map", "0:a", "-map", "2:v", "-c:v", "mjpeg", "-disposition:v", "attached_pic"]
        else:
            komut += ["-map", "0:a"]
        komut += ["-map_metadata", "1", "-map_chapters", "1", "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart",
                  "-f", "mp4", str(hedef)]
        r = subprocess.run(komut, capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError("ffmpeg M4B hatası: " + r.stderr[-400:])
        mp3ler = []
        if mp3:
            klasor = hedef.parent / (hedef.stem + "_mp3")
            if klasor.exists():
                shutil.rmtree(klasor)
            klasor.mkdir()
            for j, (ad, yol) in enumerate(wavlar, 1):
                dosya = klasor / f"{j:02d} - {_dosya(ad)}.mp3"
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(yol), "-c:a", "libmp3lame", "-q:a", "5",
                                "-metadata", f"title={ad}", "-metadata", f"album={k.meta['baslik']}",
                                "-metadata", f"artist={k.meta.get('yazar') or ''}", "-metadata", f"track={j}",
                                str(dosya)], capture_output=True)
                mp3ler.append(dosya)
    if eksik_tilavet:
        notlar.append(f"{eksik_tilavet} âyetin tilâveti indirilemedi (everyayah.com); o yerlerde yalnız meal okundu")
    return {"sure": sure_toplam, "bolum": len(isaretler), "dosya": len(wavlar), "mp3": mp3ler, "notlar": notlar,
            "ses": SESLER.get(ses, SESLER["dfki"])[0], "kari": kari_adi if tilavet else None}


def _ff(s):
    return re.sub(r"([=;#\\\n])", r"\\\1", str(s))


def _dosya(ad):
    s = re.sub(r"[^\w\s.-]", "", ad, flags=re.U).strip()
    return re.sub(r"\s+", " ", s)[:60] or "bolum"


def _kapak_jpg(k, td: Path):
    try:
        from .epub import _kapak_resmi
        from .yazitipi import YaziTipleri
        yt = YaziTipleri(str(k.meta.get("yazi_tipi") or "Gentium Book Plus"))
        return _kapak_resmi(k, yt, td / "kapak.jpg")
    except Exception:  # noqa: BLE001
        return None
