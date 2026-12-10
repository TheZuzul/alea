#!/bin/sh
# Crée une clé de signature personnelle, sur cet ordinateur uniquement.
# Nécessite Java (fourni avec Android Studio : utilisez son terminal, ou ajoutez son JDK au PATH).
set -e
cd "$(dirname "$0")"
if [ -f signature.properties ]; then echo "Une clé existe déjà (signature.properties). Rien à faire."; exit 0; fi
printf "Choisissez un mot de passe (6 caractères minimum) : "; stty -echo; read MDP; stty echo; echo
mkdir -p cle
keytool -genkeypair -v -keystore cle/alea.jks -alias alea \
  -keyalg RSA -keysize 2048 -validity 10000 -storepass "$MDP" -keypass "$MDP" \
  -dname "CN=Alea, O=Usage personnel, C=FR"
printf "fichier=cle/alea.jks\nalias=alea\nmotDePasse=%s\n" "$MDP" > signature.properties
echo "Clé créée. Gardez une copie du dossier « cle » et de signature.properties : sans eux, les mises à jour de l'appli ne pourront pas remplacer l'ancienne version."
