# -*- coding: utf-8 -*-
"""Sayfa altı dipnotlar: WeasyPrint 70'in dipnot hatalarını bellekte giderir, dizilen belgedeki dipnotları döker.

Satır sayfaya sığmayınca WeasyPrint o sayfanın dipnotlarını sonraki sayfaya iterek yer açar (block.py, _linebox_layout):
  1. Yer açılınca satır yerleşir, ama satırın kendi dipnotu unutulur: metinde numarası durur, sayfa altında kendisi yoktur.
  2. `footnote-policy: line` verilen dipnot da itilir; oysa not değil, satır sonraki sayfaya inmelidir.
  3. İtilen dipnot daha önce itilmişlerin arkasına eklenir: sonraki sayfada sıra bozulur (4, 3).
Kitabın son sayfasına sığmayan dipnotlar için sona sayfa eklenir (page.py, make_all_pages):
  4. İçindekiler'in numaraları için yapılan ikinci geçiş metnin bittiği yerde durur, bu sayfaları dipnotlarıyla birlikte atar.
Beşinci bir kayıp yolunu assets/kitap.css kapatır (`page: dipnot`).

Kurulu dosyalara dokunulmaz: işlevin kaynağı okunur, aşağıdaki satırlar değiştirilir, işlev bellekte yeniden tanımlanır.
Sürüm başkaysa ya da aranan satırlar yoksa hiçbir şey değişmez, uyarı döner; kaybolan dipnotu yine denetim yakalar.
"""
import ast
import importlib
import inspect
import re
from collections import defaultdict

SURUM = "70"
DUZELTMELER = {
    ("block", "_linebox_layout"): (("""\
            while report and context.current_page_footnotes:
""", """\
            while (report and context.current_page_footnotes and
                    context.current_page_footnotes[-1].style['footnote_policy'] == 'auto'):
"""), ("""\
            if reported_footnotes >= 2:
                extra = context.reported_footnotes[-1:-reported_footnotes-1:-1]
                context.reported_footnotes[-reported_footnotes:] = extra
""", """\
            if reported_footnotes:
                extra = context.reported_footnotes[-1:-reported_footnotes-1:-1]
                del context.reported_footnotes[-reported_footnotes:]
                context.reported_footnotes[:0] = extra
            if not abort and new_children and new_children[-1] is line:
                for descendant in line.descendants():
                    if descendant.footnote in context.footnotes:
                        context.layout_footnote(descendant.footnote)
                        context.report_footnote(descendant.footnote)
""")),
    ("page", "make_all_pages"): (("""\
                remake_state['pages_wanted']):
""", """\
                remake_state['pages_wanted'] or
                reported_footnotes):
"""), ("""\
        if resume_at is None and not reported_footnotes:
""", """\
        if resume_at is None and not (
                pages[i:] if reported_footnotes is None else reported_footnotes):
""")),
}


def duzelt():
    """Düzeltmeleri uygular (kaç kez çağrılsa da bir kez). Uygulandıysa "", uygulanamadıysa uyarı metni döndürür."""
    import weasyprint
    from weasyprint import layout

    uyari = (f"WeasyPrint {weasyprint.__version__}: dipnot düzeltmesi uygulanmadı ({{}}). Kaybolan dipnot olursa aşağıda ✗ ile "
             f"yazılır; o zaman düzeltmenin yazıldığı sürümü kurun: pip install weasyprint=={SURUM}.0")
    if weasyprint.__version__.split(".")[0] != SURUM:
        return uyari.format(f"yalnız {SURUM} sürümünde denendi")
    yeniler = []
    for (dosya, ad), degisiklikler in DUZELTMELER.items():
        modul = importlib.import_module(f"weasyprint.layout.{dosya}")
        asil = getattr(modul, ad, None)
        if hasattr(asil, "_asil"):  # zaten düzeltilmiş
            continue
        try:
            kaynak = inspect.getsource(modul)
        except (OSError, TypeError):
            return uyari.format("WeasyPrint'in kaynağı okunamadı")
        islev = next((d for d in ast.parse(kaynak).body if isinstance(d, ast.FunctionDef) and d.name == ad), None)
        yeni = "\n".join(kaynak.split("\n")[islev.lineno - 1:islev.end_lineno]) + "\n" if islev else ""
        for eski, yerine in degisiklikler:
            if yeni.count(eski) != 1:
                return uyari.format(f"{dosya}.py içinde düzeltilecek satırlar bulunamadı")
            yeni = yeni.replace(eski, yerine)
        # Asıl dosya adı ve satır numarasıyla derlenir: hata izi ve inspect.getsource yerini şaşırmaz.
        yeniler.append((modul, ad, asil, compile("\n" * (islev.lineno - 1) + yeni, modul.__file__, "exec")))
    for modul, ad, asil, kod in yeniler:
        exec(kod, modul.__dict__)
        getattr(modul, ad)._asil = asil
        if getattr(layout, ad, None) is asil:  # layout/__init__.py işlevi adıyla içe aktarmış
            setattr(layout, ad, getattr(modul, ad))
    return ""


def dokum(belge):
    """Dizilen belgede her bölümün dipnotları: [{"isaretler": [(no, sayfa, notun başı)], "notlar": [(no, sayfa)], "tasanlar": [(no, sayfa)]}].

    İşaret metindeki numara, not sayfa altındaki numaradır; ikisi de basıldıkları sırayla gelir, sayfa PDF'in sayfasıdır.
    Taşan, sayfa altına tek başına sığmayan nottur: WeasyPrint notu sayfalara bölmez, metin alanının altından aşağı akıtır.
    PDF'in metninden değil kutulardan okunur: satır başına düşen "527." gibi bir sayı dipnot sanılmaz.
    WeasyPrint'in iç yapısı değişmişse None döner."""
    bolumler, yeri, tasan = [defaultdict(list)], {}, set()
    try:
        for e in belge.pages[0]._page_box.children[0].element.iter():
            sinif = (e.get("class") or "").split()
            if e.tag == "section" and "bolum" in sinif:
                bolumler.append(defaultdict(list))
            elif "dn" in sinif:
                yeri[e] = bolumler[-1]
        for s, sayfa in enumerate(belge.pages, 1):
            metin_alti = sayfa._page_box.content_box_y() + sayfa._page_box.height
            for kutu in sayfa._page_box.descendants(True):
                if type(kutu).__name__ == "FootnoteAreaBox":  # kutular dıştan içe gelir: önce alan, sonra notların numaraları
                    tasan.update(n.element for n in kutu.children if n.position_y + n.margin_height() > metin_alti + 8)  # 8 px: yarım satır
                tur = (kutu.element_tag or "").partition("::")[2]
                if tur not in ("footnote-call", "footnote-marker") or hasattr(kutu, "text"):  # kutunun içindeki yazı da aynı adı taşır
                    continue
                no = int(re.search(r"\d+", "".join(getattr(c, "text", "") for c in kutu.descendants())).group())
                if tur == "footnote-marker":
                    yeri[kutu.element]["notlar"].append((no, s))
                    if kutu.element in tasan:
                        yeri[kutu.element]["tasanlar"].append((no, s))
                else:
                    bas = " ".join("".join(kutu.element.itertext()).split())
                    yeri[kutu.element]["isaretler"].append((no, s, bas[:50] + "…" if len(bas) > 50 else bas))
    except (AttributeError, KeyError):
        return None
    bolumler = [b for b in bolumler if b["isaretler"] or b["notlar"]]
    return bolumler if bolumler or not yeri else None
