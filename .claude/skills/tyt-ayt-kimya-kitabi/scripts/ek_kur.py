#!/usr/bin/env python3
"""ek_kur.py: ünitenin şablonuna ek sayfaları yerleştirir: Talim, 3B sayfası, mini sınav, gerekirse Notlar, istenirse çark yaprağı.

  python3 ek_kur.py <ünite klasörü> [--cark] [--yok talim,3b,mini] [--kod 10.1.2]
  python3 ek_kur.py /tmp/kimya/kitap/9-sinif-yerel/04-periyodik-tablo

--cark   kitabın SON ünitesinde: kesilen çark yaprağı da girer (iki sayfa, ünitenin en sonu)
--yok    istenmeyen ekler
--kod    mini sınavdaki Sınav Radarı kutusunun konu kodu (liste: radar.py); hazır 9/10 ünitelerinde kendiliğinden yazılır

Yaptığı: sayfaları sırasına koyar (sağa ya da sola düşmesi gerekenleri de), kur.py ve dogrula.py dosyalarına satırlarını yazar, talim.json,
uc_sayfa.json ve mini_sinav.json dosyalarını ÖRNEK sorularla açar. Ünite hemen kurulur ve görünür. Örnekler "taslak" işaretlidir: kendi
soruların yazılıp işaret silinene kadar denetim HATA verir. Ünitenin kendi sayfası, sorusu ve numarası değişmez. Var olan json dosyasına
dokunmaz; ikinci kez çalıştırınca durur. Gerekçeler ve sonraki adımlar: references/uniteye-ekleme.md
"""
import argparse
import copy
import glob
import json
import os
import re
import shutil
import sys

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(SKILL, "kitap-eki"))
import radar  # noqa: E402

# hazır ünitelerde mini sınavın radar kodu (gaz yasaları ve çözünürlük 11. sınıf konusudur: kutu AYT'yi sayar)
KOD = {"9-sinif-yerel/01": "9.1", "9-sinif-yerel/02": "9.1.4", "9-sinif-yerel/03": "9.2.1+9.2.2", "9-sinif-yerel/04": "9.2.3", "9-sinif-yerel/05": "9.2.3",
       "10-sinif-yerel/01": "10.1.3+10.3.2", "10-sinif-yerel/02": "10.1.2", "10-sinif-yerel/03": "10.1.4", "10-sinif-yerel/04": "11.2",
       "10-sinif-yerel/05": "10.2.1", "10-sinif-yerel/06": "10.2.1"}
BOLUM = re.compile(r'<section class="sayfa s(\d+)\b.*?</section>', re.S)


def dur(ileti):
    raise SystemExit("HATA: " + ileti)


def oku(yol):
    with open(yol, encoding="utf-8") as fp:
        return fp.read()


def sozluk(kur, ad, kalip):
    """kur.py'deki SAYFA (çubuk yüzdesi) ya da SIMDI (ilerleme noktası) sözlüğü."""
    m = re.search(rf"^{ad} = \{{(.*?)\}}", kur, re.M | re.S)
    o = {int(a): int(b) for a, b in re.findall(kalip, m.group(1), re.M)} if m else {}
    return o or dur(f"kur.py içindeki {ad} sözlüğü okunamadı")


class Ekle:
    def __init__(self, klasor, istek, kod):
        self.k = os.path.abspath(klasor)
        r = self.r = os.path.join(self.k, "uretec")
        if not os.path.exists(f"{r}/sablon.html"):
            dur(f"{r}/sablon.html yok; ünite klasörünü ver")
        self.sab, self.kur, self.dog, self.meta = oku(f"{r}/sablon.html"), oku(f"{r}/kur.py"), oku(f"{r}/dogrula.py"), json.loads(oku(f"{r}/meta.json"))
        if "sayfa_duzeni.bagla" in self.kur or "talim.bagla" in self.kur:
            dur("bu ünitede ek sayfalar zaten kurulu (kur.py). Sayfa eklemek için: references/uniteye-ekleme.md, “Elle eklemek”")
        # hazır ünitede üst şerit satırı, 9/03'te radar da var: bagla(u) satırları ikisini de kurar, eskileri çıkar (iki kez kurulmasın)
        self.kur = re.sub(r"^(?:import (?:sayfa_duzeni|radar)|sayfa_duzeni\.serit\(u\)|radar\.bagla\(u\))(?: .*)?\n", "", self.kur, flags=re.M)
        self.dog = re.sub(r'^(?:import radar(?: .*)?|print\("— Sınav Radarı"\)|radar\.denetle\(\w+\))\n', "", self.dog, flags=re.M)
        self.bolum = {int(m.group(1)): m.group(0) for m in BOLUM.finditer(self.sab)}
        self.sira, self.son = list(self.bolum), list(self.bolum)[-1]              # ünitenin kendi sayfaları, şablondaki sırayla
        self.cubuk, self.nokta = sozluk(self.kur, "SAYFA", r"^\s*(\d+): \(.*?, (\d+)\),?\s*$"), sozluk(self.kur, "SIMDI", r"(\d+): (-?\d+)")
        eksik = [n for n in self.sira if n not in self.cubuk]
        if eksik:
            dur(f"kur.py SAYFA sözlüğünde bu sayfalar yok: {eksik}; ünitenin bütün sayfaları yazılmış olmalı")
        self.duraklar, self.not_ = self.meta["duraklar"], []
        if "kose-on" in self.sab and {"talim", "3b"} & istek:                       # 9/03: sağ sayfaları dolu, 3B'si var
            istek -= {"talim", "3b"}
            self.not_.append("sağ sayfalarda katlanan köşe ve 3B zaten var: Talim araya sayfa olarak girmez, yarım sayfa düzeniyle konur (bes-yenilik.md)")
        self.istek, self.kod = istek, kod or next((v for a, v in KOD.items() if f"/{a}-" in self.k.replace(os.sep, "/")), "")
        self.sinif = str(self.meta["sinif"])
        if "{{muhur|" in self.sab and "U.muhur(" not in self.kur and "van gölü" not in str(self.meta.get("rota", "")).lower():   # 9/05 ve 10/05'te unutulmuştu
            self.not_.append("mühürlerin altında “VAN GÖLÜ TURU” yazacak: bu yolun adını kur.py'ye yaz (uniteye-ekleme.md, Yeni 9 ya da 10. sınıf ünitesi)")
        if self.kod:                                                             # yanlış kod dosyalar yazılmadan söylenir
            try:
                soran = radar.sinav(radar.kodlar(self.kod)[0])
            except (KeyError, ValueError) as e:
                dur(str(e.args[0]))
            if self.sinif in ("TYT", "AYT") and soran != self.sinif:
                dur(f"--kod {self.kod} bir {soran} konusu; bu ünite {self.sinif}")
        if self.sinif in ("TYT", "AYT") and "talim" in istek:
            self.not_.append("Talim bonus kuruldu. 50 akçe verecekse talim.json'da \"akce\" alanlarını yaz ve durağın anlatım sayfasından 50 akçe düş (uniteye-ekleme.md, Akçe)")
        self.yeni, self.ek, self.kunye, self.json = max(self.bolum), {}, {}, {}     # ek: hangi sayfadan sonra → yeni kimlikler
        self.ornek = json.loads(oku(os.path.join(SKILL, "assets", "ek-ornek.json")))

    # ---- sayfa sırası
    def dizi(self):
        return [m for n in self.sira for m in [n] + self.ek.get(n, [])]

    def koy(self, ic, yer, konu, sonra=None, cls="", hud="hud"):
        """Yeni sayfa: kimliği son numaradan sonraki, yeri `sonra` kimlikli sayfanın arkası (yoksa ünitenin sonu)."""
        self.yeni += 1
        n, sonra = self.yeni, sonra or self.sira[-1]
        self.ek.setdefault(sonra, []).append(n)
        self.bolum[n] = f'<section class="sayfa s{n}{cls}">{{{{zemin}}}}{{{{{hud}|{n}}}}}{{{{cini}}}}{ic.replace("@", str(n))}{{{{alt|{n}}}}}</section>'
        arda = self.sira[self.sira.index(sonra) + 1:]
        self.kunye[n] = (yer, konu, self.cubuk[arda[0]] if arda else 100, self.nokta.get(sonra, -1) if arda else max(self.nokta.values()))
        return n

    def notlar(self):
        self.koy("{{notlar}}", "Defter · <b>Notlar</b>", "Notlar", cls=" notlar-sayfa")

    def kat_saga(self):
        """Kat sayfası (Katla) tek numarada kalsın: araya giren sayfalar onu sola kaydırdıysa akçesiz bonus sayfa ünitenin sonuna alınır."""
        kat = next((n for n in self.sira if re.search(r"\{\{alt\|\d+\|kat\}\}", self.bolum[n])), None)
        if not kat or (self.dizi().index(kat) + 1) % 2:
            return
        bonus = re.search(r"SAYFA (\d+) · BONUS", self.sab)
        if not bonus or int(bonus.group(1)) not in self.sira[:self.sira.index(kat)]:
            self.not_.append(f"kat sayfası (s{kat}) sol sayfaya düştü: önüne ya da önünden tek bir sayfa al")
            return
        n = int(bonus.group(1))
        self.sira.remove(n)
        self.sira.append(n)
        ad = re.search(rf"^\s*{n}: \((.*), \d+\),?\s*$", self.kur, re.M).group(1)
        self.tasinan = (n, ad)
        self.not_.append(f"“Bir bakışta” bonus sayfası (s{n}) ünitenin sonuna taşındı: Katla sayfası sağda kalsın")

    def sayfalar(self):
        self.tasinan = None
        if "talim" in self.istek:
            self.json["talim.json"] = {}
            for d in self.duraklar:
                n = self.koy("{{talim|@}}", f'{d["no"]}. durak · <b>{d["yer"]}</b>', f'{d["no"]}. durak · Talim', sonra=d["sayfa"])
                bas = re.search(r"<h1>(.*?)</h1>", self.bolum[d["sayfa"]], re.S)
                v = {**copy.deepcopy(self.ornek["talim"]), "ust": f'{d["no"]}. durak · {d["yer"]} · talim', "rozet": str(d["no"]), "anlatim": d["sayfa"],
                     "donus": [{"sorular": list(range(1, 9)), "baslik": re.sub(r"<[^>]+>|\{\{[^}]*\}\}", "", bas.group(1)).strip() if bas else d["yer"]}]}
                self.json["talim.json"][str(n)] = v
        self.kat_saga()
        if "3b" in self.istek:
            n = self.koy("{{uc-sayfa|@}}", "Bonus · <b>3B</b>", "3B sayfası · gözlüğünü tak", cls=" uc-sayfa")
            self.json["uc_sayfa.json"] = {str(n): copy.deepcopy(self.ornek["uc_sayfa"])}
        if "mini" in self.istek:
            if len(self.dizi()) % 2 == 0:                                         # sol sayfada başlasın, karşılıklı iki sayfa olsun
                self.notlar()
            pay = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13]] if self.sinif == "AYT" else [[1, 2, 3, 4], [5, 6, 7]]
            no = [self.koy("{{mini-sinav|@}}", f"<b>Mini sınav</b> · {i}/{len(pay)}", f"Mini sınav · {p[0]}–{p[-1]}" if len(p) > 1 else f"Mini sınav · {p[0]}")
                  for i, p in enumerate(pay, 1)]
            v = copy.deepcopy(self.ornek["mini_sinav"])
            v.update({"kod": self.kod} if self.kod else {}, sayfalar={str(n): p for n, p in zip(no, pay)},
                     sorular=[{"durak": self.duraklar[i % len(self.duraklar)]["no"], **copy.deepcopy(v["sorular"][i % 7])} for i in range(pay[-1][-1])])
            self.json["mini_sinav.json"] = v
            if not self.kod:
                self.not_.append("mini sınavda radar kutusu yok: konunun kodunu bul (python3 radar.py), mini_sinav.json'a \"kod\" yaz")
        if "cark" in self.istek:
            if len(self.dizi()) % 2:                                              # ön yüz sağ sayfada
                self.notlar()
            for yuz, ad in (("on", "ön yüz"), ("arka", "arka yüz")):
                self.koy(f"{{{{cark-{yuz}}}}}", f"Usturlap Çarkı · <b>{ad}</b>", f"Çark · {ad}", cls=" cark-sayfa", hud="cark-hud")

    # ---- dosyalar
    def sablon(self):
        s = self.sab
        if self.tasinan:                                                         # bonus sayfayı (varsa başındaki yorumla) sona al
            n = self.tasinan[0]
            m = re.search(rf'(?:<!-- =+ SAYFA {n} · BONUS.*?-->\s*)?' + re.escape(self.bolum[n]) + r"\n?", s, re.S)
            s = s[:m.start()] + s[m.end():]
            s = s.replace(self.bolum[self.son], self.bolum[self.son] + "\n\n" + m.group(0).rstrip(), 1)
        for n, yeni in self.ek.items():
            s = s.replace(self.bolum[n], self.bolum[n] + "\n\n<!-- ek sayfa -->\n" + "\n".join(self.bolum[m] for m in yeni), 1)
        i = self.istek
        stil = "".join(f"{{{{{x}-stil}}}}" for x, var in (("talim", "talim" in i), ("uc", "3b" in i), ("radar", True), ("mini", "mini" in i), ("cark", "cark" in i),
                                                          ("notlar", "notlar-sayfa" in s)) if var)
        stil = "".join(x for x in re.findall(r"\{\{[^}]*\}\}", stil) if x not in s.split("</head>", 1)[0])       # 9/03'te radar stili zaten var
        return s.replace("</head>", stil + "\n</head>", 1)

    def kurucu(self):
        satir = "u = KO.Unite(__file__, SAYFA, SIMDI)"
        if self.kur.count(satir) != 1:
            dur(f"kur.py içinde “{satir}” satırı bulunamadı; elle ekle (references/uniteye-ekleme.md)")
        ek = "\n".join(f"    {n}: ({json.dumps(y, ensure_ascii=False)}, {json.dumps(k, ensure_ascii=False)}, {c})," for n, (y, k, c, _) in self.kunye.items())
        nokta = {n: p for n, (_, _, _, p) in self.kunye.items()}
        if self.tasinan:
            ek += f"\n    {self.tasinan[0]}: ({self.tasinan[1]}, 100),                    # ünitenin sonuna taşındı"
            nokta[self.tasinan[0]] = max(self.nokta.values())
        ust = ("# Ek sayfalar (ek_kur.py). Numara KİMLİKTİR, basılan numara şablondaki sıradan gelir. Çubuk %: ardından gelen sayfanınki.\n"
               f"SAYFA.update({{\n{ek}\n}})\nSIMDI.update({{{', '.join(f'{n}: {p}' for n, p in nokta.items())}}})\n\n")
        mod = self.moduller()
        bag = f"\nimport {', '.join(mod)}  # noqa: E402\n" + "".join(
            f"{x}.bagla(u)" + ("                      # hep ilk: basılan numaraları sıraya bağlar, uzun yer adını üst şeride sığdırır" if x == "sayfa_duzeni" else "") + "\n" for x in mod)
        return self.kur.replace(satir, ust + satir + bag)

    def moduller(self):
        i = self.istek                                                           # radar, mini sınavdan önce: ilk sayfadaki kutu oradan gelir
        return ["sayfa_duzeni"] + ["talim"] * ("talim" in i) + ["uc_sayfa"] * ("3b" in i) + ["radar"] + ["mini_sinav"] * ("mini" in i) + ["cark"] * ("cark" in i)

    def dogrulayici(self):
        d = self.dog.replace("sayfa_oku(__file__)", "sayfa_duzeni.eksiz(sayfa_oku(__file__))")
        d = re.sub(r"(SABLON = )((?:open\([^\n]*?\)|fp)\.read\(\))", r"\1sayfa_duzeni.eksiz(\2)", d)
        if "HTML = os.path.join" in d:                                          # 10/02 unite.html'i kendisi açar
            d = re.sub(r"html = (open\(HTML[^\n]*?\)\.read\(\)|\w+\.read\(\))", r"html = sayfa_duzeni.eksiz(\1)", d)
        eski = '"sürpriz: s.4" in duz and "s.14" in duz and all(f"s.{n}" in duz for n in range(2, 7))'       # 9/04: numarayı elle yazan tek satır
        if eski in d:
            d = d.replace(eski, 'f"sürpriz: s.{B[4]}" in duz and f"s.{B[14]}" in duz and all(f"s.{B[n]}" in duz for n in range(2, 7))')
            d = d.replace('    kontrol("s.{{sayfa}} göndermeleri', '    B = sayfa_duzeni.basili(sayfa_oku(__file__))                  # {kimlik: basılan numara}\n    kontrol("s.{{sayfa}} göndermeleri', 1)
        m = re.search(r"^(?:from dogrula_ortak|import dogrula_ortak).*$", d, re.M)
        if not m or "D.sonuc()" not in d:
            dur("dogrula.py içinde dogrula_ortak ya da D.sonuc() satırı bulunamadı; elle ekle (references/uniteye-ekleme.md)")
        d = d[:m.start()] + "import sayfa_duzeni  # noqa: E402\n" + d[m.start():]
        mod = self.moduller()
        blok = (f"# ---- ek sayfalar (ek_kur.py)\nimport {', '.join(mod[1:])}  # noqa: E402\nfrom dogrula_ortak import sayfa_oku as _tam  # noqa: E402\nek_html = _tam(__file__)\n" +
                "".join(f"{x}.denetle({'__file__, ' if x in ('talim', 'uc_sayfa', 'mini_sinav') else ''}ek_html)\n" for x in mod))
        j = d.rindex("D.sonuc()")
        return d[:j] + blok + d[j:]

    def yaz(self):
        var = [a for a in self.json if os.path.exists(f"{self.r}/{a}")]
        if var:
            dur(f"uretec/ içinde zaten var: {', '.join(var)}; dosyayı başka yere al ya da o eki --yok ile çıkar")
        dosya = {"sablon.html": self.sablon(), "kur.py": self.kurucu(), "dogrula.py": self.dogrulayici()}
        dosya.update({a: json.dumps(v, ensure_ascii=False, indent=1) + "\n" for a, v in self.json.items()})
        ortak = self.k
        while ortak != os.path.dirname(ortak) and not os.path.isdir(f"{ortak}/yerel-ortak"):
            ortak = os.path.dirname(ortak)
        for y in glob.glob(f"{SKILL}/kitap-eki/*.*"):
            shutil.copy(y, f"{ortak}/yerel-ortak/")
        for a, t in dosya.items():
            with open(f"{self.r}/{a}", "w", encoding="utf-8") as fp:
                fp.write(t)

    def ozet(self):
        d = self.dizi()
        print(f"{os.path.basename(self.k)}: {len(self.sira)} sayfa → {len(d)} sayfa")
        for i, n in enumerate(d, 1):
            if n in self.kunye:
                print(f"  basılan {i:>2} · s{n} · {self.kunye[n][1]}")
        for x in self.not_:
            print("  NOT: " + x)
        if self.json:
            print(f"Şimdi: uretec/ içinde {', '.join(self.json)} sorularını, başlıklarını ve ipuçlarını yaz, \"taslak\" satırlarını sil (bes-yenilik.md).")
        print(f"Kur ve denetle: bash {SKILL}/scripts/nushalar.sh {self.k}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("unite")
    p.add_argument("--cark", action="store_true")
    p.add_argument("--yok", default="")
    p.add_argument("--kod", default="")
    a = p.parse_args()
    yok = {x.strip() for x in a.yok.split(",") if x.strip()}
    if yok - {"talim", "3b", "mini"}:
        dur(f"--yok yalnız talim, 3b ve mini alır: {yok}")
    e = Ekle(a.unite, ({"talim", "3b", "mini"} - yok) | ({"cark"} if a.cark else set()), a.kod)
    e.sayfalar()
    e.yaz()
    e.ozet()
