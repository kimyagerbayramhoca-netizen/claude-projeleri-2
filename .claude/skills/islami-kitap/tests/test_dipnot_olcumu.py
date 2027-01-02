# -*- coding: utf-8 -*-
"""Paragrafın ortasındaki dipnotlar iki dilli çiftin yüksekliğini şişirip onu boş yere iki açılıma bölüyor mu?"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from ik import kaynak, paralel, pdf  # noqa: E402
from ik.yazitipi import YaziTipleri, hecelemeyi_kaydet  # noqa: E402

CUMLE = "Haberi nakleden kimse güvenilir ise sözü kabul edilir ve onunla amel etmek gerekir."
METIN = """---
baslik: "Deneme"
yazar: "Örnek Yazar"
boyut: ders
---

# Bölüm

::: paralel Başlık | باب | Örnek, *Kitap*, I, 1
قَالَ الْمُصَنِّفُ: خَبَرُ الْوَاحِدِ مَقْبُولٌ.

قَالَ الْمُصَنِّفُ: خَبَرُ الْوَاحِدِ مَقْبُولٌ.
---
%s

%s
:::

%s
"""


def _kitap(klasor, yer, cumle=9, dipnot=8):
    """İki Türkçe paragraf ve sekiz dipnot; işaretler cümlelerin ardında ("orta") ya da hepsi metnin sonunda ("son")."""
    isaret = [f"[^d{i}]" for i in range(dipnot)]
    if yer == "orta":
        c = [CUMLE + (isaret[i // 2] if i % 2 == 0 and i // 2 < dipnot else "") for i in range(2 * cumle)]
    else:
        c = [CUMLE] * (2 * cumle - 1) + [CUMLE + "".join(isaret)]
    tanim = "\n\n".join(f"[^d{i}]: Bu, {i + 1}. dipnottur ve bir satırdan kısadır." for i in range(dipnot))
    klasor.mkdir(exist_ok=True)
    (klasor / "kitap.md").write_text(METIN % (" ".join(c[:cumle]), " ".join(c[cumle:]), tanim), encoding="utf-8")
    return kaynak.oku(klasor / "kitap.md")


@pytest.fixture(scope="module", autouse=True)
def _hazirla():
    hecelemeyi_kaydet()


def test_dipnotun_yeri_yuksekligi_degistirmez(tmp_path):
    def tr_yuksekligi(yer):
        k = _kitap(tmp_path / yer, yer)
        return next(iter(paralel.olc(k, YaziTipleri("Gentium Book Plus"), pdf.Duzen(k.meta)).values()))[0]
    orta, son = tr_yuksekligi("orta"), tr_yuksekligi("son")
    assert orta > 60 and abs(orta - son) < 6  # en çok bir satır fark


def test_sigan_cift_tek_acilimda_kalir(tmp_path):
    k = _kitap(tmp_path, "orta", cumle=10)
    notlar = " ".join(pdf.uret(k, tmp_path / "k.pdf", html_kaydet=False)["notlar"])
    assert "1 çift, 1 karşılıklı açılım" in notlar and "sağlanamadı" not in notlar


def _oran(k):
    d = pdf.Duzen(k.meta)
    tr, ar, dn_tr, dn_ar = next(iter(paralel.olc(k, YaziTipleri("Gentium Book Plus"), d).values()))
    return max(tr + paralel.DN_PAYI * dn_tr, ar + paralel.DN_PAYI * dn_ar) / d.icerik_yuk


def _kil_payi(klasor):
    """Hesapta sayfanın %97'sini aşan ama sayfayı aşmayan bir çift."""
    for cumle in range(10, 20):
        for dipnot in range(1, 9):
            k = _kitap(klasor, "orta", cumle=cumle, dipnot=dipnot)
            if 0.97 < _oran(k) <= 1:
                return k
    raise AssertionError("kıl payı sığan örnek bulunamadı")


def test_kil_payi_sigan_cift_bolunmez(tmp_path):
    notlar = " ".join(pdf.uret(_kil_payi(tmp_path), tmp_path / "k.pdf", html_kaydet=False)["notlar"])
    assert "1 çift, 1 karşılıklı açılım" in notlar and "sağlanamadı" not in notlar


def test_sigar_gorunup_tasan_cift_bolunur(tmp_path, monkeypatch):
    """Ölçüm yanılıp uzun çifti kıl payı sığar gösterirse, basılan sayfada taştığı görülür ve çift o zaman bölünür."""
    gercek = paralel.olc

    def yanilan(k, yt, d):
        return {a: (min(tr, 0.98 * d.icerik_yuk - paralel.DN_PAYI), ar, x, y) for a, (tr, ar, x, y) in gercek(k, yt, d).items()}
    monkeypatch.setattr(paralel, "olc", yanilan)
    k = _kitap(tmp_path, "orta", cumle=16)
    notlar = " ".join(pdf.uret(k, tmp_path / "k.pdf", html_kaydet=False)["notlar"])
    assert "1 çift, 2 karşılıklı açılım" in notlar and "sağlanamadı" not in notlar
