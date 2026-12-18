"""belge.py testleri: python3 -m pytest .claude/skills/teklif-ve-teslim/tests -q"""
import copy
import datetime as dt
import importlib.util
import json
import shutil
import subprocess
import sys
from decimal import Decimal
from pathlib import Path

import pytest

YOL = Path(__file__).resolve().parents[1] / "scripts" / "belge.py"
spec = importlib.util.spec_from_file_location("belge", YOL)
bg = importlib.util.module_from_spec(spec)
sys.modules["belge"] = bg
spec.loader.exec_module(bg)

ORNEK = {
    "teklif_no": "T-2026-001", "tarih": "2026-12-18", "gecerlilik_gun": 15, "para_birimi": "TRY",
    "saglayici": {"ad": "Örnek Yazılım", "adres": "Ankara", "eposta": "a@b.com", "iban": "TR00 0000"},
    "musteri": {"ad": "Deneme Ltd. Şti.", "tur": "sirket"},
    "is_tanimi": "Panel geliştirme.",
    "kapsam": ["Web paneli"], "kapsam_disi": ["Mobil uygulama"], "teslim_edilecekler": ["Kaynak kod"],
    "takvim": [{"asama": "Geliştirme", "sure": "3 hafta"}],
    "kalemler": [{"aciklama": "Geliştirme", "miktar": 10, "birim": "saat", "birim_fiyat": 1000}],
    "indirim": 0, "kdv_orani": 20, "stopaj_orani": 0,
    "odeme_plani": [{"oran": 50, "kosul": "Onayda"}, {"oran": 50, "kosul": "Teslimde"}],
    "revizyon_hakki": 2, "kabul_suresi_gun": 7, "garanti_gun": 30,
    "fikri_mulkiyet": "devir", "kisisel_veri": False,
}


def t(**degis):
    x = copy.deepcopy(ORNEK)
    x.update(degis)
    return x


# ------------------------------------------------------------------ biçim ve hesap

def test_tutar_turkce_bicim():
    assert bg.tutar(Decimal("1234567.891")) == "1.234.567,89 TL"
    assert bg.tutar(Decimal("0.005")) == "0,01 TL"          # yarım yukarı
    assert bg.tutar(Decimal("999")) == "999,00 TL"
    assert bg.tutar(Decimal("1000"), "EUR") == "1.000,00 EUR"


def test_hesap_kdv():
    h = bg.hesapla(t())
    assert (h["ara"], h["kdv"], h["genel"], h["net"]) == (10000, 2000, 12000, 12000)


def test_hesap_indirim_ve_kurus():
    h = bg.hesapla(t(kalemler=[{"aciklama": "a", "miktar": "0,5", "birim_fiyat": "2000,01"}], indirim="0,01"))
    assert h["ara"] == Decimal("1000.01")     # 0,5 × 2000,01 = 1000,005 → 1000,01 (yarım yukarı)
    assert h["matrah"] == Decimal("1000.00")
    assert h["kdv"] == Decimal("200.00")


@pytest.mark.parametrize("deger", ["1.250", "1,250", "12.500.000", "333,335", "10.001"])
def test_belirsiz_ya_da_fazla_haneli_para_reddedilir(deger):
    with pytest.raises(bg.Hata):
        bg.hesapla(t(kalemler=[{"aciklama": "a", "miktar": 1, "birim_fiyat": deger}]))


@pytest.mark.parametrize("deger,beklenen", [("1250", 1250), ("1250,50", Decimal("1250.50")), (1250.5, Decimal("1250.5")),
                                            ("0,5", Decimal("0.5"))])
def test_gecerli_para(deger, beklenen):
    assert bg.hesapla(t(kalemler=[{"aciklama": "a", "miktar": 1, "birim_fiyat": deger}]))["ara"] == beklenen


def test_hesap_stopaj_smm():
    # serbest meslek: brüt 10.000, KDV 2.000, %20 stopaj 2.000 → net ele geçen 10.000
    h = bg.hesapla(t(stopaj_orani=20))
    assert (h["stopaj"], h["genel"], h["net"]) == (2000, 12000, 10000)


def test_hesap_kdv_tevkifati():
    h = bg.hesapla(t(kdv_tevkifati="9/10"))
    assert h["tevkifat"] == 1800 and h["net"] == 10200


@pytest.mark.parametrize("oran", [18, 8, 21, "yirmi", 20.5])
def test_gecersiz_kdv(oran):
    with pytest.raises(bg.Hata):
        bg.hesapla(t(kdv_orani=oran))


@pytest.mark.parametrize("tev", ["11/10", "0/10", "1/10", "6/10", "1/2", "abc"])
def test_gecersiz_tevkifat(tev):
    with pytest.raises(bg.Hata):
        bg.hesapla(t(kdv_tevkifati=tev))


def test_kdv_sifirken_tevkifat_olmaz():
    with pytest.raises(bg.Hata, match="sıfır"):
        bg.hesapla(t(kdv_orani=0, kdv_tevkifati="9/10"))


def test_kdv_sifirsa_istisna_gerekcesi_zorunlu():
    with pytest.raises(bg.Hata, match="kdv_istisna_gerekcesi"):
        bg.dogrula_teklif(t(kdv_orani=0))
    bg.dogrula_teklif(t(kdv_orani=0, kdv_istisna_gerekcesi="KDVK md. 11/1-a"))


def test_indirim_ara_toplami_gecemez():
    with pytest.raises(bg.Hata):
        bg.hesapla(t(indirim=10001))


def test_taksitler_toplama_kurusu_kurusuna_uyar():
    h = bg.hesapla(t(kalemler=[{"aciklama": "a", "miktar": 1, "birim_fiyat": "100.01"}], stopaj_orani=20))
    plan = [{"oran": 33.33, "kosul": "a"}, {"oran": 33.33, "kosul": "b"}, {"oran": 33.34, "kosul": "c"}]
    assert sum(bg.odeme_tutarlari(h, plan)) == h["genel"]
    assert sum(bg.odeme_tutarlari(h, plan, "net")) == h["net"]


# ------------------------------------------------------------------ doğrulama

def test_ornek_gecerli():
    h, uyarilar = bg.dogrula_teklif(t())
    assert h["genel"] == 12000
    metin = " ".join(uyarilar)
    assert "avukata" in metin and "FSEK md. 52" in metin and "KVKK" not in metin


@pytest.mark.parametrize("alan", ["kapsam_disi", "takvim", "kalemler", "teslim_edilecekler", "is_tanimi"])
def test_zorunlu_alan(alan):
    with pytest.raises(bg.Hata, match=alan):
        bg.dogrula_teklif(t(**{alan: []}))


def test_kisisel_veri_acikca_secilmeli():
    x = t()
    del x["kisisel_veri"]
    with pytest.raises(bg.Hata, match="kisisel_veri"):
        bg.dogrula_teklif(x)
    with pytest.raises(bg.Hata):
        bg.dogrula_teklif(t(kisisel_veri="evet"))


def test_garanti_sifir_olabilir():
    bg.dogrula_teklif(t(garanti_gun=0, revizyon_hakki=0))


def test_odeme_orani_100_olmali():
    with pytest.raises(bg.Hata, match="100"):
        bg.dogrula_teklif(t(odeme_plani=[{"oran": 50, "kosul": "a"}, {"oran": 40, "kosul": "b"}]))


@pytest.mark.parametrize("deger", ["‹doldurun›", "TODO yaz", "{{MUSTERI}}", "lorem ipsum"])
def test_yer_tutucu_reddi(deger):
    with pytest.raises(bg.Hata, match="doldurulmamış"):
        bg.dogrula_teklif(t(is_tanimi=deger))


def test_yer_tutucu_ic_ice_alanda():
    x = t()
    x["musteri"]["adres"] = "‹doldurun›"
    with pytest.raises(bg.Hata, match="musteri.adres"):
        bg.dogrula_teklif(x)


def test_musteri_turu_ve_fm():
    with pytest.raises(bg.Hata):
        bg.dogrula_teklif(t(musteri={"ad": "x", "tur": "firma"}))
    with pytest.raises(bg.Hata):
        bg.dogrula_teklif(t(fikri_mulkiyet="saglayicida"))


def test_teklif_no_dosya_adi_guvenli():
    with pytest.raises(bg.Hata):
        bg.dogrula_teklif(t(teklif_no="../x"))


def test_iletisim_gerekli():
    with pytest.raises(bg.Hata, match="eposta"):
        bg.dogrula_teklif(t(saglayici={"ad": "a", "adres": "b"}))


def test_uyarilar():
    _, u = bg.dogrula_teklif(t(kisisel_veri=True, para_birimi="USD", doviz_istisnasi="musteri_yurt_disinda_yerlesik",
                               stopaj_orani=20, yetkili_mahkeme="Ankara", musteri={"ad": "B", "tur": "kamu"}))
    metin = " ".join(u)
    for parca in ("KVKK", "Döviz", "mali müşavir", "HMK", "4734"):
        assert parca in metin


def test_tuketici_bu_surumde_reddedilir():
    with pytest.raises(bg.Hata, match="6502"):
        bg.dogrula_teklif(t(musteri={"ad": "Ali Veli", "tur": "tuketici"}))


@pytest.mark.parametrize("istisna", [None, "", "yok"])
def test_doviz_istisnasiz_reddedilir(istisna):
    with pytest.raises(bg.Hata, match="32 sayılı"):
        bg.dogrula_teklif(t(para_birimi="EUR", doviz_istisnasi=istisna))


def test_doviz_istisnayla_kabul():
    bg.dogrula_teklif(t(para_birimi="EUR", doviz_istisnasi="ihracat_doviz_kazandirici"))
    assert "Merkez Bankası" in dict(bg.sartlar(t(para_birimi="EUR", doviz_istisnasi="yurt_disinda_ifa")))["Ödeme ve gecikme"]


def test_yetki_maddesi_yalniz_verilince():
    assert "Uyuşmazlık" not in dict(bg.sartlar(t()))
    assert "Ankara" in dict(bg.sartlar(t(yetkili_mahkeme="Ankara")))["Uyuşmazlık"]


def test_odeme_vade_temerrut_askiya_alma():
    metin = dict(bg.sartlar(t()))["Ödeme ve gecikme"]
    assert "7 gün" in metin and "temerrüde" in metin and "durdurabilir" in metin
    assert "10 gün" in dict(bg.sartlar(t(odeme_vadesi_gun=10)))["Ödeme ve gecikme"]
    with pytest.raises(bg.Hata):
        bg.dogrula_teklif(t(odeme_vadesi_gun=0))


def test_stopajda_odeme_maddesi_kesintiyi_anlatir():
    assert "stopajı" in dict(bg.sartlar(t(stopaj_orani=20)))["Ödeme ve gecikme"]
    assert "stopajı" not in dict(bg.sartlar(t()))["Ödeme ve gecikme"]


def test_fesih_tbk_484():
    metin = dict(bg.sartlar(t()))["Sözleşmenin sona ermesi"]
    assert "484" in metin and "diğer zararları" in metin


def test_teslim_iletimle_olur_ve_gizli_ayip():
    metin = dict(bg.sartlar(t()))["Teslim ve kabul"]
    assert "iletilmesiyle" in metin and "bildirilmezse iş bu ayıpla birlikte kabul" in metin


def test_bildirim_ve_butunluk_maddeleri():
    basliklar = dict(bg.sartlar(t()))
    assert "Bildirimler" in basliklar and "Bütünlük" in basliklar


def test_ek_teklif_ana_teklife_baglanir():
    sart = dict(bg.sartlar(t(teklif_no="E-2026-001", ana_teklif_no="T-2026-001")))
    assert "T-2026-001" in sart["Ana teklifle ilişki"] and "önceliklidir" in sart["Ana teklifle ilişki"]
    assert "Fikri haklar" not in sart     # ana teklifle çelişmesin diye yeniden basılmaz


def test_kvkk_maddesi_yalniz_kisisel_veride():
    assert "Kişisel veriler" not in [b for b, _ in bg.sartlar(t())]
    metin = dict(bg.sartlar(t(kisisel_veri=True)))["Kişisel veriler"]
    assert "aktarılmaz" in metin and "anonimleştirilmiş" in metin and "ihlal" in metin
    assert "yazılı onayıyla" not in metin       # müşteri onayı md. 9 dayanağı değildir


def test_fikri_hak_devri_haklari_sayar_ve_imzaya_baglar():
    metin = dict(bg.sartlar(t()))["Fikri haklar"]
    for parca in ("işleme", "çoğaltma", "yayma", "temsil", "umuma iletim", "güvenli elektronik imza", "48, 52",
                  "genel araç"):
        assert parca in metin
    tutanak = bg.fikri_hak_metni(t(), tutanakta=True)
    assert "devreder" in tutanak and "umuma iletim" in tutanak


def test_lisans_haklari_sayar():
    metin = dict(bg.sartlar(t(fikri_mulkiyet="lisans")))["Fikri haklar"]
    for parca in ("çoğaltma", "md. 22", "işleme", "md. 21", "münhasır olmayan", "sağlayıcıda kalır"):
        assert parca in metin


@pytest.mark.parametrize("bozuk", [
    {"kalemler": [{"miktar": 1, "birim_fiyat": 10}]},
    {"kalemler": [{"aciklama": "", "miktar": 1, "birim_fiyat": 10}]},
    {"kalemler": "on saat"},
    {"takvim": ["bir hafta"]},
    {"musteri": "Deneme Ltd"},
    {"ek_sartlar": [{"baslik": "X"}]},
    {"ek_sartlar": [{"baslik": "X", "metin": " "}]},
    {"kapsam": [3]},
    {"odeme_plani": [{"oran": 100}]},
])
def test_yapi_hatalari_hata_olarak_doner(bozuk):
    with pytest.raises(bg.Hata):
        bg.dogrula_teklif(t(**bozuk))


def test_yer_tutucu_yanlis_alarm_vermez():
    bg.dogrula_teklif(t(kapsam=["XXL beden tişört tasarımı"]))
    with pytest.raises(bg.Hata):
        bg.dogrula_teklif(t(kapsam=["<MUSTERI ADI> için panel"]))


# ------------------------------------------------------------------ numara

def test_sonraki_no_999_sonrasi(tmp_path):
    (tmp_path / bg.KAYIT).write_text("no,tarih\nT-2026-999,2026-01-01\nT-2026-1000,2026-01-02\n")
    assert bg.sonraki_no(tmp_path, 2026) == "T-2026-1001"


def test_sonraki_no(tmp_path):
    (tmp_path / "a" / "teklif").mkdir(parents=True)
    (tmp_path / "a" / "teklif" / "T-2026-004.json").write_text("{}")
    (tmp_path / bg.KAYIT).write_text("no,tarih\nT-2026-007,2026-01-01\nT-2025-099,2025-01-01\n")
    assert bg.sonraki_no(tmp_path, 2026) == "T-2026-008"
    assert bg.sonraki_no(tmp_path, 2027) == "T-2027-001"


def test_ornek_yazar_ve_numara_kaydeder(tmp_path):
    is_k = tmp_path / "2026-12-18-x"
    is_k.mkdir()
    yol = bg.ornek(is_k)
    veri = json.loads(yol.read_text(encoding="utf-8"))
    assert veri["teklif_no"] == yol.stem
    assert yol.stem in (tmp_path / bg.KAYIT).read_text()
    with pytest.raises(bg.Hata, match="doldurulmamış") as e:
        bg.dogrula_teklif(veri)
    for alan in ("musteri.tur", "fikri_mulkiyet", "kisisel_veri"):   # açıkça seçilmeli, varsayılan yok
        assert alan in str(e.value) or alan in bg.yer_tutucular(veri)
    assert bg.ornek(is_k).stem != yol.stem   # ikinci taslak yeni numara alır


def test_ornek_is_klasorunu_gizler(tmp_path):
    is_k = tmp_path / "is"
    is_k.mkdir()
    (is_k / ".gitignore").write_text("ciktilar/\n*.log\n", encoding="utf-8")
    bg.ornek(is_k)
    satirlar = (is_k / ".gitignore").read_text(encoding="utf-8").splitlines()
    assert "*.log" in satirlar and satirlar.count("ciktilar/") == 1
    for y in bg.GIZLI_YOLLAR:
        assert y in satirlar


@pytest.mark.skipif(not shutil.which("git"), reason="git yok")
def test_gizleme_git_ile_gercekten_calisir(tmp_path):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    is_k = tmp_path / "isler" / "is"
    (is_k / "ciktilar").mkdir(parents=True)
    (is_k / "ciktilar" / "musteri.pdf").write_text("x")
    (is_k / "IS.md").write_text("x")
    bg.is_klasorunu_gizle(is_k)
    durum = subprocess.run(["git", "-C", str(tmp_path), "status", "--porcelain", "-uall"], capture_output=True,
                           text=True).stdout
    assert "IS.md" in durum and "musteri.pdf" not in durum


def test_ornek_saglayici_dosyasini_kullanir(tmp_path):
    (tmp_path / bg.SAGLAYICI).write_text(json.dumps({"ad": "Benim Firma", "adres": "X"}), encoding="utf-8")
    is_k = tmp_path / "is"
    is_k.mkdir()
    assert json.loads(bg.ornek(is_k).read_text(encoding="utf-8"))["saglayici"]["ad"] == "Benim Firma"


def test_bolum_maddeleri():
    md = "## Kabul kriterleri\n<!-- not -->\n- [x] Giriş çalışır\n1. Rapor iner\n\n## Kararlar\n- başka\n"
    assert bg.bolum_maddeleri(md, "Kabul kriterleri") == ["Giriş çalışır", "Rapor iner"]


# ------------------------------------------------------------------ uçtan uca (LibreOffice gerekir)

soffice = pytest.mark.skipif(not (shutil.which("soffice") and shutil.which("pdftotext")), reason="soffice yok")


@soffice
def test_teklif_pdf_uretir(tmp_path):
    d, p = bg.teklif_belgesi(t(kisisel_veri=True, stopaj_orani=20), tmp_path)
    metin = subprocess.run(["pdftotext", str(p), "-"], capture_output=True, text=True).stdout
    for parca in ("FİYAT TEKLİFİ", "T-2026-001", "12.000,00 TL", "10.000,00 TL", "Kişisel veriler", "Sayfa"):
        assert parca in metin
    fontlar = subprocess.run(["pdffonts", str(p)], capture_output=True, text=True).stdout.splitlines()[2:]
    assert fontlar and all(" yes " in f for f in fontlar)


@soffice
def test_ek_is_teklifi_basligi(tmp_path):
    _, p = bg.teklif_belgesi(t(teklif_no="E-2026-001", ana_teklif_no="T-2026-001"), tmp_path)
    metin = subprocess.run(["pdftotext", str(p), "-"], capture_output=True, text=True).stdout
    assert "EK İŞ / DEĞİŞİKLİK TEKLİFİ" in metin and "ana teklif: T-2026-001" in metin


def _is_klasoru(tmp_path, kod):
    is_k = tmp_path / "is"
    (is_k / "ciktilar").mkdir(parents=True)
    (is_k / "ciktilar" / "rapor.txt").write_text("merhaba", encoding="utf-8")
    (is_k / "IS.md").write_text("# İş\n\n## Kabul kriterleri\n- Rapor açılır\n", encoding="utf-8")
    ozet = f"✅ 9 geçti · ❌ {1 if kod == 2 else 0} kaldı · ⚠️ 0 uyarı · 👁️ {1 if kod == 3 else 0} elle onay bekliyor"

    def sahte_kapi(k):
        (k / "TESLIM_KONTROL.md").write_text(ozet, encoding="utf-8")
        return kod, ozet
    return is_k, sahte_kapi


@pytest.mark.parametrize("kod", [2, 3, 1])
def test_tutanak_kapi_gecmeden_uretilmez(tmp_path, monkeypatch, kod):
    is_k, sahte = _is_klasoru(tmp_path, kod)
    monkeypatch.setattr(bg, "kapi_calistir", sahte)
    with pytest.raises(bg.Hata, match="teslim kapısı geçmedi"):
        bg.teslim_belgesi(is_k, t(), "T-2026-001-TT", dt.date(2026, 12, 18), [])
    assert not (is_k / "teslim").exists()


@soffice
def test_tutanak_sha256_ve_kabul(tmp_path, monkeypatch):
    is_k, sahte = _is_klasoru(tmp_path, 0)
    monkeypatch.setattr(bg, "kapi_calistir", sahte)
    (is_k / "ciktilar" / ".DS_Store").write_bytes(b"x")
    _, p = bg.teslim_belgesi(is_k, t(), "T-2026-001-TT", dt.date(2026, 12, 18), ["Mobil sürüm yok"])
    metin = subprocess.run(["pdftotext", "-raw", str(p), "-"], capture_output=True, text=True).stdout
    import hashlib
    ozet = hashlib.sha256(b"merhaba").hexdigest()
    assert ozet in metin.replace("\n", "").replace(" ", "")
    for parca in ("TESLİM TUTANAĞI", "rapor.txt", "25.12.2026", "Rapor açılır", "Mobil sürüm yok", "6.000,00 TL",
                  "devreder", "certutil"):
        assert parca in metin
    assert "TASLAK" not in metin and ".DS_Store" not in metin


@soffice
def test_tutanak_taslak_her_sayfada(tmp_path, monkeypatch):
    is_k, sahte = _is_klasoru(tmp_path, 3)
    monkeypatch.setattr(bg, "kapi_calistir", sahte)
    for i in range(60):
        (is_k / "ciktilar" / f"dosya{i:02d}.txt").write_text(str(i))
    _, p = bg.teslim_belgesi(is_k, t(), "T-2026-001-TT", dt.date(2026, 12, 18), [], taslak=True)
    sayfalar = subprocess.run(["pdftotext", str(p), "-"], capture_output=True, text=True).stdout.split("\f")
    sayfalar = [x for x in sayfalar if x.strip()]
    assert len(sayfalar) > 1 and all("TASLAK" in x for x in sayfalar)


@pytest.mark.parametrize("no", ["../x", "a/b", ""])
def test_tutanak_no_guvenli(tmp_path, no):
    with pytest.raises(bg.Hata):
        bg.teslim_belgesi(tmp_path, t(), no, dt.date(2026, 12, 18), [])


@soffice
def test_teklif_stopajda_net_taksit_sutunu(tmp_path):
    _, p = bg.teklif_belgesi(t(stopaj_orani=20, kdv_tevkifati="5/10"), tmp_path)
    metin = subprocess.run(["pdftotext", "-raw", str(p), "-"], capture_output=True, text=True).stdout
    # brüt 12.000; stopaj 2.000, tevkifat 1.000 → hesaba 9.000; taksit 6.000 brüt / 4.500 net
    assert "Hesaba ödenecek" in metin and "4.500,00 TL" in metin and "9.000,00 TL" in metin


def test_cli_teklif_no_dosya_adi_uyusmali(tmp_path, capsys):
    j = tmp_path / "E-2026-001.json"
    j.write_text(json.dumps(t()), encoding="utf-8")       # içinde T-2026-001
    assert bg.main(["teklif", str(j)]) == 2
    assert "dosya adıyla" in capsys.readouterr().err


def test_cli_hesap_bozuk_yapida_cokmez(tmp_path, capsys):
    j = tmp_path / "x.json"
    j.write_text(json.dumps({"kalemler": [{"miktar": 1, "birim_fiyat": 5}]}), encoding="utf-8")
    assert bg.main(["hesap", str(j)]) == 2
    assert "HATA" in capsys.readouterr().err


def test_tutanak_bos_ciktilar(tmp_path):
    (tmp_path / "is" / "ciktilar").mkdir(parents=True)
    with pytest.raises(bg.Hata, match="boş"):
        bg.teslim_belgesi(tmp_path / "is", t(), "X-TT", dt.date(2026, 12, 18), [])


def test_cli_hata_cikis_2(tmp_path, capsys):
    j = tmp_path / "t.json"
    j.write_text(json.dumps(t(odeme_plani=[{"oran": 10, "kosul": "a"}])), encoding="utf-8")
    assert bg.main(["teklif", str(j)]) == 2
    assert "100" in capsys.readouterr().err
    assert not list(tmp_path.glob("*.pdf"))
