# -*- coding: utf-8 -*-
"""Uzman onayı ve TASLAK işareti: onaylanmamış kitap işaretsiz basılabiliyor mu?

Çalıştırma (depo kökünden): python3 -m pytest -q .claude/skills/islami-kitap/tests
"""
import re
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
from ik import kaynak, onay  # noqa: E402

KUNYE = ["baslik: Onay Sınaması", "boyut: cep", "tasma: 0", "acilis_sayfasi: hayır", "besmele_sayfasi: hayır", "icindekiler: hayır"]
BOLUMSUZ = "## Mesele nedir?\n\nBirinci cümle.[^1]\n\n### Deliller\n\nİkinci cümle.\n\n[^1]: Dipnot."
BOLUMLU = "# Bir\n\nMetin.\n\n# İki\n\nMetin."
IZAHLI = "# Bir\n\nMetin.\n\n::: izah Açıklama\nİzah cümlesi.\n:::"
TERCUMELI = "# Bir\n\n::: paralel Başlık | عنوان\nنص.\n\n---\n\nTercüme.\n:::\n\n::: izah Açıklama\nİzah cümlesi.\n:::"
ON_SON = "== ÖN KISIM ==\n\n# Bu Kitap Hakkında\n\nTanıtım.\n\n== ANA METİN ==\n\n{}\n\n== SON KISIM ==\n\n# Kaynakça\n\n- Eser."


def kur(klasor, metin, uzman_onayi="gerekli"):
    yol = klasor / "kitap.md"
    yol.write_text("\n".join(["---", *KUNYE, f"uzman_onayi: {uzman_onayi}", "---", "", metin, ""]), encoding="utf-8")
    return yol


def oku(yol):
    return kaynak.oku(yol, cevrimdisi=True)


def kisimlar(k):
    return [(b["tur"], b["kisim"]) for b, _, _ in k.onay]


@pytest.mark.parametrize("metin, beklenen", [
    (BOLUMSUZ, [("bolum", "Ana metin")]),
    (ON_SON.format(BOLUMSUZ), [("bolum", "Ana metin")]),
    ("Başlıksız tek paragraf.", [("bolum", "Ana metin")]),
    ("::: hadis Buhârî, Îmân, 1\nHadisin tercümesi.\n:::", [("bolum", "Ana metin")]),
    (BOLUMLU, [("bolum", "Bir"), ("bolum", "İki")]),
    (ON_SON.format(BOLUMLU), [("bolum", "Bir"), ("bolum", "İki")]),
    ("Baş paragraf.\n\n" + BOLUMLU, [("bolum", "Ana metnin başı"), ("bolum", "Bir"), ("bolum", "İki")]),
    (IZAHLI, [("bolum", "Bir")]),
    (TERCUMELI, [("tercume", "Başlık"), ("izah", "Açıklama")]),
    (TERCUMELI + "\n\n# İki\n\nMetin.", [("tercume", "Başlık"), ("izah", "Açıklama"), ("bolum", "İki")]),
    ("== ÖN KISIM ==\n\n# Giriş\n\n::: izah Ön\nMetin.\n:::\n\n== ANA METİN ==\n\n" + IZAHLI, [("izah", "Ön"), ("bolum", "Bir")]),
], ids=["bölümsüz", "bölümsüz, ön ve son kısımlı", "başlıksız", "yalnız kutu", "bölümlü", "bölümlü, ön ve son kısımlı",
        "bölümden önce metin", "izahlı", "iki dilli", "iki dilli ve düz bölüm", "ön kısımda izah"])
def test_onaysiz_kitap_taslaktir(tmp_path, metin, beklenen):
    k = oku(kur(tmp_path, metin))
    assert kisimlar(k) == beklenen
    assert k.taslak
    assert [b for b in k.bloklar if b["tur"] == "kutu" and b["kutu"] == "uyari"], "uyarı kutusu eklenmemiş"


def test_bolumsuz_kitapta_onay_kaydi(tmp_path):
    yol = kur(tmp_path, ON_SON.format(BOLUMSUZ))
    onay.kaydet(oku(yol), "bolum", "Ana metin", "Sınama Uzmanı")
    assert not oku(yol).taslak
    metin = yol.read_text(encoding="utf-8")
    for eski, yeni in (("Birinci cümle", "Başka cümle"), ("[^1]: Dipnot.", "[^1]: Başka not."), ("İkinci cümle", "Değişen cümle")):
        assert metin.count(eski) == 1
        yol.write_text(metin.replace(eski, yeni), encoding="utf-8")
        k = oku(yol)
        assert k.taslak and k.onay[0][2] == "değişti", f"onay düşmedi: {eski}"
    yol.write_text(metin.replace("Tanıtım.", "Başka tanıtım."), encoding="utf-8")
    assert not oku(yol).taslak, "ön kısım değişince ana metnin onayı düşmemeli"


def test_yalniz_izahin_onayi_yetmez(tmp_path):
    """İki dilli kutusu olmayan kitapta izah, bölümünün parçasıdır; ana metin okunmadan TASLAK kalkmaz."""
    yol = kur(tmp_path, IZAHLI)
    with pytest.raises(ValueError):
        onay.kaydet(oku(yol), "izah", "Açıklama", "Sınama Uzmanı")
    onay.kaydet(oku(yol), "bolum", "Bir", "Sınama Uzmanı")
    assert not oku(yol).taslak
    metin = yol.read_text(encoding="utf-8")
    for eski in ("Metin.", "İzah cümlesi."):
        yol.write_text(metin.replace(eski, "Değişti."), encoding="utf-8")
        assert oku(yol).onay[0][2] == "değişti", f"onay düşmedi: {eski}"


@pytest.mark.parametrize("ek", ["\n\n# İki\n\nMetin.", "\n\n\n== SON KISIM ==\n\n# Kaynakça\n\n- Eser."], ids=["yeni bölüm", "kaynakça"])
def test_ardina_eklenen_metin_onayi_dusurmez(tmp_path, ek):
    onay.kaydet(oku(kur(tmp_path, IZAHLI)), "bolum", "Bir", "Sınama Uzmanı")
    assert oku(kur(tmp_path, IZAHLI + ek)).onay[0][2] == "onaylı"


@pytest.mark.parametrize("deger", ["yok", "hayır", '""'])
def test_onay_istenmeyen_kitap(tmp_path, deger):
    assert not oku(kur(tmp_path, BOLUMSUZ, deger)).taslak


def test_metni_olmayan_kitap(tmp_path):
    k = oku(kur(tmp_path, "== ÖN KISIM ==\n\n# Bu Kitap Hakkında\n\nTanıtım."))
    assert not k.taslak and any("onaya tabi kısım bulunamadı" in u for u in k.uyarilar)


@pytest.mark.parametrize("metin", [BOLUMSUZ, BOLUMLU], ids=["bölümsüz", "bölümlü"])
def test_filigran_her_sayfada(tmp_path, metin):
    """Asıl çıktıda: PDF'in her sayfasında, metnin arkasında TASLAK yazar. Dönük yazının harfleri tek tek çıkar; boylarından tanınır."""
    yol = kur(tmp_path, ON_SON.format(metin))
    s = subprocess.run([sys.executable, "-I", str(SCRIPTS / "kitap.py"), "yap", str(yol), "--bicim", "pdf", "--cevrimdisi"],
                       capture_output=True, text=True)
    assert s.returncode == 0, s.stdout + s.stderr
    pdf = next((tmp_path / "cikti").glob("*.pdf"))
    kutular = subprocess.run(["pdftotext", "-bbox", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    sayfalar = kutular.split("<page ")[1:]
    assert len(sayfalar) >= 4
    for no, sayfa in enumerate(sayfalar, 1):
        buyuk = [(float(x), harf) for x, ust, alt, harf in
                 re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="[\d.]+" yMax="([\d.]+)">(\w)</word>', sayfa)
                 if float(alt) - float(ust) > 40]
        assert "".join(harf for _, harf in sorted(buyuk)) == "TASLAK", f"PDF s. {no}: {buyuk}"
