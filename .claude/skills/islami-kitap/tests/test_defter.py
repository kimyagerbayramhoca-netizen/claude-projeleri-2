# -*- coding: utf-8 -*-
"""Kaynak defteri denetimi: dipnotta yazılan yerin kaydı var mı, kayıt tam mı, söz söyleyenine nispet edilmiş mi?

Çalıştırma (depo kökünden): python3 -m pytest -q .claude/skills/islami-kitap/tests/test_defter.py
Ağ kullanılmaz. Arapça sözler sınama içindir, bir kitaptan alınmamıştır.
"""
import sys
from pathlib import Path

import pytest
import yaml

SKILL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SKILL / "scripts"))
from ik import atif, defter, kaynak, mukabele  # noqa: E402

KITAP = """---
baslik: "Defter Sınaması"
acilis_sayfasi: hayır
%s---

# Konu

%s
"""
SOZ = "كتاب في الملل"


def kayit(eser, yer, yazar="", alinti=SOZ, **ek):
    return {"eser": eser, "yer": yer, "yazar": yazar, "link": "https://shamela.ws/book/7/10", "alinti": alinti, **ek}


KAYITLAR = [kayit("el-Milel ve'n-nihal", "I, 12–13", "Şehristânî"), kayit("Târîhu Bağdâd", "II, 217", "Hatîb el-Bağdâdî"),
            kayit("el-Câmiu's-sahîh", "Îmân, 1 (nr. 8)", "Müslim"), kayit("el-Câmiu's-sahîh", "Zikir, 72", "Müslim"),
            kayit("Mecelle", "md. 60"), kayit("Usûlü'd-dîn", "s. 45", "Bağdâdî, Abdülkāhir"), kayit("Usûlü'd-dîn", "s. 258", "Gaznevî")]


def denet(klasor, metin, yan=None, ana=None, kunye="", okuma=()):
    """Kitabı yazıp denetler → (kesin hatalar, uyarılar). yan, ana: denetim/ altındaki ve kökteki defterin kayıtları (ya da ham yazısı);
    okuma: kitabın okunurken vermesi beklenen hatalar"""
    (klasor / "denetim").mkdir()
    for yol, kayitlar in ((defter.YAN_DEFTER, yan), (defter.DEFTER_ADI, ana)):
        if kayitlar is not None:
            yazi = kayitlar if isinstance(kayitlar, str) else yaml.safe_dump({"kayitlar": kayitlar}, allow_unicode=True)
            (klasor / yol).write_text(yazi, encoding="utf-8")
    (klasor / "kitap.md").write_text(KITAP % (kunye, metin), encoding="utf-8")
    k = kaynak.oku(klasor / "kitap.md", cevrimdisi=True)
    assert k.hatalar == list(okuma)
    hatalar, uyarilar = defter.denetle(k)
    return hatalar, [u for u in uyarilar if "karşılaştırılmadı: kitap.py mukabele" not in u]


def eksik(klasor, metin, yan=KAYITLAR, **ek):
    """Kaydı olmayan yerler ("" ise hepsi kayıtlı); başka bulgu çıkmamalıdır."""
    hatalar, uyarilar = denet(klasor, metin, yan, **ek)
    assert not hatalar and len(uyarilar) < 2, (hatalar, uyarilar)
    bas, _, yerler = "".join(uyarilar).partition(" → ")
    n = yerler.count(" ([^") + yerler.count(" (satır ")
    assert bas == (f"denetim/kaynak-defteri.yaml: kitapta yazılan şu {n} kaynağın kaydı yok; kaydı varsa eserin adı ya da yeri "
                   "başka yazılmıştır" if yerler else "")
    return yerler


# ---------------------------------------------------------------- dipnotun okunması

@pytest.mark.parametrize("yazi, kaynaklar", [
    ("Buhârî, \"Bed'ü'l-vahy\", 1 (nr. 1); Müslim, \"İmâre\", 155 (nr. 1907).", ["Buhârî|nr 1–1", "Müslim|nr 1907–1907"]),
    ('Müslim, "Zikir", 72; "Îmân", 5.', ["Müslim|", "Müslim|"]),
    ("İbn Receb, *Câmiu'l-ulûm*, thk. Arnaût (Beyrut: Risâle, 1999), I, 72.", ["İbn Receb, *Câmiu'l-ulûm*|I 72–72"]),   # neşir yılı yer değildir
    ("Bk. İbn Receb, Câmiu'l-ulûm, I, 72.", ["Bk. İbn Receb, Câmiu'l-ulûm|I 72–72"]),
    ("a.g.e., I, 73.", ["a.g.e.|I 73–73"]), ("öncesi için I, 12.", ["öncesi için|I 12–12"]), ("I, 45.", ["|I 45–45"]),
    ("Mâtürîdî, *Te'vîlât*, V, 154; X, 317–318.", ["Mâtürîdî, *Te'vîlât*|V 154–154", "Mâtürîdî, *Te'vîlât*|X 317–318"]),
    ("Sübkî, *Tabakāt*, VI, 191; 193.", ["Sübkî, *Tabakāt*|VI 191–191", "Sübkî, *Tabakāt*| 193–193"]),
    ("Hatîb, II, 217; III, 45.", ["Hatîb|II 217–217", "Hatîb|III 45–45"]),
    ("Ebû Ca'fer es-Simnânî: Hatîb, II, 217.", ["Hatîb|II 217–217"]),
    ("Ahzâb 33/56; Taberî, *Câmiu'l-beyân*, XIX, 174.", ["Taberî, *Câmiu'l-beyân*|XIX 174–174"]),                         # âyet yeri sorulmaz
    ("Bakara 2/255 ve Âl-i İmrân 3/103–105.", []), ("Bu görüş 13. bölümde ele alındı.", []),
    ("*Küfür* ile *şirk* ayrıdır; bk. Cürcânî, *et-Ta'rîfât*, s. 71.", ["Cürcânî, *et-Ta'rîfât*| 71–71"]),                # ardından yer gelmeyen italik
    ("Zehebî (ö. 748/1348), *Siyer*, X, 5 vd.", ["Zehebî, *Siyer*|X 5–5"]),
    ("Mâlik (İbn Vehb rivayeti), *el-Muvatta'*, s. 5.", ["Mâlik, *el-Muvatta'*| 5–5"]),
    ("*Siyer* yazarı da söyler, X, 5.", ["Siyer yazarı da söyler|X 5–5"]), ("Hatîb, c. 2, 45.", ["Hatîb|II 45–45"]),
    ("Bk. Taberî 19/174.", ["Bk. Taberî 19/174|XIX 174–174"]),                                                          # sûre adı değildir
    ("Sıffîn 37/657 yılındadır; Kevsec 251/865'te ölür, üç yüz yıl sonra 555/1160'ta anılır.", []),                       # tarih yer değildir
    ("*Siyer*, 37/655.", ["*Siyer*|XXXVII 655–655"]),
    ('Hadis için: Müslim, "Îmân", 1 (nr. 8); ayrıca nr. 9.', ["Müslim|nr 8–8", "ayrıca|nr 9–9"]),
    ("{lugat:irsâl|sözü bırakmak} için **bk.** {{İbn Hacer|İbn Hacer}}, *Nüzhe*, s. 100.", ["İbn Hacer, *Nüzhe*| 100–100"]),
    ("Râgıb, *el-Müfredât*, s. 45 ve 47.", ["Râgıb, *el-Müfredât*| 45–45 47–47"]),
    ("Buhârî 391. hadis, I, 87.", ["Buhârî 391. hadis|I 87–87"]),                                                       # sıra sayısı cümle sonu değildir
    ("*Mecelle*, md. 60.", ["*Mecelle*|"]), ("Bk. *Mir'ât* III, 131.", ["*Mir'ât*|III 131–131"]), ("Söz *Siyer*'de, X, 5.", ["*Siyer*|X 5–5"]),
    # Eserden sonraki cümlenin sayfası o eserin sanılmaz; tırnakla başlayan cümle bab adı değildir
    ('İbn Hazm, *el-Fasl*, II, 88. Eş\'arî "on" der (s. 283); "halkın geneli"ne başlık açmaz (s. 290). "Üç" diyen de vardır (s. 5).',
     ["İbn Hazm, *el-Fasl*|II 88–88", 'Eş\'arî "on" der| 283–283', '"halkın geneli"ne başlık açmaz| 290–290', '"Üç" diyen de vardır| 5–5']),
])
def test_dipnot_okunur(yazi, kaynaklar):
    def yaz(a):
        yer = [" ".join([atif.roma_yaz(c or 0), *(f"{x}–{z}" for x, z in s)]) for c, s in a.yerler]
        return f"{atif.kaynak_adi(a)}|" + " ".join(yer + [f"nr {x}–{z}" for x, z in a.numaralar])
    assert [yaz(a) for a in atif.dipnot_coz(yazi)] == kaynaklar


@pytest.mark.parametrize("kisa, uzun, ayni", [
    ("Mir'ât", "Mir'âtü'l-cenân", True), ("Tebsıra", "Tebsıratü'l-edille", True), ("Siyer", "Siyeru a'lâmi'n-nübelâ", True),
    ("Milel", "el-Milel ve'n-nihal", True), ("el-Cevâhir", "el-Cevâhirü'l-mudıyye", True), ("Tabakāt", "Tabakātü'ş-Şâfiiyyeti'l-kübrâ", True),
    ("el-Fıkhü'l-ekber", "el-Fıkhü'l-ebsat", False), ("el-Akāid", "Şerhu'l-Akāid", False), ("el-Fark", "el-Furûk", False),
    ("", "el-Milel", False),
])
def test_eserin_kisa_adi(kisa, uzun, ayni):
    assert defter._ayni_ad(kisa, uzun) == defter._ayni_ad(uzun, kisa) == ayni


def test_soyadi_onde_yazilan_yazar_taninir():
    assert mukabele._ayni_kisi("Bağdâdî", "Bağdâdî, Abdülkāhir") and mukabele._ayni_kisi("Abdülkāhir el-Bağdâdî", "Bağdâdî, Abdülkāhir")
    assert not mukabele._ayni_kisi("Gaznevî", "Bağdâdî, Abdülkāhir")


# ---------------------------------------------------------------- yazılan yerin kaydı

@pytest.mark.parametrize("notu, beklenen", [
    ("Şehristânî, *el-Milel ve'n-nihal*, I, 12–13.", ""), ("Bk. *Milel*, I, 13.", ""), ("Şehristânî, *el-Milel*, 12.", ""),
    ("Şehristânî, *el-Milel*, I, 14.", "Şehristânî, *el-Milel*, I, 14 ([^a])"), ("*el-Milel*, II, 12.", "*el-Milel*, II, 12 ([^a])"),
    ("*el-Milel*, I, 13–15.", "*el-Milel*, I, 15 ([^a])"), ("*el-Milel*, I, 10–11, 13.", "*el-Milel*, I, 10–11 ([^a])"),  # aralığın iki ucu da sorulur
    ("*el-Milel*, I, 12; II, 12.", "*el-Milel*, II, 12 ([^a])"),
    ("Bağdâdî, *el-Milel*, I, 12.", "Bağdâdî, *el-Milel*, I, 12 ([^a])"), ("*el-Fark*, I, 12.", "*el-Fark*, I, 12 ([^a])"),
    ("Bağdâdî, *Usûlü'd-dîn*, s. 45.", ""), ("Bağdâdî, *Usûlü'd-dîn*, s. 258.", "Bağdâdî, *Usûlü'd-dîn*, s. 258 ([^a])"),  # Gaznevî'nin kitabındaki sayfa
    ("Hatîb, II, 217.", ""), ("Hatîb, II, 218.", "Hatîb, II, 218 ([^a])"), ("Sem'ânî, II, 217.", "Sem'ânî, II, 217 ([^a])"), ("Târîhu Bağdâd, II, 217.", ""),
    # Kaydı olmayan kaynak, aynı nottaki başka kaynağın kaydıyla kapanmaz
    ("*el-Fark*, I, 12; *el-Milel*, I, 12.", "*el-Fark*, I, 12 ([^a])"), ("Buhârî, nr. 8; Müslim, nr. 8.", "Buhârî, nr. 8 ([^a])"),
    ('Müslim, "Îmân", 1 (nr. 8).', ""), ('Müslim, "Îmân", 1 (nr. 9).', "Müslim, nr. 9 ([^a])"), ("Müslim, nr. 7–8.", "Müslim, nr. 7 ([^a])"),
    ('Müslim, "Zikir", 72.', ""), ('Müslim, "Zikir", 7.', 'Müslim, "Zikir", 7 ([^a])'), ('Buhârî, "Zikir", 72.', 'Buhârî, "Zikir", 72 ([^a])'),
    ('Müslim, "Îmân", 1; "Zikir", 5.', 'Müslim, "Zikir", 5 ([^a])'), ('Müslim, "Îmân", 1 (nr. 8); ayrıca nr. 8.', ""),
    ("Ahmed Cevdet, *Mecelle*, md. 60.", ""), ("Bu konuda *el-Milel*, *el-Fark* ve *Makālât* okunabilir.", ""),   # kaydın yazarı yok · yer yok
    ("*Mecelle*, md. 60.", ""), ("*Mecelle*, md. 6.", "*Mecelle*, md. 6 ([^a])"), ("*el-Milel*, IX s. 12.", "*el-Milel*, IX ([^a])"),
    ("Sayfası *el-Milel*'de: öncesi için I, 12; Bakara 2/255.", ""), ("Bk. s. 99.", "Bk., s. 99 ([^a])"),
    ("*el-Milel*, I, 12; ayrıca I, 13 ve I, 20.", "ayrıca, I, 20 ([^a])"),
])
def test_yazilan_yerin_kaydi(tmp_path, notu, beklenen):
    assert eksik(tmp_path, f"*el-Milel*'de geçer.[^a]\n\n[^a]: {notu}") == beklenen


def test_eksikler_eser_eser_toplanir(tmp_path):
    metin = ("Bir.[^a] İki.[^b]\n\n- Madde.[^c]\n- Madde.\n\n| Baş |\n|---|\n| Göz[^d] |\n\n"
             "[^a]: *el-Milel*, I, 1; Bağdâdî, *el-Fark*, s. 3.\n[^b]: a.g.e., s. 4.\n[^c]: *el-Milel*, I, 2, 5.\n[^d]: *el-Milel*, I, 12.\n")
    assert eksik(tmp_path, metin) == "*el-Milel*, I, 1 ([^a]), I, 2, I, 5 ([^c]); Bağdâdî, *el-Fark*, s. 3 ([^a]); a.g.e., s. 4 ([^b])"


@pytest.mark.parametrize("notu, beklenen", [("a.g.e., I, 13.", ""), ("a.g.e., I, 14.", "a.g.e., I, 14 ([^b])")])
def test_ayni_eser_onceki_nottan_bilinir(tmp_path, notu, beklenen):
    """Notlar tanımlandıkları değil, çağrıldıkları sırada okunur."""
    assert eksik(tmp_path, f"Bir.[^a] Yersiz.[^c] İki.[^b]\n\n[^b]: {notu}\n[^c]: Bu bahis ileride gelir.\n[^a]: *el-Milel*, I, 12.") == beklenen


@pytest.mark.parametrize("kunye", ["", "kaynak_yeri: kutu\n"])
def test_kutunun_kaynagi_sorulur(tmp_path, kunye):
    metin = f'::: soz Şehristânî | *el-Milel*, I, %s\n{SOZ}\n\n"Tercümesi."[^a]\n:::\n\n[^a]: *el-Milel*, I, 13.\n'
    assert eksik(tmp_path, metin % 12 + "\n" + metin.replace("^a", "^b") % 20, kunye=kunye) == f"*el-Milel*, I, 20 (satır {16 + bool(kunye)})"


def test_eserin_kendi_metni_ve_ayet_sorulmaz(tmp_path):
    """İki dilli kutunun kaynağı eserin kendisi, âyetinki Mushaf'tır; içlerindeki dipnot yine sorulur."""
    metin = f"::: paralel Bir | {SOZ} | *el-Milel*, II, 99\n{SOZ}\n\n---\n\nBir kitap.[^a]\n:::\n\n::: ayet 2:255\n:::\n\n[^a]: *el-Milel*, II, 98.\n"
    (tmp_path / ".onbellek").mkdir()
    (tmp_path / ".onbellek" / "ayetler.json").write_text('{"2:255": {"qpc": "كلمة"}}', encoding="utf-8")
    assert eksik(tmp_path, metin, kunye="meal: yok\n") == "*el-Milel*, II, 98 ([^a])"


def test_cagrilmayan_ve_arapca_not(tmp_path):
    metin = f"Bir.[^a]\n\n[^a]: *el-Milel*, I, 12.\n\n    {SOZ} ٢/٩٩\n[^b]: *el-Milel*, I, 90.\n"
    assert eksik(tmp_path, metin) == "*el-Milel*, I, 90 ([^b])"


def test_tanimi_olmayan_not_denetimi_durdurmaz(tmp_path):
    ek = {"okuma": ["[^b] dipnot çağrısı var ama '[^b]: …' tanımı yok"]}
    assert eksik(tmp_path, "Bir.[^a] İki.[^b]\n\n[^a]: *el-Milel*, I, 90.\n", **ek) == "*el-Milel*, I, 90 ([^a])"


def test_acilis_sayfasi_sorulmaz(tmp_path):
    """Açılış sayfası her kitapta aynıdır: hadislerinin kaynağı bu kitabın defterine yazılmaz."""
    (tmp_path / "acilis.md").write_text(f'::: hadis Müslim, "Îmân", 1 (nr. 9)\n{SOZ}\n\n"Tercümesi."\n:::\n', encoding="utf-8")
    assert eksik(tmp_path, "Bir.[^a]\n\n[^a]: *el-Milel*, I, 90.\n", kunye="acilis_sayfasi: evet\n") == "*el-Milel*, I, 90 ([^a])"


def test_siirdeki_not_beytinin_sirasindadir(tmp_path):
    metin = f"::: siir *el-Milel*, I, 90\n{SOZ}[^a] || {SOZ}\n:::\n\nBir.[^b]\n\n[^b]: a.g.e., I, 92.\n[^a]: *el-Milel*, I, 91.\n"
    assert eksik(tmp_path, metin) == "*el-Milel*, I, 91 ([^a]), I, 90 (satır 8); a.g.e., I, 92 ([^b])"


# ---------------------------------------------------------------- hangi defter

IZAH = "::: izah Neden?\nBöyledir (*el-Milel*, I, %s).\n:::\n\nBir.[^a]\n\n[^a]: *el-Milel*, I, 20.\n"


def test_yalniz_kok_defterli_kitapta_dipnot_sorulmaz(tmp_path):
    """Tercüme kitabında dipnotların çoğu mütercimin açıklamasıdır; defter izahlarındır."""
    kayitlar = [kayit("el-Milel", "I, 12"), kayit("el-Fark", "s. 3"), {"eser": "el-Fark"}, {"yer": "s. 4"}]
    assert denet(tmp_path, IZAH % 12, ana=kayitlar) == ([], [
        "kaynak-defteri.yaml: 3. kayıtta 'eser' ya da 'yer' yok", "kaynak-defteri.yaml: 4. kayıtta 'eser' ya da 'yer' yok",
        "kaynak-defteri.yaml: 'el-Fark, s. 3' kaydı izahlarda kullanılmıyor"])


def test_iki_defter_birlikte(tmp_path):
    """Dipnotun kaydı kök defterde de olabilir; izahın kaydı kök defterdedir. denetim/ altında kullanılmayan kayıt sorulmaz (Lügatçe'nin dayanağı)."""
    kayitlar = [kayit("el-Milel", "I, 12"), kayit("el-Milel", "I, 20")]
    assert denet(tmp_path, IZAH % 12 + IZAH.replace("^a", "^b") % 14, yan=[kayit("el-Misbâh", "s. 7")], ana=kayitlar) == (
        ["satır 16 (izah: Neden?): '(*el-Milel*, I, 14)' atfı kaynak defterinde yok"],   # bir kez, kök defterde sorulur
        ["kaynak-defteri.yaml: 'el-Milel, I, 20' kaydı izahlarda kullanılmıyor"])


def test_kok_defter_yoksa_izahin_atfi_da_dipnot_defterinde_sorulur(tmp_path):
    assert eksik(tmp_path, IZAH % 14, yan=[kayit("el-Milel", "I, 12"), kayit("el-Milel", "I, 20")]) == "*el-Milel*, I, 14 (satır 9)"


def test_defter_hic_yoksa(tmp_path):
    ((uyari,), hatalar) = denet(tmp_path, IZAH % 14)[::-1]
    assert not hatalar and uyari.startswith("izahlarda 1 atıf var ama kaynak defteri (kaynak-defteri.yaml) yok")


def test_defter_ve_izah_yoksa_susulur(tmp_path):
    assert denet(tmp_path, "Bir.[^a]\n\n[^a]: *el-Milel*, I, 20.\n") == ([], [])


EKSIK = "denetim/kaynak-defteri.yaml: kitapta yazılan şu 1 kaynağın kaydı yok"


@pytest.mark.parametrize("yazi, bulgular", [
    ("kayitlar: []\n", [EKSIK]), ("", [EKSIK]),                                                                         # boş defter defterdir
    ("kayitlar: [\n", ["denetim/kaynak-defteri.yaml okunamadı"]), ("kayitlar: 5\n", ["denetim/kaynak-defteri.yaml okunamadı: 'kayitlar' liste değil"]),
    ("- düz yazı\n- {eser: el-Milel, yer: 'I, 1', link: x, alinti: x}\n", ["denetim/kaynak-defteri.yaml: 1. kayıt okunamadı", EKSIK]),   # öbür kayıtlar okunur
])
def test_bos_ve_okunamayan_defter(tmp_path, yazi, bulgular):
    hatalar, uyarilar = denet(tmp_path, "Bir.[^a]\n\n[^a]: *el-Milel*, I, 20.\n", yan=yazi)
    assert not hatalar and [any(u.startswith(b) for b in bulgular) for u in uyarilar] == [True] * len(bulgular), uyarilar


# ---------------------------------------------------------------- kayıt tam mı, söz kimin?

def test_kaydin_eksikleri(tmp_path):
    kayitlar = [kayit("el-Milel", "I, 1", link=""), kayit("el-Milel", "I, 2", alinti=None), {"eser": "el-Milel", "soyleyen": "Hiç Anılmayan"},
                {"yer": "I, 5", "yazar": "Hatîb", "soyleyen": "Hiç Anılmayan"}, kayit("Târîhu Bağdâd", "I, 5", "Hatîb"),
                kayit("el-Milel", "I, 3", alinti="وقال بعضهم"), kayit("el-Milel", "I, 4", alinti="وقال بعضهم", nakil="yok"),
                kayit("el-Milel", "I, 6", alinti="وقال بعضهم", soyleyen="Birisi")]
    assert denet(tmp_path, "Birisi der.[^a]\n\n[^a]: *el-Milel*, I, 1–4, 6; Hatîb, I, 5.\n", yan=kayitlar) == ([], [
        "denetim/kaynak-defteri.yaml: el-Milel, I, 1: link yok",
        "denetim/kaynak-defteri.yaml: el-Milel, I, 2: dayanılan Arapça cümle (alinti) yok",
        "denetim/kaynak-defteri.yaml: 3. kayıtta 'eser' ya da 'yer' yok", "denetim/kaynak-defteri.yaml: 4. kayıtta 'eser' ya da 'yer' yok",
        "nakil olabilir: el-Milel, I, 3: alıntıda «وقال» geçiyor. Söz eserin yazarının değilse asıl söyleyeni 'soyleyen:' ile yazın ve "
        "kitapta ona nispet edin; yazarınsa 'nakil: yok' yazın"])


@pytest.mark.parametrize("metin, soyleyen, gecmeyen", [
    ("Şâfiî böyle der.[^a]", "Şâfiî", []), ("İmam Şâfiî'ye göre öyledir.[^a]", "Muhammed b. İdrîs eş-Şâfiî", []),   # son adı yeter
    ("Şehristânî böyle der.[^a]", "Şâfiî", ["Şâfiî"]), ("Müslümanlar böyle der.[^a]", "Müslim", ["Müslim"]),
    ("Bu bahis uzundur. Şâfiî şöyle der:\n\nÖyledir.[^a]", "Şâfiî", ["Şâfiî"]),                                     # ad, sözün paragrafında geçmeli
    ("Bu bahis uzundur.[^a]", "Kādî Abdülcebbâr", []),                                                              # notun kendisinde geçiyor
    ("İki imam böyle der.[^a]", "iki imam (Ebû Yûsuf ve Muhammed)", []), ("Muhammed böyle der.[^a]", "iki imam (Ebû Yûsuf ve Muhammed)", ["iki imam"]),
    ("Mâlik böyle der.[^a]", "Mâlik; İbnü'l-Kāsım", ["İbnü'l-Kāsım"]), ("Mâlik böyle der.[^a]", ["Mâlik", "Sahnûn"], ["Sahnûn"]),
    ("Şehristânî böyle der.[^a]", "Ebü'l-Feth eş-Şehristânî", ["Ebü'l-Feth eş-Şehristânî"]),                        # yazarın adı, adaşınınki sanılmaz
    ("Ebü'l-Feth eş-Şehristânî böyle der.[^a]", "Ebü'l-Feth eş-Şehristânî", []),
    ("| Âlim | Söz |\n|---|---|\n| Mâlik | Öyledir.[^a] |\n| Şâfiî | Değildir. |", "Şâfiî", ["Şâfiî"]),              # öbür satırdaki ad yetmez
    ("- Mâlik: öyledir.[^a]\n- Şâfiî: değildir.", "Şâfiî", ["Şâfiî"]),
    ("| Âlim | Söz |\n|---|---|\n| Şâfiî | Öyledir.[^a] |", "Şâfiî", []), ("- Şâfiî: öyledir.[^a]\n- Mâlik: değildir.", "Şâfiî", []),
    ("Şâfiî böyle der.[^b] Ahmed başkasını söyler.\n\nBaşka bir söz.[^a]\n\n[^b]: *el-Milel*, I, 12.", "Şâfiî", []),   # sayfa iki kez anılmış, birinde geçiyor
])
def test_soz_soyleyenine_nispet_edilir(tmp_path, metin, soyleyen, gecmeyen):
    kayitlar = [kayit("el-Milel", "I, 11–12", "Şehristânî", soyleyen=soyleyen), kayit("el-Milel", "II, 12", "Şehristânî", soyleyen="Hiç Anılmayan")]
    nerede = "[^b], [^a]" if "[^b]" in metin and gecmeyen else "[^a]"
    assert denet(tmp_path, f"{metin}\n\n[^a]: *el-Milel*, I, 12; Kādî Abdülcebbâr'dan.\n", yan=kayitlar) == ([], [
        f"denetim/kaynak-defteri.yaml: 'el-Milel, I, 11–12' sözünün söyleyeni {ad} diye kayıtlı, fakat anıldığı yerde ({nerede}) bu ad geçmiyor: "
        "söz yanlış kişiye nispet edilmiş olabilir" for ad in gecmeyen])


@pytest.mark.parametrize("soyleyen, gecmeyen", [
    ("Şâfiî", []), ("Şâfiî (ö. 204/820)", []), ("İmam Şâfiî", ["İmam Şâfiî"]), ("Şâfiî; Mâlik", ["Mâlik"]), (["Mâlik", "Şâfiî"], ["Mâlik"]), ("", []),
])
def test_izahtaki_sozun_soyleyeni(tmp_path, soyleyen, gecmeyen):
    """Kök defterde ad, izahın paragrafında yazıldığı gibi geçer."""
    metin = "::: izah Neden?\nŞâfiî böyle der (*el-Milel*, I, 12).\n\nMâlik başka söyler.\n:::\n"
    assert denet(tmp_path, metin, ana=[kayit("el-Milel", "I, 12", soyleyen=soyleyen)]) == ([], [
        f"satır 9 (izah: Neden?): defterde 'el-Milel, I, 12' sözünün söyleyeni {ad} diye kayıtlı, fakat paragrafta bu ad geçmiyor: "
        "söz yanlış kişiye nispet edilmiş olabilir" for ad in gecmeyen])


KUTU = f'::: soz %s | *el-Milel*, I, %s\n{SOZ}\n\n"Tercümesi."\n:::\n\n'


@pytest.mark.parametrize("metin, yeri", [
    ("Şâfiî şöyle der:\n\n" + KUTU % ("Birisi", 12), ""), ("Başkası şöyle der:\n\n" + KUTU % ("Şâfiî", 12), ""),
    ("Başkası şöyle der:\n\n" + KUTU % ("Birisi", 12), "satır 10"),
    ("Şâfiî iki söz söyler:\n\n" + KUTU % ("Birincisi", 9) + KUTU % ("İkincisi", 12), ""),                          # iki kutuyu bir paragraf tanıtır
    ("Şâfiî başka söyler.\n\n## Yeni konu\n\n" + KUTU % ("Birisi", 12), "satır 12"),                                 # önceki konunun paragrafı tanıtmaz
    ((KUTU % ("Birisi", 9)).replace('"Tercümesi."', '"Şâfiî böyle der."[^a]') + "[^a]: *el-Milel*, I, 12.\n", ""),
    ((KUTU % ("Birisi", 9)).replace('"Tercümesi."', '"Birisi böyle der."[^a]') + "[^a]: *el-Milel*, I, 12.\n", "[^a]"),
])
def test_kutudaki_sozun_soyleyeni(tmp_path, metin, yeri):
    """Ad kutuda ya da onu tanıtan paragrafta geçer."""
    uyarilar = denet(tmp_path, metin, yan=[kayit("el-Milel", "I, 12", "Şehristânî", soyleyen="Şâfiî"), kayit("el-Milel", "I, 9", "Şehristânî")])[1]
    assert len(uyarilar) == bool(yeri) and all(f"anıldığı yerde ({yeri}) bu ad geçmiyor" in u for u in uyarilar), uyarilar


@pytest.mark.parametrize("notu, sorulan", [('Müslim, "Zikir", 72.', ""), ('Müslim, "Îmân", 1.', "Îmân, 1 (nr. 8)"), ("Müslim, nr. 8.", "Îmân, 1 (nr. 8)")])
def test_soyleyeni_sorulan_hadis(tmp_path, notu, sorulan):
    """Hadisin kaydı numarasından, numarası yazılmamışsa babından bulunur: aynı kitaptaki öbür hadisin söyleyeni sorulmaz."""
    kayitlar = [kayit("el-Câmiu's-sahîh", "Zikir, 72", "Müslim", soyleyen="Ebû Hüreyre"), kayit("el-Câmiu's-sahîh", "Îmân, 1 (nr. 8)", "Müslim", soyleyen="Ömer")]
    uyarilar = denet(tmp_path, f"Ebû Hüreyre rivayet eder.[^a]\n\n[^a]: {notu}\n", yan=kayitlar)[1]
    assert len(uyarilar) == bool(sorulan) and all(f"'el-Câmiu's-sahîh, {sorulan}' sözünün söyleyeni Ömer" in u for u in uyarilar), uyarilar
