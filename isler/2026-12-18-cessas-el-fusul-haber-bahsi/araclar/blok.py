"""arapca-metin.md'den iki ifade arasındaki paragrafları çıkarıp ::: paralel bloğu kurar.

Kullanım:
    python3 -I blok.py <arapca-metin.md> <türkçe.md> <başlık-satırı> > blok.md

<türkçe.md> ilk satırı: başlangıç ifadesi; ikinci satırı: bitiş ifadesi (o paragraf
dahil); üçüncü satır boş; sonrası boş satırla ayrılmış Türkçe paragraflar.
Sayfa geçişinde bölünen paragraf (sayfa sonu nokta/iki nokta ile bitmiyorsa)
birleştirilir. Neşrin köşeli başlıkları (## [..]) atlanır. Paragraf sayıları
tutmazsa hata verir. Arapça metne dokunulmaz.
"""
import re
import sys


def paragraflar(yol):
    satirlar = open(yol, encoding="utf-8").read().split("\n")
    out, sayfa_kirildi = [], False
    for s in satirlar:
        s = s.strip()
        if not s or s.startswith("# ") or s.startswith("Harfi harfine"):
            continue
        if s.startswith("<!-- s."):
            sayfa_kirildi = True
            continue
        if s.startswith("<!--"):
            continue
        if s.startswith("## "):
            out.append(("BASLIK", s[3:]))
            sayfa_kirildi = False
            continue
        if sayfa_kirildi and out and out[-1][0] == "P" and not re.search(r"[.:؟!]$", out[-1][1]):
            out[-1] = ("P", out[-1][1] + " " + s)
        else:
            out.append(("P", s))
        sayfa_kirildi = False
    return out


def main():
    ar_yol, tr_yol, baslik = sys.argv[1], sys.argv[2], sys.argv[3]
    tr = open(tr_yol, encoding="utf-8").read().strip("\n").split("\n")
    bas, son = tr[0].strip(), tr[1].strip()
    tr_par = [p.strip() for p in "\n".join(tr[3:]).split("\n\n") if p.strip()]
    ps = paragraflar(ar_yol)
    i = next(k for k, (t, p) in enumerate(ps) if t == "P" and bas in p)
    j = next(k for k, (t, p) in enumerate(ps) if k >= i and t == "P" and son in p)
    ar_par = [p for t, p in ps[i:j + 1] if t == "P"]
    for p in ar_par:
        if "{" in p or "[" in p and "]" in p and re.search(r"\[[^\]]*:\s*[\d٠-٩]+\]", p):
            print("UYARI: âyet işareti var, {ayet:} ile değiştirilmeli:", p[:80], file=sys.stderr)
    if len(ar_par) != len(tr_par):
        for k, p in enumerate(ar_par):
            print(k + 1, p[:70], file=sys.stderr)
        sys.exit(f"paragraf sayısı tutmuyor: Arapça {len(ar_par)}, Türkçe {len(tr_par)}")
    print(f"::: paralel {baslik}")
    print("\n\n".join(ar_par))
    print("---")
    print("\n\n".join(tr_par))
    print(":::")


if __name__ == "__main__":
    main()
