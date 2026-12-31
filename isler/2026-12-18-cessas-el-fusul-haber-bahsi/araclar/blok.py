"""arapca-metin.md'den iki ifade arasındaki paragrafları çıkarıp ::: paralel bloğu kurar.

Kullanım:
    python3 -I blok.py <arapca-metin.md> <türkçe.md> <başlık-satırı> > blok.md

<türkçe.md> ilk satırı: başlangıç ifadesi; ikinci satırı: bitiş ifadesi (o paragraf
dahil); isteğe bağlı "ayet: s:a@k1-k2" satırları (neşirdeki her "{…} [سورة: n]"
sırayla bunlarla değiştirilir) ve "ayir: <ifade>" satırları; boş satır; sonrası boş
satırla ayrılmış Türkçe paragraflar.
Sayfa geçişinde bölünen paragraf (sayfa sonu nokta/iki nokta ile bitmiyorsa)
birleştirilir. Şâmile sayfa sonundaki noktayı düşürmüş olabilir: birleştirilen her yer
ekrana (stderr) yazılır, baskıda yeni paragraf mı diye bakılır (girintiden anlaşılır).
Öyleyse arapca-metin.md'ye nokta konur ya da paragrafın ilk kelimeleri "ayir:" ile verilir.
Neşrin köşeli başlıkları (## [..]) atlanır. Paragraf sayıları tutmazsa hata verir.
Arapça metne dokunulmaz.
"""
import re
import sys


def paragraflar(yol, ayir=()):
    satirlar = open(yol, encoding="utf-8").read().split("\n")
    out, sayfa_kirildi, birlesen = [], False, []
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
        if (sayfa_kirildi and out and out[-1][0] == "P" and not re.search(r"[.:؟!]$", out[-1][1])
                and not any(s.startswith(a) for a in ayir)):
            birlesen.append((len(out) - 1, out[-1][1][-60:], s[:60]))
            out[-1] = ("P", out[-1][1] + " " + s)
        else:
            out.append(("P", s))
        sayfa_kirildi = False
    return out, birlesen


def main():
    ar_yol, tr_yol, baslik = sys.argv[1], sys.argv[2], sys.argv[3]
    tr = open(tr_yol, encoding="utf-8").read().strip("\n").split("\n")
    bas, son = tr[0].strip(), tr[1].strip()
    bos = tr.index("")
    ayetler = [x.split(":", 1)[1].strip() for x in tr[2:bos] if x.startswith("ayet:")]
    tr_par = [p.strip() for p in "\n".join(tr[bos + 1:]).split("\n\n") if p.strip()]
    ayir = [x.split(":", 1)[1].strip() for x in tr[2:bos] if x.startswith("ayir:")]
    ps, birlesen = paragraflar(ar_yol, ayir)
    for a in ayir:
        if not any(p.startswith(a) for _, p in ps):
            sys.exit("ayir ifadesiyle başlayan paragraf yok: " + a)
    i = next(k for k, (t, p) in enumerate(ps) if t == "P" and bas in p)
    j = next(k for k, (t, p) in enumerate(ps) if k >= i and t == "P" and son in p)
    ar_par = [p for t, p in ps[i:j + 1] if t == "P"]
    ayet_re = re.compile(r"\{[^{}]*\}\s*\[[^\]]*\]")
    bulunan = sum(len(ayet_re.findall(p)) for p in ar_par)
    if bulunan != len(ayetler):
        sys.exit(f"âyet sayısı tutmuyor: metinde {bulunan}, başlıkta {len(ayetler)}")
    kuyruk = list(ayetler)
    ar_par = [ayet_re.sub(lambda m: "{ayet:" + kuyruk.pop(0) + "}", p) for p in ar_par]
    for p in ar_par:
        if re.search(r"\{(?!ayet:)", p):
            sys.exit("çıplak süslü parantez kaldı: " + p[:80])
    if len(ar_par) != len(tr_par):
        for k, p in enumerate(ar_par):
            print(k + 1, p[:70], file=sys.stderr)
        sys.exit(f"paragraf sayısı tutmuyor: Arapça {len(ar_par)}, Türkçe {len(tr_par)}")
    for n, once, sonra in birlesen:
        if i <= n <= j:
            print(f"sayfa geçişinde birleştirildi, baskıya bakın: …{once} || {sonra}…", file=sys.stderr)
    print(f"::: paralel {baslik}")
    print("\n\n".join(ar_par))
    print("---")
    print("\n\n".join(tr_par))
    print(":::")


if __name__ == "__main__":
    main()
