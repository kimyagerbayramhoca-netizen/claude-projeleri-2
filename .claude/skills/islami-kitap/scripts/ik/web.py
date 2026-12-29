# -*- coding: utf-8 -*-
"""Etkileşimli web kitap: cikti/web/index.html (+ ses/ klasörü).

Tek HTML dosyası; yazı tipleri (kitapta geçen harflere küçültülmüş) ve resimler içine gömülüdür, internet
olmadan açılır. İçindekiler çekmecesi, kitap içi arama (Türkçe harf ve şapka duyarsız), açılır dipnotlar,
yazı boyu, açık/koyu tema (cihaza uyar). Âyet kutularında tilâvet düğmesi (ses/ klasöründeki MP3'ler);
`sesli` komutuyla üretilmiş M4B varsa her bölüm ve alt başlıkta "Dinle" düğmesi ve alt çalar.
"""
import base64
import html
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from . import kaynak as kaynakmod
from .epub import EpubYazar, _kapak_resmi, _kucult
from .pdf import Duzen
from .satir import duz, tipografi
from .yazitipi import FONTS, YaziTipleri

E = html.escape
SKILL = Path(__file__).resolve().parent.parent.parent


def anahtar(s):
    from .sesli import konusma
    return re.sub(r"\W+", "", konusma(s).replace("İ", "i").lower())


class WebYazar(EpubYazar):
    def __init__(self, k, yt, d, isaretler, tilavet):
        super().__init__(k, yt, d)
        self.isaretler = isaretler   # anahtar → saniye
        self.tilavet = tilavet       # (sure, ayet) → "ses/…mp3"
        self.on = 0                  # dipnot kimliği öneki (bölüm sırası)

    def dinle(self, metin):
        t = self.isaretler.get(anahtar(metin))
        if t is None:
            return ""
        return f'<button class="dinle" data-t="{t:.2f}" aria-label="Bu bölümü dinle">▶ Dinle</button>'

    def dipnot(self, fid):
        paralar = self.k.dipnotlar.get(fid)
        if not paralar or fid in self.kullanilan_dn:
            return ""
        self.kullanilan_dn.add(fid)
        self.dn_no += 1
        n, kid = self.dn_no, f"{self.on}-{self.dn_no}"
        ic = []
        for j, (tur, metin) in enumerate(paralar):
            no = f'<a class="dn-geri" href="#dnr{kid}">{n}.</a> ' if j == 0 else ""
            if tur == "ar":
                ic.append(f'<p class="dn-ar" lang="ar" dir="rtl">{no}{self.ic(metin)}</p>')
            else:
                ic.append(f"<p>{no}{self.ic(metin)}</p>")
        self.bekleyen.append(f'<aside id="dn{kid}" class="dipnot">{"".join(ic)}</aside>')
        return f'<a href="#dn{kid}" id="dnr{kid}" class="dnref">{n}</a>'

    def dosya_bitir(self, dosya):
        notlar = ""
        if self.bekleyen:
            notlar = '<section class="notlar"><hr>' + "".join(self.bekleyen) + "</section>"
        self.bekleyen = []
        if str(self.k.meta.get("dipnot_numara")) != "surekli":
            self.dn_no = 0
        return notlar

    def blok(self, b):
        t = b["tur"]
        if t == "resim":
            yol = Path(b["yol"])
            if not yol.exists():
                return ""
            tur = {".jpg": "jpeg", ".jpeg": "jpeg", ".png": "png", ".gif": "gif", ".webp": "webp", ".svg": "svg+xml"}.get(
                yol.suffix.lower(), "png")
            veri = base64.b64encode(yol.read_bytes()).decode()
            ac = f'<figcaption>{self.ic(b["aciklama"])}</figcaption>' if b["aciklama"] else ""
            return (f'<figure class="resim"><img src="data:image/{tur};base64,{veri}" style="width:{b["genislik"]}%" '
                    f'alt="{E(b["aciklama"])}">{ac}</figure>')
        if t == "baslik":
            h = f"h{b['seviye']}"
            return f'<{h} id="{b["id"]}">{self.ic(b["metin"])}{self.dinle(duz(b["metin"], self.k))}</{h}>'
        if t == "paralel":
            from . import paralel as p
            dn = self.dinle(duz(b["tr_baslik"], self.k)) if b.get("tr_baslik") else ""
            return f'<div class="paralel-tek">{dn}{p.yuz_tr(self, b)}{p.yuz_ar(self, b)}</div>'
        if t == "kutu" and b["kutu"] == "ayet":
            h = super().blok(b)
            atif = b.get("atif")
            if atif and not atif.k_bas and self.tilavet:
                sesler = [self.tilavet.get((atif.sure, a)) for a in range(atif.bas, atif.son + 1)]
                if all(sesler):
                    return (h + f'<p class="tilavet"><button class="tl" data-ses="{" ".join(sesler)}" '
                            f'aria-label="Tilâveti dinle">▶ Tilâvet</button></p>')
            return h
        return super().blok(b)


def _bolumler_m4b(m4b: Path):
    """M4B'deki bölüm işaretleri: [(ad, başlangıç sn)]."""
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_chapters", "-of", "json", str(m4b)],
                           capture_output=True, text=True, check=True)
        return [(c.get("tags", {}).get("title", ""), float(c["start_time"])) for c in json.loads(r.stdout)["chapters"]]
    except Exception:  # noqa: BLE001
        return []


def _font_uri(yol: Path, metin: str, td: Path):
    hedef = td / ("k-" + yol.name)
    _kucult(yol, hedef, metin)
    tur = "otf" if yol.suffix.lower() == ".otf" else "ttf"
    return f"data:font/{tur};base64," + base64.b64encode(hedef.read_bytes()).decode(), tur


def uret(k, klasor: Path, tilavet=True, kari="alafasy", sesli_dosya: Path = None):
    yt = YaziTipleri(str(k.meta.get("yazi_tipi") or "Gentium Book Plus"), k.meta.get("arapca_yazi_tipi"))
    d = Duzen(k.meta)
    m = k.meta
    notlar = []
    if klasor.exists():
        shutil.rmtree(klasor)
    (klasor / "ses").mkdir(parents=True)

    # âyet tilâvetleri (sesli.py ile aynı önbellek)
    tl = {}
    if tilavet:
        from .sesli import KARILER, TILAVET, _indir
        kari_kod = KARILER.get(kari, KARILER["alafasy"])[0]
        onbellek = k.klasor / ".onbellek" / "tilavet" / kari_kod
        eksik = 0
        for b in k.bloklar:
            if b["tur"] == "kutu" and b["kutu"] == "ayet" and b.get("atif") and not b["atif"].k_bas:
                a = b["atif"]
                for n in range(a.bas, a.son + 1):
                    ad = f"{a.sure:03d}{n:03d}.mp3"
                    kay = onbellek / ad
                    if not kay.exists():
                        try:
                            _indir(TILAVET.format(kari=kari_kod, sure=a.sure, ayet=n), kay)
                        except Exception:  # noqa: BLE001
                            eksik += 1
                            continue
                    shutil.copy(kay, klasor / "ses" / ad)
                    tl[(a.sure, n)] = f"ses/{ad}"
        if eksik:
            notlar.append(f"{eksik} âyetin tilâveti indirilemedi; o kutularda düğme yok")

    # sesli anlatım (varsa)
    isaretler, sesli_var = {}, False
    if sesli_dosya and sesli_dosya.exists() and shutil.which("ffmpeg"):
        bol = _bolumler_m4b(sesli_dosya)
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(sesli_dosya), "-vn", "-c:a", "libmp3lame", "-q:a", "6",
                            str(klasor / "ses" / "anlatim.mp3")], capture_output=True)
        if r.returncode == 0 and bol:
            sesli_var = True
            for ad, t in bol:
                isaretler.setdefault(anahtar(ad), t)

    y = WebYazar(k, yt, d, isaretler, tl)
    bolumler, toc = [], []

    def ekle(sid, baslik, govde, sinif=""):
        notlar_html = y.dosya_bitir(sid)
        bolumler.append(f'<section id="{sid}" class="bl {sinif}">{govde}{notlar_html}</section>')

    baslik = tipografi(m["baslik"])
    y.on = 0
    ekle("ic-kapak", baslik, y.ickapak(), "ozel")
    ekle("kunye", "Künye", y.kunye(), "ozel kunye-bl")
    if m["ithaf"]:
        ekle("ithaf", "İthaf", y.ithaf(), "ozel")
    for i, bol in enumerate(kaynakmod.bolumler(k), 1):
        bb = bol["baslik"]
        if bb is None and not bol["bloklar"]:
            continue
        y.on = i
        ic = []
        if bb:
            et = f'<p class="b-etiket">{E(tipografi(bb["etiket"]))}</p>' if bb["etiket"] else ""
            tam = (tipografi(bb["etiket"]) + ": " if bb["etiket"] else "") + duz(bb["metin"], k)
            ic.append(f'<header class="bolum-bas">{et}<h1 id="{bb["id"]}">{y.ic(bb["metin"])}</h1>{y.dinle(tam)}</header>')
            toc.append((1, tam, bb["id"]))
        for b in bol["bloklar"]:
            ic.append(y.blok(b))
            if b["tur"] == "baslik" and b["seviye"] == 2 and b["toc"]:
                toc.append((2, duz(b["metin"], k), b["id"]))
            if b["tur"] == "paralel" and b.get("tr_baslik"):
                pid = f"pr{b['satir']}"
                ic[-1] = ic[-1].replace('<div class="paralel-tek">', f'<div class="paralel-tek" id="{pid}">', 1)
                toc.append((2, duz(b["tr_baslik"], k), pid))
        ekle(f"b{i}", duz(bb["metin"], k) if bb else baslik, "".join(ic), bol["kisim"])
    if k.lugat:
        y.on = 999
        lb = tipografi(m["lugatce_baslik"])
        ekle("lugatce-bl", lb, y.lugatce_html())
        toc.append((1, lb, "lugatce"))

    govde = "".join(bolumler)
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        duz_metin = html.unescape(re.sub(r"<[^>]+>", " ", govde)) + baslik + "▶ Dinle Tilâvet İçindekiler Ara"
        yuzler = []
        mf = yt.metin_dosyalari or {}
        for stil, kalin, italik in (("Regular", 0, 0), ("Italic", 0, 1), ("Bold", 1, 0), ("Bold Italic", 1, 1)):
            kay = mf.get(stil)
            if kay and Path(kay).exists():
                uri, tur = _font_uri(Path(kay), duz_metin, td)
                yuzler.append(f'@font-face{{font-family:"Metin";font-weight:{700 if kalin else 400};'
                              f'font-style:{"italic" if italik else "normal"};src:url({uri}) format("{"opentype" if tur == "otf" else "truetype"}")}}')
        secilen = [(Path(yt.arapca_dosyalari[s]), yt.arapca, i) for i, s in enumerate(("Regular", "Bold"))] if yt.arapca != "Amiri" else []
        for yol, aile, kalin in [(FONTS / "Amiri-Regular.ttf", "Amiri", 0), (FONTS / "Amiri-Bold.ttf", "Amiri", 1),
                                 (FONTS / "AmiriQuran.ttf", "Amiri Quran", 0)] + secilen:
            if yol.exists():
                uri, _ = _font_uri(yol, duz_metin, td)
                yuzler.append(f'@font-face{{font-family:"{aile}";font-weight:{700 if kalin else 400};src:url({uri}) format("truetype")}}')
        if yt.qpc and Path(yt.qpc).exists():
            uri, _ = _font_uri(Path(yt.qpc), duz_metin, td)
            yuzler.append(f'@font-face{{font-family:"QPC Hafs";src:url({uri}) format("truetype")}}')
        kapak_uri = ""
        kp = _kapak_resmi(k, yt, td / "kapak.jpg")
        if kp:
            kucuk = td / "kapak-k.jpg"
            r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(kp), "-vf", "scale=640:-1", "-q:v", "4", str(kucuk)],
                               capture_output=True)
            kaynak_resim = kucuk if r.returncode == 0 and kucuk.exists() else kp
            kapak_uri = "data:image/jpeg;base64," + base64.b64encode(kaynak_resim.read_bytes()).decode()

    renkli = str(m.get("renk", "siyah")).lower() == "renkli"
    vurgu = m.get("vurgu_rengi") or "#1F4E5F"
    kapak_rengi = m.get("kapak_rengi") or "#1F3A33"
    kapak_yazi = m.get("kapak_yazi_rengi") or "#F3E9D2"
    css = (SKILL / "assets" / "epub.css").read_text(encoding="utf-8")
    kuran = '"QPC Hafs", "Amiri Quran"' if yt.qpc else '"Amiri Quran"'
    for a, v in {"FONTLAR": "", "KURAN_AILE": kuran, "VURGU": "var(--vurgu)", "ZEMIN": "var(--zemin)"}.items():
        css = css.replace("{{" + a + "}}", v)
    web_css = (SKILL / "assets" / "web.css").read_text(encoding="utf-8")
    web_css = (web_css.replace("{{VURGU}}", vurgu if renkli else kapak_rengi).replace("{{KAPAK}}", kapak_rengi)
               .replace("{{KAPAK_YAZI}}", kapak_yazi)) + yt.arapca_css()
    js = (SKILL / "assets" / "web.js").read_text(encoding="utf-8")

    def toc_html():
        out = []
        for sev, ad, hid in toc:
            out.append(f'<li class="s{sev}"><a href="#{E(hid)}">{E(ad)}</a></li>')
        return "".join(out)

    aciklama = (f"{baslik}: dinî bir kitabın tarayıcıda okunan etkileşimli baskısı. Bölümler arasında içindekilerle gezilir, "
                "kitap içinde arama yapılır, dipnotlar dokununca açılır" + (", âyetlerin tilâveti dinlenir" if tl else "")
                + (", bölümler sesli dinlenir" if sesli_var else "") + ". Kitap sayfası görünümünde, açık ve koyu temalı.")
    alt = f'<p class="alt">{E(tipografi(m["alt_baslik"]))}</p>' if m["alt_baslik"] else ""
    yazar = f'<p class="yazar">{E(tipografi(m["yazar"]))}</p>' if m["yazar"] else ""
    kapak_img = f'<img class="kapak-resmi" src="{kapak_uri}" alt="{E(baslik)} kapağı">' if kapak_uri else ""
    dinle_btn = ('<button id="hepsini-dinle" class="birincil">▶ Baştan dinle</button>' if sesli_var else "")
    ilk = next((hid for sev, _, hid in toc if sev == 1), "b1")
    cal = ('<div id="calar" hidden><button id="cal-dur" aria-label="Duraklat">❚❚</button><span id="cal-ad"></span>'
           '<input id="cal-konum" type="range" min="0" max="1000" value="0" aria-label="Konum"><span id="cal-sure"></span>'
           '<button id="cal-kapat" aria-label="Kapat">✕</button></div>')
    sayfa = f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(baslik)}</title>
<meta name="claude:search" content="{E(aciklama)}">
<style>
{chr(10).join(yuzler)}
{css}
{web_css}
</style>
</head>
<body>
<header id="ust">
  <button id="menu" aria-label="İçindekiler" aria-expanded="false">☰</button>
  <a id="ust-ad" href="#kapak">{E(baslik)}</a>
  <label class="ara-k"><span class="gizli">Kitapta ara</span><input id="ara" type="search" placeholder="Kitapta ara…" autocomplete="off"></label>
  <button id="kucult" aria-label="Yazıyı küçült">A−</button><button id="buyut" aria-label="Yazıyı büyüt">A+</button>
</header>
<div id="sonuclar" hidden></div>
<nav id="icindekiler" aria-label="İçindekiler"><p class="ic-bas">İçindekiler</p><ol>{toc_html()}</ol></nav>
<main>
<section id="kapak" class="kapak-bant">
  <div class="kapak-ic">
    {kapak_img}
    <div class="kapak-yazi">
      <h1 class="k-ad">{E(baslik)}</h1>{alt}{yazar}
      <p class="eylem"><a class="birincil" href="#{E(ilk)}">Okumaya başla</a>{dinle_btn}</p>
    </div>
  </div>
</section>
<article id="metin">{govde}</article>
</main>
<div id="dn-kutu" role="dialog" hidden></div>
{cal}
<script>
{js}
</script>
</body>
</html>
"""
    (klasor / "index.html").write_text(sayfa, encoding="utf-8")
    ses = sorted((klasor / "ses").glob("*.mp3"))
    if not ses:
        (klasor / "ses").rmdir()
    boyut = sum(p.stat().st_size for p in klasor.rglob("*") if p.is_file())
    return {"dosya": klasor / "index.html", "boyut": boyut, "tilavet": len(tl), "sesli": sesli_var,
            "bolum": len(bolumler), "notlar": notlar}
