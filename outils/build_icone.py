#!/usr/bin/env python3
"""Dessine l'icône de l'application : un dé ivoire sur sa face 6, sur fond vert « tapis de jeu ».

Sorties (standards Android) :
- icône adaptative (API 26+) : calque de premier plan 108 dp transparent, fond de couleur unie,
  calque monochrome pour les icônes à thème d'Android 13+ ; le dé tient dans la zone sûre de 66 dp ;
- icônes héritées 48 dp (carré arrondi et rond) aux 5 densités mdpi → xxxhdpi ;
- aperçus 512 px dans livrables/icone/ et favicon (64 px) inséré dans app/index.html.

Dépendance : cairocffi (pip install cairocffi). Tout est vectoriel : rendu net à chaque taille.
"""
import base64, math, re
from pathlib import Path
import cairocffi as cairo

RACINE = Path(__file__).resolve().parent.parent
RES = RACINE / "distribution" / "android" / "app" / "src" / "main" / "res"
DENSITES = {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}

FOND = "#2E6B5E"       # vert tapis de jeu (couleur principale de l'appli)
FOND_CLAIR = "#3A8070"
OMBRE = (0.07, 0.20, 0.17, 0.55)
IVOIRE = "#F7F2E6"
IVOIRE_BORD = "#D9D0BC"
POINT = "#17302A"

# Géométrie en dp, sur le canevas adaptatif de 108 dp
COTE = 50          # côté du dé (zone sûre : cercle de 66 dp)
RAYON = 11         # arrondi des coins
INCLINAISON = -9   # degrés
POINTS = [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]   # face 6 : deux colonnes de trois


def rgb(h, a=1.0):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (a,)


def carre_arrondi(cr, x, y, c, r):
    cr.new_sub_path()
    cr.arc(x + c - r, y + r, r, -math.pi / 2, 0)
    cr.arc(x + c - r, y + c - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + c - r, r, math.pi / 2, math.pi)
    cr.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    cr.close_path()


def de(cr, k, mono=False):
    """Dessine le dé centré sur (54, 54) dp, échelle k px/dp."""
    cr.save()
    cr.scale(k, k)
    cr.translate(54, 55)
    cr.rotate(math.radians(INCLINAISON))
    x = y = -COTE / 2
    if mono:
        cr.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        carre_arrondi(cr, x, y, COTE, RAYON)
        for (i, j) in POINTS:
            cr.new_sub_path(); cr.arc(i * 11, j * 13, 4.8, 0, 2 * math.pi)
        cr.set_source_rgba(0, 0, 0, 1); cr.fill()
        cr.restore(); return
    # ombre portée sur le tapis
    cr.save(); cr.translate(2.5, 4)
    carre_arrondi(cr, x, y, COTE, RAYON); cr.set_source_rgba(*OMBRE); cr.fill()
    cr.restore()
    # corps du dé avec léger dégradé
    carre_arrondi(cr, x, y, COTE, RAYON)
    g = cairo.LinearGradient(x, y, x + COTE, y + COTE)
    g.add_color_stop_rgba(0, *rgb("#FFFDF6")); g.add_color_stop_rgba(1, *rgb(IVOIRE))
    cr.set_source(g); cr.fill_preserve()
    cr.set_line_width(1.4); cr.set_source_rgba(*rgb(IVOIRE_BORD)); cr.stroke()
    # points creusés
    for (i, j) in POINTS:
        cr.arc(i * 11, j * 13, 4.8, 0, 2 * math.pi)
        pg = cairo.RadialGradient(i * 11 - 1.2, j * 13 - 1.2, 0.5, i * 11, j * 13, 4.8)
        pg.add_color_stop_rgba(0, *rgb("#2C4F46")); pg.add_color_stop_rgba(1, *rgb(POINT))
        cr.set_source(pg); cr.fill()
    cr.restore()


def surface(px):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, px, px)
    return s, cairo.Context(s)


def fond(cr, px):
    g = cairo.RadialGradient(px * .42, px * .38, px * .05, px / 2, px / 2, px * .75)
    g.add_color_stop_rgba(0, *rgb(FOND_CLAIR)); g.add_color_stop_rgba(1, *rgb(FOND))
    cr.set_source(g); cr.paint()


def premier_plan(px, mono=False):
    s, cr = surface(px); de(cr, px / 108, mono); return s


def heritee(px, rond):
    """Icône 48 dp : la composition adaptative recadrée sur les 72 dp visibles, puis masquée."""
    s, cr = surface(px)
    if rond:
        cr.arc(px / 2, px / 2, px / 2, 0, 2 * math.pi)
    else:
        carre_arrondi(cr, 0, 0, px, px * .18)
    cr.clip()
    fond(cr, px)
    k = px / 72
    cr.translate(-18 * k, -18 * k)     # 108 dp → 72 dp centrés
    de(cr, k)
    return s


def main():
    for nom, d in DENSITES.items():
        dos = RES / f"mipmap-{nom}"; dos.mkdir(parents=True, exist_ok=True)
        premier_plan(round(108 * d)).write_to_png(str(dos / "ic_launcher_foreground.png"))
        premier_plan(round(108 * d), mono=True).write_to_png(str(dos / "ic_launcher_monochrome.png"))
        heritee(round(48 * d), False).write_to_png(str(dos / "ic_launcher.png"))
        heritee(round(48 * d), True).write_to_png(str(dos / "ic_launcher_round.png"))
    adaptative = ('<?xml version="1.0" encoding="utf-8"?>\n'
                  '<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
                  '    <background android:drawable="@color/ic_launcher_background" />\n'
                  '    <foreground android:drawable="@mipmap/ic_launcher_foreground" />\n'
                  '    <monochrome android:drawable="@mipmap/ic_launcher_monochrome" />\n'
                  '</adaptive-icon>\n')
    v26 = RES / "mipmap-anydpi-v26"; v26.mkdir(parents=True, exist_ok=True)
    for n in ("ic_launcher.xml", "ic_launcher_round.xml"):
        (v26 / n).write_text(adaptative, encoding="utf-8")
    (RES / "values").mkdir(parents=True, exist_ok=True)
    (RES / "values" / "ic_launcher_background.xml").write_text(
        f'<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">{FOND}</color>\n</resources>\n',
        encoding="utf-8")
    ap = RACINE / "livrables" / "icone"; ap.mkdir(parents=True, exist_ok=True)
    heritee(512, False).write_to_png(str(ap / "icone-512.png"))
    heritee(512, True).write_to_png(str(ap / "icone-ronde-512.png"))
    f = ap / "favicon-64.png"; heritee(64, False).write_to_png(str(f))
    b64 = base64.b64encode(f.read_bytes()).decode()
    page = RACINE / "app" / "index.html"
    html = page.read_text(encoding="utf-8")
    html = re.sub(r'(<link rel="icon" type="image/png" href="data:image/png;base64,)[^"]*"', lambda m: m.group(1) + b64 + '"', html, count=1)
    page.write_text(html, encoding="utf-8")
    print("Icônes générées :", ", ".join(DENSITES), "+ aperçus et favicon")


if __name__ == "__main__":
    main()
