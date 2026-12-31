#!/usr/bin/env python3
"""sb_kur.py: soru bankasının klasörünü açar. Sayfa numaraları, süreler ve test sayıları plandan gelir; sorular ÖRNEK metindir.

  python3 sb_kur.py <kitap klasörü> TYT 9         ünite: açılış, durak testleri, bağlam testi, sarmal test
  python3 sb_kur.py <kitap klasörü> TYT deneme    denemeler
  python3 sb_kur.py <kitap klasörü> TYT son       kitabın sonu: cevap anahtarı ve çözümler (yazılmış testlerden toplanır)

Kitap klasörü: içinde yerel-ortak/ olan klasör (kitap_dali.sh açar). Klasörler: tyt-soru/09-mol-kavrami, 90-denemeler, 99-cozumler.
Yeniden çalıştırmak zararsızdır: plan değiştiyse unite.json tazelenir, eksik dosya eklenir, var olan soru dosyasına dokunulmaz.
ÖRNEK sorular "taslak": true ile yazılır ve basılmaz sayılır; yapıları gerçektir (hesap, neden, yargı), kopyalayıp doldurabilirsin.
"""
import json
import shutil
import sys
from pathlib import Path

sys.dont_write_bytecode = True
SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL / "scripts"))
import plan as P  # noqa: E402

HARF = "ABCDE"
TR = str.maketrans("çğıöşüâîûÇĞİÖŞÜ", "cgiosuaiuCGIOSU")

KUR = '''#!/usr/bin/env python3
"""{baslik}: kurucu (ince). Sayfaları yerel-ortak/soru_bankasi.py kurar; içerik bu klasördeki json dosyalarındadır."""
import os
import sys


def _ortak():
    d = os.path.dirname(os.path.abspath(__file__))
    while d != os.path.dirname(d):
        if os.path.exists(os.path.join(d, "yerel-ortak", "kur_ortak.py")):
            return os.path.join(d, "yerel-ortak")
        d = os.path.dirname(d)
    raise SystemExit("yerel-ortak/kur_ortak.py bulunamadı")


sys.path.insert(0, _ortak())
import kur_ortak as KO  # noqa: E402
import soru_bankasi as SB  # noqa: E402

u = KO.Unite(__file__, {{}})
SB.bagla(u)

if __name__ == "__main__":
    u.calistir()
'''
DOGRULA = '''#!/usr/bin/env python3
"""{baslik}: hesapların, cevapların ve planın denetimi."""
import os
import sys

d = os.path.dirname(os.path.abspath(__file__))
while not os.path.exists(os.path.join(d, "yerel-ortak", "kur_ortak.py")):
    if d == os.path.dirname(d):
        raise SystemExit("yerel-ortak/ bulunamadı")
    d = os.path.dirname(d)
sys.path.insert(0, os.path.join(d, "yerel-ortak"))
from dogrula_ortak import D, sayfa_oku  # noqa: E402
import soru_bankasi as SB  # noqa: E402

SB.denetle(__file__, sayfa_oku(__file__))
D.sonuc()
'''
SABLON = '''<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<title>{baslik}</title>
<link rel="stylesheet" href="../../yerel-ortak/stil.css">
{{{{sb-stil}}}}
</head>
<body>
{{{{defs}}}}
{{{{sb-sayfalar}}}}
</body>
</html>
'''


# ================================================================== örnek sorular
def _sayisal(i, harf, soz=""):
    """Şıkları sayı olan işlemli soru: her yanlış şık gerçek bir hatadan çıkar, hesabı yazılıdır."""
    a, b, k = i + 2, 20, HARF.index(harf)
    carp = [(1, 2, 3, 4, 5), (.5, 1, 2, 3, 4), (.25, .5, 1, 2, 4), (.1, .25, .5, 1, 2), (.1, .2, .25, .5, 1)][k]
    sik = {}
    for h, c in zip(HARF, carp):
        sik[h] = {"metin": f"{a * b * c:g}", "hesap": f"{a} * {b}" + ("" if c == 1 else f" * {c:g}")}
        sik[h].update({"dogru": True} if c == 1 else {"neden": f"ÖRNEK neden: sonucu {c:g}".replace(".", ",") + " ile çarpar."})
    cel = next(h for h, c in zip(HARF, carp) if c in (2, .5))
    return {"sablon": 13, "islem": True, "soru": f"{soz}ÖRNEK soru: Bir kutuda {a} poşet, her poşette {b} misket vardır. Buna göre kutudaki misket sayısı kaçtır?",
            "siklar": sik, "celdirici": cel, "cozum": f"ÖRNEK çözüm: {a} · {b} = {a * b}"}


KUME = {"A": (["I"], [["I"], ["II"], ["I", "II"], ["I", "III"], ["II", "III"]]),
        "B": (["II"], [["I"], ["II"], ["I", "II"], ["II", "III"], ["I", "II", "III"]]),
        "C": (["I", "II"], [["I"], ["III"], ["I", "II"], ["II", "III"], ["I", "II", "III"]]),
        "D": (["II", "III"], [["I"], ["II"], ["I", "II"], ["II", "III"], ["I", "II", "III"]]),
        "E": (["I", "II", "III"], [["I"], ["II"], ["I", "III"], ["II", "III"], ["I", "II", "III"]])}


def _oncullu(i, harf, islem=False):
    """Yargılı (öncüllü) soru: şıklar önce tekler, sonra ikililer; neden, yanlış değerlendirilen yargıların hepsini anar."""
    dogru, kumeler = KUME[harf]
    a = i + 2
    yargi = []
    for n, r in enumerate(("I", "II", "III"), 1):
        d = r in dogru
        yargi.append({"metin": f"ÖRNEK yargı: {n * a} poşette {n * a * 20 if d else n * a * 25} misket vardır.", "dogru": d, "hesap": f"{n * a} * 20 == {n * a * 20 if d else n * a * 25}"})
    sik = {}
    for h, k in zip(HARF, kumeler):
        sik[h] = {"kume": k}
        fark = [r for r in ("I", "II", "III") if (r in k) != (r in dogru)]
        if fark:
            sik[h]["neden"] = "ÖRNEK neden: " + ", ".join(f"{r} {'doğru' if r in dogru else 'yanlış'}" for r in fark) + "."
    cel = next(h for h in HARF if h != harf and len(set(sik[h]["kume"]) ^ set(dogru)) == 1)
    o = {"sablon": 3, "soru": "ÖRNEK bilgi: Her poşette 20 misket vardır. Buna göre", "yargilar": yargi, "son": "yargılarından hangileri doğrudur?", "siklar": sik, "celdirici": cel,
         "cozum": "ÖRNEK çözüm: poşet sayısı 20 ile çarpılır, yargılar tek tek denetlenir."}
    return dict(o, islem=True) if islem else o


def _sozel(i, harf):
    """Şıkları söz olan soru: doğru şık, konu anlatımında aynen geçen bir söze dayanır."""
    k = HARF.index(harf)
    soz = ["ÖRNEK ifade: kısa ve açık bir cümle", "ÖRNEK ifade: öteki şıklarla aynı uzunlukta", "ÖRNEK ifade: tek bir düşünce anlatan cümle",
           "ÖRNEK ifade: gerçek bir yanılgıdan doğan şık", "ÖRNEK ifade: ders kitabı diliyle yazılmış"]
    soz = soz[i % 5:] + soz[:i % 5]
    sik = {h: {"metin": s, "neden": "ÖRNEK neden: öğrenci bu iki kavramı karıştırır."} for h, s in zip(HARF, soz)}
    sik[harf] = {"metin": soz[k], "dogru": True, "dayanak": "konu anlatımında aynen geçen söz"}
    return {"sablon": 7, "soru": f"ÖRNEK soru {i + 1}: Bir öğrenci gözlemini defterine yazıyor. Buna göre öğrencinin aşağıdaki sonuçlardan hangisine ulaşması beklenir?", "siklar": sik,
            "celdirici": HARF[(k + 1) % 5], "cozum": "ÖRNEK çözüm: gözlem ile sonuç arasındaki bağ tek cümleyle yazılır."}


def _baglamli(s, i):
    """Usta sorusu: kısa metin, tablo ya da grafik (üçü de örnekte bir kez görünsün)."""
    s["metin"] = "ÖRNEK kısa bağlam: Elif kilim için aldığı ipleri tartıyor, sonuçları defterine yazıyor. Metin iki üç cümleyi geçmez."
    if i % 3 == 0:
        s["tablo"] = {"bas": ["İp", "Kütle (g)"], "satir": [["Kırmızı", "120"], ["Mavi", "80"]]}
    elif i % 3 == 1:
        s["grafik"] = {"tur": "egri", "en": 62, "boy": 36, "x_ad": "Zaman (min)", "y_ad": "Kütle (g)", "x_ek": [10, 20], "y_ek": [40, 80], "egriler": [{"nokta": [[0, 0], [20, 80]], "bicim": "kirik"}],
                       "kilavuz": [[10, 40]], "aciklama": "ÖRNEK grafik: kütle zamanla düzgün artıyor"}
    return s


def _yer(n, k):
    """n soru içinde k tanesinin eşit aralıklı yerleri."""
    return {int((j + .5) * n / k) for j in range(k)} if k else set()


def sorular(n, oncullu, islemli, kayma=0, konular=(), seviye=None, kaynaklar=()):
    """n örnek soru: cevap harfleri dengeli, öncüllü ve işlemli sayısı plandaki hedefte."""
    onc, o = _yer(n, oncullu), []
    kalan = islemli
    for i in range(n):
        harf = HARF[(2 * i + kayma) % 5]
        duz_kalan = sum(j not in onc for j in range(i, n))
        if i in onc:
            s = _oncullu(i + kayma, harf, islem=kalan > duz_kalan)
        elif kalan > 0:
            s = _sayisal(i + kayma, harf)
        else:
            s = _sozel(i, harf)
        kalan -= bool(s.get("islem"))
        bas = {}
        if seviye:
            a, b, _ = seviye
            bas["basamak"] = "cirak" if i < a else "kalfa" if i < a + b else "usta"
            if bas["basamak"] == "usta":
                s = _baglamli(s, i)
        if konular:
            bas["konu"] = konular[i % len(konular)]
        if kaynaklar:
            bas["kaynak"] = kaynaklar[i]
        o.append({**bas, **s})
    return o


def baglam_dosyasi(konular):
    o = []
    for j, (baslik, gorsel) in enumerate((
            ("ÖRNEK başlık: İp boyahanesi", {"tablo": {"bas": ["Poşet", "Misket", "Kütle (g)"], "satir": [["1", "20", "100"], ["2", "40", "200"], ["3", "60", "300"]]}}),
            ("ÖRNEK başlık: Göl kıyısı", {"grafik": {"tur": "sutun", "en": 74, "boy": 44, "y_ad": "Sayı", "sutunlar": [["Kefal", 40], ["Martı", 20], ["Tekne", 10]], "deger_yaz": True, "aciklama": "ÖRNEK sütun grafiği"}}))):
        s = sorular(4, 1, 2, kayma=2 * j + 1)
        for i, x in enumerate(s):
            x.update(basamak="kalfa" if i < 2 else "usta", dayanir="ÖRNEK bağlam sözü")
            if konular:
                x["konu"] = konular[(4 * j + i) % len(konular)]
        o.append({"baslik": baslik, "metin": "ÖRNEK metin: Bağlam üç beş cümledir ve sorular yalnız bu metinle çözülür. ÖRNEK bağlam sözü, sorunun dayandığı sözdür ve metinde aynen geçer. "
                  "Metni okumadan çözülen soru yeniden kurulur. Sayılar gerçekçi seçilir, yer ve tarih bilgisi doğrulanır.", **gorsel, "sorular": s})
    return {"taslak": True, "baglamlar": o}


# ================================================================== plandan unite.json
def _duraklar(sinav):
    return [d for u in P.kitap(sinav)["uniteler"] for d in u["duraklar"]]


def _ortak_alan(sinav):
    return {"sinav": sinav, "kitap": f"Kimya Rotası · {sinav} soru bankası", "kaynak": {d["kod"]: [d["ad"], d["ka_bas"]] for d in _duraklar(sinav)}}


def dosya_adi(kod):
    return kod.replace(".", "-").lower() + ".json"


def unite_verisi(sinav, no):
    u, sk = P.unite(sinav, no), P.KURAL["soru"]
    testler, n = [], sk["durak_testi"][sinav]
    for d in u["duraklar"]:
        p = P.test_plani(sinav, d["hesap"])
        testler += [dict(kod=t["kod"], tur="durak", etiket=f"Test {t['kod']}", ad=d["ad"], durak=d["kod"], dosya="testler/" + dosya_adi(t["kod"]), soru=n, sure=P.sure(sinav, n),
                         sayfa=t["sayfa"], sayfalik=2, plan={"seviye": list(p["seviye"]), "oncullu": p["oncullu"], "islemli": p["islemli"], "sapma": p["sapma"]}) for t in d["testler"]]
    if u["no"]:
        testler.append(dict(kod=f"B{no}", tur="baglam", etiket=f"Bağlam {no}", ad="Bağlam soruları", dosya="baglam.json", soru=sk["baglam"], sure=P.sure(sinav, sk["baglam"]),
                            sayfa=u["baglam_sayfa"], sayfalik=2))
        dagilim = P.sarmal_dagilimi(sinav, u["no"])
        karisim = "Önceki ünitelerle karışık" if {x for us, _ in dagilim for x in us} - {u["no"]} else "Ünitenin tamamından karışık"     # ilk ünitenin öncesi yok
        testler.append(dict(kod=f"S{no}", tur="sarmal", etiket=f"Sarmal {no}", ad=karisim, dosya="sarmal.json", soru=sk["sarmal"][sinav], sure=P.sure(sinav, sk["sarmal"][sinav]),
                            sayfa=u["sarmal_sayfa"], sayfalik=2, dagilim=[[list(us), q] for us, q in dagilim]))
    return dict(tur="unite", no=u["no"], ad=u["ad"], **_ortak_alan(sinav), bas=u["sb_bas"], sayfa=u["sb"],
                duraklar=[dict(kod=d["kod"], ad=d["ad"], ka=d["ka_bas"], **({"ka_son": d["ka_bas"] + d["sayfa"] - 2} if d["sayfa"] > 2 else {}), hesap=d["hesap"], cikti=d["cikti"]) for d in u["duraklar"]], testler=testler,
                yillar={str(y): v for y, v in P.yillar(sinav, [d["kod"] for d in u["duraklar"]]).items()}, sinavlar=P.sinavlar(sinav, [d["kod"] for d in u["duraklar"]]))


def deneme_verisi(sinav):
    k = P.kitap(sinav)["sb"]
    t = [dict(kod=f"D{i}", tur="deneme", etiket=f"Deneme {i}", ad=f"{sinav} kimya denemesi", dosya=f"denemeler/{i}.json", soru=k["deneme_soru"], sure=P.sure(sinav, k["deneme_soru"]),
              sayfa=k["deneme_bas"] + (i - 1) * k["deneme_sayfa"], sayfalik=k["deneme_sayfa"], dagilim=d) for i, d in enumerate(P.deneme_dagilimi(sinav), 1)]
    return dict(tur="deneme", no=90, ad="Denemeler", **_ortak_alan(sinav), bas=k["deneme_bas"], sayfa=k["deneme"] * k["deneme_sayfa"], duraklar=[], testler=t)


def son_verisi(sinav):
    k = P.kitap(sinav)["sb"]
    return dict(tur="son", no=99, ad="Cevaplar ve çözümler", **_ortak_alan(sinav), bas=k["anahtar_bas"], sayfa=P.KURAL["soru"]["anahtar"] + k["cozum"], anahtar=P.KURAL["soru"]["anahtar"],
                cozum=k["cozum"], duraklar=[], testler=[])


def harita(v):
    """Başlangıç haritası: her durak bir dal, en az beş dal (iyi haritada 5–7 dal bulunur; betik 4–8 dalı çizer)."""
    dal = [{"ad": d["ad"], "dugumler": [{"ad": "ÖRNEK anahtar söz", "not": "tek düşünce, [[boşluk]]"}, {"ad": "ÖRNEK bağıntı", "not": "formül ya da kısa kural"}]} for d in v["duraklar"]][:8]
    for ek in ("Formüller", "Birimler", "Sık yapılan yanlış"):
        if len(dal) < 5:
            dal.append({"ad": ek, "dugumler": [{"ad": "ÖRNEK anahtar söz", "not": "tek düşünce"}]})
    return {"ust": f"{v['sinav']} Kimya · Konu özeti", "baslik": v["ad"], "merkez": {"ad": v["ad"].split(":")[0].replace("i", "İ").upper(), "alt": "ÖRNEK kısa tanım"}, "dallar": dal}


# ================================================================== klasör
def kitap_bul(yol):
    y = Path(yol).resolve()
    for k in (y, y / "kitap"):
        if (k / "yerel-ortak" / "kur_ortak.py").exists():
            if not (k / "yerel-ortak" / "soru_bankasi.py").exists():
                sys.exit(f"HATA: {k}/yerel-ortak/ içinde soru_bankasi.py yok; ekleri tazele: bash {SKILL}/scripts/kitap_dali.sh {k.parent}")
            return k
    sys.exit(f"HATA: {y} içinde yerel-ortak/ yok; önce kitap dalını aç: bash {SKILL}/scripts/kitap_dali.sh <klasör>")


def slug(ad):
    ad = ad.split(":")[0].translate(TR).lower()
    return "-".join("".join(c if c.isalnum() else " " for c in ad).split())


def yaz(yol, veri, yeni, zorla=False):
    if yol.exists() and not zorla:
        return
    if not yol.exists():
        yeni.append(yol)
    yol.parent.mkdir(parents=True, exist_ok=True)
    yol.write_text(veri if isinstance(veri, str) else json.dumps(veri, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def ornek_dosyasi(sinav, v, t, sira):
    """Testin ÖRNEK soru dosyası."""
    n, konu = t["soru"], next((d["cikti"] for d in v["duraklar"] if d["kod"] == t.get("durak")), [])
    if t["tur"] == "durak":
        return {"taslak": True, "sorular": sorular(n, t["plan"]["oncullu"], t["plan"]["islemli"], sira, konu, t["plan"]["seviye"])}
    hepsi = [c for d in v["duraklar"] for c in d["cikti"]]
    if t["tur"] == "baglam":
        return baglam_dosyasi(hepsi)
    if t["tur"] == "sarmal":
        kaynak = []
        for us, q in t["dagilim"]:
            ds = [k for k in v["kaynak"] if int(k.split(".")[0]) in us]
            kaynak += [ds[int((j + .5) * len(ds) / q)] for j in range(q)]
        return {"taslak": True, "sorular": sorular(n, 3, n // 3, sira, (), P.KURAL["seviye"][sinav], kaynak)}
    s = sorular(n, max(2, n // 4), n // 3, sira, (), None, t["dagilim"])
    if n > 8 and sira % 2 == 0:                      # denemede bağlam: iki soru, metin ilk sorunun üstünde
        ikili = s[4:6]
        for x in ikili:
            x["dayanir"] = "ÖRNEK bağlam sözü"
        s[4:6] = [{"metin": "ÖRNEK metin: Denemede bağlam iki üç soruluktur. ÖRNEK bağlam sözü metinde aynen geçer.", "sorular": ikili}]
    return {"taslak": True, "sorular": s}


def ac(kitap, sinav, ne):
    v = {"deneme": deneme_verisi, "son": son_verisi}[ne](sinav) if ne in ("deneme", "son") else unite_verisi(sinav, int(ne))
    klasor = kitap / f"{sinav.lower()}-soru" / {"deneme": "90-denemeler", "son": "99-cozumler"}.get(ne, f"{v['no']:02d}-{slug(v['ad'])}")
    ur, yeni = klasor / "uretec", []
    baslik = f"{sinav} Kimya Soru Bankası · " + (f"{v['no']}. " if v["tur"] == "unite" and v["no"] else "") + v["ad"]
    eski = json.loads((ur / "unite.json").read_text(encoding="utf-8")) if (ur / "unite.json").exists() else None
    yaz(ur / "unite.json", v, yeni, zorla=True)
    yaz(ur / "meta.json", {"sinif": sinav, "yol": v["no"], "rota": "Soru bankası", "unite": v["ad"], "klasor": klasor.name, "duraklar": [], "hazine": [], "nisanlar": []}, yeni)
    for ad, s in (("kur.py", KUR), ("dogrula.py", DOGRULA), ("sablon.html", SABLON)):
        yaz(ur / ad, s.format(baslik=baslik), yeni)
    for i, t in enumerate(v["testler"]):
        yaz(ur / t["dosya"], ornek_dosyasi(sinav, v, t, i), yeni)
    if v["tur"] == "unite" and not (ur / "harita.json").exists():
        hazir = sorted(kitap.glob(f"{sinav.lower()}-[!s]*/*{slug(v['ad'])}/uretec/harita.json"))       # konu anlatımının haritası varsa aynısı
        if hazir:
            shutil.copy(hazir[0], ur / "harita.json")
            yeni.append(ur / "harita.json")
        else:
            yaz(ur / "harita.json", harita(v), yeni)
    print(f"{'açıldı' if eski is None else 'tazelendi'}: {klasor} · s. {v['bas']}–{v['bas'] + v['sayfa'] - 1} ({v['sayfa']} sayfa)" + (f", {len(v['testler'])} test, {sum(t['soru'] for t in v['testler'])} soru" if v["testler"] else ""))
    if eski is not None:
        print("  plan değişmiş, unite.json yenilendi" if eski != json.loads(json.dumps(v)) else "  plan aynı", f"· {len(yeni)} eksik dosya eklendi, yazılmış sorulara dokunulmadı")
    if v["tur"] == "unite":
        k = v["duraklar"][0]["kod"]
        print(f"  sıra: python3 $S/scripts/plan.py {sinav} {k} → soruları uretec/testler/ içindeki dosyaya yaz, \"taslak\" satırını sil → bash $S/scripts/nushalar.sh {klasor}")
    elif v["tur"] == "son":
        print(f"  yazılmış testler kendiliğinden toplanır: bash $S/scripts/nushalar.sh {klasor}")
    return klasor


def main(arg):
    if len(arg) != 3 or arg[1].upper() not in P.UNITELER or not (arg[2].isdigit() or arg[2] in ("deneme", "son")):
        sys.exit(__doc__)
    ac(kitap_bul(arg[0]), arg[1].upper(), arg[2])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
