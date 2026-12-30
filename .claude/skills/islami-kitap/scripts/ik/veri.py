# -*- coding: utf-8 -*-
"""Sabit veriler: sûre adları (DİA yazımı), âyet sayıları, salavat ve dua kısaltmaları."""

SURELER = [
    "Fâtiha", "Bakara", "Âl-i İmrân", "Nisâ", "Mâide", "En'âm", "A'râf", "Enfâl", "Tevbe", "Yûnus",
    "Hûd", "Yûsuf", "Ra'd", "İbrâhîm", "Hicr", "Nahl", "İsrâ", "Kehf", "Meryem", "Tâhâ",
    "Enbiyâ", "Hac", "Mü'minûn", "Nûr", "Furkān", "Şuarâ", "Neml", "Kasas", "Ankebût", "Rûm",
    "Lokmân", "Secde", "Ahzâb", "Sebe'", "Fâtır", "Yâsîn", "Sâffât", "Sâd", "Zümer", "Mü'min",
    "Fussılet", "Şûrâ", "Zuhruf", "Duhân", "Câsiye", "Ahkāf", "Muhammed", "Fetih", "Hucurât", "Kāf",
    "Zâriyât", "Tûr", "Necm", "Kamer", "Rahmân", "Vâkıa", "Hadîd", "Mücâdele", "Haşr", "Mümtehine",
    "Saf", "Cuma", "Münâfikūn", "Teğâbün", "Talâk", "Tahrîm", "Mülk", "Kalem", "Hâkka", "Meâric",
    "Nûh", "Cin", "Müzzemmil", "Müddessir", "Kıyâmet", "İnsân", "Mürselât", "Nebe'", "Nâziât", "Abese",
    "Tekvîr", "İnfitâr", "Mutaffifîn", "İnşikāk", "Bürûc", "Târık", "A'lâ", "Gāşiye", "Fecr", "Beled",
    "Şems", "Leyl", "Duhâ", "İnşirâh", "Tîn", "Alak", "Kadr", "Beyyine", "Zilzâl", "Âdiyât",
    "Kāria", "Tekâsür", "Asr", "Hümeze", "Fîl", "Kureyş", "Mâûn", "Kevser", "Kâfirûn", "Nasr",
    "Tebbet", "İhlâs", "Felak", "Nâs",
]

AYET_SAYILARI = [
    7, 286, 200, 176, 120, 165, 206, 75, 129, 109, 123, 111, 43, 52, 99, 128, 111, 110, 98, 135,
    112, 78, 118, 64, 77, 227, 93, 88, 69, 60, 34, 30, 73, 54, 45, 83, 182, 88, 75, 85,
    54, 53, 89, 59, 37, 35, 38, 29, 18, 45, 60, 49, 62, 55, 78, 96, 29, 22, 24, 13,
    14, 11, 11, 18, 12, 12, 30, 52, 52, 44, 28, 28, 20, 56, 40, 31, 50, 40, 46, 42,
    29, 19, 36, 25, 22, 17, 19, 26, 30, 20, 15, 21, 11, 8, 8, 19, 5, 8, 8, 11,
    11, 8, 3, 9, 5, 4, 7, 3, 6, 3, 5, 4, 5, 6,
]
# Arapça kaynaklarda âyetin yeri bu adlarla yazılır: [البقرة: ٥]. İlk liste Mushaf sırasıyla 114 sûre, ikincisi aynı sûrelerin
# öteki adları (Sehâvî, Cemâlü'l-kurrâ, s. 90–94; "الانشراح" yukarıdaki İnşirâh).
SURELER_AR = [
    "الفاتحة", "البقرة", "آل عمران", "النساء", "المائدة", "الأنعام", "الأعراف", "الأنفال", "التوبة", "يونس", "هود", "يوسف",
    "الرعد", "إبراهيم", "الحجر", "النحل", "الإسراء", "الكهف", "مريم", "طه", "الأنبياء", "الحج", "المؤمنون", "النور",
    "الفرقان", "الشعراء", "النمل", "القصص", "العنكبوت", "الروم", "لقمان", "السجدة", "الأحزاب", "سبأ", "فاطر", "يس",
    "الصافات", "ص", "الزمر", "غافر", "فصلت", "الشورى", "الزخرف", "الدخان", "الجاثية", "الأحقاف", "محمد", "الفتح",
    "الحجرات", "ق", "الذاريات", "الطور", "النجم", "القمر", "الرحمن", "الواقعة", "الحديد", "المجادلة", "الحشر", "الممتحنة",
    "الصف", "الجمعة", "المنافقون", "التغابن", "الطلاق", "التحريم", "الملك", "القلم", "الحاقة", "المعارج", "نوح", "الجن",
    "المزمل", "المدثر", "القيامة", "الإنسان", "المرسلات", "النبأ", "النازعات", "عبس", "التكوير", "الانفطار", "المطففين", "الانشقاق",
    "البروج", "الطارق", "الأعلى", "الغاشية", "الفجر", "البلد", "الشمس", "الليل", "الضحى", "الشرح", "التين", "العلق",
    "القدر", "البينة", "الزلزلة", "العاديات", "القارعة", "التكاثر", "العصر", "الهمزة", "الفيل", "قريش", "الماعون", "الكوثر",
    "الكافرون", "النصر", "المسد", "الإخلاص", "الفلق", "الناس",
]
SURE_OTEKI_ADLARI = [
    "براءة", "سبحان", "بني إسرائيل", "المؤمنين", "الملائكة", "المؤمن", "حم السجدة", "الشريعة", "القتال", "الامتحان",
    "المنافقين", "تبارك", "التطفيف", "الانشراح", "اقرأ", "لم يكن", "الزلزال", "أرأيت", "الكافرين", "تبت",
]
assert len(SURELER) == len(SURELER_AR) == len(AYET_SAYILARI) == 114 and sum(AYET_SAYILARI) == 6236

# Türkçe mealler: sayı kimlik → quran.com, "tr.…" kimlik → alquran.cloud (sûre sûre indirilir)
MEALLER = {
    "diyanet": (77, "Diyanet İşleri meali"),
    "elmalili": (52, "Elmalılı Hamdi Yazır meali"),
    "vakfi": ("tr.vakfi", "Diyanet Vakfı meali"),
    "ates": ("tr.ates", "Süleyman Ateş meali"),
    "yildirim": ("tr.yildirim", "Suat Yıldırım meali"),
    "golpinarli": ("tr.golpinarli", "Abdülbâki Gölpınarlı meali"),
    "bulac": ("tr.bulac", "Ali Bulaç meali"),
    "ozturk": ("tr.ozturk", "Yaşar Nuri Öztürk meali"),
    "yuksel": ("tr.yuksel", "Edip Yüksel meali"),
}
# Ad içinde geçen sözcük → meal kodu (önce özgül olanlar: "diyanet vakfı" → vakfi)
MEAL_ESANLAM = [("vakfi", "vakfi"), ("vakif", "vakfi"), ("elmalili", "elmalili"), ("yazir", "elmalili"),
                ("diyanet", "diyanet"), ("ates", "ates"), ("yildirim", "yildirim"), ("golpinarli", "golpinarli"),
                ("bulac", "bulac"), ("ozturk", "ozturk"), ("yuksel", "yuksel")]

# Âyet okunuşu (Türkçe çeviriyazı): alquran.cloud tr.transliteration
OKUNUS = ("tr.transliteration", "Muhammet Abay çeviriyazısı")

# {sav} gibi kısa yazımların üç biçimi: kisaltma | acik | arapca
SAYGI = {
    "sav": ("(s.a.v.)", "(sallallâhu aleyhi ve sellem)", "\uFDFA"),
    "as": ("(a.s.)", "(aleyhisselâm)", "عَلَيْهِ السَّلَامُ"),
    "ra": ("(r.a.)", "(radıyallâhu anh)", "رَضِيَ اللهُ عَنْهُ"),
    "rha": ("(r.anhâ)", "(radıyallâhu anhâ)", "رَضِيَ اللهُ عَنْهَا"),
    "ram": ("(r.anhüm)", "(radıyallâhu anhüm)", "رَضِيَ اللهُ عَنْهُمْ"),
    "rama": ("(r.anhümâ)", "(radıyallâhu anhümâ)", "رَضِيَ اللهُ عَنْهُمَا"),
    "rh": ("(rh.a.)", "(rahmetullâhi aleyh)", "رَحِمَهُ اللهُ"),
    "cc": ("(c.c.)", "(celle celâlühû)", "\uFDFB"),
}
SAYGI_BICIM = {"kisaltma": 0, "acik": 1, "arapca": 2}

SADE = str.maketrans({"â": "a", "î": "i", "û": "u", "Â": "A", "Î": "I", "Û": "U",
                      "ā": "a", "ū": "u", "ī": "i", "Ā": "A"})


def sure_adi(no: int, yazim: str = "diyanet") -> str:
    ad = SURELER[no - 1]
    if yazim == "sade":
        ad = ad.translate(SADE).replace("'", "")
    return ad
