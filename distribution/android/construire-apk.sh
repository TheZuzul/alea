#!/bin/sh
# Construit l'APK signé, entièrement sur cet ordinateur.
set -e
cd "$(dirname "$0")"
# 1. Page de l'appli (langues, documentation, exemples inclus) à partir de app/
PY=$(command -v python3 || command -v python || true)
if [ -n "$PY" ]; then "$PY" ../../outils/build_local.py
elif [ ! -f app/src/main/assets/index.html ]; then echo "Python 3 est nécessaire (python.org) pour générer la page de l'appli."; exit 1; fi
# 2. Clé personnelle, puis APK
[ -f signature.properties ] || sh ./creer-cle.sh
chmod +x gradlew
./gradlew --no-daemon assembleRelease
mkdir -p sortie
cp app/build/outputs/apk/release/app-release.apk "sortie/Alea.apk"
echo "APK prêt : sortie/Alea.apk"
