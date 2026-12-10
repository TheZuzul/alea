#!/bin/sh
# Construit l'APK signé, entièrement sur cet ordinateur.
set -e
cd "$(dirname "$0")"
[ -f signature.properties ] || sh ./creer-cle.sh
chmod +x gradlew
./gradlew --no-daemon assembleRelease
mkdir -p sortie
cp app/build/outputs/apk/release/app-release.apk "sortie/Alea.apk"
echo "APK prêt : sortie/Alea.apk"
