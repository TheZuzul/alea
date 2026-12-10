# Aléa — application Android (mode local)

Projet Android minimal : une WebView qui affiche `app/src/main/assets/index.html`,
la même page que la version ordinateur, avec toutes les données incluses.
L'application **n'a pas la permission Internet** : tout fonctionne hors ligne.

- Les personnalisations restent dans l'application.
- Les exports Excel / JSON vont dans le dossier **Téléchargements** du téléphone.
- L'import ouvre le sélecteur de fichiers d'Android.
- Le bouton Retour du téléphone revient à l'écran précédent.

## Construire l'APK sur votre ordinateur (rien n'est envoyé en ligne)

Vos tables et ce projet ne quittent pas votre ordinateur. Seuls les outils officiels
de Google (Android Studio, SDK, Gradle) sont téléchargés, une seule fois, à l'installation.

1. **Installez Android Studio** (gratuit, Windows / macOS / Linux) depuis le site officiel
   developer.android.com/studio, avec les options par défaut.
2. **Ouvrez ce dossier** dans Android Studio (*File → Open*). Au premier lancement, il
   télécharge le SDK Android 34 et Gradle, puis crée `local.properties` : laissez-le finir
   (barre de progression en bas). S'il propose une mise à jour du plugin Gradle, refusez.
3. **Créez votre clé personnelle** : dans Android Studio, onglet *Terminal* (en bas), tapez
   - Windows : `creer-cle.bat`
   - macOS / Linux : `sh creer-cle.sh`

   Choisissez un mot de passe. La clé est créée dans le dossier `cle/` et
   `signature.properties`. **Gardez-en une copie** : il faut la même clé pour installer
   une mise à jour par-dessus l'ancienne version.
4. **Construisez l'APK** dans le même terminal :
   - Windows : `construire-apk.bat`
   - macOS / Linux : `sh construire-apk.sh`

   Résultat : `sortie/Alea.apk`, signé avec votre clé.

(Alternative sans terminal : menu *Build → Generate Signed App Bundle / APK → APK*,
puis choisir la clé `cle/alea.jks`.)

## Installer sur le téléphone

Copiez `Alea.apk` sur le téléphone (câble USB, carte SD…), ouvrez-le depuis
l'application Fichiers et autorisez « installer des applications inconnues » pour celle-ci.

La clé est personnelle et sans lien avec le Play Store : c'est le fonctionnement normal pour
une application installée à la main.

## Mettre à jour les données

Dans le projet principal : `python3 outils/build_local.py`,
qui régénère `app/src/main/assets/index.html`. Augmentez ensuite `versionCode` et
`versionName` dans `app/build.gradle`, puis relancez `construire-apk`.
