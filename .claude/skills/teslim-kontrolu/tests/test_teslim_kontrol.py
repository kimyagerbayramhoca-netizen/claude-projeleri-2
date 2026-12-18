"""teslim_kontrol.py testleri: python3 -m pytest -q .claude/skills/teslim-kontrolu/tests"""
import importlib.util
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

BETIK = Path(__file__).resolve().parents[1] / "scripts" / "teslim_kontrol.py"
spec = importlib.util.spec_from_file_location("teslim_kontrol", BETIK)
tk = importlib.util.module_from_spec(spec)
sys.modules["teslim_kontrol"] = tk
spec.loader.exec_module(tk)

IS_MD = """---
baslik: Deneme işi
durum: aktif
etiketler: {etiket}
---

# Deneme işi

## Teslim edilecekler
{teslim}

## Kabul kriterleri
1. toplama doğru çalışır

## Açık sorular
-
"""


def is_klasoru(tmp_path, teslim="- [x] rapor.md", etiket="belge"):
    k = tmp_path / "isler" / "2026-01-01-deneme"
    (k / "ciktilar").mkdir(parents=True)
    (k / "IS.md").write_text(IS_MD.format(teslim=teslim, etiket=etiket), encoding="utf-8")
    return k


def sonuc(r, kontrol_basi):
    return [s.sonuc for s in r.satirlar if s.kontrol.startswith(kontrol_basi)]


# ---------------------------------------------------------------- saf işlevler

def test_teslim_listesi_ayrimi():
    md = IS_MD.format(teslim="- [x] bir\n- [ ] iki\n- [ ] \n- [X] üç", etiket="")
    isaretli, isaretsiz, bos = tk.teslim_listesi(md)
    assert isaretli == ["bir", "üç"]
    assert isaretsiz == ["iki"]
    assert len(bos) == 1


def test_yer_tutucu_ve_yoksay():
    metin = "iyi satır\nburada TODO var\n{{BASLIK}}\nTODO ama  # teslim-kontrol: yoksay\nmetodolojik"
    bulunan = [s for s, _ in tk.yer_tutucu_bul(metin)]
    assert bulunan == [2, 3]


def test_sir_kesin_ve_supheli():
    sahte_gh = "ghp_" + "a" * 36
    metin = f'token = "{sahte_gh}"\npassword = "cokgizliparola"\nnormal = 1'
    kesin, supheli = tk.sir_bul(metin)
    assert kesin == [(1, "GitHub token")]
    assert supheli == [2]


def test_sir_yanlis_alarm_yok():
    metin = "def sk_hesapla():\n    risk_level = 'high'\npassword_field = input()\n"
    kesin, supheli = tk.sir_bul(metin)
    assert kesin == [] and supheli == []


def test_pdffonts_ayristirma():
    cikti = (
        "name                                 type              encoding         emb sub uni object ID\n"
        "------------------------------------ ----------------- ---------------- --- --- --- ---------\n"
        "AAAAAA+Calibri                       CID TrueType      Identity-H       yes yes yes     12  0\n"
        "Helvetica                            Type 1            Standard         no  no  no      15  0\n"
    )
    assert tk.pdffonts_gomulu_degil(cikti) == ["Helvetica"]


def test_bom_cpl(tmp_path):
    bom = tmp_path / "BOM.csv"
    bom.write_text("Designator,Value,LCSC\n\"R1,R2\",10k,C25804\nC1,100n,?\nU1,MCU,\n", encoding="utf-8")
    cpl = tmp_path / "CPL.csv"
    cpl.write_text("Designator,Mid X,Mid Y,Layer,Rotation\nR1,1,1,top,0\nC1,2,2,top,0\nQ9,3,3,top,0\n", encoding="utf-8")
    kume, eksik = tk.bom_tasarimcilari(bom)
    assert kume == {"R1", "R2", "C1", "U1"}
    assert eksik == ["C1 (boş)", "U1 (boş)"]
    assert tk.cpl_tasarimcilari(cpl) - kume == {"Q9"}


# ---------------------------------------------------------------- genel kapı

def test_genel_temiz_is_gecer(tmp_path):
    k = is_klasoru(tmp_path)
    (k / "ciktilar" / "rapor.md").write_text("# Rapor\nHer şey hazır.\n", encoding="utf-8")
    r = tk.Rapor()
    tk.kontrol_genel(r, k)
    assert r.teslim_edilebilir, [vars(s) for s in r.satirlar]


def test_genel_isaretsiz_madde_kaldirir(tmp_path):
    k = is_klasoru(tmp_path, teslim="- [x] rapor.md\n- [ ] sunum")
    (k / "ciktilar" / "rapor.md").write_text("tamam", encoding="utf-8")
    r = tk.Rapor()
    tk.kontrol_genel(r, k)
    assert sonuc(r, "Teslim listesi") == [tk.KALDI]


def test_genel_bos_ciktilar_ve_404(tmp_path):
    k = is_klasoru(tmp_path)
    r = tk.Rapor()
    tk.kontrol_genel(r, k)
    assert sonuc(r, "ciktilar/") == [tk.KALDI]

    (k / "ciktilar" / "model.step").write_text("404: Not Found", encoding="utf-8")
    (k / "ciktilar" / ".env").write_text("A=1", encoding="utf-8")
    r = tk.Rapor()
    tk.kontrol_genel(r, k)
    assert sonuc(r, "Boş/bozuk dosya") == [tk.KALDI]
    assert sonuc(r, ".env dosyası") == [tk.KALDI]


# ---------------------------------------------------------------- yazılım

def py_proje(kok: Path, test_govdesi: str) -> Path:
    p = kok / "kod"
    (p / "tests").mkdir(parents=True)
    (p / "README.md").write_text("# Hesap\n## Kurulum\npip\n## Kullanım\npython hesap.py\n", encoding="utf-8")
    (p / "LICENSE").write_text("MIT", encoding="utf-8")
    (p / "requirements.txt").write_text("pytest==8.3.3\n", encoding="utf-8")
    (p / "hesap.py").write_text("def topla(a, b):\n    return a + b\n", encoding="utf-8")
    (p / "tests" / "test_hesap.py").write_text(
        "import sys, pathlib\nsys.path.insert(0, str(pathlib.Path(__file__).parents[1]))\n"
        "from hesap import topla\n\n" + test_govdesi, encoding="utf-8")
    return p


def test_yazilim_gecen_testler(tmp_path):
    k = is_klasoru(tmp_path, etiket="yazilim")
    p = py_proje(k, "def test_topla():\n    assert topla(2, 3) == 5\n")
    r = tk.Rapor()
    tk.kontrol_yazilim(r, p, (k / "IS.md").read_text(encoding="utf-8"), 120)
    assert sonuc(r, "Otomatik testler") == [tk.GECTI], [vars(s) for s in r.satirlar]
    assert sonuc(r, "Kabul kriterleri yazılı") == [tk.GECTI]
    assert r.teslim_edilebilir, [vars(s) for s in r.satirlar if s.sonuc == tk.KALDI]


def test_yazilim_kirmizi_test_kaldirir(tmp_path):
    k = is_klasoru(tmp_path, etiket="yazilim")
    p = py_proje(k, "def test_topla():\n    assert topla(2, 3) == 6\n")
    r = tk.Rapor()
    tk.kontrol_yazilim(r, p, None, 120)
    assert sonuc(r, "Otomatik testler") == [tk.KALDI]


def test_yazilim_testsiz_ve_readmesiz_kaldirir(tmp_path):
    p = tmp_path / "kod"
    p.mkdir()
    (p / "main.go").write_text("package main\n", encoding="utf-8")
    r = tk.Rapor()
    tk.kontrol_yazilim(r, p, IS_MD.format(teslim="", etiket="yazilim").replace("1. toplama doğru çalışır", ""), 60)
    assert sonuc(r, "README") == [tk.KALDI]
    assert sonuc(r, "Otomatik testler") == [tk.KALDI]
    assert sonuc(r, "Kabul kriterleri yazılı") == [tk.KALDI]


def test_yazilim_sabitlenmemis_bagimlilik_uyarir(tmp_path):
    k = is_klasoru(tmp_path, etiket="yazilim")
    p = py_proje(k, "def test_topla():\n    assert topla(1, 1) == 2\n")
    (p / "requirements.txt").write_text("requests\n", encoding="utf-8")
    r = tk.Rapor()
    tk.kontrol_yazilim(r, p, None, 120)
    assert tk.UYARI in sonuc(r, "Bağımlılık sürümleri sabit")


# ---------------------------------------------------------------- PCB

def pcb_paketi(kok: Path, cpl_ekstra="", step_icerik=b"ISO-10303-21;" + b"x" * 2000) -> Path:
    p = kok / "uretim_paketi"
    (p / "gerber").mkdir(parents=True)
    for katman in ("F_Cu", "B_Cu", "F_Mask", "B_Mask", "F_SilkS", "F_Paste", "Edge_Cuts"):
        (p / "gerber" / f"{katman}.gbr").write_text("G04 deneme*\nM02*\n" + "x" * 200, encoding="utf-8")
    (p / "gerber" / "proje.drl").write_text("M48\n" + "x" * 200, encoding="utf-8")
    (p / "BOM.csv").write_text("Designator,Value,LCSC\n\"R1,R2\",10k,C25804\n", encoding="utf-8")
    (p / "CPL.csv").write_text("Designator,Mid X\nR1,1\nR2,2\n" + cpl_ekstra, encoding="utf-8")
    (p / "model.step").write_bytes(step_icerik)
    return p


def test_pcb_temiz_paket_gecer(tmp_path):
    r = tk.Rapor()
    tk.kontrol_pcb(r, pcb_paketi(tmp_path))
    assert r.teslim_edilebilir, [vars(s) for s in r.satirlar if s.sonuc == tk.KALDI]


def test_pcb_hatalari_yakalar_ve_zip_acar(tmp_path):
    p = pcb_paketi(tmp_path, cpl_ekstra="U7,3\n", step_icerik=b"404: Not Found")
    (p / "gerber" / "F_Paste.gbr").unlink()
    z = tmp_path / "paket.zip"
    with zipfile.ZipFile(z, "w") as zf:
        for f in p.rglob("*"):
            zf.write(f, f.relative_to(tmp_path))
    r = tk.Rapor()
    tk.kontrol_pcb(r, z)
    assert sonuc(r, "CPL ⊂ BOM") == [tk.KALDI]
    assert sonuc(r, "3D model") == [tk.KALDI]
    assert sonuc(r, "Pasta katmanı") == [tk.KALDI]


# ---------------------------------------------------------------- uçtan uca

def test_komut_satiri_cikis_kodu_ve_rapor(tmp_path):
    k = is_klasoru(tmp_path, teslim="- [ ] eksik iş")
    (k / "ciktilar" / "a.md").write_text("tamam", encoding="utf-8")
    p = subprocess.run([sys.executable, "-I", str(BETIK), "--is", str(k)], capture_output=True, text=True)
    assert p.returncode == 2
    rapor = (k / "TESLIM_KONTROL.md").read_text(encoding="utf-8")
    assert "TESLİM EDİLEMEZ" in rapor and "eksik iş" in rapor


def test_betik_kendi_kaynaginda_yanlis_alarm_vermez():
    metin = BETIK.read_text(encoding="utf-8")
    assert tk.yer_tutucu_bul(metin) == []
    assert tk.sir_bul(metin) == ([], [])


def test_lcsc_dogrulanmamis_ve_bicim():
    assert tk.lcsc_sorunu("C25804") is None
    assert tk.lcsc_sorunu("C902384?") == "doğrulanmamış"
    assert tk.lcsc_sorunu("") == "boş"
    assert tk.lcsc_sorunu("25804") == "biçim dışı"


def test_pcb_ic_katman_eksigi(tmp_path):
    p = pcb_paketi(tmp_path)
    (p / "proje.kicad_pcb").write_text(
        '(kicad_pcb\n  (layers\n    (0 "F.Cu" signal)\n    (1 "In1.Cu" power)\n    (2 "In2.Cu" signal)\n'
        '    (31 "B.Cu" signal)\n  )\n)\n', encoding="utf-8")
    (p / "gerber" / "In1_Cu.gbr").write_text("x" * 200, encoding="utf-8")
    r = tk.Rapor()
    tk.kontrol_pcb(r, p)
    satir = [x for x in r.satirlar if x.kontrol.startswith("İç katmanlar")]
    assert satir and satir[0].sonuc == tk.KALDI and "In2" in satir[0].ayrinti
