# -*- coding: utf-8 -*-
"""Derleme kitap: `yeni --tur derleme` örneği kuruyor mu, örnek kendi usulüne uyuyor mu, izahın başlığı bölünüyor mu?

Çalıştırma (depo kökünden): python3 -m pytest -q .claude/skills/islami-kitap/tests/test_derleme.py
Ağ kullanılmaz: âyetin yerine yer tutucu kelimeler konur, Şâmile sayfası açılmaz.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

SKILL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SKILL / "scripts"))
from ik import defter, denetim, harita, kaynak, mukabele, pdf, samile  # noqa: E402

DOSYALAR = ["denetim/kaynak-defteri.yaml", "kitap.md", "notlar/bolum1-plan.md"]
IZAH = ["Ne aranıyor?", "Delil delil", "Bir bakışta", "Kilit kavramlar", "Neden önemli?"]


def yeni(klasor, *ek):
    return subprocess.run([sys.executable, "-I", str(SKILL / "scripts" / "kitap.py"), "yeni", str(klasor), *ek],
                          capture_output=True, text=True)


def dosyalar(klasor):
    return sorted(f.relative_to(klasor).as_posix() for f in klasor.rglob("*") if f.is_file())


@pytest.fixture(scope="module")
def ornek(tmp_path_factory):
    """Komutun kurduğu örnek konu, okunmuş hâliyle."""
    klasor = tmp_path_factory.mktemp("derleme") / "kitabim"
    s = yeni(klasor, "--tur", "derleme")
    assert s.returncode == 0, s.stdout + s.stderr
    assert dosyalar(klasor) == DOSYALAR
    (klasor / ".onbellek").mkdir()
    (klasor / ".onbellek" / "ayetler.json").write_text(json.dumps({"5:6": {"qpc": " ".join(["كلمة"] * 40)}}), encoding="utf-8")
    return kaynak.oku(klasor / "kitap.md", cevrimdisi=True)


@pytest.fixture(scope="module")
def kayitlar(ornek):
    hatalar = []
    k = defter.defter_oku(Path(ornek.klasor) / "denetim" / defter.DEFTER_ADI, hatalar)
    assert k and not hatalar
    return k


def test_tursuz_yeni_degismedi(tmp_path):
    assert yeni(tmp_path / "k").returncode == 0
    assert dosyalar(tmp_path / "k") == ["kitap.md"]
    assert (tmp_path / "k" / "kitap.md").read_bytes() == (SKILL / "assets" / "sablon" / "kitap.md").read_bytes()


@pytest.mark.parametrize("dosya", DOSYALAR)
def test_var_olan_dosya_ezilmez(tmp_path, dosya):
    benim = tmp_path / dosya
    benim.parent.mkdir(parents=True, exist_ok=True)
    benim.write_text("benim", encoding="utf-8")
    s = yeni(tmp_path, "--tur", "derleme")
    assert s.returncode == 1 and "zaten var" in s.stdout
    assert dosyalar(tmp_path) == [dosya] and benim.read_text(encoding="utf-8") == "benim"


def test_ornek_hatasiz(ornek):
    denetim.denetle(ornek)
    assert not ornek.hatalar
    assert len(ornek.uyarilar) == 1 and ornek.uyarilar[0].startswith("TASLAK"), ornek.uyarilar


def test_ornek_usule_uyar(ornek):
    """Örneğin sırası ve izahın başlıkları, usul belgesindeki tablolarla aynıdır."""
    ana = [b for b in ornek.bloklar if b["kisim"] == "metin"]
    basliklar = {s: [b["metin"] for b in ana if b["tur"] == "baslik" and b["seviye"] == s] for s in (2, 3)}
    assert basliklar[2] == ["Mesele Nedir?", "Deliller", "Görüşler", "Mukayese", "Claude'un Yorumu", "Özet"]
    assert basliklar[3][-len(IZAH):] == IZAH
    (h,) = [b for b in ana if b["tur"] == "harita"]            # dallar: haritadan sonraki ara başlıklar ve izah; yorum ve özet girmez
    assert [d["metin"] for d in h["dallar"]] == [*basliklar[2][1:4], "İzah"] and h["boy"] == harita.SAYFA
    belge = (SKILL / "references" / "derleme-kitap.md").read_text(encoding="utf-8")
    assert re.findall(r"(?m)^\| ([^|]+\?|Delil delil|Bir bakışta|Kilit kavramlar) \|", belge) == ["Mesele nedir?", *IZAH]


def test_ornekte_basilan_arapca_defterde(ornek, kayitlar, tmp_path):
    kutular = mukabele.basilan_dene(ornek, kayitlar, samile.Depo(tmp_path, cevrimdisi=True))
    assert len(kutular) == 6
    for s in kutular:
        assert [b.metin for b in s.bulgular] == ["sayfa açılamadı: yalnız defterdeki alıntıyla karşılaştırıldı"], s.ad


def test_ornekteki_kaynaklar_defterde(ornek, kayitlar):
    """Dipnotta ve kutunun altında yazılan her yerin kaydı vardır, söz söyleyenine nispet edilmiştir. Kaydı silinen eser bildirilir."""
    assert defter.denetle(ornek) == ([], ["kaynak-defteri.yaml: 27 alıntı linkindeki sayfayla karşılaştırılmadı: kitap.py mukabele <kitap.md>"])
    for eser in {r["eser"] for r in kayitlar}:
        bulgular = defter.anilanlari_denetle(ornek, [r for r in kayitlar if r["eser"] != eser], [], [])
        assert len(bulgular) == 1 and "kaynağın kaydı yok" in bulgular[0], (eser, bulgular)


def test_izah_basligi_bolunmez(tmp_path):
    """Her bölümde bir satır daha vardır, izah sayfanın her yüksekliğine rastlar: etiketi, başlığı ve ilk paragrafı ayrılmaz."""
    n = 40
    kunye = ["baslik: Sınama", "boyut: cep", "tasma: 0", "acilis_sayfasi: hayır", "besmele_sayfasi: hayır", "icindekiler: hayır", "bolum_sag_sayfa: hayır"]
    bolumler = [f"# Bölüm {i}\n\n" + "Kısa satır.\n\n" * i + f"::: izah BAS{i}X\n\n### SOR{i}X\n\nIZH{i}X " + "okumak anlamak yaşamak " * 12 + "\n\n:::"
                for i in range(n)]
    yol = tmp_path / "kitap.md"
    yol.write_text("\n".join(["---", *kunye, "---", "", "\n\n".join(bolumler), ""]), encoding="utf-8")
    pdf.uret(kaynak.oku(yol, cevrimdisi=True), tmp_path / "k.pdf", html_kaydet=False)
    sayfalar = subprocess.run(["pdftotext", "-layout", str(tmp_path / "k.pdf"), "-"], capture_output=True, text=True, check=True).stdout.split("\f")
    ayrilan = []
    for i in range(n):
        yer = [[s for s, metin in enumerate(sayfalar) if re.search(rf"\b{ad}{i}X\b", metin)] for ad in ("BAS", "SOR", "IZH")]
        assert all(yer), f"{i}. bölüm sayfalarda bulunamadı: {yer}"
        if "İZAH" not in sayfalar[yer[0][-1]] or not yer[0][-1] == yer[1][-1] == yer[2][0]:
            ayrilan.append(i)
    assert not ayrilan
