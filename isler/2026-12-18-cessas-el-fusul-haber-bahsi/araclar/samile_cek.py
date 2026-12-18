"""Şâmile'den el-Fusûl fi'l-usûl (kitap 676) sayfalarını harfi harfine çeker.

Kullanım (depo kökünden):
    python3 -I isler/2026-12-18-cessas-el-fusul-haber-bahsi/araclar/samile_cek.py <ilk> <son> <çıktı.md> [önbellek-klasörü]

Metne dokunulmaz: yalnız HTML etiketleri atılır, HTML varlıkları çözülür,
boşluklar tekleştirilir. Neşrin köşeli başlıkları (c4) "## [..]" satırı olur,
konuşan işaretlerinin (c5) vurgusu atılır. Her sayfanın başına
cilt/sayfa ve Şâmile sayfa kimliğini veren bir yorum satırı konur.
"""
import html
import os
import re
import sys
import time
import urllib.request

KITAP = 676
UA = "Mozilla/5.0 (kitap-hazirlama betigi)"


def indir(sayfa, onbellek):
    yol = os.path.join(onbellek, f"{sayfa}.html") if onbellek else None
    if yol and os.path.exists(yol):
        with open(yol, encoding="utf-8") as f:
            return f.read()
    url = f"https://shamela.ws/book/{KITAP}/{sayfa}"
    for deneme in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                t = r.read().decode("utf-8")
            break
        except Exception as e:  # ağ hatası: artan bekleme
            if deneme == 3:
                raise
            time.sleep(2 ** (deneme + 1))
    if yol:
        with open(yol, "w", encoding="utf-8") as f:
            f.write(t)
    time.sleep(1.0)
    return t


def temizle(parca):
    parca = re.sub(r'<a href="#p\d+" class="btn_tag[^"]*".*?</a>', "", parca, flags=re.S)
    parca = re.sub(r'<span[^>]*class="anchor"[^>]*></span>', "", parca)
    parca = re.sub(r'<span class="c5">(.*?)</span>', lambda m: m.group(1), parca, flags=re.S)
    parca = re.sub(r"<[^>]+>", "", parca)
    parca = html.unescape(parca)
    parca = re.sub(r"[ \t\u00a0]+", " ", parca).strip()
    return parca


def sayfa_metni(t):
    m = re.search(r'<div class="nass" data-page-id="(\d+)" data-page-num="(\d+)">(.*?)</div>', t, re.S)
    if not m:
        raise SystemExit("metin bulunamadı")
    sid, snum, govde = m.groups()
    cilt = re.search(r"الجزء\s*:?\s*(\d+)", t)
    yol = []
    satirlar = []
    for p in re.findall(r"<p>(.*?)</p>", govde, re.S):
        c4 = re.findall(r'<span class="c4">(.*?)</span>', p, re.S)
        if c4 and not temizle(re.sub(r'<span class="c4">.*?</span>', "", p, flags=re.S)):
            for b in c4:
                satirlar.append("## " + temizle(b))
            continue
        p = re.sub(r'<span class="c4">(.*?)</span>', lambda m: m.group(1), p, flags=re.S)
        metin = temizle(p)
        if metin:
            satirlar.append(metin)
    hamis = re.search(r'<div class="hamesh">(.*?)</div>', t, re.S)
    dipnot = temizle(hamis.group(1)) if hamis else ""
    return sid, snum, (cilt.group(1) if cilt else "3"), yol, satirlar, dipnot


def main():
    ilk, son, cikti = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    onbellek = sys.argv[4] if len(sys.argv) > 4 else None
    if onbellek:
        os.makedirs(onbellek, exist_ok=True)
    out = [f"# Arapça metin: el-Fusûl fi'l-usûl (Şâmile {KITAP}), sayfa {ilk}–{son}", "",
           "Harfi harfine Şâmile'den çekildi (araclar/samile_cek.py). Düzeltme yok.", ""]
    for s in range(ilk, son + 1):
        sid, snum, cilt, _, satirlar, dipnot = sayfa_metni(indir(s, onbellek))
        out.append(f"<!-- s. {cilt}/{snum} · https://shamela.ws/book/{KITAP}/{sid} -->")
        out.extend(x + "\n" for x in satirlar)
        if dipnot:
            out.append(f"<!-- neşir dipnotu: {dipnot} -->\n")
        print(f"{sid} → {cilt}/{snum}: {len(satirlar)} paragraf", file=sys.stderr)
    with open(cikti, "w", encoding="utf-8") as f:
        f.write("\n".join(out).rstrip() + "\n")


if __name__ == "__main__":
    main()
