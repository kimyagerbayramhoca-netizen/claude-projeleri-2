# -*- coding: utf-8 -*-
"""Akıl haritası (::: harita): liste doğru okunuyor mu, yanlış yazım hata veriyor mu, yazılar kutularına ve sayfaya sığıyor mu,
üst üste biniyor mu, her çıktıda kendi biçimiyle duruyor mu, dallar ara başlıkları tutuyor mu?

Çalıştırma (depo kökünden): python3 -m pytest -q .claude/skills/islami-kitap/tests/test_harita.py
"""
import io
import re
import subprocess
import sys
import zipfile
from itertools import combinations
from pathlib import Path

import pytest
from docx import Document
from docx.oxml.ns import qn
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from ik import denetim, epub, harita, kaynak, metin, onay, pdf, web, word  # noqa: E402
from ik.duzen import Duzen  # noqa: E402
from ik.yazitipi import YaziTipleri  # noqa: E402

KUNYE = """---
baslik: Harita Sınaması
boyut: %s
acilis_sayfasi: hayır
besmele_sayfasi: hayır
icindekiler: hayır
bolum_sag_sayfa: hayır
---

"""
HARITA = """::: harita Konunun haritası
1. Deliller
   - Âyet: yıkamayı emreder, niyeti anmaz
   - Hadis: "Ameller ancak niyetlere göredir"
2. Görüşler
   - *el-Üm*'de şarttır
   - Ehl-i sünnetin dört mezhebi
3. Mukayese
   - Ayrılığın sebebi: ibadet mi, temizlik mi?
:::"""
DOKUM = ["Abdestte Niyet", "   1. Deliller", "      - Âyet: yıkamayı emreder, niyeti anmaz", "      - Hadis: “Ameller ancak niyetlere göredir”",
         "   2. Görüşler", "      - el-Üm’de şarttır", "      - Ehl-i sünnetin dört mezhebi",
         "   3. Mukayese", "      - Ayrılığın sebebi: ibadet mi, temizlik mi?"]


def oku(klasor, govde, boyut="cep"):
    yol = klasor / "kitap.md"
    yol.write_text(KUNYE % boyut + govde + "\n", encoding="utf-8")
    return kaynak.oku(yol, cevrimdisi=True)


def haritalar(k):
    return [b for b in k.bloklar if b["tur"] == "harita"]


def tek(klasor, icerik, arg="", boyut="cep"):
    k = oku(klasor, f"# Bölüm\n\n::: harita {arg}\n{icerik}\n:::", boyut)
    return k, haritalar(k)[0]


def yazar(k):
    return pdf.HtmlYazar(k, YaziTipleri(k.meta["yazi_tipi"], k.meta["arapca_yazi_tipi"]), Duzen(k.meta))


def bosluksuz(s):
    return s.replace("\u00a0", " ")


# ---------- okuma ----------

def test_liste_okunur(tmp_path):
    k, b = tek(tmp_path, """Merkez yazısı
iki satırda

1. Birinci dal
\t- Madde
     devamı
   • Nokta imli madde
    3) Numaralı madde

2) İkinci dal
- Numarasız dal,
 iki satırda""", "Açıklama | 7,5 cm")
    assert not k.hatalar
    assert (b["kok"], b["aciklama"], b["boy"]) == ("Merkez yazısı iki satırda", "Açıklama", 75)
    assert [(d["no"], d["metin"], d["maddeler"]) for d in b["dallar"]] == [
        ("1", "Birinci dal", ["Madde devamı", "Nokta imli madde", "3. Numaralı madde"]), ("2", "İkinci dal", []), ("", "Numarasız dal, iki satırda", [])]
    assert b["ogeler"] == ["Merkez yazısı iki satırda", "Birinci dal", "Madde devamı", "Nokta imli madde", "3. Numaralı madde", "İkinci dal", "Numarasız dal, iki satırda"]


def test_merkez_yazilmazsa_bolumun_basligidir(tmp_path):
    k = oku(tmp_path, "# İlk\n\nMetin.\n\n# BİRİNCİ KONU | {lugat:Niyet|kasıt} şart mı?\n\n## Ara başlık\n\n::: harita\n- Dal\n:::")
    assert not k.hatalar and haritalar(k)[0]["kok"] == "Niyet şart mı?"


@pytest.mark.parametrize("icerik, arg, hata", [
    ("- Dal\n  - Madde\n    - Alt madde", "", "satır 15: haritada merkezin altında iki düzey olur"),
    ("Yalnız merkez", "", "haritada dal yok"),
    ("- Dal\nGirintisiz satır", "", "satır 14: haritada dal ve madde '- ' ya da '1. ' ile başlar"),
    ("- Dal", "Açıklama | geniş", "haritanın boyu anlaşılamadı: 'geniş'"),
    ("- Dal[^1]", "", "haritada dipnot, lügat, dizin ve âyet işareti olmaz"),
    ("- Dal\n  - {lugat:niyet|kasıt}", "", "haritada dipnot, lügat, dizin ve âyet işareti olmaz"),
    ("- {{Niyet}}", "", "haritada dipnot, lügat, dizin ve âyet işareti olmaz"),
    ("- {ayet:2:255}", "", "haritada dipnot, lügat, dizin ve âyet işareti olmaz"),
    ("- Dal", "Açıklama[^1]", "haritada dipnot, lügat, dizin ve âyet işareti olmaz")])
def test_yanlis_yazim_kesin_hatadir(tmp_path, icerik, arg, hata):
    k, _ = tek(tmp_path, icerik, arg)
    assert sum(hata in h for h in k.hatalar) == 1, k.hatalar


def test_merkezsiz_ve_yersiz_harita(tmp_path):
    k = oku(tmp_path, "::: harita\n- Dal\n:::")
    assert len(k.hatalar) == 1 and "haritanın merkezi yok" in k.hatalar[0]
    k = oku(tmp_path, "# Bölüm\n\n::: izah Başlık\n\n::: harita\n- Dal\n:::\n\nMetin.\n\n:::")
    assert [h for h in k.hatalar if "'::: harita' izah içinde olamaz" in h] == k.hatalar and k.hatalar
    (tmp_path / "acilis.md").write_text("::: harita\nMerkez\n- Dal\n:::\n", encoding="utf-8")
    yol = tmp_path / "acilisli.md"
    yol.write_text((KUNYE % "cep").replace("acilis_sayfasi: hayır", "acilis_sayfasi: evet") + "# Bölüm\n\nMetin.\n", encoding="utf-8")
    k = kaynak.oku(yol, cevrimdisi=True)
    assert len(k.hatalar) == 1 and "açılış sayfasında harita olmaz" in k.hatalar[0], k.hatalar


# ---------- çizim ----------
AGIR = "\n".join(f"{i}. Dalın adı {i}\n" + "\n".join(f"   - Madde {i}.{j}: birkaç kelimelik açıklama, sonra biraz daha" for j in range(1, 6)) for i in range(1, 8))
ICERIKLER = {
    "olagan": HARITA.split("\n", 1)[1][:-4],
    "tek": "- Dal\n  - Madde",
    "maddesiz": "Virgüllü, uzunca bir merkez\n- Birinci\n- İkinci\n- Üçüncü",
    "arapca": "Kelâm mektepleri\n1. Mâtürîdîlik ({ar:الماتريدية})\n   - *Kitâbü't-Tevhîd*, Ebû Mansûr el-Mâtürîdî (ö. 333/944)\n   - {ar:المرجئة}\n2. Eş'arîlik",
    "uzun_kelime": "Muvaffakiyetsizleştiricileştiriveremeyebileceklerimizdenmişsinizcesine\n- Afyonkarahisarlılaştıramadıklarımızdan\n  - Kısa",
    "agir": AGIR,
}


@pytest.mark.parametrize("boyut", ["cep", "orta"])
@pytest.mark.parametrize("ad", ICERIKLER)
def test_yazilar_sigar_ve_ust_uste_binmez(tmp_path, ad, boyut):
    """Basılan her yazı kendi puntosunda ve kabında yeniden ölçülür: kabından taşmaz, başka yazıya değmez, haritanın içinde durur;
    merkez ve dal yazıları kutularının içindedir."""
    k, b = tek(tmp_path, ICERIKLER[ad], boyut=boyut)
    assert not k.hatalar
    y = yazar(k)
    c, d = harita.ciz(y, b), y.d
    assert c["punto"] <= d.punto and c["en"] <= d.icerik_gen * harita.MM + .1 and c["boy"] <= (d.icerik_yuk - 14) * harita.MM + .1
    yazilar = re.findall(r'<div class="([kdnm])" style="left:([\d.-]+)pt;top:([\d.-]+)pt;width:([\d.-]+)pt">(.*?)</div>', c["html"])
    assert len([1 for s, *_ in yazilar if s != "n"]) == len(b["ogeler"]) and len([1 for s, *_ in yazilar if s == "n"]) == sum(bool(x["no"]) for x in b["dallar"])
    dortgen = []
    for (sinif, sol, ust, en, _), (_, uzun, boy) in zip(yazilar, harita._olc(y, [(s, h, float(en)) for s, _, _, en, h in yazilar], c["punto"])):
        sol, ust, en = float(sol), float(ust), float(en)
        assert uzun <= en + .1, "yazı kabından taşıyor"
        if sinif in "kn":                                                   # kabında ortalanan yazı
            sol += (en - uzun) / 2
        assert sol >= -.1 and ust >= -.1 and sol + uzun <= c["en"] + .1 and ust + boy <= c["boy"] + .1, "yazı haritanın dışında"
        dortgen.append((sinif, sol, ust, sol + uzun, ust + boy))
    for a, z in combinations(dortgen, 2):
        assert a[3] <= z[1] + .1 or z[3] <= a[1] + .1 or a[4] <= z[2] + .1 or z[4] <= a[2] + .1, ("üst üste", a, z)
    kutular = [tuple(map(float, x)) for x in re.findall(r'<rect x="([\d.-]+)" y="([\d.-]+)" width="([\d.-]+)" height="([\d.-]+)"', c["html"])]
    assert len(kutular) == 1 + len(b["dallar"])
    for (x, u, w, h), (_, sol, ust, sag, alt) in zip(kutular, [q for q in dortgen if q[0] in "kd"]):
        assert x <= sol and u <= ust + .1 and sag <= x + w and alt <= u + h + .1, "yazı kutusundan taşıyor"
        assert abs((ust - u) - (u + h - alt)) < .15 * c["punto"], "yazı kutusunun ortasında değil"


@pytest.mark.parametrize("ad", ["olagan", "tek", "maddesiz"])
def test_yerlesim_dengelidir(tmp_path, ad):
    """Harita ortalanır ve boyunu doldurur; yazılar kutularının ortasındadır; kollar merkezden dalın kenarına incelerek gider."""
    k, b = tek(tmp_path, ICERIKLER[ad], boyut="orta")
    c = harita.ciz(yazar(k), b)
    f = c["punto"]
    merkez, *dallar = [tuple(map(float, x)) for x in re.findall(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', c["html"])]
    cizgiler = [(float(y), float(x)) for y, x in re.findall(r"([\d.]+)H([\d.]+)", c["html"])]
    ustler = [float(x) for x in re.findall(r"top:([\d.]+)pt", c["html"])]
    assert merkez[0] == pytest.approx(c["en"] - max([x + w for x, _, w, _ in dallar] + [x for _, x in cizgiler]), abs=.1 * f)
    assert min(ustler + [merkez[1]] + [d[1] for d in dallar]) < .3 * f
    assert max([y for y, _ in cizgiler] + [y + h for _, y, _, h in [merkez, *dallar]]) == pytest.approx(c["boy"], abs=.1 * f)
    assert merkez[1] + merkez[3] / 2 == pytest.approx(c["boy"] / 2, abs=.05 * f)
    if len(dallar) == 1:
        assert dallar[0][1] + dallar[0][3] / 2 == pytest.approx(c["boy"] / 2, abs=.05 * f)
    assert 1 < (dallar[0][0] - merkez[0] - merkez[2]) / (harita.ARA_X[0] * f) < 2              # seyrek haritada kollar uzayıp gitmez
    for (x, y, _, h), yol in zip(dallar, re.findall(r'<path d="M([^"]*)Z"', c["html"]), strict=True):
        n = [tuple(map(float, p.split())) for p in yol.split("L")]
        yari = len(n) // 2
        assert ((n[yari - 1][0] + n[yari][0]) / 2, (n[yari - 1][1] + n[yari][1]) / 2) == pytest.approx((x, y + h / 2), abs=.06 * f)
        for (a, z), kalinlik in (((n[0], n[-1]), harita.KOL[0]), ((n[yari - 1], n[yari]), harita.KOL[1])):
            assert ((a[0] - z[0]) ** 2 + (a[1] - z[1]) ** 2) ** .5 == pytest.approx(kalinlik * f, rel=.05, abs=.02)


def test_satirlar_anlamdan_bolunur(tmp_path):
    k, b = tek(tmp_path, """Abdestte Niyet Şart mı?
- Deliller
  - Âyet: yıkamayı emreder, niyeti anmaz
- Mukayese
  - Ayrılığın sebebi: ibadet mi, temizlik mi?
  - Kaynağı: *el-Üm* ve *el-Müdevvene*
  - Kolları: Eserî, Eş'arî, Mâtürîdî
- İzah
  - Âyet: yıkamak mı, namaz için yıkamak mı?
  - Ehl-i sünnetin dört mezhebine göre bu iş sahih midir""", boyut="kucuk")
    c = bosluksuz(harita.ciz(yazar(k), b)["html"])
    for x in ("Âyet: yıkamayı emreder,<br>niyeti anmaz", "Ayrılığın sebebi:<br>ibadet mi, temizlik mi?", "Âyet: yıkamak mı,<br>namaz için yıkamak mı?",
              "Kolları:<br>Eserî, Eş’arî, Mâtürîdî"):
        assert x in c
    k, b = tek(tmp_path, """Abdest, Niyet
- Dal bir
  - Hadis: niyetsiz iş geçersiz mi, sevapsız mı?
  - Âyet: yıkamak mı, namaz için yıkamak mı?
- Dal iki
- Dal üç
  - Uzun bir madde: birinci kısmı burada, kısa""")
    c = bosluksuz(harita.ciz(yazar(k), b)["html"])
    assert "Hadis: niyetsiz iş geçersiz mi, sevapsız mı?" in c and "Abdest, Niyet" in c      # sütun bunun için genişlemez; merkeze dokunulmaz
    k, b = tek(tmp_path, "Merkez\n- Deliller: âyet, hadis ve kıyas\n   - Birinci madde uzunca bir yazıdır\n- Kısa\n   - Öbürü", boyut="orta")
    assert "Deliller: âyet,<br>hadis ve kıyas" in harita.ciz(yazar(k), b)["html"]                              # dalların sütunu da
    assert harita._anlamdan_bol('<i style="a: b">Bir, iki</i>') == [(True, '<i style="a: b">Bir,<br>iki</i>')]     # etiketin içinden bölünmez


def test_bolunmeyen_ibareler(tmp_path):
    y = yazar(oku(tmp_path, "# Bölüm"))
    assert harita._yazi(y, "Ehl-i sünnette *el-Üm*'e göre şart mı") == (
        '<span class="bir">Ehl-i</span>\u00a0sünnette <i><span class="bir">el-Üm</span></i>’e göre şart\u00a0mı')
    for ek in ("mi?", "mu", "midir", "müdür?", "miyiz", "mıydı"):
        assert harita._yazi(y, "Sahih " + ek) == "Sahih\u00a0" + ek
    assert harita._yazi(y, "Üç mum, bir misal") == "Üç mum, bir misal"
    assert harita._yazi(y, "Kasıt ({ar:نية})") == f"Kasıt ({y.ic('{ar:نية}')})"          # etiketin içine dokunulmaz


def test_bos_kisimlar_yazilmaz(tmp_path):
    """Numarasız dala daire, maddesiz dala boş liste (EPUB kabul etmez), açıklamasız haritaya boş satır konmaz."""
    k, b = tek(tmp_path, "Merkez\n- Dal\n1. Numaralı\n   - Madde")
    y = yazar(k)
    assert harita.liste_html(y, b) == ('<figure class="harita"><p class="hrt-kok">Merkez</p><ul class="hrt-dallar"><li><p class="hrt-dal">Dal</p></li>'
                                       '<li><p class="hrt-dal"><span class="hrt-no">1</span> Numaralı</p><ul><li>Madde</li></ul></li></ul></figure>')
    assert "figcaption" not in harita.sayfa_html(y, b)


def test_verilen_boya_yayilir(tmp_path):
    boylar = {}
    for arg in ("", "| 65mm", "| sayfa", "| 40mm"):
        k, b = tek(tmp_path, ICERIKLER["olagan"], "Açıklama " + arg, "orta")
        c = harita.ciz(yazar(k), b)
        boylar[arg] = c["boy"] / harita.MM, c["punto"]
    dogal = boylar[""][0]
    assert 40 < dogal < 60 and 63 < boylar["| 65mm"][0] <= 65 < boylar["| sayfa"][0] < 80   # aralar açılır, en çok üç katına
    assert boylar["| 40mm"][0] <= 40                                                    # sığmayan boyda yazı küçülür
    assert boylar[""][1] == boylar["| 65mm"][1] == boylar["| sayfa"][1] > boylar["| 40mm"][1]


# ---------- çıktılar ----------

@pytest.fixture(scope="module")
def kitap(tmp_path_factory):
    klasor = tmp_path_factory.mktemp("harita")
    tam = HARITA.replace("Konunun haritası", "Sayfa boyunda | sayfa")
    k = oku(klasor, f"# Abdestte Niyet\n\nÖnceki paragraf.\n\n{HARITA}\n\nSonraki paragraf.\n\n{tam}\n\nEn sondaki paragraf.")
    assert not k.hatalar
    return k, klasor, pdf.uret(k, klasor / "k.pdf", html_kaydet=False)


def test_pdf(kitap):
    """Yazılar resim değil, aranabilir; 'sayfa' boyundaki harita sayfada tek başına durur."""
    _, klasor, bilgi = kitap
    assert not [x for x in bilgi["notlar"] if "harita" in x]
    sayfalar = subprocess.run(["pdftotext", str(klasor / "k.pdf"), "-"], capture_output=True, text=True, check=True).stdout.split("\f")
    kendi = [bosluksuz(" ".join(s.split())) for s in sayfalar if "Konunun haritası" in s or "Sayfa boyunda" in s]
    assert len(kendi) == 2
    for s in kendi:
        assert all(x in s for x in ("Deliller", "Ehl-i sünnetin", "el-Üm’de şarttır", "niyeti anmaz", "Mukayese")), s
    assert "Önceki paragraf" in kendi[0] and "Sonraki paragraf" in kendi[0]
    assert "paragraf" not in kendi[1] and "En sondaki paragraf" in sayfalar[next(i for i, s in enumerate(sayfalar) if "Sayfa boyunda" in s) + 1]


def test_kucuk_yazi_bildirilir(tmp_path):
    k, b = tek(tmp_path, AGIR)
    notlar = [x for x in pdf.uret(k, tmp_path / "k.pdf", html_kaydet=False)["notlar"] if "puntoya indi" in x]
    assert len(notlar) == 1 and re.match(r"satır 12: haritanın yazısı \d,\d puntoya indi \(metin 10 punto\)", notlar[0]), notlar
    assert notlar[0].endswith("Madde 1.1: birkaç kelimelik açıklama, sonra biraz daha")
    assert b["cizim"]["punto"] < 8.6


PARAGRAF = "Bu paragraf iki satır tutar ve sayfayı yavaş yavaş doldurur, sonra yerini kendisinden sonra gelene bırakır.\n\n"


def buyuk_harita(aciklama, dal=5):
    return f"::: harita {aciklama}\nMerkez\n" + "\n".join(f"{i}. Dal {i}\n   - Birinci\n   - İkinci\n   - Üçüncü\n   - Dördüncü" for i in range(1, dal + 1)) + "\n:::\n\n"


def sigma_notlari(klasor, govde):
    """→ (kaynak, sayfaya sığmayan haritaların bildirimleri, PDF'in sayfa sayfa yazısı)"""
    k = oku(klasor, govde, "orta")
    assert not k.hatalar
    notlar = [x for x in pdf.uret(k, klasor / "k.pdf", html_kaydet=False)["notlar"] if "sığ" in x]
    return k, notlar, subprocess.run(["pdftotext", str(klasor / "k.pdf"), "-"], capture_output=True, text=True, check=True).stdout.split("\f")


def test_sonraki_sayfaya_gecen_harita_bildirilir(tmp_path):
    """Önünde boşluk bırakıp sonraki sayfaya geçen haritaya oraya sığacağı boy önerilir; o boy yazılınca harita gerçekten oraya çizilir.
    Üstündeki ara başlık da onunla birlikte yer değiştirir. Yazı çok küçülecekse başka çare söylenir."""
    def diz(boylar=("", "")):
        k, notlar, sayfalar = sigma_notlari(tmp_path, (
            f"# Bölüm\n\nİlk.\n\n[sayfa]\n\n{PARAGRAF * 4}Sonuncu.[^a]\n\n[^a]: Dipnot.\n\n{buyuk_harita('Sığar' + boylar[0])}"
            f"[sayfa]\n\n{PARAGRAF * 2}Bitti.\n\n## Üst başlık\n\n### Alt başlık\n\n{buyuk_harita('Başlıklı' + boylar[1])}"
            f"[sayfa]\n\n{PARAGRAF * 11}{buyuk_harita('Sığmaz')}"))
        assert [x.split(":")[0] for x in notlar] == [f"satır {b['satir']}" for b in haritalar(k)][-len(notlar):]
        return notlar, [any(a in x and b in x for x in sayfalar) for a, b in (("Sonuncu", "Sığar"), ("Bitti", "Başlıklı"))]
    notlar, yerinde = diz()
    assert len(notlar) == 3 and yerinde == [False, False], notlar
    for x, sayfa in zip(notlar, "46"):
        assert re.search(rf"harita PDF'in {sayfa}\. sayfasının kalanına sığmadı, .* Boyunu '\| \d+mm' yazarsanız oraya sığar, yazısı (9|1\d)[,\d]* punto olur$", x), x
    assert re.search(r"Oraya sığması için yazısı [1-7][,\d]* puntoya inmeli", notlar[2]), notlar
    notlar, yerinde = diz([" " + re.search(r"\| \d+mm", x)[0] for x in notlar[:2]])
    assert len(notlar) == 1 and yerinde == [True, True], notlar


def test_bilerek_degisen_sayfa_bildirilmez(tmp_path):
    """[sayfa] satırının, bölüm başının ve iki dilli kutunun ardından harita zaten yeni sayfada başlar; '| sayfa' yazılan da öyledir."""
    iki_dilli = "::: paralel Söz | Kaynak, I, 1\nإِنَّمَا الْأَعْمَالُ بِالنِّيَّاتِ\n\nAmeller ancak niyetlere göredir.\n:::\n\n"
    assert not sigma_notlari(tmp_path, (
        f"# Bölüm\n\n{PARAGRAF}[sayfa]\n\n{buyuk_harita('Ayrı')}# Yeni\n\n{buyuk_harita('Başta', 2)}[sayfa]\n\n{PARAGRAF}{buyuk_harita('Tek | sayfa')}"
        f"{PARAGRAF}{iki_dilli}## Ara\n\n{buyuk_harita('Ardı')}"))[1]
    assert not sigma_notlari(tmp_path, buyuk_harita("Kitabın başında", 2) + PARAGRAF * 14)[1]


def test_word(kitap, tmp_path, monkeypatch):
    k, _, bilgi = kitap
    word.uret(k, tmp_path / "k.docx", bilgi)
    belge = Document(tmp_path / "k.docx")
    aciklamalar = [p.get("descr") for p in belge.element.body.iter(qn("wp:docPr")) if "Deliller" in (p.get("descr") or "")]
    assert aciklamalar == ["\n".join(DOKUM)] * 2
    en = Duzen(k.meta).icerik_gen
    assert [round(s.width.mm) for s in belge.inline_shapes][:2] == [round(en)] * 2
    yazilar = [p.text for p in belge.paragraphs]
    assert yazilar.count("Konunun haritası") == 1 and "Deliller" not in yazilar

    monkeypatch.setattr(harita.shutil, "which", lambda _: None)           # pdftoppm yok: harita liste olarak girer
    bilgi = word.uret(k, tmp_path / "l.docx", bilgi)
    yazilar = [p.text for p in Document(tmp_path / "l.docx").paragraphs]
    bas = yazilar.index("1. Deliller")
    assert yazilar[bas - 1:bas + 8] == [re.sub(r"^ *(- )?", "", s) for s in DOKUM]
    assert sum("haritanın resmi üretilemedi" in x for x in bilgi["notlar"]) == 2


def test_resim_kitabin_rengindedir(tmp_path, monkeypatch):
    """Harita siyah-beyaz kitapta renksiz, renkli kitapta vurgu rengiyle çizilir; resim çıkmazsa None döner."""
    k, b = tek(tmp_path, ICERIKLER["tek"])
    y = yazar(k)

    def renkler():
        b.pop("cizim", None)
        with Image.open(io.BytesIO(harita.resim(k, y.yt, y.d, b)[0])) as i:
            return {r for _, r in i.convert("RGB").getcolors(1 << 24)}
    assert (0, 0, 0) in renkler() and all(max(r) == min(r) for r in renkler())
    for calisma, dosya in ((1, b"x"), (0, None)):
        def kos(komut, **_):
            if dosya:
                Path(komut[-1] + ".png").write_bytes(dosya)
            return subprocess.CompletedProcess(komut, calisma)
        with monkeypatch.context() as m:
            m.setattr(harita.subprocess, "run", kos)
            assert harita.resim(k, y.yt, y.d, b) is None
    k.meta.update(renk="renkli", vurgu_rengi="#804000")
    assert (0x80, 0x40, 0) in renkler()


def test_epub_web_txt(kitap, tmp_path):
    """E-kitapta ve web'de resim yoktur, harita iç içe listedir; TXT'de girintili satırlardır."""
    k, _, _ = kitap
    epub.uret(k, tmp_path / "k.epub")
    with zipfile.ZipFile(tmp_path / "k.epub") as z:
        govde = "".join(z.read(n).decode("utf-8") for n in z.namelist() if n.endswith("xhtml"))
        assert ".hrt-dallar" in "".join(z.read(n).decode("utf-8") for n in z.namelist() if n.endswith(".css"))
    web.uret(k, tmp_path / "web", tilavet=False)
    for sayfa in (govde, (tmp_path / "web" / "index.html").read_text(encoding="utf-8")):
        sekiller = re.findall(r'<figure class="harita">(.*?)</figure>', sayfa, re.S)
        assert len(sekiller) == 2 and "<img" not in sekiller[0] and "<svg" not in sekiller[0]
        assert re.findall(r'<span class="hrt-no">(\d)</span> (\w+)', sekiller[0]) == [("1", "Deliller"), ("2", "Görüşler"), ("3", "Mukayese")]
        assert len(re.findall("<li>", sekiller[0])) == 8 and "<figcaption>Konunun haritası</figcaption>" in sekiller[0]
    metin.uret(k, tmp_path / "k.txt")
    yazi = (tmp_path / "k.txt").read_text(encoding="utf-8")
    assert "\n".join(["[Harita: Konunun haritası]", *DOKUM]) in yazi


# ---------- denetim ve onay ----------
BOLUM = "# Konu\n\n## Mesele Nedir?\n\nMetin.\n\n## Usul\n\nMetin.\n\n%s\n\n## 1. Deliller\n\nMetin.\n\n## 2. Görüşler\n\n### Alt başlık\n\nMetin.\n\n## 3. Mukayese\n\nMetin.\n\n::: izah Aynı Âyet\n\nMetin.\n\n:::\n\n## Özet\n\nMetin."


@pytest.mark.parametrize("dallar, bulgular", [
    (["1. Deliller", "2. Görüşler", "3. Mukayese", "- İzah"], []),
    (["- DELİLLER", "- *Görüşler*", "- Mukayese", "- Aynı Âyet"], []),
    (["- Deliller", "- Görüşler"], []),                                                    # sondaki başlıklar haritaya girmek zorunda değil
    (["- Mesele nedir?", "- Deliller", "- Görüşler"], []),                                 # haritadan önceki 'Usul' başlığı da
    (["- Deliller", "- Mukayese", "- İzah"], ["'2. Görüşler' ara başlığı yok"]),
    (["- Deliller", "- Dört görüş", "- Mukayese"], ["'Dört görüş' dalı var, bölümde bu adla ara başlık yok", "'2. Görüşler' ara başlığı yok"]),
    (["- Görüşler", "- Deliller", "- Mukayese"], ["dalların sırası bölümdeki ara başlıklarınkinden farklı"]),
    (["- Mukayese", "- Özet"], []),                                                        # aradaki izah da
    (["- Deliller", "- Dört görüş"], ["'Dört görüş' dalı var, bölümde bu adla ara başlık yok"]),
    (["- Sözlükte", "- Fıkıhta", "- Deliller"], []),                                       # dalları başlıklardan alınmamış harita
])
def test_dallar_ara_basliklari_tutar(tmp_path, dallar, bulgular):
    k = oku(tmp_path, BOLUM % "\n".join(["::: harita", *dallar, ":::"]))
    assert not k.hatalar
    beklenen = [f"satır {haritalar(k)[0]['satir']}: haritada {b}" for b in bulgular]
    assert harita.denetle(k) == beklenen
    assert [b for b in denetim.denetle(k) if "harita" in b] == beklenen


def test_dalsiz_harita_denetimi_durdurmaz(tmp_path):
    k = oku(tmp_path, BOLUM % "::: harita\nYalnız merkez\n:::")
    assert k.hatalar and harita.denetle(k) == []


def test_haritadaki_degisiklik_onayi_dusurur(tmp_path):
    def ozet(govde):
        return onay.birimler(oku(tmp_path, govde))[0]["ozet"]
    ilk = BOLUM % HARITA
    assert ozet(ilk) == ozet(ilk) != ozet(ilk.replace("dört mezhebi", "üç mezhebi"))
