# -*- coding: utf-8 -*-
"""el-Mustasfâ girişinin iki şeması (PNG, siyah-gri, baskıya uygun).

Çalıştırma:  python3 -I ciz.py   (bu klasöre dort_kutup.png ve ilimler.png yazar)
Yazı tipleri skill'in assets/fonts klasöründen alınır.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BURA = Path(__file__).resolve().parent
FONT = BURA.parents[2] / ".claude/skills/islami-kitap/assets/fonts"
SIYAH, KOYU, ORTA, ACIK, ZEMIN = (0, 0, 0), (60, 60, 60), (120, 120, 120), (200, 200, 200), (242, 242, 242)


def f(boy, kalin=False, italik=False, ar=False):
    if ar:
        return ImageFont.truetype(str(FONT / ("Amiri-Bold.ttf" if kalin else "Amiri-Regular.ttf")), boy)
    ad = "GentiumBookPlus-" + ("Bold" if kalin else "") + ("Italic" if italik else "")
    return ImageFont.truetype(str(FONT / ((ad if ad != "GentiumBookPlus-" else "GentiumBookPlus-Regular") + ".ttf")), boy)


def yazi(d, xy, metin, font, renk=SIYAH, hiza="mm", ar=False):
    kw = {"direction": "rtl", "language": "ar"} if ar else {}
    d.text(xy, metin, font=font, fill=renk, anchor=hiza, **kw)


def satirlar(d, x, y, liste, font, renk=SIYAH, ara=1.25):
    """Ortalanmış çok satırlı yazı; son satırın altını döndürür."""
    for s in liste:
        yazi(d, (x, y), s, font, renk, "ma")
        y += int(font.size * ara)
    return y


def kutu(d, x0, y0, x1, y1, dolgu=ZEMIN, cizgi=KOYU, kalinlik=3, r=18):
    d.rounded_rectangle((x0, y0, x1, y1), radius=r, fill=dolgu, outline=cizgi, width=kalinlik)


def rozet(d, x, y, no, r=30):
    d.ellipse((x - r, y - r, x + r, y + r), fill=SIYAH)
    yazi(d, (x, y + 2), str(no), f(36, kalin=True), (255, 255, 255))


def ok(d, a, b, kalinlik=4, renk=KOYU, uc=18):
    import math
    d.line((a, b), fill=renk, width=kalinlik)
    aci = math.atan2(b[1] - a[1], b[0] - a[0])
    for s in (-0.45, 0.45):
        d.line((b, (b[0] - uc * math.cos(aci + s), b[1] - uc * math.sin(aci + s))), fill=renk, width=kalinlik)


def dort_kutup():
    W, H = 1800, 1520
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    yazi(d, (W // 2, 50), "Usûlün dört kutbu: meyve teşbihi", f(54, kalin=True))
    yazi(d, (W // 2, 112), "قُطْبُ الثَّمَرَةِ ، الْمُثْمِرِ ، طُرُقِ الِاسْتِثْمَارِ ، الْمُسْتَثْمِرِ", f(40, ar=True), ORTA, ar=True)

    # ağaç: gövde ve kökler (kutup 2), taç ve meyveler (kutup 1)
    gx = 640
    d.polygon([(gx - 55, 1250), (gx + 55, 1250), (gx + 38, 720), (gx - 38, 720)], fill=(90, 90, 90))
    for dx in (-190, -95, 95, 190):
        d.line(((gx + dx * 0.25, 1240), (gx + dx, 1330)), fill=(90, 90, 90), width=16)
    d.line(((150, 1255), (1130, 1255)), fill=ACIK, width=6)
    d.ellipse((260, 230, 1020, 800), fill=(225, 225, 225), outline=ORTA, width=4)
    meyveler = [(420, 420), (560, 330), (720, 350), (860, 440), (480, 580), (640, 520), (800, 600), (620, 690)]
    for mx, my in meyveler:
        d.ellipse((mx - 34, my - 34, mx + 34, my + 34), fill=(40, 40, 40))
        d.ellipse((mx - 14, my - 24, mx - 2, my - 12), fill=(150, 150, 150))

    # devşiren (kutup 4): basit insan simgesi
    px, py = 1260, 930
    d.ellipse((px - 42, py - 230, px + 42, py - 146), fill=SIYAH)
    d.line(((px, py - 146), (px, py + 20)), fill=SIYAH, width=22)
    d.line(((px, py - 110), (px - 120, py - 220)), fill=SIYAH, width=18)   # uzanan kol
    d.line(((px, py - 110), (px + 70, py - 30)), fill=SIYAH, width=18)
    d.line(((px, py + 20), (px - 60, py + 170)), fill=SIYAH, width=20)
    d.line(((px, py + 20), (px + 60, py + 170)), fill=SIYAH, width=20)
    # devşirme yolu (kutup 3): elden meyveye ok
    ok(d, (px - 130, py - 230), (900, 470), kalinlik=6, renk=SIYAH, uc=28)

    # etiketler
    def etiket(x, y, no, baslik, alt, genis=560):
        kutu(d, x, y, x + genis, y + 180, dolgu="white")
        rozet(d, x + 4, y + 4, no)
        yazi(d, (x + genis // 2, y + 48), baslik, f(40, kalin=True))
        satirlar(d, x + genis // 2, y + 88, alt, f(32), KOYU, 1.2)

    etiket(1190, 200, 1, "Meyve (semere): hüküm", ["vâcib, mahzûr, mendûb, mübah,", "mekruh; hüsün, kubh; sıhhat, fesâd…"])
    etiket(1190, 1160, 4, "Devşiren: müçtehid", ["karşısında ona uyan", "mukallid bulunur"])
    etiket(1180, 455, 3, "Devşirme yolu: delâlet", ["manzûm, mefhûm,", "iktizâ, ma'kûl anlam"], genis=600)
    etiket(110, 1270, 2, "Meyve veren: delil", ["Kitap, Sünnet, icmâ"], genis=600)
    ok(d, (400, 1270), (gx - 70, 1180), renk=ORTA)
    ok(d, (1190, 275), (1000, 420), renk=ORTA)
    yazi(d, (W // 2, H - 30), "Gazâlî'nin sırası: önce talep edilen meyve, sonra meyve veren, sonra devşirme yolu, sonra devşiren.",
         f(30, italik=True), KOYU, "ms")
    im.save(BURA / "dort_kutup.png", dpi=(300, 300))


def ilimler():
    W, H = 1800, 1290
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    yazi(d, (W // 2, 50), "Dînî ilimlerin sıradüzeni", f(54, kalin=True))
    # en üst: kelâm
    kutu(d, 470, 120, 1330, 430, dolgu=(225, 225, 225), kalinlik=5)
    yazi(d, (900, 172), "Kelâm: küllî ilim", f(48, kalin=True))
    yazi(d, (900, 250), "الْعِلْمُ الْكُلِّيُّ", f(40, ar=True), ORTA, ar=True)
    satirlar(d, 900, 300, ["En umumi olana, mevcuda bakar; Allah'ı, peygamber", "göndermeyi ve Resûl'ün doğruluğunu ispat eder."],
             f(32), KOYU, 1.2)
    # Gazâlî'nin sayış sırası: müfessir, muhaddis, fakih, usûlcü
    alt = [("Tefsir", ["yalnız Kitab'ın", "anlamına bakar"]),
           ("Hadis", ["yalnız hadisin", "sübût yoluna bakar"]),
           ("Fıkıh", ["yalnız mükelleflerin", "fiillerinin hükmüne bakar"]),
           ("Usûl-i fıkıh", ["yalnız şer'î hükümlerin", "delillerine bakar"])]
    gen, ara, y0 = 390, 30, 600
    x = (W - (4 * gen + 3 * ara)) // 2
    for ad, acik in alt:
        ok(d, (900 + (x + gen // 2 - 900) * 0.45, 430), (x + gen // 2, y0 - 8))
        kutu(d, x, y0, x + gen, y0 + 230)
        yazi(d, (x + gen // 2, y0 + 50), ad, f(42, kalin=True))
        yazi(d, (x + gen // 2, y0 + 96), "cüz'î ilim", f(30, italik=True), ORTA)
        satirlar(d, x + gen // 2, y0 + 132, acik, f(30), KOYU, 1.18)
        x += gen + ara
    # alt not: aklî ilimler
    yazi(d, (900, 880), "Diğer ilimlerin mebde'leri (ilkeleri) kelâmda ispat edilir; onlar bunları taklid yoluyla alır.",
         f(31, italik=True), KOYU)
    kutu(d, 300, 960, 1500, 1110, dolgu="white", cizgi=ACIK, kalinlik=3)
    satirlar(d, 900, 985, ["Aklî ilimler (tıp, hesap, hendese) de küllî ve cüz'î diye ayrılır;",
                           "fakat Gazâlî bunları bu kitabın konusu dışında bırakır."], f(32), ORTA, 1.25)
    satirlar(d, 900, 1160, ["Cüz'î ilmin âlimi, ilminin mebde'lerinde mukalliddir; mebde'lerin bürhanını aramak için",
                            "kelâma yükselirse kendi ilmini aşıp başka bir ilme geçmiş olur."], f(31, italik=True), KOYU, 1.25)
    im.save(BURA / "ilimler.png", dpi=(300, 300))


if __name__ == "__main__":
    dort_kutup()
    ilimler()
    print("dort_kutup.png, ilimler.png")
