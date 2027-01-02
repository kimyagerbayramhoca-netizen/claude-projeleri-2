# -*- coding: utf-8 -*-
"""Ara sözün çizgisi satır başında ya da sonunda yalnız kalmıyor mu; iç tırnak doğru yana bakıyor mu; kısaltma sayısından, tamlama eki kelimesinden ayrılmıyor mu?"""
import re
import sys
from pathlib import Path

import pytest

SKILL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SKILL / "scripts"))
from ik.satir import arasoz_bagla, cozumle, izafet_bagla, kisaltma_bagla, tipografi, tire_bagla  # noqa: E402

B, K = "\u00a0", "\u2060"  # bölünmez boşluk, kelime birleştirici
AR = ("وَلَمْ يَكُنْ النَّبِيُّ - عَلَيْهِ السَّلَامُ - يُكَلِّفُهُنَّ الْحُضُورَ لِذَلِكَ، وَقَدْ كَانَ أَزْوَاجُ النَّبِيِّ - صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ - "
      "يَسْأَلْنَهُ، قَالَ أَبُو بَكْرٍ - رَحِمَهُ اللَّهُ -: فَدَلَّ عَلَى لُزُومِ الْعَمَلِ بِأَخْبَارِ الْآحَادِ")
TR = "Bundaki mânâ —Allah daha iyi bilir— ancak uyarılan şeye muhalefet etmekten sakınmalarıdır —mânâsı “sakınsınlar diye”dir— ve bu böyledir."


@pytest.mark.parametrize("ham, bagli", [
    ("النَّبِيُّ - عَلَيْهِ السَّلَامُ - قَالَ", f"النَّبِيُّ -{K}{B}عَلَيْهِ السَّلَامُ{B}- قَالَ"),
    ("اللَّهِ - صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ -.", f"اللَّهِ -{K}{B}صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ{B}-."),
    ("لمعاذ - رضي الله عنه - حين", f"لمعاذ -{K}{B}رضي الله عنه{B}- حين"),
    ("بقول المنادي - وهو واحد - لما كان", f"بقول المنادي -{K}{B}وهو واحد{B}- لما كان"),
    ("علة - إذا جاء خبره", "علة - إذا جاء خبره"),  # tek çizgi: iki yanı da ayrılabilir
    ("بمخبره - فإنه نحو ما روي عن النبي - عليه السلام - أنه", f"بمخبره - فإنه نحو ما روي عن النبي -{K}{B}عليه السلام{B}- أنه"),
    ("بصدقه - قال النبي - عليه السلام - أنه", f"بصدقه - قال النبي -{K}{B}عليه السلام{B}- أنه"),
])
def test_arapca_ara_soz_cizgisine_baglanir(ham, bagli):
    assert arasoz_bagla(ham) == bagli
    assert arasoz_bagla(bagli) == bagli


def _tr(metin):
    return "".join(p.get("s", "") for p in tire_bagla(cozumle(metin)))


def test_turkce_tire_bitisik_kelimeye_baglanir():
    assert _tr("Cevap —başarı Allah'tandır— şudur:") == f"Cevap —{K}başarı Allah’tandır{K}— şudur:"
    assert _tr("Resûl —*Kitâb*'a göre—, gelir.") == f"Resûl —{K}Kitâb’a göre{K}—, gelir."
    assert _tr("(—Allah bilir *Bahr*—)") == f"(—{K}Allah bilir Bahr{K}—)"
    for ayri in ("Haber — ki tek kişidir — gelir.", "—", "Buhârî, 1–3"):  # boşluklu tire, boş tablo hücresi, aralık
        assert _tr(ayri) == ayri


def test_ic_tirnak_acilisa_bakar():
    assert tipografi("\"'O, bir kulaktır' diyorlar.\"") == "“‘O, bir kulaktır’ diyorlar.”"
    assert tipografi("\"Hani 'onu gizlemeyeceksiniz' diye söz almıştı\"") == "“Hani ‘onu gizlemeyeceksiniz’ diye söz almıştı”"
    assert tipografi("Kur'ân'ın \"Şifâ'sı\"") == "Kur’ân’ın “Şifâ’sı”"


def _satirlar(ar, tr):
    """Metinleri farklı enlerde dizer; satırların düz metnini verir."""
    from weasyprint import HTML
    amiri = (SKILL / "assets" / "fonts" / "Amiri-Regular.ttf").as_uri()
    bicim = (f"@font-face{{font-family:Am;src:url({amiri})}} @page{{size:20cm 900cm}} p{{text-align:justify;font-size:16px}}"
             "p.ar{direction:rtl;font-family:Am;font-size:24px}")
    govde = "".join(f'<p class="ar" style="width:{en}px">{ar}</p><p style="width:{en}px">{tr}</p>' for en in range(260, 520, 4))
    belge = HTML(string=f'<html lang="tr"><style>{bicim}</style>{govde}').render()

    def yazi(k):
        return getattr(k, "text", None) or "".join(yazi(c) for c in getattr(k, "children", ()))

    def gez(k):
        if type(k).__name__ == "LineBox":
            yield yazi(k).strip()
        else:
            for c in getattr(k, "children", ()):
                yield from gez(c)
    return [x for s in belge.pages for x in gez(s._page_box)]


def test_dizilince_cizgi_yalniz_kalmaz():
    dua = "(?:عَلَيْهِ|صَلَّى|رَحِمَهُ)"

    def acikta(satirlar):  # satır sonunda açılış ya da satır başında kapanış çizgisi
        ar = tr = 0
        for s, sonraki in zip(satirlar, satirlar[1:] + [""]):
            if re.search("[\u0621-\u064a]", s):
                ar += bool(s.endswith("-") and re.match(dua, sonraki) or re.match(rf"-(?![\s{K}]*{dua})", s))
            else:
                tr += bool(re.search(r"(?:^|\s)—$", s) or re.match(r"—(?:[\s,.]|$)", s))
        return ar, tr

    eski, yeni = _satirlar(AR, TR), _satirlar(arasoz_bagla(AR), "".join(p["s"] for p in tire_bagla(cozumle(TR))))
    assert min(acikta(eski)) > 0  # kural olmasa açıkta kalırdı
    assert acikta(yeni) == (0, 0)


KISALTMA = ("Haber iki yoldan gelir (Gazâlî, *el-Mustasfâ*, s. 122); Ömer (ö. 23/644) sebebini kendisi söyler [Müslim, no. 2154; "
            "Buhârî, no. 6245]. Asıl nüshada kelime başkadır (III, 104, dn. 4).")


def _kisa(metin, bagla=True):
    parcalar = cozumle(metin)
    return "".join(p.get("s", "") for p in (kisaltma_bagla(parcalar) if bagla else parcalar))


def test_kisaltma_sayisina_baglanir():
    assert _kisa("(*Usûl*, s. 122), [Müslim, no. 5], (ö. 43/663), dn. 4") == f"(Usûl, s.{B}122), [Müslim, no.{B}5], (ö.{B}43/663), dn.{B}4"
    for ayri in ("Bu bir iştir. 5 kişi geldi", "dersler. 5", "s. III", "b. Kays", f"s.{B}122"):  # cümle sonu, Roma rakamı, ad
        assert _kisa(ayri) == ayri


def test_dizilince_kisaltma_satir_sonunda_kalmaz():
    def acikta(satirlar):
        return sum(bool(re.search(r"(?:^|[\s(\[])(?:s|no|ö|dn)\.$", s)) for s in satirlar)

    assert acikta(_satirlar(AR, _kisa(KISALTMA, bagla=False))) > 0  # kural olmasa ayrılırdı
    assert acikta(_satirlar(AR, _kisa(KISALTMA))) == 0


IZAFET = ("Ömer onun haberini haber-i vâhid olduğu için değil, farz-ı kifâye ve ehl-i kitap hakkındaki *haber-i meşhur* ile "
          "Hasan-ı Basrî'nin sözüne göre, sebeb-i nüzûl ve umûm-ı belvâ sebebiyle reddetmiştir.")


def _izafet(metin, bagla=True):
    parcalar = cozumle(metin)
    return "".join(p.get("s", "") for p in (izafet_bagla(parcalar) if bagla else parcalar))


def test_tamlama_eki_kelimesine_baglanir():
    assert _izafet("haber-i vâhid, *farz-ı kifâye*, Kāmûsü'l-muhît") == f"haber-{K}i vâhid, farz-{K}ı kifâye, Kāmûsü’l-muhît"
    assert _izafet("mânâ-yı Arabî, HABER-İ VÂHİD, hüsn-ü zan") == f"mânâ-{K}yı Arabî, HABER-{K}İ VÂHİD, hüsn-{K}ü zan"
    for ayri in ("el-İhkâm", "fi'l-usûl", "Ebû Bekir el-Cessâs", "er-Risâle", "1-i", f"haber-{K}i vâhid"):  # belirleme takısı, sayı
        assert _izafet(ayri) == ayri.replace("'", "’")


def test_dizilince_tamlama_eki_satir_basinda_kalmaz():
    def acikta(satirlar):
        return sum(bool(re.search(r"\w-$", s) and re.match(r"y?[iıuü]\b", sonraki)) for s, sonraki in zip(satirlar, satirlar[1:]))

    assert acikta(_satirlar(AR, _izafet(IZAFET, bagla=False))) > 0  # kural olmasa ayrılırdı
    assert acikta(_satirlar(AR, _izafet(IZAFET))) == 0
