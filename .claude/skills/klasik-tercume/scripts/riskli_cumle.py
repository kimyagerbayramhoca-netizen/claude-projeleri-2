#!/usr/bin/env python3
"""Ağır Arapça metinde tercüme hatasının yoğunlaştığı yerleri listeler.

Dört yayımlanmış tercümenin (Keşşâf, Müstasfâ, Şerhu'l-Mevâkıf, el-Fasl)
Arapçayla karşılaştırılmasında anlamı bozan hataların çoğu aynı yerlerde
çıktı: olumsuzluğun kapsamı, şart ve taksim dalları, nicelik sözleri,
pekiştirici ve kapanış kalıpları, cedel terimleri, konuşan/muhatap zamirleri,
kısa adlar, şerh açımları ve alıntılar. Bu betik Arapça metinde bu işaretleri
bulur ve her biri için Türkçede bakılacak satırı içeren bir kontrol listesi
yazar. Hüküm vermez: "burada dikkat" der.

Kullanım:
    riskli_cumle.py METIN [METIN ...] [--kategori olumsuzluk,nicelik] [--ozet]

METIN düz Arapça metin (paragraflar boş satırla ayrılır, başta [n] olabilir)
ya da islami-kitap kitap.md'si olabilir; kitap.md'de yalnız `::: paralel`
kutularının Arapça yüzü (--- üstü) okunur. Çıktı Markdown'dır (stdout).
"""
from __future__ import annotations

import re
import sys
import unicodedata
from collections import Counter

HAREKE = re.compile(r"[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]")
NOKTALAMA = re.compile(r"[^\u0621-\u064A\u0671-\u06D3«»]")
AR_HARF = re.compile(r"[\u0621-\u064A]")
LATIN_HARF = re.compile(r"[A-Za-zÇŞĞÜÖİçşğüöıâîû]")
HINDI = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")


def norm(s: str) -> str:
    s = HAREKE.sub("", unicodedata.normalize("NFC", s))
    s = s.translate(str.maketrans({"أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا", "ى": "ي", "ة": "ه", "ؤ": "و", "ئ": "ي"}))
    return s


def tok_norm(t: str) -> str:
    return NOKTALAMA.sub("", norm(t))


# Kategori: (Türkçede ne kontrol edilir, [kalıplar]). Kalıplar norm() ile yazılır.
KATEGORILER: dict[str, tuple[str, list[str]]] = {
    "olumsuzluk": (
        "Olumsuzluk Türkçede var mı ve AYNI öğeyi mi olumsuzluyor? (Mevâkıf c2 [1109]: 'cisim olan parçalardan bileşmeyen' → 'cisim olmayan parçalardan bileşen')",
        ["لا", "ليس", "ليست", "لم", "لن", "غير", "الا", "دون", "بلا", "بدون", "سوي", "عدم", "لولا", "حاشا"],
    ),
    "şart-taksim": (
        "Şartın cevabı ve taksimin her dalı doğru yere bağlı mı? (Mevâkıf c3 [430]: 'bir olmadığı hâlde' → 'bir oluşu')",
        ["اذا", "لو", "اما", "والا", "حينيذ", "متي", "كلما", "علي تقدير", "علي التقديرين"],
    ),
    "nicelik": (
        "Nicelik sözü aynı ağırlıkla mı? Listedeki adların hepsi sayıldı mı? (Fasl c2 [1386]: 'Şîa' düşmüş, 'bütün Hâricîler' → 'çoğunluğu')",
        ["كل", "الكل", "جميع", "سائر", "بعض", "البعض", "اكثر", "اكثرهم", "عامه", "كافه", "باسرهم", "باسرها", "قاطبه", "طايفه", "طوايف", "جمهور", "اقل"],
    ),
    "pekiştirici": (
        "Pekiştirici ya da kapanış kalıbı çevrilmiş mi? Olumsuz cümlede البتة 'asla' mı? (Fasl c2 [717]: 'elbette')",
        ["البته", "البتة", "اصلا", "قط", "مجرد", "لعمري", "حقا", "قطعا", "بلا شك", "لا محاله", "وفي هذا ما فيه", "فبطل", "وهذا باطل", "ضروره"],
    ),
    "cedel": (
        "Cedel kalıbı sabit karşılıkla, cedel terimi terimle mi? (Mevâkıf c1 [118] tenezzül → 'vazgeçecek olsa'; c3 [427] icâb → 'zorlama'; Fasl c3 [724] ıttırâd → 'bile geçmiştir')",
        ["فان قيل", "قلنا", "لا يقال", "لانا نقول", "فان قلت", "قلت", "سلمنا", "لا نسلم", "ممنوع", "ممنوعه", "منع", "نقض", "النقض", "معارضه", "المعارضه", "مناقضه", "تنزل", "تنزله", "تنزلا", "طرد", "اطراد", "سوء وضع", "ايجاب", "بالايجاب", "ملازمه", "الملازمه", "اللازم", "التالي", "المقدم", "الشرطيه", "الاستثناييه", "الزام", "الخلف", "يلزم", "لزم"],
    ),
    "ses-muhatap": (
        "Konuşan kim, muhatap kim? Zamir mercii Arapçadan tespit edildi mi; parantez açılımı not ile çelişiyor mu? (Fasl c1 [356]: 'size (yahudi ve hıristiyanlara)')",
        ["قالوا", "قلتم", "قولكم", "عليكم", "لكم", "انتم", "زعم", "زعموا", "يقولون", "حكي", "نقل", "اقول", "قال ابو محمد", "فان قلتم", "ان قلتم"],
    ),
    "kısa-ad": (
        "Kısa ad ya da lakap açıldıysa işaretli mi (köşeli/dipnot), matnın içine işaretsiz girmedi mi? (Mevâkıf c3 [428]: 'el-Üstâd' → 'Üstâd Ebû İshâk el-İsferâînî' matn renginde)",
        ["الاستاذ", "القاضي", "الشيخ", "الامام", "الشيخان", "الصاحبان", "الطرفان", "المصنف", "الشارح", "الجباييان", "الحكماء", "الفلاسفه", "اصحابنا", "الفاضل"],
    ),
    "şerh-açımı": (
        "Şârihin açımı (أي/يعني/أعني) şerh işaretinde mi, matna karışmadı mı?",
        ["اي", "يعني", "اعني", "والمراد", "المراد"],
    ),
    "alıntı": (
        "Alıntı alıntı olarak mı (tırnak, kaynak)? Hadis düz hükme dönmedi mi? Misalin unsurları eksiksiz mi? (Mevâkıf c3 [1326] «ناقصات عقل ودين»; c2 [1113] sivrisinek)",
        ["«", "قوله", "لقوله", "بقوله", "عليه السلام", "صلي الله عليه وسلم", "كما ورد", "في الحديث", "الحديث"],
    ),
}


def kaliplari_hazirla():
    tekli: dict[str, str] = {}
    coklu: list[tuple[list[str], str]] = []
    for kat, (_, kaliplar) in KATEGORILER.items():
        for k in kaliplar:
            parca = k.split()
            if len(parca) == 1 and k != "«":
                tekli.setdefault(k, kat)
            else:
                coklu.append((parca, kat))
    coklu.sort(key=lambda x: -len(x[0]))
    return tekli, coklu


TEKLI, COKLU = kaliplari_hazirla()
ON_EKLER = "وف"
HARF_ON_EKLER = "بلك"


def adaylar(t: str) -> list[str]:
    out = [t]
    if len(t) > 2 and t[0] in ON_EKLER:
        out.append(t[1:])
    for x in list(out):
        if len(x) > 3 and x[0] in HARF_ON_EKLER:
            out.append(x[1:])
    return out


def ammâ_mi(ham: str) -> bool:
    """أمّا / وأمّا / فأمّا: konu edatı. إمّا ve hemzesiz yazılış taksim sayılır."""
    t = HAREKE.sub("", ham)
    if t[:1] in ("و", "ف"):
        t = t[1:]
    return t.startswith("أ")


def tara(paragraf: str) -> list[tuple[str, str, int, int]]:
    """(kategori, kalıp, başlangıç, bitiş) listesi; indeksler kelime sırası."""
    ham = paragraf.split()
    nt = [tok_norm(t) for t in ham]
    bulunan = []
    dolu = set()
    for parca, kat in COKLU:
        n = len(parca)
        for i in range(len(nt) - n + 1):
            if any(j in dolu for j in range(i, i + n)):
                continue
            if parca == ["«"]:
                if "«" in ham[i]:
                    bulunan.append((kat, "«…»", i, i))
                    dolu.add(i)
                continue
            ilk = parca[0] in adaylar(nt[i])
            if ilk and all(nt[i + j] == parca[j] for j in range(1, n)):
                bulunan.append((kat, " ".join(parca), i, i + n - 1))
                dolu.update(range(i, i + n))
    for i, t in enumerate(nt):
        if i in dolu or not t:
            continue
        for a in adaylar(t):
            if a in TEKLI:
                if a == "اما" and ammâ_mi(ham[i]):
                    break  # أمّا (konu edatı), taksim değil
                bulunan.append((TEKLI[a], a, i, i))
                break
    bulunan.sort(key=lambda x: x[2])
    return bulunan


def baglam(paragraf: str, bas: int, bit: int, pencere: int = 5) -> str:
    ham = paragraf.split()
    sol = " ".join(ham[max(0, bas - pencere):bas])
    orta = " ".join(ham[bas:bit + 1])
    sag = " ".join(ham[bit + 1:bit + 1 + pencere])
    return f"{'… ' if bas > pencere else ''}{sol} ⟨{orta}⟩ {sag}{' …' if bit + 1 + pencere < len(ham) else ''}".strip()


def arapca_mi(s: str) -> bool:
    a = len(AR_HARF.findall(s))
    return a >= 15 and a > 2 * len(LATIN_HARF.findall(s))


def paragraflar(yol: str):
    """(etiket, satır, metin) üretir."""
    satirlar = open(yol, encoding="utf-8").read().splitlines()
    kitap = any(s.startswith("::: paralel") for s in satirlar)
    if kitap:
        i = 0
        while i < len(satirlar):
            s = satirlar[i]
            if s.startswith("::: paralel"):
                baslik = s[len("::: paralel"):].split("|")[0].strip() or "kutu"
                i += 1
                blok, bas, k = [], i + 1, 0
                while i < len(satirlar) and satirlar[i].strip() not in ("---", ":::"):
                    if satirlar[i].strip():
                        if not blok:
                            bas = i + 1
                        blok.append(satirlar[i])
                    elif blok:
                        k += 1
                        yield f"{baslik} ¶{k}", bas, " ".join(blok)
                        blok = []
                    i += 1
                if blok:
                    k += 1
                    yield f"{baslik} ¶{k}", bas, " ".join(blok)
                while i < len(satirlar) and satirlar[i].strip() != ":::":
                    i += 1
            i += 1
        return
    blok, bas = [], 1
    for no, s in enumerate(satirlar + [""], 1):
        if s.strip():
            if not blok:
                bas = no
            blok.append(s.strip())
        elif blok:
            metin = " ".join(blok)
            m = re.match(r"^\s*[\[(]([0-9٠-٩]+)[\])]", metin)
            etiket = f"[{m.group(1).translate(HINDI)}]" if m else f"satır {bas}"
            yield etiket, bas, metin
            blok = []


def main() -> int:
    arg = sys.argv[1:]
    if not arg or arg[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    secili = None
    ozet = False
    dosyalar = []
    i = 0
    while i < len(arg):
        if arg[i] == "--kategori":
            secili = set(arg[i + 1].split(","))
            bilinmeyen = secili - set(KATEGORILER)
            if bilinmeyen:
                print(f"Bilinmeyen kategori: {', '.join(sorted(bilinmeyen))}. Seçenekler: {', '.join(KATEGORILER)}", file=sys.stderr)
                return 2
            i += 2
        elif arg[i] == "--ozet":
            ozet, i = True, i + 1
        else:
            dosyalar.append(arg[i])
            i += 1

    for yol in dosyalar:
        sayac: Counter = Counter()
        yogun: list[tuple[int, str, int]] = []
        govde: list[str] = []
        for etiket, satir, metin in paragraflar(yol):
            if not arapca_mi(metin):
                continue
            bul = [b for b in tara(metin) if secili is None or b[0] in secili]
            if not bul:
                continue
            sayac.update(b[0] for b in bul)
            yogun.append((len(bul), etiket, satir))
            if ozet:
                continue
            govde.append(f"\n### {etiket} (satır {satir})\n")
            for kat, kalip, bas, bit in bul:
                govde.append(f"- [ ] **{kat}** `{kalip}`: {baglam(metin, bas, bit)}")
        print(f"# Riskli yer listesi: {yol}\n")
        if not sayac:
            print("İşaret bulunamadı (Arapça paragraf yok ya da seçili kategoride işaret yok).\n")
            continue
        print("Her satır bir kontrol maddesidir: Türkçe karşılığı Arapçayla yan yana okunur, sorun yoksa işaretlenir. Liste hüküm vermez; sorunlu olabilecek yeri gösterir.\n")
        print("| Kategori | Sayı | Türkçede neye bakılır |\n|---|---|---|")
        for kat, (aciklama, _) in KATEGORILER.items():
            if sayac[kat]:
                print(f"| {kat} | {sayac[kat]} | {aciklama} |")
        print("\n**En yoğun paragraflar** (önce bunları denetle): " + "; ".join(f"{e} ({n})" for n, e, _ in sorted(yogun, key=lambda x: -x[0])[:10]))
        print("\n".join(govde))
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
