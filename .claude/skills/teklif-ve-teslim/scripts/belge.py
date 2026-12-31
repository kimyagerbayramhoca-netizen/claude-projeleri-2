#!/usr/bin/env python3
"""Teklif, ek iş teklifi ve teslim tutanağı üretir (DOCX + yazı tipleri gömülü PDF).

Kullanım (depo kökünden):
  python3 -I belge.py ornek isler/<iş>                 # isler/<iş>/teklif/<no>.json taslağı
  python3 -I belge.py hesap isler/<iş>/teklif/<no>.json   # yalnız tutarları göster
  python3 -I belge.py teklif isler/<iş>/teklif/<no>.json  # doğrula → DOCX + PDF
  python3 -I belge.py teslim isler/<iş> --teklif teklif/<no>.json [--acik "..."] [--taslak]

Doğrulama hatası varsa belge üretilmez (çıkış 2). Teslim tutanağı, teslim kapısı (teslim-kontrolu)
çıkış 0 vermeden üretilmez; --taslak yalnız iç inceleme içindir ve belgeye TASLAK yazar.
Gereken: python-docx; PDF için LibreOffice (soffice).
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from pathlib import Path

KAPI = Path(__file__).resolve().parents[2] / "teslim-kontrolu" / "scripts" / "teslim_kontrol.py"
KAYIT = "_teklif_kayit.csv"          # isler/ altında: yalnız numara ve tarih (müşteri bilgisi yok)
SAGLAYICI = "_saglayici.json"        # isler/ altında, git dışı: sizin unvan, vergi, IBAN bilgileriniz
BOS = "‹doldurun›"
KDV_ORANLARI = {0, 1, 10, 20}
MUSTERI_TURLERI = {"sirket", "sahis_isletmesi", "kamu"}   # "tuketici" bilerek yok: 6502 ayrı belge ister
TEVKIFAT_PAYLARI = {2, 3, 4, 5, 7, 9, 10}
DOVIZ_ISTISNALARI = ("musteri_yurt_disinda_yerlesik", "turk_vatandasi_olmayan_taraf", "ihracat_doviz_kazandirici",
                     "yurt_disinda_ifa")
GUVENLI_NO = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{2,40}")
FM_SECENEKLERI = {"devir", "lisans"}
PARA = {"TRY": "TL", "USD": "USD", "EUR": "EUR"}


class Hata(Exception):
    pass


# =========================================================================== para ve tarih

def ondalik(v, alan: str, para: bool = False) -> Decimal:
    """Sayı oku. para=True: en fazla 2 ondalık; '1.250' gibi belirsiz binlik ayırıcı reddedilir."""
    if isinstance(v, bool) or v is None or (isinstance(v, str) and not v.strip()):
        raise Hata(f"{alan}: sayı değil ({v!r})")
    metin = str(v).strip()
    if isinstance(v, str) and re.fullmatch(r"\d{1,3}([.,]\d{3})+", metin):
        raise Hata(f"{alan}: '{metin}' belirsiz (binlik ayırıcı mı, ondalık mı?). Binlik ayırıcı kullanmayın: "
                   "1250 ya da 1250,50 yazın")
    try:
        d = Decimal(metin.replace(",", "."))
    except (InvalidOperation, ValueError):
        raise Hata(f"{alan}: sayı değil ({v!r})")
    if not d.is_finite():
        raise Hata(f"{alan}: sayı değil ({v!r})")
    if para and d != d.quantize(Decimal("0.01")):
        raise Hata(f"{alan}: para tutarında en fazla 2 ondalık hane olur ({v!r})")
    return d


def yuvarla(d: Decimal) -> Decimal:
    return d.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def tutar(d: Decimal, para: str = "TRY") -> str:
    """Türkçe biçim: 1.234.567,89 TL"""
    d = yuvarla(d)
    isaret = "-" if d < 0 else ""
    tam, kesir = f"{abs(d):.2f}".split(".")
    gruplu = ""
    while len(tam) > 3:
        gruplu = "." + tam[-3:] + gruplu
        tam = tam[:-3]
    return f"{isaret}{tam}{gruplu},{kesir} {PARA.get(para, para)}"


def tarih_oku(s: str, alan: str) -> dt.date:
    try:
        return dt.date.fromisoformat(str(s))
    except ValueError:
        raise Hata(f"{alan}: YYYY-AA-GG biçiminde olmalı ({s!r})")


def tr_tarih(d: dt.date) -> str:
    return d.strftime("%d.%m.%Y")


# =========================================================================== hesap

def hesapla(t: dict) -> dict:
    """kalemler → ara toplam, indirim, matrah, KDV, KDV tevkifatı, stopaj, genel toplam, hesaba ödenecek net."""
    para = t.get("para_birimi", "TRY")
    satirlar, ara = [], Decimal(0)
    for i, k in enumerate(t.get("kalemler") or [], 1):
        if not isinstance(k, dict):
            raise Hata(f"kalem {i}: {{'aciklama', 'miktar', 'birim', 'birim_fiyat'}} biçiminde olmalı")
        miktar = ondalik(k.get("miktar"), f"kalem {i} miktar")
        fiyat = ondalik(k.get("birim_fiyat"), f"kalem {i} birim fiyat", para=True)
        if miktar <= 0 or fiyat < 0:
            raise Hata(f"kalem {i}: miktar > 0 ve birim fiyat ≥ 0 olmalı")
        satir = yuvarla(miktar * fiyat)
        ara += satir
        satirlar.append({**k, "_miktar": miktar, "_fiyat": fiyat, "_tutar": satir})
    indirim = ondalik(t.get("indirim") or 0, "indirim", para=True)
    if indirim < 0 or indirim > ara:
        raise Hata("indirim 0 ile ara toplam arasında olmalı")
    matrah = ara - indirim
    kdv_orani = ondalik(t.get("kdv_orani", 20), "kdv_orani")
    if kdv_orani != kdv_orani.to_integral_value() or int(kdv_orani) not in KDV_ORANLARI:
        raise Hata(f"kdv_orani {sorted(KDV_ORANLARI)} içinden olmalı (mali müşavirinizle doğrulayın)")
    kdv = yuvarla(matrah * kdv_orani / 100)
    tevkifat = Decimal(0)
    if t.get("kdv_tevkifati"):
        m = re.fullmatch(r"\s*(\d+)\s*/\s*10\s*", str(t["kdv_tevkifati"]))
        if not m or int(m.group(1)) not in TEVKIFAT_PAYLARI:
            raise Hata("kdv_tevkifati " + ", ".join(f"{p}/10" for p in sorted(TEVKIFAT_PAYLARI)) + " değerlerinden biri olmalı")
        if kdv == 0:
            raise Hata("KDV sıfırken KDV tevkifatı olmaz")
        tevkifat = yuvarla(kdv * int(m.group(1)) / 10)
    stopaj_orani = ondalik(t.get("stopaj_orani") or 0, "stopaj_orani")
    if not 0 <= stopaj_orani < 100:
        raise Hata("stopaj_orani 0 ile 100 arasında olmalı")
    stopaj = yuvarla(matrah * stopaj_orani / 100)
    genel = matrah + kdv
    net = genel - tevkifat - stopaj
    return {"para": para, "satirlar": satirlar, "ara": ara, "indirim": indirim, "matrah": matrah,
            "kdv_orani": kdv_orani, "kdv": kdv, "tevkifat": tevkifat, "stopaj_orani": stopaj_orani,
            "stopaj": stopaj, "genel": genel, "net": net}


def odeme_tutarlari(h: dict, plan: list[dict], taban: str = "genel") -> list[Decimal]:
    """Taksit tutarları (taban: 'genel' = KDV dahil brüt, 'net' = hesaba ödenecek).
    Yuvarlama farkı son taksite yazılır; toplam tabana kuruşu kuruşuna eşittir."""
    tutarlar = [yuvarla(h[taban] * ondalik(o["oran"], "oran") / 100) for o in plan]
    if tutarlar:
        tutarlar[-1] = h[taban] - sum(tutarlar[:-1], Decimal(0))
    return tutarlar


def kesinti_var(h: dict) -> bool:
    return bool(h["tevkifat"] or h["stopaj"])


# =========================================================================== doğrulama

def bos_mu(v) -> bool:
    return v is None or (isinstance(v, str) and not v.strip()) or (isinstance(v, (list, dict)) and not v)


YER_TUTUCU = re.compile(r"‹doldurun|\{\{|\[\[|\bTODO\b|\bTBD\b|\bXXX\b|lorem ipsum|<[A-ZÇĞİÖŞÜ][A-ZÇĞİÖŞÜ _]{2,}>", re.I)


def yer_tutucular(v, yol="") -> list[str]:
    """örnek taslaktan kalan ya da yarım bırakılmış alanlar."""
    bulunan = []
    if isinstance(v, dict):
        for k, x in v.items():
            bulunan += yer_tutucular(x, f"{yol}.{k}" if yol else k)
    elif isinstance(v, list):
        for i, x in enumerate(v):
            bulunan += yer_tutucular(x, f"{yol}[{i}]")
    elif isinstance(v, str) and YER_TUTUCU.search(v):
        bulunan.append(yol)
    return bulunan


def _sozluk_listesi(t: dict, alan: str, zorunlu: tuple[str, ...], bos_olabilir: bool = False):
    liste = t.get(alan)
    if liste is None and bos_olabilir:
        return
    if not isinstance(liste, list) or (not liste and not bos_olabilir):
        raise Hata(f"{alan} bir liste olmalı")
    for i, x in enumerate(liste, 1):
        if not isinstance(x, dict):
            raise Hata(f"{alan} {i}: {{{', '.join(zorunlu)}}} biçiminde olmalı")
        for a in zorunlu:
            if not isinstance(x.get(a), str) or bos_mu(x.get(a)):
                raise Hata(f"{alan} {i}: '{a}' boş olamaz")


def dogrula_teklif(t: dict) -> tuple[dict, list[str]]:
    """(hesap, uyarılar); eksik/yanlış alan varsa Hata."""
    if not isinstance(t, dict):
        raise Hata("teklif dosyası bir JSON nesnesi olmalı")
    eksik = [a for a in ("teklif_no", "tarih", "gecerlilik_gun", "is_tanimi", "kapsam", "kapsam_disi",
                         "teslim_edilecekler", "takvim", "kalemler", "odeme_plani", "revizyon_hakki",
                         "kabul_suresi_gun", "garanti_gun", "fikri_mulkiyet", "kisisel_veri") if bos_mu(t.get(a))]
    s, m = t.get("saglayici"), t.get("musteri")
    if not isinstance(s, dict) or not isinstance(m, dict):
        raise Hata("saglayici ve musteri birer nesne olmalı ({\"ad\": ..., ...})")
    eksik += [f"saglayici.{a}" for a in ("ad", "adres") if bos_mu(s.get(a))]
    if bos_mu(s.get("eposta")) and bos_mu(s.get("telefon")):
        eksik.append("saglayici.eposta ya da telefon")
    eksik += [f"musteri.{a}" for a in ("ad", "tur") if bos_mu(m.get(a))]
    if eksik:
        raise Hata("eksik alan: " + ", ".join(eksik))
    yt = yer_tutucular(t)
    if yt:
        raise Hata("doldurulmamış alan: " + ", ".join(yt[:12]))
    if not GUVENLI_NO.fullmatch(str(t["teklif_no"])):
        raise Hata("teklif_no harf, rakam, '-', '_' ve '.' içermeli (dosya adı olarak kullanılır)")
    if t.get("ana_teklif_no") is not None and not GUVENLI_NO.fullmatch(str(t["ana_teklif_no"])):
        raise Hata("ana_teklif_no geçersiz")
    if m["tur"] == "tuketici":
        raise Hata("Tüketiciye satış bu sürümde desteklenmiyor: 6502 sayılı Kanun ön bilgilendirme formu, cayma hakkı "
                   "bilgisi ve tüketiciye uygun şartlar ister. Tüketiciye satışta sözleşmeyi bir avukata hazırlatın.")
    if m["tur"] not in MUSTERI_TURLERI:
        raise Hata(f"musteri.tur {sorted(MUSTERI_TURLERI)} içinden olmalı")
    if t["fikri_mulkiyet"] not in FM_SECENEKLERI:
        raise Hata(f"fikri_mulkiyet {sorted(FM_SECENEKLERI)} içinden olmalı")
    if not isinstance(t["kisisel_veri"], bool):
        raise Hata("kisisel_veri true ya da false olmalı (açıkça karar verin)")
    para = t.get("para_birimi", "TRY")
    if para not in PARA:
        raise Hata(f"para_birimi {sorted(PARA)} içinden olmalı")
    if para != "TRY" and t.get("doviz_istisnasi") not in DOVIZ_ISTISNALARI:
        raise Hata("Türkiye'de yerleşik kişiler arasındaki hizmet ve eser sözleşmelerinde bedel kural olarak TL "
                   "belirlenir (32 sayılı Karar md. 4/g). Dövizle teklif için doviz_istisnasi alanı şunlardan biri olmalı: "
                   + ", ".join(DOVIZ_ISTISNALARI) + ". Emin değilseniz TRY kullanın.")
    tarih_oku(t["tarih"], "tarih")
    for alan in ("gecerlilik_gun", "revizyon_hakki", "kabul_suresi_gun", "garanti_gun"):
        if not isinstance(t[alan], int) or isinstance(t[alan], bool) or t[alan] < 0:
            raise Hata(f"{alan} 0 ya da pozitif tam sayı olmalı")
    if t["gecerlilik_gun"] == 0 or t["kabul_suresi_gun"] == 0:
        raise Hata("gecerlilik_gun ve kabul_suresi_gun en az 1 olmalı")
    vade = t.get("odeme_vadesi_gun", 7)
    if not isinstance(vade, int) or isinstance(vade, bool) or not 1 <= vade <= 90:
        raise Hata("odeme_vadesi_gun 1 ile 90 arasında tam sayı olmalı")
    for alan in ("is_tanimi", "destek", "yetkili_mahkeme", "takvim_notu"):
        if t.get(alan) is not None and not isinstance(t[alan], str):
            raise Hata(f"{alan} metin olmalı")
    for liste in ("kapsam", "kapsam_disi", "teslim_edilecekler"):
        if not isinstance(t[liste], list) or any(not isinstance(x, str) or bos_mu(x) for x in t[liste]):
            raise Hata(f"{liste} boş olmayan metin maddelerinden oluşan bir liste olmalı")
    _sozluk_listesi(t, "takvim", ("asama", "sure"))
    _sozluk_listesi(t, "kalemler", ("aciklama",))
    _sozluk_listesi(t, "odeme_plani", ("kosul",))
    _sozluk_listesi(t, "ek_sartlar", ("baslik", "metin"), bos_olabilir=True)
    toplam_oran = Decimal(0)
    for i, o in enumerate(t["odeme_plani"], 1):
        oran = ondalik(o.get("oran"), f"odeme_plani {i} oran")
        if oran <= 0:
            raise Hata(f"odeme_plani {i}: oran > 0 olmalı")
        toplam_oran += oran
    if toplam_oran != 100:
        raise Hata(f"ödeme planı oranlarının toplamı 100 olmalı (şu an {toplam_oran})")
    if t.get("ek_is_saat_ucreti") is not None:
        ondalik(t["ek_is_saat_ucreti"], "ek_is_saat_ucreti", para=True)
    h = hesapla(t)
    if h["ara"] <= 0:
        raise Hata("teklif tutarı sıfır")
    if h["kdv_orani"] == 0 and bos_mu(t.get("kdv_istisna_gerekcesi")):
        raise Hata("KDV %0 ise kdv_istisna_gerekcesi yazılmalı (ör. 'KDVK md. 11/1-a ihracat istisnası'); "
                   "mali müşavirinizle doğrulayın")

    uyarilar = ["Belgeyi göndermeden önce şartları gözden geçirin; büyük tutarlı işlerde avukata, vergi kalemlerini "
                "mali müşavire gösterin."]
    if m["tur"] == "kamu":
        uyarilar.append("Müşteri kamu kurumu: kamu alımı mevzuatı (4734, doğrudan temin) ve kurumun kendi "
                        "sözleşmesi geçerli olabilir. Teklif biçimini kurumdan teyit edin.")
    if t["kisisel_veri"]:
        uyarilar.append("Kişisel veri işlenecek: müşteriyle ayrı bir veri işleme sözleşmesi yapın. Kişisel veriyi yurt "
                        "dışındaki bulut ve yapay zekâ hizmetlerine (Claude, Drive dahil) vermeyin; anonimleştirilmiş "
                        "ya da örnek veriyle çalışın (KVKK md. 9).")
    if para != "TRY":
        uyarilar.append(f"Döviz cinsinden teklif ({t['doviz_istisnasi']}): istisnanın gerçekten uyduğunu mali "
                        "müşavirinizle doğrulayın; fatura TL'ye çevrilerek kesilir.")
    if not s.get("iban"):
        uyarilar.append("saglayici.iban yok: ödeme bilgisi belgede yer almayacak.")
    if kesinti_var(h):
        uyarilar.append("Stopaj/KDV tevkifatı uygulanıyor: oranları ve müşterinin tevkifat sorumlusu olup olmadığını "
                        "mali müşavirinizle doğrulayın.")
    if t.get("yetkili_mahkeme"):
        uyarilar.append("Yetki maddesi (HMK md. 17) yalnız iki taraf da tacir ya da kamu tüzel kişisiyse geçerlidir; "
                        "serbest meslek erbabı ya da esnafsanız bu madde geçersiz olabilir.")
    uyarilar.append("Fikri haklar teslim tutanağındaki beyanla geçer: tutanağı sağlayıcı olarak ıslak ya da güvenli "
                    "elektronik imzayla imzalayın (FSEK md. 52). İmzalı belgeler damga vergisi doğurabilir.")
    return h, uyarilar


# =========================================================================== şartlar (müşteriye giden metin)

def fikri_hak_metni(t: dict, tutanakta: bool = False) -> str:
    ucuncu = ("İşte kullanılan üçüncü kişilere ait bileşenler (açık kaynak kütüphaneler, yazı tipleri, görseller vb.) "
              "kendi lisanslarına tabidir.")
    if t["fikri_mulkiyet"] == "devir":
        if tutanakta:
            return ("Sağlayıcı, bu tutanakta listelenen ve teslim edilen işe ait mali haklardan işleme, çoğaltma, yayma, "
                    "temsil ve işaret, ses ve/veya görüntü nakline yarayan araçlarla umuma iletim haklarını (5846 sayılı "
                    "FSEK md. 21-25), bedelin tamamının ödenmesi şartıyla, süre ve yer sınırı olmaksızın müşteriye "
                    "devreder. Sağlayıcının bu işten önce geliştirdiği ya da işe özgü olmayan genel araç ve kod "
                    "parçaları sağlayıcıda kalır; müşteriye bunlar için, teslim edilen işle birlikte kullanılmak üzere "
                    "süresiz, münhasır olmayan ve bedelsiz çoğaltma ve işleme ruhsatı verilir. " + ucuncu)
        return ("Teslim edilen işe ait mali haklardan işleme, çoğaltma, yayma, temsil ve işaret, ses ve/veya görüntü "
                "nakline yarayan araçlarla umuma iletim hakları (5846 sayılı FSEK md. 21-25), bedelin tamamının "
                "ödenmesi şartıyla, süre ve yer sınırı olmaksızın müşteriye devredilecektir. Devir, iş tamamlandıktan "
                "sonra teslim tutanağındaki devir beyanının sağlayıcı tarafından ıslak ya da güvenli elektronik imzayla "
                "imzalanmasıyla gerçekleşir (FSEK md. 48, 52). Bedelin tamamı ödenene kadar iş yalnız inceleme ve test "
                "amacıyla kullanılabilir. Sağlayıcının bu işten önce geliştirdiği ya da işe özgü olmayan genel araç ve "
                "kod parçaları sağlayıcıda kalır; müşteriye bunlar için, teslim edilen işle birlikte kullanılmak üzere "
                "süresiz, münhasır olmayan ve bedelsiz çoğaltma ve işleme ruhsatı verilir. " + ucuncu)
    ruhsat = ("süre sınırı olmaksızın, münhasır olmayan, devredilemez ve alt ruhsat verilemez; çoğaltma (yükleme, "
              "çalıştırma ve yedekleme dahil; 5846 sayılı FSEK md. 22) ve kendi ihtiyacı için işleme (FSEK md. 21) "
              "ruhsatı")
    if tutanakta:
        return (f"Sağlayıcı, bedelin tamamının ödenmesi şartıyla müşteriye, bu tutanakta listelenen iş için {ruhsat} "
                "verir. Yayma, temsil ve umuma iletim hakları ile diğer mali haklar sağlayıcıda kalır. " + ucuncu)
    return (f"Bedelin tamamı ödendiğinde müşteriye, teslim edilen iş için {ruhsat} verilir. Yayma, temsil ve umuma "
            "iletim hakları ile diğer mali haklar sağlayıcıda kalır. Ruhsat, teslim tutanağındaki ruhsat beyanının "
            "sağlayıcı tarafından ıslak ya da güvenli elektronik imzayla imzalanmasıyla gerçekleşir (FSEK md. 48, 52). "
            "Bedelin tamamı ödenene kadar iş yalnız inceleme ve test amacıyla kullanılabilir. " + ucuncu)


def sartlar(t: dict) -> list[tuple[str, str]]:
    tarih = tarih_oku(t["tarih"], "tarih")
    bitis = tarih + dt.timedelta(days=t["gecerlilik_gun"])
    saat = t.get("ek_is_saat_ucreti")
    para = t.get("para_birimi", "TRY")
    vade = t.get("odeme_vadesi_gun", 7)
    h = hesapla(t)
    gecerlilik = ("Geçerlilik ve onay", f"Bu teklif {tr_tarih(bitis)} tarihine kadar geçerlidir. Kabul bildirimi "
                  "(imzalı kopya ya da e-posta ile açık onay) bu tarihe kadar sağlayıcıya ulaştığında sipariş "
                  "kesinleşir. Bu belgede gün olarak belirtilen süreler takvim günüdür; son gün resmî tatile denk "
                  "gelirse süre izleyen ilk iş gününün sonunda biter.")
    odeme = ("Ödeme ve gecikme", f"Her ödeme, ödeme planındaki koşulun gerçekleşmesinden itibaren {vade} gün içinde "
             "belirtilen hesaba yapılır; bu sürenin bitimiyle müşteri ihtara gerek kalmaksızın temerrüde düşer ve geciken "
             "tutara yasal temerrüt faizi uygulanır. Ödeme 15 günden fazla gecikirse sağlayıcı yazılı bildirimle işi "
             "durdurabilir; takvim gecikme süresi kadar uzar. Fatura ya da serbest meslek makbuzu mevzuattaki sürelerde "
             "düzenlenir."
             + (" Gelir vergisi stopajı ve/veya KDV tevkifatı müşteri tarafından kesilerek vergi dairesine ödenir; "
                "hesaba ödenecek tutarlar ödeme planında ayrıca gösterilmiştir." if kesinti_var(h) else "")
             + (" Döviz cinsinden tutarlar, fatura tarihindeki T.C. Merkez Bankası döviz satış kuru üzerinden Türk "
                "lirasına çevrilerek faturalanır." if para != "TRY" else ""))
    if t.get("ana_teklif_no"):
        maddeler = [gecerlilik,
                    ("Ana teklifle ilişki", f"Bu ek teklif, {t['ana_teklif_no']} numaralı teklifin ekidir. Ana teklifin "
                     "şartları (kabul, hata giderme, fikri haklar, gizlilik ve kişisel veriler dahil) bu ek iş için de "
                     "geçerlidir; çelişki hâlinde bu ek teklif önceliklidir."),
                    odeme]
    else:
        maddeler = [
            gecerlilik,
            ("Kapsam ve ek işler", "Kapsamda yazılı olmayan her iş ek iştir. Ek işler ancak yazılı ek teklif ve onayla "
             "yapılır" + (f"; ek iş saat ücreti {tutar(ondalik(saat, 'ek_is_saat_ucreti', para=True), para)} + KDV'dir."
                          if saat else ".")),
            ("Revizyon", (f"Kabul süresi içinde talep edilen {t['revizyon_hakki']} tur revizyon ücretsizdir. "
                          if t["revizyon_hakki"] else "Teklif ücretsiz revizyon içermez. ")
             + "Revizyon, kapsam içindeki işin düzeltilmesidir; yeni özellik ya da kapsam değişikliği revizyon sayılmaz."),
            ("Müşterinin katkısı", "İş için gereken bilgi, içerik, erişim ve onaylar müşteri tarafından zamanında "
             "sağlanır. Bunlardaki gecikme, takvimi aynı süre kadar öteler."),
            ("Teslim ve kabul", "Teslim, işin müşteriye iletilmesiyle (dosya, erişim bağlantısı ya da kurulum) "
             f"gerçekleşir ve teslim tutanağıyla belgelenir. Müşteri, teslimden itibaren {t['kabul_suresi_gun']} gün "
             "içinde işi gözden geçirir ve varsa ayıpları yazılı olarak bildirir. Bu süre içinde bildirilmeyen açık "
             "ayıplar için iş kabul edilmiş sayılır. Gözden geçirmede fark edilemeyen bir ayıp sonradan ortaya çıkarsa "
             "gecikmeden bildirilir; bildirilmezse iş bu ayıpla birlikte kabul edilmiş sayılır."),
            ("Hata giderme ve destek", (f"Kabulden itibaren {t['garanti_gun']} gün boyunca, kapsam içindeki işte ortaya "
                                        "çıkan hatalar ücretsiz giderilir." if t["garanti_gun"] else
                                        "Kabulden sonra ücretsiz hata giderme süresi yoktur.")
             + (f" {t['destek']}" if t.get("destek") else "")),
            odeme,
            ("Fikri haklar", fikri_hak_metni(t)),
            ("Gizlilik", "Taraflar, iş sırasında öğrendikleri ticari bilgileri gizli tutar; bu yükümlülük iş bittikten "
             "sonra da sürer. Sağlayıcı, müşterinin izni olmadan işi referans olarak yayımlamaz."),
        ]
        if t["kisisel_veri"]:
            maddeler.append(("Kişisel veriler", "İş kapsamında müşteriye ait kişisel veriler, 6698 sayılı KVKK'ya uygun "
                             "olarak yalnız müşterinin talimatıyla ve iş amacıyla sınırlı işlenir; md. 12'deki güvenlik "
                             "tedbirleri alınır ve iş bitince veriler iade edilir ya da silinir. Kişisel veriler yurt "
                             "dışındaki bulut ve yapay zekâ hizmetlerine aktarılmaz; iş anonimleştirilmiş ya da örnek "
                             "veriyle yürütülür. Aktarım zorunlu olursa KVKK md. 9'daki koşullar sağlanmadan aktarım "
                             "yapılmaz. Sağlayıcı, bir veri ihlalini öğrendiğinde müşteriye gecikmeksizin bildirir. "
                             "Ayrıntılar ayrı bir veri işleme sözleşmesiyle düzenlenir."))
        maddeler += [
            ("Sorumluluk", "Sağlayıcının bu işten doğan toplam sorumluluğu, kasıt ve ağır ihmal hâlleri dışında, "
             "müşterinin ödediği bedelle sınırlıdır; bu hâller dışında dolaylı zararlardan (kâr kaybı, veri kaybı) "
             "sağlayıcı sorumlu değildir."),
            ("Sözleşmenin sona ermesi", "Müşteri iş tamamlanmadan sözleşmeyi yazılı bildirimle feshedebilir. Bu durumda "
             "fesih tarihine kadar yapılan işin bedeli, yapılmış giderler ve 6098 sayılı TBK md. 484 uyarınca "
             "sağlayıcının diğer zararları ödenir; alınmış ödemeler bunlara mahsup edilir."),
            ("Bildirimler", "Bildirimler bu belgedeki e-posta adreslerine yapılır; adres değişikliği bildirilene kadar "
             "eski adrese yapılan bildirim geçerlidir. Kanunun özel bir şekil öngördüğü ihbarlar o şekle uygun yapılır."),
        ]
        if t.get("yetkili_mahkeme"):
            maddeler.append(("Uyuşmazlık", f"Uyuşmazlıklarda {t['yetkili_mahkeme']} mahkemeleri ve icra daireleri "
                             "yetkilidir."))
        maddeler.append(("Bütünlük", "Bu teklif, kabulüyle tarafların sözleşmesi olur. Değişiklikler yazılı yapılır."))
    for ek in t.get("ek_sartlar") or []:
        maddeler.append((ek["baslik"], ek["metin"]))
    return maddeler


# =========================================================================== DOCX

def _docx():
    try:
        import docx  # noqa: F401
        from docx import Document
        from docx.enum.table import WD_TABLE_ALIGNMENT
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        from docx.oxml import OxmlElement
        from docx.oxml.ns import qn
        from docx.shared import Cm, Pt, RGBColor
    except ImportError:
        raise Hata("python-docx kurulu değil: pip install python-docx")
    return Document, WD_TABLE_ALIGNMENT, WD_ALIGN_PARAGRAPH, OxmlElement, qn, Cm, Pt, RGBColor


class Belge:
    """Sade, tek yazı tipli (Arial; PDF'te gömülü) iş belgesi."""

    def __init__(self, baslik: str, taslak: bool = False):
        (Document, self.TA, self.PA, self.Ox, self.qn, Cm, self.Pt, RGB) = _docx()
        self.RGB = RGB
        self.d = Document()
        bolum = self.d.sections[0]
        bolum.page_height, bolum.page_width = Cm(29.7), Cm(21.0)
        for kenar in ("left_margin", "right_margin"):
            setattr(bolum, kenar, Cm(2.0))
        bolum.top_margin, bolum.bottom_margin = Cm(1.8), Cm(1.8)
        normal = self.d.styles["Normal"]
        normal.font.size = self.Pt(9.5)
        normal.paragraph_format.space_after = self.Pt(3)
        for ad in ("Normal", "Heading 1", "Heading 2", "List Bullet"):
            st = self.d.styles[ad]
            st.font.name = "Arial"
            rfonts = st.element.get_or_add_rPr().get_or_add_rFonts()
            for oz in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
                rfonts.attrib.pop(self.qn(f"w:{oz}"), None)
            for oz in ("ascii", "hAnsi", "eastAsia", "cs"):
                rfonts.set(self.qn(f"w:{oz}"), "Arial")
            if ad.startswith("Heading"):
                st.font.color.rgb = RGB(0x1F, 0x3A, 0x5F)
                st.paragraph_format.keep_with_next = True
        self.d.styles["Heading 1"].font.size = self.Pt(16)
        self.d.styles["Heading 2"].font.size = self.Pt(11)
        self._altbilgi(baslik)
        if taslak:   # her sayfanın üst bilgisinde
            p = self.d.sections[0].header.paragraphs[0]
            p.alignment = self.PA.CENTER
            r = p.add_run("TASLAK — müşteriye gönderilmez")
            r.bold, r.font.color.rgb = True, RGB(0xC0, 0x00, 0x00)

    def _alan(self, paragraf, kod: str):
        r = paragraf.add_run()
        r.font.size = self.Pt(8)
        for tur, metin in (("begin", None), (None, kod), ("separate", None), (None, "1"), ("end", None)):
            if tur:
                e = self.Ox("w:fldChar")
                e.set(self.qn("w:fldCharType"), tur)
            elif metin == kod:
                e = self.Ox("w:instrText")
                e.set(self.qn("xml:space"), "preserve")
                e.text = f" {kod} "
            else:
                e = self.Ox("w:t")
                e.text = metin
            r._r.append(e)

    def _altbilgi(self, baslik: str):
        p = self.d.sections[0].footer.paragraphs[0]
        p.alignment = self.PA.CENTER
        r = p.add_run(f"{baslik} · Sayfa ")
        r.font.size = self.Pt(8)
        self._alan(p, "PAGE")
        p.add_run(" / ").font.size = self.Pt(8)
        self._alan(p, "NUMPAGES")

    def baslik(self, metin: str):
        self.d.add_heading(metin, level=1)

    def alt_baslik(self, metin: str):
        self.d.add_heading(metin, level=2)

    def paragraf(self, metin: str, kalin: bool = False, kucuk: bool = False):
        p = self.d.add_paragraph()
        r = p.add_run(metin)
        r.bold = kalin
        if kucuk:
            r.font.size = self.Pt(8)
        return p

    def madde(self, metin: str):
        self.d.add_paragraph(metin, style="List Bullet")

    def _satir_ozelligi(self, satir, ad: str):
        trpr = satir._tr.get_or_add_trPr()
        e = self.Ox(f"w:{ad}")
        e.set(self.qn("w:val"), "true")
        trpr.append(e)

    def tablo(self, basliklar: list[str], satirlar: list[list[str]], genislik: list[float] | None = None,
              sag: set[int] | None = None, kalin_son: int = 0, ozet_son: int = 0):
        """ozet_son: son N satırda etiket (sondan ikinci hücre) soldaki hücrelerle birleşir, sağa yaslanır."""
        from docx.shared import Cm
        sag = sag or set()
        tb = self.d.add_table(rows=1, cols=len(basliklar))
        tb.style = "Table Grid"
        tb.alignment = self.TA.CENTER
        tb.autofit = False
        self._satir_ozelligi(tb.rows[0], "tblHeader")   # sayfa bölünürse başlık tekrar eder
        for i, b in enumerate(basliklar):
            hucre = tb.rows[0].cells[i]
            hucre.text = ""
            r = hucre.paragraphs[0].add_run(b)
            r.bold = True
            golge = self.Ox("w:shd")
            golge.set(self.qn("w:val"), "clear")
            golge.set(self.qn("w:fill"), "E8EEF5")
            hucre._tc.get_or_add_tcPr().append(golge)
        for n, satir in enumerate(satirlar):
            tr = tb.add_row()
            self._satir_ozelligi(tr, "cantSplit")
            hucreler = tr.cells
            kalin = n >= len(satirlar) - kalin_son
            if n >= len(satirlar) - ozet_son and len(satir) > 2:
                birlesik = hucreler[0].merge(hucreler[len(satir) - 2])
                birlesik.text = ""
                p = birlesik.paragraphs[0]
                p.alignment = self.PA.RIGHT
                p.add_run(str(satir[-2])).bold = kalin
                son = hucreler[len(satir) - 1]
                son.text = ""
                son.paragraphs[0].alignment = self.PA.RIGHT
                son.paragraphs[0].add_run(str(satir[-1])).bold = kalin
                continue
            for i, v in enumerate(satir):
                hucreler[i].text = ""
                p = hucreler[i].paragraphs[0]
                r = p.add_run(str(v))
                r.bold = kalin
                if i in sag:
                    p.alignment = self.PA.RIGHT
        if genislik:
            izgara = tb._tbl.tblGrid
            for i, g in enumerate(genislik):
                izgara.gridCol_lst[i].w = Cm(g)
            for satir in tb.rows:
                for i, g in enumerate(genislik):
                    if i < len(satir.cells):
                        satir.cells[i].width = Cm(g)
        self.d.add_paragraph()
        return tb

    def imza(self, sol: str, sag: str):
        self.tablo([sol, sag], [["Ad soyad:\n\nUnvan:\n\nTarih:\n\nİmza:\n\n", "Ad soyad:\n\nUnvan:\n\nTarih:\n\nİmza:\n\n"]],
                   genislik=[8.5, 8.5])

    def kaydet(self, yol: Path):
        yol.parent.mkdir(parents=True, exist_ok=True)
        self.d.save(yol)


def pdf_yap(docx_yolu: Path) -> Path:
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        raise Hata("PDF için LibreOffice (soffice) gerekli; DOCX üretildi: " + str(docx_yolu))
    with tempfile.TemporaryDirectory() as profil:
        p = subprocess.run([soffice, f"-env:UserInstallation=file://{profil}", "--headless", "--convert-to", "pdf",
                            "--outdir", str(docx_yolu.parent), str(docx_yolu)], capture_output=True, text=True, timeout=180)
    pdf = docx_yolu.with_suffix(".pdf")
    if p.returncode != 0 or not pdf.exists():
        raise Hata("PDF üretilemedi: " + (p.stderr or p.stdout)[-400:])
    return pdf


# =========================================================================== belgeler

def taraf_satirlari(x: dict, vergi: bool = True) -> list[str]:
    s = [x["ad"]]
    if x.get("yetkili"):
        s.append(f"Yetkili: {x['yetkili']}")
    if x.get("adres"):
        s.append(x["adres"])
    if vergi and (x.get("vergi_dairesi") or x.get("vergi_no")):
        s.append(f"Vergi dairesi / no: {x.get('vergi_dairesi') or '—'} / {x.get('vergi_no') or '—'}")
    iletisim = " · ".join(v for v in (x.get("eposta"), x.get("telefon")) if v)
    if iletisim:
        s.append(iletisim)
    return s


def fiyat_satirlari(h: dict) -> tuple[list[list[str]], int]:
    p = h["para"]
    satirlar = [[k["aciklama"], f"{k['_miktar'].normalize():f}".replace(".", ","), k.get("birim") or "adet",
                 tutar(k["_fiyat"], p), tutar(k["_tutar"], p)] for k in h["satirlar"]]
    ozet = [["Ara toplam", tutar(h["ara"], p)]]
    if h["indirim"]:
        ozet += [["İndirim", "-" + tutar(h["indirim"], p)], ["KDV matrahı", tutar(h["matrah"], p)]]
    ozet.append([f"KDV (%{h['kdv_orani'].normalize():f})", tutar(h["kdv"], p)])
    ozet.append(["Genel toplam (KDV dahil)", tutar(h["genel"], p)])
    if h["tevkifat"]:
        ozet.append(["KDV tevkifatı (müşteri vergi dairesine öder)", "-" + tutar(h["tevkifat"], p)])
    if h["stopaj"]:
        ozet.append([f"Gelir vergisi stopajı (%{h['stopaj_orani'].normalize():f}, müşteri vergi dairesine öder)",
                     "-" + tutar(h["stopaj"], p)])
    if kesinti_var(h):
        ozet.append(["Sağlayıcının hesabına ödenecek", tutar(h["net"], p)])
    return satirlar + [["", "", "", a, b] for a, b in ozet], len(ozet)


def odeme_tablosu(b: "Belge", t: dict, h: dict):
    plan, para = t["odeme_plani"], h["para"]
    oranlar = [f"%{ondalik(o['oran'], 'oran').normalize():f}" for o in plan]
    brut = odeme_tutarlari(h, plan)
    if kesinti_var(h):
        net = odeme_tutarlari(h, plan, "net")
        b.tablo(["Oran", "Brüt (KDV dahil)", "Hesaba ödenecek", "Koşul"],
                [[r, tutar(x, para), tutar(n, para), o["kosul"]] for r, x, n, o in zip(oranlar, brut, net, plan)],
                genislik=[1.6, 3.6, 3.6, 8.2], sag={0, 1, 2})
    else:
        b.tablo(["Oran", "Tutar (KDV dahil)", "Koşul"],
                [[r, tutar(x, para), o["kosul"]] for r, x, o in zip(oranlar, brut, plan)],
                genislik=[2, 4.5, 10.5], sag={0, 1})


def teklif_belgesi(t: dict, hedef_klasor: Path, taslak: bool = False) -> tuple[Path, Path]:
    h, _ = dogrula_teklif(t)
    s, m = t["saglayici"], t["musteri"]
    ek = bool(t.get("ana_teklif_no"))
    tur_adi = "EK İŞ / DEĞİŞİKLİK TEKLİFİ" if ek else "FİYAT TEKLİFİ"
    tarih = tarih_oku(t["tarih"], "tarih")
    b = Belge(f"{tur_adi} {t['teklif_no']}", taslak)
    b.baslik(tur_adi)
    b.tablo(["Teklif no", "Tarih", "Geçerlilik"],
            [[t["teklif_no"] + (f" (ana teklif: {t['ana_teklif_no']})" if ek else ""), tr_tarih(tarih),
              tr_tarih(tarih + dt.timedelta(days=t["gecerlilik_gun"]))]], genislik=[7, 5, 5])
    b.tablo(["Teklifi veren", "Teklif verilen"], [["\n".join(taraf_satirlari(s)), "\n".join(taraf_satirlari(m))]],
            genislik=[8.5, 8.5])
    b.alt_baslik("1. İşin tanımı")
    b.paragraf(t["is_tanimi"])
    b.alt_baslik("2. Kapsam")
    for x in t["kapsam"]:
        b.madde(x)
    b.paragraf("Kapsam dışı:", kalin=True)
    for x in t["kapsam_disi"]:
        b.madde(x)
    b.alt_baslik("3. Teslim edilecekler")
    for x in t["teslim_edilecekler"]:
        b.madde(x)
    b.alt_baslik("4. Takvim")
    b.tablo(["Aşama", "Süre / tarih"], [[a["asama"], a["sure"]] for a in t["takvim"]], genislik=[11, 6])
    if t.get("takvim_notu"):
        b.paragraf(t["takvim_notu"], kucuk=True)
    b.alt_baslik("5. Fiyat")
    satirlar, ozet_sayisi = fiyat_satirlari(h)
    b.tablo(["Kalem", "Miktar", "Birim", "Birim fiyat", "Tutar"], satirlar, genislik=[7.2, 1.6, 1.8, 3.2, 3.2],
            sag={1, 3, 4}, kalin_son=1, ozet_son=ozet_sayisi)
    if h["kdv_orani"] == 0:
        b.paragraf(f"KDV istisnası: {t['kdv_istisna_gerekcesi']}", kucuk=True)
    b.alt_baslik("6. Ödeme planı")
    odeme_tablosu(b, t, h)
    if s.get("iban"):
        b.paragraf(f"Ödeme hesabı: {s.get('banka') or ''} {s['iban']} · Alıcı: {s.get('hesap_sahibi') or s['ad']}"
                   .replace("  ", " "))
    b.alt_baslik("7. Şartlar")
    for i, (bas, metin) in enumerate(sartlar(t), 1):
        p = b.d.add_paragraph()
        p.add_run(f"7.{i} {bas}. ").bold = True
        p.add_run(metin)
    b.alt_baslik("8. Onay")
    b.paragraf("Bu teklifi yukarıdaki şartlarla kabul ediyoruz.").paragraph_format.keep_with_next = True
    b.imza("Teklifi veren", "Teklifi kabul eden (müşteri)")
    hedef = hedef_klasor / f"{t['teklif_no']}{'-TASLAK' if taslak else ''}.docx"
    b.kaydet(hedef)
    return hedef, pdf_yap(hedef)


def kapi_calistir(is_klasoru: Path) -> tuple[int, str]:
    if not KAPI.exists():
        raise Hata(f"teslim kapısı betiği bulunamadı: {KAPI}")
    p = subprocess.run([sys.executable, "-I", str(KAPI), "--is", str(is_klasoru)], capture_output=True, text=True,
                       timeout=3600)
    rapor = is_klasoru / "TESLIM_KONTROL.md"
    return p.returncode, (rapor.read_text(encoding="utf-8") if rapor.exists() else p.stdout)


def bolum_maddeleri(md: str, baslik: str) -> list[str]:
    m = re.search(rf"^## {re.escape(baslik)}\s*$(.*?)(?=^## |\Z)", md, re.M | re.S)
    if not m:
        return []
    govde = re.sub(r"<!--.*?-->", "", m.group(1), flags=re.S)
    return [re.sub(r"^\s*(?:[-*]|\d+\.)\s*(?:\[[ xX]\]\s*)?", "", s).strip() for s in govde.splitlines()
            if re.match(r"\s*(?:[-*]|\d+\.)\s*\S", s)]


def teslim_dosyalari(cikti: Path) -> list[Path]:
    """ciktilar/ altındaki gerçek dosyalar; gizli dosyalar (.DS_Store, .git/...) ve bağlar hariç."""
    if not cikti.is_dir():
        return []
    return sorted(p for p in cikti.rglob("*") if p.is_file() and not p.is_symlink()
                  and not any(parca.startswith(".") for parca in p.relative_to(cikti).parts))


def sha256_dosya(yol: Path) -> str:
    h = hashlib.sha256()
    with yol.open("rb") as f:
        for parca in iter(lambda: f.read(1 << 20), b""):
            h.update(parca)
    return h.hexdigest()


def teslim_belgesi(is_klasoru: Path, teklif: dict, teslim_no: str, tarih: dt.date, acik: list[str],
                   taslak: bool = False) -> tuple[Path, Path]:
    if not GUVENLI_NO.fullmatch(teslim_no):
        raise Hata("tutanak no harf, rakam, '-', '_' ve '.' içermeli")
    h, _ = dogrula_teklif(teklif)
    if teklif.get("ana_teklif_no"):
        raise Hata("teslim tutanağı ana teklifle (--teklif T-...) üretilir; ek işleri --acik ya da kapsamda belirtin")
    cikti = is_klasoru / "ciktilar"
    if not teslim_dosyalari(cikti):
        raise Hata("ciktilar/ boş: teslim edilecek dosya yok")
    kod, rapor = kapi_calistir(is_klasoru)
    if kod != 0 and not taslak:
        durum = {2: "kesin hata var", 3: "elle onay bekleyen kontrol var"}.get(kod, f"betik hatası ({kod})")
        raise Hata(f"teslim kapısı geçmedi ({durum}). Önce teslim-kontrolu kurallarıyla düzeltin; "
                   f"rapor: {is_klasoru / 'TESLIM_KONTROL.md'}")
    dosyalar = teslim_dosyalari(cikti)   # kapıdan SONRA: özetler kapının gördüğü dosyalara ait
    ozet = re.search(r"✅ (\d+) geçti · ❌ (\d+) kaldı · ⚠️ (\d+) uyarı · 👁️ (\d+)", rapor)
    is_md = (is_klasoru / "IS.md").read_text(encoding="utf-8") if (is_klasoru / "IS.md").exists() else ""
    kriterler = [k for k in bolum_maddeleri(is_md, "Kabul kriterleri") if k]

    s, m = teklif["saglayici"], teklif["musteri"]
    b = Belge(f"TESLİM TUTANAĞI {teslim_no}", taslak)
    b.baslik("TESLİM TUTANAĞI")
    b.tablo(["Tutanak no", "Teslim tarihi", "İlgili teklif"], [[teslim_no, tr_tarih(tarih), teklif["teklif_no"]]],
            genislik=[6, 5, 6])
    b.tablo(["Teslim eden", "Teslim alan"], [["\n".join(taraf_satirlari(s, vergi=False)),
                                              "\n".join(taraf_satirlari(m, vergi=False))]], genislik=[8.5, 8.5])
    b.alt_baslik("1. İş")
    b.paragraf(teklif["is_tanimi"])
    b.alt_baslik("2. Teslim edilen dosyalar")
    b.paragraf("Her dosyanın SHA-256 özeti aşağıdadır. Teslim alınan dosyanın değişmediği bu özetle doğrulanabilir: "
               "Windows'ta certutil -hashfile <dosya> SHA256, macOS/Linux'ta shasum -a 256 <dosya>.", kucuk=True)
    satirlar = [[d.relative_to(cikti).as_posix(), f"{d.stat().st_size:,}".replace(",", ".") + " B", sha256_dosya(d)]
                for d in dosyalar]
    tb = b.tablo(["Dosya", "Boyut", "SHA-256"], satirlar, genislik=[5.2, 2.3, 9.5], sag={1})
    for satir in tb.rows[1:]:
        for run in satir.cells[2].paragraphs[0].runs:
            run.font.size = b.Pt(6.5)
    b.alt_baslik("3. Kalite kontrol")
    if kod == 0:
        b.paragraf(f"Teslim edilen dosyalar, teslimden önce otomatik kalite kontrolünden geçmiş ve elle kontrolleri "
                   f"yapılmıştır ({tr_tarih(dt.date.today())}"
                   + (f"; {ozet.group(1)} otomatik kontrol)." if ozet else ")."))
    else:
        b.paragraf("TASLAK: teslim kontrolü henüz geçmedi"
                   + (f" ({ozet.group(2)} kesin hata, {ozet.group(4)} elle onay bekliyor)." if ozet else "."), kalin=True)
    if kriterler:
        b.paragraf("Kabul kriterleri:", kalin=True)
        for k in kriterler:
            b.madde(k)
    if acik:
        b.paragraf("Bilinen sınırlar / açık kalanlar:", kalin=True)
        for a in acik:
            b.madde(a)
    b.alt_baslik("4. Kabul")
    kabul_bitis = tarih + dt.timedelta(days=teklif["kabul_suresi_gun"])
    metin = (f"Müşteri, teslim edilen işi {tr_tarih(kabul_bitis)} tarihine kadar ({teklif['kabul_suresi_gun']} takvim "
             "günü; son gün resmî tatile denk gelirse izleyen ilk iş günü) gözden geçirir ve varsa ayıpları yazılı "
             "olarak bildirir. Bu süre içinde bildirilmeyen açık ayıplar için iş kabul edilmiş sayılır. Gözden "
             "geçirmede fark edilemeyen bir ayıp sonradan ortaya çıkarsa gecikmeden bildirilir; bildirilmezse iş bu "
             "ayıpla birlikte kabul edilmiş sayılır.")
    if teklif["garanti_gun"]:
        metin += (f" Ücretsiz hata giderme süresi kabulden itibaren {teklif['garanti_gun']} gündür "
                  f"(kabul {tr_tarih(kabul_bitis)} tarihinde gerçekleşirse son gün "
                  f"{tr_tarih(kabul_bitis + dt.timedelta(days=teklif['garanti_gun']))}).")
    b.paragraf(metin)
    b.alt_baslik("5. Fikri haklar")
    b.paragraf(fikri_hak_metni(teklif, tutanakta=True))
    b.paragraf("Bu beyan, sağlayıcı tarafından ıslak ya da güvenli elektronik imzayla imzalandığında hüküm doğurur "
               "(5846 sayılı FSEK md. 52).", kucuk=True)
    b.alt_baslik("6. Ödeme")
    son = teklif["odeme_plani"][-1]
    oran = f"%{ondalik(son['oran'], 'oran').normalize():f}"
    if kesinti_var(h):
        b.paragraf(f"Ödeme planına göre son taksit: {oran}; brüt {tutar(odeme_tutarlari(h, teklif['odeme_plani'])[-1], h['para'])} "
                   f"(KDV dahil), sağlayıcının hesabına ödenecek {tutar(odeme_tutarlari(h, teklif['odeme_plani'], 'net')[-1], h['para'])} "
                   f"({son['kosul']}).")
    else:
        b.paragraf(f"Ödeme planına göre son taksit: {oran}, "
                   f"{tutar(odeme_tutarlari(h, teklif['odeme_plani'])[-1], h['para'])} KDV dahil ({son['kosul']}).")
    b.alt_baslik("7. İmzalar")
    son_p = b.paragraf("Taraflar, yukarıda listelenen dosyaların teslim edildiğini ve bu tutanaktaki "
                                 "beyanları imzalarıyla onaylar.")
    son_p.paragraph_format.keep_with_next = True
    b.imza("Teslim eden (sağlayıcı)", "Teslim alan (müşteri)")
    klasor = is_klasoru / "teslim"
    hedef = klasor / f"{teslim_no}{'-TASLAK' if taslak else ''}.docx"
    b.kaydet(hedef)
    return hedef, pdf_yap(hedef)


# =========================================================================== numaralama ve örnek

def sonraki_no(isler: Path, yil: int, onek: str = "T") -> str:
    kayit = isler / KAYIT
    sayilar = []
    if kayit.exists():
        for s in kayit.read_text(encoding="utf-8").splitlines():
            m = re.match(rf"{onek}-{yil}-(\d{{3,}}),", s)
            if m:
                sayilar.append(int(m.group(1)))
    for j in isler.glob("*/teklif/*.json"):
        m = re.fullmatch(rf"{onek}-{yil}-(\d{{3,}})", j.stem)
        if m:
            sayilar.append(int(m.group(1)))
    return f"{onek}-{yil}-{max(sayilar, default=0) + 1:03d}"


def kaydet_no(isler: Path, no: str, tarih: str):
    kayit = isler / KAYIT
    satirlar = kayit.read_text(encoding="utf-8").splitlines() if kayit.exists() else ["no,tarih"]
    if not any(s.startswith(no + ",") for s in satirlar):
        satirlar.append(f"{no},{tarih}")
        kayit.write_text("\n".join(satirlar) + "\n", encoding="utf-8")


GIZLI_YOLLAR = ("ciktilar/", "kaynaklar/", "teklif/", "teslim/", "TESLIM_KONTROL.md")


def is_klasorunu_gizle(is_klasoru: Path) -> Path:
    """Satılan işin müşteri dosyaları depoya girmesin: iş klasörüne .gitignore yazar (eksik satırları ekler)."""
    yol = is_klasoru / ".gitignore"
    mevcut = yol.read_text(encoding="utf-8").splitlines() if yol.exists() else []
    eksik = [y for y in GIZLI_YOLLAR if y not in mevcut]
    if eksik:
        bas = [] if mevcut else ["# Satılan iş: müşteri dosyaları depoya girmez (teklif-ve-teslim). Kopyalar kullanıcıdadır."]
        yol.write_text("\n".join(mevcut + bas + eksik) + "\n", encoding="utf-8")
    return yol


def ornek(is_klasoru: Path, ek: str | None = None) -> Path:
    if ek is not None and not GUVENLI_NO.fullmatch(ek):
        raise Hata("--ek geçerli bir teklif no olmalı")
    isler = is_klasoru.parent
    bugun = dt.date.today()
    no = sonraki_no(isler, bugun.year, "E" if ek else "T")
    saglayici_dosyasi = isler / SAGLAYICI
    saglayici = (json.loads(saglayici_dosyasi.read_text(encoding="utf-8")) if saglayici_dosyasi.exists() else
                 {"ad": BOS, "adres": BOS, "vergi_dairesi": BOS, "vergi_no": BOS, "eposta": BOS, "telefon": BOS,
                  "banka": BOS, "iban": BOS, "hesap_sahibi": BOS})
    t = {
        "teklif_no": no, "tarih": bugun.isoformat(), "gecerlilik_gun": 15, "para_birimi": "TRY",
        "saglayici": saglayici,
        "musteri": {"ad": BOS, "tur": "‹doldurun: sirket / sahis_isletmesi / kamu›", "yetkili": BOS, "adres": BOS,
                    "vergi_dairesi": BOS, "vergi_no": BOS, "eposta": BOS, "telefon": BOS},
        "is_tanimi": BOS,
        "kapsam": [BOS], "kapsam_disi": [BOS], "teslim_edilecekler": [BOS],
        "takvim": [{"asama": BOS, "sure": BOS}],
        "kalemler": [{"aciklama": BOS, "miktar": 1, "birim": "adet", "birim_fiyat": 0}],
        "indirim": 0, "kdv_orani": 20, "stopaj_orani": 0,
        "odeme_plani": [{"oran": 50, "kosul": "Sipariş onayında"},
                        {"oran": 50, "kosul": "Kabulde (tutanağın imzalanması ya da kabul süresinin bildirimsiz "
                                              "dolması, hangisi önceyse)"}],
        "odeme_vadesi_gun": 7,
        "revizyon_hakki": 2, "kabul_suresi_gun": 7, "garanti_gun": 30, "destek": "",
        "ek_is_saat_ucreti": None, "fikri_mulkiyet": "‹doldurun: devir / lisans›",
        "kisisel_veri": "‹doldurun: true / false (tırnaksız)›", "yetkili_mahkeme": "",
        "ek_sartlar": [],
    }
    if ek:
        t["ana_teklif_no"] = ek
    hedef = is_klasoru / "teklif" / f"{no}.json"
    if hedef.exists():
        raise Hata(f"zaten var: {hedef}")
    hedef.parent.mkdir(parents=True, exist_ok=True)
    is_klasorunu_gizle(is_klasoru)
    hedef.write_text(json.dumps(t, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    kaydet_no(isler, no, bugun.isoformat())
    return hedef


# =========================================================================== komut satırı

def json_oku(yol: Path) -> dict:
    try:
        return json.loads(yol.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise Hata(f"bulunamadı: {yol}")
    except (json.JSONDecodeError, UnicodeDecodeError) as e:
        raise Hata(f"{yol} okunamadı: {e}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Teklif ve teslim belgeleri")
    alt = ap.add_subparsers(dest="komut", required=True)
    o = alt.add_parser("ornek", help="iş klasörüne doldurulacak teklif taslağı yaz")
    o.add_argument("is_klasoru")
    o.add_argument("--ek", metavar="ANA_TEKLIF_NO", help="ek iş / değişiklik teklifi")
    for ad in ("hesap", "teklif"):
        p = alt.add_parser(ad)
        p.add_argument("json")
        if ad == "teklif":
            p.add_argument("--taslak", action="store_true")
    t = alt.add_parser("teslim", help="teslim tutanağı (teslim kapısı geçtikten sonra)")
    t.add_argument("is_klasoru")
    t.add_argument("--teklif", required=True, help="iş klasörüne göre ya da mutlak teklif JSON yolu")
    t.add_argument("--no", help="tutanak no (varsayılan: teklif no + '-TT')")
    t.add_argument("--tarih", default=dt.date.today().isoformat())
    t.add_argument("--acik", action="append", default=[], help="bilinen sınır / açık kalan madde (tekrarlanabilir)")
    t.add_argument("--taslak", action="store_true")
    a = ap.parse_args(argv)
    try:
        if a.komut == "ornek":
            yol = ornek(Path(a.is_klasoru).resolve(), a.ek)
            print(f"yazıldı: {yol}\n'‹doldurun' yazan bütün alanları doldurun, sonra: belge.py teklif {yol}\n"
                  f"Numara kaydı: {yol.parents[2] / KAYIT} (commit edin)")
        elif a.komut == "hesap":
            h = hesapla(json_oku(Path(a.json)))
            satirlar, _ = fiyat_satirlari(h)
            for s in satirlar:
                print(" | ".join(x for x in s if x))
        elif a.komut == "teklif":
            yol = Path(a.json).resolve()
            t_ = json_oku(yol)
            _, uyarilar = dogrula_teklif(t_)
            if t_["teklif_no"] != yol.stem:
                raise Hata(f"teklif_no ({t_['teklif_no']}) dosya adıyla ({yol.stem}) aynı olmalı; "
                           "başka bir teklifin belgesinin üzerine yazılmasın")
            if yol.parent.name == "teklif":
                is_klasorunu_gizle(yol.parent.parent)
            d, p = teklif_belgesi(t_, yol.parent, a.taslak)
            print(f"DOCX: {d}\nPDF:  {p}")
            for u in uyarilar:
                print("UYARI:", u)
        elif a.komut == "teslim":
            is_k = Path(a.is_klasoru).resolve()
            ty = Path(a.teklif)
            ty = ty if ty.is_absolute() else is_k / ty
            t_ = json_oku(ty)
            is_klasorunu_gizle(is_k)
            d, p = teslim_belgesi(is_k, t_, a.no or f"{t_.get('teklif_no', 'X')}-TT", tarih_oku(a.tarih, "--tarih"),
                                  a.acik, a.taslak)
            print(f"DOCX: {d}\nPDF:  {p}")
            print("UYARI: Tutanaktaki fikri hak beyanını sağlayıcı olarak ıslak ya da güvenli elektronik imzayla "
                  "imzalayın; müşteri de imzalasın.")
        return 0
    except Hata as e:
        print(f"HATA: {e}", file=sys.stderr)
        return 2
    except (KeyError, TypeError, AttributeError, ValueError) as e:
        print(f"HATA: teklif dosyasının yapısı beklenenden farklı ({type(e).__name__}: {e}). "
              "Önce 'belge.py teklif' doğrulamasını çalıştırın.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
