# -*- coding: utf-8 -*-
"""Mukabele: bozulmuş alıntı, yanlış yer, muhakkik dipnotu ve ölü bağlantı yakalanıyor mu; bakılamayan sayfa geçti sayılmıyor mu?

Çalıştırma (depo kökünden): python3 -m pytest -q .claude/skills/islami-kitap/tests/test_mukabele.py
Ağ kullanılmaz: sayfalar burada kurulur, site isteği (samile._istek) sahtesiyle değiştirilir. Sayfa metinleri uydurmadır.
"""
import ssl
import subprocess
import sys
import unicodedata
import urllib.error
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import kitap as komut  # noqa: E402
from ik import atif, esle, kaynak, mukabele, samile, veri  # noqa: E402

AD = "https://shamela.ws/book/"


def sayfa_html(no, govde, hamis="", cilt=1, basili=None, eser="الملل والنحل"):
    """Sitenin sayfa düzeni: her paragrafın sonunda kopyalama düğmesi, <hr>'dan sonra muhakkikin dipnotu."""
    dugme = '<a href="#p1" class="btn_tag btn btn-sm" aria-label="نسخ الفقرة ورابطها"><span class="fa fa-copy"></span></a>'
    p = "".join(f'<p><span class="anchor" id="p1"></span>{x}{dugme}</p>' for x in govde.split("\n"))
    alt = f'<hr/><p class="hamesh">{hamis}{dugme}</p>' if hamis else ""
    yer = (f"ج{cilt} - " if cilt else "") + (f"ص{basili} - " if basili else "")
    return (f"<html><head><title>{yer}كتاب {eser} - المقدمة الأولى - المكتبة الشاملة</title></head><body><nav>الملل</nav>"
            f'<div class="nass" data-page-id="{no}" data-page-num="{basili}"> {p}{alt} </div> <div id="appended_pages"></div></body></html>')


SAYFALAR = {  # (kitap, sayfa): HTML
    (7, 5): sayfa_html(5, "وهذا كلام في المجلد الأول", basili=5),
    (7, 10): sayfa_html(10, "[المقدمة]\nقَالَ المصنف: وَالْمَذْهَبُ لغةً الطَّرِيقُ، ثم صار﵀ حقيقةً عرفيةً(١) فيما ذهب إليه إمامٌ من الأئمة{قل هو الله أحد} [الإخلاص: ١]"
                            " من الأحكام. قال ﷺ: «ستفترق أمتي على ٧٣ فرقة»٢ والمسألة الأولى في العدد",
                       "(١) قال المحقق: العرف ما استقر في النفوس بشهادة العقول", basili=12),
    (7, 11): sayfa_html(11, "الذي ذكرناه آنفا. وهذه القاعدة أربع ⦗١٤⦘ والفرع الثاني في الصفات والأسماء", basili=13),
    (7, 12): sayfa_html(12, "ثم الكلام في الإرادة والقدرة", cilt=2, basili=5),
    (7, 13): sayfa_html(13, "هذا الكلام في في الإرادة", cilt=2, basili=6),
    (7, 20): sayfa_html(20, "قالوا ولا يجوز بيع الكلب عند جمهور العلماء إلا لضرورة. قال وليس(٣) الاسم من المسمى في شيء. ألا ترى أنه\nوما (ذكره القوم) بالمشاهدة [إلا قليلا]", basili=20),
    (7, 21): sayfa_html(21, "والتواتر [١٢٣/ب] فكان حجة عند الكل (سنة: ٥٠٠) وقد كَذَّبَ الراوي في خبره وكان لهم ٧٢ بابا ثم ٧٣ مسألة", basili=21),
    (7, 22): sayfa_html(22, "ثم قال أصل الدين التوحيد عند القوم ⦗٢٣⦘ وقد ذكرنا أن أصل الدين التوحيد عند القوم", basili=22),
    (7, 24): sayfa_html(24, "", basili=24),
    (7, 25): sayfa_html(25, "قالوا العلم نور القلب. وهذا علم نور القلب\nفي الاولى بيان. في الأولى بيان\nستفترق أمتي على ٧٢ فرقة\nستفترق أمتي على ٧٣ فرقة\n"
                            "قال الخصم لا. ثم الأصل الإباحة\nوالخبر حجة عندنا ما لم يعارضه قياس", basili=25),
    (8, 3): sayfa_html(3, "٤٦٧٦ - حدثنا موسى(١) قال الإيمان بضع وسبعون\n٤٦٨٢ - حدثنا أحمد قال أكمل المؤمنين إيمانا أحسنهم خلقا", cilt=None, basili=219, eser="سنن أبي داود"),
    (8, 4): sayfa_html(4, "١ - (٨) حدثني زهير قال أن تؤمن بالله وملائكته", basili=36, eser="سنن أبي داود"),
    (8, 6): sayfa_html(6, "وهذا كلام الشارح في معنى الخبر", cilt=None, eser="سنن أبي داود"),
}


@pytest.fixture
def site(monkeypatch):
    """Sahte site: istekleri sayar; cevaplar SAYFALAR'dan ya da verilen kodlardan gelir."""
    istekler, kodlar = [], {}

    def istek(url):
        istekler.append(url)
        if kodlar.get(url):
            return kodlar[url].pop(0) if isinstance(kodlar[url], list) else kodlar[url]
        a = samile.adres(url)
        return (200, SAYFALAR[a], None) if a in SAYFALAR else (404, "", None)
    monkeypatch.setattr(samile, "_istek", istek)
    monkeypatch.setattr(samile, "ARALIK", 0)
    monkeypatch.setattr(samile, "BEKLE", (0, 0))
    istek.istekler, istek.kodlar = istekler, kodlar
    return istek


def dene(klasor, alinti, yer="I, 12", link=("7/10",), **alan):
    r = {"eser": "Sünen" if link[0][0] == "8" else "el-Milel", "yazar": "Şehristânî", "yer": yer, "link": [AD + x for x in link], "alinti": alinti, **alan}
    s = mukabele.kayit_dene(r, samile.Depo(klasor))
    return s.durum, " / ".join(b[1] for b in s.bulgular), s


# ---------------------------------------------------------------- alıntının metni

UYAN = [  # (alıntı, yer, bağlantılar)
    ("والمذهب لغة الطريق، ثم صار رحمه الله حقيقة عرفية فيما ذهب إليه إمام من الأئمة", "I, 12", ["7/10"]),  # hareke, dipnot rakamı, bitişik ﵀
    ("وَالْمَذْهَبُ لُغَةً الطَّرِيقُ … من الأئمة قل هو الله أحد من الأحكام", "I, 12", ["7/10"]),            # âyetin yeri alıntıda yok
    ("إمام من الأئمة {قل هو الله أحد} [الإخلاص: 1] من الأحكام", "I, 12", ["7/10"]),
    ("قال صلى الله عليه وسلم: ستفترق أمتي على 73 فرقة", "I, 12", ["7/10"]),
    ("المذهب لغة [neşirde böyle; bağlama göre: في اللغة] الطريق", "I, 12", ["7/10"]),                       # baştaki و düşebilir, Türkçe not sayılmaz
    ("والمذهب لغة الطريق (s. 12) ثم صار ﵀ [12: satır başı] حقيقة عرفية", "I, 12", ["7/10"]),
    ("والتواتر فكان حجة عند الكل", "I, 21", ["7/21"]),                                                        # varak işareti sayılmaz
    ("وقد ذكرنا أن أصل الدين التوحيد عند القوم", "I, 23", ["7/22"]),
    ("أصل الدين التوحيد عند القوم", "I, 23", ["7/22"]),                                                       # iki yerde geçiyor: kaydın sayfasındaki sayılır
    ("أصل الدين التوحيد عند القوم", "I, 22", ["7/22"]),
    ("في العدد الذي ذكرناه آنفا", "I, 12–13", ["7/11", "7/10"]),                                              # bağlantılar ters sırada
    ("في العدد الذي ذكرناه آنفا", "I, 12–13", ["7/10, " + AD + "7/11"]),                                      # tek dizede iki bağlantı
    ("ولا يجوز بيع الكلب عند جمهور العلماء إلا لضرورة", "I, 20", ["7/20"]),
    ("ثم الکلام فی الإرادۃ", "II, 5", ["7/12"]),                                                              # Fars klavyesiyle yazılmış ک، ی، ۃ
    ("وَالْمَذْهَبُ لُغَةً الطَّرِيقْ", "I, 12", ["7/10"]),                                                       # vakıf cezmi hareke farkı değildir
    ("علم نور القلب", "I, 25", ["7/25"]), ("في الأولى بيان", "I, 25", ["7/25"]),                              # iki yerde geçiyor: tam kelimeyle ve
    ("ستفترق أمتي على 73 فرقة", "I, 25", ["7/25"]),                                                          # aynı yazımla, aynı sayıyla geçen seçilir
    ("ثم الأصل الإباحة", "I, 25", ["7/25"]),                                                                  # öndeki «لا» başka cümlenin
]


@pytest.mark.parametrize("alinti, yer, link", UYAN)
def test_ayni_metin_gecer(tmp_path, site, alinti, yer, link):
    durum, bulgu, _ = dene(tmp_path, alinti, yer, link)
    assert (durum, bulgu) == ("✓", "")


@pytest.mark.parametrize("alinti, yer, link, isaret, soz", [
    ("والمذهب لغة السبيل ثم صار حقيقة", "I, 12", "7/10", "✗", "alıntıda «السبيل», sayfada «الطَّرِيقُ»"),
    ("والمذهب لغة الطريق فيما ذهب إليه إمام من الأئمة", "I, 12", "7/10", "✗", "sayfadaki «ثم صار"),  # "…" konmadan atlanmış
    ("العرف ما استقر في النفوس", "I, 12", "7/10", "✗", "muhakkikin dipnotunda"),
    ("ولا يخفى أن الصلاة والزكاة واجبتان", "I, 12", "7/10", "✗", "benzeri de yok"),
    ("ستفترق أمتي على 72 فرقة", "I, 12", "7/10", "✗", "alıntıdaki sayı sayfanın bu yerinde yok: 72 (sayfada 73)"),
    ("ستفترق أمتي على 1 فرقة", "I, 12", "7/10", "✗", "alıntıdaki sayı sayfanın bu yerinde yok: 1 (sayfada 73)"),   # 1 sayfada var, ama dipnot rakamı
    ("ستفترق أمتي على فرقة", "I, 12", "7/10", "?", "sayfadaki sayı alıntıda yok: 73"),
    ("وكان لهم 73 بابا ثم 72 مسألة", "I, 21", "7/21", "✗", "bu yerinde yok: 73, 72 (sayfada 72, 73)"),
    ("حجة عند الكل وقد كذب الراوي", "I, 21", "7/21", "✗", "sayfadaki «سنة» alıntıda yok"),                    # sûre adı değil: âyet yeri sayılmaz
    ("في العدد الذي ذكرناه آنفا", "I, 12", "7/10", "✗", "söz sonraki sayfaya taşıyor ya da orada: I, 13"),
    ("ثم صار حقيقة عرفية", "I, 12", "7/10", "?", "saygı ifadesi farkı: sayfadaki «﵀» alıntıda yok"),
    ("إليه إمام رحمه الله من الأئمة", "I, 12", "7/10", "?", "saygı ifadesi farkı: alıntıdaki «رحمه الله» sayfada yok"),
    ("قال عليه السلام ستفترق أمتي", "I, 12", "7/10", "?", "saygı ifadesi farkı: alıntıda «عليه السلام», sayfada «ﷺ»"),
    ("ثم صار حقيقة عرفية فيما ذهب اليه إمام", "I, 12", "7/10", "?", "yazım farkı: alıntıda «اليه», sayfada «إليه»"),  # saygı farkıyla birlikte
    ("ثم صار حقيقة عرفية فيما ذهب إليه أحد", "I, 12", "7/10", "✗", "alıntıda «أحد», sayfada «إمامٌ»"),
    ("الكلام في الإرادة", "II, 6", "7/13", "?", "sayfada art arda iki kez yazılmış, alıntıda bir kez: «في»"),
    ("ثم الكلام في في الإرادة", "II, 5", "7/12", "✗", "alıntıdaki «في» sayfada yok"),                         # yineleme alıntıdaysa hata
    ("والمسئلة الاولى في العدد", "I, 12", "7/10", "?", "yazım farkı"),
    ("والمسلة الأولى في العدد", "I, 12", "7/10", "✗", "alıntıda «والمسلة», sayfada «والمسألة»"),                # hemze hiç yoksa yazım farkı değildir
    ("قال ستفترق أمتي على", "I, 12", "7/10", "?", "saygı ifadesi farkı: sayfadaki «ﷺ» alıntıda yok"),            # sayfada daha önce de «قال» var
    ("والمذهب لغة السبيل كذا", "I, 12", "7/10", "✗", "sayfada aynen yok: alıntıda «السبيل كذا», sayfada «الطَّرِيقُ ثم»"),  # yarısı tutuyor
    ("وَالْمَذْهَبُ لُغَةًالطَّرِيقَ", "I, 12", "7/10", "?", "hareke farkı"),
    ("والمذهب لغة الطري", "I, 12", "7/10", "?", "kelimenin ortasından kesiliyor; sayfada «الطَّرِيقُ»"),
    ("في العدد الذي ذكرناه آنفا", "I, 13", "7/11", "✗", "söz önceki sayfaya taşıyor ya da orada: I, 12"),
    ("وَالْمَذْهَبُ لُغَةً الطَّرِيقَ ثم صار", "I, 12", "7/10", "?", "hareke farkı: alıntıda «الطَّرِيقَ», sayfada «الطَّرِيقُ»"),
    ("وقد كَذَبَ الراوي في خبره", "I, 21", "7/21", "?", "hareke farkı: alıntıda «كَذَبَ», sayfada «كَذَّبَ»"),       # yalnız şedde
    ("مذهب لغة الطريق", "I, 12", "7/10", "?", "kelimenin ortasından kesiliyor; sayfada «وَالْمَذْهَبُ»"),
    ("يجوز بيع الكلب عند جمهور العلماء إلا لضرورة", "I, 20", "7/20", "?", "sözün hemen önünde «ولا» var"),
    ("لا يجوز بيع الكلب عند جمهور العلماء", "I, 20", "7/20", "?", "söz «إلا لضرورة» diye sürüyor"),
    ("قالوا … يجوز بيع الكلب عند جمهور العلماء إلا لضرورة", "I, 20", "7/20", "?", "2. parça: sözün hemen önünde «ولا» var"),
    ("الاسم من المسمى في شيء", "I, 20", "7/20", "?", "sözün hemen önünde «وليس» var"),                        # arada yalnız dipnot rakamı var
    ("والخبر حجة عندنا", "I, 25", "7/25", "?", "söz «ما لم يعارضه» diye sürüyor"),
    ("ذكره القوم بالمشاهدة", "I, 20", "7/20", "?", "sözün hemen önünde «وما» var / söz «إلا قليلا» diye sürüyor"),    # arada yalnız ayraç var
    ("والمذهب … من الأئمة", "I, 12", "7/10", "?", "yerini göstermeyecek kadar kısa: en uzun parçası 2 kelime"),
    ("والمذهب لغة الطريق … إمام من الأئمة", "I, 12", "7/10", "?", "yerini göstermeyecek kadar kısa: en uzun parçası 3 kelime"),
    ("والمذهب لغة الطريق ثم صار ﵀ … في العدد", "I, 12", "7/10", "?", "2. parça: «في العدد» iki kelimeyi geçmiyor, alıntının öbür parçalarından ayrı cümlede"),
    ("والمذهب لغة الطريق ثم صار ﵀ عز وجل", "I, 12", "7/10", "?", "saygı ifadesi farkı: alıntıdaki «عز وجل» sayfada yok"),
    ("ثم الكلام في الإرادة والقدرة سبحانه وتعالى عز وجل", "II, 5", "7/12", "?", "saygı ifadesi farkı: alıntıdaki «سبحانه وتعالى عز وجل» sayfada yok"),  # sayfanın sonunda
])
def test_uymayan_yakalanir(tmp_path, site, alinti, yer, link, isaret, soz):
    durum, bulgu, _ = dene(tmp_path, alinti, yer, [link])
    assert durum == isaret and soz in bulgu, bulgu


@pytest.mark.parametrize("saygi", sorted({x for c, x in esle.ACILIM.items() if c != "\uFDFD"} | {x[2] for x in veri.SAYGI.values()} | {
    "رحمة الله عليه", "رضوان الله عليهم", "رضى الله تعالى عنه", "صلى الله عليه وعلى آله وسلم", "كرم الله وجهه", "سبحانه", "تعالى", "جل جلاله", "﵅", "﵎"}))
def test_saygi_ifadesi_dusunce_ipucu_kelime_dusunce_hata(tmp_path, site, monkeypatch, saygi):
    monkeypatch.setitem(SAYFALAR, (9, 1), sayfa_html(1, f"وقال أبو حنيفة {saygi} لا يقبل ذلك في الحدود", basili=1))
    durum, bulgu, _ = dene(tmp_path, "وقال أبو حنيفة لا يقبل ذلك في الحدود", "I, 1", ["9/1"])
    assert durum == "?" and bulgu.startswith("saygı ifadesi farkı: sayfadaki «")
    assert dene(tmp_path, "وقال أبو حنيفة يقبل ذلك في الحدود", "I, 1", ["9/1"])[0] == "✗"


@pytest.mark.parametrize("onu, ardi", [("لئلا", ""), ("كيلا", ""), ("بغير", ""), ("بدون", ""), ("ليسا", ""), ("لستم", ""), ("فهل", ""), ("أفلا", ""), ("وكأنه", ""), ("أليس", ""),
                                       ("ليس ﵀", ""), ("الا", ""), ("", "، إلا للضرورة"), ("", ". إلا للضرورة"), ("", " الا للضرورة"), ("", "، ولكن بشروط"), ("", " دون غيره"),
                                       ("", " إن كان محتاجا"), ("", " إن لم يجد"), ("", " بخلاف الهر"), ("", " عدا الهر"), ("", " متى احتاج"), ("", " لولا الضرورة"),
                                       ("", " ما دام حيا"), ("", " عند قوم"), ("", " رحمه الله إلا للضرورة"), ("", " إلا: للضرورة"), ("", " ان شاء الله")])
def test_sozun_iki_ucu_sorulur(tmp_path, site, monkeypatch, onu, ardi):
    monkeypatch.setitem(SAYFALAR, (9, 1), sayfa_html(1, f"قالوا {onu} يجوز بيع الكلب المعلم{ardi} وقال غيرهم", basili=1))
    durum, bulgu, _ = dene(tmp_path, "يجوز بيع الكلب المعلم", "I, 1", ["9/1"])
    assert durum == "?" and ("sözün hemen önünde «" in bulgu) == bool(onu) and ("» diye sürüyor" in bulgu) == bool(ardi), bulgu


@pytest.mark.parametrize("onu, ardi", [("لا.", ""), ("وقيل.", ""), ("أولا", ""), ("ثقيل", ""), ("حال", ""), ("", ". ولكن بشروط"), ("", ": إذا احتاج"), ("", " ألا ترى"), ("", " إن الله أعلم"), ("", "، ثم قال")])
def test_anlami_degistirmeyen_uc_sorulmaz(tmp_path, site, monkeypatch, onu, ardi):
    monkeypatch.setitem(SAYFALAR, (9, 1), sayfa_html(1, f"قالوا {onu} يجوز بيع الكلب المعلم{ardi} وقال غيرهم", basili=1))
    assert dene(tmp_path, "يجوز بيع الكلب المعلم", "I, 1", ["9/1"])[:2] == ("✓", "")


def test_baskasindan_nakil_soyleyeni_yazilmamissa_sorulur(tmp_path, site, monkeypatch):
    monkeypatch.setitem(SAYFALAR, (9, 1), sayfa_html(1, "قال وقيل: يجوز بيع الكلب المعلم عندهم", basili=1))
    durum, bulgu, _ = dene(tmp_path, "يجوز بيع الكلب المعلم عندهم", "I, 1", ["9/1"])
    assert (durum, bulgu) == ("?", "sözün hemen önünde «وقيل» var")
    assert dene(tmp_path, "يجوز بيع الكلب المعلم عندهم", "I, 1", ["9/1"], soyleyen="bazı âlimler")[0] == "✓"
    monkeypatch.setitem(SAYFALAR, (9, 2), sayfa_html(2, "قال ولا يجوز بيع الكلب المعلم عندهم", basili=2))  # söyleyeni yazmak olumsuzluğu açıklamaz
    assert dene(tmp_path, "يجوز بيع الكلب المعلم عندهم", "I, 2", ["9/2"], soyleyen="bazı âlimler")[:2] == ("?", "sözün hemen önünde «ولا» var")


def test_sayfa_sinirindaki_soz_icin_komsu_sayfaya_bakilir(tmp_path, site, monkeypatch):
    """Sözün önündeki «لا» önceki sayfanın sonunda, «إلا» sonraki sayfanın başında olabilir."""
    for no, govde in ((1, "والمختار أنه لا"), (2, "يجوز بيع الكلب المعلم"), (3, "إلا لضرورة عندهم")):
        monkeypatch.setitem(SAYFALAR, (9, no), sayfa_html(no, govde, basili=no))
    soz, onde, ardinda = "يجوز بيع الكلب المعلم", "sözün hemen önünde «لا» var", "söz «إلا لضرورة عندهم» diye sürüyor"
    assert dene(tmp_path, soz, "I, 2", ["9/2"])[:2] == ("?", f"{onde} (önceki sayfanın sonunda) / {ardinda} (sonraki sayfada)")
    assert dene(tmp_path, soz, "I, 2", ["9/2", "9/3"])[1] == f"{onde} (önceki sayfanın sonunda) / {ardinda}"  # sayfa bağlıysa oradan okunur
    assert dene(tmp_path, "لا " + soz + " إلا لضرورة", "I, 1–3", ["9/1", "9/2", "9/3"])[0] == "✓"
    monkeypatch.setitem(SAYFALAR, (9, 5), sayfa_html(5, "والخبر حجة عند القوم كلهم", basili=5))  # bağlı sayfaların arasında kalan 3. sayfaya da bakılır
    assert dene(tmp_path, f"لا {soz} … والخبر حجة عند القوم", "I, 1–5", ["9/1", "9/2", "9/5"])[:2] == ("?", f"1. parça: {ardinda} (sonraki sayfada)")
    monkeypatch.delitem(SAYFALAR, (9, 1))  # öyle bir sayfa yok: kitap burada başlıyor
    assert dene(tmp_path / "yeni", soz, "I, 2", ["9/2"])[1] == f"{ardinda} (sonraki sayfada)"
    site.kodlar[AD + "9/1"] = (503, "", None)
    durum, bulgu, _ = dene(tmp_path / "yeni", "لا " + soz, "I, 2", ["9/2"])
    assert durum == "✗"
    durum, bulgu, _ = dene(tmp_path / "yeni", soz, "I, 2", ["9/2"], denetim="«إلا» Türkçede var")
    assert durum == "?" and bulgu.startswith("söz sayfanın ilk kelimesine değiyor, önceki sayfaya bakılamadı: shamela.ws/book/9/1: ")
    assert dene(tmp_path / "yeni", soz, "I, 2", ["9/2"], denetim=f"«إلا» Türkçede var; {AD}9/1 basılıdan okundu")[0] == "✓"


def test_komsu_sayfaya_yalniz_sinirdaki_soz_icin_bakilir(tmp_path, site, monkeypatch):
    soz = "يجوز بيع الكلب المعلم"
    for no, govde in ((1, soz + " وهو الأصح"), (12, f"ثم إن الإمام قال {soz} وهو الأصح"), (13, "وقال غيره")):
        monkeypatch.setitem(SAYFALAR, (9, no), sayfa_html(no, govde, basili=no))
    assert dene(tmp_path, soz, "I, 12", ["9/12", "9/13"])[:2] == dene(tmp_path, soz, "I, 1", ["9/1"])[:2] == ("✓", "")
    assert sorted(site.istekler) == [AD + "9/1", AD + "9/12", AD + "9/13"]  # 11. sayfa ve kitabın "0. sayfası" istenmez


def test_sozun_ucu_yazim_ve_saygi_farkinda_da_sasmaz(tmp_path, site, monkeypatch):
    """Sayfadaki hemzeler harf sayısını, sondaki saygı ifadesi sözün bittiği yeri kaydırmaz."""
    monkeypatch.setitem(SAYFALAR, (9, 1), sayfa_html(1, "قال العلماء والفقهاء إنه لا يقبل في المسألة الأولى قول المخالف", basili=1))
    for soz, fark in (("يقبل في المسألة الاولى قول المخالف", "alıntıda «الاولى», sayfada «الأولى»"), ("يقبل في المسئلة الأولى قول المخالف", "alıntıda «المسئلة», sayfada «المسألة»")):
        assert dene(tmp_path, soz, "I, 1", ["9/1"])[1] == f"yazım farkı: {fark} / sözün hemen önünde «لا» var"
    monkeypatch.setitem(SAYFALAR, (9, 2), sayfa_html(2, "وقال أبو حنيفة ﵁ وتابعه مالك رحمه الله إلا في السفر", basili=2))
    assert dene(tmp_path, "وقال أبو حنيفة وتابعه مالك رحمه الله", "I, 2", ["9/2"])[1] == "saygı ifadesi farkı: sayfadaki «﵁» alıntıda yok / söz «إلا في السفر» diye sürüyor"


@pytest.mark.parametrize("sayfadaki, alinti, bulgu", [
    ("ذكر مالك قال لا يجوز بيع الكلب", "رحمه الله قال لا يجوز بيع الكلب", "saygı ifadesi farkı: alıntıdaki «رحمه الله» sayfada yok"),
    ("وَالْمَذْهَبُ لغة الطريق ﵀ ثم صار حقيقة", "الْمَذْهَبُ لغة الطريق ثم صار حقيقة", "saygı ifadesi farkı: sayfadaki «﵀» alıntıda yok"),  # baştaki و başka farkla birlikte de
    ("فالمذهب لغة الطريق ﵀ ثم صار حقيقة", "المذهب لغة الطريق ثم صار حقيقة", "saygı ifadesi farkı: sayfadaki «﵀» alıntıda yok"),           # düşebilir; ف de öyle
    ("وَالْمَذْهَبُ لغة الطريق ﵀ ثم صار حقيقة", "الْمَذْهَبَ لغة الطريق ﵁ ثم صار حقيقة",
     "hareke farkı: alıntıda «الْمَذْهَبَ», sayfada «الْمَذْهَبُ» / saygı ifadesi farkı: alıntıda «﵁», sayfada «﵀»"),
    ("وقال لا يجوز بيع الثمر قبل الصلاح", "قال مالك لا يجوز بيع الثمر قبل الصلاح", "alıntıda «قال مالك», sayfada «وقال»"),
    ("قال كلمة أخرى بعد ذلك الإمام مالك أن الخبر حجة", "قال الإمام مالك أن الخبر حجة", "sayfadaki «كلمة أخرى بعد ذلك» alıntıda yok"),     # tek kelime dört kelime
    ("قال كلمة أخرى بعد ذلك هذا الإمام مالك أن الخبر حجة", "قال الإمام مالك أن الخبر حجة", "alıntıda «قال», sayfada «هذا»"),              # uzağa kadar sayılır
    ("الإمام مالك أن الخبر حجة كلمة أخرى بعد ذلك قال", "الإمام مالك أن الخبر حجة قال", "sayfadaki «كلمة أخرى بعد ذلك» alıntıda yok"),
    ("الإمام مالك أن الخبر حجة كلمة أخرى بعد ذلك هذا قال", "الإمام مالك أن الخبر حجة قال", "alıntıda «قال», sayfada «كلمة»"),
    ("الخبر المتواتر حجة عند الجمهور " + "ثم جاء في الباب كلام طويل " * 5 + "والقياس دليل ظني عندهم", "الخبر المتواتر حجة عند الجمهور والقياس دليل ظني عندهم",  # dört
     "sayfadaki «ثم جاء في الباب كلام ‹22 kelime› الباب كلام طويل» alıntıda yok"),                                                    # kelimelik dizi her uzaklıkta
])
def test_farkin_yeri_yakindaki_eslesmeye_gore_soylenir(tmp_path, site, monkeypatch, sayfadaki, alinti, bulgu):
    monkeypatch.setitem(SAYFALAR, (9, 1), sayfa_html(1, sayfadaki, basili=1))
    assert dene(tmp_path, alinti, "I, 1", ["9/1"])[1].removeprefix("sayfada aynen yok: ") == bulgu


def test_uzun_fark_ortasindan_kisaltilir():
    k = esle.kelimeler("ا ب ت ث ج ح خ د ذ ر")
    assert esle.kirp(k[:9]) == "ا ب ت ث ج ح خ د ذ" and esle.kirp(k) == "ا ب ت ث ج ‹2 kelime› د ذ ر"


def test_kisa_parca_ayri_cumledeyse_sorulur(tmp_path, site, monkeypatch):
    monkeypatch.setitem(SAYFALAR, (9, 1), sayfa_html(1, "الخبر المتواتر حجة قاطعة وهو قول عامة القوم. ثم القياس دليل عند الجمهور. قال الإمام. وفي العدد خلاف", basili=1))
    ilk, iki, ayri = "الخبر المتواتر حجة قاطعة وهو قول عامة القوم", "ثم القياس دليل عند الجمهور", "iki kelimeyi geçmiyor, alıntının öbür parçalarından ayrı cümlede"
    for soz in (f"{ilk} … ثم القياس", f"{iki} … عامة القوم", f"عامة القوم … {iki}"):  # cümlenin başı, sonu; alıntının ilk parçası
        durum, bulgu, _ = dene(tmp_path, soz, "I, 1", ["9/1"])
        assert durum == "?" and ayri in bulgu, bulgu
    for soz in (f"{ilk} … قال الإمام", "الخبر المتواتر حجة قاطعة … عامة القوم", f"الخبر المتواتر حجة قاطعة … {iki} … عامة القوم"):  # başlı başına cümle; aynı cümlede
        assert dene(tmp_path, soz, "I, 1", ["9/1"])[:2] == ("✓", ""), soz
    assert dene(tmp_path, "عامة القوم", "I, 1", ["9/1"])[1] == "alıntı yerini göstermeyecek kadar kısa: en uzun parçası 2 kelime"


def test_yarim_kelime_bastaki_vav_sanilmaz(tmp_path, site, monkeypatch):
    monkeypatch.setitem(SAYFALAR, (9, 1), sayfa_html(1, "ثم ورد الخبر عن الثقات وقد ثبت ذلك", basili=1))
    durum, bulgu, _ = dene(tmp_path, "رد الخبر عن الثقات", "I, 1", ["9/1"])  # ورد "geldi", رد "geri çevirdi"
    assert durum == "?" and "kelimenin ortasından kesiliyor; sayfada «ورد»" in bulgu
    assert dene(tmp_path, "قد ثبت ذلك", "I, 1", ["9/1"])[:2] == ("✓", "")


def test_yazim_farki_hemzenin_yerini_degistirmez():
    for x, z in (("مسألة", "مسئلة"), ("مسؤول", "مسئول"), ("رؤوس", "رءوس"), ("أن", "إن"), ("الاولى", "الأولى")):
        assert esle.ayni_yazim(x, z)
    for x, z in (("أقر", "قرأ"), ("سأل", "أسل"), ("أجر", "جرأ"), ("مسألة", "مسلة")):  # harfleri aynı, kelimesi başka
        assert not esle.ayni_yazim(x, z)


def test_hareke_ancak_iki_tarafta_da_yaziliysa_ayrilir():
    for x, z, ayri in (("كَذَبَ", "كَذَّبَ", True), ("عِلْمُ", "عِلَمُ", True), ("الطَّرِيقْ", "الطَّرِيقُ", False), ("كذب", "كَذَّبَ", False),
                       ("الرَّحْمٰنِ", "الرَّحْمَنِ", False), ("الرَّحْمَٰنِ", "الرَّحْمَنِ", False), ("َقال", "قال", False), ("ّقال", "قال", False)):
        assert esle.hareke_ayri(x, z) == ayri, (x, z)


def test_bosluk_farki_kelimeleri_kaydirmaz(tmp_path, site, monkeypatch):
    """Biri bitişik, öbürü ayrı yazılmış iki yer birbirini götürse de her kelime kendi karşılığıyla eşleşir."""
    monkeypatch.setitem(SAYFALAR, (9, 1), sayfa_html(1, "وقال عبدالله أن الخبر حجة ولا سيما المتواتر منه", basili=1))
    for soz in ("وقال عبد الله إن الخبر حجة ولاسيما المتواتر", "وقال عبد الله إن الخبر حجة"):
        assert dene(tmp_path, soz, "I, 1", ["9/1"])[:2] == ("?", "yazım farkı: alıntıda «إن», sayfada «أن»")


def test_sayi_yeriyle_karsilastirilir(tmp_path, site, monkeypatch):
    monkeypatch.setitem(SAYFALAR, (9, 1), sayfa_html(1, "وله ٧٣ ولدا و ٧٣ بنتا من زوجته", basili=1))
    assert dene(tmp_path, "وله 73 ولدا و 73 بنتا", "I, 1", ["9/1"])[0] == "✓"
    assert dene(tmp_path, "وله ولدا و 73 بنتا", "I, 1", ["9/1"])[:2] == ("?", "sayfadaki sayı alıntıda yok: 73")
    assert dene(tmp_path, "وله 73 ولدا و بنتا 73 من", "I, 1", ["9/1"])[:2] == ("✗", "alıntıdaki sayı sayfanın bu yerinde yok: 73 (sayfada 73)")
    monkeypatch.setitem(SAYFALAR, (9, 2), sayfa_html(2, "ذكر ٧٢ بابا ثم قال ستفترق الأمة على ٧٣ فرقة وله ٧٤ ولدا", basili=2))
    for soz in ("72 ستفترق الأمة على 73 فرقة", "ستفترق الأمة على 73 فرقة 74"):  # sözün iki ucundaki sayı da komşu kelimeyi aşıp aranmaz
        assert dene(tmp_path, soz, "I, 2", ["9/2"])[0] == "✗"


@pytest.mark.parametrize("sayi", ["٧٣", "٣", "(٧٣)", "٧٣)", "[٧٣ -", "\n٧٣ -", "٧٣/"])
def test_dipnot_ya_da_madde_numarasi_olabilen_sayi_sorulmaz(tmp_path, site, monkeypatch, sayi):
    monkeypatch.setitem(SAYFALAR, (9, 1), sayfa_html(1, f"وله من الولد {sayi} ذكورا وإناثا وغيرهم", basili=1))
    beklenen = ("?", "sayfadaki sayı alıntıda yok: 73") if sayi == "٧٣" else ("✓", "")
    assert dene(tmp_path, "وله من الولد ذكورا وإناثا", "I, 1", ["9/1"])[:2] == beklenen


def test_baska_kitaba_giden_bos_baglanti_sorulur(tmp_path, site):
    durum, bulgu, _ = dene(tmp_path, "والمذهب لغة الطريق", link=["7/10", "8/3"], eser="el-Milel")
    assert (durum, bulgu) == ("?", f"bağlantı, alıntının hiçbir parçası bulunmayan bir kitaba da gidiyor: سنن أبي داود ({AD}8/3)")


def test_bosluk_farki_sayilmaz(tmp_path, site):
    assert dene(tmp_path, "حقيقة عرفية فيماذهب إليه إمام منالأئمة")[:2] == ("✓", "")
    assert dene(tmp_path, "ثم صار حقيقة عرفية فيماذهب إليه")[:2] == ("?", "saygı ifadesi farkı: sayfadaki «﵀» alıntıda yok")


def test_yakin_yer_birkac_benzerinden_secilir(tmp_path, site, monkeypatch):
    """Sözün en uzun ortak dizisi sayfada iki kez geçiyor: fark, söze en çok benzeyen yere göre söylenir."""
    monkeypatch.setitem(SAYFALAR, (9, 1), sayfa_html(1, "وذكر الإمام أن الخبر حجة عنده ثم ذكر القاضي ﵀ أن الخبر حجة عندنا", basili=1))
    durum, bulgu, _ = dene(tmp_path, "ذكر القاضي أن الخبر حجة", "I, 1", ["9/1"])
    assert (durum, bulgu) == ("?", "saygı ifadesi farkı: sayfadaki «﵀» alıntıda yok")
    durum, bulgu, _ = dene(tmp_path, "ذكر الشيخ أن الخبر حجة عندنا", "I, 1", ["9/1"])
    assert durum == "✗" and "alıntıda «الشيخ», sayfada «القاضي ﵀»" in bulgu


def test_sayfa_basinda_dusen_kelime_yakalanir(tmp_path, site, monkeypatch):
    """Söz iki sayfaya yayılıyorsa ikinci sayfanın başı da harf harf aranır."""
    durum, bulgu, _ = dene(tmp_path, "الأولى في العدد ذكرناه آنفا", "I, 12–13", ["7/10", "7/11"])
    assert durum == "✗" and "sayfadaki «الذي» alıntıda yok" in bulgu
    # Metin üstte, şerh altta: şerhin cümlesi sayfa sonunda bölünür, sonraki sayfanın başında yine metin durur
    monkeypatch.setitem(SAYFALAR, (9, 1), sayfa_html(1, "قوله والخبر حجة\nشرح هذا أن الوصف المناسب يشعر", basili=1))
    monkeypatch.setitem(SAYFALAR, (9, 2), sayfa_html(2, "والمتواتر يوجب العلم\nبالعلية ولو كان مانعا لم يكن فائدة\nفصل في القياس\nوالقياس حجة", basili=2))
    durum, bulgu, _ = dene(tmp_path, "أن الوصف المناسب يشعر بالعلية ولو كان مانعا", "I, 1–2", ["9/1", "9/2"], denetim="والمتواتر يوجب العلم metindir")
    assert durum == "?" and "sayfa geçişinde araya giren başka metin: «والمتواتر يوجب العلم»" in bulgu
    assert dene(tmp_path, "أن الوصف المناسب يشعر … بالعلية ولو كان مانعا", "I, 1–2", ["9/1", "9/2"])[0] == "✓"
    assert dene(tmp_path, "أن الوصف المناسب يشعر بالحكمة ولو كان مانعا", "I, 1–2", ["9/1", "9/2"])[0] == "✗"
    durum, bulgu, _ = dene(tmp_path, "لم يكن فائدة والقياس حجة", "I, 2", ["9/2"])  # sayfa ortasında atlanan satır araya giren metin değildir
    assert durum == "✗" and "sayfadaki «فصل في القياس» alıntıda yok" in bulgu


def test_sonraki_sayfada_suren_soz_baska_farkla_da_taninir(tmp_path, site, monkeypatch):
    for no, govde in ((1, "وقال بذلك الإمام أبو حنيفة"), (2, "رحمه الله لا يجوز بيع الكلب المعلم")):
        monkeypatch.setitem(SAYFALAR, (9, no), sayfa_html(no, govde, basili=no))
    durum, bulgu, _ = dene(tmp_path, "الإمام أبو حنيفة رضي الله عنه لا يجوز بيع الكلب", "I, 1", ["9/1"])
    assert durum == "✗" and bulgu.startswith(f"söz sonraki sayfaya taşıyor ya da orada: I, 2 ({AD}9/2) linke eklenmeli")


def test_oteki_parcada_duran_olumsuzluk_ve_sart_sorulmaz(tmp_path, site, monkeypatch):
    """"…" yalnız sayfa geçişini gösteriyorsa sözün önündeki «ما» ve ardındaki «إذا» alıntının öteki parçasında durur."""
    monkeypatch.setitem(SAYFALAR, (9, 1), sayfa_html(1, "وكلامنا فهو في خبر مَا", basili=1))
    monkeypatch.setitem(SAYFALAR, (9, 2), sayfa_html(2, "يوجب العلم عند السامعين إذا تواتر نقله", basili=2))
    for alinti, isaret, soz in (("فهو في خبر ما … يوجب العلم عند السامعين … إذا تواتر نقله", "✓", ""),
                                ("وكلامنا فهو في خبر … يوجب العلم عند السامعين إذا تواتر", "?", "2. parça: sözün hemen önünde «مَا» var"),
                                ("فهو في خبر ما … يوجب العلم عند السامعين", "?", "2. parça: söz «إذا تواتر نقله» diye sürüyor")):
        durum, bulgu, _ = dene(tmp_path, alinti, "I, 1–2", ["9/1", "9/2"])
        assert (durum, bulgu) == (isaret, soz)


def test_alintinin_parcalari_liste_de_olabilir(tmp_path, site):
    for alinti, parca in ((["والمذهب لغة الطريق ثم صار ﵀", "حقيقة عرفية فيما ذهب إليه"], 2), ("… والمذهب لغة الطريق (…)", 1), ("والمذهب لغة الطريق ... فيما ذهب إليه إمام […] من الأحكام قال", 3)):
        durum, bulgu, s = dene(tmp_path, alinti)
        assert (durum, bulgu, s.parca) == ("✓", "", parca)


def test_bagli_sayfalar_arasinda_atlanan_sayfa_asilmaz(tmp_path, site):
    durum, bulgu, _ = dene(tmp_path, "والمسألة الأولى في العدد ثم الكلام في الإرادة", "I, 12", ["7/10", "7/12"])
    assert durum == "✗" and "sayfadaki «[bağlanmamış sayfa]» alıntıda yok" in bulgu


def test_parcalarin_sirasi_yalniz_basilan_alintida_aranir(tmp_path, site, monkeypatch, capsys):
    ters = "إليه إمام من الأئمة … والمذهب لغة الطريق ثم"
    assert dene(tmp_path, ters)[0] == "✓"
    for alan in ("", '    denetim: "والمذهب لغة الطريق"\n'):  # defterdeki not bunu kapatmaz
        kod, cikti = calistir(monkeypatch, capsys, "mukabele", kur(tmp_path, ters, "والمذهب لغة الطريق", alan=alan))
        assert kod == 0 and "alıntının parçaları sayfadakinden başka sırada" in cikti and "0 uymuyor, 1 bakılacak" in cikti


# ---------------------------------------------------------------- yer

@pytest.mark.parametrize("alinti, yer, link, isaret, soz", [
    ("والمذهب لغة الطريق", "I, 13", "7/10", "✗", "sayfa uymuyor: alıntı s. 12"),
    ("والمذهب لغة الطريق", "II, 12", "7/10", "✗", "cilt uymuyor: kayıtta II, Şâmile'de I"),
    ("والمذهب لغة الطريق", "9/9999", "7/10", "✗", "sayfa uymuyor"),
    ("والمذهب لغة الطريق", "c. IX, s. 12", "7/10", "✗", "cilt uymuyor: kayıtta IX"),
    ("والمذهب لغة الطريق", "IX, 9999 vd.", "7/10", "?", "yer sayfa numarası olarak okunamadı: söz Şâmile'de I, 12"),
    ("والمذهب لغة الطريق", None, "7/10", "?", "yer sayfa numarası olarak okunamadı"),
    ("والمذهب لغة الطريق", "Mukaddime, 1", "7/10", "?", "yer sayfa numarası olarak okunamadı"),
    ("والمذهب لغة الطريق", "1" * 5000, "7/10", "?", "yer sayfa numarası olarak okunamadı"),
    ("والفرع الثاني في الصفات", "I, 13", "7/11", "✗", "sayfa uymuyor: alıntı s. 14"),                           # sayfa ortasındaki ⦗١٤⦘
    ("والمذهب لغة الطريق", "I, 12", "7/99", "✗", "böyle bir sayfa yok"),
    ("والمذهب لغة الطريق", "I, 12", "7", "✗", "sayfa numarası yok"),
    ("والمذهب لغة الطريق", "I, 5, 12", "7/10", "?", "s. 5 için alıntı yok"),
    ("والمذهب لغة الطريق", "I, 12; IX, 999", "7/10", "?", "yerin «IX, 999» kısmı sınanmadı"),
    ("ثم الكلام في الإرادة", "5", "7/12", "?", "cilt yazılmamış"),
    ("الإيمان بضع وسبعون", "V, 219", "8/3", "?", "cilt sınanamadı: Şâmile'de cilt numarası yok"),
    ("الإيمان بضع وسبعون", "nr. 4682", "8/3", "?", "4682 numarası sözün üstünde görünmüyor (üstündeki numara: 4676)"),  # sayfada var, ama başka hadisin
    ("تؤمن بالله وملائكته", "nr. 1", "8/4", "?", "1 numarası sözün üstünde görünmüyor (üstündeki numara: 8)"),
    ("والمذهب لغة الطريق", "nr. 1", "7/10", "?", "1 numarası sözün üstünde görünmüyor"),                        # yalnız dipnot rakamı
    ("الإيمان بضع وسبعون … أكمل المؤمنين إيمانا أحسنهم", "nr. 4676", "8/3", "?", "alıntının bir kısmı başka numaranın altında: 4682"),
    ("وهذا كلام الشارح في معنى", "nr. 4682", "8/3 8/6", "?", "4682 numarası sözün üstünde görünmüyor"),           # numara bağlanmamış sayfayı aşıp gelmez
    ("وهذا كلام الشارح في معنى", "s. 6", "8/6", "?", "basılı sayfa numarası Şâmile'de yok: sayfa sınanamadı"),
    ("والمذهب لغة الطريق", "I, 12–999", "7/10", "?", "s. 999 için alıntı yok (alıntı s. 12)"),                 # aralığın iki ucu da sınanır
    ("والمذهب لغة الطريق", "I, 11–12", "7/10", "?", "s. 11 için alıntı yok"),
    ("الإيمان بضع وسبعون", "nr. 4676–9999", "8/3", "?", "9999 numarası sözün üstünde görünmüyor"),
    ("والمذهب لغة الطريق", "9. cilt, s. 12", "7/10", "?", "yerin «9. cilt» kısmı sınanmadı"),                    # okunmayan kısım atlanmaz
    ("والمذهب لغة الطريق", "IX s. 12", "7/10", "?", "yerin «IX» kısmı sınanmadı"),
    ("والمذهب لغة الطريق", "s. 12 (c. IX)", "7/10", "?", "yerin «c. IX» kısmı sınanmadı"),
    ("والمذهب لغة الطريق", "I, 12 (Halebî: IX, 999)", "7/10", "?", "yerin «Halebî: IX, 999» kısmı sınanmadı"),
    ("وهذا كلام في المجلد الأول", "II, 5", "7/5 7/12", "✗", "sayfa uymuyor: alıntı I, 5, kayıtta II, 5"),        # sayfa numarası tutuyor, cildi başka
    ("وهذا كلام الشارح في معنى", "Mukaddime, 1", "8/6", "?", "söz Şâmile'de numarasız sayfa"),
    ("الإيمان بضع وسبعون", "s. 220 (nr. 4676)", "8/3", "✗", "sayfa uymuyor: alıntı s. 219"),                    # numarası tutuyor, sayfası başka
    ("الإيمان بضع وسبعون", "Halebî IX, nr. 4676", "8/3", "?", "yerin «Halebî IX» kısmı sınanmadı"),
])
def test_yer_sinanir(tmp_path, site, alinti, yer, link, isaret, soz):
    durum, bulgu, _ = dene(tmp_path, alinti, yer, link.split())
    assert durum == isaret and soz in bulgu, bulgu


def test_yer_icin_yalniz_gereken_soylenir(tmp_path, site, monkeypatch):
    """Aynı kusur iki kez sorulmaz; bulunmayan sözün numarası ve sayfası sorulmaz."""
    yok = "ولا يخفى أن الصلاة والزكاة واجبتان"
    for alinti, yer, link, alan, bulgu in (
            ("والمذهب لغة الطريق", "IX, 9999 vd.", "7/10", {}, "yer sayfa numarası olarak okunamadı: söz Şâmile'de I, 12"),
            ("والمذهب لغة الطريق", "nr. 1", "7/10", {}, "1 numarası sözün üstünde görünmüyor"),
            ("الإيمان بضع وسبعون", "nr. 4682", "8/3", {}, "4682 numarası sözün üstünde görünmüyor (üstündeki numara: 4676)"),
            (yok, "I, 12", "7/10 8/3", {}, f"sayfada yok, benzeri de yok: «{yok}»"), (yok, "nr. 8", "8/4", {}, f"sayfada yok, benzeri de yok: «{yok}»"),
            (yok, "I, 13", "7/10", {}, f"sayfada yok, benzeri de yok: «{yok}» / sayfa uymuyor: bağlantı s. 12, kayıtta I, 13"),
            # söz yalnız öbür neşirde bulundu: yazılan sayfa için alıntı yoktur, ama yazılan sayfa yanlış da değildir
            ("الإيمان بضع وسبعون", "I, 12", "7/10 8/3", {"eser": "el-Milel"}, f"alıntının bir kısmı başka neşirden: سنن أبي داود, s. 219 ({AD}8/3) / s. 12 için alıntı yok"),
            ("الإيمان بضع وسبعون", "nr. 4676", "7/10 8/3", {"eser": "el-Milel"}, f"alıntının bir kısmı başka neşirden: سنن أبي داود, s. 219 ({AD}8/3) / 4676 numarası sözün üstünde görünmüyor"),
            # öbür neşrin cildi bu neşrin yerine karışmaz
            ("الإيمان بضع وسبعون … ثم الكلام في الإرادة", "s. 219", "8/3 7/12", {}, f"alıntının bir kısmı başka neşirden: الملل والنحل, II, 5 ({AD}7/12)")):
        assert dene(tmp_path, alinti, yer, link.split(), **alan)[1] == bulgu, yer
    monkeypatch.setitem(SAYFALAR, (9, 3), sayfa_html(3, "والفرع الثالث في الأسماء الحسنى", basili=13))
    durum, bulgu, _ = dene(tmp_path, "والمذهب لغة الطريق … والفرع الثالث في الأسماء", "I, 12–13", ["7/10", "9/3"])
    assert durum == "?" and bulgu.endswith(f"I, 13 ({AD}9/3) / s. 13 için alıntı yok (alıntı s. 12)")  # öbür neşrin 13. sayfası bu neşrin 13. sayfası değildir


def test_soz_birkac_hadiste_geciyorsa_numarasi_tutan_secilir(tmp_path, site, monkeypatch):
    hadis = "حدثنا عمرو قال الأعمال بالنيات ولكل امرئ ما نوى"
    monkeypatch.setitem(SAYFALAR, (9, 1), sayfa_html(1, f"٧ - {hadis}\n٨ - {hadis}", basili=1))
    for alinti, yer in ((hadis, "nr. 7"), (hadis, "nr. 8"), ("الأعمال بالنيات ولكل امرئ ما نوى حدثنا عمرو قال", "nr. 7–8")):  # sonuncusu iki hadise yayılıyor
        assert dene(tmp_path, alinti, yer, ["9/1"])[:2] == ("✓", ""), yer


def test_numarasiz_sayfa_sayfa_araligina_girmez():
    m = esle.Metin([samile.Sayfa(9, 1, cilt=1, basili=1, govde="قال الشارح هذا"), samile.Sayfa(9, 2, cilt=1, govde="كلام في معنى"),
                    samile.Sayfa(9, 3, cilt=1, basili=3, govde="الخبر عند القوم")])
    yerler = [esle.bul(x, m) for x in ("الشارح هذا كلام", "معنى الخبر عند")]
    assert all(yerler) and mukabele._degen(m, yerler, {9}) == ([], [])


def test_yeri_dogru_kayitlar_gecer(tmp_path, site):
    for alinti, yer, link in (("في العدد الذي ذكرناه آنفا", "I, 12–13", ["7/10", "7/11"]), ("والفرع الثاني في الصفات", "I, 14", ["7/11"]),
                              ("والمذهب لغة الطريق", "1/12", ["7/10"]), ("والمذهب لغة الطريق", "c. I, s. 12", ["7/10"]), ("والمذهب لغة الطريق", "s. 12", ["7/10"]),
                              ("الإيمان بضع وسبعون", "Sünnet, 15 (nr. 4676)", ["8/3"]), ("أكمل المؤمنين إيمانا", "nr. 4682", ["8/3"]),
                              ("تؤمن بالله وملائكته", "Îmân, 1 (nr. 8)", ["8/4"]), ("الإيمان بضع وسبعون", "s. 219", ["8/3"]),
                              ("والمذهب لغة الطريق", "I, 12; dipnotsuz", ["7/10"])):
        assert dene(tmp_path, alinti, yer, link)[:2] == ("✓", ""), yer


def test_kismen_komsu_sayfadan_ve_baska_nesirden_alinti_ipucudur(tmp_path, site):
    durum, bulgu, _ = dene(tmp_path, "في العدد الذي ذكرناه آنفا … وهذه القاعدة", "I, 13", ["7/10", "7/11"])
    assert durum == "?" and "alıntının bir kısmı başka sayfada: s. 12 (kayıtta I, 13)" in bulgu
    for link in (["7/11", "8/3"], ["8/3", "7/11"]):  # yer, bağlantı sırası ne olursa olsun yazılan sayfayı tutan neşre göredir
        durum, bulgu, _ = dene(tmp_path, "آنفا وهذه القاعدة أربع … الإيمان بضع وسبعون", "I, 13", link, eser="el-Milel")
        assert (durum, bulgu) == ("?", f"alıntının bir kısmı başka neşirden: سنن أبي داود, s. 219 ({AD}8/3)")


def test_yer_yazilislari():
    """Okunan yer ile okunamayan kısım birlikte döner: bir kısmı okunan yer bütünüyle sınanmış sayılmaz."""
    for yer, beklenen in {"I, 12–13": (1, [(12, 13)], [], ""), "XVIII, 212-3": (18, [(212, 213)], [], ""), "283, 290": (None, [(283, 283), (290, 290)], [], ""),
                          "s. 9": (None, [(9, 9)], [], ""), "Îmân, 1 (I, 10–11)": (1, [(10, 11)], [], ""), "Îmân, 1 (nr. 8)": (None, [], [(8, 8)], ""),
                          "Îmân, 1 (nr. 8, 10–11)": (None, [], [(8, 8), (10, 11)], ""), "Mukaddime, s. 9": (None, [(9, 9)], [], ""), "Mukaddime, 9": (None, [], [], ""),
                          "c. IX, s. 345": (9, [(345, 345)], [], ""), "C. 9, s. 345": (9, [(345, 345)], [], ""), "9/345": (9, [(345, 345)], [], ""),
                          "IX/345": (9, [(345, 345)], [], ""), "345 vd.": (None, [], [], "345 vd"), "1415/1995": (None, [], [], "1415/1995"), None: (None, [], [], ""),
                          "md. 60": (None, [], [], ""), "II/1, 45": (2, [(45, 45)], [], ""), "II/145": (2, [(145, 145)], [], ""),
                          "I, 13; öncesi için I, 12": (1, [(13, 13)], [], "öncesi için I, 12"), 7: (None, [(7, 7)], [], ""),
                          "I, 12 (Bulak, 1325)": (1, [(12, 12)], [], ""), "I, 12 (Halebî, 14)": (1, [(12, 12)], [], "Halebî, 14"),
                          "IV, 1541 (Kahire, 1899)": (4, [(1541, 1541)], [], ""), "IV, 1541 (Kahire, 2004)": (4, [(1541, 1541)], [], ""),
                          "IV, 1541 (Halebî, 1551)": (4, [(1541, 1541)], [], "Halebî, 1551"), "I, 12 (Halebî, 2125)": (1, [(12, 12)], [], "Halebî, 2125"),  # neşir yılı olamaz
                          "I, 12 (Halebî: IX, 999)": (1, [(12, 12)], [], "Halebî: IX, 999"), "9. cilt, s. 12": (None, [(12, 12)], [], "9. cilt"),
                          "IX s. 12": (None, [(12, 12)], [], "IX"), "s. 12 (c. IX)": (None, [(12, 12)], [], "c. IX"), "I, 12 ve IX, 999": (1, [(12, 12)], [], "IX, 999"),
                          "I, 12, 45 vd.": (1, [(12, 12)], [], "45 vd"), "(Halebî, 14) I, 12": (1, [(12, 12)], [], "Halebî, 14"), "cilt 9, s. 12": (None, [(12, 12)], [], "cilt 9"), "Halebî IX s. 12": (None, [(12, 12)], [], "Halebî IX"),
                          "Mukaddime, 2/45": (2, [(45, 45)], [], ""), "Mukaddime, c. 2, 45": (2, [(45, 45)], [], "")}.items():
        assert atif.yer_coz(yer) == beklenen, yer
    assert all(atif.roma(atif.roma_yaz(n)) == n for n in range(1, 100)) and [atif.roma_yaz(n) for n in (4, 9, 44, 90, 100)] == ["IV", "IX", "XLIV", "XC", "C"]


@pytest.mark.parametrize("yazi, beklenen", [  # [(yazar, eser, yerler, numaralar, okunmayan)]
    ("Şehristânî (ö. 548/1153), *el-Milel ve'n-nihal*, I, 12–13", [("Şehristânî", "el-Milel ve'n-nihal", [(1, [(12, 13)])], [], "")]),
    ("*el-Milel* (Halebî, 1387), I, 12", [("", "el-Milel", [(1, [(12, 12)])], [], "")]),
    ("Şehristânî, el-Milel, I, 12", [("Şehristânî", "el-Milel", [(1, [(12, 12)])], [], "")]),               # yıldızsız yazılmış
    ("*er-Risâle*, 407, 422", [("", "er-Risâle", [(None, [(407, 407), (422, 422)])], [], "")]),
    ('Müslim, "Îmân", 1 (nr. 8)', [("Müslim", "", [], [(8, 8)], "")]),                                      # bab numarası sayfa değildir
    ('Buhârî, "Îmân", 1 (I, 10–11); Müslim, "Îmân", 19 (nr. 16)', [("Buhârî", "", [(1, [(10, 11)])], [], ""), ("Müslim", "", [], [(16, 16)], "")]),
    ("Muhammed b. Hasan, *el-Asl*, II, 3. Bkz. Serahsî, *el-Mebsût*, I, 5", [("Muhammed b. Hasan", "el-Asl", [(2, [(3, 3)])], [], ""),
                                                                              ("Serahsî", "el-Mebsût", [(1, [(5, 5)])], [], "")]),
    ("*el-Milel*, I, 13; öncesi için I, 12", [("", "el-Milel", [(1, [(13, 13)]), (1, [(12, 12)])], [], "")]),
    ("*el-Milel*, cilt IX, sayfa 999", [("", "el-Milel", [], [], "cilt IX, sayfa 999")]),
    ("Şehristânî, *el-Milel*", [("Şehristânî", "el-Milel", [], [], "")]), ("", []),
    ("Birisi, s. 5", [("Birisi", "", [(None, [(5, 5)])], [], "")]), ("Müslim, 8", [("Müslim", "", [], [], "8")]),   # eseri yazılmamış yalın sayı: sayfa mı, bab mı belli değil
    ('Buhârî, "Îmân", 1 (2/45)', [("Buhârî", "", [(2, [(45, 45)])], [], "")]), ('Buhârî, "Îmân", 1 (c. 2, 45)', [("Buhârî", "", [(2, [(45, 45)])], [], "")]),
    ("*el-Milel* tercümesinden; Bağdâdî, *el-Fark*, s. 5", [("Bağdâdî", "el-Fark", [(None, [(5, 5)])], [], "")]),   # yeri yazılmamış kaynak
])
def test_kutunun_altindaki_kaynak_okunur(yazi, beklenen):
    assert [tuple(a)[:5] for a in atif.atif_coz(yazi)] == beklenen
    assert not beklenen or atif.atif_coz(yazi)[0].yazi.startswith(beklenen[0][0] or beklenen[0][1])


def test_not_yeri_ancak_yer_diye_yazilmissa_anar():
    for yazi, beklenen in {"basılı nüshada s. 253, Şâmile'de 231": {"s253", "s231"}, "II. ciltte, 45. sayfada": {"c2", "s45"}, "bk. IX, 12–14": {"c9", "s12", "s13", "s14"},
                           "bu neşirde nr. 4676": {"n4676"}, "4676 numaralı hadis": {"n4676"}, "73 sayısı ayrıca yazıldı": {"73"}, "I. baskı; 12.05.2026": set(),
                           "2026-05-12'de bakıldı": set(), "12 satırlık alıntı": {"12"}, "c. 3": {"c3"},
                           "Sayfa 45, Numara 8": {"s45", "n8"}, "i, 12": {"12"}}.items():
        assert atif.anilanlar(yazi) == beklenen, yazi


# ---------------------------------------------------------------- defterin açıklamaları: denetim, dizgi_hatasi

@pytest.mark.parametrize("alinti, yer, link, anan, anmayan", [
    ("والمذهب لغة الطريق", "I, 21", "7/10", "basılı nüshada s. 21, Şâmile'de 12", "basılı nüshada s. 21"),
    ("والمذهب لغة الطريق", "II, 12", "7/10", "bu neşirde I. ciltte", "henüz bakılmadı"),
    ("والمسئلة الاولى في العدد", "I, 12", "7/10", "«والمسألة» ve «الأولى» bugünkü imlâ", "«الأولى» bugünkü imlâ"),       # iki farkın ikisi de anılmalı
    ("ثم صار حقيقة عرفية", "I, 12", "7/10", "«رحمه الله» bilerek yazılmadı", "hareke konmadı"),
    ("قال ستفترق أمتي على", "I, 12", "7/10", "«صلى الله عليه» ayrıca yazıldı", "salavat ayrıca yazıldı"),       # ifadenin başı yeter
    ("يجوز بيع الكلب عند جمهور العلماء إلا لضرورة", "I, 20", "7/20", "«ولا» tercümede var", "imlâ"),
    ("مذهب لغة الطريق", "I, 12", "7/10", "«المذهب» → harf-i tarifsiz terim", "terim"),
    ("ستفترق أمتي على فرقة", "I, 12", "7/10", "73 sayısı ayrıca yazıldı", "sayı ayrıca yazıldı"),
    ("والمذهب لغة الطريق", "Mukaddime, 1", "7/10", "Şâmile'de s. 12", "mukaddimenin başı"),
    ("الإيمان بضع وسبعون", "nr. 4682", "8/3", "bu neşirde nr. 4676", "bu neşirde 4676"),
    ("والمذهب لغة الطريق", "I, 12; Halebî, s. 14", "7/10", "Halebî neşrinin 14. sayfasında da böyle", "Halebî neşrine de bakıldı"),
    ("والمذهب لغة الطريق", "IX, 345", "7/10", "Şâmile'de I, 12", "I. baskı; 12.05.2026'da bakıldı"),              # başka bir şeyin sayısı yer sayılmaz
    ("والمذهب لغة الطريق", "I, 21", "7/10", "Şâmile'de 12", "12 satırlık alıntı"),
    ("والمذهب لغة الطريق", "I, 21", "7/10", "Şâmile'de s. 12", "s. 120 okundu"),                                 # başı benzeyen sayı o sayı değildir
    ("والمذهب لغة الطريق", "I, 12–13", "7/10", "s. 13 yalnız Türkçede anlatıldı", "13 satır"),
    ("ثم صار حقيقة عرفية", "I, 12", "7/10", "«رحمه الله تعالى» bilerek yazılmadı", "«الله» bilerek yazılmadı"),    # sayfadakinden uzun yazılmış
    ("لا يجوز بيع الكلب عند جمهور العلماء", "I, 20", "7/20", "«إلا» tercümede var", "«لضرورة» tercümede var"),    # sözü süren kelimenin kendisi anılmalı
    ("والمذهب لغة الطريق", "nr. 1", "7/10", "nr. 1 Şâmile'de yazılmamış", "Şâmile'de yazılmamış"),
    ("الإيمان بضع وسبعون", "V, 219", "8/3", "basılı nüshanın V. cildi", "basılı nüshaya bakıldı"),
    ("والمذهب لغة الطريق", "IX s. 12", "7/10", "IX. cilt demek yanlıştı, I olacak", "I. cilt"),
    ("هذا الكلام في الإرادة", "II, 6", "7/13", "«في» bir kez yazıldı", "bir kez yazıldı"),
])
def test_denetim_notu_farki_anarsa_kapatir(tmp_path, site, alinti, yer, link, anan, anmayan):
    durum, bulgu, s = dene(tmp_path, alinti, yer, [link], denetim=anan)
    assert durum == "✓" and bulgu and s.kabul == anan, bulgu
    durum, bulgu, s = dene(tmp_path, alinti, yer, [link], denetim=anmayan)
    assert durum != "✓" and "(denetim notu bunu anmıyor)" in bulgu and not s.kabul, bulgu


def test_denetim_notu_metin_farkini_kapatmaz(tmp_path, site):
    for alinti in ("والمذهب لغة السبيل ثم صار", "ستفترق أمتي على 72 فرقة", "العرف ما استقر في النفوس"):
        durum, bulgu, _ = dene(tmp_path, alinti, denetim="«السبيل», «الطريق», 72, 73, «العرف» gözle okundu")
        assert durum == "✗" and "(denetim notu bunu anmıyor)" not in bulgu  # hiçbir notun kapatmadığı farkta not aranmaz


def test_dizgi_hatasi_yalniz_yazilan_kelimeyi_duzeltir(tmp_path, site, monkeypatch):
    duz, nt = "وهذه القاعدة = وهذه القاعدو", "basılı nüshada «القاعدو»"
    assert dene(tmp_path, "وهذه القاعدو أربع", "I, 13", ["7/11"])[0] == "✗"
    for soz, yer in (("وهذه القاعدو أربع", "I, 13"), ("آنفا وهذه القاعدو", "I, 13"), ("القاعدو أربع والفرع", "I, 13–14")):  # sözün düzeltilen kelimeyle bitmesi, başlaması
        durum, bulgu, _ = dene(tmp_path, soz, yer, ["7/11"], dizgi_hatasi=duz, denetim=nt)
        assert (durum, bulgu) == ("✓", "sayfada «وهذه القاعدة» yazılı, «وهذه القاعدو» diye okundu")
    for eksik in ({}, {"denetim": "basılıdan bakıldı"}):  # düzeltme sözü değiştirebilir: hangi kelimenin nereden düzeltildiği yazılmalı
        durum, bulgu, _ = dene(tmp_path, "وهذه القاعدو أربع", "I, 13", ["7/11"], dizgi_hatasi=duz, **eksik)
        assert durum == "?" and "→ nereye bakılarak düzeltildiği denetim notuna yazılmalı" in bulgu
    assert dene(tmp_path, "وهذه القاعدو أربع", "I, 13", ["7/11"], dizgi_hatasi="القاعدة = القاعدو;\n", denetim=nt)[0] == "✓"  # sondaki ayraç boş düzeltme değildir
    assert dene(tmp_path, "وهذه القاعدو أربعة", "I, 13", ["7/11", "7/11"], dizgi_hatasi="وهذه القاعدة = وهذه القاعدو; أربع = أربعة", denetim=nt + ", «أربعة»")[0] == "✓"  # iki düzeltme
    assert dene(tmp_path, "هذا الكلام في الإرادة", "II, 6", ["7/13"], dizgi_hatasi="في في = في", denetim="«في» basılı nüshada bir kez")[0] == "✓"
    durum, bulgu, _ = dene(tmp_path, "الذى ذكرناه آنفا وهذه القاعدو", "I, 13", ["7/11"], dizgi_hatasi="القاعدة = القاعدو", denetim=nt)
    assert durum == "?" and bulgu.startswith("yazım farkı: alıntıda «الذى», sayfada «الذي» (")  # düzeltilen kelime yeniden sayılmaz
    durum, bulgu, _ = dene(tmp_path, "صار حقيقة عرفية فيما ذهبوا إليه", dizgi_hatasi="ذهب = ذهبوا")
    assert durum == "?" and bulgu.startswith("saygı ifadesi farkı: sayfadaki «﵀» alıntıda yok")  # düzeltme, başka farkla birlikte de işler
    durum, bulgu, _ = dene(tmp_path, "وهذه القاعدو أربع", "I, 13", ["7/11"], dizgi_hatasi=["القاعد = القاعدو"])  # kelimenin parçası düzeltilmez
    assert durum == "✗" and "düzeltme boşta" in bulgu
    m = esle.Metin([samile.Sayfa(7, 1, govde="من بعد هذا", ic=[(7, 14)]) for _ in range(2)], duzelt=[("من بعد", "منذ")])  # aynı sayfa iki kez verilse de birdir
    assert (m.sayfalar[0].govde, m.sayfalar[0].ic, m.gecen) == ("منذ هذا", [(4, 14)], [1])  # iç sayfa işareti kayar
    monkeypatch.setitem(SAYFALAR, (9, 2), sayfa_html(2, "وأدلة الأحكام الكتاب والسنة والإجماغ", basili=2))  # hata sayfanın son kelimesinde
    for duz, isaret in (("والإجماغ = والإجماع", "✓"), ("والإجما = والإجماع", "✗")):
        assert dene(tmp_path, "الأحكام الكتاب والسنة والإجماع", "I, 2", ["9/2"], dizgi_hatasi=duz, denetim="basılı nüshada «والإجماع»")[0] == isaret
    # Yazı sayfada birkaç kez geçiyorsa hangisi olduğu belli değildir: hiçbiri değişmez
    monkeypatch.setitem(SAYFALAR, (9, 1), sayfa_html(1, "قالوا رواه من أبيه ثم خرج من بيته وأخذ من ماله كله", basili=1))
    for soz, duz, isaret, bulgu in (("رواه عن أبيه ثم خرج عن بيته", "من = عن", "✗", "«من» sayfada 3 yerde geçiyor, hangisi olduğu komşu kelimesiyle yazılmalı"),
                                    ("رواه عن أبيه ثم خرج من بيته", "رواه من = رواه عن", "✓", "sayfada «رواه من» yazılı, «رواه عن» diye okundu")):
        s = dene(tmp_path, soz, "I, 1", ["9/1"], dizgi_hatasi=duz, denetim="basılı nüshada «عن»")
        assert s[0] == isaret and bulgu in s[1], s[1]


@pytest.mark.parametrize("duz", ["ولا = ", "= قالوا", "ولا = قالوا = قال", "ولا", "=", 5, True])
def test_okunamayan_dizgi_hatasi_duzeltmez(tmp_path, site, duz):
    durum, bulgu, _ = dene(tmp_path, "قالوا يجوز بيع الكلب", "I, 20", ["7/20"], dizgi_hatasi=duz)
    assert durum == "✗" and "dizgi_hatasi okunamadı" in bulgu, bulgu


def test_eser_adi_samiledekiyle_karsilastirilir(tmp_path, site, monkeypatch):
    durum, bulgu, _ = dene(tmp_path, "والمذهب لغة الطريق", eser="Kitâbü't-Tevhîd")
    assert durum == "?" and "eser adı Şâmile'dekine benzemiyor: «الملل والنحل»" in bulgu
    assert dene(tmp_path, "والمذهب لغة الطريق", eser="Kitâbü't-Tevhîd", denetim="Şâmile'de «الملل» adıyla")[0] == "✓"
    r = {"eser": "Kitâbü't-Tevhîd", "yer": "I, 12", "link": AD + "7/10", "alinti": "والمذهب لغة الطريق"}
    assert [s.durum for s in mukabele.dene([r, dict(r)], samile.Depo(tmp_path))] == ["?", "✓"]  # her eser bir kez sorulur
    monkeypatch.setitem(SAYFALAR, (9, 1), sayfa_html(1, "قال والخبر حجة عند القوم كلهم", basili=1, eser="نظم من علم الخلاف"))
    for nt, isaret in (("Şâmile'de «علم» ile başlar", "✓"), ("«من» edatı düştü", "?")):  # edat ad yerine geçmez
        assert dene(tmp_path, "والخبر حجة عند القوم", "I, 1", ["9/1"], eser="el-Burhân", denetim=nt)[0] == isaret
    monkeypatch.setitem(SAYFALAR, (9, 2), sayfa_html(2, "قال والخبر حجة عند القوم كلهم", basili=2).replace(" - كتاب الملل والنحل - المقدمة الأولى - المكتبة الشاملة", ""))
    s = dene(tmp_path, "والخبر حجة عند القوم", "I, 2", ["9/2"], eser="el-Burhân")
    assert s[:2] == ("✓", "") and s[2].eser == ("Şehristânî, el-Burhân", "", 9)  # sitede adı yazılmamış kitabın adı sorulmaz


@pytest.mark.parametrize("ad, arapca", [
    ("el-Milel ve'n-nihal", "الملل والنحل"), ("el-Udde fî usûli'l-fıkh", "العدة في أصول الفقه"), ("el-Ümm", "الأم للشافعي"),
    ("es-Sîretü'n-nebeviyye", "السيرة النبوية لابن هشام"), ("Makālâtü'l-İslâmiyyîn", "مقالات الإسلاميين واختلاف المصلين"),
    ("Keşfü'l-esrâr", "كشف الأسرار عن أصول فخر الإسلام البزدوي"), ("Tertîbü'l-medârik", "ترتيب المدارك وتقريب المسالك"),
    ("et-Ta'rîfât", "التعريفات"), ("Şerhu'l-Akāidi'n-Nesefiyye", "شرح العقائد النسفية"), ("Riyâzü's-sâlihîn", "رياض الصالحين"),
    ("Usûl", "أصول السرخسي"), ("Muhtasar-ı Kudûrî", "مختصر القدوري في الفقه الحنفي"), ("Tefsîr", "تفسير الرازي"),
    ("el-Ma'âlim", "المعالم"), ("Keşf", "كشف"), ("el-Milel tercümesi", "الملل"), ("Keşfü'l Esrâr", "كشف الأسرار"), ("Zemmü'l-hevâ", "ذم الهوى")])
def test_eser_adlari_iki_alfabede_taninir(ad, arapca):
    assert mukabele.ad_benzer(ad, arapca)
    assert not mukabele.ad_benzer(ad, "تاج اللغة") and not mukabele.ad_benzer("el-Muvatta", arapca)
    assert not mukabele.ad_benzer("el-Burhân fî usûli'l-fıkh", arapca)  # "usûl" ve "fıkıh" her kitapta geçer: ortaklık sayılmaz
    assert not mukabele.ad_benzer("el-Udde", "البرهان في أصول الفقه ط")  # sondaki tek harf neşri gösterir
    assert not mukabele.ad_benzer("el-Ümm", "العلل") and not mukabele.ad_benzer("Tabakātü'l-Ümem", "الأم")  # harf-i tarif ve tek ünsüz kelime tutamak değildir


def test_samile_disi_kaynak_bakilmis_sayilmaz(tmp_path, site):
    r = {"eser": "el-Lüma'", "yer": "123", "alinti": "قال", "link": "https://archive.org/details/x"}
    s = mukabele.kayit_dene(r, samile.Depo(tmp_path))
    assert s.durum == "–" and "nasıl doğrulandığı yazılmamış" in s.bulgular[0][1] and not s.kabul
    s = mukabele.kayit_dene({**r, "denetim": "taramadan okundu"}, samile.Depo(tmp_path))
    assert s.kabul == "taramadan okundu" and s.bulgular == [("–", "Şâmile'de değil: taramadan okundu", ())]
    for alan, eksik in (({"link": []}, "link yok"), ({"link": None}, "link yok"), ({"alinti": None}, "alıntı yok"), ({"link": "", "alinti": "…"}, "link yok ve alıntı yok")):
        s = mukabele.kayit_dene({**r, **alan}, samile.Depo(tmp_path))
        assert (s.durum, s.bulgular[0].metin) == ("–", "karşılaştırılamadı: " + eksik)


def test_olu_ve_eksik_baglanti_adresiyle_soylenir(tmp_path, site):
    kayit = {"eser": "el-Milel", "yer": "I, 12", "alinti": "والمذهب لغة الطريق"}
    s = mukabele.dene([{**kayit, "link": AD + "7"}], samile.Depo(tmp_path))[0]
    assert s.bulgular[0].metin == "shamela.ws/book/7/: bağlantıda sayfa numarası yok" and not site.istekler
    depo = samile.Depo(tmp_path)
    for _ in range(2):
        assert mukabele.dene([{**kayit, "link": AD + "7/99"}], depo)[0].bulgular[0].metin.startswith("shamela.ws/book/7/99: Şâmile'de böyle bir sayfa yok")
    assert site.istekler == [AD + "7/99"]  # olmayan sayfa ikinci kez istenmez


# ---------------------------------------------------------------- Unicode ve sûre adları

def test_saygi_ifadeleri_unicode_adlariyla_ayni():
    """Tek harfle yazılan ifadelerin açılımı Unicode'daki adına uyuyor mu (ezberden yazılmasın)?"""
    ses = {"RAHIMAHU ALLAAH": "رحمه الله", "RADI ALLAAHU ANH": "رضي الله عنه", "RADI ALLAAHU ANHAA": "رضي الله عنها",
           "RADI ALLAAHU ANHUM": "رضي الله عنهم", "RADI ALLAAHU ANHUMAA": "رضي الله عنهما", "RADI ALLAAHU ANHUNNA": "رضي الله عنهن",
           "ALAYHI AS-SALAAM": "عليه السلام", "ALAYHIM AS-SALAAM": "عليهم السلام", "ALAYHIMAA AS-SALAAM": "عليهما السلام",
           "ALAYHI AS-SALAATU WAS-SALAAM": "عليه الصلاة والسلام", "ALAYHAA AS-SALAAM": "عليها السلام",
           "TABAARAKA WA-TAAALAA": "تبارك وتعالى", "RAHIMAHUM ALLAAH": "رحمهم الله", "BISMILLAH AR-RAHMAN AR-RAHEEM": "بسم الله الرحمن الرحيم",
           "SUBHAANAHU WA TAAALAA": "سبحانه وتعالى", "AZZA WA JALL": "عز وجل", "SALLALLAAHU ALAYHI WA-AALIH": "صلى الله عليه وآله",
           "QUDDISA SIRRAH": "قدس سره", "SALLALLAHU ALAYHI WAAALIHEE WA-SALLAM": "صلى الله عليه وآله وسلم", "SALAAMUHU ALAYNAA": "سلامه علينا"}
    adli = {c: unicodedata.name(c, "").replace("ARABIC LIGATURE ", "") for c in esle.ACILIM}
    if not all(adli.values()):
        pytest.skip("bu Python'un Unicode sürümü bu harfleri tanımıyor")
    assert {c: ses[ad] for c, ad in adli.items()} == esle.ACILIM


def test_ayet_yeri_yalniz_sure_adiyla_taninir():
    assert len(veri.SURELER_AR) == len(set(veri.SURELER_AR)) == 114
    for s in ("[البقرة: ٥]", "(آل عمران: 5)", "[سورة الحجرات: الآية ١٢]", "[المؤمنون/ ١ - ٣]", "[براءة: ٥]", "[البَقَرَة: ٥، ٧]"):
        assert esle.sade(f"قال {s} ثم") == "قالثم" and not esle.sayilar(f"قال {s} ثم"), s
    for s in ("(سنة: ٥٠٠)", "[باب: ٥]", "(المادة ٦٠)"):
        assert esle.sade(f"قال {s} ثم") != "قالثم", s


# ---------------------------------------------------------------- site

def test_sayfa_bir_kez_indirilir_ve_yalniz_metni_saklanir(tmp_path, site):
    s = samile.Depo(tmp_path).getir(7, 10)
    assert (s.cilt, s.basili, s.eser, s.bolum) == (1, 12, "الملل والنحل", "المقدمة الأولى")
    assert "المحقق" in s.hamis and "المحقق" not in s.govde and "نسخ" not in s.govde
    saklanan = (tmp_path / ".onbellek" / "samile" / "7-10.html").read_text(encoding="utf-8")
    assert "<nav>" not in saklanan and "*" in (tmp_path / ".onbellek" / "samile" / ".gitignore").read_text(encoding="utf-8").split("\n")
    assert samile.Depo(tmp_path, cevrimdisi=True).getir(7, 10) == s and len(site.istekler) == 1
    assert samile.Depo(tmp_path).getir(7, 11).ic and len(site.istekler) == 2


def test_bozuk_onbellek_yeniden_indirilir(tmp_path, site):
    samile.Depo(tmp_path).getir(7, 10)
    saklanan = tmp_path / ".onbellek" / "samile" / "7-10.html"
    for bozuk in (saklanan.read_bytes()[:400], b"\xff\xfe\xd9" + saklanan.read_bytes(), b""):  # yarım kalmış, UTF-8 olmayan, boş dosya
        saklanan.write_bytes(bozuk)
        with pytest.raises(samile.SamileHatasi):
            samile.Depo(tmp_path, cevrimdisi=True).getir(7, 10)
        assert samile.Depo(tmp_path).getir(7, 10).basili == 12
    assert len(site.istekler) == 4


def test_gecici_hatada_yeniden_denenir_olmazsa_bakilamadi_denir(tmp_path, site):
    site.kodlar[AD + "7/10"] = [(503, "", None), (0, "zaman aşımı", None)]
    assert dene(tmp_path, "والمذهب لغة الطريق")[0] == "✓" and len(site.istekler) == 3
    site.kodlar[AD + "7/11"] = (503, "", None)
    durum, bulgu, _ = dene(tmp_path, "الذي ذكرناه آنفا", "I, 13", ["7/11"])
    assert durum == "–" and "ulaşılamadı (HTTP 503)" in bulgu


@pytest.mark.parametrize("cevap", [(403, "", None), (429, "", None), (429, "", 3600)])
def test_site_reddederse_durulur(tmp_path, site, cevap):
    for a in SAYFALAR:
        site.kodlar[AD + "/".join(map(str, a))] = cevap
    depo = samile.Depo(tmp_path)
    depo.indir(SAYFALAR)
    assert 1 <= len(site.istekler) <= 3  # aynı anda yola çıkmış istekler dışında yeni istek gitmez
    with pytest.raises(samile.SamileHatasi, match="reddetti"):
        depo.getir(8, 3)


@pytest.mark.parametrize("cevap", [(503, "", None), (0, "bağlantı yok", None)])
def test_reddeden_sitede_sayac_susar(tmp_path, site, cevap, capsys):
    adresler = [(7, n) for n in range(100, 260)]
    depo = samile.Depo(tmp_path)
    site.kodlar.update({f"{AD}7/{n}": cevap for _, n in adresler})
    depo.indir(adresler, mukabele._ilerleme)
    assert "160 sayfa inecek" in (cikti := capsys.readouterr().out) and "sayfa indi" not in cikti  # inmeyen sayfa indi diye sayılmaz


@pytest.mark.parametrize("cevap", [(503, "", None), (0, "bağlantı yok", None)])
def test_cevap_vermeyen_site_zorlanmaz(tmp_path, site, cevap):
    adresler = [(7, n) for n in range(100, 160)]
    for b, n in adresler:
        site.kodlar[f"{AD}{b}/{n}"] = cevap
    depo = samile.Depo(tmp_path)
    depo.indir(adresler)
    assert len(site.istekler) <= 15  # altmış sayfanın her biri üçer kez istenmez
    with pytest.raises(samile.SamileHatasi, match="cevap vermiyor"):
        depo.getir(7, 10)


def test_siteyi_beklemek_butun_istekleri_bekletir(tmp_path, site, monkeypatch):
    saat, uyku = [100.0], []
    monkeypatch.setattr(samile.time, "monotonic", lambda: saat[0])
    depo = samile.Depo(tmp_path)
    monkeypatch.setattr(samile.time, "sleep", lambda s: s and (uyku.append((round(s, 3), depo._sira.locked())), saat.__setitem__(0, saat[0] + s)))
    site.kodlar[AD + "7/10"] = [(429, "", 7)]
    assert depo.getir(7, 10).basili == 12 and uyku == [(7, True)]  # beklerken sıra tutulur: başka sayfanın isteği de gitmez
    depo._beklet(5)
    depo.getir(7, 11)
    assert uyku == [(7, True), (5, True)]


def test_dusen_sayfalar_art_ardaysa_durulur(tmp_path, site):
    for n in (101, 102, 103, 104, 105, 106, 107):
        site.kodlar[f"{AD}7/{n}"] = (0, "zaman aşımı", None)
    depo, iletiler = samile.Depo(tmp_path), []
    for n in (101, 102, 10, 103, 104, 99, 105, 106, 107):  # araya inen (10) ya da "yok" denen (99) sayfa girince baştan sayılır
        assert not depo.dur
        try:
            depo.getir(7, n)
        except samile.SamileHatasi as e:
            iletiler.append(str(e))
    assert iletiler == ["shamela.ws'e ulaşılamadı (zaman aşımı)"] * 4 + ["Şâmile'de böyle bir sayfa yok (404)"] + ["shamela.ws'e ulaşılamadı (zaman aşımı)"] * 3
    assert depo.dur == "site cevap vermiyor (zaman aşımı); bir süre sonra yeniden deneyin"


def test_hemen_yeniden_dene_diyen_site_de_uc_kezden_cok_istenmez(tmp_path, site):
    site.kodlar[AD + "7/10"] = (429, "", 0)
    with pytest.raises(samile.SamileHatasi, match="reddetti"):
        samile.Depo(tmp_path).getir(7, 10)
    assert len(site.istekler) == 3


def test_indirme_elli_sayfada_bir_haber_verir(tmp_path, site):
    haber = []
    samile.Depo(tmp_path, cevrimdisi=True).indir([(7, 10)], lambda *x: haber.append(x))
    assert not haber and not site.istekler
    depo = samile.Depo(tmp_path)
    depo.indir([(7, 10), *((7, n) for n in range(200, 260))])  # haber istenmeyebilir
    for _ in range(2):  # ikincisinde inecek sayfa kalmamıştır; saklanmış sayfa (10) hiç sayılmaz
        depo.indir([(7, 10), *((7, n) for n in range(100, 200))], lambda *x: haber.append(x))
    assert haber == [(0, 100), (50, 100)]


@pytest.mark.parametrize("baslik, sn", [("7", 7), (None, None), ("Wed, 30 Dec 2026 07:28:00 GMT", None)])
def test_sitenin_istedigi_bekleme_okunur(monkeypatch, baslik, sn):
    def ac(*_, **__):
        raise urllib.error.HTTPError(AD, 429, "", {"Retry-After": baslik}, None)
    monkeypatch.setattr(samile.urllib.request, "urlopen", ac)
    assert samile._istek(AD + "7/10") == (429, "", sn)


@pytest.mark.parametrize("baslik, beklenen", [
    ("ج المقدمة - ص٥ - كتاب الأم - باب البيع - فصل - المكتبة الشاملة", (None, 5, "الأم", "باب البيع - فصل")),   # cildin numarası yok
    ("ج٢ - ص 145 - الأم", (2, 145, "الأم", "")), ("", (None, None, "", ""))])
def test_sayfanin_kunyesi_basliktan_okunur(baslik, beklenen):
    govde = '<div class="nass" data-page-id="1"><p>قال</p></div> <div id="appended_pages">'
    s = samile.coz(8, 1, f"<title>{baslik}</title>{govde}")
    assert (s.cilt, s.basili, s.eser, s.bolum, s.govde) == (*beklenen, "قال")
    with pytest.raises(samile.SamileHatasi, match="metni bulunamadı"):
        samile.coz(8, 1, govde)


def test_dipnot_cizgisiz_de_olsa_govdeden_ayrilir():
    s = samile.coz(8, 1, '<title>x</title><div class="nass" data-page-id="1"><p>قال</p><p class="hamesh">(١) ذكره</p><p>ثم</p></div> <div id="appended_pages">')
    assert (s.govde, s.hamis) == ("قال\nثم", "(١) ذكره")
    s = samile.coz(8, 1, '<title>x</title><div class="nass" data-page-id="1"><hr/><p class="hamesh">(١) ذكره</p></div> <div id="appended_pages">')  # yalnız dipnot
    assert (s.govde, s.hamis) == ("", "(١) ذكره")


def test_curl_yalniz_sertifika_hatasinda_denenir(monkeypatch):
    komutlar = []

    def kos(k, **_):
        komutlar.append(k)
        return subprocess.CompletedProcess(k, 0, b"metin\n200", b"")
    monkeypatch.setattr(samile.shutil, "which", lambda _: "curl")
    monkeypatch.setattr(samile.subprocess, "run", kos)

    def hata(e):
        def ac(*_, **__):
            raise e
        monkeypatch.setattr(samile.urllib.request, "urlopen", ac)
    hata(TimeoutError("zaman aşımı"))
    assert samile._istek(AD + "7/10")[0] == 0 and not komutlar
    hata(urllib.error.URLError(ssl.SSLCertVerificationError("sertifika")))
    assert samile._istek(AD + "7/10") == (200, "metin", None) and "-k" not in komutlar[0] and "--insecure" not in komutlar[0]
    for p, ileti in (((6, b"\n000", b"curl: (6)\n"), "curl: (6)"), ((0, b"metin", b""), "sertifika")):
        monkeypatch.setattr(samile.subprocess, "run", lambda k, p=p, **_: subprocess.CompletedProcess(k, *p))
        kod, metin, bekle = samile._istek(AD + "7/10")
        assert (kod, bekle) == (0, None) and ileti in metin, metin
    monkeypatch.setattr(samile.shutil, "which", lambda _: None)
    monkeypatch.setattr(samile.subprocess, "run", kos)
    assert samile._istek(AD + "7/10")[0] == 0 and len(komutlar) == 1


def test_metni_olmayan_sayfa_gecmez(tmp_path, site):
    site.kodlar[AD + "7/10"] = (200, "<title>Just a moment...</title>", None)
    durum, bulgu, _ = dene(tmp_path, "والمذهب لغة الطريق")
    assert durum == "–" and "metni bulunamadı" in bulgu
    site.kodlar[AD + "7/10"] = (200, SAYFALAR[7, 11], None)  # site istenen değil, başka sayfayı verdi
    assert "metni bulunamadı" in dene(tmp_path, "الذي ذكرناه آنفا")[1]
    durum, bulgu, _ = dene(tmp_path, "والمذهب لغة الطريق", "I, 24", ["7/24"])  # sayfa sitede boş
    assert durum == "–" and "metni sitede boş" in bulgu
    assert not (tmp_path / ".onbellek" / "samile").exists()


# ---------------------------------------------------------------- komut

KITAP = """---
baslik: "Mukabele Sınaması"
acilis_sayfasi: hayır
---

# Bir

Bu görüş *el-Milel*'de geçer: {ar:ذهب إليه إمام من الأئمة}. Şu ibare ise kaynakta yoktur: {ar:كلام ليس في الكتاب}.

::: alinti Şehristânî, *el-Milel*, I, 12
%s

"Mezhep sözlükte yol demektir."
:::

::: izah Mezhep ne demek?
Şehristânî bunu böyle tarif eder (*el-Milel*, I, 12).
:::
"""
DEFTER = """kayitlar:
  - eser: el-Milel
    yer: "I, 12"
    yazar: Şehristânî
    link: "%s7/10"
    nakil: yok
    alinti: "%s"
"""


def kutu(kaynak, metin, son="", tur="soz"):
    bas = f"Birisi{kaynak and ' | ' + kaynak}" if tur == "soz" else kaynak
    return f'\n::: {tur} {bas}\n{metin}\n\n"Tercümesi."{son}\n:::\n'


def kur(klasor, kutu, alinti, ek="", alan=""):
    (klasor / "kitap.md").write_text(KITAP % kutu + ek, encoding="utf-8")
    (klasor / "kaynak-defteri.yaml").write_text(DEFTER % (AD, alinti) + alan, encoding="utf-8")
    return klasor / "kitap.md"


def calistir(monkeypatch, capsys, *arglar):
    monkeypatch.setattr(sys, "argv", ["kitap.py", *map(str, arglar)])
    with pytest.raises(SystemExit) as cikis:
        komut.main()
    return cikis.value.code, capsys.readouterr().out


DOGRU = "والمذهب لغة الطريق"


def test_komut_kitabi_ve_defteri_sinar(tmp_path, site, monkeypatch, capsys):
    dogru = DOGRU + " ثم صار"
    yol = kur(tmp_path, dogru, dogru)
    kod, cikti = calistir(monkeypatch, capsys, "mukabele", yol)
    assert kod == 0 and "✓ defter: 1 kayıt sayfasında aynen var, 0 uymuyor" in cikti
    assert "? kitap: 1 kutu kaynağıyla aynı, 0 uymuyor, 0 bakılacak, 0 sınanamadı; satır içi 1 ibare kaynakta var, 1 ibare bulunamadı" in cikti
    rapor = (tmp_path / "cikti" / "mukabele-raporu.md").read_text(encoding="utf-8")
    assert "كلام ليس في الكتاب" in rapor and "| Şehristânî, el-Milel | الملل والنحل | 7 | 1 |" in rapor
    # defter doğru, kitapta basılan bozuk
    kod, cikti = calistir(monkeypatch, capsys, "mukabele", kur(tmp_path, "والمذهب لغة السبيل ثم صار", dogru))
    assert kod == 1 and "✓ defter" in cikti and "✗ kitap" in cikti and "«السبيل»" in cikti
    assert len(site.istekler) <= 4  # sayfa bir kez, komşuları yalnız uymayan söz için


@pytest.mark.parametrize("ek, isaret, soz", [
    (kutu("*el-Milel*, I, 12", "ذهب إليه إمام من الأئمة"), "?", ""),                                            # yalnız satır içi ibare
    (kutu("*el-Milel*, I, 45", "ذهب إليه إمام من الأئمة"), "?", "söz defterde başka yerde kayıtlı: Şehristânî, el-Milel, I, 12"),
    (kutu("*el-Milel*, II, 12", "ذهب إليه إمام من الأئمة"), "?", "söz defterde başka yerde kayıtlı"),
    (kutu("*Başka Eser*, s. 3", "ذهب إليه إمام من الأئمة"), "?", "kutuda yazılan eserin defterde kaydı yok, söz şu kayıtta: Şehristânî, el-Milel, I, 12"),
    (kutu("Bağdâdî, *el-Milel*, I, 12", "ذهب إليه إمام من الأئمة"), "?", "kutuda yazar «Bağdâdî», defterde «Şehristânî»"),
    (kutu("Ebü'l-Feth eş-Şehristânî, *el-Milel*, I, 12", "ذهب إليه إمام من الأئمة"), "?", ""),                   # aynı kişinin uzun adı
    (kutu("*el-Milel ve'n-nihal*, I, 12", "ذهب إليه إمام من الأئمة"), "?", "kutuda yazılan eserin defterde kaydı yok"),  # adı defterdeki gibi yazılmalı
    (kutu("*el-Milel*, cilt IX, sayfa 999", "ذهب إليه إمام من الأئمة"), "?", "kutuda yazılan «cilt IX, sayfa 999» sınanmadı"),
    (kutu("*el-Milel*, dokuzuncu cilt, 999. sayfa", "ذهب إليه إمام من الأئمة"), "?", "999. sayfa» sınanmadı"),
    (kutu("*el-Milel*, I, 12, 45", "ذهب إليه إمام من الأئمة"), "?", "kutuda yazılan «I, 45» sınanmadı: söz orada görülmedi, defterde de kaydı yok"),
    (kutu("*el-Milel*, I, 12–45", "ذهب إليه إمام من الأئمة"), "?", "kutuda yazılan «I, 45» sınanmadı"),
    (kutu("*el-Milel*, I, 12 (nr. 999)", "ذهب إليه إمام من الأئمة"), "?", "kutuda yazılan «nr. 999» sınanmadı"),
    (kutu("*el-Milel*, I, 12; Bağdâdî, *el-Fark*, s. 19", "ذهب إليه إمام من الأئمة"), "?", "kutuda yazılan «el-Fark, s. 19» sınanmadı"),
    (kutu("*el-Milel*, I, 12; IX, 999", "ذهب إليه إمام من الأئمة"), "?", "kutuda yazılan «IX, 999» sınanmadı"),
    (kutu("*el-Milel*, 12", "ذهب إليه إمام من الأئمة"), "?", ""),                                               # cildi yazılmamış, sayfası tutuyor
    (kutu("*el-Milel*, I, 12 (Kahire, 1387)", "ذهب إليه إمام من الأئمة"), "?", ""),                             # neşir yılı yer değildir
    (kutu("*el-Milel*, I, 12", "ذهب {tereddut:okunuşu hocaya sorulacak} إليه {lugat:إمام|önder} من {{الأئمة|imam}}"), "?", ""),  # kitabın kendi işaretleri
    (kutu("*el-Milel*, I, 45", "قال شيئا آخر بعيدا"), "–", "kaynağın bu yeri defterde kayıtlı değil"),
    (kutu("*Başka Eser*, s. 3", "قال شيئا آخر بعيدا"), "–", "kaynağın defterde kaydı yok"),
    (kutu("*el-Milel*, I, 12", "قال شيئا آخر بعيدا"), "✗", "benzeri de yok"),
    (kutu("*el-Milel*, I, 12", "المصنف والمذهب لغة الطريق"), "?", ""),
    (kutu("*el-Milel*, I, 12", "صار حقيقة عرفية"), "?", "saygı ifadesi farkı"),
    (kutu("", "ذهب إليه إمام من الأئمة", "[^a]") + "\n[^a]: Şehristânî (ö. 548/1153), *el-Milel*, I, 12.\n", "?", ""),  # kaynağı dipnotta
    (kutu("", "بسم الله الرحمن الرحيم", tur="ortala"), "?", ""),                                               # alıntı olmayan kutu, kaynağı yok
    (kutu("Mezhep", "المذهب", tur="kavram"), "?", ""),
    (kutu("Mezhep", "المذهب الذي لا يوجد", tur="kavram"), "?", "satır içi 1 ibare kaynakta var, 2 ibare bulunamadı"),
])
def test_basilan_kutunun_kaynagi_ve_yeri(tmp_path, site, monkeypatch, capsys, ek, isaret, soz):
    kod, cikti = calistir(monkeypatch, capsys, "mukabele", kur(tmp_path, DOGRU, DOGRU, ek))
    assert f"{isaret} kitap: " in cikti and kod == (isaret != "?"), cikti
    assert soz in cikti if soz else "0 uymuyor, 0 bakılacak, 0 sınanamadı; satır içi 1 ibare kaynakta var, 1 ibare bulunamadı" in cikti, cikti


def test_kutudaki_yazar_farkini_ve_ikinci_yeri_not_ya_da_kayit_kapatir(tmp_path, site, monkeypatch, capsys):
    soz = "ذهب إليه إمام من الأئمة"
    for kaynagi, alan, bak in (("Bağdâdî, *el-Milel*, I, 12", '    denetim: "sözü Bağdâdî de nakleder"\n', 0), ("Bağdâdî, *el-Milel*, I, 12", '    denetim: "sözü başkası da nakleder"\n', 1),
                               ("*el-Milel*, I, 12, 45", '    denetim: "s. 45 yalnız Türkçede anlatıldı"\n', 0), ("*el-Milel*, I, 12, 45", '    denetim: "45 satır"\n', 1),
                               # ikinci yerin kaydı varsa orada sınanmıştır
                               ("*el-Milel*, I, 12; II, 5", f'  - {{eser: el-Milel, yer: "II, 5", yazar: Şehristânî, link: "{AD}7/12", nakil: yok, alinti: "ثم الكلام في الإرادة"}}\n', 0)):
        kod, cikti = calistir(monkeypatch, capsys, "mukabele", kur(tmp_path, DOGRU, DOGRU, kutu(kaynagi, soz), alan))
        assert kod == 0 and f"{2 - bak} kutu kaynağıyla aynı, 0 uymuyor, {bak} bakılacak" in cikti, cikti


def test_iki_kayda_dayanan_kutu_ikisinde_birden_aranir(tmp_path, site, monkeypatch, capsys):
    ek = f'  - {{eser: el-Milel, yer: "I, 20", yazar: Şehristânî, link: "{AD}7/20", nakil: yok, alinti: "ولا يجوز بيع الكلب عند جمهور العلماء إلا لضرورة"}}\n'
    for soz, isaret, bulgu in ((f"{DOGRU} … ولا يجوز بيع الكلب", "?", "0 uymuyor, 1 bakılacak"), (f"{DOGRU} … ولا يجوز بيع الكلب عند جمهور العلماء إلا لضرورة", "?", "0 uymuyor, 0 bakılacak"),
                               (f"{DOGRU} … ولا يصح بيع الكلب عند جمهور العلماء", "✗", "alıntıda «يصح», sayfada «يجوز»")):
        kod, cikti = calistir(monkeypatch, capsys, "mukabele", kur(tmp_path, DOGRU, DOGRU, kutu("*el-Milel*, I, 12, 20", soz), ek))
        assert f"{isaret} kitap: " in cikti and bulgu in cikti and kod == (isaret == "✗"), cikti


def test_samile_disi_kutu_ayri_sayilir(tmp_path, site, monkeypatch, capsys):
    """Kaynağı Şâmile'de olmayan kutu yalnız defterdeki alıntıyla karşılaştırılmıştır: "kaynağıyla aynı" denmez."""
    kayit = '  - {eser: el-Lüma\', yer: "s. 123", yazar: Eş\'arî, link: "https://archive.org/details/x", nakil: yok, alinti: "الإيمان هو التصديق بالله"%s}\n'
    kayit = kayit.replace("el-Lüma\'", '"el-Lüma\'"').replace("Eş\'arî", '"Eş\'arî"')
    ek = kutu("*el-Lüma'*, s. 123", "الإيمان هو التصديق بالله")
    kod, cikti = calistir(monkeypatch, capsys, "mukabele", kur(tmp_path, DOGRU, DOGRU, ek, kayit % ', denetim: "taramadan okundu"'))
    assert kod == 0 and "0 bakılacak, 1 Şâmile dışı (notu var, burada bakılmadı)" in cikti, cikti
    assert "? kitap: 1 kutu kaynağıyla aynı, 1 kutu Şâmile dışı (yalnız defterdeki alıntıyla aynı), 0 uymuyor, 0 bakılacak, 0 sınanamadı" in cikti, cikti
    kod, cikti = calistir(monkeypatch, capsys, "mukabele", kur(tmp_path, DOGRU, DOGRU, ek, kayit % ""))
    assert kod == 1 and "1 KAYDA BAKILAMADI" in cikti and "– kitap: 1 kutu kaynağıyla aynı, 0 uymuyor, 0 bakılacak, 1 sınanamadı" in cikti, cikti
    assert "nasıl doğrulandığı yazılmamış: yalnız defterdeki alıntıyla karşılaştırıldı" in cikti
    kod, cikti = calistir(monkeypatch, capsys, "mukabele", kur(tmp_path, DOGRU, DOGRU, ek.replace("هو التصديق", "هو الإقرار"), kayit % ', denetim: "taramadan okundu"'))
    assert kod == 1 and "✗ kitap: " in cikti and "alıntıda «الإقرار», sayfada «التصديق»" in cikti, cikti


def test_acilis_sayfasindaki_dualar_sinanmaz(tmp_path, site, monkeypatch, capsys):
    yol = kur(tmp_path, DOGRU, DOGRU)
    once = calistir(monkeypatch, capsys, "mukabele", yol)[1]
    yol.write_text(yol.read_text(encoding="utf-8").replace("acilis_sayfasi: hayır\n", ""), encoding="utf-8")
    assert kaynak.oku(yol, cevrimdisi=True).acilis  # skill'in kendi açılış sayfası eklendi
    assert [x for x in calistir(monkeypatch, capsys, "mukabele", yol)[1].split("\n") if "kitap:" in x] == [x for x in once.split("\n") if "kitap:" in x]


def test_kutuda_yazilan_sayfa_sozun_sayfasi_olmali(tmp_path, site, monkeypatch, capsys):
    """Kayıt iki sayfayı tutuyor (I, 12–13); kutu sözün bulunduğu sayfayı yazmalı."""
    ek = f'  - {{eser: el-Milel, yer: "I, 12–13", yazar: Şehristânî, link: ["{AD}7/10", "{AD}7/11"], nakil: yok, alinti: "الأولى في العدد الذي ذكرناه آنفا وهذه القاعدة"}}\n'
    for yer, soz, isaret, bulgu in (("I, 13", "الأولى في العدد", "✗", "kutuda yazılan yer uymuyor: söz I, 12 sayfasında"),
                                    ("I, 13", "وهذه القاعدة أربع", "?", ""), ("I, 12–13", "الأولى في العدد الذي ذكرناه", "?", ""),
                                    ("I, 13", "الأولى في العدد الذي ذكرناه", "?", "kutuda yazılan yer sözün bir kısmını tutmuyor: o kısım I, 12 sayfasında")):
        yol = kur(tmp_path, DOGRU, DOGRU, kutu(f"*el-Milel*, {yer}", soz), ek)
        kod, cikti = calistir(monkeypatch, capsys, "mukabele", yol)
        assert f"{isaret} kitap: " in cikti and kod == (isaret == "✗") and bulgu in cikti, cikti
        assert bulgu or "2 kutu kaynağıyla aynı, 0 uymuyor, 0 bakılacak" in cikti
    # Söz, yazılan yerin kaydında yoksa defterin öteki kayıtlarında aranır
    ek = f'  - {{eser: el-Milel, yer: "II, 5", yazar: Şehristânî, link: "{AD}7/12", nakil: yok, alinti: "ثم الكلام في الإرادة"}}\n'
    kod, cikti = calistir(monkeypatch, capsys, "mukabele", kur(tmp_path, DOGRU, DOGRU, kutu("*el-Milel*, I, 12", "ثم الكلام في الإرادة والقدرة"), ek))
    assert kod == 0 and "söz defterde başka yerde kayıtlı: Şehristânî, el-Milel, II, 5" in cikti, cikti
    # Hadiste bab numarası sayfa sanılmaz, hadis numarası sözün üstündekiyle karşılaştırılır
    ek = f'  - {{eser: Sünen, yer: "Sünnet, 15 (nr. 4676)", yazar: Ebû Dâvûd, link: "{AD}8/3", nakil: yok, alinti: "الإيمان بضع وسبعون"}}\n'
    for kaynagi, bulgu in (('Ebû Dâvûd, "Sünnet", 15 (nr. 4676)', "0 uymuyor, 0 bakılacak"), ('Ebû Dâvûd, "Sünnet", nr. 4682', "söz defterde başka yerde kayıtlı")):
        kod, cikti = calistir(monkeypatch, capsys, "mukabele", kur(tmp_path, DOGRU, DOGRU, kutu(kaynagi, "الإيمان بضع وسبعون", tur="hadis"), ek))
        assert kod == 0 and bulgu in cikti, cikti


def test_satir_ici_ibare_tam_kelimeyle_aranir_yazim_farki_gosterilir(tmp_path, site, monkeypatch, capsys):
    ek = "\nBiri {ar:مذهب لغة الطريق}, öbürü {ar:والمسألة الاولى}, öbürü {ar:رضي الله عنه}.\n"
    kod, cikti = calistir(monkeypatch, capsys, "mukabele", kur(tmp_path, DOGRU, DOGRU, ek))
    assert kod == 0 and "satır içi 1 ibare kaynakta var, 1 ibare yazım ya da hareke farkıyla var, 2 ibare bulunamadı" in cikti, cikti
    rapor = (tmp_path / "cikti" / "mukabele-raporu.md").read_text(encoding="utf-8")
    assert "alıntıda «الاولى», sayfada «الأولى»" in rapor and "مذهب لغة الطريق" in rapor and "رضي الله عنه" not in rapor


def test_satir_ici_ibarenin_sayisi_da_sinanir_yanlis_alinti_tanik_olmaz(tmp_path, site, monkeypatch, capsys):
    kod, cikti = calistir(monkeypatch, capsys, "mukabele", kur(tmp_path, DOGRU, DOGRU, "\nHadis {ar:ستفترق أمتي على 72 فرقة} diye gelir, {ar:على 73 فرقة} de denir.\n"))
    rapor = (tmp_path / "cikti" / "mukabele-raporu.md").read_text(encoding="utf-8")
    assert "satır içi 2 ibare kaynakta var, 2 ibare bulunamadı" in cikti and "ستفترق أمتي على ٧٢ فرقة (kaynakta sayısı 73)" in rapor, cikti
    # Defterdeki yanlış alıntı, aynı yanlışın kitapta "var" görünmesine yol açmaz
    ek = "\nTarif {ar:لغة السبيل ثم صار} diye geçer.\n"
    for alinti, bulunmayan in (("والمذهب لغة السبيل ثم صار", 2), (DOGRU, 2)):
        assert f"satır içi 1 ibare kaynakta var, {bulunmayan} ibare bulunamadı" in calistir(monkeypatch, capsys, "mukabele", kur(tmp_path, DOGRU, alinti, ek))[1]


def test_defterdeki_not_kutudaki_farki_da_anarsa_aciklar(tmp_path, site, monkeypatch, capsys):
    kutudaki, sayfadaki = DOGRU + " … والمسئلة الأولى في العدد", "والمسألة الأولى في العدد"
    for alan, bak in (("", 1), ('    denetim: "«مسئلة» ve «والمسألة» bugünkü yazıma çevrildi"\n', 0), ('    denetim: "«والمذهب» harekesizdir"\n', 1)):
        kod, cikti = calistir(monkeypatch, capsys, "mukabele", kur(tmp_path, kutudaki, sayfadaki, alan=alan))
        assert kod == 0 and f"0 uymuyor, {bak} bakılacak, 0 sınanamadı" in cikti and ("yazım farkı" in cikti) == bool(bak), cikti
    yol = kur(tmp_path, DOGRU, "والمذهب لغة الطريف", alan='    dizgi_hatasi: "لغة الطريق = لغة الطريف"\n    denetim: "basılı nüshada «الطريف»"\n')
    assert "✓ defter: 1 kayıt sayfasında aynen var (1 tanesinin farkı defterde açıklanmış), 0 uymuyor" in calistir(monkeypatch, capsys, "mukabele", yol)[1]


def test_tek_isaretin_acilimindan_kirpilan_harfler_soz_sayilmaz():
    """ﷺ on altı harfe açılır, sonuncusu م'dir: «ﷺ كانت» içinde «لم كانت» aranırsa eskiden boş eşleşme döner, komut çökerdi."""
    m = esle.Metin([samile.Sayfa(1, 1, govde="إن أحكام النبي ﷺ كانت ظاهرة")])
    assert esle.bul("لم كانت", m) is None and esle.bul("النبي صلى", m) is None
    for soz in ("النبي ﷺ كانت", "ﷺ كانت ظاهرة", "النبي صلى الله عليه وسلم كانت"):
        y = esle.bul(soz, m)
        assert y and esle.esler(soz, m, y) and esle.sayi_farki(soz, m, esle.esler(soz, m, y)) == ([], []), soz
    assert esle.bul("ﷺ", esle.Metin([samile.Sayfa(1, 1, govde="ﷺ")])) == (0, 0, False)


# ---------------------------------------------------------------- kutunun kaynağı ve ibareler, komutsuz

def kayit(alinti, yer="I, 12", link="7/10", eser="el-Milel", yazar="Şehristânî", **alan):
    return {"eser": eser, "yazar": yazar, "yer": yer, "link": link if "//" in link else [AD + x for x in link.split()], "alinti": alinti, **alan}


def kitapta(klasor, govde, *kayitlar):
    """Bu gövdeli kitap ve bu kayıtlar → ([(kutunun durumu, bulguları)], (aynen geçen ibare sayısı, farklı yazılanlar, bulunamayanlar))"""
    (klasor / "kitap.md").write_text(f'---\nbaslik: "Sınama"\nacilis_sayfasi: hayır\n---\n\n# Bir\n\n{govde}\n', encoding="utf-8")
    k, depo, kayitlar = kaynak.oku(klasor / "kitap.md", cevrimdisi=True), samile.Depo(klasor), list(kayitlar)
    aynen, yazim, yok = mukabele.ibare_dene(k, kayitlar, mukabele.dene(kayitlar, depo), depo)
    return [(s.durum, " / ".join(b.metin for b in s.bulgular)) for s in mukabele.basilan_dene(k, kayitlar, depo)], (aynen, [f for *_, f in yazim], [x[1:] for x in yok])


SOZ, HADIS = "ذهب إليه إمام من الأئمة", "الإيمان بضع وسبعون"


@pytest.mark.parametrize("kaynagi, alinti, kayitlar, beklenen", [  # beklenen: kutunun bulgusu; işareti yoksa kutu bulgusuz geçer
    ("*el-Milel*, I, 5", SOZ, [kayit(DOGRU)], "? söz defterde başka yerde kayıtlı: Şehristânî, el-Milel, I, 12"),   # kaydın sayfası değil: "uymuyor" denmez
    ("*el-Milel*, I, 5", "ستفترق أمتي على 72 فرقة", [kayit(DOGRU)],                                              # başka yerdeki sözün sayısı da sınanır
     "✗ alıntıdaki sayı sayfanın bu yerinde yok: 72 (sayfada 73) / söz defterde başka yerde kayıtlı: Şehristânî, el-Milel, I, 12"),
    ("*el-Milel*", SOZ, [kayit(DOGRU)], ""),                                                                    # yeri yazılmamış
    ("*el-Milel*, Mukaddime 1", SOZ, [kayit(DOGRU)], "? kutuda yazılan «el-Milel, Mukaddime 1» sınanmadı"),
    ("*el-Milel*, cilt IX, sayfa 999", SOZ, [kayit(DOGRU, None)], "? kutuda yazılan «cilt IX, sayfa 999» sınanmadı"),   # kayıtta yer yazılmamış
    ("*Sünen*", HADIS, [kayit(HADIS, "s. 219", "8/3", "Sünen", "Ebû Dâvûd")], ""),                               # yeri yazılmamış: numara da sorulmaz
    ('Müslim, "Îmân", 1 (nr. 8)', SOZ, [kayit(DOGRU)], "? kutuda yazılan eserin defterde kaydı yok, söz şu kayıtta: Şehristânî, el-Milel, I, 12"),
    ('el-Milel, "Mukaddime", 1 (I, 12)', SOZ, [kayit(DOGRU)], ""),                                               # kitap yazarının değil kendi adıyla anılmış
    ('Müslim, "Îmân", 1 (I, 12)', SOZ, [kayit(DOGRU, eser="Sahîhu Müslim", yazar="")], ""),                      # kayıtta yazar yazılmamış
    ("Müslim, *Sahîhu Müslim*, I, 12", SOZ, [kayit(DOGRU, eser="Sahîhu Müslim", yazar="")], ""),
    # hadis: kutuda ya da kayıtta yalnız biri (sayfa, numara) yazılmış olabilir
    ("*Sünen*, s. 219 (nr. 4676)", HADIS, [kayit(HADIS, "nr. 4676", "8/3", "Sünen", "Ebû Dâvûd")], ""),
    ("*Sünen*, s. 219", HADIS, [kayit(HADIS, "s. 219 (nr. 4676)", "8/3", "Sünen", "Ebû Dâvûd")], ""),
    ("*Sünen*, nr. 4682", HADIS, [kayit(HADIS, "s. 219", "8/3", "Sünen", "Ebû Dâvûd")], "✗ kutuda yazılan yer uymuyor: söz nr. 4676 altında"),
    ("*Sünen*, nr. 4682", HADIS, [kayit(HADIS, "s. 219", "8/3", "Sünen", "Ebû Dâvûd", denetim="bu neşirde nr. 4676")], "✓ kutuda yazılan yer uymuyor: söz nr. 4676 altında"),
    ("*Sünen*, IX s. 219", HADIS, [kayit(HADIS, "IX s. 219", "8/3", "Sünen", "Ebû Dâvûd")], ""),                 # okunamayan yer kayıtta sorulur
    # iki kaynak
    ("Şehristânî, *el-Milel*, I, 12; Ebû Dâvûd, *Sünen*, s. 219", f"{SOZ} … {HADIS}", [kayit(DOGRU), kayit(HADIS, "s. 219", "8/3", "Sünen", "Ebû Dâvûd")], ""),
    ("Şehristânî, *el-Milel*, I, 12; Ebû Dâvûd, *Sünen*, s. 13", "وهذه القاعدة أربع", [kayit(DOGRU + " … الذي ذكرناه آنفا", "I, 12–13", "7/10 7/11")],
     "✗ kutuda yazılan yer uymuyor: söz I, 13 sayfasında"),                                                       # öbür eserin sayfası bu eserinki sayılmaz
    ('Ebû Dâvûd, "Sünnet", 15 (nr. 4676); Müslim, "Îmân", 1 (nr. 99)', HADIS, [kayit(HADIS, "nr. 4676", "8/3", "Sünen", "Ebû Dâvûd")],
     "? kutuda yazılan «Müslim, nr. 99» sınanmadı: söz orada görülmedi, defterde de kaydı yok"),
    ("*el-Milel*, I, 12, 219", SOZ, [kayit(DOGRU), kayit(HADIS, "I, 219", "8/3", "Sünen", "Ebû Dâvûd")], "? kutuda yazılan «I, 219» sınanmadı"),
    ("Şehristânî, *el-Milel*, I, 5; Ebû Dâvûd, *Sünen*, s. 12", SOZ, [kayit(DOGRU), kayit(HADIS, "s. 219", "8/3", "Sünen", "Ebû Dâvûd")],
     "? söz defterde başka yerde kayıtlı: Şehristânî, el-Milel, I, 12"),                                            # 12, öbür eserin sayfası olarak yazılmış
    ("Bağdâdî, *Sünen*, s. 219; Şehristânî, *el-Milel*, I, 12", SOZ, [kayit(DOGRU), kayit(HADIS, "s. 219", "8/3", "Sünen", "Ebû Dâvûd")],
     "? kutuda yazar «Bağdâdî», defterde «Ebû Dâvûd»"),                                                             # söz öbür kaynağın kaydında bulunsa da
    ("Ebû Dâvûd, *Sünen*, s. 219; Şehristânî, *el-Milel*, I, 12", SOZ, [kayit(DOGRU), *(kayit(HADIS, "s. 219", "8/3", "Sünen", x) for x in ("Nesâî", "Ebû Dâvûd"))], ""),  # aynı adlı iki eser
    ("Şehristânî, *el-Milel*, I, 12", SOZ, [kayit(DOGRU), kayit("والفرع الثاني في الصفات", "I, 14", "7/11", yazar="Bağdâdî")], ""),   # aynı adlı iki eser: söz
    ("Bağdâdî, *el-Milel*, I, 12", SOZ, [kayit(DOGRU), kayit("والفرع الثاني في الصفات", "I, 14", "7/11", yazar="Bağdâdî")],           # hangisinin kaydındaysa o
     "? kutuda yazar «Bağdâdî», defterde «Şehristânî»"),
    ("Ebû Bekir, *Sünen*, s. 219", HADIS, [kayit(HADIS, "s. 219", "8/3", "Sünen", "Ebû Dâvûd", denetim="Ebû Hanîfe'den nakil")],
     "? kutuda yazar «Ebû Bekir», defterde «Ebû Dâvûd» (denetim notu bunu anmıyor)"),
    ("Bağdâdî, *el-Milel*, I, 12, 14", f"{SOZ} … والفرع الثاني في الصفات", [kayit(DOGRU), kayit("والفرع الثاني في الصفات", "I, 14", "7/11")],
     "? kutuda yazar «Bağdâdî», defterde «Şehristânî»"),
    # Şâmile dışı
    ("*el-Lüma'*, 5, 9", "العلم صفة قائمة … والقدرة صفة أخرى", [kayit(x, y, "https://archive.org/details/x", "el-Lüma'", "Eş'arî", denetim="taramadan okundu")
                                                                 for x, y in (("العلم صفة قائمة", "5"), ("والقدرة صفة أخرى", "9"))],
     "✓ Şâmile'de değil: yalnız defterdeki alıntıyla karşılaştırıldı / Şâmile'de değil: yalnız defterdeki alıntıyla karşılaştırıldı"),
    ("*el-Milel*, I, 12", DOGRU, [kayit(DOGRU, link="https://archive.org/details/x", denetim="taramadan okundu"), kayit(DOGRU)], ""),  # Şâmile'deki sayfa yeğlenir
])
def test_kutu_altinda_yazilan_kaynagin_kaydiyla_sinanir(tmp_path, site, kaynagi, alinti, kayitlar, beklenen):
    (sonuc,), _ = kitapta(tmp_path, kutu(kaynagi, alinti), *kayitlar)
    assert " ".join(sonuc).strip().startswith(beklenen or "✓") and (beklenen or sonuc == ("✓", "")), sonuc
    assert "sınanmadı" not in sonuc[1] or beklenen[0] == "?"  # yeri uymayan kutuda ayrıca "sınanmadı" denmez
    assert sonuc[1].count("kutuda yazar") <= 1  # aynı fark, dayandığı kayıt kadar yinelenmez
    assert not [x for x in site.istekler if "/0/" in x]  # defterdeki alıntının komşu sayfası olmaz


def test_kutudaki_yer_kendi_eserinin_sayfasidir(tmp_path, site, monkeypatch):
    """İki kaynaklı kutuda bir eserin sayfası öbürününki sayılmaz."""
    monkeypatch.setitem(SAYFALAR, (9, 1), sayfa_html(1, "قال والأصل في الأشياء الإباحة ثم ذكر الخلاف", basili=12))
    monkeypatch.setitem(SAYFALAR, (9, 2), sayfa_html(2, "ثم قال والأصل في الأشياء الإباحة ثم ذكر الدليل وهذه القاعدة أربع", basili=13))
    monkeypatch.setitem(SAYFALAR, (8, 7), sayfa_html(7, "حدثنا زهير قال الطهور شطر الإيمان والصلاة نور", cilt=None, basili=12, eser="سنن أبي داود"))
    monkeypatch.setitem(SAYFALAR, (8, 8), sayfa_html(8, "حدثنا زهير قال الدين النصيحة لله ولرسوله", cilt=None, basili=13, eser="سنن أبي داود"))
    milel = kayit("قال والأصل في الأشياء الإباحة … وهذه القاعدة أربع", "I, 12–13", "9/1 9/2")
    sunen = [kayit(x, y, z, "Sünen", "Ebû Dâvûd") for x, y, z in (("الطهور شطر الإيمان", "s. 12", "8/7"), ("الدين النصيحة لله ولرسوله", "s. 13", "8/8"))]
    for kaynagi, alinti, beklenen in (
            # söz el-Milel'in iki sayfasında da geçiyor: kutuda onun için yazılan 13 seçilir, Sünen'in 12'si değil
            ("*el-Milel*, I, 13; *Sünen*, s. 12", "والأصل في الأشياء الإباحة", ("✓", "")),
            # söz iki kaynağa yayılıyor: el-Milel'in parçası I, 13'te, kutuda 13 yalnız Sünen için yazılmış
            ("*el-Milel*, I, 12; *Sünen*, s. 13", "وهذه القاعدة أربع … الدين النصيحة لله ولرسوله",
             ("?", "kutuda yazılan yer sözün bir kısmını tutmuyor: o kısım I, 13 sayfasında"))):
        assert kitapta(tmp_path, kutu(kaynagi, alinti), milel, *sunen)[0] == [beklenen], kaynagi


def test_ayni_kisi_kisa_ve_uzun_adiyla():
    for x, z in (("Serahsî", "Şemsüleimme es-Serahsî"), ("İbn Hacer", "İbn Hacer el-Askalânî"), ("Ebü'l-Feth eş-Şehristânî", "Şehristânî")):
        assert mukabele._ayni_kisi(x, z) and mukabele._ayni_kisi(z, x)
    for z in ("İbn Kudâme", ""):
        assert not mukabele._ayni_kisi("İbn Hacer", z) and not mukabele._ayni_kisi(z, "İbn Hacer")


def test_kutular_ve_ibareler_kitabin_her_yerinden_toplanir(tmp_path, site):
    for govde, kutular, ibare in (
            ("::: soz *el-Milel*, I, 12\n" + SOZ + "\n:::", 1, 0),                                               # söyleyeni yok, kaynağı başlıkta
            ("::: siir *el-Milel*, I, 12\nذهب إليه إمام || من الأئمة\n:::", 1, 0),                                # beytin iki mısraı
            ("::: ortala\n" + SOZ + "[^a]\n:::\n\n[^a]: Şehristânî, *el-Milel*, I, 12.", 1, 0),                 # kaynağı dipnotunda
            ("::: ortala\n" + SOZ + "\n:::", 0, 1),                                                              # kaynağı yok: ibare sayılır
            ("::: soz Şehristânî | *el-Milel*, I, 12\nMezhep yoldur ({ar:لغة الطريق}).\n:::", 0, 1),             # kutunun Türkçe satırında
            ("::: ayet 112:1\nقل هو الله أحد\n:::", 0, 0),                                                      # âyet ayrıca denetlenir
            ("- " + SOZ + "\n- Mezhep {ar:لغة الطريق} demektir.", 0, 2),
            ("| Terim | Anlam |\n|---|---|\n| {ar:لغة الطريق} | " + SOZ + " |", 0, 2),
            ("Dipnotta[^a] da geçer.\n\n[^a]: Aslı {ar:لغة الطريق}.", 0, 1),
            ("İmam ثم صار {rh} حقيقة der, {ar:على 73 فرقة} de.", 0, 2),                                            # saygı kısaltması ve rakam ibareyi bölmez
            (kutu("*el-Milel*, I, 12", "ثم صار {rh} حقيقة عرفية"), 1, 0)):
        sonuc, (aynen, yazim, yok) = kitapta(tmp_path, govde, kayit(DOGRU))
        assert (sonuc, aynen, yazim, yok) == ([("✓", "")] * kutular, ibare, [], []), govde
    assert mukabele.kitaptan("قال مالك {rh} لا **نعم**") == "قال مالك رَحِمَهُ اللهُ لا  نعم "


def test_kaynagi_yazilmamis_hadis_kutusu_gecmez(tmp_path, site, monkeypatch, capsys):
    kod, cikti = calistir(monkeypatch, capsys, "mukabele", kur(tmp_path, DOGRU, DOGRU, kutu("", "كلام آخر لا يوجد هنا", tur="hadis")))
    assert kod == 1 and "hadis: kaynağı yazılmamış\n      kaynağın defterde kaydı yok: kutudaki Arapça sınanamadı\n" in cikti, cikti


def test_acilis_dosyasindaki_ibare_sayilmaz(tmp_path, site):
    (tmp_path / "acilis.md").write_text("::: soz\nالحمد لله رب العالمين كثيرا\n:::\n\n{ar:والصلاة على النبي}\n", encoding="utf-8")
    yol = kur(tmp_path, DOGRU, DOGRU)
    yol.write_text(yol.read_text(encoding="utf-8").replace("acilis_sayfasi: hayır\n", ""), encoding="utf-8")
    k = kaynak.oku(yol, cevrimdisi=True)
    assert any(b.get("kisim") == "acilis" for b in k.bloklar) and [p for _, p in mukabele.ibareler(k)] == [SOZ, "كلام ليس في الكتاب"] and len(list(mukabele.kutulari(k))) == 1


def test_duzeltilmis_sayfa_kitaba_da_taniktir(tmp_path, site):
    """Dizgi hatası düzeltilmiş kaydın sayfası, aynı sayfanın düz kaydından önce gelir; defterdeki yanlış alıntı ise tanık olmaz."""
    duz = kayit("والمذهب لغة الطريف", dizgi_hatasi="لغة الطريق = لغة الطريف", denetim="basılı nüshada «الطريف»")
    for kayitlar in ([duz, kayit(SOZ)], [kayit(SOZ), duz]):
        kutular, ibare = kitapta(tmp_path, "Yani {ar:لغة الطريف ثم}." + kutu("*el-Milel*, I, 12", "والمذهب لغة الطريف ثم صار"), *kayitlar)
        assert [d for d, _ in kutular] == ["✓"] and ibare == (1, [], []), kutular
    kutular, ibare = kitapta(tmp_path, "Yani {ar:لغة السبيل ثم}." + kutu("*el-Milel*, I, 12", "والمذهب لغة السبيل ثم صار"), kayit("والمذهب لغة السبيل ثم صار"))
    assert kutular[0][0] == "✗" and ibare == (0, [], [("لغة السبيل ثم", "")])


def test_ibarenin_farki_yazilir(tmp_path, site):
    for ibare, sonuc in (("{ar:والمسألة الاولى}", (0, ["alıntıda «الاولى», sayfada «الأولى»"], [])), ("{ar:لُغَةً الطَّرِيقَ}", (0, ["alıntıda «الطَّرِيقَ», sayfada «الطَّرِيقُ»"], [])),
                         ("{ar:لغة 5 الطريق}", (0, [], [("لغة ٥ الطريق", "kaynakta sayısı yok")])), ("{ar:أمتي على فرقة}", (0, [], [("أمتي على فرقة", "kaynakta sayısı 73")])),
                         ("{ar:كلام ليس هنا}", (0, [], [("كلام ليس هنا", "")]))):
        assert kitapta(tmp_path, f"Şu ibare: {ibare}.", kayit(DOGRU))[1] == sonuc, ibare
    # Farkı notla açıklanmış (✓) kaydın yazımı ibareye tanıktır, açıklanmamış olanınki değildir
    for notu, sonuc in (("«والمسألة» ve «الأولى» bugünkü imlâ", (1, [], [])), ("", (0, [], [("والمسئلة الاولى", "")]))):
        assert kitapta(tmp_path, "Şu ibare: {ar:والمسئلة الاولى}.", kayit("والمسئلة الاولى في العدد", denetim=notu))[1] == sonuc
    # Şâmile dışı kayıtların alıntısı, nasıl doğrulandığı yazılmamış olsa da tanıktır: eksiği kendi satırında söylenir
    disi = [kayit(x, "s. 123", "https://archive.org/details/x", "el-Lüma'") for x in ("الإيمان هو التصديق بالله", "والعلم صفة قائمة بالعالم")]
    assert kitapta(tmp_path, "Şu iki ibare: {ar:هو التصديق بالله}, {ar:صفة قائمة بالعالم}.", *disi)[1] == (2, [], [])


# ---------------------------------------------------------------- ekran, rapor

EKRAN = """Mukabele: kaynak-defteri.yaml, 6 kayıt
  ✗ el-Milel, I, 12
      sayfada aynen yok: alıntıda «السبيل», sayfada «الطَّرِيقُ»
  ? el-Milel, I, 20–21
      ? sözün hemen önünde «ولا» var
      ? söz «إلا لضرورة» diye sürüyor
      ? s. 21 için alıntı yok (alıntı s. 20)
  – el-Milel, I, 30
      shamela.ws/book/7/98: shamela.ws'e ulaşılamadı (HTTP 503)
✗ defter: 2 kayıt sayfasında aynen var (1 tanesinin farkı defterde açıklanmış), 1 uymuyor, 1 bakılacak, 1 Şâmile dışı (notu var, burada bakılmadı), 1 KAYDA BAKILAMADI
Kitapta basılan Arapça:
  ✗ satır 18, soz: Birisi, el-Milel, I, 12
      sayfada aynen yok: alıntıda «الدرب», sayfada «الطَّرِيقُ»
  ? satır 24, soz: Birisi, el-Milel, I, 12, 45
      kutuda yazılan «I, 45» sınanmadı: söz orada görülmedi, defterde de kaydı yok
  – satır 30, soz: Birisi, Başka Eser, s. 3
      kaynağın defterde kaydı yok: kutudaki Arapça sınanamadı
✗ kitap: 1 kutu kaynağıyla aynı, 1 kutu Şâmile dışı (yalnız defterdeki alıntıyla aynı), 1 uymuyor, 1 bakılacak, 1 sınanamadı; satır içi 1 ibare kaynakta var, 1 ibare yazım ya da hareke farkıyla var, 2 ibare bulunamadı
"""
RAPOR = """# Mukabele raporu: kaynak-defteri.yaml

## ✗ Düzeltilecekler (defter): 1

- **el-Milel, I, 12** [7/10](https://shamela.ws/book/7/10)
  - ✗ sayfada aynen yok: alıntıda «السبيل», sayfada «الطَّرِيقُ»

## ✗ Düzeltilecekler (kitapta basılan Arapça): 1

- **satır 18, soz: Birisi, el-Milel, I, 12** [7/10](https://shamela.ws/book/7/10)
  - ✗ sayfada aynen yok: alıntıda «الدرب», sayfada «الطَّرِيقُ»

## ? Bakılacaklar (defter): 1

- **el-Milel, I, 20–21** [7/20](https://shamela.ws/book/7/20) [7/21](https://shamela.ws/book/7/21)
  - ? sözün hemen önünde «ولا» var
  - ? söz «إلا لضرورة» diye sürüyor
  - ? s. 21 için alıntı yok (alıntı s. 20)

## ? Bakılacaklar (kitapta basılan Arapça): 1

- **satır 24, soz: Birisi, el-Milel, I, 12, 45** [7/10](https://shamela.ws/book/7/10)
  - ? kutuda yazılan «I, 45» sınanmadı: söz orada görülmedi, defterde de kaydı yok

## – Şâmile'den bakılamayanlar (defter): 2

- **el-Milel, I, 30** [7/98](https://shamela.ws/book/7/98)
  - – shamela.ws/book/7/98: shamela.ws'e ulaşılamadı (HTTP 503)
- **el-Lüma', s. 123** [1](https://archive.org/details/x)
  - – Şâmile'de değil: taramadan okundu

## – Şâmile'den bakılamayanlar (kitapta basılan Arapça): 1

- **satır 30, soz: Birisi, Başka Eser, s. 3**
  - – kaynağın defterde kaydı yok: kutudaki Arapça sınanamadı

## ? Satır içinde, kaynağı defterde görülmeyen ibareler: 2

- dipnot [^a]: على ٧٢ فرقة (kaynakta sayısı 73)
- dipnot [^a]: كلام ليس هنا

## ? Satır içinde, kaynağından başka yazılmış ibareler: 1

- satır 8: alıntıda «الاولى», sayfada «الأولى»

## ✓ Defterde uyanlar: 2

| Kayıt | Parça | Sayfa | Not |
|---|---|---|---|
| el-Milel, I, 12 | 1 | [7/10](https://shamela.ws/book/7/10) |  |
| el-Milel, I, 12 | 1 | [7/10](https://shamela.ws/book/7/10) | saygı ifadesi farkı: sayfadaki «﵀» alıntıda yok; «رحمه الله» bilerek \\| yazılmadı |

## ✓ Kitapta basılan Arapçadan uyanlar: 2

| Kayıt | Parça | Sayfa | Not |
|---|---|---|---|
| satır 12, soz: Birisi, el-Milel, I, 12 | 1 | [7/10](https://shamela.ws/book/7/10) |  |
| satır 36, soz: Birisi, el-Lüma', s. 123 | 1 | [1](https://archive.org/details/x) | Şâmile'de değil: yalnız defterdeki alıntıyla karşılaştırıldı |

## Eserler: defterdeki ad ve bağlantının gittiği kitap

Yanlış yazarın adı ya da başka bir kitaba giden bağlantı burada görünür; bir kez gözle karşılaştırın.

| Defterde | Şâmile'de | Kitap | Kayıt |
|---|---|---|---|
| el-Milel | الملل والنحل | 7 | 4 |
"""


def test_ekran_ve_rapor_butunuyle(tmp_path, site, monkeypatch, capsys):
    site.kodlar[AD + "7/98"] = (503, "", None)
    kayitlar = "".join(f'  - {{eser: el-Milel, yer: "{yer}", link: "{", ".join(AD + x for x in link.split())}", alinti: "{alinti}"{alan}}}\n' for yer, link, alinti, alan in (
        ("I, 12", "7/10", DOGRU, ""), ("I, 12", "7/10", "ثم صار حقيقة عرفية", ', denetim: "«رحمه الله» bilerek | yazılmadı"'), ("I, 12", "7/10", "والمذهب لغة السبيل", ""),
        ("I, 20–21", "7/20 7/21", "يجوز بيع الكلب عند جمهور العلماء", ""), ("I, 30", "7/98", "وهذا كلام طويل", "")))
    kayitlar += '  - {eser: "el-Lüma\'", yer: "s. 123", link: ["https://archive.org/details/x"], alinti: "الإيمان هو التصديق بالله … والعلم صفة", denetim: "taramadan okundu"}\n'
    (tmp_path / "kaynak-defteri.yaml").write_text("kayitlar:\n" + kayitlar, encoding="utf-8")
    kutular = "".join(kutu(*x) for x in (("*el-Milel*, I, 12", DOGRU + " ثم"), ("*el-Milel*, I, 12", "والمذهب لغة الدرب"), ("*el-Milel*, I, 12, 45", "صار ﵀ حقيقة عرفية"),
                                         ("*Başka Eser*, s. 3", "وهذا كلام لا يوجد"), ("*el-Lüma'*, s. 123", "الإيمان هو التصديق بالله")))
    (tmp_path / "kitap.md").write_text("---\nbaslik: Sınama\nacilis_sayfasi: hayır\n---\n\n# Bir\n\nŞu ibare {ar:لغة الطريق} geçer, {ar:والمسألة الاولى} başka yazılmış[^a].\n\n"
                                       "[^a]: Yok: {ar:على 72 فرقة}, {ar:كلام ليس هنا}.\n" + kutular, encoding="utf-8")
    kod, cikti = calistir(monkeypatch, capsys, "mukabele", tmp_path / "kitap.md")
    ekran, _, rapor = cikti.partition("Rapor: ")
    assert kod == 1 and ekran == EKRAN and rapor.startswith(str(tmp_path / "cikti" / "mukabele-raporu.md") + "  (")
    baslik, tarih, *_, kalan = (tmp_path / "cikti" / "mukabele-raporu.md").read_text(encoding="utf-8").split("\n\n", 3)
    assert f"{baslik}\n\n{kalan}" == RAPOR and " · 6 kayıt, 7 alıntı parçası. " in tarih


def test_raporda_bos_baslik_yazilmaz(tmp_path, site, monkeypatch, capsys):
    def basliklar(alinti, link="", alan=""):
        yol = kur(tmp_path, DOGRU, alinti, alan=alan)
        yol.write_text("---\nbaslik: Sınama\nacilis_sayfasi: hayır\n---\n\n# Bir\n\nArapçasız paragraf.\n", encoding="utf-8")
        defter = tmp_path / "kaynak-defteri.yaml"
        defter.write_text(defter.read_text(encoding="utf-8").replace(AD + "7/10", link or AD + "7/10"), encoding="utf-8")
        calistir(monkeypatch, capsys, "mukabele", yol)
        rapor = (tmp_path / "cikti" / "mukabele-raporu.md").read_text(encoding="utf-8")
        return [x[3:] for x in rapor.split("\n") if x.startswith("## ")], rapor
    eserler = "Eserler: defterdeki ad ve bağlantının gittiği kitap"
    assert basliklar(DOGRU)[0] == ["✓ Defterde uyanlar: 1", eserler]
    assert basliklar(DOGRU, "https://archive.org/details/x", "    denetim: taramadan okundu\n")[0] == ["– Şâmile'den bakılamayanlar (defter): 1"]
    adlar, rapor = basliklar(DOGRU, AD + "7")  # sayfası yazılmamış bağlantı
    assert adlar == ["✗ Düzeltilecekler (defter): 1"] and f"[1]({AD}7)" in rapor


TEMIZ = "✓ defter: 1 kayıt sayfasında aynen var, 0 uymuyor, 0 bakılacak"
KUTUSUZ = "kitap: 0 kutu kaynağıyla aynı, 0 uymuyor, 0 bakılacak, 0 sınanamadı; satır içi "


@pytest.mark.parametrize("govde, alinti, alan, kod, ozet", [  # özet: ekranın "Mukabele: …" ile "Rapor: …" arasındaki özet satırları
    ("Arapçasız paragraf.", DOGRU, "", 0, [TEMIZ]),
    ("Arapçasız paragraf.", DOGRU, "    denetim: sayfaya bakıldı\n", 0, [TEMIZ]),                                 # not bir farkı kapatmıyor
    ("Arapçasız paragraf.", "مذهب لغة الطريق", "    denetim: sayfaya bakıldı\n", 0, ["? defter: 0 kayıt sayfasında aynen var, 0 uymuyor, 1 bakılacak"]),
    ("Arapçasız paragraf.", "والمذهب لغة السبيل", "", 1, ["✗ defter: 0 kayıt sayfasında aynen var, 1 uymuyor, 0 bakılacak"]),
    ("Şu ibare: {ar:لغة الطريق}.", DOGRU, "", 0, [TEMIZ, f"✓ {KUTUSUZ}1 ibare kaynakta var, 0 ibare bulunamadı"]),  # kutu yoksa başlığı da yok
    ("Şu ibare: {ar:كلام ليس هنا}.", DOGRU, "", 0, [TEMIZ, f"? {KUTUSUZ}0 ibare kaynakta var, 1 ibare bulunamadı"]),
    ("Şu ibare: {ar:والمسألة الاولى}.", DOGRU, "", 0, [TEMIZ, f"? {KUTUSUZ}0 ibare kaynakta var, 1 ibare yazım ya da hareke farkıyla var, 0 ibare bulunamadı"]),
    (kutu("*el-Milel*, I, 12", SOZ), DOGRU, "", 0,
     [TEMIZ, "Kitapta basılan Arapça:", "✓ kitap: 1 kutu kaynağıyla aynı, 0 uymuyor, 0 bakılacak, 0 sınanamadı; satır içi 0 ibare kaynakta var, 0 ibare bulunamadı"]),
    (kutu("*el-Milel*, I, 5", SOZ), DOGRU, "", 0,
     [TEMIZ, "Kitapta basılan Arapça:", "? kitap: 0 kutu kaynağıyla aynı, 0 uymuyor, 1 bakılacak, 0 sınanamadı; satır içi 0 ibare kaynakta var, 0 ibare bulunamadı"]),
])
def test_ozet_satirlari(tmp_path, site, monkeypatch, capsys, govde, alinti, alan, kod, ozet):
    yol = kur(tmp_path, DOGRU, alinti, alan=alan)
    yol.write_text(f"---\nbaslik: Sınama\nacilis_sayfasi: hayır\n---\n\n# Bir\n\n{govde}\n", encoding="utf-8")
    cikan, cikti = calistir(monkeypatch, capsys, "mukabele", yol)
    satirlar = cikti.split("\n")
    assert cikan == kod and satirlar[0] == "Mukabele: kaynak-defteri.yaml, 1 kayıt" and [x for x in satirlar[1:-2] if x[:1] != " "] == ozet, cikti


def test_ekranda_hatalarin_hepsi_otekilerin_ilk_yirmisi(capsys):
    def yaz(n):
        mukabele.yazdir([mukabele.Sonuc(f"{i}{j}", 1, bulgular=[mukabele.Bulgu(i, "x")], kabul="not" * (i == "✓")) for j in range(n) for i in "✗?–✓"]
                        + [mukabele.Sonuc("Şâmile dışı", 1, bulgular=[mukabele.Bulgu("–", "x")], kabul="not")])
        return capsys.readouterr().out.split("\n")[:-1]
    satirlar = yaz(22)
    assert [sum(x.startswith(f"  {i} {i}") for x in satirlar) for i in "✗?–✓"] == [22, 20, 20, 0] and len(satirlar) == 2 * 62 + 2
    assert "  ? … ve 2 tane daha (raporda)" in satirlar and "  – … ve 2 tane daha (raporda)" in satirlar
    assert len(yaz(20)) == 2 * 60
    for isaret, bulgular, beklenen in (("?", "ab", "  ? ad\n      ✓ a\n      ? b\n"), ("✗", "ab", "  ✗ ad\n      ✓ a\n      ✗ b\n"), ("✗", "b", "  ✗ ad\n      b\n")):
        # notu bir farkı açıklayan kaydın açıklanmamış farkı da yazılır; birden çok bulgu işaretiyle yazılır
        mukabele.yazdir([mukabele.Sonuc("ad", 1, bulgular=[mukabele.Bulgu("✓" if x == "a" else isaret, x) for x in bulgular], kabul="not")])
        assert capsys.readouterr().out == beklenen


def test_indirme_haberi(capsys):
    def yaz(*x):
        mukabele._ilerleme(*x)
        return capsys.readouterr().out
    assert yaz(50, 120) == "  … 50/120 sayfa indi\n" and yaz(0, 50) == ""
    assert "… 51 sayfa inecek, yaklaşık 1 dakika. Yarıda kalırsa" in yaz(0, 51) and all(f"{n} sayfa inecek, yaklaşık 2 dakika" in yaz(0, n) for n in (121, 240))


def test_komut_bakamadigini_gecti_saymaz(tmp_path, site, monkeypatch, capsys):
    yol = kur(tmp_path, DOGRU, DOGRU)
    kod, cikti = calistir(monkeypatch, capsys, "mukabele", yol, "--cevrimdisi")
    assert kod == 1 and "– defter: 0 kayıt sayfasında aynen var" in cikti and "1 KAYDA BAKILAMADI" in cikti and not site.istekler
    assert "– kitap: 0 kutu kaynağıyla aynı" in cikti and "sayfa açılamadı: yalnız defterdeki alıntıyla karşılaştırıldı" in cikti
    kod, cikti = calistir(monkeypatch, capsys, "mukabele", yol, "--defter", tmp_path / "yok.yaml")
    assert (kod, cikti) == (1, f"✗ kaynak defteri bulunamadı: {tmp_path / 'yok.yaml'}\n")
    (tmp_path / "kaynak-defteri.yaml").rename(tmp_path / "baska.yml")
    kod, cikti = calistir(monkeypatch, capsys, "mukabele", yol)
    assert (kod, cikti) == (1, f"✗ kaynak defteri bulunamadı: kaynak-defteri.yaml ne {tmp_path} klasöründe ne denetim/ altında var\n")
    for arglar in ((yol, "--defter", tmp_path / "baska.yml"), (tmp_path / "baska.yml",)):  # adı başka defter yazılarak verilir
        kod, cikti = calistir(monkeypatch, capsys, "mukabele", *arglar)
        assert kod == 0 and cikti.startswith("Mukabele: baska.yml, 1 kayıt\n") and (tmp_path / "cikti" / "mukabele-raporu.md").exists()
    kod, cikti = calistir(monkeypatch, capsys, "mukabele", tmp_path / "kitab.md")  # adı yanlış yazılmış kitap
    assert kod == 1 and "dosya bulunamadı" in cikti and "✓" not in cikti


@pytest.mark.parametrize("defter, soz", [
    ("", "kayıt yok"), ("kayıtlar:\n  - {eser: x}\n", "kayıt yok"), ("kayitlar: []\n", "kayıt yok"), ("kayitlar: 5\n", "liste değil"),
    ("kayitlar:\n  - el-Milel\n", "1. kayıt okunamadı"), ("kayitlar: [\n", "okunamadı"),
    (DEFTER % (AD, DOGRU) + "  - el-Milel\n", "2. kayıt okunamadı")])
def test_bos_ya_da_bozuk_defter_gecmez(tmp_path, site, monkeypatch, capsys, defter, soz):
    yol = kur(tmp_path, DOGRU, DOGRU)
    (tmp_path / "kaynak-defteri.yaml").write_text(defter, encoding="utf-8")
    kod, cikti = calistir(monkeypatch, capsys, "mukabele", yol)
    assert kod == 1 and soz in cikti and "✓ defter" not in cikti, cikti
    kaynak_denetle(yol)  # derleme denetimi de çökmez


@pytest.mark.parametrize("alan, deger", [(a, d) for a in ("link", "alinti", "yer", "eser", "yazar", "denetim", "dizgi_hatasi")
                                         for d in (None, 5, True, 1.5, [], [5, None], {"a": 1}, "", "x" * 6000, "9" * 6000, AD + "9" * 6000)])
def test_garip_alan_cokertmez_gecti_de_saydirmaz(tmp_path, site, alan, deger):
    r = {"eser": "el-Milel", "yer": "I, 12", "yazar": "Şehristânî", "link": AD + "7/10", "alinti": DOGRU, alan: deger}
    s = mukabele.dene([r], samile.Depo(tmp_path))[0]
    assert s.durum != "✓" or alan in ("yazar", "denetim") or alan in ("dizgi_hatasi", "eser") and not deger


def test_defter_denetim_klasorunde_de_bulunur_ve_tek_basina_sinanir(tmp_path, site, monkeypatch, capsys):
    yol = kur(tmp_path, DOGRU, DOGRU)
    (tmp_path / "denetim").mkdir()
    (tmp_path / "kaynak-defteri.yaml").rename(tmp_path / "denetim" / "kaynak-defteri.yaml")
    assert calistir(monkeypatch, capsys, "mukabele", yol)[0] == 0
    kod, cikti = calistir(monkeypatch, capsys, "mukabele", tmp_path / "denetim" / "kaynak-defteri.yaml")
    assert kod == 0 and "kitap:" not in cikti and "Mukabele: denetim/kaynak-defteri.yaml" in cikti
    assert len(site.istekler) == 1 and not list((tmp_path / "denetim").glob("*/"))  # önbellek ve rapor kitabın klasöründe
    kur(tmp_path, DOGRU, DOGRU)
    assert calistir(monkeypatch, capsys, "mukabele", yol)[1].startswith("Mukabele: kaynak-defteri.yaml, denetim/kaynak-defteri.yaml, 2 kayıt\n")
    kitap = kur(tmp_path / "denetim", DOGRU, DOGRU)  # klasörünün adı "denetim" olan kitabın raporu kendi klasöründedir
    assert calistir(monkeypatch, capsys, "mukabele", kitap)[0] == 0 and (tmp_path / "denetim" / "cikti" / "mukabele-raporu.md").exists()


def test_denetle_agsiz_hatirlatir(tmp_path, site, monkeypatch, capsys):
    dogru = DOGRU + " ثم صار"
    yol = kur(tmp_path, dogru, dogru)
    uyari = lambda: [u for u in kaynak_denetle(yol) if "mukabele" in u]  # noqa: E731
    assert uyari() == ["kaynak-defteri.yaml: 1 alıntı linkindeki sayfayla karşılaştırılmadı: kitap.py mukabele <kitap.md>"]
    assert not site.istekler
    calistir(monkeypatch, capsys, "mukabele", yol)
    assert uyari() == []
    assert "«السبيل»" in [kur(tmp_path, dogru, "والمذهب لغة السبيل ثم صار"), uyari()][1][0]
    kod, cikti = calistir(monkeypatch, capsys, "denetle", yol, "--cevrimdisi")
    assert kod == 0 and "• mukabele: Şehristânî, el-Milel, I, 12" in cikti  # derlemeyi durdurmaz, her seferinde söyler
    (tmp_path / "denetim").mkdir()
    (tmp_path / "kaynak-defteri.yaml").rename(tmp_path / "denetim" / "kaynak-defteri.yaml")
    assert "«السبيل»" in uyari()[0]  # denetim/ altındaki defter de hatırlatılır
    (tmp_path / "denetim" / "kaynak-defteri.yaml").write_text("kayitlar: [", encoding="utf-8")
    assert any(u.startswith("denetim/kaynak-defteri.yaml okunamadı") for u in kaynak_denetle(yol))


def test_hatirlatma_kisa_tutulur(tmp_path, site):
    samile.Depo(tmp_path).indir([(7, 10)])
    kayit = f'  - {{eser: "%s", yer: "I, 13", link: "{AD}7/10", alinti: "%s"}}\n'
    defter = tmp_path / "kaynak-defteri.yaml"
    defter.write_text("kayitlar:\n" + kayit % ("Tevhîd", "مذهب لغة الطريق") + kayit % ("el-Milel", "") + f'  - {{eser: x, link: "{AD}7/11"}}\n', encoding="utf-8")
    assert mukabele.hatirlat(tmp_path) == ["mukabele: Tevhîd, I, 13: sayfa uymuyor: alıntı s. 12, kayıtta I, 13"]  # öbür bulgular ve alıntısız kayıt yazılmaz
    for n, kalan in ((5, []), (6, ["mukabele: uymayan 1 kayıt daha var"]), (7, ["mukabele: uymayan 2 kayıt daha var"])):
        defter.write_text("kayitlar:\n" + kayit % ("el-Milel", DOGRU) * n, encoding="utf-8")
        assert mukabele.hatirlat(tmp_path)[5:] == kalan
    defter.write_text("kayitlar: [", encoding="utf-8")
    assert mukabele.hatirlat(tmp_path) == []  # okunamayan ana defteri denetle kendisi söyler


def kaynak_denetle(yol):
    from ik import defter
    return defter.denetle(kaynak.oku(yol, cevrimdisi=True))[1]
