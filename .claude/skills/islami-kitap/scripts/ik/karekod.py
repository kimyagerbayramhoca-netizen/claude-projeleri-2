# -*- coding: utf-8 -*-
"""Kare kod (QR): âyet kutularına tilâvet bağlantısı (quran.com) ve [karekod …] satırları.

segno (saf Python) ile üretilir; yoksa `kitap.py kontrol` kurar. Baskıda en az 12 mm basılır (telefonla rahat okunur).
"""
import io


def var_mi():
    try:
        import segno  # noqa: F401
        return True
    except ImportError:
        return False


def ayet_adresi(atif):
    a = f"{atif.bas}" if atif.bas == atif.son else f"{atif.bas}-{atif.son}"
    return f"https://quran.com/{atif.sure}/{a}"


def _kod(adres):
    import segno
    return segno.make(adres, error="m", micro=False)


def svg_uri(adres, renk="#000"):
    return _kod(adres).svg_data_uri(border=1, dark=renk, light="#fff")


def png(adres, olcek=8):
    b = io.BytesIO()
    _kod(adres).save(b, kind="png", scale=olcek, border=1)
    b.seek(0)
    return b
