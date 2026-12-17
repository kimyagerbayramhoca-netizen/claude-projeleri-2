"""genis-ozet-aciklamali-metin betiklerinin testleri (yalnızca Python standart kitaplığı).

Depo kökünden:  python3 -m unittest discover -s genis-ozet-aciklamali-metin/tests -v
Gerekenler: python3, node ve docx 9 (npm install -g docx@9). LibreOffice yoksa PDF testleri atlanır.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[1]
SKILL = PLUGIN / "skills" / "genis-ozet-aciklamali-metin"
S = SKILL / "scripts"
ORNEK = SKILL / "references" / "ornek"
KAYNAK = Path(__file__).resolve().parent / "fixtures" / "ornek_kaynak.txt"
NBSP = "\u00a0"


def node_env():
    env = os.environ.copy()
    if not env.get("NODE_PATH") and shutil.which("npm"):
        env["NODE_PATH"] = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    return env


def has_docx():
    if not shutil.which("node"):
        return False
    r = subprocess.run(["node", "-e", "require('docx')"], env=node_env(), capture_output=True)
    return r.returncode == 0


HAS_DOCX = has_docx()
HAS_SOFFICE = bool(shutil.which("soffice") or shutil.which("libreoffice"))


class Workdir(unittest.TestCase):
    """Her test örnek içeriğin bir kopyasıyla, geçici bir klasörde çalışır."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="genis_ozet_test_"))
        self.icerik = self.tmp / "icerik"
        shutil.copytree(ORNEK, self.icerik)
        shutil.copy(KAYNAK, self.tmp / "kaynak.txt")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def edit(self, name, old, new):
        p = self.icerik / name
        text = p.read_text(encoding="utf-8")
        self.assertIn(old, text, f"{name} içinde bulunamadı: {old[:60]}")
        p.write_text(text.replace(old, new, 1), encoding="utf-8")

    def check(self):
        return subprocess.run([sys.executable, "-I", str(S / "check.py"), str(self.tmp / "kaynak.txt"), str(self.icerik)],
                              capture_output=True, text=True)

    def build(self, which="both"):
        return subprocess.run(["node", str(S / "build.js"), str(self.icerik), str(self.tmp / "cikti"), which],
                              capture_output=True, text=True, env=node_env())


class CheckTests(Workdir):
    def test_ornek_temiz(self):
        r = self.check()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertNotIn("✗", r.stdout)
        self.assertIn("✓ dipnot hatası: yok", r.stdout)
        self.assertIn("YAZIM BİRLİĞİ", r.stdout)

    def test_dipnot_hatasi_derlemeyi_durdurur(self):
        self.edit("dipnotlar.txt", "FN|3|Buhârî, Ahbârü'l-âhâd, 1 (nr. 7251).\n", "")
        r = self.check()
        self.assertEqual(r.returncode, 2)
        self.assertIn("✗ dipnot hatası", r.stdout)
        self.assertIn("metni olmayan işaret: [^3]", r.stdout)

    def test_aciklamasiz_paragraf_kesin_hata(self):
        self.edit("metin_1.txt", "P|Netice olarak", "H2|Netice\nP|Netice olarak")
        text = (self.icerik / "metin_1.txt").read_text(encoding="utf-8")
        # Netice'den önceki paragrafın açıklamasını sil: paragraf açıklamasız kalır
        text = re.sub(r"\nA\|\*\*Kısacası\*\*[^\n]*", "", text)
        (self.icerik / "metin_1.txt").write_text(text, encoding="utf-8")
        r = self.check()
        self.assertEqual(r.returncode, 2)
        self.assertIn("✗ yapı hatası", r.stdout)

    def test_tablo_hucre_sayisi_kesin_hata(self):
        self.edit("ozet_1.txt", "ROW|Kerhî (Hanefî)|Râvînin fakih olması şart değildir.",
                  "ROW|Kerhî (Hanefî)|Râvînin fakih olması | şart değildir.")
        r = self.check()
        self.assertEqual(r.returncode, 2)
        self.assertIn("ROW 3 hücre, başlık 2", r.stdout)

    def test_yazim_birligi(self):
        self.edit("ozet_1.txt", "B1|Yüzleri Şam'a dönük olan cemaat Kâbe'ye döndü.",
                  "B1|Yüzleri Şam'a dönük olan cemaat Kâbe'ye döndü; Buhari bunu nakleder.")
        self.edit("ozet_1.txt", "B1|İtikadî konularda", "B1|Bu, dinî bir konudur; dini konu edinen herkes bilir.\nB1|İtikadî konularda")
        self.edit("ozet_1.txt", "B1|Haber-i vâhid, **tek kişinin", "B1|Hadîs âlimlerine göre haber-i vâhid, hadis ile ilgilidir.\nB1|Haber-i vâhid, **tek kişinin")
        r = self.check()
        out = r.stdout
        self.assertEqual(r.returncode, 0, out)
        self.assertIn("aynı kelime iki türlü yazılmış", out)
        self.assertRegex(out, r"Buhârî \d+ · Buhari 1 \[kitapta: Buhârî")   # kitabın yazımı öne alınır
        self.assertRegex(out, r"Buhari: ozet_1\.txt:\d+")                    # düzeltilecek yer gösterilir
        self.assertRegex(out, r"[Hh]adis \d+ · [Hh]adîs 1|[Hh]adîs 1 · [Hh]adis \d+")
        self.assertNotRegex(out, r"dinî \d+ · dini|dini \d+ · dinî")        # nisbe î'si anlam ayırır

    def test_kitaptan_farkli_yazim(self):
        # Bizim yazdığımız her yerde vâhid → vahid; kitabın metni (tam metnin P/L/H satırları, dipnotlar) olduğu gibi kalır
        fix = lambda x: x.replace("vâhid", "vahid").replace("Vâhid", "Vahid")
        p = self.icerik / "ozet_1.txt"
        p.write_text(fix(p.read_text(encoding="utf-8")), encoding="utf-8")
        p = self.icerik / "metin_1.txt"
        lines = p.read_text(encoding="utf-8").split("\n")
        p.write_text("\n".join(fix(x) if x.startswith(("A|", "N|")) else x for x in lines), encoding="utf-8")
        r = self.check()
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("• kitaptan farklı yazılmış", r.stdout)
        self.assertRegex(r.stdout, r"\n    vahid \d+ → kitapta vâhid \d+/\d+ — (?:metin|ozet)_1\.txt:\d+")


@unittest.skipUnless(HAS_DOCX, "node ya da docx paketi yok (npm install -g docx@9)")
class BuildTests(Workdir):
    def docx_xml(self, name, part):
        with zipfile.ZipFile(self.tmp / "cikti" / name) as z:
            return z.read(part).decode("utf-8")

    def test_iki_belge_ve_sayimlar(self):
        r = self.build()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertRegex(r.stdout, r"build\.js \d+\.\d+\.\d+ · docx 9\.")
        self.assertIn("Haber-i_Vahid_GENIS_OZET.docx", r.stdout)
        self.assertIn("6 açıklama · 4 dipnot", r.stdout)

    def test_belge_ozellikleri_dil_ve_dul_yetim(self):
        self.assertEqual(self.build().returncode, 0)
        name = "Haber-i_Vahid_GENIS_OZET.docx"
        core = self.docx_xml(name, "docProps/core.xml")
        self.assertNotIn("Un-named", core)
        self.assertIn("<dc:title>HABER-İ VÂHİD</dc:title>", core)
        styles = self.docx_xml(name, "word/styles.xml")
        self.assertIn('w:val="tr-TR"', styles)
        self.assertIn('w:bidi="ar-SA"', styles)
        self.assertIn("<w:widowControl/>", styles)
        version = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]
        self.assertIn(f"genis-ozet-aciklamali-metin {version}", self.docx_xml(name, "docProps/custom.xml"))

    def test_tipografi(self):
        self.assertEqual(self.build().returncode, 0)
        doc = self.docx_xml("Haber-i_Vahid_Aciklamali_Tam_Metin.docx", "word/document.xml")
        self.assertIn(f"Hz.{NBSP}Peygamber", doc)
        self.assertIn(f"Muâz{NBSP}b.{NBSP}Cebel", doc)
        self.assertIn("“Bu gece Resûlullah’a Kur’ân indirildi", doc)
        self.assertIn("457–458", self.docx_xml("Haber-i_Vahid_Aciklamali_Tam_Metin.docx", "word/footnotes.xml"))
        text = re.sub(r"<[^>]+>", "", doc)
        self.assertNotIn('"', text.replace("&quot;", ""))

    def test_ardisik_ayetler_numara_halkasi(self):
        # Eski yazım (۝ + numara) da yeni yazım (API metni olduğu gibi) da aynı çıktıyı verir: numara, önünde bölünmez boşlukla
        kutu = ("KURAN|📖 KUR'ÂN-I KERÎM · TÂHÂ 20/25-26|قَالَ رَبِّ ٱشۡرَحۡ لِي صَدۡرِي ۝٢٥ وَيَسِّرۡ لِيٓ أَمۡرِي ٢٦|"
                "\"Rabbim, gönlüme genişlik ver; işimi bana kolaylaştır.\"|20/Tâhâ, 25-26\n")
        self.edit("ozet_1.txt", "H2|Netice\n", kutu + "H2|Netice\n")
        self.assertEqual(self.build("ozet").returncode, 0)
        doc = self.docx_xml("Haber-i_Vahid_GENIS_OZET.docx", "word/document.xml")
        self.assertNotIn("۝", doc)
        self.assertIn(f"صَدۡرِي{NBSP}٢٥", doc)
        self.assertIn(f"أَمۡرِي{NBSP}٢٦", doc)

    def test_alan_sayisi_hatasi_satiri_gosterir(self):
        self.edit("ozet_1.txt", "|9/Tevbe, 122", "")
        r = self.build("ozet")
        self.assertNotEqual(r.returncode, 0)
        self.assertRegex(r.stderr, r"ozet_1\.txt:\d+")


@unittest.skipUnless(HAS_DOCX, "node ya da docx paketi yok (npm install -g docx@9)")
class PipelineTests(Workdir):
    def test_hazirla(self):
        args = [sys.executable, "-I", str(S / "hazirla.py"), str(self.tmp)] + ([] if HAS_SOFFICE else ["--pdfsiz"])
        r = subprocess.run(args, capture_output=True, text=True, timeout=1800)
        self.assertEqual(r.returncode, 0, r.stdout[-3000:] + r.stderr[-3000:])
        self.assertIn("TESLİM ÖZETİ", r.stdout)
        self.assertTrue((self.tmp / "cikti" / "Haber-i_Vahid_GENIS_OZET.docx").exists())
        self.assertTrue((self.tmp / "denetim.txt").exists())
        if HAS_SOFFICE:
            self.assertTrue((self.tmp / "pdf" / "Haber-i_Vahid_GENIS_OZET.pdf").exists())
            self.assertTrue(list((self.tmp / "onizleme").glob("*.jpg")))

    def test_hazirla_kesin_hatada_durur(self):
        self.edit("dipnotlar.txt", "FN|4|", "FN|9|")
        r = subprocess.run([sys.executable, "-I", str(S / "hazirla.py"), str(self.tmp), "--pdfsiz"],
                           capture_output=True, text=True, timeout=600)
        self.assertEqual(r.returncode, 2, r.stdout)
        self.assertFalse((self.tmp / "cikti").exists())


class ConsistencyTests(unittest.TestCase):
    def test_surum_tutarli(self):
        version = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]
        build = (S / "build.js").read_text(encoding="utf-8")
        self.assertIn(f'const VERSION = "{version}";', build)
        self.assertIn(f"## {version}", (PLUGIN / "CHANGELOG.md").read_text(encoding="utf-8"))

    def test_skill_md_betikleri_anar(self):
        md = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        for script in ("build.js", "check.py", "to_pdf.py", "hazirla.py"):
            self.assertTrue((S / script).exists(), script)
            self.assertIn(script, md)
        self.assertIn("references/ornek", md)


if __name__ == "__main__":
    unittest.main()
