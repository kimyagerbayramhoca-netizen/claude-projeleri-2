"""Mini sınav: ünite sonunda süreli deneme (ORTAK EK; bütün kitaplar: 9, 10, TYT, AYT).

Gerçek sınavdaki kimya testi kadar soru, onun kadar süre: 9, 10 ve TYT'de 7 soru 10 dakika, AYT'de 13 soru 30 dakika
(2026-YKS kılavuzu: TYT 165 dakika 120 soru; AYT 180 dakika, sayısal aday 80 soru). Sorular ünitenin bütün duraklarına dağılır.
Son sayfada işaretleme kutuları, net hesabı, "yanlışın hangi duraktan" tablosu ve ters yazılı anahtar durur.

Sorular ünitenin uretec/mini_sinav.json dosyasındadır ve TEK KAYNAKTIR: sayfa, işaretleme kutusu, anahtar, durak tablosu,
öğretmen nüshası ve denetim aynı veriden çıkar.

Kurulum (ünitenin uretec/kur.py dosyası):
    import radar, mini_sinav
    radar.bagla(u); mini_sinav.bagla(u)          # radar önce: ilk sayfadaki Sınav Radarı kutusu oradan gelir

Şablon (uretec/sablon.html), karşılıklı iki sayfa (sol çift, sağ tek):
    <head> … {{radar-stil}}{{mini-stil}} … </head>
    <section class="sayfa s14">{{zemin}}{{hud|14}}{{cini}}{{mini-sinav|14}}{{alt|14}}</section>
    <section class="sayfa s15">{{zemin}}{{hud|15}}{{cini}}{{mini-sinav|15}}{{alt|15}}</section>
  AYT'de 13 soru üç ya da dört sayfaya bölünür ("sayfalar"); anahtar son sayfadadır.

Denetim (uretec/dogrula.py):
    import mini_sinav
    mini_sinav.denetle(__file__, html)
Yerleşim: node yerel-ortak/ek_olc.js unite.html

mini_sinav.json: {
  "ust": "Van Gölü Turu · ünite sonu", "baslik": "Yedi soruda <em>Mol Kavramı</em>",
  "kod": "10.1",                               radar kodu: 9 ve 10. sınıfta konu (10.1), 2028 kitaplarında ünite (T9, A6); hazır ünitelerinkini ek_kur.py yazar
  "ipucu": "Önce <b>mole</b> git …",           radar kutusundaki cümle (sıklık sözü yazılmaz)
  "pamuk": "…",                                isteğe bağlı: ilk sayfadaki konuşma balonu
  "sayfalar": {"14": [1, 2, 3, 4], "15": [5, 6, 7]},          sayfa kimlikleri, basıldıkları sırayla
  "defter": 4,                                 isteğe bağlı: son sayfada tek soru kalınca (AYT) boşluğu "Yanlış defterim" tablosu doldurur; satır sayısı
  "sorular": [{"durak": 1, "soru", "siklar", "cozum": "0,1 · 6 = 0,6 mol O; 0,6 ÷ 2 = 0,3 mol", …} …]}
  Soru alanları talim.py'deki "test" türüyle aynıdır (sablon, soru, resim, yargilar, siklar, neden, hesap, dayanak, sanki, sec, dizilis).
  Fazladan: durak (yanlış yapan nereye dönecek; numara meta.json'daki durak), cozum (anahtarda yazan tek satırlık çözüm).
  Gereken sabitler sınavdaki gibi sorunun içinde, ayraçta yazar: (H = 1, C = 12, O = 16 g/mol).
"""
import json
import math
import os
import re

import sayfa_duzeni as SD
import talim as TL

KURAL = {"9": ("TYT", 7, 10), "10": ("TYT", 7, 10), "TYT": ("TYT", 7, 10), "AYT": ("AYT", 13, 30)}   # kitap: (sınav, soru, dakika)
HARF = "ABCDE"


# ------------------------------------------------------------------ veri
def oku(uretec):
    with open(os.path.join(uretec, "mini_sinav.json"), encoding="utf-8") as fp:
        v = json.load(fp)
    for i, s in enumerate(v["sorular"], 1):
        s["no"], s["tur"], s["basamak"] = i, "test", "usta"
    v["sayfalar"] = {int(k): x for k, x in v["sayfalar"].items()}
    return v


def kural(kitap):
    k = str(kitap)
    if k not in KURAL:
        raise KeyError(f"mini sınav için kitap adı bilinmiyor: {k} ({', '.join(KURAL)})")
    return KURAL[k]


def net_araligi(n):
    """Netin yorumu: (hazır sınırı, dönüş sınırı). 7 soruda 6 ve 3, 13 soruda 11 ve 6."""
    return round(n * .85), round(n * .45)


def durak_tablosu(v, duraklar):
    """[(durak, [soru numaraları])] meta.json sırasıyla; sorusu olmayan durak boş liste."""
    return [(d, [s["no"] for s in v["sorular"] if s["durak"] == d["no"]]) for d in duraklar]


# ------------------------------------------------------------------ parçalar
def _saat(dk):
    """Süreölçer: kadranda dakika sayısı."""
    cizgi = "".join(f'<path d="M50 {19 if i % 3 else 17} V{24 if i % 3 else 27}" transform="rotate({i * 30} 50 56)"/>' for i in range(12))
    return ('<svg class="ms-saat" viewBox="0 0 100 100"><g stroke="var(--obs)" stroke-width="3.4" stroke-linejoin="round">'
            '<rect x="42" y="3" width="16" height="9" rx="2.5" fill="var(--keh)"/><path d="M50 12 V17" fill="none"/>'
            '<path d="M80 20 L87 27" stroke-width="6" stroke-linecap="round" fill="none"/><circle cx="50" cy="56" r="39.5" fill="#fff"/></g>'
            f'<g stroke="var(--obs-2)" stroke-width="2.2" stroke-linecap="round">{cizgi}</g>'
            f'<text x="50" y="66" text-anchor="middle" font-family="\'Baloo Bhaijaan 2\'" font-weight="800" font-size="33" fill="var(--mer-k)">{dk}</text>'
            '<text x="50" y="79" text-anchor="middle" font-family="Nunito" font-weight="900" font-size="11" fill="var(--obs-2)">dakika</text></svg>')


class _Yapi(TL._Yapi):
    def __init__(self, u, z, v, kitap):
        super().__init__(u, z)
        self.v, (self.sinav, self.n, self.dk) = v, kural(kitap)

    def soru(self, s):
        """Soru kartı: numara köşede, konu etiketi yok (sınavda da yoktur)."""
        return f'<div class="kart tl-soru ms-soru" data-soru="MS-{s["no"]}">{self.u.yt["sno"](str(s["no"]), "kob")}{self.test(s)}</div>'

    def bas(self):
        v = self.v
        kutu = '<i class="ms-kutu"></i>'
        kosul = (f'<li><b>Saatini kur.</b> Başladım {kutu} bitirdim {kutu}</li><li><b>Hesap makinesi yok.</b> Defter kapalı, kalem açık.</li>'
                 '<li><b>Yanlışın bedeli var:</b> 4 yanlış 1 doğruyu götürür. Bilmediğini boş bırak.</li>')
        radar = self.u._cozumle("{{radar|" + v["kod"] + "|" + self.z(v["ipucu"]) + "}}") if v.get("kod") else ""
        return (f'<div class="ms-bas">{_saat(self.dk)}<div><span class="ust">{self.c(v["ust"])}</span><h2>{self.c(v["baslik"])}</h2></div>'
                f'<div class="ms-cipler"><span class="cip kob">{self.n} soru</span><span class="cip">{self.sinav} düzeyi</span></div>'
                f'<div class="balon tl-pamuk">{self.c(v.get("pamuk", "Önce hepsini çöz, anahtara sonra bak. Miyav!"))}</div>{self.u.yt["av"]("pamuk")}</div>'
                f'<div class="ms-kural{"" if radar else " tek"}"><div class="kart kirec-z"><span class="et mer">Sınav kuralları</span><ul>{kosul}</ul></div>{radar}</div>')

    def optik(self):
        sat = ""
        for s in self.v["sorular"]:
            d = TL.dogru_harf(s)
            sat += f'<div><b>{s["no"]}</b>' + "".join(f'<i{" data-dogru" if h in d else ""}>{h}</i>' for h in HARF) + "</div>"
        return f'<div class="ms-optik{" uzun" if len(self.v["sorular"]) > 8 else ""}" data-optik="">{sat}</div>'

    def net(self):
        n, (hazir, don) = len(self.v["sorular"]), net_araligi(len(self.v["sorular"]))
        from kur_ortak import sayi_eki
        d, y = n - 2, 2
        ornek = TL._yaz(d - y / 4)
        return (f'<div class="ms-net"><div class="ms-hesap"><span>Doğru<i></i></span><em>−</em><span>Yanlış<i></i></span><em>÷ 4 =</em><span class="son">Net<i></i></span></div>'
                f'<p class="ms-ornek">Örnek: {d} doğru, {y} yanlış ise <span class="n">{d} − {y} ÷ 4 = <b>{ornek} net</b></span></p>'
                f'<ul class="ms-olcek"><li><b>{hazir} ve üstü</b><span>Hazırsın: sıradaki üniteye geç.</span></li>'
                f'<li><b>{don} – {TL._yaz(hazir - .25)}</b><span>Yanlışının durağına dön, talimini yeniden çöz.</span></li>'
                f'<li><b>{don}’{sayi_eki(don, "den")} az</b><span>Acele yok. Durakları sırayla oku, üç gün sonra yeniden dene.</span></li></ul></div>')

    def pusula(self):
        """Yanlışı durağa ve sayfaya yollayan tablo (cevabı söylemez; düz yazılır)."""
        o, tablo = "", durak_tablosu(self.v, self.u.meta["duraklar"])
        cok = " cok" if max(len(n) for _, n in tablo) > 2 else ""               # AYT: numaralar durak adının üstüne yazılır
        for d, nolar in tablo:
            if nolar:
                o += (f'<div data-durak="{d["no"]}"><span class="soru-no">{", ".join(map(str, nolar))}</span><span><b>{d["no"]}. durak · s. {self.u.sayfa_no(d["sayfa"])}</b>'
                      f'{self.c(d["baslik"])}</span></div>')
        return f'<div class="kart ms-pusula"><span class="et">{self.u.yt["ikon"]("harita")}Yanlışın hangi duraktan? Soru numarasını bul, o sayfaya dön.</span><div class="ms-duraklar{cok}">{o}</div></div>'

    def defter(self):
        """Yanlışın nedenini sınıflayan kısa tablo; son sayfada yer kaldığında (veri: "defter": satır sayısı)."""
        sat = "<tr><td></td>" + '<td><i class="ms-onay"></i></td>' * 3 + "<td></td></tr>"
        return (f'<div class="kart ms-defter"><div class="tl-rb"><span class="et keh">{self.u.yt["ikon"]("hedef")}Yanlış defterim</span><em>Üç gün sonra yalnız bu soruları yeniden çöz.</em></div>'
                f'<table><tr><th>Soru</th><th>Bilgi</th><th>İşlem</th><th>Dikkat</th><th>Doğrusu, tek cümleyle</th></tr>{sat * int(self.v["defter"])}</table></div>')

    def anahtar(self):
        o = "".join(f'<p data-anahtar="{s["no"]}"><b>{s["no"]} {TL.dogru_harf(s)[0]}</b>{self.c(TL.bolunmez(s["cozum"]))}</p>' for s in self.v["sorular"])
        return (f'<div class="kart kirec-z tl-rontgen ms-anahtar"><div class="tl-rb"><span class="et mer">Anahtar ve kısa çözüm</span>'
                f'<em>Süre bitti mi? Kitabı ters çevir.</em></div><div class="tl-ters">{o}</div></div>')

    def sayfa(self, no):
        nolar = self.v["sayfalar"][no]
        ilk, son = no == list(self.v["sayfalar"])[0], no == list(self.v["sayfalar"])[-1]
        kart = "".join(self.soru(s) for s in self.v["sorular"] if s["no"] in nolar)
        ust = self.bas() if ilk else (f'<div class="ms-devam"><b>Mini sınav</b><span>{f"{nolar[0]}–{nolar[-1]}. sorular" if len(nolar) > 1 else f"{nolar[0]}. soru"}</span>'
                                      f'<em>Süreye bak: {self.n} soru, {self.dk} dakika.</em></div>')
        tam = ' tam' if son and len(nolar) % 2 == 0 else ""                    # soru sayısı çiftse sonuç kartı tam satır kaplar
        alt = (f'<div class="kart ms-sonuc{tam}"><span class="et">{self.u.yt["ikon"]("hedef")}Şıkkını karala, netini bul</span><div>{self.optik()}{self.net()}</div></div>'
               if son else "")
        govde = f'<div class="ms-izgara">{kart}{alt}</div>'
        return f'<main class="ic talim mini-sinav">{ust}{govde}{(self.defter() if self.v.get("defter") else "") + self.pusula() + self.anahtar() if son else ""}</main>'


# ------------------------------------------------------------------ bağlama
def bagla(u, zengin=None):
    """Ünitenin kurucusuna {{mini-sinav|14}} ve {{mini-stil}} yer tutucularını ekler (u: kur_ortak.Unite)."""
    if zengin is None:
        import kur_ortak
        zengin = kur_ortak.zengin
    v = oku(u.uretec)
    y = _Yapi(u, zengin, v, u.meta["sinif"])

    def sayfa(no):
        no = int(no)
        if no not in v["sayfalar"]:
            raise KeyError(f"mini_sinav.json'da s.{no} yok (var olanlar: {', '.join(map(str, v['sayfalar']))})")
        if v.get("kod") and "radar" not in u.yt:
            raise RuntimeError("mini sınav: önce radar.bagla(u) çağrılmalı (ilk sayfadaki Sınav Radarı kutusu)")
        if no == list(v["sayfalar"])[0] and u.sayfa_no(no) % 2:
            u._uyar(f"mini sınav s.{u.sayfa_no(no)} tek numaralı başlıyor: iki sayfası karşı karşıya gelsin diye çift (sol) sayfada başlamalı; önüne 3B ya da Notlar sayfası ekle")
        return y.sayfa(no)

    u.yer_tutucu("mini-sinav", sayfa)
    u.yer_tutucu("mini-stil", lambda: f"<style>{TL.STIL}{STIL}</style>")
    return v


# ------------------------------------------------------------------ denetim
def _metin(s):
    """Sorunun öğrencinin gördüğü metni: kök, yargılar, şıklar (nedenler ve çözüm hariç)."""
    return " ".join([s["soru"], s.get("son", "")] + [y["metin"] for y in s.get("yargilar", [])] + [x.get("metin", "") for x in s["siklar"].values()])


def denetle(dogrula_dosyasi, html=None):
    """Mini sınavı denetler; dogrula_ortak.kontrol satırları yazar."""
    from dogrula_ortak import yakin, kontrol, isaretli_dogrular
    import radar
    h, uretec = TL.hesap_makinesi(), os.path.dirname(os.path.abspath(dogrula_dosyasi))
    v = oku(uretec)
    with open(os.path.join(uretec, "meta.json"), encoding="utf-8") as fp:
        meta = json.load(fp)
    sinav, n, dk = kural(meta["sinif"])
    t, sor = "mini sınav", v["sorular"]
    kontrol(f"{t}: {len(sor)} soru, {dk} dakika ({sinav}: {n} soru)", len(sor) == n)
    SD.taslak_mi(t, v, kontrol)
    bas = SD.basili(html)
    B = lambda n: bas.get(n, n)                                                       # basılan numara
    sayfalar = [B(n) for n in v["sayfalar"]]
    kontrol(f"{t}: sayfalar art arda {sayfalar}, sorular sırayla {list(v['sayfalar'].values())}", sayfalar == list(range(sayfalar[0], sayfalar[0] + len(sayfalar)))
            and [x for n in v["sayfalar"].values() for x in n] == list(range(1, len(sor) + 1)))
    durak = {d["no"]: d for d in meta["duraklar"]}
    say = {d: sum(s["durak"] == d for s in sor) for d in durak}
    kontrol(f"{t}: her duraktan soru var {say}", all(s["durak"] in durak for s in sor) and min(say.values()) >= 1)
    kontrol(f"{t}: durakların sayfası sınavdan önce", all(d.get("sayfa") and B(d["sayfa"]) < sayfalar[0] for d in durak.values()))
    harf = {}
    for s in sor:
        k = f"MS-{s['no']}"
        harf[k] = TL.test_denetle(k, s, h, kontrol, yakin, html)
        esit = TL._esitlikler(s["cozum"])
        for e in esit:
            kontrol(f"{k}: çözüm satırı “{e}”", TL._esit_mi(e))
        d = next((x for a, x in s["siklar"].items() if a == harf[k]), {})
        if d.get("metin") and TL.sayi(d["metin"]) is not None:
            sonlar = [TL.islem_sonucu(e) for e in esit]
            kontrol(f"{k}: çözüm satırı doğru şıkka varıyor ({d['metin']})", any(yakin(x, TL.sayi(d["metin"])) for x in sonlar))
        for a, x in s["siklar"].items():
            for e in TL._esitlikler(x.get("neden", "")):
                kontrol(f"{k} {a}: nedendeki işlem “{e}”", TL._esit_mi(e))
    dizi = [harf[f"MS-{s['no']}"] or "?" for s in sor]
    ust = math.ceil(len(sor) / 5) + 1
    kontrol(f"{t}: cevap harfleri dengeli ({' '.join(dizi)}; bir harf en çok {ust} kez, üst üste en çok iki)",
            max(dizi.count(a) for a in HARF) <= ust and not any(dizi[i] == dizi[i + 1] == dizi[i + 2] for i in range(len(dizi) - 2)))
    alistirma = TL.oku(uretec).values() if os.path.exists(os.path.join(uretec, "talim.json")) else []
    m, desen = TL.oncul_deseni(sor + [s for x in alistirma for s in TL.sorular(x)])
    if m >= 6 and not TL.desen_dengeli(m, desen):
        print(f"     BİLGİ: ünitedeki {m} öncüllü soruda I {desen[0]}, II {desen[1]}, III {desen[2]} kez doğru; kalıp cevabı ele verir, birkaç soruda öncüllerin yerini değiştir")
    y = sum(bool(s.get("yargilar")) for s in sor)
    hepsi = [r for r in radar.VERI["sorular"] if r["sinav"] == sinav]
    oran = sum(r["yargi"] for r in hepsi) / len(hepsi) * len(sor)
    kontrol(f"{t}: {y} yargılı soru; {sinav} oranı {oran:.1f} (bir fazla ya da eksik olabilir)", math.floor(oran) - 1 <= y <= math.ceil(oran) + 1)
    metin = {s["no"]: _metin(s) for s in sor}
    eksik = [n for n, m in metin.items() if re.search("normal şart", m, re.I) and re.search(r"\bL\b|hacim|hacmi", m) and "ideal" not in m]
    kontrol(f"{t}: normal şartlarda gaz hacmi soran soruda ideal gaz notu var {eksik or ''}", not eksik)
    kisa = [n for n, m in metin.items() if "N_A" in m and "Avogadro" not in m]
    kontrol(f"{t}: N_A yazan soru “Avogadro sayısı”nı da yazıyor {kisa or ''}", not kisa)
    ezber = {s["no"] for s in sor if "22.4" in json.dumps(s, ensure_ascii=False) and "22,4 L" not in metin[s["no"]]}   # 22,4 L’yi ezbere isteyenler
    veren = [n for n, m in metin.items() if "22,4 L" in m and ezber - {n}]
    kontrol(f"{t}: 22,4 L’yi başka bir sorunun metni ele vermiyor {veren or ''}", not veren)
    if v.get("kod"):
        soran = radar.sinav(radar.kodlar(v["kod"])[0])                                 # 9 ve 10'daki bazı konuları (gaz yasaları, orbital) AYT sorar
        kontrol(f"{t}: radar kodu {v['kod']}, {soran} konusu", soran == sinav or str(meta["sinif"]) in ("9", "10"))
    if html:
        isaret = isaretli_dogrular(html)
        for k, a in harf.items():
            kontrol(f"sayfada {k}: işaret {isaret.get(k)} == ['{a}']", isaret.get(k) == [a])
        kap = re.search(r'data-optik="">(.*?)</div></div>', html, re.S)
        optik = {int(a): re.findall(r"<i data-dogru>([A-E])</i>", b) for a, b in re.findall(r"<div><b>(\d+)</b>(.*?)</div>", kap.group(1) + "</div>", re.S)} if kap else {}
        kontrol(f"{t}: işaretleme kutusu cevaplarla aynı", optik == {s["no"]: [harf[f"MS-{s['no']}"]] for s in sor})
        anahtar = {int(a): b for a, b in re.findall(r'<p data-anahtar="(\d+)"><b>\d+ ([A-E])</b>', html)}
        kontrol(f"{t}: ters yazılı anahtar cevaplarla aynı", anahtar == {s["no"]: harf[f"MS-{s['no']}"] for s in sor})
        tablo = {int(d): (nolar, int(s)) for d, nolar, s in
                 re.findall(r'<div data-durak="(\d+)"><span class="soru-no">([\d, ]+)</span><span><b>\d+\. durak · s\. (\d+)</b>', html)}
        kontrol(f"{t}: durak tablosu {tablo}", tablo == {a: (", ".join(str(s["no"]) for s in sor if s["durak"] == a), B(d["sayfa"])) for a, d in durak.items()})
        hazir, don = net_araligi(len(sor))
        kontrol(f"{t}: net aralıkları {don} · {hazir}, aralarında boşluk yok", 0 < don < hazir < len(sor) and f"{don} – {TL._yaz(hazir - .25)}" in html)
        kontrol(f"{t}: örnek {len(sor) - 2} − 2 ÷ 4 = {TL._yaz(len(sor) - 2.5)}", TL._esit_mi(f"{len(sor) - 2} − 2 ÷ 4 = {TL._yaz(len(sor) - 2.5)}"))
    return harf


# ------------------------------------------------------------------ stil (ortak stil.css'e dokunmadan; talim.py stilinin üstüne)
STIL = """
.mini-sinav { --tl: var(--kob-k); --tl-a: var(--kob-a); }
.mini-sinav.ic { gap: 2.3mm; }
.ms-bas { display: grid; grid-template-columns: 17mm auto 1fr auto 11mm; gap: 2.6mm; align-items: center; }
.ms-saat { width: 17mm; height: 17mm; display: block; }
.ms-bas .ust { display: block; font-size: 7.8pt; font-weight: 900; letter-spacing: .07em; text-transform: uppercase; color: var(--gol-k); }
.ms-bas h2 { font-family: var(--baslik); font-weight: 800; font-size: 19pt; line-height: 1.02; margin-top: .3mm; white-space: nowrap; }
.ms-bas h2 em { font-style: normal; color: var(--mer); }
.ms-cipler { display: flex; flex-direction: column; align-items: flex-start; gap: .9mm; } .ms-cipler .cip { margin: 0; white-space: nowrap; }
.ms-bas > svg.av { width: 11mm; height: 11mm; }
.ms-kural { display: grid; grid-template-columns: 1.16fr 1fr; gap: 3mm; } .ms-kural.tek { grid-template-columns: 1fr; }
.ms-kural > .kart { padding: 1.6mm 2.6mm 1.8mm; }
.ms-kural ul { list-style: none; margin: .8mm 0 0; padding: 0; display: grid; gap: .8mm; }
.ms-kural li { font-size: 9.6pt; line-height: 1.24; font-weight: 700; } .ms-kural li b { font-weight: 900; }
.ms-kutu { display: inline-block; width: 13mm; height: 4.6mm; border-bottom: .35mm dotted var(--obs-2); vertical-align: -.6mm; }
.ms-devam { display: flex; align-items: baseline; gap: 3mm; border-bottom: .4mm solid var(--kob-a); padding-bottom: .8mm; }
.ms-devam b { font-family: var(--baslik); font-weight: 800; font-size: 13pt; line-height: 1; } .ms-devam span { font-weight: 900; font-size: 9.6pt; color: var(--kob-k); }
.ms-devam em { margin-left: auto; font-style: normal; font-weight: 800; font-size: 9pt; color: var(--mer-k); }
.ms-izgara { flex: 1 1 auto; min-height: 0; display: grid; grid-template-columns: 1fr 1fr; grid-auto-rows: 1fr; gap: 2.6mm 3mm; }
.kart.ms-soru { padding: 2mm 2.6mm 2.4mm; }
.ms-soru > svg.sno { position: absolute; left: 1.4mm; top: 1.2mm; width: 8.6mm; height: 8.6mm; }
.ms-soru > .tl-kok { margin-top: 0; }
.ms-soru > .tl-kok::before { content: ""; float: left; width: 7.8mm; height: 7mm; }
.ms-soru .soru { font-size: 10pt; line-height: 1.3; } .ms-soru .soru + .soru { margin-top: .6mm; }
.ms-soru ul.yargi { clear: left; font-size: 9.8pt; line-height: 1.3; margin: 1mm 0; }
.ms-soru .sabit { display: block; font-weight: 700; font-size: 9.5pt; color: var(--obs-2); margin-top: .5mm; }
.ms-soru .tl-alan { min-height: 12mm; margin-top: 1.6mm; }
.ms-soru .siklar { margin-top: 1.8mm; gap: 1.3mm 1.3mm; } .ms-soru .siklar.tek { gap: 1mm; }
.ms-soru .sik { padding: .6mm 1.6mm .6mm .8mm; font-size: 9.8pt; }
.kart.ms-sonuc { padding: 1.8mm 2.6mm 2mm; display: flex; flex-direction: column; border-color: var(--kob-k); }
.ms-sonuc.tam { grid-column: 1 / -1; }
.ms-sonuc > div { flex: 1; display: grid; grid-template-columns: auto 1fr; gap: 3mm; align-items: stretch; margin-top: 1mm; }
.ms-optik { display: grid; align-content: space-evenly; gap: 1.7mm; background: var(--kob-a); border-radius: 2.4mm; padding: 2.2mm 2.2mm; } .ms-optik.uzun { gap: 1mm; }
.ms-optik > div { display: grid; grid-template-columns: 5.2mm repeat(5, 5.8mm); gap: .7mm; align-items: center; }
.ms-optik b { font-family: var(--baslik); font-weight: 800; font-size: 11pt; line-height: 1; text-align: right; padding-top: .5mm; color: var(--kob-k); }
.ms-optik i { width: 5.8mm; height: 5.8mm; border: .35mm solid var(--obs); border-radius: 50%; background: #fff; display: grid; place-items: center; font-style: normal; font-size: 8pt; font-weight: 800; line-height: 1; color: var(--obs-2); }
.ms-net { display: grid; align-content: space-evenly; gap: 2.6mm; min-width: 0; }
.ms-hesap { display: flex; align-items: flex-end; gap: .9mm; font-weight: 900; font-size: 8pt; }
.ms-hesap span { display: grid; justify-items: center; gap: .5mm; } .ms-hesap span i { width: 9mm; height: 7mm; border: .4mm solid var(--obs); border-radius: 1.6mm; background: #fff; }
.ms-hesap .son i { background: var(--keh-a); border-color: var(--keh-k); width: 10.5mm; }
.ms-hesap em { font-style: normal; font-family: var(--baslik); font-weight: 800; font-size: 12pt; line-height: 1; padding-bottom: 1.4mm; white-space: nowrap; }
.mini-sinav .ms-ornek { font-size: 9.5pt; line-height: 1.26; font-weight: 700; color: var(--obs-2); } .ms-ornek b { font-weight: 900; color: var(--keh-k); } .ms-ornek .n { white-space: nowrap; }
.ms-olcek { list-style: none; margin: 0; padding: 0; display: grid; gap: 1.6mm; }
.ms-olcek li { display: grid; grid-template-columns: 1fr; font-size: 9.5pt; line-height: 1.24; font-weight: 700; border-left: .9mm solid var(--gol); padding-left: 1.6mm; }
.ms-olcek li + li { border-color: var(--keh); } .ms-olcek li + li + li { border-color: var(--mer); } .ms-olcek b { font-weight: 900; }
.kart.ms-pusula { padding: 1.6mm 2.6mm 2mm; }
.ms-duraklar { display: flex; gap: 1.6mm; margin-top: 1.2mm; flex-wrap: wrap; }
.ms-duraklar > div { flex: 1 1 0; min-width: 32mm; display: grid; grid-template-columns: auto 1fr; gap: 1.6mm; align-items: center; border: .3mm solid var(--gol-k); border-radius: 2.2mm; background: var(--gol-aa); padding: .9mm 1.6mm; font-size: 8.6pt; line-height: 1.16; font-weight: 700; }
.ms-duraklar .soru-no { font-family: var(--baslik); font-weight: 800; font-size: 14pt; line-height: 1; color: var(--mer-k); padding-top: .8mm; }
.ms-duraklar.cok > div { grid-template-columns: 1fr; gap: .5mm; align-content: start; } .ms-duraklar.cok .soru-no { font-size: 12.5pt; }
.ms-duraklar b { display: block; font-weight: 900; white-space: nowrap; }
.kart.ms-defter { padding: 1.6mm 2.6mm 2.2mm; } .ms-defter .tl-rb em { color: var(--obs-2); }
.ms-defter table { width: 100%; border-collapse: collapse; margin-top: 1mm; table-layout: fixed; } .ms-defter th { font-size: 8.8pt; font-weight: 900; line-height: 1.1; padding-bottom: .5mm; } .ms-defter th:last-child { text-align: left; padding-left: 2.6mm; }
.ms-defter td { height: 7.6mm; border: .3mm solid var(--gum); text-align: center; } .ms-defter th:first-child { width: 15mm; } .ms-defter th:not(:first-child):not(:last-child) { width: 14mm; }
.ms-onay { display: inline-block; width: 4.2mm; height: 4.2mm; border: .35mm solid var(--obs); border-radius: 1mm; background: #fff; vertical-align: middle; }
.kart.ms-anahtar { padding: 1.4mm 2.6mm 1.6mm; display: flex; flex-direction: column; border-style: dashed; box-shadow: none; }
.ms-anahtar .tl-ters { flex: none; column-gap: 5mm; }
.mini-sinav .ms-anahtar .tl-ters p { font-size: 8.8pt; line-height: 1.24; font-weight: 700; break-inside: avoid; padding-bottom: .6mm; }
html.ogretmen .ms-devam em { display: none; }  /* sağ üstte nüsha şeridi var */
html.ogretmen .ms-optik i[data-dogru] { background: var(--ogr); border-color: var(--ogr); color: #fff; }
html.fotokopi .ms-optik, html.fotokopi .ms-duraklar > div { background: #F1F1F1; border-color: #000; }
html.fotokopi .ms-hesap .son i { background: #fff; border-color: #000; }
html.fotokopi .ms-optik b, html.fotokopi .ms-duraklar .soru-no, html.fotokopi .ms-devam span, html.fotokopi .ms-devam em, html.fotokopi .ms-ornek b { color: #000; }
html.fotokopi .ms-olcek li { border-color: #000; }
"""
