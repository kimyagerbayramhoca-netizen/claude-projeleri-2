# -*- coding: utf-8 -*-
"""Sayfa altı dipnotlar: WeasyPrint 70'in kaybettiği not düzeltmeyle yerine geliyor mu, kaybolan not denetimden kaçıyor mu,
künyedeki `dipnot_numara: sayfa` numarayı her sayfada 1'den başlatıyor mu, başlıktaki dipnotun numarası üst başlığa geçiyor mu?

Çalıştırma (depo kökünden): python3 -m pytest -q .claude/skills/islami-kitap/tests
Küçük kitaplar iki kez dizilir: önce hatayı göstermek için düzeltmesiz, sonra skill'in kendi hâliyle.
"""
import inspect
import re
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
import weasyprint
from pypdf import PdfReader
from weasyprint import layout
from weasyprint.layout import block, page

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import kitap as komut  # noqa: E402
from ik import denetim, dipnot, kaynak, pdf  # noqa: E402

KUNYE = {"baslik": "Dipnot Sınaması", "boyut": "cep", "tasma": 0, "kesim_isareti": "hayır", "acilis_sayfasi": "hayır",
         "besmele_sayfasi": "hayır", "icindekiler": "hayır", "bolum_sag_sayfa": "hayır"}
SAYFA_ADI = ".dnp, .dn::footnote-marker { page: dipnot; }"
ISLEVLER = [(block, "_linebox_layout"), (page, "make_all_pages"), (layout, "make_all_pages"), (page, "make_page")]


def dibe_rastlayan(bolum, once, uzun):
    """Her bölümde araya giren satır bir artar; işaretli satır yazı tipi değişse de bölümlerden birinde sayfanın dibine rastlar."""
    return "\n\n".join(
        f"# Bölüm {i}\n\nGiriş cümlesi.{{3}}\n\n" + "Kısa satır.\n\n" * once + f"Uzun notlu satır.{{{uzun}}}\n\n" + "Kısa satır.\n\n" * i
        + "Bu paragrafın ikinci satırında bir dipnot işareti durur ve o satır sayfanın dibine rastlar,{3} sonra paragraf aynı sayfada "
        + "bitmeyecek kadar uzayıp gider: " + "okumak anlamak ve anladığını yaşamak birbirinden ayrılmaz " * 5 + "ve biter.\n\n"
        + "Bölümün son satırı.{3}" for i in range(bolum))


# {n}: n kelimelik dipnot
DIPTEKI_SATIR = dibe_rastlayan(12, 4, 60)
ORNEKLER = {
    "sayfa dibine rastlayan satır": (DIPTEKI_SATIR, {}),
    "önceki sayfadan da not kaymış": (dibe_rastlayan(9, 8, 160), {}),
    "önceki bölümden not kaymış": ("# Bir\n\nSatır." + "{40}" * 8 + "\n\n# İki\n\nSatır.{3}", {}),
    "kitabın sonundan not artıyor": ("# Bir\n\nSatır." + "{40}" * 20, {"icindekiler": "evet"}),
}


def kur(klasor, metin, **kunye):
    """kitap.md yazar. Her notun başında PDF'in metninde aranacak bir işaret durur: NOT1X, NOT2X…"""
    notlar = []

    def koy(m):
        notlar.append(f"[^{len(notlar) + 1}]: NOT{len(notlar) + 1}X " + "kelime " * int(m[1]) + "biter.")
        return f"[^{len(notlar)}]"
    metin = re.sub(r"\{(\d+)\}", koy, metin)
    klasor.mkdir(exist_ok=True)
    yol = klasor / "kitap.md"
    yol.write_text("\n".join(["---", *(f"{a}: {d}" for a, d in {**KUNYE, **kunye}.items()), "---", "", metin, "", "\n\n".join(notlar), ""]),
                   encoding="utf-8")
    return yol


def diz(klasor, metin, **kunye):
    """(bilgi, denetimin bulduğu dipnot hataları, PDF'in metninde bulunmayan ya da birden çok geçen notlar)"""
    yol = kur(klasor, metin, **kunye)
    k = kaynak.oku(yol, cevrimdisi=True)
    assert not k.hatalar
    bilgi = pdf.uret(k, klasor / "kitap.pdf", html_kaydet=False)
    basilan = re.findall(r"NOT(\d+)X", yaziya(klasor / "kitap.pdf"))
    hepsi = re.findall(r"\]: NOT(\d+)X", yol.read_text(encoding="utf-8"))
    return bilgi, denetim.dipnot_denetle(k, bilgi), [n for n in hepsi if basilan.count(n) != 1]


def yaziya(yol):
    return subprocess.run(["pdftotext", str(yol), "-"], capture_output=True, text=True, check=True).stdout


def sayfa_sayfa(yol):
    """PDF'in metninden, notu olan her sayfa için: {sayfa: ([işaretlerin numaraları], [sayfa altındaki numaralar])}. İşaretten önce "yer" yazılmış olmalı."""
    out = {}
    for s, metin in enumerate(yaziya(yol).split("\f"), 1):
        isaretler, notlar = ([int(x) for x in re.findall(desen, metin)] for desen in (r"yer\W*(\d+)", r"(\d+)\. NOT\d+X"))
        if isaretler or notlar:
            out[s] = isaretler, notlar
    return out


def kayan(bilgi):
    """İşaretinden sonraki sayfaya kaymış notların sayısı"""
    return sum(dict(b["notlar"]).get(no, s) > s for b in bilgi["dipnotlar"] for no, s, _ in b["isaretler"])


def duzeltmesiz(monkeypatch):
    """WeasyPrint'i kurulu hâline, sayfa düzenini sayfa adı kuralından önceki hâline döndürür."""
    if dipnot.duzelt():
        pytest.skip(f"hatanın kendisi yalnız WeasyPrint {dipnot.SURUM} sürümünde gösterilir")
    for modul, ad in ISLEVLER:
        monkeypatch.setattr(modul, ad, getattr(modul, ad)._asil)
    monkeypatch.setattr(dipnot, "duzelt", lambda: "")
    asil = pdf.HtmlYazar.css

    def css(self):
        assert SAYFA_ADI in asil(self)
        return asil(self).replace(SAYFA_ADI, "")
    monkeypatch.setattr(pdf.HtmlYazar, "css", css)


def calistir(monkeypatch, capsys, *a):
    monkeypatch.setattr(sys, "argv", ["kitap.py", *map(str, a)])
    with pytest.raises(SystemExit) as cikis:
        komut.main()
    return cikis.value.code, capsys.readouterr().out


@pytest.mark.parametrize("ad", ORNEKLER)
def test_duzeltmesiz_kaybolur(ad, tmp_path, monkeypatch):
    metin, kunye = ORNEKLER[ad]
    duzeltmesiz(monkeypatch)
    _, hatalar, eksik = diz(tmp_path, metin, **kunye)
    assert eksik
    assert [re.search(r"^kayıp dipnot: .*: NOT(\d+)X", h)[1] for h in hatalar if h.startswith("kayıp")] == eksik


@pytest.mark.parametrize("ad", ORNEKLER)
def test_duzeltmeyle_kaybolmaz(ad, tmp_path):
    metin, kunye = ORNEKLER[ad]
    _, hatalar, eksik = diz(tmp_path, metin, **kunye)
    assert (hatalar, eksik) == ([], [])


def test_duzeltmesiz_sira_bozulur(tmp_path, monkeypatch):
    duzeltmesiz(monkeypatch)
    hatalar = diz(tmp_path, ORNEKLER["önceki sayfadan da not kaymış"][0])[1]
    assert any(h.startswith("dipnot sırası bozuk") for h in hatalar)


def test_ayni_sayfada_istenirse_not_degil_satir_iner(tmp_path, monkeypatch):
    bilgi, hatalar, eksik = diz(tmp_path, DIPTEKI_SATIR, dipnot_ayni_sayfada="evet")
    assert (kayan(bilgi), hatalar, eksik) == (0, [], [])
    assert kayan(diz(tmp_path, DIPTEKI_SATIR)[0]) > 0  # varsayılan ayarda not kayabilir
    duzeltmesiz(monkeypatch)
    assert kayan(diz(tmp_path, DIPTEKI_SATIR, dipnot_ayni_sayfada="evet")[0]) > 0  # WeasyPrint ayara uymuyordu


@pytest.mark.parametrize("cilt, kat", [("tel", 4), ("sert", 16)])
def test_sondan_artan_notlarla_sayfa_sayisi_formaya_tamamlanir(cilt, kat, tmp_path):
    bilgi, hatalar, eksik = diz(tmp_path, ORNEKLER["önceki bölümden not kaymış"][0].split("\n\n# İki")[0] + "{40}" * 4, cilt=cilt)
    assert (bilgi["sayfa"] % kat, hatalar, eksik) == (0, [], [])
    dolu = [bool(s.strip("\u200b \n")) for s in yaziya(tmp_path / "kitap.pdf").split("\f")[:-1]]
    bos = dolu[::-1].index(True)
    assert bos and [n for n in bilgi["notlar"] if f"sona {bos} boş sayfa eklendi" in n]


@pytest.mark.parametrize("ne", ["sürüm", "satır"])
def test_taninmayan_weasyprint_degistirilmez(ne, tmp_path, monkeypatch):
    duzelt = dipnot.duzelt
    duzeltmesiz(monkeypatch)
    monkeypatch.setattr(dipnot, "duzelt", duzelt)
    asil = [getattr(m, ad) for m, ad in ISLEVLER]
    if ne == "sürüm":
        monkeypatch.setattr(weasyprint, "__version__", "71.0")
    else:  # yalnız ikinci işlevin satırları değişmiş: ilki de düzeltilmemeli
        monkeypatch.setitem(dipnot.DUZELTMELER, ("page", "make_all_pages"), (("bu satır yok\n", "\n"),))
    bilgi, hatalar, eksik = diz(tmp_path, DIPTEKI_SATIR)
    assert "dipnot düzeltmesi uygulanmadı" in bilgi["notlar"][0]
    assert [getattr(m, ad) for m, ad in ISLEVLER] == asil
    assert hatalar and eksik  # düzeltilmese de denetim yakalar


def test_bir_kez_uygulanir_baska_yamayla_catismaz(monkeypatch):
    """Bir kitabın kendi betiği de aynı işlevi inspect ile okuyup yeniden tanımlıyor olabilir: önce de sonra da çalışabilmeli."""
    if dipnot.duzelt():
        pytest.skip("düzeltme bu sürümde uygulanmıyor")
    for modul, ad in ISLEVLER:
        monkeypatch.setattr(modul, ad, getattr(modul, ad))  # sınama bitince geri gelsin
    ilk = [getattr(m, ad) for m, ad in ISLEVLER]
    assert dipnot.duzelt() == "" and [getattr(m, ad) for m, ad in ISLEVLER] == ilk
    metin = inspect.getsource(block._linebox_layout)
    assert metin == inspect.getsource(ilk[0]._asil)            # öteki yama aradığı asıl satırları bulur
    exec(compile(metin, block.__file__, "exec"), block.__dict__)
    assert dipnot.duzelt() == "" and block._linebox_layout._asil is not ilk[0]._asil  # üstüne yazılırsa yeniden uygulanır


PARAGRAF = "okumak anlamak ve anladığını yaşamak birbirinden ayrılmaz " * 5
IKI_BOLUM = "\n\n".join(f"# Bölüm {b}\n\n" + f"{PARAGRAF}yer{{5}} {PARAGRAF}yer{{5}}\n\n" * 6 for b in range(2))


def test_her_sayfada_birden_baslar(tmp_path):
    bilgi, hatalar, eksik = diz(tmp_path, IKI_BOLUM, dipnot_numara="sayfa", icindekiler="evet")
    basilan = sayfa_sayfa(tmp_path / "kitap.pdf")
    assert (hatalar, eksik) == ([], []) and sum(len(i) for i, _ in basilan.values()) == 24
    assert all(i == n == list(range(1, len(i) + 1)) for i, n in basilan.values())
    assert len(basilan) > 5 and max(len(i) for i, _ in basilan.values()) > 1
    assert [len(b["notlar"]) for b in bilgi["dipnotlar"]] == [len(n) for _, n in basilan.values()]


def test_sayfaya_sigmayan_tablo_satirinda_sayfadaki_sirayla(tmp_path):
    """İkinci hücre sayfanın başından başlar, birinci hücrenin sonu ertesi sayfaya kalır: işaretler sayfada belgedeki sırayla gelmez."""
    hucre = PARAGRAF * 2 + "yer{3} " + PARAGRAF * 5 + "yer{3}"
    _, hatalar, eksik = diz(tmp_path, f"# Bir\n\n| A | B |\n|---|---|\n| {hucre} | {hucre} |\n\nSon satır yer{{3}}", dipnot_numara="sayfa")
    assert (hatalar, eksik) == ([], [])
    assert re.findall(r"(\d+)\. NOT(\d+)X", yaziya(tmp_path / "kitap.pdf"))[:3] == [("1", "1"), ("2", "3"), ("1", "2")]


def test_yinelenen_tablo_basligindaki_isaret_karismaz(tmp_path):
    """Başlık yinelenince işareti basılmaz: notu önceki sayfadadır, bu sayfanın 1 numaralı notuyla karışırdı."""
    metin = "# Bir\n\n| Kavram yer{6} | Anlamı |\n|---|---|\n" + "| Söz | anlamı |\n" * 30 + "| Söz yer{3} | anlamı |\n" + "| Söz | anlamı |\n" * 9
    _, hatalar, eksik = diz(tmp_path, metin, dipnot_numara="sayfa")
    basilan = sayfa_sayfa(tmp_path / "kitap.pdf")
    assert (hatalar, eksik) == ([], []) and yaziya(tmp_path / "kitap.pdf").count("Kavram") > 1
    assert list(basilan.values()) == [([1], [1]), ([1], [1])]


def test_sayfa_ayarinda_not_kaymaz_kayarsa_duyurulur(tmp_path, monkeypatch, capsys):
    """Kayan not işaretindeki numarayı taşır; kaydığı sayfanın altında o numaradan bir not daha olabilir. Bu yüzden künyede
    dipnot_ayni_sayfada yazılmamışsa not işaretiyle aynı sayfada tutulur; "hayır" yazılmışsa kayar, özet o sayfaları söyler."""
    def yap(**kunye):
        yol = kur(tmp_path, "# Bir\n\n" + f"{PARAGRAF}yer{{60}}\n\n" * 9, dipnot_numara="sayfa", **kunye)
        kod, cikti = calistir(monkeypatch, capsys, "yap", yol, "--cevrimdisi", "--bicim", "pdf")
        assert kod == 0
        return cikti, [str(s) for s, (_, n) in sayfa_sayfa(tmp_path / "cikti" / "Dipnot_Sinamasi.pdf").items() if len(set(n)) < len(n)]
    cikti, ikiz = yap()
    assert "sonraki sayfanın altına kaydı" not in cikti and ikiz == []
    cikti, ikiz = yap(dipnot_ayni_sayfada="hayır")
    assert ikiz and f"; altında aynı numaradan iki not bulunan sayfalar: {', '.join(ikiz)}; istenmiyorsa" in cikti


def test_sayfa_ayari_duzeltmesiz_sessiz_kalmaz(tmp_path, monkeypatch):
    duzelt = dipnot.duzelt
    duzeltmesiz(monkeypatch)
    _, hatalar, _ = diz(tmp_path / "a", IKI_BOLUM, dipnot_numara="sayfa")
    assert any("1 numaralı not beklenirken" in h for h in hatalar)  # numara sayfa başında 1'e dönmezse denetim yakalar
    monkeypatch.setattr(dipnot, "duzelt", duzelt)
    monkeypatch.setattr(weasyprint, "__version__", "71.0")
    bilgi, hatalar, _ = diz(tmp_path / "b", IKI_BOLUM, dipnot_numara="sayfa")
    assert "'dipnot_numara: sayfa' bu yüzden uygulanamadı" in bilgi["notlar"][1] and hatalar == []
    assert [[no for no, _ in b["notlar"]] for b in bilgi["dipnotlar"]] == [list(range(1, 13))] * 2  # her bölümde 1'den


def test_surekli_numara_butun_kitapta_tek_dizi(tmp_path):
    bilgi, hatalar, eksik = diz(tmp_path, IKI_BOLUM, dipnot_numara="surekli")
    assert (hatalar, eksik) == ([], []) and [[no for no, _ in b["notlar"]] for b in bilgi["dipnotlar"]] == [list(range(1, 25))]


BASLIKLAR = ["Kaçıncı bölüm{3}", "\"Tırnaklı\" ve *eğik*{3}{3}'in \"sonu{3}\"", "Resûlullah {sav} {3} ile **kalın** & <düz>{3}",
             "{{İhlâsın|İhlâs}} ve {lugat:söz|anlamı} {ar:الحمد}{3}"]


@pytest.mark.parametrize("numara", ["bolum", "sayfa"])
def test_basliktaki_dipnot_ust_basliga_ve_yer_imine_gecmez(numara, tmp_path):
    """WeasyPrint başlığın yazısını okurken dipnotun numarasını da alır. Üst başlık ve yer imi, başlıkta dipnot hiç yokken neyse odur."""
    def ust_ve_yer_imi(ad, basliklar):
        metin = "\n\n".join(f"# {b}\n\n{PARAGRAF * 8}\n\n## {b}\n\n{PARAGRAF * 8}{{lugat:söz|anlamı}}" for b in basliklar)
        _, hatalar, eksik = diz(tmp_path / ad, metin, dipnot_numara=numara)
        assert (hatalar, eksik) == ([], [])

        def adlar(ogeler):
            return [a for o in ogeler for a in (adlar(o) if isinstance(o, list) else [o.title])]
        # üst başlığın harfleri aralıklıdır: pdftotext'in kelime boşluğuna güvenilmez
        ilk_satirlar = [s.strip().split("\n")[0].replace(" ", "") for s in yaziya(tmp_path / ad / "kitap.pdf").split("\f")]
        return list(dict.fromkeys(s for s in ilk_satirlar if s.isupper())), adlar(PdfReader(tmp_path / ad / "kitap.pdf").outline)
    ust, yer_imleri = ust_ve_yer_imi("dipnotlu", BASLIKLAR)
    assert (ust, yer_imleri) == ust_ve_yer_imi("dipnotsuz", [re.sub(r"\{\d+\}", "", b) for b in BASLIKLAR])
    assert "KAÇINCIBÖLÜM" in ust and len(ust) == 1 + len(BASLIKLAR)  # solda kitabın adı, sağda bölümün adı
    assert yer_imleri[1:4] == ["Kaçıncı bölüm"] * 2 + ["“Tırnaklı” ve eğik’in “sonu”"] and yer_imleri[-2:] == ["Lügatçe", "Dizin"]


def denetle(isaretler, notlar):
    kumeler = [{"isaretler": [(no, s, f"not {no}") for no, s in i], "notlar": n, "tasanlar": []} for i, n in zip(isaretler, notlar)]
    return denetim.dipnot_denetle(None, {"dipnotlar": kumeler})


def test_denetim_numaralar():
    uc = [(1, 5), (2, 5), (3, 6)]
    assert denetle([uc, uc], [uc, [(1, 5), (2, 6), (3, 7)]]) == []  # sonraki sayfaya kayan not hata değildir
    assert denetle([[], []], [[], []]) == []
    atlayan = denetle([uc], [[(1, 5), (3, 6)]])
    assert len(atlayan) == 1 and "PDF'in 5. sayfasında 2 numaralı işaret" in atlayan[0] and "not 2" in atlayan[0]
    assert "3 numaralı işaret" in denetle([uc], [uc[:2]])[0]        # bölümün son notu kaybolursa numara atlamaz
    assert len(denetle([uc], [[]])) == 3
    assert "6. sayfasının altında 2 numaralı not beklenirken 3" in denetle([uc], [[(1, 5), (3, 6), (2, 6)]])[0]
    assert "1 numaralı not beklenirken 2" in denetle([uc[1:]], [uc[1:]])[0]  # işareti de notu da yok: numara 1'den başlamıyor
    surer = [(4, 7), (5, 8)]
    assert "1 numaralı not beklenirken 4" in denetle([uc, surer], [uc, surer])[0]  # yeni bölümde (ya da sayfada) numara 1'e dönmemiş


def test_sayfadan_uzun_not_yakalanir(tmp_path):
    """WeasyPrint notu sayfalara bölmez: numarası yerindedir ama sonu sayfanın dışında kalır."""
    _, hatalar, eksik = diz(tmp_path, "# Bir\n\nSatır.{700} Öbür satır.{3}")
    assert yaziya(tmp_path / "kitap.pdf").count("kelime") < 703 and not eksik
    assert len(hatalar) == 1 and re.match(r"taşan dipnot: PDF'in \d+\. sayfasında 1 numaralı not", hatalar[0])


def test_yinelenen_tablo_basligi_yanlis_alarm_vermez(tmp_path, monkeypatch, capsys):
    """Tablo bölününce başlık satırı her sayfada yinelenir: işaret çoğalır, not yalnız ilk sayfanın altındadır."""
    metin = "# Bir\n\n| Kavram{6} | Anlamı |\n|---|---|\n" + "| Söz | anlamı |\n" * 80
    bilgi, hatalar, eksik = diz(tmp_path, metin)
    assert len(bilgi["dipnotlar"][0]["isaretler"]) > 1 and (hatalar, eksik) == ([], [])
    kod, cikti = calistir(monkeypatch, capsys, "yap", tmp_path / "kitap.md", "--cevrimdisi", "--bicim", "pdf")
    assert kod == 0 and "sonraki sayfanın altına kaydı" not in cikti


def test_kayip_varsa_derleme_durur(tmp_path, monkeypatch, capsys):
    yol = kur(tmp_path, ORNEKLER["önceki bölümden not kaymış"][0])
    yap = ("yap", yol, "--cevrimdisi", "--bicim")
    kod, cikti = calistir(monkeypatch, capsys, *yap, "pdf,txt", "--kitapcik")
    assert kod == 0 and "✗" not in cikti and "4 dipnot sayfasına sığmayıp sonraki sayfanın altına kaydı" in cikti
    (tmp_path / "cikti" / "Dipnot_Sinamasi.txt").unlink()
    duzeltmesiz(monkeypatch)
    kod, cikti = calistir(monkeypatch, capsys, *yap, "pdf,txt")
    assert kod == 1 and "✗ kayıp dipnot: PDF'in 4. sayfasında 1 numaralı işaret" in cikti
    assert not (tmp_path / "cikti" / "Dipnot_Sinamasi.txt").exists()
    kod, cikti = calistir(monkeypatch, capsys, *yap, "pdf,txt", "--zorla")
    assert kod == 0 and "✗ kayıp dipnot" in cikti and (tmp_path / "cikti" / "Dipnot_Sinamasi.txt").exists()
    kod, cikti = calistir(monkeypatch, capsys, *yap, "txt", "--kitapcik")
    assert kod == 1 and "✗ kayıp dipnot: kitapçığın" in cikti


def test_kayip_dipnotu_dene_de_soyler(tmp_path, monkeypatch, capsys):
    """yap durur ama PDF diskte kalır. Kaybolan not bitmiş PDF'ten okunamaz: dene bunu yap'ın kaydından öğrenmeli, yoksa dosyayı temiz sayar."""
    yol = kur(tmp_path, ORNEKLER["önceki bölümden not kaymış"][0])
    yap = ("yap", yol, "--cevrimdisi", "--bicim", "pdf")
    with monkeypatch.context() as m:
        duzeltmesiz(m)
        for zorla in ((), ("--zorla",)):
            calistir(m, capsys, *yap, *zorla)
            kod, cikti = calistir(m, capsys, "dene", yol)
            assert kod == 1 and "✗ kayıp dipnot: PDF'in 4. sayfasında 1 numaralı işaret" in cikti and "ESKİ" not in cikti
    assert calistir(monkeypatch, capsys, *yap)[0] == 0
    assert "kayıp dipnot" not in calistir(monkeypatch, capsys, "dene", yol)[1]  # düzelince satır kalkar


def test_dokum_okunamazsa_derleme_cokmez_uyarir(tmp_path, monkeypatch, capsys):
    assert dipnot.dokum(SimpleNamespace(pages=[SimpleNamespace()])) is None
    monkeypatch.setattr(dipnot, "dokum", lambda *_: None)
    kod, cikti = calistir(monkeypatch, capsys, "yap", kur(tmp_path, "# Bir\n\nSatır.{3}"), "--cevrimdisi", "--bicim", "pdf")
    assert kod == 0 and "• dipnotlar denetlenemedi" in cikti
