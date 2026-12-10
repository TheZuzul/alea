#!/usr/bin/env python3
"""Fabrique les versions hors ligne à partir de app/ (page, langues, documentation, exemples).

Sorties :
  distribution/ordinateur/Tables aleatoires - iteration N.html   fichier unique, tout inclus
  distribution/android/app/src/main/assets/index.html              variante téléphone, embarquée dans l'APK

Le numéro d'itération est lu dans app/index.html (constante ITER). Aucune ressource réseau
n'est utilisée par les fichiers produits.
"""
import base64, json, re
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
APP = RACINE / "app"
VERSION = (RACINE / "VERSION").read_text().strip()
html = (APP / "index.html").read_text(encoding="utf-8")
ITER = re.search(r"ITER=(\d+)", html).group(1)
xlsx = (RACINE / "vendor" / "xlsx" / "xlsx.full.min.js").read_text(encoding="utf-8")


def remplacer(motif, par, texte, regex=False):
    nouveau = re.sub(motif, par, texte, count=1) if regex else texte.replace(motif, par, 1)
    assert nouveau != texte, f"motif introuvable : {motif[:60]}"
    return nouveau


# 1. Police Archivo incluse (plus de Google Fonts)
polices = "".join(
    "@font-face{font-family:Archivo;font-style:normal;font-display:swap;font-weight:%s;"
    "src:url(data:font/woff2;base64,%s) format('woff2')}" % (
        g, base64.b64encode((RACINE / "vendor" / "fonts" / f"archivo-latin-{g}-normal.woff2").read_bytes()).decode())
    for g in (400, 700, 900))
html = remplacer(r'<link rel="preconnect"[^\n]*\n<link href="https://fonts.googleapis.com[^\n]*\n',
                 lambda m: f"<style>{polices}</style>\n", html, regex=True)

# 2. Enregistrement de fichiers : passerelle Android si présente, sinon téléchargement du navigateur
html = remplacer("async function saveFile(name,data){const d=await DLp;",
                 "async function saveFile(name,data){"
                 "if(window.AndroidFichiers){const b=typeof data==='string'?new TextEncoder().encode(data):new Uint8Array(data);"
                 "let s='';for(let i=0;i<b.length;i+=32768)s+=String.fromCharCode.apply(null,b.subarray(i,i+32768));"
                 "window.AndroidFichiers.enregistrer(name,btoa(s));return}"
                 "const d=await DLp;", html)

# 2 bis. Hors ligne strict : la bibliothèque Excel est incluse, on retire le repli vers le CDN.
html = remplacer("s.src='https://cdnjs.cloudflare.com/ajax/libs/xlsx/0.18.5/xlsx.full.min.js';", "", html)
html = remplacer("function loadXL(){if(window.XLSX)return Promise.resolve(window.XLSX);",
                 "function loadXL(){if(window.XLSX)return Promise.resolve(window.XLSX);return Promise.reject(new Error(T('xl.errModule')));", html)

# 3. Ressources incluses : langues, documentation, exemples (l'appli les lit dans window.__…__ au lieu de fetch)
langues = [json.loads(f.read_text(encoding="utf-8")) for f in sorted((APP / "langues").glob("*.json"))]
docs = {f.name.split(".")[1]: f.read_text(encoding="utf-8") for f in sorted((APP / "doc").glob("aide.*.html"))}
exemples = {f.name.split(".")[1]: json.loads(f.read_text(encoding="utf-8")) for f in sorted((APP / "donnees").glob("exemples.*.json"))}
assert {"fr", "en"} <= {l["code"] for l in langues} and {"fr", "en"} <= set(docs) and {"fr", "en"} <= set(exemples)
sur = lambda t: t.replace("</", "<\\/")
js = lambda o: sur(json.dumps(o, ensure_ascii=False, separators=(",", ":")))
bloc = (f"<script>{xlsx.replace('</script', '<\\/script')}</script>\n"
        f"<script>window.__LANGUES__={js(langues)};window.__DOCS__={js(docs)};window.__EXEMPLES__={js(exemples)};</script>\n<script>")
html = remplacer("<script>", bloc, html)
assert "fonts.googleapis" not in html
# Contrôle : aucune adresse réseau chargée par la page (les URL restantes sont des textes de la bibliothèque Excel).
import re as _re
assert not _re.search(r"(?:src|href)\s*=\s*[\"']https?:", html), "ressource réseau dans la page"

# 4. Variante téléphone : toujours en plein écran (et sans panneau de prototype s'il y en a un).
android = re.sub(r'(?s)<aside class="notes">.*?</aside>\n?', '', html, count=1)   # panneau éventuel d'un prototype
CSS_TEL = "<style>.wrap{display:block;padding:0}.phone{width:100%;height:100dvh;border:0;border-radius:0;box-shadow:none;margin:0}.sb{display:none}</style>\n"
k = android.rindex("</body>")   # dernière occurrence : la bibliothèque Excel contient aussi ce texte
android = android[:k] + CSS_TEL + android[k:]
assert 'class="notes"' not in android

sorties = [(RACINE / "distribution" / "ordinateur" / f"Tables aleatoires - iteration {ITER}.html", html),
           (RACINE / "distribution" / "android" / "app" / "src" / "main" / "assets" / "index.html", android)]
for s, contenu in sorties:
    s.parent.mkdir(parents=True, exist_ok=True)
    s.write_text(contenu, encoding="utf-8")
print(f"v{VERSION} itération {ITER} : {len(html.encode())/1e6:.1f} Mo -> " + ", ".join(str(s.relative_to(RACINE)) for s, _ in sorties))
