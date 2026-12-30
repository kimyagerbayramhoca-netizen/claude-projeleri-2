#!/usr/bin/env python3
"""plan.py: YKS setinin planı. Dört kitabın sayfa, test ve soru sayılarını kurallardan hesaplar; ünite ve durak kartı verir.

  python3 plan.py                 dört kitabın özeti
  python3 plan.py TYT             bir sınavın ünite tablosu
  python3 plan.py TYT 9           ünite kartı: iki kitaptaki sayfalar, duraklar, testler, süreler
  python3 plan.py TYT 9.4         durak kartı: soruyu yazmadan önce bunu oku (ne sorulur, sınır nerede, sınavda ne çıktı, testin karışımı)
  python3 plan.py TYT deneme      her denemenin durakları
  python3 plan.py --denetle       kurallar, 93 çıktı ve 180 çıkmış soru birbirini tutuyor mu; hata varsa çıkış kodu 1

AYT'nin 0. ünitesi "Köprü"dür (9 ve 10. sınıftan AYT'de sorulan konular). Veri: plan/plan_veri.py, sınırlar: plan/program.json.
"""
import json
import math
import re
import sys
from collections import Counter
from functools import lru_cache
from pathlib import Path

sys.dont_write_bytecode = True
SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL / "plan"))
from plan_veri import AYT, CIKTI, CIKTI_SAYISI, KISMEN, KOPRU, KURAL, TYT, YER  # noqa: E402

UNITELER = {"TYT": TYT, "AYT": AYT}
HAZIR = {2: "tasarımı hazır", 1: "metni hazır, tasarlanacak", 0: "yazılacak"}
HESAP_SIRA = ("-", "nitel", "yasak", "temel", "var")                      # durağın durumu, çıktılarının en ileride olanıdır
SINIF = {"tam": "tam", "kismen": "kısmen", "yok": "yok"}


# ------------------------------------------------------------------ veri
@lru_cache(None)
def program():
    return json.loads((SKILL / "plan" / "program.json").read_text(encoding="utf-8"))


@lru_cache(None)
def cikmis():
    """{"T23-12": dict(sinav, yil, no, eski, yargili, islemli, yer, sinif, neden)}; yer: "T9.4" ya da "yok"."""
    v = json.loads((SKILL / "kitap-eki" / "cikmis_sorular.json").read_text(encoding="utf-8"))
    yer = dict(re.findall(r"([TA]\d\d-\d+)\s+(yok|[TA]\d+\.\d+)", YER))
    neden = {k: ad for ad, ks in KISMEN.items() for k in ks.split()}
    konu = lambda k: v["konular"].get(".".join(k.split(".")[:3]), "")
    o = {}
    for s, y, n, k, _, yg, isl in v["sorular"]:
        ad = f"{s[0]}{y % 100}-{n}"
        o[ad] = dict(sinav=s, yil=y, no=n, eski=konu(k), yargili=bool(yg), islemli=bool(isl), yer=yer.get(ad), neden=neden.get(ad, ""),
                     sinif="yok" if yer.get(ad) == "yok" else "kismen" if ad in neden else "tam")
    return o


def kopru_uniteleri(kod):
    """Köprü durağının (0.3) hatırlattığı TYT üniteleri: ["T11"]. Öteki duraklarda boş."""
    u, j = kod.split(".")
    return KOPRU[int(j) - 1][1] if u == "0" else []


def durak_sorulari(sinav, kod):
    """Durağın çıkmış soruları. Köprü durağında, hatırlattığı ünitelerin sorularıdır (planın sayfa ve test hesabına girmez)."""
    on = tuple(t + "." for t in kopru_uniteleri(kod))
    return {k: s for k, s in cikmis().items() if (s["yer"].startswith(on) if on else s["yer"] == f"{sinav[0]}{kod}")}


def yillar(sinav, kodlar):
    """{yıl: [tam, kısmen]}, 2018–2026; soru çıkmayan yıl [0, 0]."""
    o = {y: [0, 0] for y in sorted({s["yil"] for s in cikmis().values()})}
    for k in kodlar:
        for s in durak_sorulari(sinav, k).values():
            o[s["yil"]][s["sinif"] == "kismen"] += 1
    return o


def sinavlar(sinav, kodlar):
    """{"TYT": 5, "AYT": 14}: bu durakların soruları hangi sınavda çıktı (konusu öbür sınavdan gelen durak çoktur)."""
    q = [s["sinav"] for k in kodlar for s in durak_sorulari(sinav, k).values()]
    return {s: q.count(s) for s in UNITELER}


def cikan(sinav, kod):
    """Çıkmış soru sayısı: "2 + 11" (tam + kısmen)."""
    q = [s["sinif"] for s in durak_sorulari(sinav, kod).values()]
    return f"{q.count('tam')} + {q.count('kismen')}"


def durak_hesabi(ciktilar):
    """Durağın programdaki hesap durumu: var, temel, yasak, nitel, - (sözel)."""
    d = [program()["cikti"][c]["hesap"] for c in ciktilar]
    return max(d, key=HESAP_SIRA.index) if d else "temel"


def sure(sinav, soru):
    """Sınavdaki ortalama hızla süre: "16–17" ya da "18" (dakika)."""
    d = soru * KURAL["sure"][sinav]
    return f"{math.floor(d)}–{math.ceil(d)}" if .25 < d % 1 < .75 else str(round(d))


def forma(n):
    return math.ceil(n / KURAL["forma"]) * KURAL["forma"]


def test_plani(sinav, hesap):
    """Durak testinin karışımı: seviye sırası, öncüllü ve işlemli soru hedefi, kısa bağlamlı (Usta) soru sayısı."""
    return dict(soru=KURAL["soru"]["durak_testi"][sinav], seviye=KURAL["seviye"][sinav], oncullu=KURAL["oncullu"][sinav][hesap],
                islemli=KURAL["islemli"][sinav][hesap], usta=KURAL["soru"]["usta"][sinav], sapma=KURAL["sapma"])


def sarmal_dagilimi(sinav, unite):
    """[(ünite numaraları, soru)]: bu ünite, önceki ünite, daha eskiler. Eksik kalan soru yakındaki üniteye geçer."""
    bu, once, eski = KURAL["soru"]["sarmal_dagilim"][sinav]
    ilk = 0 if sinav == "AYT" else 1                                        # AYT'de köprü (0. ünite) de önceki ünitedir
    onceki, eskiler = ([unite - 1] if unite - 1 >= ilk else []), [i for i in range(ilk, unite - 1)]
    if not onceki:
        bu, once, eski = bu + once + eski, 0, 0
    elif not eskiler:
        bu, eski = bu + eski, 0
    return [(u, n) for u, n in (([unite], bu), (onceki, once), (eskiler, eski)) if n]


def deneme_dagilimi(sinav):
    """Her denemenin durakları, program sırasıyla. Durağın payı test sayısı kadardır (çok çıkan ve yeni konu daha çok test almıştı).
    Liste program sırasında dağıtıldığı için her deneme bütün kitaba yayılır, bir denemede aynı duraktan iki soru çıkmaz."""
    nd, nq, _ = KURAL["soru"]["deneme"][sinav]
    d = [(x["kod"], len(x["testler"])) for u in kitap(sinav)["uniteler"] for x in u["duraklar"]]
    birim = nd * nq / sum(n for _, n in d)
    pay = {k: math.floor(n * birim) for k, n in d}
    for k, _ in sorted(d, key=lambda x: -(x[1] * birim % 1))[:nd * nq - sum(pay.values())]:
        pay[k] += 1
    liste = [k for k, _ in d for _ in range(pay[k])]
    return [liste[i::nd] for i in range(nd)]


# ------------------------------------------------------------------ hesap
@lru_cache(None)
def kitap(sinav):
    """Bir sınavın iki kitabı: ünite satırları, durakların ve testlerin sayfaları, toplamlar."""
    kk, sk = KURAL["konu"], KURAL["soru"]
    a, b = KURAL["test_esik"]
    tam = Counter(s["yer"] for s in cikmis().values() if s["sinif"] == "tam")
    kis = Counter(s["yer"] for s in cikmis().values() if s["sinif"] == "kismen")
    s_ka, s_sb, satirlar = kk["on"] + 1, sk["on"] + 1, []
    ham = [dict(no=0, ad="Köprü: TYT’den AYT’ye", hazir=2, kaynak="TYT kitabı", duraklar=[(d, []) for d, _ in KOPRU])] if sinav == "AYT" else []
    ham += [dict(u, no=i) for i, u in enumerate(UNITELER[sinav], 1)]
    for u in ham:
        kopru, ds = u["no"] == 0, []
        ka, sb = kk["kopru"]["acilis"] if kopru else kk["acilis"], sk["acilis"]
        for j, (ad, cs) in enumerate(u["duraklar"], 1):
            y = f"{sinav[0]}{u['no']}.{j}"
            ag = tam[y] + kis[y] * KURAL["kismen"]
            syf, tst = (4 if ag >= KURAL["cift_kanat"] else 2), 1 + (ag >= a) + (ag >= b)
            if u.get("yeni"):
                syf, tst = KURAL["yeni"]["sayfa"], KURAL["yeni"]["test"]
            hesap = durak_hesabi(cs or [c for t in KOPRU[j - 1][1] for _, x in TYT[int(t[1:]) - 1]["duraklar"] for c in x])    # köprü: hatırlattığı ünitelerin sınırı geçerlidir
            testler = [dict(kod=f"{u['no']}.{j}" + (chr(65 + i) if tst > 1 else ""), sayfa=s_sb + sb + i * sk["sayfa_test"]) for i in range(tst)]
            ds.append(dict(kod=f"{u['no']}.{j}", ad=ad, cikti=cs, hesap=hesap, tam=tam[y], kismen=kis[y], agirlik=ag, sayfa=syf, ka_bas=s_ka + ka, testler=testler))
            ka, sb = ka + syf, sb + tst * sk["sayfa_test"]
        nd = sum(len(d["testler"]) for d in ds)
        soru = nd * sk["durak_testi"][sinav]
        r = dict(no=u["no"], ad=u["ad"], hazir=u["hazir"], kaynak=u["kaynak"], yeni=bool(u.get("yeni")), duraklar=ds, test=nd, ka_bas=s_ka, sb_bas=s_sb)
        if not kopru:
            r["baglam_sayfa"], r["sarmal_sayfa"] = s_sb + sb, s_sb + sb + sk["sayfa_test"]
            sb, soru, r["test"] = sb + 2 * sk["sayfa_test"], soru + sk["baglam"] + sk["sarmal"][sinav], nd + 2
        r.update(ka=ka + (kk["kopru"]["son"] if kopru else kk["son"][sinav]), sb=sb, soru=soru)
        satirlar.append(r)
        s_ka, s_sb = s_ka + r["ka"], s_sb + r["sb"]
    nd, nq, np = sk["deneme"][sinav]
    n, u = len(UNITELER[sinav]), UNITELER[sinav]
    toplam = sum(r["soru"] for r in satirlar) + nd * nq
    cozum = math.ceil(toplam / sk["cozum_sayfada"][sinav])
    ham_ka, ham_sb = s_ka - 1 + kk["arka"][sinav], s_sb - 1 + nd * np + sk["anahtar"] + cozum
    durak = sum(len(x["duraklar"]) for x in u)
    talim = sum(len(r["duraklar"]) for r in satirlar) * kk["talim"]
    return dict(sinav=sinav, uniteler=satirlar, unite=n, durak=durak,
                ka=dict(sayfa=forma(ham_ka), forma=forma(ham_ka) // KURAL["forma"], bos=forma(ham_ka) - ham_ka, soru=talim + n * kk["mini"][sinav]),
                sb=dict(sayfa=forma(ham_sb), forma=forma(ham_sb) // KURAL["forma"], bos=forma(ham_sb) - ham_sb, soru=toplam, deneme_bas=s_sb,
                        anahtar_bas=s_sb + nd * np, cozum_bas=s_sb + nd * np + sk["anahtar"], cozum=cozum, test=sum(r["test"] for r in satirlar),
                        deneme=nd, deneme_soru=nq, deneme_sayfa=np))


def unite(sinav, no):
    r = next((u for u in kitap(sinav)["uniteler"] if u["no"] == int(no)), None)
    return r or sys.exit(f"HATA: {sinav} planında {no}. ünite yok (var olanlar: {', '.join(str(u['no']) for u in kitap(sinav)['uniteler'])})")


def durak(sinav, kod):
    u = unite(sinav, kod.split(".")[0])
    d = next((d for d in u["duraklar"] if d["kod"] == kod), None)
    return (u, d) if d else sys.exit(f"HATA: {sinav} {kod} durağı yok (var olanlar: {', '.join(d['kod'] for d in u['duraklar'])})")


# ------------------------------------------------------------------ yazdırma
def ozet():
    print("YKS kimya seti (2028 sınavı, yeni program)\n")
    for s in UNITELER:
        k = kitap(s)
        print(f"{s} konu anlatımı : {k['ka']['sayfa']:>3} sayfa ({k['ka']['forma']} forma) · {k['unite']} ünite, {k['durak']} durak"
              f"{' ve 4 köprü durağı' if s == 'AYT' else ''} · {k['ka']['soru']} soru")
        print(f"{s} soru bankası  : {k['sb']['sayfa']:>3} sayfa ({k['sb']['forma']} forma) · {k['sb']['test']} test, {k['sb']['deneme']} deneme · {k['sb']['soru']} soru")
    print("\nÜnite tablosu: plan.py TYT · ünite kartı: plan.py TYT 9 · durak kartı: plan.py TYT 9.4")


def tablo(sinav):
    k = kitap(sinav)
    print(f"{sinav}: KA = konu anlatımı, SB = soru bankası. Çıkmış: tam + kısmen (2018–2026)\n")
    for u in k["uniteler"]:
        print(f"{u['no']:>3}. {u['ad']:<38} KA s. {u['ka_bas']:>3} ({u['ka']:>2}) · SB s. {u['sb_bas']:>3} ({u['sb']:>2}) · {u['test']:>2} test {u['soru']:>3} soru · "
              f"çıkmış {sum(y[0] for y in yillar(sinav, [d['kod'] for d in u['duraklar']]).values()):>2} + {sum(y[1] for y in yillar(sinav, [d['kod'] for d in u['duraklar']]).values()):>2} · {HAZIR[u['hazir']]}{' (' + u['kaynak'] + ')' if u['kaynak'] else ''}")
        print("     " + " · ".join(f"{d['kod']} {d['ad']}" for d in u["duraklar"]))
    s = k["sb"]
    print(f"\nSB sonu: {s['deneme']} deneme s. {s['deneme_bas']}, cevap anahtarı s. {s['anahtar_bas']}, çözümler s. {s['cozum_bas']} ({s['cozum']} sayfa)")


def unite_karti(sinav, no):
    u, sk = unite(sinav, no), KURAL["soru"]
    print(f"{sinav} {u['no']}. ünite: {u['ad']} · {HAZIR[u['hazir']]}{' (kaynak: ' + u['kaynak'] + ')' if u['kaynak'] else ''}")
    print(f"Konu anlatımı s. {u['ka_bas']}–{u['ka_bas'] + u['ka'] - 1} ({u['ka']} sayfa) · Soru bankası s. {u['sb_bas']}–{u['sb_bas'] + u['sb'] - 1} ({u['sb']} sayfa, {u['test']} test, {u['soru']} soru)\n")
    n = sk["durak_testi"][sinav]
    for d in u["duraklar"]:
        s = d["ka_bas"]
        print(f"  {d['kod']:<5} {d['ad']:<34} KA s. {s}–{s + d['sayfa'] - 1} · " + ", ".join(f"Test {t['kod']} s. {t['sayfa']}–{t['sayfa'] + 1}" for t in d["testler"])
              + f" · {n} soru {sure(sinav, n)} dk · hesap: {d['hesap']} · çıkmış {cikan(sinav, d['kod'])}")
    if u["no"]:
        print(f"  Bağlam testi  s. {u['baglam_sayfa']}–{u['baglam_sayfa'] + 1} · {sk['baglam']} soru, sayfa başına 1 bağlam ve 4 soru · {sure(sinav, sk['baglam'])} dk")
        dag = "; ".join(f"{q} soru {'bu üniteden' if us == [u['no']] else f'{us[0]}. üniteden' if len(us) == 1 else f'{us[0]}–{us[-1]}. ünitelerden'}" for us, q in sarmal_dagilimi(sinav, u["no"]))
        print(f"  Sarmal test   s. {u['sarmal_sayfa']}–{u['sarmal_sayfa'] + 1} · {sk['sarmal'][sinav]} soru ({dag}) · {sure(sinav, sk['sarmal'][sinav])} dk")
        print(f"\nAçmak için: python3 $S/scripts/sb_kur.py <kitap klasörü> {sinav} {u['no']}")


def deneme_karti(sinav):
    k, ad = kitap(sinav)["sb"], {d["kod"]: d["ad"] for u in kitap(sinav)["uniteler"] for d in u["duraklar"]}
    print(f"{sinav}: {k['deneme']} deneme, {k['deneme_soru']} soru, {sure(sinav, k['deneme_soru'])} dk, {k['deneme_sayfa']} sayfa; ilk deneme s. {k['deneme_bas']}\n")
    for i, liste in enumerate(deneme_dagilimi(sinav), 1):
        print(f"  Deneme {i} s. {k['deneme_bas'] + (i - 1) * k['deneme_sayfa']}: " + " · ".join(f"{c} {ad[c]}" for c in liste))
    print(f"\nAçmak için: python3 $S/scripts/sb_kur.py <kitap klasörü> {sinav} deneme")


def durak_karti(sinav, kod):
    u, d = durak(sinav, kod)
    p, t = program(), test_plani(sinav, d["hesap"])
    print(f"{sinav} {kod} {d['ad']} ({u['no']}. ünite, {u['ad']}) · konu anlatımı s. {d['ka_bas']}–{d['ka_bas'] + d['sayfa'] - 1} · testler: {', '.join(x['kod'] for x in d['testler'])}\n")
    kopru = kopru_uniteleri(kod)
    if kopru:
        print(f"  Köprü durağı: içeriği TYT kitabının {' ve '.join(x[1:] + '.' for x in kopru)} ünitesinden gelir.\n     hesap  : {d['hesap']} ({p['hesap'][d['hesap']]})"
              "\n     sınır  : oradaki durak kartlarında (" + ", ".join(f"plan.py TYT {x[1:]}" for x in kopru) + ")")
    for c in d["cikti"]:
        x = p["cikti"][c]
        print(f"  {c} {CIKTI[c]}\n     işlenir: {x['islenir']}\n     hesap  : {x['hesap']} ({p['hesap'][x['hesap']]})" + (f"\n     sınır  : {x['sinir']}" if x["sinir"] else ""))
    tema = sorted({c.rsplit(".", 1)[0] for c in d["cikti"]})
    if tema:
        print("  Ön bilgi sayılan (soru yalnız bunu ölçmez): " + "; ".join(b for m in tema for b in p["on_bilgi"].get(m, [])))
    q = durak_sorulari(sinav, kod)
    say = Counter(s["sinif"] for s in q.values())
    print(f"\n  Çıkmış (2018–2026): {say['tam']} tam, {say['kismen']} kısmen"
          + (" (hatırlattığı ünitelerde)" if kopru else f" → ağırlık {d['agirlik']:g}, {d['sayfa']} sayfa, {len(d['testler'])} test"))
    for s in q.values():
        print(f"     {s['sinav']} {s['yil']} s. {s['no']:<3} {'öncüllü' if s['yargili'] else 'düz':<8} {'işlemli' if s['islemli'] else 'işlemsiz':<9} {s['eski'] or 'eski programda yok'}"
              + (f" · kısmen: {s['neden']}" if s["neden"] else ""))
    a, b, c = t["seviye"]
    print(f"\n  Test karışımı ({t['soru']} soru, {sure(sinav, t['soru'])} dk): {a} Çırak, {b} Kalfa, {c} Usta (Usta soruları kısa bağlamlı) · öncüllü {t['oncullu']} · işlemli {t['islemli']} (±{t['sapma']}) · programdan çıkmış bilgi en çok 1 “ek” soru")
    if d["hesap"] in ("nitel", "yasak"):
        print("     Bu durakta “işlemli” soru şudur: orantı (kaç katına çıkar), tablodan ya da grafikten okunan iki değerin farkı ya da katı, birim çevirme."
              "\n     Bağıntıda sayı yerine koyma sorulmaz.")


# ------------------------------------------------------------------ denetim
def denetle():
    hata = []

    def bak(kosul, soz):
        if not kosul:
            hata.append(soz)

    tema = Counter(k.rsplit(".", 1)[0] for k in CIKTI)
    bak(dict(tema) == CIKTI_SAYISI, f"tema toplamları programla uyuşmuyor: {dict(tema)}")
    bak(set(program()["cikti"]) == set(CIKTI), "program.json ile öğrenme çıktısı listesi farklı")
    bak(all(x["hesap"] in HESAP_SIRA for x in program()["cikti"].values()), "program.json'da tanınmayan hesap durumu")
    for s, siniflar in (("TYT", ("9", "10")), ("AYT", ("11", "12"))):
        ks = {c for u in UNITELER[s] for _, cs in u["duraklar"] for c in cs}
        bekle = {c for c in CIKTI if c.split(".")[0] in siniflar}
        bak(ks == bekle, f"{s}: durağı olmayan çıktı {sorted(bekle - ks)}, yabancı çıktı {sorted(ks - bekle)}")
        adlar = [d for u in UNITELER[s] for d, _ in u["duraklar"]]
        bak(len(adlar) == len(set(adlar)), f"{s}: aynı adlı iki durak var")
    c, yer = cikmis(), re.findall(r"([TA]\d\d-\d+)\s", YER + "\n")
    bak(len(yer) == len(set(yer)) == len(c) == 180 and set(yer) == set(c), f"çıkmış soru listesi: {len(yer)} satır, {len(c)} soru")
    var = {f"{s[0]}{i}.{j}" for s in UNITELER for i, u in enumerate(UNITELER[s], 1) for j in range(1, len(u["duraklar"]) + 1)}
    bak({s["yer"] for s in c.values()} - {"yok"} <= var, f"olmayan durağa bağlanan soru: {({s['yer'] for s in c.values()} - {'yok'}) - var}")
    ks = [k for v in KISMEN.values() for k in v.split()]
    bak(len(ks) == len(set(ks)) and all(c[k]["yer"] != "yok" for k in ks), "kısmen listesinde yinelenen ya da yeri olmayan soru")
    for s in UNITELER:
        k = kitap(s)
        for u in k["uniteler"]:
            bak(not (u["ka"] % 2 or u["sb"] % 2 or u["ka_bas"] % 2 or u["sb_bas"] % 2), f"{s} {u['no']}: ünite sol sayfada başlamıyor ya da sayfası tek sayı")
            bak(not u["yeni"] or all(d["agirlik"] == 0 for d in u["duraklar"]), f"{s} {u['no']}: yeni konu denmiş ama çıkmış sorusu var")
            if u["no"]:
                bak(sum(n for _, n in sarmal_dagilimi(s, u["no"])) == KURAL["soru"]["sarmal"][s], f"{s} {u['no']}: sarmal dağılımı {sarmal_dagilimi(s, u['no'])}")
        dd = deneme_dagilimi(s)
        bak(len(dd) == k["sb"]["deneme"] and all(len(set(x)) == len(x) == k["sb"]["deneme_soru"] for x in dd), f"{s}: deneme dağılımı bozuk (yinelenen durak ya da eksik soru)")
        t = [test_plani(s, d["hesap"]) for u in k["uniteler"] for d in u["duraklar"] for _ in d["testler"]]
        asil = [q for q in c.values() if q["sinav"] == s]
        n = KURAL["soru"]["durak_testi"][s]
        for alan, ad in (("oncullu", "yargili"), ("islemli", "islemli")):
            ort, sinav = sum(x[alan] for x in t) / len(t), sum(q[ad] for q in asil) / len(asil) * n
            print(f"  {s} durak testlerinde {'öncüllü' if alan == 'oncullu' else 'işlemli'} ortalaması {ort:.1f}/{n}; sınavın oranı {sinav:.1f}/{n}")
            bak(abs(ort - sinav) <= 1.2, f"{s}: {alan} ortalaması {ort:.1f}, sınav {sinav:.1f}; KURAL['{alan}'] ayarlanmalı")
    sinif = Counter(q["sinif"] for q in c.values())
    print(f"  180 çıkmış soru: {sinif['tam']} tam, {sinif['kismen']} kısmen, {sinif['yok']} yok")
    print("HATA:\n  " + "\n  ".join(hata) if hata else "plan temiz")
    return 1 if hata else 0


def main(arg):
    if "--denetle" in arg:
        return denetle()
    if not arg:
        return ozet()
    s = arg[0].upper()
    if s not in UNITELER or len(arg) > 2:
        sys.exit(__doc__)
    if len(arg) == 1:
        return tablo(s)
    return deneme_karti(s) if arg[1] == "deneme" else durak_karti(s, arg[1]) if "." in arg[1] else unite_karti(s, arg[1])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
