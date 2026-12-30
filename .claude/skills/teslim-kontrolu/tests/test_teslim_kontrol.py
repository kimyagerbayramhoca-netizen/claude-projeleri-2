"""teslim_kontrol.py testleri: python3 -m pytest -q .claude/skills/teslim-kontrolu/tests

Her test bir bulguyu sabitler: "tanıyamadığım ya da sayamadığım şeyi geçirmem".
"""
import hashlib
import importlib.util
import json
import os
import shutil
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

## Kriter → test
| Kriter | Test |
|---|---|
| 1 | test_topla |

## Açık sorular
-
{elle}
"""


def is_md(teslim="- [x] rapor.md", etiket="belge", elle=""):
    return IS_MD.format(teslim=teslim, etiket=etiket, elle=elle)


def is_klasoru(tmp_path, teslim="- [x] rapor.md", etiket="belge", elle=""):
    k = tmp_path / "isler" / "2026-01-01-deneme"
    (k / "ciktilar").mkdir(parents=True)
    (k / "IS.md").write_text(is_md(teslim, etiket, elle), encoding="utf-8")
    return k


def sonuc(r, kontrol_basi):
    return [s.sonuc for s in r.satirlar if s.kontrol.startswith(kontrol_basi)]


def kaldilar(r):
    return [(s.kontrol, s.ayrinti[:90]) for s in r.satirlar if s.sonuc == tk.KALDI]


def genel(k):
    r = tk.Rapor()
    cal = tk.Calisma(r)
    kokler = tk.kontrol_genel(r, cal, k, (k / "IS.md").read_text(encoding="utf-8"))
    return r, cal, kokler


def calistir(*arg):
    return subprocess.run([sys.executable, "-I", str(BETIK), *map(str, arg)], capture_output=True, text=True)


def zip_yap(kaynak: Path, hedef: Path) -> Path:
    with zipfile.ZipFile(hedef, "w") as zf:
        for f in sorted(kaynak.rglob("*")):
            zf.write(f, f.relative_to(kaynak.parent))
    return hedef


# =========================================================================== saf işlevler

def test_teslim_listesi_ayrimi():
    isaretli, isaretsiz, bos = tk.teslim_listesi(is_md(teslim="- [x] bir\n- [ ] iki\n- [ ] \n- [X] üç"))
    assert isaretli == ["bir", "üç"]
    assert isaretsiz == ["iki"]
    assert len(bos) == 1


def test_yer_tutucu_ve_yoksay():
    metin = "iyi satır\nburada TODO var\n{{BASLIK}}\nTODO ama  # teslim-kontrol: yoksay\nmetodolojik"
    assert [s for s, _ in tk.yer_tutucu_bul(metin)] == [2, 3]


def test_yer_tutucu_kodda_yalniz_yorum_ve_yanlis_alarm_yok():
    kod = ('<p>{{ message }}</p>\n<input placeholder="0 (5XX) XXX XX XX">\n{{ user.name }}\n'
           "x = TODO_LIST\n# TODO bitir\n// FIXME sonra\n")
    assert [s for s, _ in tk.yer_tutucu_bul(kod, "kod")] == [5, 6]


def test_word_alan_hatasi_yer_tutucu_sayilir():
    assert tk.yer_tutucu_bul("Bkz. Error! Reference source not found. sayfa 3")


def test_sir_kesin_ve_supheli():
    sahte_gh = "ghp_" + "a" * 36
    kesin, supheli = tk.sir_bul(f'token = "{sahte_gh}"\npassword = "cokgizliparola"\nnormal = 1')
    assert kesin == [(1, "GitHub token")]
    assert supheli == [2]


def test_sir_genis_desenler():
    metin = ('DB_PASSWORD = "supersecret123"\n{"password": "abc12345678"}\n'
             "DATABASE_URL=postgres://admin:Gizli1234@db.example.com/prod\n"
             "PASSWORD=duzmetinparola\n"
             "TELEGRAM=123456789:AAH" + "a" * 32 + "\n")
    kesin, supheli = tk.sir_bul(metin)
    assert supheli == [1, 2, 3, 4]
    assert kesin == [(5, "Telegram bot token")]


def test_sir_yanlis_alarm_yok():
    metin = ("def sk_hesapla():\n    risk_level = 'high'\npassword_field = input()\n"
             'password = "${DB_PASS}"\nAPI_KEY=your-api-key-here\n')
    assert tk.sir_bul(metin) == ([], [])


def test_pdffonts_ayristirma():
    cikti = (
        "name                                 type              encoding         emb sub uni object ID\n"
        "------------------------------------ ----------------- ---------------- --- --- --- ---------\n"
        "AAAAAA+Calibri                       CID TrueType      Identity-H       yes yes yes     12  0\n"
        "Helvetica                            Type 1            Standard         no  no  no      15  0\n"
    )
    assert tk.pdffonts_gomulu_degil(cikti) == ["Helvetica"]


def test_lcsc_dogrulanmamis_ve_bicim():
    assert tk.lcsc_sorunu("C25804") is None
    assert tk.lcsc_sorunu("C902384?") == "doğrulanmamış"
    assert tk.lcsc_sorunu("") == "boş"
    assert tk.lcsc_sorunu("25804") == "biçim dışı"


def test_bom_cpl_ayristirma(tmp_path):
    bom = tmp_path / "BOM.csv"
    bom.write_text("Designator,Value,LCSC\n\"R1,R2\",10k,C25804\nC1,100n,?\nU1,MCU,\n", encoding="utf-8")
    cpl = tmp_path / "CPL.csv"
    cpl.write_text("Designator,Mid X,Mid Y,Layer,Rotation\nR1,1.5mm,1,Top,0\nC1,2,2,top,90\nQ9,3,3,top,0\n"
                   "Q9,3,3,abc,yok\n", encoding="utf-8")
    kume, eksik = tk.bom_tasarimcilari(bom)
    assert kume == {"R1", "R2", "C1", "U1"}
    assert eksik == ["C1 (boş)", "U1 (boş)"]
    cpl_kume, sorun = tk.cpl_denetle(cpl)
    assert cpl_kume - kume == {"Q9"}
    assert sorun == ["Q9: yinelenen satır", "Q9: katman 'abc'", "Q9: dönüş 'yok'"]


def test_kart_parcalari():
    kart = ('(kicad_pcb\n  (footprint "R_0603" (layer "F.Cu")\n    (attr smd)\n    (fp_text reference "R1" (at 0 0))\n  )\n'
            '  (footprint "Conn" (layer "F.Cu")\n    (attr through_hole)\n    (fp_text reference "J1" (at 0 0))\n  )\n'
            '  (footprint "Logo" (layer "F.Cu")\n    (attr smd exclude_from_pos_files exclude_from_bom)\n'
            '    (property "Reference" "G1")\n  )\n)\n')
    assert tk.kart_parcalari(kart) == ({"R1"}, {"J1"})


def test_tur_etiketten():
    assert tk.turleri_belirle(is_md(etiket="yazılım, müşteri"), [], None) == ["yazilim"]
    assert tk.turleri_belirle(is_md(etiket="Kitap Özeti, ozet"), [], None) == ["belge"]
    assert tk.turleri_belirle(is_md(etiket="skill, test"), [], None) == []


def test_sayilari_oku():
    assert tk.sayilari_oku("pytest", "3 passed, 1 skipped in 0.1s") == (3, 1)
    assert tk.sayilari_oku("pytest", "1 skipped in 0.01s") == (0, 1)
    assert tk.sayilari_oku("pytest", "her şey yolunda") == (None, 0)
    assert tk.sayilari_oku("go", "=== RUN   TestA\n--- PASS: TestA (0.00s)\n--- SKIP: TestB\nok x") == (1, 1)
    assert tk.sayilari_oku("cargo", "test result: ok. 4 passed; 0 failed; 1 ignored;") == (4, 1)
    assert tk.sayilari_oku("npm", "Tests:       1 skipped, 7 passed, 8 total") == (7, 1)
    assert tk.sayilari_oku("npm", "ℹ tests 2\nℹ pass 2\nℹ fail 0") == (2, 0)
    assert tk.sayilari_oku("npm", "  5 passing (20ms)") == (5, 0)
    assert tk.sayilari_oku("npm", "ok") == (None, 0)


def test_elle_onay_satiri_gecti_sayilir():
    r = tk.Rapor(elle_onayli=tk.elle_onaylilar("## Elle kontroller\n- [x] Sayfa görüntüleri kontrol edildi\n"
                                                "- [ ] Kaynakla karşılaştırıldı\n"))
    r.ekle("Belge", "Sayfa görüntüleri kontrol edildi", tk.ELLE)
    r.ekle("Belge", "Kaynakla karşılaştırıldı", tk.ELLE)
    assert [s.sonuc for s in r.satirlar] == [tk.GECTI, tk.ELLE]
    assert r.cikis_kodu() == 3


# =========================================================================== genel kapı

def test_genel_temiz_is_gecer(tmp_path):
    k = is_klasoru(tmp_path)
    (k / "ciktilar" / "rapor.md").write_text("# Rapor\nHer şey hazır.\n", encoding="utf-8")
    r, _, _ = genel(k)
    assert not kaldilar(r), kaldilar(r)


def test_genel_dogrulanmamis_bilgi_uyarir(tmp_path):
    k = is_klasoru(tmp_path, elle="\n## Doğrulanacaklar\nKapanan satıra nasıl doğrulandığı yazılır.\n"
                                   "- [ ] s. 12'deki tarih, basılıdan\n- [x] s. 3'teki ad: taramadan bakıldı\n- [ ]\n- açıklama satırı")
    (k / "ciktilar" / "rapor.md").write_text("tamam", encoding="utf-8")
    r, _, _ = genel(k)
    satir = [s for s in r.satirlar if s.kontrol == "Doğrulanacaklar"]
    assert [s.sonuc for s in satir] == [tk.UYARI]
    assert satir[0].ayrinti.startswith("1 bilgi") and "s. 12" in satir[0].ayrinti
    assert not kaldilar(r), kaldilar(r)


def test_genel_dogrulanacak_kalmadiysa_uyarmaz(tmp_path):
    k = is_klasoru(tmp_path, elle="\n## Doğrulanacaklar\n- [x] s. 12'deki tarih: basılıdan bakıldı")
    (k / "ciktilar" / "rapor.md").write_text("tamam", encoding="utf-8")
    r, _, _ = genel(k)
    assert sonuc(r, "Doğrulanacaklar") == []


def test_genel_isaretsiz_madde_kaldirir(tmp_path):
    k = is_klasoru(tmp_path, teslim="- [x] rapor.md\n- [ ] sunum")
    (k / "ciktilar" / "rapor.md").write_text("tamam", encoding="utf-8")
    r, _, _ = genel(k)
    assert sonuc(r, "Teslim listesi") == [tk.KALDI]


def test_genel_isaretli_dosya_ciktilarda_yoksa_kaldirir(tmp_path):
    k = is_klasoru(tmp_path, teslim="- [x] kitap_ozeti.pdf\n- [x] `notlar.md`")
    (k / "ciktilar" / "notlar.md").write_text("taslak notlar burada", encoding="utf-8")
    r, _, _ = genel(k)
    satir = [s for s in r.satirlar if s.kontrol.startswith("Listelenen dosyalar")]
    assert satir[0].sonuc == tk.KALDI and "kitap_ozeti.pdf" in satir[0].ayrinti and "notlar" not in satir[0].ayrinti


def test_genel_bos_ciktilar_404_env_anahtar(tmp_path):
    k = is_klasoru(tmp_path)
    r, _, _ = genel(k)
    assert sonuc(r, "ciktilar/") == [tk.KALDI]

    (k / "ciktilar" / "model.step").write_text("404: Not Found", encoding="utf-8")
    (k / "ciktilar" / ".env").write_text("A=1", encoding="utf-8")
    (k / "ciktilar" / "server.pem").write_text("-----BEGIN RSA PRIVATE KEY-----\nMIIabc\n", encoding="utf-8")
    (k / "ciktilar" / "imza.p12").write_bytes(b"\x30\x82" * 80)
    (k / "ciktilar" / "not.ipynb").write_text('{"cells":[{"source":["key=\\"AKIA' + "A" * 16 + '\\""]}]}')
    (k / "ciktilar" / "__init__.py").write_text("")
    r, _, _ = genel(k)
    assert sonuc(r, "Boş/bozuk dosya") == [tk.KALDI]
    assert "__init__" not in [s for s in r.satirlar if s.kontrol == "Boş/bozuk dosya"][0].ayrinti
    assert sonuc(r, ".env dosyası") == [tk.KALDI]
    assert sonuc(r, "Sızan gizli anahtar") == [tk.KALDI]
    assert sonuc(r, "Anahtar/sertifika dosyası") == [tk.KALDI]


def test_genel_zip_ici_taranir(tmp_path):
    k = is_klasoru(tmp_path, teslim="- [x] urun-v1.0.0.zip")
    with zipfile.ZipFile(k / "ciktilar" / "urun-v1.0.0.zip", "w") as z:
        z.writestr("urun/.env", "STRIPE=sk_live_" + "a" * 24 + "\n")
        z.writestr("urun/app.py", "# TODO bitir\n")
        z.writestr("urun/node_modules/x/index.js", "module.exports = 1\n")
    r, cal, _ = genel(k)
    try:
        assert sonuc(r, ".env dosyası") == [tk.KALDI]
        assert sonuc(r, "Sızan gizli anahtar") == [tk.KALDI]
        assert sonuc(r, "Yer tutucu metin") == [tk.KALDI]
        assert sonuc(r, "Pakette olmaması gereken klasör") == [tk.KALDI]
    finally:
        cal.temizle()


def test_genel_bozuk_zip_cokmez_kaldirir(tmp_path):
    k = is_klasoru(tmp_path, teslim="- [x] paket.zip")
    (k / "ciktilar" / "paket.zip").write_bytes(b"PK\x03\x04bozuk")
    r, cal, _ = genel(k)
    cal.temizle()
    assert sonuc(r, "paket.zip: açılıyor") == [tk.KALDI]


def test_genel_sembolik_bag_kaldirir(tmp_path):
    k = is_klasoru(tmp_path)
    (k / "ciktilar" / "rapor.md").write_text("tamam", encoding="utf-8")
    os.symlink("/etc/hostname", k / "ciktilar" / "dis.txt")
    r, _, _ = genel(k)
    satir = [s for s in r.satirlar if s.kontrol == "Sembolik bağ"]
    assert satir and satir[0].sonuc == tk.KALDI and "dışarı" in satir[0].ayrinti


def test_genel_yoksay_sayilir(tmp_path):
    k = is_klasoru(tmp_path)
    (k / "ciktilar" / "rapor.md").write_text("TODO özel  <!-- teslim-kontrol: yoksay -->\n", encoding="utf-8")
    r, _, _ = genel(k)
    assert sonuc(r, "Yoksay işaretli satırlar") == [tk.UYARI]


# =========================================================================== yazılım

def py_proje(kok: Path, test_govdesi: str, ad="kod") -> Path:
    p = kok / ad
    (p / "tests").mkdir(parents=True)
    (p / "README.md").write_text("# Hesap\n## Kurulum\npip\n## Kullanım\npython hesap.py\n", encoding="utf-8")
    (p / "LICENSE").write_text("MIT", encoding="utf-8")
    (p / "hesap.py").write_text("def topla(a, b):\n    return a + b\n", encoding="utf-8")
    (p / "tests" / "test_hesap.py").write_text(
        "import sys, pathlib\nsys.path.insert(0, str(pathlib.Path(__file__).parents[1]))\n"
        "from hesap import topla\n\n" + test_govdesi, encoding="utf-8")
    return p


def yazilim(p, md=None, paket=None, temiz=False, zaman=120):
    r = tk.Rapor()
    cal = tk.Calisma(r)
    try:
        tk.kontrol_yazilim(r, cal, p, md, zaman, paket or [], temiz=temiz)
    finally:
        cal.temizle()
    return r


def test_yazilim_gecen_testler(tmp_path):
    p = py_proje(tmp_path, "def test_topla():\n    assert topla(2, 3) == 5\n")
    r = yazilim(p, is_md(etiket="yazilim"))
    assert sonuc(r, "Otomatik testler") == [tk.GECTI], [vars(s) for s in r.satirlar]
    assert sonuc(r, "Kabul kriterleri yazılı") == [tk.GECTI]
    assert sonuc(r, "Kriter → test tablosu") == [tk.GECTI]
    assert not kaldilar(r), kaldilar(r)


def test_yazilim_kirmizi_test_kaldirir(tmp_path):
    p = py_proje(tmp_path, "def test_topla():\n    assert topla(2, 3) == 6\n")
    assert sonuc(yazilim(p), "Otomatik testler") == [tk.KALDI]


def test_yazilim_hepsi_atlanmis_testler_kaldirir(tmp_path):
    p = py_proje(tmp_path, "import pytest\n@pytest.mark.skip\ndef test_topla():\n    assert 0\n")
    assert sonuc(yazilim(p), "Otomatik testler") == [tk.KALDI]


def test_yazilim_atlanan_test_uyarir(tmp_path):
    p = py_proje(tmp_path, "import pytest\ndef test_a():\n    assert topla(1, 1) == 2\n"
                           "@pytest.mark.skip\ndef test_b():\n    assert 0\n")
    r = yazilim(p)
    assert sonuc(r, "Otomatik testler") == [tk.GECTI]
    assert sonuc(r, "Atlanan testler") == [tk.UYARI]


def test_yazilim_testsiz_readmesiz_kriterisiz_kaldirir(tmp_path):
    p = tmp_path / "kod"
    p.mkdir()
    (p / "main.go").write_text("package main\n", encoding="utf-8")
    r = yazilim(p, "---\nbaslik: a\n---\n## Kabul kriterleri\n\n## Açık sorular\n")
    assert sonuc(r, "README") == [tk.KALDI]
    assert sonuc(r, "Otomatik testler") == [tk.KALDI]
    assert sonuc(r, "Kabul kriterleri yazılı") == [tk.KALDI]


def test_yazilim_kriter_tablosu_eksik_kaldirir(tmp_path):
    p = py_proje(tmp_path, "def test_topla():\n    assert topla(2, 3) == 5\n")
    md = is_md(etiket="yazilim").replace("1. toplama doğru çalışır", "1. toplama\n2. çıkarma")
    assert sonuc(yazilim(p, md), "Kriter → test tablosu") == [tk.KALDI]


def test_yazilim_sabitlenmemis_bagimlilik_uyarir(tmp_path):
    p = py_proje(tmp_path, "def test_topla():\n    assert topla(1, 1) == 2\n")
    (p / "requirements.txt").write_text("requests\n", encoding="utf-8")
    assert tk.UYARI in sonuc(yazilim(p), "Bağımlılık sürümleri sabit")


def test_yazilim_sahte_npm_testi_kaldirir(tmp_path):
    p = tmp_path / "kod"
    p.mkdir()
    (p / "README.md").write_text("## Kurulum\n## Kullanım\n")
    for komut in ("echo ok", "exit 0", "jest --passWithNoTests", 'echo "Error: no test specified" && exit 1'):
        (p / "package.json").write_text(json.dumps({"name": "a", "scripts": {"test": komut}}))
        r = yazilim(p)
        satir = [s for s in r.satirlar if s.kontrol.startswith("Otomatik")]
        assert [s.sonuc for s in satir] == [tk.KALDI], komut
        assert "gerçek test komutu yok" in satir[0].ayrinti


@pytest.mark.skipif(shutil.which("go") is None, reason="go yok")
def test_yazilim_go_testsiz_paket_kaldirir(tmp_path):
    p = tmp_path / "kod"
    p.mkdir()
    (p / "go.mod").write_text("module x\n\ngo 1.21\n")
    (p / "main.go").write_text("package main\nfunc main(){}\n")
    assert sonuc(yazilim(p), "Otomatik testler") == [tk.KALDI]


@pytest.mark.skipif(shutil.which("npm") is None, reason="npm yok")
def test_yazilim_monorepo_alt_projeleri_calisir(tmp_path):
    p = py_proje(tmp_path, "def test_topla():\n    assert topla(2, 3) == 5\n")
    (p / "frontend").mkdir()
    (p / "frontend" / "package.json").write_text(json.dumps({"name": "f", "version": "1.0.0",
                                                            "scripts": {"test": "node -e \"process.exit(1)\""}}))
    r = yazilim(p)
    testler = [(s.kontrol, s.sonuc) for s in r.satirlar if s.kontrol.startswith("Otomatik testler")]
    assert ("Otomatik testler (npm, kod/frontend)", tk.KALDI) in testler, testler
    assert ("Otomatik testler (pytest, kod)", tk.GECTI) in testler, testler


def test_yazilim_projenin_venvi_kullanilir(tmp_path):
    p = py_proje(tmp_path, "def test_topla():\n    assert topla(2, 3) == 5\n")
    (p / ".venv" / "bin").mkdir(parents=True)
    os.symlink(sys.executable, p / ".venv" / "bin" / "python")
    r = yazilim(p)
    satir = [s for s in r.satirlar if s.kontrol.startswith("Otomatik testler")][0]
    assert satir.sonuc == tk.GECTI and ".venv" in satir.ayrinti


def test_yazilim_zip_paketi_temiz_kopyada_test_edilir(tmp_path):
    k = is_klasoru(tmp_path, teslim="- [x] hesap-v1.zip", etiket="yazilim")
    kod = py_proje(k, "def test_topla():\n    assert topla(2, 3) == 5\n")
    paket = py_proje(tmp_path / "p", "def test_topla():\n    assert topla(2, 3) == 6\n", ad="hesap")  # pakette kırmızı
    zip_yap(paket, k / "ciktilar" / "hesap-v1.zip")
    r, cal, kokler = genel(k)
    try:
        paketler = [x for x in kokler if x[0].endswith("!")]
        tk.kontrol_yazilim(r, cal, kod, is_md(etiket="yazilim"), 120, paketler)
    finally:
        cal.temizle()
    assert sonuc(r, "Otomatik testler") == [tk.KALDI], "testler kod/ yerine müşteriye giden zip'te koşmalı"


# =========================================================================== PCB

GBR = "%FSLAX46Y46*%\n%MOMM*%\nG04 deneme*\nX0Y0D02*\nX1000Y0D01*\nM02*\n" + "G04 dolgu*\n" * 20
DRL = "M48\n; DRILL file {KiCad 7}\n; #@! TF.FileFunction,MixedPlating,1,2\nT1C0.3\n%\nT1\nX1Y1\nM30\n"
KART = ('(kicad_pcb\n  (layers\n    (0 "F.Cu" signal)\n    (31 "B.Cu" signal)\n  )\n'
        '  (footprint "R_0603" (layer "F.Cu")\n    (attr smd)\n    (fp_text reference "R1" (at 0 0))\n  )\n'
        '  (footprint "R_0603" (layer "F.Cu")\n    (attr smd)\n    (fp_text reference "R2" (at 0 0))\n  )\n'
        '  (footprint "Hole" (layer "F.Cu")\n    (attr exclude_from_pos_files exclude_from_bom)\n'
        '    (fp_text reference "H1" (at 0 0))\n    (pad "" np_thru_hole circle)\n  )\n)\n')


def pcb_paketi(kok: Path, cpl_ekstra="", step_icerik=b"ISO-10303-21;" + b"x" * 2000, kart=KART) -> Path:
    p = kok / "uretim_paketi"
    (p / "gerber").mkdir(parents=True)
    for katman in ("F_Cu", "B_Cu", "F_Mask", "B_Mask", "F_SilkS", "F_Paste", "Edge_Cuts"):
        (p / "gerber" / f"proje-{katman}.gbr").write_text(GBR, encoding="utf-8")
    (p / "gerber" / "proje.drl").write_text(DRL, encoding="utf-8")
    (p / "BOM.csv").write_text("Designator,Value,LCSC\n\"R1,R2\",10k,C25804\n", encoding="utf-8")
    (p / "CPL.csv").write_text("Designator,Mid X,Mid Y,Layer,Rotation\nR1,1.0mm,1.0mm,Top,0\n"
                               "R2,2.0mm,1.0mm,Top,90\n" + cpl_ekstra, encoding="utf-8")
    (p / "model.step").write_bytes(step_icerik)
    (p / "proje.kicad_pcb").write_text(kart, encoding="utf-8")
    (p / "dogrulama.json").write_text(json.dumps({"denetim": {"kicad_drc": {"ihlal": 0, "baglantisiz_ped": 0},
                                                              "erc": "kicad-cli ERC: 0 hata, 0 uyarı"}}))
    (p / "OKUBENI.md").write_text("2 katman, 1.6 mm, 1 oz bakır, HASL yüzey kaplaması\n", encoding="utf-8")
    return p


def pcb(p):
    r = tk.Rapor()
    tk.kontrol_pcb(r, [(p.name, p)])
    return r


def test_pcb_temiz_paket_gecer(tmp_path):
    r = pcb(pcb_paketi(tmp_path))
    assert not kaldilar(r), kaldilar(r)


def test_pcb_bos_ve_kesik_gerber_kaldirir(tmp_path):
    p = pcb_paketi(tmp_path)
    (p / "gerber" / "proje-F_Cu.gbr").write_text("G04 kesik*\n" * 20)
    (p / "gerber" / "proje-Edge_Cuts.gbr").write_text("%FSLAX46Y46*%\nG04 boş*\nM02*\n" + "G04 x*\n" * 20)
    satir = [s for s in pcb(p).satirlar if s.kontrol == "Gerber içerikleri"][0]
    assert satir.sonuc == tk.KALDI and "F_Cu" in satir.ayrinti and "dış hattı" in satir.ayrinti


def test_pcb_kesik_delik_dosyasi_ve_npth(tmp_path):
    p = pcb_paketi(tmp_path)
    (p / "gerber" / "proje.drl").write_text("M48\nT1C0.3\n" + "X1Y1\n" * 20)
    assert sonuc(pcb(p), "Delik dosyası") == [tk.KALDI]
    (p / "gerber" / "proje.drl").write_text(DRL.replace("MixedPlating", "Plated"))
    assert sonuc(pcb(p), "Kaplamasız delikler") == [tk.KALDI]
    (p / "gerber" / "proje-NPTH.drl").write_text(DRL)
    assert sonuc(pcb(p), "Kaplamasız delikler") == [tk.GECTI]


def test_pcb_hatalari_yakalar(tmp_path):
    p = pcb_paketi(tmp_path, cpl_ekstra="U7,3,3,Top,0\n", step_icerik=b"404: Not Found")
    (p / "gerber" / "proje-F_Paste.gbr").unlink()
    r = pcb(p)
    assert sonuc(r, "CPL ⊂ BOM") == [tk.KALDI]
    assert sonuc(r, "3D model") == [tk.KALDI]
    assert sonuc(r, "Pasta katmanı") == [tk.KALDI]


def test_pcb_bomdaki_smd_cplde_yoksa_kaldirir(tmp_path):
    """Gerçek bulgu: TX/RX paketlerinde NTC'ler BOM'da ve SMD ama CPL'de yoktu."""
    p = pcb_paketi(tmp_path)
    (p / "CPL.csv").write_text("Designator,Mid X,Mid Y,Layer,Rotation\nR1,1.0mm,1.0mm,Top,0\n", encoding="utf-8")
    satir = [s for s in pcb(p).satirlar if s.kontrol == "BOM'daki SMD parçalar CPL'de"][0]
    assert satir.sonuc == tk.KALDI and "R2" in satir.ayrinti


def test_pcb_cpl_yinelenen_ve_bozuk_satir(tmp_path):
    p = pcb_paketi(tmp_path, cpl_ekstra="R2,2.0mm,1.0mm,abc,90\n")
    assert sonuc(pcb(p), "CPL satırları") == [tk.KALDI]


def test_pcb_drc_erc_kaniti(tmp_path):
    p = pcb_paketi(tmp_path)
    v = json.loads((p / "dogrulama.json").read_text())
    v["denetim"]["erc"] = "kicad-cli ERC: 7 hata"
    (p / "dogrulama.json").write_text(json.dumps(v))
    assert sonuc(pcb(p), "ERC kanıtı") == [tk.KALDI]
    for ihlal, beklenen in (({}, tk.GECTI), ({"clearance": 0}, tk.GECTI), ({"clearance": 2}, tk.KALDI),
                            ([{"tur": "x"}], tk.KALDI), ("bilinmiyor", tk.KALDI)):
        v["denetim"]["kicad_drc"]["ihlal"] = ihlal
        (p / "dogrulama.json").write_text(json.dumps(v))
        assert sonuc(pcb(p), "DRC kanıtı") == [beklenen], ihlal
    v["denetim"]["kicad_drc"].update(ihlal={}, dolgu_guncel=False)
    (p / "dogrulama.json").write_text(json.dumps(v))
    assert sonuc(pcb(p), "DRC kanıtı") == [tk.KALDI]
    (p / "dogrulama.json").unlink()
    assert sonuc(pcb(p), "DRC/ERC kanıtı") == [tk.KALDI]


def test_pcb_kanit_kart_ozetiyle_eslesir(tmp_path):
    p = pcb_paketi(tmp_path)
    v = json.loads((p / "dogrulama.json").read_text())
    v["kicad_pcb_sha256"] = hashlib.sha256((p / "proje.kicad_pcb").read_bytes()).hexdigest()
    (p / "dogrulama.json").write_text(json.dumps(v))
    assert sonuc(pcb(p), "Kanıt güncel") == [tk.GECTI]
    (p / "proje.kicad_pcb").write_text(KART + "\n")
    assert sonuc(pcb(p), "Kanıt güncel") == [tk.KALDI]


def test_pcb_gerberler_birden_cok_klasorde(tmp_path):
    p = pcb_paketi(tmp_path)
    (p / "eski").mkdir()
    shutil.move(p / "gerber" / "proje-F_Mask.gbr", p / "eski" / "proje-F_Mask.gbr")
    assert sonuc(pcb(p), "Gerber'ler tek klasörde") == [tk.KALDI]


def test_pcb_ic_katman_eksigi(tmp_path):
    kart = KART.replace('(0 "F.Cu" signal)', '(0 "F.Cu" signal)\n    (1 "In1.Cu" power)\n    (2 "In2.Cu" signal)')
    p = pcb_paketi(tmp_path, kart=kart)
    (p / "gerber" / "proje-In1_Cu.gbr").write_text(GBR, encoding="utf-8")
    satir = [x for x in pcb(p).satirlar if x.kontrol.startswith("İç katmanlar")]
    assert satir and satir[0].sonuc == tk.KALDI and "In2" in satir[0].ayrinti


# =========================================================================== uçtan uca (komut satırı)

def test_cli_cikis_kodu_ve_rapor(tmp_path):
    k = is_klasoru(tmp_path, teslim="- [ ] eksik iş")
    (k / "ciktilar" / "a.md").write_text("tamam", encoding="utf-8")
    p = calistir("--is", k)
    assert p.returncode == 2
    rapor = (k / "TESLIM_KONTROL.md").read_text(encoding="utf-8")
    assert "TESLİM EDİLEMEZ" in rapor and "eksik iş" in rapor


def test_cli_tur_belirlenemezse_kaldirir(tmp_path):
    k = is_klasoru(tmp_path, etiket="skill, test")
    (k / "ciktilar" / "rapor.md").write_text("tamam", encoding="utf-8")
    p = calistir("--is", k)
    assert p.returncode == 2 and "İş türü" in p.stdout and "belirlenemedi" in p.stdout


def test_cli_tur_icerikten_cikarilir_ve_belge_denetlenir(tmp_path):
    """Bulgu 1: etiketi 'skill,test' olan işte PDF'ler hiç denetlenmemişti."""
    k = is_klasoru(tmp_path, teslim="- [x] ozet.docx", etiket="skill, test")
    with zipfile.ZipFile(k / "ciktilar" / "ozet.docx", "w") as z:
        z.writestr("[Content_Types].xml", "<Types/>")
        z.writestr("word/document.xml", "<w:t>TODO: 3. bölüm yazılacak {{YAZAR}}</w:t>")
    p = calistir("--is", k)
    assert p.returncode == 2
    assert "Türler: belge" in p.stdout
    assert "ozet.docx: yer tutucu" in p.stdout


def test_cli_genel_tur_ve_elle_onay_cikis_kodlari(tmp_path):
    k = is_klasoru(tmp_path, etiket="genel")
    (k / "ciktilar" / "rapor.md").write_text("tamam", encoding="utf-8")
    assert calistir("--is", k).returncode == 0

    k2 = is_klasoru(tmp_path / "b", teslim="- [x] ozet.docx", etiket="belge")
    with zipfile.ZipFile(k2 / "ciktilar" / "ozet.docx", "w") as z:
        z.writestr("[Content_Types].xml", "<Types/>")
        z.writestr("word/document.xml", "<w:t>" + "Temiz ve eksiksiz bir özet metni. " * 5 + "</w:t>")
    p = calistir("--is", k2)
    assert p.returncode == 3, p.stdout
    assert "KOŞULLU" in p.stdout and "## Elle kontroller" in p.stdout
    blok = p.stdout.split("```\n## Elle kontroller\n")[1].split("```")[0].replace("- [ ]", "- [x]")
    (k2 / "IS.md").write_text(is_md("- [x] ozet.docx", "belge", "\n## Elle kontroller\n" + blok), encoding="utf-8")
    p = calistir("--is", k2)
    assert p.returncode == 0, p.stdout


def test_cli_pcb_ciktilardaki_zipten_bulunur(tmp_path):
    """Bulgu 14: ciktilar/ içinde yalnız zip varken PCB yanlış KALDI veriyordu."""
    k = is_klasoru(tmp_path, teslim="- [x] uretim_paketi.zip", etiket="pcb")
    zip_yap(pcb_paketi(tmp_path / "kaynak"), k / "ciktilar" / "uretim_paketi.zip")
    c = calistir("--is", k)
    assert "❌" not in c.stdout.split("| |")[1], c.stdout
    assert c.returncode == 3, c.stdout


def test_cli_bozuk_zip_cokmez(tmp_path):
    z = tmp_path / "bozuk.zip"
    z.write_bytes(b"PK\x03\x04bozuk")
    p = calistir("--tur", "pcb", "--proje", z)
    assert p.returncode == 2 and "Traceback" not in p.stderr


def test_betik_kendi_kaynaginda_yanlis_alarm_vermez():
    metin = BETIK.read_text(encoding="utf-8")
    assert tk.yer_tutucu_bul(metin, "kod") == []
    assert tk.sir_bul(metin) == ([], [])


# =========================================================================== ikinci inceleme bulguları

def _bozuk_bot_zip(hedef: Path, ad="bot") -> Path:
    with zipfile.ZipFile(hedef, "w") as z:
        z.writestr(f"{ad}/README.md", "## Kurulum\n## Kullanım\n")
        z.writestr(f"{ad}/hesap.py", "def topla(a, b):\n    return a - b\n")
        z.writestr(f"{ad}/tests/test_hesap.py", "import sys, pathlib\nsys.path.insert(0, str(pathlib.Path(__file__).parents[1]))\n"
                                                 "from hesap import topla\ndef test_topla():\n    assert topla(2, 3) == 5\n")
    return hedef


def _saglam_bot_zip(hedef: Path, ad="api") -> Path:
    with zipfile.ZipFile(hedef, "w") as z:
        z.writestr(f"{ad}/README.md", "## Kurulum\n## Kullanım\n")
        z.writestr(f"{ad}/hesap.py", "def topla(a, b):\n    return a + b\n")
        z.writestr(f"{ad}/tests/test_hesap.py", "import sys, pathlib\nsys.path.insert(0, str(pathlib.Path(__file__).parents[1]))\n"
                                                 "from hesap import topla\ndef test_topla():\n    assert topla(2, 3) == 5\n")
    return hedef


def test_k1_yazilim_zipi_icerikten_tanınır(tmp_path):
    k = is_klasoru(tmp_path, teslim="- [x] bot.zip", etiket="musteri, telegram")
    _bozuk_bot_zip(k / "ciktilar" / "bot.zip")
    p = calistir("--is", k)
    assert "yazilim" in p.stdout.split("Türler:")[1].splitlines()[0], p.stdout
    assert p.returncode == 2


def test_k2_her_yazilim_paketi_test_edilir(tmp_path):
    k = is_klasoru(tmp_path, teslim="- [x] a_backend.zip\n- [x] b_worker.zip", etiket="yazilim")
    _saglam_bot_zip(k / "ciktilar" / "a_backend.zip")
    _bozuk_bot_zip(k / "ciktilar" / "b_worker.zip")
    p = calistir("--is", k)
    assert p.returncode == 2 and "b_worker.zip" in p.stdout, p.stdout


def test_k3_buyuk_harfli_zip_acilir(tmp_path):
    k = is_klasoru(tmp_path, teslim="- [x] Paket.ZIP", etiket="genel")
    with zipfile.ZipFile(k / "ciktilar" / "Paket.ZIP", "w") as z:
        z.writestr("p/.env", "A=1\n")
        z.writestr("p/a.txt", "key AKIA" + "B" * 16 + "\n")
    p = calistir("--is", k)
    assert p.returncode == 2 and ".env dosyası" in p.stdout and "AWS" in p.stdout, p.stdout


def test_k4_veya_true_ve_cikti_hata_sayisi(tmp_path):
    p = tmp_path / "kod"
    p.mkdir()
    (p / "README.md").write_text("## Kurulum\n## Kullanım\n")
    (p / "package.json").write_text(json.dumps({"name": "a", "scripts": {"test": "node --test || true"}}))
    assert sonuc(yazilim(p), "Otomatik testler") == [tk.KALDI]
    assert tk.hata_sayisi("npm", "ℹ tests 2\nℹ pass 1\nℹ fail 1") == 1
    assert tk.hata_sayisi("pytest", "1 failed, 3 passed in 0.2s") == 1
    assert tk.hata_sayisi("npm", "Tests:       2 failed, 7 passed, 9 total") == 2
    assert tk.hata_sayisi("go", "--- FAIL: TestA (0.00s)\nFAIL") == 1
    assert tk.hata_sayisi("npm", "ℹ pass 2\nℹ fail 0") == 0


def test_o1_ic_ice_ve_tanimsiz_arsiv(tmp_path):
    k = is_klasoru(tmp_path, teslim="- [x] dis.zip", etiket="genel")
    ic = tmp_path / "ic.zip"
    with zipfile.ZipFile(ic, "w") as z:
        z.writestr("gizli.txt", "AKIA" + "C" * 16 + "\n")
    with zipfile.ZipFile(k / "ciktilar" / "dis.zip", "w") as z:
        z.write(ic, "p/ic.zip")
    assert calistir("--is", k).returncode == 2
    k2 = is_klasoru(tmp_path / "b", teslim="- [x] paket.7z", etiket="genel")
    (k2 / "ciktilar" / "paket.7z").write_bytes(b"7z\xbc\xaf\x27\x1c" + b"x" * 200)
    p = calistir("--is", k2)
    assert p.returncode == 2 and "arşiv" in p.stdout, p.stdout


def test_o1_tar_gz_acilir_ve_taranir(tmp_path):
    import tarfile
    k = is_klasoru(tmp_path, teslim="- [x] paket.tar.gz", etiket="genel")
    kaynak = tmp_path / "src" / "p"
    kaynak.mkdir(parents=True)
    (kaynak / ".env").write_text("A=1\n")
    with tarfile.open(k / "ciktilar" / "paket.tar.gz", "w:gz") as t:
        t.add(kaynak, "p")
    p = calistir("--is", k)
    assert p.returncode == 2 and ".env dosyası" in p.stdout, p.stdout


def test_o2_dis_proje_zipi_de_taranir(tmp_path):
    k = is_klasoru(tmp_path, etiket="genel")
    (k / "ciktilar" / "rapor.md").write_text("tamam")
    dis = tmp_path / "dis.zip"
    with zipfile.ZipFile(dis, "w") as z:
        z.writestr("p/.env", "A=1\n")
    p = calistir("--is", k, "--proje", dis)
    assert p.returncode == 2 and ".env dosyası" in p.stdout, p.stdout


def test_o3_pcb_paketindeki_pdf_belge_turu_eklemez(tmp_path):
    p = pcb_paketi(tmp_path)
    (p / "sema.pdf").write_bytes(b"%PDF-1.4\n")
    assert tk.turleri_belirle(is_md(etiket="pcb"), [("paket!", p)], None) == ["pcb"]
    assert tk.taban14_mu("Helvetica") and tk.taban14_mu("Times-Bold") and not tk.taban14_mu("ABCDEF+Calibri")


def test_o4_docx_bolunmus_metin_yorum_ve_degisiklik(tmp_path):
    def docx(ad, govde, ek=None):
        yol = tmp_path / ad
        with zipfile.ZipFile(yol, "w") as z:
            z.writestr("[Content_Types].xml", "<Types/>")
            z.writestr("word/document.xml", f"<w:body>{govde}</w:body>")
            for n, v in (ek or {}).items():
                z.writestr(n, v)
        return yol
    m = tk.belge_metni(docx("a.docx", "<w:p><w:r><w:t>TO</w:t></w:r><w:r><w:t>DO bitir</w:t></w:r></w:p>"
                                      "<w:p><w:r><w:t>Sayın {{ musteri_adi }}</w:t></w:r></w:p>"))
    assert [s for s, _ in tk.yer_tutucu_bul(m, "belge")] == [1, 2], m
    assert tk.belge_sorunlari(docx("b.docx", "<w:p/>", {"word/comments.xml": "<w:comments><w:comment/></w:comments>"}))
    assert tk.belge_sorunlari(docx("c.docx", "<w:p><w:ins><w:r><w:t>x</w:t></w:r></w:ins></w:p>"))
    assert tk.belge_sorunlari(docx("d.docx", "<w:p><w:r><w:t>temiz</w:t></w:r></w:p>")) == []


def test_o5_cokme_yok(tmp_path):
    # bozuk deflate verisi
    z = tmp_path / "bozuk.zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("a.txt", "x" * 5000)
    b = bytearray(z.read_bytes())
    b[60:80] = b"\x00" * 20
    z.write_bytes(bytes(b))
    p = calistir("--tur", "genel", "--proje", z)
    assert "Traceback" not in p.stderr and p.returncode == 2, p.stderr
    # cp1254 dogrulama.json
    pk = pcb_paketi(tmp_path / "x")
    (pk / "dogrulama.json").write_bytes('{"denetim": {"erc": "0 hata ş"}}'.encode("cp1254"))
    p = calistir("--tur", "pcb", "--proje", pk)
    assert "Traceback" not in p.stderr and p.returncode == 2
    # readme klasörü
    kod = py_proje(tmp_path / "y", "def test_topla():\n    assert topla(2, 3) == 5\n")
    (kod / "README.md").rename(kod / "OKU.md")
    (kod / "readme-img").mkdir()
    r = yazilim(kod)
    assert sonuc(r, "README") == [tk.KALDI]


def test_o5_eski_rapor_cokmede_kalmaz(tmp_path, monkeypatch):
    k = is_klasoru(tmp_path)
    (k / "TESLIM_KONTROL.md").write_text("✅ TESLİM EDİLEBİLİR (eski)")
    (k / "ciktilar" / "rapor.md").write_text("tamam")

    def patla(*a, **kw):
        raise RuntimeError("beklenmeyen")
    monkeypatch.setattr(tk, "kontrol_belge", patla)
    assert tk.main(["--is", str(k)]) == 1
    rapor = (k / "TESLIM_KONTROL.md").read_text()
    assert "eski" not in rapor and "BETİK HATASI" in rapor


def test_o6_yol_ve_bosluklu_adlar(tmp_path):
    k = is_klasoru(tmp_path, teslim="- [x] ciktilar/rapor.pdf ve ciktilar/ek.pdf\n- [x] `Kullanım Kılavuzu.pdf`")
    (k / "ciktilar" / "rapor.pdf").write_bytes(b"%PDF")
    (k / "ciktilar" / "Kullanım Kılavuzu.pdf").write_bytes(b"%PDF")
    r, _, _ = genel(k)
    satir = [s for s in r.satirlar if s.kontrol.startswith("Listelenen dosyalar")][0]
    assert satir.sonuc == tk.KALDI and "ek.pdf" in satir.ayrinti and "Kılavuz" not in satir.ayrinti, satir.ayrinti


def test_o7_python_gelistirme_bagimliliklari(tmp_path):
    p = py_proje(tmp_path, "def test_topla():\n    assert topla(2, 3) == 5\n")
    (p / "requirements-dev.txt").write_text("pytest==8.3.3\n")
    (p / "pyproject.toml").write_text("[tool.pytest.ini_options]\naddopts = '-q'\n")
    adimlar = tk.python_kurulum_adimlari(p)
    assert any("requirements-dev.txt" in " ".join(a) for a in adimlar)
    assert not any(a[-1] == str(p) for a in adimlar), "ayar dosyasından ibaret pyproject kurulmaz"
    (p / "pyproject.toml").write_text("[project]\nname='h'\n[project.optional-dependencies]\ntest=['pytest']\n")
    assert any(a[-1] == f"{p}[test]" for a in tk.python_kurulum_adimlari(p))


def test_o8_arac_package_jsonu_uyarir(tmp_path):
    p = py_proje(tmp_path, "def test_topla():\n    assert topla(2, 3) == 5\n")
    (p / "package.json").write_text(json.dumps({"name": "araclar", "devDependencies": {"prettier": "3.0.0"}}))
    r = yazilim(p)
    assert sonuc(r, "Otomatik testler (npm") == [tk.UYARI], [vars(s) for s in r.satirlar]
    assert sonuc(r, "Otomatik testler (pytest") == [tk.GECTI]


def test_d1_bom_yinelenen_ve_lcsc_sutunu_yok(tmp_path):
    p = pcb_paketi(tmp_path)
    (p / "BOM.csv").write_text("Designator,Value,LCSC\n\"R1,R2\",10k,C25804\nR2,1k,C21190\n")
    assert sonuc(pcb(p), "BOM satırları") == [tk.KALDI]
    (p / "BOM.csv").write_text("Designator,Value\n\"R1,R2\",10k\n")
    assert sonuc(pcb(p), "LCSC kodları") == [tk.UYARI]


def test_d2_d3_yanlis_alarmlar(tmp_path):
    assert tk.yer_tutucu_bul('<a href="#iletisim">Tel: 0532 XXX XX XX</a>', "kod") == []
    assert tk.yer_tutucu_bul("x = 1  # TODO sonra", "kod")
    k = is_klasoru(tmp_path)
    (k / "ciktilar" / "conftest.py").write_text("")
    (k / "ciktilar" / "requirements.txt").write_text("")
    r, _, _ = genel(k)
    assert sonuc(r, "Boş/bozuk dosya") == [tk.GECTI]


def test_d4_ek_sir_desenleri():
    metin = ("SECRET_KEY = 'django-insecure-8f3k2l1m0n9b8v7c'\n"
             '"token": "a1b2c3d4e5f6g7h8"\n'
             "JWT_SECRET=MyTestingSecretValue2024\n"
             "password = pypi-AgEIcHlwaS5vcmc" + "A" * 60 + "\n")
    kesin, supheli = tk.sir_bul(metin)
    assert supheli[:3] == [1, 2, 3], supheli
    assert (4, "PyPI token") in kesin


def test_d5_elle_onay_ciktiya_baglidir(tmp_path):
    k = is_klasoru(tmp_path, teslim="- [x] ozet.docx", etiket="belge")
    with zipfile.ZipFile(k / "ciktilar" / "ozet.docx", "w") as z:
        z.writestr("[Content_Types].xml", "<Types/>")
        z.writestr("word/document.xml", "<w:p><w:t>" + "Temiz bir özet metni. " * 5 + "</w:t></w:p>")
    p = calistir("--is", k)
    blok = p.stdout.split("```\n## Elle kontroller\n")[1].split("```")[0].replace("- [ ]", "- [x]")
    (k / "IS.md").write_text(is_md("- [x] ozet.docx", "belge", "\n## Elle kontroller\n" + blok), encoding="utf-8")
    assert calistir("--is", k).returncode == 0
    (k / "ciktilar" / "yeni.md").write_text("sonradan eklendi")
    assert calistir("--is", k).returncode == 3, "çıktı değişince eski onay geçmemeli"
