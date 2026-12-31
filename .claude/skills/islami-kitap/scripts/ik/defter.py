# -*- coding: utf-8 -*-
"""Kaynak defteri denetimleri: anılan kaynağın kaydı var mı, kayıt tam mı, söz söyleyenine nispet edilmiş mi?

Kaynak defteri (`kaynak-defteri.yaml`) kitapta anılan kaynağın dayandığı Arapça cümleyi ve Şâmile linkini kayda geçirir:

    kayitlar:
      - eser: "Tabakâtü'ş-Şâfiiyye"
        yer: "VI, 253–256"
        yazar: Tâceddîn es-Sübkî
        link: [https://shamela.ws/book/6739/2176, https://shamela.ws/book/6739/2179]
        alinti: "وكتب إلي مرة الحافظ عفيف الدين المطري … فكتب إلي الجواب بما نصه …"
        soyleyen: Takıyyüddîn es-Sübkî   # söz eserin yazarına değil başkasına aitse; izahta bu adla geçmeli
        # nakil: yok                      # alıntıda nakil kelimesi var ama söz yazarın kendisininse

Kitap klasöründeki defter izahlarındır; izahta kaynak metnin içine `(*Eser*, cilt, sayfa)` ya da `(Yazar, *Eser*, cilt, sayfa)`
diye yazılır:
  - defter varken izahtaki bir atfın kaydı yoksa: kesin hata
  - izahlarda atıf var, defter yoksa; kayıt hiç kullanılmıyorsa: uyarı

`denetim/` altındaki defter dipnotlarındır (derleme kitap: references/derleme-kitap.md):
  - dipnotta ya da kutunun altında yazılan cildin, sayfanın ya da hadis numarasının iki defterde de kaydı yoksa: uyarı. Eser adı
    kısaltılabilir (*Mir'ât*: Mir'âtü'l-cenân)

İki defterde de:
  - kayıtta link ya da alıntı eksikse: uyarı
  - alıntıda nakil kelimesi (قال، حكى، نقل، سمعت، روى، كتب إلي…) var ama `soyleyen` ya da `nakil: yok` yoksa: uyarı
  - `soyleyen` yazılıysa ama kaynağın anıldığı paragrafta bu ad yoksa: uyarı (söz yazara nispet edilmiş olabilir)
  - alıntı linkindeki sayfayla karşılaştırılmamışsa ya da indirilmiş sayfaya uymuyorsa: uyarı (ik/mukabele.py)

Kaynakça: kitapta cilt, sayfa ya da hadis numarasıyla atıf yapılan bir eser "# Kaynakça" bölümünde yoksa uyarı
(`kaynakca_denetle`; defter olmasa da çalışır).
"""
import re
from functools import lru_cache
from pathlib import Path

from .satir import duz

DEFTER_ADI = "kaynak-defteri.yaml"
YAN_DEFTER = f"denetim/{DEFTER_ADI}"
ATIF = re.compile(r"\(([^()]*?)\*([^*()]+)\*,\s*([^()]+?)\)")
NAKIL_KELIMELERI = {"قال", "قالوا", "يقول", "يقولون", "حكي", "حكاه", "يحكي", "يحكيه", "نقل", "نقله", "ينقل",
                    "سمعت", "سمعنا", "روي", "رواه", "يروي", "زعم", "اخبرني", "اخبرنا", "حدثني", "حدثنا", "انشد",
                    "انشدنا"}
NAKIL_KALIPLARI = ["كتب الي", "كتب الينا"]
TR_SADE = str.maketrans({"â": "a", "î": "i", "û": "u", "Â": "a", "Î": "i", "Û": "u", "İ": "i", "I": "ı",
                         "’": "", "'": "", "‘": "", "ʿ": "", "ʾ": "", "-": "–"})


def _tr(s):
    return re.sub(r"\s+", " ", str(s or "").translate(TR_SADE).lower()).strip()


def _yer(s):
    s = str(s or "").split(";")[0]
    return re.sub(r"\s+", "", _tr(s))


def anahtar(eser, yer):
    return re.sub(r"^(el|es|en|et|er|ez|eş|ed|ed)–", "", _tr(eser)), _yer(yer)


def _kisi(ad):
    return [HARFITARIF.sub("", x) for x in re.findall(r"[^\s,;()]+", _tr(ad))]


@lru_cache(None)  # aynı birkaç ad kitap boyunca yinelenir
def _ayni_kisi(x, z):
    """Biri öbürünün kısa yazılışı mı: Serahsî / Şemsüleimme es-Serahsî, İbn Hacer / İbn Hacer el-Askalânî, Bağdâdî / Bağdâdî, Abdülkāhir"""
    a, b = _kisi(x), _kisi(z)
    return bool(a and b) and (a[-1] in b or b[-1] in a)


def izah_bolgeleri(k):
    """[{baslik, satir, son, bloklar, paralel}] — paralel: izahtan önceki son iki dilli kutu (yoksa None)."""
    out, acik, son_paralel = [], None, None
    for b in k.bloklar:
        if b["tur"] == "paralel" and acik is None:
            son_paralel = b
        elif b["tur"] == "izah_bas":
            acik = {"baslik": b["baslik"], "satir": b["satir"], "son": None, "bloklar": [], "paralel": son_paralel}
        elif b["tur"] == "izah_son" and acik is not None:
            acik["son"] = b["satir"]
            out.append(acik)
            acik = None
        elif acik is not None:
            acik["bloklar"].append(b)
    for bolge in out:  # izahtan sonra gelen iki dilli kutu ("Sıradaki kısım" notu onu anlatır)
        bolge["sonraki"] = next((b for b in k.bloklar if b["tur"] == "paralel" and b["satir"] > bolge["son"]), None)
    return out


def metin_birimleri(bolge, blok_da=False):
    """İzahtaki metin birimleri: (satır, ham metin, alt başlık[, blok]). Liste maddesi ve tablo hücresi ayrı birimdir."""
    for x in _birimler(bolge):
        yield x if blok_da else x[:3]


def _birimler(bolge):
    alt = ""
    for b in bolge["bloklar"]:
        t = b["tur"]
        if t == "baslik":
            alt = b["metin"]
            continue
        if t == "p":
            yield b["satir"], b["metin"], alt, b
        elif t == "liste":
            for o in b["ogeler"]:
                yield b["satir"], o, alt, b
        elif t == "tablo":
            for r in [b["baslik"]] + b["satirlar"]:
                for h in r:
                    yield b["satir"], h, alt, b
        elif t == "kutu":
            for o in b["ogeler"]:
                if isinstance(o[1], str):
                    yield b["satir"], o[1], alt, b


def atiflar(k):
    """İzahlardaki atıflar: [(izah başlığı, satır, eser, yer, birim metni)]."""
    out = []
    for bolge in izah_bolgeleri(k):
        for satir, ham, _ in metin_birimleri(bolge):
            for m in ATIF.finditer(ham):
                out.append((bolge["baslik"], satir, m.group(2).strip(), m.group(3).strip(), ham))
    return out


def defter_oku(k, hatalar):
    """Kitabın (ya da yolu verilen dosyanın) kayıtları; defter yoksa None."""
    yol = k if isinstance(k, Path) else Path(k.klasor) / DEFTER_ADI
    if not yol.exists():
        return None
    try:
        import yaml
        d = yaml.safe_load(yol.read_text(encoding="utf-8")) or {}
    except Exception as e:  # noqa: BLE001
        hatalar.append(f"{yol.name} okunamadı: {e}")
        return []
    kayitlar = (d.get("kayitlar") if isinstance(d, dict) else d) or []
    if not isinstance(kayitlar, list):
        hatalar.append(f"{yol.name} okunamadı: 'kayitlar' liste değil")
        return []
    hatalar += [f"{yol.name}: {i}. kayıt okunamadı (eser, yer, link, alinti alanları yok)" for i, x in enumerate(kayitlar, 1) if not isinstance(x, dict)]
    return [x for x in kayitlar if isinstance(x, dict)]


def _nakil_kelimesi(alinti):
    from .tahlil import ar_sade
    s = " " + ar_sade(alinti) + " "
    for kel in s.split():
        govde = kel[1:] if kel[:1] in "وف" and kel[1:] in NAKIL_KELIMELERI else kel
        if govde in NAKIL_KELIMELERI:
            return kel
    for kalip in NAKIL_KALIPLARI:
        if f" {kalip} " in s or f" و{kalip} " in s or f" ف{kalip} " in s:
            return kalip
    return None


# "Yazar, *Eser*, III, 45" / "*Eser*, s. 12" / "Yazar, *Eser*, no. 708"; ayrıca eser adı yazılmayan "Buhârî, no. 403"
ESER_ATFI = re.compile(r"(?:((?:\bb\.|[^,;.:()\[\]*\"“”])+),\s*)?\*([^*\n]+)\*(?:\s*\([^()]*\))?,\s*"
                       r"(?:[IVXLC]+\s*,\s*)?(?:s\.\s*|no\.\s*)?\d")
HADIS_ATFI = re.compile(r"[\[;(]\s*([^\W\d_][^,;.:()\[\]*]*),\s*no\.\s*\d")
HARFITARIF = re.compile(r"^(el|es|eş|en|er|et|ed|ez)–")


def _kaynakca_maddeleri(k):
    """"# Kaynakça" başlığının altındaki maddeler (sade yazımla); başlık yoksa None."""
    out, acik = None, False
    for b in k.bloklar:
        if b["tur"] == "baslik" and b["seviye"] == 1:
            acik = _tr(b["metin"]).startswith("kaynakça")
            if acik:
                out = out or []
        elif acik and b["tur"] == "liste":
            out.extend(_tr(o.replace("*", "")) for o in b["ogeler"])
    return out


def _anilan_eserler(k):
    """Kitapta yeriyle atıf yapılan eserler: {(yazar, eser)}. Hadis kitabı eser adı olmadan anılmışsa eser boştur."""
    from .kaynak import tum_metinler
    out = set()
    for _, m in tum_metinler(k):
        out |= {(y.strip(), e.strip()) for y, e in ESER_ATFI.findall(m)}
        out |= {(y.strip(), "") for y in HADIS_ATFI.findall(m)}
    return out


def kaynakca_denetle(k):
    """Atıf yapılan ama kaynakçada bulunmayan eserler için uyarı."""
    maddeler = _kaynakca_maddeleri(k)
    if maddeler is None:
        return ["izahlarda eserlere atıf var ama '# Kaynakça' bölümü yok (bk. references/yazim-kilavuzu.md)"] if atiflar(k) else []
    eksik = []
    for yazar, eser in sorted(_anilan_eserler(k)):
        if eser:  # aynı adlı iki eser olabilir (iki ayrı el-Mahsûl): yazarın son adı da maddede aranır
            ad, soyad = HARFITARIF.sub("", _tr(eser)), HARFITARIF.sub("", _tr(yazar).split(" ")[-1])
            var = any(ad in m and soyad in m for m in maddeler)
        else:
            var = any(m.startswith(_tr(yazar)) for m in maddeler)
        if not var:
            eksik.append(", ".join(x for x in (yazar, eser and f"*{eser}*") if x))
    return [f"kaynakça: atıf yapılan şu eserler '# Kaynakça' bölümünde yok → {'; '.join(eksik)}"] if eksik else []


def _kayit_denetle(kayitlar, defteri, nerede):
    """Kayıtların eksikleri → [uyarı]. nerede: sözün kitapta nispet edildiği yer"""
    out = []
    for i, r in enumerate(kayitlar, 1):
        if not r.get("eser") or not r.get("yer"):
            out.append(f"{defteri}: {i}. kayıtta 'eser' ya da 'yer' yok")
            continue
        ad = f"{r['eser']}, {r['yer']}"
        if not r.get("link"):
            out.append(f"{defteri}: {ad}: link yok")
        if not str(r.get("alinti") or "").strip():
            out.append(f"{defteri}: {ad}: dayanılan Arapça cümle (alinti) yok")
            continue
        kel = _nakil_kelimesi(str(r["alinti"]))
        nakil_yok = str(r.get("nakil", "")).strip().lower() in ("yok", "hayır", "hayir", "false", "no")
        if kel and not r.get("soyleyen") and not nakil_yok:
            out.append(f"nakil olabilir: {ad}: alıntıda «{kel}» geçiyor. Söz eserin yazarının değilse asıl "
                       f"söyleyeni 'soyleyen:' ile yazın ve {nerede} ona nispet edin; yazarınsa 'nakil: yok' yazın")
    return out


def _soyleyenler(r):
    """Kaydın söyleyenleri: "Mâlik; İbnü'l-Kāsım" ya da liste. Ayraçtaki açıklama ada katılmaz: üç imam (Ebû Hanîfe, Ebû Yûsuf, Muhammed)."""
    s = r.get("soyleyen") or ""
    s = re.sub(r"\([^()]*\)", "", "; ".join(map(str, s)) if isinstance(s, list) else str(s))
    return [x.strip() for x in s.split(";") if x.strip()]


# ---------------------------------------------------------------- dipnotta ve kutunun altında yazılan kaynaklar

def _kaynak_yazilari(k):
    """Kaynağın yazıldığı yerler, okuma sırasıyla: [(yeri, kaynak yazısı, çevresi)]. Notun çevresi çağrıldığı paragraf, madde, tablo
    satırı ya da kutudur; kutununkine onu tanıtan paragraf da girer. İki dilli kutunun kaynağı eserin kendisidir, sorulmaz."""
    from .kaynak import DIPNOT_CAGRI
    notu = lambda no: " ".join(x for tur, x in k.dipnotlar[no] if tur != "ar")  # noqa: E731
    gorulen, tanitan = {b.get("dipnot") for b in k.bloklar}, ""
    for b in k.bloklar:
        kutu = b["tur"] in ("kutu", "paralel")
        if b.get("kisim") == "acilis":
            continue
        if kutu:
            ic = [x for o in b["ogeler"] for x in ([o[1]] if isinstance(o[1], str) else o[1])]
            birimler = [" ".join(filter(None, [b.get("baslik"), b.get("tr_baslik"), *ic]))]
        elif b["tur"] == "tablo":
            birimler = [" ".join(r) for r in [b["baslik"], *b["satirlar"]]]
        else:
            birimler = b["ogeler"] if b["tur"] == "liste" else [b.get("metin") or ""]
        for m in birimler:
            cevre = f"{tanitan} {m}" if kutu else m
            for no in DIPNOT_CAGRI.findall(m):
                if no in k.dipnotlar:
                    gorulen.add(no)
                    yield f"[^{no}]", notu(no), cevre
            if b["tur"] == "kutu":
                yield f"satır {b['satir']}", b["kaynak"], cevre
        tanitan = b["metin"] if b["tur"] == "p" else "" if b["tur"] == "baslik" else tanitan
    for no in k.dipnotlar:
        if no not in gorulen:
            yield f"[^{no}]", notu(no), ""


@lru_cache(None)
def _ayni_ad(x, z):
    """Biri öbürünün kısa yazılışı mı: Mir'ât / Mir'âtü'l-cenân, Tebsıra / Tebsıratü'l-edille, Siyer / Siyeru a'lâmi'n-nübelâ"""
    a, b = sorted((anahtar(x, "")[0], anahtar(z, "")[0]), key=len)
    return bool(re.fullmatch(re.escape(a) + r"t?[uüiı]?(?:\w?–.*|\s.*)?", b))


def _anilan(a, eser, yazar):
    """Yazılan kaynak defterdeki bu eser mi? Yazarı da yazılmışsa o da tutmalı. Eseri okunamayan kaynak yazısında geçen adlardan
    bulunur: Müslim, "Îmân", 1 · Hatîb, II, 217"""
    if a.eser:
        return _ayni_ad(a.eser, eser) and (not (a.yazar and yazar) or _ayni_kisi(a.yazar, yazar))
    return any(_ayni_ad(x, eser) or _ayni_kisi(x, yazar) for x in re.split(r"[,.;:()]", a.yazi))


def _yazisi_tutar(a, r):
    """Kaydın yeri kitapta aynen yazılmış mı? Sayfası ve numarası okunmayan yerler için: Müslim, "Zikir", 72 · *Mecelle*, md. 60"""
    from .atif import AYRAC
    yazi = lambda x: re.sub(r"\W+", " ", f" {_tr(x)} ")  # noqa: E731
    return yazi(AYRAC.sub("", str(r["yer"]))) in yazi(a.yazi)


def _acik_yerler(a, aday):
    """Kaynağın bu kayıtlarda bulunmayan yerleri → ["I, 45", "s. 12–13", "nr. 8"]. Aralığın iki ucu da sorulur."""
    from .atif import yer_coz, yer_yaz
    from .mukabele import _icinde, _sayfada
    yerleri = [yer_coz(r["yer"]) for r in aday]
    sayfalar, numaralar = [(c, x) for c, x, _, _ in yerleri], [n for _, _, x, _ in yerleri for n in x]
    out = []
    for cilt, uclar in ((c, x) for c, araliklar in a.yerler for x in araliklar):
        yok = [str(n) for n in dict.fromkeys(uclar) if not _sayfada(cilt, n, sayfalar)]
        out += [yer_yaz(cilt, "–".join(yok))] if yok else []
    for uclar in a.numaralar:
        yok = [str(n) for n in dict.fromkeys(uclar) if not _icinde(n, numaralar)]
        out += ["nr. " + "–".join(yok)] if yok else []
    if (a.kalan or not (a.yerler or a.numaralar) and re.search(r"\d", a.yazi)) and not any(_yazisi_tutar(a, r) for r in aday):
        out.append(a.kalan or a.yazi.removeprefix(", ".join(filter(None, (a.yazar, a.eser)))).lstrip(" ,"))
    return out


def _ad_gecer(ad, yazar, metin):
    """Söyleyenin adı ya da son kelimesi metinde geçiyor mu? Son kelime yazarın adında da varsa yetmez: Takıyyüddîn es-Sübkî ile
    Tâceddîn es-Sübkî karışmasın."""
    ad = _tr(ad)
    return ad in metin or not _ayni_kisi(ad, yazar) and bool(re.search(rf"\b{re.escape(_kisi(ad)[-1])}", metin))


def anilanlari_denetle(k, yan, ana, izahtaki):
    """Dipnotta ve kutunun altında yazılan, iki defterde de (yan: denetim/ altındaki, ana: izahların) kaydı olmayan yerler; yan defterde
    söyleyeni yazılı olup anıldığı yerde adı geçmeyen sözler → [uyarı]. izahtaki: defteri yoksa izahlardaki atıflar"""
    from .atif import dipnot_coz, kaynak_adi
    from .mukabele import _yeri_tutar
    eserler, eksik, anildigi, onceki = {}, {}, {}, []
    for r in yan + ana:
        if r.get("eser") and r.get("yer"):
            eserler.setdefault((str(r["eser"]), str(r.get("yazar") or "")), []).append(r)
    kayitlari = lambda kaynaklar: [r for ad, rr in eserler.items() if any(_anilan(a, *ad) for a in kaynaklar) for r in rr]  # noqa: E731
    yazilar = [*_kaynak_yazilari(k), *((f"satır {satir}", f"*{eser}*, {yer}", ham) for _, satir, eser, yer, ham in izahtaki)]
    for nerede, yazi, cevre in yazilar:
        kaynaklar, metin = dipnot_coz(yazi), _tr(duz(f"{cevre} {yazi}", k))
        adli = [a for a in kaynaklar if a.yazar or a.eser] or onceki  # "a.g.e., I, 73" önceki notun eseridir
        for a in kaynaklar:
            aday = kayitlari([a])
            if not aday and not (a.yazar or a.eser):
                aday = kayitlari(adli)
            for r in aday:
                if _yeri_tutar(a, r["yer"]) if a.yerler or a.numaralar else _yazisi_tutar(a, r):
                    anildigi.setdefault(id(r), []).append((nerede, metin))
            if acik := _acik_yerler(a, aday):
                eksik.setdefault(kaynak_adi(a), []).append(f"{', '.join(acik)} ({nerede})")
        onceki = adli
    out = []
    if eksik:
        out.append(f"{YAN_DEFTER}: kitapta yazılan şu {sum(map(len, eksik.values()))} kaynağın kaydı yok; kaydı varsa eserin adı ya da yeri "
                   "başka yazılmıştır → " + "; ".join(", ".join(filter(None, (ad, *yerler))) for ad, yerler in eksik.items()))
    for r in yan:
        yerler = anildigi.get(id(r), [])
        for s in _soyleyenler(r):
            if yerler and not any(_ad_gecer(s, str(r.get("yazar") or ""), metin) for _, metin in yerler):
                out.append(f"{YAN_DEFTER}: '{r['eser']}, {r['yer']}' sözünün söyleyeni {s} diye kayıtlı, fakat anıldığı yerde "
                           f"({', '.join(dict.fromkeys(y for y, _ in yerler))}) bu ad geçmiyor: söz yanlış kişiye nispet edilmiş olabilir")
    return out


def denetle(k):
    """(kesin hatalar, uyarılar)"""
    hatalar, uyarilar = [], []
    at = atiflar(k)
    kayitlar = defter_oku(k, hatalar)
    from .mukabele import hatirlat
    uyarilar += hatirlat(k.klasor)
    bozuk = []  # okunamadığını hatirlat söyledi
    yan = defter_oku(Path(k.klasor) / YAN_DEFTER, bozuk)
    if yan or yan is not None and not bozuk:
        uyarilar += _kayit_denetle(yan, YAN_DEFTER, "kitapta") + anilanlari_denetle(k, yan, kayitlar or [], at if kayitlar is None else [])
    if kayitlar is None:
        if at and yan is None:
            uyarilar.append(f"izahlarda {len(at)} atıf var ama kaynak defteri ({DEFTER_ADI}) yok: her atfın dayandığı "
                            "Arapça cümleyi ve Şâmile linkini deftere yazın (bk. references/agir-metin.md)")
        return hatalar, uyarilar
    uyarilar += _kayit_denetle(kayitlar, DEFTER_ADI, "izahta")
    sozluk = {}
    for r in kayitlar:
        if r.get("eser") and r.get("yer"):
            sozluk.setdefault(anahtar(r["eser"], r["yer"]), r)
    kullanilan = set()
    for baslik, satir, eser, yer, ham in at:
        a = anahtar(eser, yer)
        r = sozluk.get(a)
        if r is None:
            hatalar.append(f"satır {satir} (izah: {baslik}): '(*{eser}*, {yer})' atfı kaynak defterinde yok")
            continue
        kullanilan.add(a)
        duz_metin = _tr(duz(ham, k))
        for s in _soyleyenler(r):
            if _tr(s) not in duz_metin:
                uyarilar.append(f"satır {satir} (izah: {baslik}): defterde '{eser}, {yer}' sözünün söyleyeni "
                                f"{s} diye kayıtlı, fakat paragrafta bu ad geçmiyor: söz yanlış kişiye nispet edilmiş olabilir")
    for a, r in sozluk.items():
        if a not in kullanilan:
            uyarilar.append(f"{DEFTER_ADI}: '{r['eser']}, {r['yer']}' kaydı izahlarda kullanılmıyor")
    return hatalar, uyarilar
