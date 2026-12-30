# -*- coding: utf-8 -*-
"""Uzman onay kaydı ve TASLAK işareti.

Künyede `uzman_onayi: gerekli` yazan kitapta her kısım bir uzmanın onayını bekler. Kısımlar:
  - her iki dilli kutu (tür: tercume; dipnotlarıyla birlikte),
  - her izah (tür: izah),
  - kitapta ikisi de yoksa her '#' bölüm (tür: bolum),
  - o da yoksa (risale, numune sayfa) metnin tamamı (tür: bolum, kısım: Ana metin).
Onaylar kitap klasöründeki `onay.yaml` dosyasında tutulur:

    kayitlar:
      - tur: izah
        kisim: Usûlün Dört Kutbu
        uzman: Ad Soyad
        tarih: 2026-12-20
        durum: onaylandi        # ya da: duzeltme
        ozet: 3fa9c1d2e4         # `kitap.py onay` hesaplar; metin değişirse onay düşer
        not: …

Bir kısım onaysızsa ya da onaydan sonra değiştiyse kitap TASLAK sayılır:
  - PDF'in (ve kitapçığın) her sayfasına soluk "TASLAK" filigranı basılır, dış kapağa "TASLAK" şeridi konur;
  - bütün biçimlerde (PDF, Word, EPUB, web, TXT, sesli) ön kısmın başına bir uyarı kutusu girer.
Onayı yalnız uzmanın kendisi ya da kullanıcı (uzmanın onayını bildirerek) `kitap.py onay … --kaydet` ile yazar.

Uzman bulunamıyorsa kullanıcı künyeye `uzman_onayi: yok` yazar: bu, kitabın uzman onayı olmadan yayımlanacağına dair
bilinçli bir beyandır. TASLAK işareti basılmaz; fakat okuyucu bunu bilmelidir: künye notlarında (`kunye_ek`) uzmanın
gözden geçirmediğini söyleyen bir cümle yoksa, standart beyan cümlesi künyeye otomatik eklenir. Onay kaydı uydurulmaz.
"""
import datetime
import hashlib
import json
import re
from pathlib import Path

ONAY_ADI = "onay.yaml"
GEREKLI = {"gerekli", "evet", "true", "zorunlu"}
YOK = {"yok", "hayır", "hayir", "false", "no"}
BEYAN = "Bu kitap bir uzman tarafından gözden geçirilmemiştir; hata görenlerin bildirmesi rica olunur."
# "uzman ... gözden geçirilmemiş / incelenmemiş / onaylanmamış / okunmamış" gibi bir olumsuz beyan
BEYAN_RE = re.compile(r"uzman\w*[^.;]*?(geçirilmemi|incelenmemi|onaylanmamı|okunmamı|bakılmamı|denetlenmemi)",
                      re.IGNORECASE)


def gerekli_mi(k):
    v = k.meta.get("uzman_onayi")
    return v is True or str(v or "").strip().lower() in GEREKLI


def yok_mu(k):
    v = k.meta.get("uzman_onayi")
    return v is False or str(v or "").strip().lower() in YOK


def beyan_var_mi(k):
    ek = k.meta.get("kunye_ek") or []
    if isinstance(ek, str):
        ek = [ek]
    return any(BEYAN_RE.search(str(x)) for x in ek)


def _ozet(*parcalar):
    h = hashlib.sha256(json.dumps(parcalar, ensure_ascii=False, sort_keys=True).encode("utf-8"))
    return h.hexdigest()[:10]


def _ham_satirlar(k):
    if not k.kaynak_dosya:
        return []
    return Path(k.kaynak_dosya).read_text(encoding="utf-8-sig").replace("\r\n", "\n").split("\n")


def _dipnot_idleri(metin):
    return re.findall(r"\[\^([^\]]+)\]", metin)


def birimler(k):
    """[{tur, kisim, satir, ozet}] onaya tabi kısımlar, kitaptaki sırayla."""
    from .satir import duz
    ham = _ham_satirlar(k)
    out = []
    for b in k.bloklar:
        if b["tur"] == "paralel":
            bas = b["satir"]
            son = next((i for i in range(bas, len(ham)) if ham[i].strip() == ":::"), len(ham))
            parca = "\n".join(ham[bas - 1:son + 1])
            dipnot = {f: k.dipnotlar.get(f) for f in _dipnot_idleri(parca)}
            ad = duz(b.get("tr_baslik") or "", k) or f"satır {bas}"
            out.append({"tur": "tercume", "kisim": ad, "satir": bas, "ozet": _ozet(parca, dipnot)})
        elif b["tur"] == "izah_bas":
            son = next((x["satir"] for x in k.bloklar if x["tur"] == "izah_son" and x.get("bas") == b["satir"]),
                       len(ham))
            parca = "\n".join(ham[b["satir"] - 1:son])
            dipnot = {f: k.dipnotlar.get(f) for f in _dipnot_idleri(parca)}
            out.append({"tur": "izah", "kisim": b["baslik"], "satir": b["satir"], "ozet": _ozet(parca, dipnot)})
    if out:
        return out
    basliklar = [b for b in k.bloklar if b["tur"] == "baslik" and b["seviye"] == 1 and b["kisim"] == "metin"]
    if not basliklar:  # bölümsüz kitap da onay bekler; yoksa TASLAK işareti hiç basılmazdı
        ilk = next((b for b in k.bloklar if b["kisim"] == "metin" and b["tur"] != "kisim"), None)
        basliklar = [{"satir": ilk["satir"], "metin": "Ana metin"}] if ilk else []
    for i, b in enumerate(basliklar):
        son = basliklar[i + 1]["satir"] - 1 if i + 1 < len(basliklar) else len(ham)
        parca = "\n".join(ham[b["satir"] - 1:son])
        dipnot = {f: k.dipnotlar.get(f) for f in _dipnot_idleri(parca)}
        out.append({"tur": "bolum", "kisim": duz(b["metin"], k), "satir": b["satir"], "ozet": _ozet(parca, dipnot)})
    return out


def kayitlari_oku(klasor):
    yol = Path(klasor) / ONAY_ADI
    if not yol.exists():
        return []
    import yaml
    d = yaml.safe_load(yol.read_text(encoding="utf-8")) or {}
    kayitlar = d.get("kayitlar") if isinstance(d, dict) else d
    return [x for x in (kayitlar or []) if isinstance(x, dict)]


def _anahtar(tur, kisim):
    return str(tur or "").strip().lower(), re.sub(r"\s+", " ", str(kisim or "")).strip().lower()


def durumlar(k):
    """[(birim, kayıt ya da None, durum)] — durum: onaylı | değişti | düzeltme | bekliyor"""
    kayit = {}
    for r in kayitlari_oku(k.klasor):
        kayit[_anahtar(r.get("tur"), r.get("kisim"))] = r  # sonraki kayıt öncekinin yerine geçer
    out = []
    for b in birimler(k):
        r = kayit.get(_anahtar(b["tur"], b["kisim"]))
        if not r:
            d = "bekliyor"
        elif str(r.get("durum") or "").lower().startswith("duzelt") or str(r.get("durum") or "").lower().startswith("düzelt"):
            d = "düzeltme"
        elif str(r.get("ozet") or "") != b["ozet"]:
            d = "değişti"
        else:
            d = "onaylı"
        out.append((b, r, d))
    return out


def uygula(k):
    """kaynak.oku sonunda çağrılır: onay gerekiyorsa durumu hesaplar, taslaksa uyarı kutusunu ekler."""
    k.taslak = False
    k.onay = []
    if yok_mu(k):
        if not beyan_var_mi(k):
            ek = k.meta.get("kunye_ek") or []
            k.meta["kunye_ek"] = ([ek] if isinstance(ek, str) else list(ek)) + [BEYAN]
            k.uyarilar.append("künye: uzman_onayi: yok, fakat künye notlarında uzmanın gözden geçirmediğini söyleyen "
                              "bir cümle yok; standart beyan künyeye eklendi: " + BEYAN)
        return
    if not gerekli_mi(k):
        return
    k.onay = durumlar(k)
    eksik = [x for x in k.onay if x[2] != "onaylı"]
    if not k.onay:
        k.uyarilar.append("künye: uzman_onayi gerekli, fakat onaya tabi kısım bulunamadı")
        return
    if not eksik:
        return
    k.taslak = True
    say = {}
    for _, _, d in eksik:
        say[d] = say.get(d, 0) + 1
    ayrinti = ", ".join(f"{n} {d}" for d, n in say.items())
    k.uyarilar.append(f"TASLAK: uzman onayı almayan kısım {len(eksik)}/{len(k.onay)} ({ayrinti}). Bütün çıktılara "
                      f"TASLAK işareti basılır. Durum için: kitap.py onay {Path(k.kaynak_dosya).name}")
    from .kaynak import _kutu
    metin = (f"Bu kitabın bazı kısımları henüz uzman onayından geçmemiştir (onaysız kısım: {len(eksik)}/{len(k.onay)}). "
             "Bu nüsha bir taslaktır; onaylanmadan yayımlanmamalı ve çoğaltılmamalıdır.")
    kutu = _kutu(k, "uyari", ["Taslak: uzman onayı bekleniyor"], [metin], 0, "on")
    yer = next((i + 1 for i, b in enumerate(k.bloklar) if b["kisim"] != "acilis" and b["tur"] == "baslik"), None)
    if yer is None:
        yer = next((i for i, b in enumerate(k.bloklar) if b["kisim"] != "acilis"), 0)
    kutu["kisim"] = k.bloklar[yer - 1]["kisim"] if yer and yer <= len(k.bloklar) else "on"
    k.bloklar.insert(yer, kutu)


def kaydet(k, tur, kisim, uzman, durum="onaylandi", not_=""):
    """Bir kısmın onayını (ya da düzeltme isteğini) güncel özetle onay.yaml'a yazar."""
    import yaml
    hedef = next((b for b in birimler(k) if _anahtar(b["tur"], b["kisim"]) == _anahtar(tur, kisim)), None)
    if hedef is None:
        raise ValueError(f"'{tur}: {kisim}' diye bir kısım yok (kitap.py onay ile listeyi görün)")
    yol = Path(k.klasor) / ONAY_ADI
    kayitlar = [r for r in kayitlari_oku(k.klasor) if _anahtar(r.get("tur"), r.get("kisim")) != _anahtar(tur, kisim)]
    yeni = {"tur": hedef["tur"], "kisim": hedef["kisim"], "uzman": uzman, "tarih": datetime.date.today().isoformat(),
            "durum": durum, "ozet": hedef["ozet"]}
    if not_:
        yeni["not"] = not_
    kayitlar.append(yeni)
    bas = ("# Uzman onay kaydı: kitap.py onay ile yazılır. Bir kısım değişirse 'ozet' tutmaz ve onay düşer.\n"
           "# Onayı yalnız uzman ya da onu bildiren kullanıcı verir.\n")
    yol.write_text(bas + yaml.safe_dump({"kayitlar": kayitlar}, allow_unicode=True, sort_keys=False), encoding="utf-8")
    return yeni
