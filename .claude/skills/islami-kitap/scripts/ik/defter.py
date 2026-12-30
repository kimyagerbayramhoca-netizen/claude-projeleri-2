# -*- coding: utf-8 -*-
"""İzah denetimleri: kaynak defteri ve nakil uyarısı.

Kaynak defteri (kitap klasöründe `kaynak-defteri.yaml`): izahlardaki her atfın — `(*Eser*, cilt, sayfa)` ya da
`(Yazar, *Eser*, cilt, sayfa)` — dayandığı Arapça cümleyi ve Şâmile linkini kayda geçirir:

    kayitlar:
      - eser: "Tabakâtü'ş-Şâfiiyye"
        yer: "VI, 253–256"
        yazar: Tâceddîn es-Sübkî
        link: [https://shamela.ws/book/6739/2176, https://shamela.ws/book/6739/2179]
        alinti: "وكتب إلي مرة الحافظ عفيف الدين المطري … فكتب إلي الجواب بما نصه …"
        soyleyen: Takıyyüddîn es-Sübkî   # söz eserin yazarına değil başkasına aitse; izahta bu adla geçmeli
        # nakil: yok                      # alıntıda nakil kelimesi var ama söz yazarın kendisininse

Denetimler:
  - defter varken izahtaki bir atfın kaydı yoksa: kesin hata
  - izahlarda atıf var, defter yoksa: uyarı
  - kayıtta link ya da alıntı eksikse, kayıt hiç kullanılmıyorsa: uyarı
  - alıntıda nakil kelimesi (قال، حكى، نقل، سمعت، روى، كتب إلي…) var ama `soyleyen` ya da `nakil: yok` yoksa: uyarı
  - `soyleyen` yazılıysa ama atfın geçtiği paragrafta bu ad yoksa: uyarı (söz yazara nispet edilmiş olabilir)
  - alıntı linkindeki sayfayla karşılaştırılmamışsa ya da indirilmiş sayfaya uymuyorsa: uyarı (ik/mukabele.py)

Kaynakça: kitapta cilt, sayfa ya da hadis numarasıyla atıf yapılan bir eser "# Kaynakça" bölümünde yoksa uyarı
(`kaynakca_denetle`; defter olmasa da çalışır).
"""
import re
from pathlib import Path

from .satir import duz

DEFTER_ADI = "kaynak-defteri.yaml"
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


def denetle(k):
    """(kesin hatalar, uyarılar)"""
    hatalar, uyarilar = [], []
    at = atiflar(k)
    kayitlar = defter_oku(k, hatalar)
    from .mukabele import hatirlat
    uyarilar += hatirlat(k.klasor)
    if kayitlar is None:
        if at:
            uyarilar.append(f"izahlarda {len(at)} atıf var ama kaynak defteri ({DEFTER_ADI}) yok: her atfın dayandığı "
                            "Arapça cümleyi ve Şâmile linkini deftere yazın (bk. references/agir-metin.md)")
        return hatalar, uyarilar
    sozluk = {}
    for i, r in enumerate(kayitlar, 1):
        if not r.get("eser") or not r.get("yer"):
            uyarilar.append(f"{DEFTER_ADI}: {i}. kayıtta 'eser' ya da 'yer' yok")
            continue
        sozluk.setdefault(anahtar(r["eser"], r["yer"]), r)
        ad = f"{r['eser']}, {r['yer']}"
        if not r.get("link"):
            uyarilar.append(f"{DEFTER_ADI}: {ad}: link yok")
        if not str(r.get("alinti") or "").strip():
            uyarilar.append(f"{DEFTER_ADI}: {ad}: dayanılan Arapça cümle (alinti) yok")
            continue
        kel = _nakil_kelimesi(str(r["alinti"]))
        nakil_yok = str(r.get("nakil", "")).strip().lower() in ("yok", "hayır", "hayir", "false", "no")
        if kel and not r.get("soyleyen") and not nakil_yok:
            uyarilar.append(f"nakil olabilir: {ad}: alıntıda «{kel}» geçiyor. Söz eserin yazarının değilse asıl "
                            "söyleyeni 'soyleyen:' ile yazın ve izahta ona nispet edin; yazarınsa 'nakil: yok' yazın")
    kullanilan = set()
    for baslik, satir, eser, yer, ham in at:
        a = anahtar(eser, yer)
        r = sozluk.get(a)
        if r is None:
            hatalar.append(f"satır {satir} (izah: {baslik}): '(*{eser}*, {yer})' atfı kaynak defterinde yok")
            continue
        kullanilan.add(a)
        soyleyenler = r.get("soyleyen") or []
        if isinstance(soyleyenler, str):
            soyleyenler = [s for s in re.split(r"\s*;\s*", soyleyenler) if s]
        duz_metin = _tr(duz(ham, k))
        for s in soyleyenler:
            if _tr(s) not in duz_metin:
                uyarilar.append(f"satır {satir} (izah: {baslik}): defterde '{eser}, {yer}' sözünün söyleyeni "
                                f"{s} diye kayıtlı, fakat paragrafta bu ad geçmiyor: söz yanlış kişiye nispet edilmiş olabilir")
    for a, r in sozluk.items():
        if a not in kullanilan:
            uyarilar.append(f"{DEFTER_ADI}: '{r['eser']}, {r['yer']}' kaydı izahlarda kullanılmıyor")
    return hatalar, uyarilar
