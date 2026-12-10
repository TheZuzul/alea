# Aléa — application Android (mode local)

Projet Android minimal : une WebView qui affiche `app/src/main/assets/index.html`,
la même page que la version ordinateur, avec toutes les données incluses.
L'application **n'a pas la permission Internet** : tout fonctionne hors ligne.

- Les personnalisations restent dans l'application.
- Les exports Excel / JSON vont dans le dossier **Téléchargements** du téléphone.
- L'import ouvre le sélecteur de fichiers d'Android.
- Le bouton Retour du téléphone revient à l'écran précédent.

## Construire l'APK

Deux façons. Dans les deux cas, gardez précieusement **votre clé de signature** (`cle/alea.jks` et son mot de passe) :
Android n'accepte une mise à jour que si elle est signée avec la même clé que la version installée.

### A. Sur GitHub, sans rien installer (GitHub Actions)

1. Sur le dépôt : onglet **Actions** › workflow **APK** › **Run workflow** (branche `main`).
   Cochez **publier** pour attacher l'APK à la release `v<VERSION>` (créée si elle n'existe pas).
2. Au bout de 3 à 5 minutes : l'APK est dans la release (onglet *Releases*) et, dans tous les cas,
   en bas de la page de l'exécution (*Artifacts*, fichier zip contenant l'APK).
3. Ensuite, chaque étiquette poussée (`git tag v0.3.0` puis `git push --tags`) construit et publie l'APK automatiquement.

Signature : sans configuration, l'APK est signé avec une clé de débogage **différente à chaque construction**,
donc chaque nouvelle version oblige à désinstaller l'ancienne (et à perdre ses données, sauf export).
Pour signer avec votre clé, une seule fois :
1. Créez la clé sur votre ordinateur (`creer-cle.bat` ou `sh creer-cle.sh`, voir B.3).
2. Convertissez-la en texte :
   - Windows (PowerShell, dans `distribution/android`) : `[Convert]::ToBase64String([IO.File]::ReadAllBytes("cle\alea.jks")) | Set-Clipboard`
   - macOS : `base64 -i cle/alea.jks | pbcopy` — Linux : `base64 -w0 cle/alea.jks`
3. Sur GitHub : **Settings › Secrets and variables › Actions › New repository secret** :
   `ALEA_CLE_B64` = le texte copié ; `ALEA_CLE_MDP` = le mot de passe de la clé.

Les secrets sont chiffrés par GitHub et ne sont visibles par personne, pas même dans le journal de construction.
Si vous préférez que la clé ne quitte jamais votre ordinateur, utilisez la méthode B.

### B. Sur votre ordinateur (Android Studio)

1. **Installez Android Studio** (gratuit, Windows / macOS / Linux) depuis developer.android.com/studio,
   et **Python 3** depuis python.org (sous Windows, cochez « Add python.exe to PATH »).
2. **Récupérez le dépôt** (bouton *Code › Download ZIP* sur GitHub, ou `git clone`), puis ouvrez le dossier
   `distribution/android` dans Android Studio (*File → Open*). Au premier lancement, il télécharge le SDK Android 34
   et Gradle : laissez-le finir. S'il propose une mise à jour du plugin Gradle, refusez.
3. **Créez votre clé personnelle**, une seule fois : onglet *Terminal* d'Android Studio,
   `creer-cle.bat` (Windows) ou `sh creer-cle.sh` (macOS / Linux). La clé va dans `cle/` et `signature.properties`
   (jamais envoyés dans Git).
4. **Construisez** dans le même terminal : `construire-apk.bat` ou `sh construire-apk.sh`.
   Le script génère la page de l'appli avec Python, puis l'APK : `sortie/Alea.apk`.

Sans Python, lancez d'abord `outils/build_local.py` autrement : sinon la construction s'arrête avec un message,
car l'APK serait vide.

## Installer sur le téléphone

Copiez `Alea.apk` sur le téléphone (câble USB, carte SD…), ouvrez-le depuis
l'application Fichiers et autorisez « installer des applications inconnues » pour celle-ci.

La clé est personnelle et sans lien avec le Play Store : c'est le fonctionnement normal pour
une application installée à la main.

## Publier une nouvelle version

Augmentez `versionCode` (nombre entier, toujours croissant) et `versionName` dans `app/build.gradle`,
ainsi que le fichier `VERSION` à la racine, puis reconstruisez (A ou B). `construire-apk` régénère la page
lui-même ; sinon `python3 outils/build_local.py`.
