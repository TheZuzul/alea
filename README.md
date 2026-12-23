<p align="center"><img src="livrables/icone/icone-ronde-512.png" width="112" alt="Icône d'Aléa : un dé sur sa face 6"></p>

# Aléa — tables aléatoires

Application Android (et page web hors ligne) de **tables aléatoires** pour le jeu de rôle, ou tout autre usage : vous rangez vos listes dans des dossiers, vous lancez, l'application tire un résultat.

*English: Aléa is an offline random-table app for tabletop RPGs (Android + single-file web page). The interface ships in French and English and can be translated with JSON language files. See `app/doc/aide.en.html`.*

## Fonctions
- Dossiers, sous-dossiers, listes ; recherche ; jet par liste et **jet global** d'un sous-dossier.
- **Favoris** : jusqu'à 20 tirages gardés (5 par défaut), à rappeler ou supprimer ; affichage désactivable.
- Jets affichés en **plage « min-max »** (ex. « 2-12 »), calculée à partir des lignes ; poids d'une ligne = nombre de numéros qu'elle couvre.
- Répartition **uniforme** ou **en cloche** avec de vrais dés (2, 4, 6, 8, 10, 12, 20, 100 faces) ; plages décalées en option ; tirage alternatif ; probabilité affichée par ligne.
- Listes à plusieurs colonnes (tirage par colonne ou jet global), fiches dépliables, liens `[[…]]` entre listes, mise en forme `**gras**` / `*italique*`.
- **Mode Création** : créer, modifier, déplacer, lier et supprimer dossiers, sous-dossiers, listes et lignes.
- Export / import **Excel (.xlsx), CSV et JSON** ; modèle Excel d'ajout.
- Interface **traduisible** par fichiers de langue (`app/langues/`), français et anglais fournis ; documentation intégrée (`app/doc/`).
- Mode sombre, taille du texte, couleur du bandeau.

## Confidentialité
Aléa n'envoie rien sur Internet et ne collecte rien.
- **Android** : aucune permission Internet (le système interdit toute connexion), navigation limitée aux fichiers locaux, sauvegarde cloud d'Android désactivée, Safe Browsing et statistiques de la WebView désactivés. Aucune bibliothèque de statistiques, de publicité ou de suivi.
- **Données** : uniquement sur l'appareil (stockage local : `ta-donnees-v1`, `ta-prefs-v1`, `ta-langues-perso-v1`, `ta-favoris-v1`). Elles ne sortent que par un export que vous déclenchez.
- **Version hors ligne** : police, module Excel, langues, documentation et exemples sont inclus ; le script de construction refuse un fichier qui chargerait une ressource réseau.
- Seule la version de développement (`app/index.html` ouvert tel quel) charge la police depuis Google Fonts et le module Excel depuis cdnjs.

## Arborescence
| Chemin | Rôle |
|---|---|
| `app/index.html` | Toute l'application (HTML + CSS + JS). |
| `app/langues/<code>.json` | Fichiers de langue (`fr`, `en`). Textes absents → français. |
| `app/doc/aide.<code>.html` | Documentation d'utilisation, lisible seule ou dans l'appli. |
| `app/donnees/exemples.<code>.json` | Listes d'exemple du premier lancement et de la réinitialisation. |
| `outils/build_icone.py` | Dessine l'icône (dé sur sa face 6) : icônes Android et favicon. |
| `outils/build_local.py` | Produit la version ordinateur à fichier unique et l'`index.html` embarqué dans l'APK. |
| `outils/build_apk.sh` | Construit l'APK signé sans Gradle (aapt2, d8, apksigner). |
| `distribution/android/` | Projet Android (WebView locale), ouvrable dans Android Studio. |
| `vendor/` | Police Archivo et SheetJS, inclus dans les versions hors ligne. |

## Construire
**APK Android** — deux façons, détaillées dans [`distribution/android/LISEZMOI.md`](distribution/android/LISEZMOI.md) :
- **Sur GitHub, sans rien installer** : onglet *Actions* › *APK* › *Run workflow*. L'APK apparaît dans la release ou dans les *Artifacts* de l'exécution. Chaque étiquette `vX.Y.Z` poussée publie automatiquement une release avec son APK. Signature avec votre clé via deux secrets du dépôt (`ALEA_CLE_B64`, `ALEA_CLE_MDP`).
- **Sur votre ordinateur** : Android Studio + Python 3, puis `construire-apk.bat` ou `sh construire-apk.sh` dans `distribution/android`.

**Version ordinateur** (Python 3) : `python3 outils/build_local.py`, puis ouvrir `distribution/ordinateur/Tables aleatoires - iteration N.html` dans un navigateur.

**Développement** : `cd app && python3 -m http.server`, puis http://localhost:8000. Pour redessiner l'icône : `pip install cairocffi` puis `python3 outils/build_icone.py` (les icônes sont déjà dans le dépôt).

La clé de signature n'est jamais versionnée : gardez-la en lieu sûr, elle est nécessaire pour publier les mises à jour.

## Traduire
Copier `app/langues/fr.json`, changer `code`, `nom` et `pluriel`, traduire les valeurs de `textes` (jamais les clés, garder les `{variables}`), et ajouter si possible `app/doc/aide.<code>.html`. Les utilisateurs peuvent aussi importer leur fichier depuis l'appli (Paramètres › Langue). Détails : documentation, rubrique « Fichiers de langue ». Les propositions de langues sont bienvenues.

## Licence
Code d'Aléa : **GNU GPL v3.0** (voir `LICENSE`). Vous pouvez le réutiliser et le modifier ; toute version redistribuée doit rester sous GPL-3.0 avec son code source.

Composants tiers inclus :
- [SheetJS Community Edition](https://sheetjs.com) 0.18.5 — Apache 2.0 (`vendor/xlsx/LICENSE`).
- Police [Archivo](https://github.com/Omnibus-Type/Archivo) — SIL Open Font License 1.1 (`vendor/fonts/LICENSE-OFL.txt`).
- Wrapper Gradle (`distribution/android/gradle/wrapper/`) — Apache 2.0.

Historique : `CHANGELOG.md`.
