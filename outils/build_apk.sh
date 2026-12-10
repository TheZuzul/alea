#!/bin/sh
# Construit l'APK signé sans Gradle, avec les outils en ligne de commande :
#   aapt2 (ressources), javac (JDK), d8 (DEX), apksigner (signature), keytool (JDK, clé).
# OUTILS : dossier contenant aapt2, android.jar, d8.jar, apksigner.jar
# CLE    : keystore personnel (créé s'il n'existe pas), MDP dans CLE.mdp
set -e
RACINE=$(cd "$(dirname "$0")/.." && pwd)
OUTILS=${OUTILS:?"Définissez OUTILS : dossier contenant aapt2, android.jar, d8.jar et apksigner.jar"}
SRC="$RACINE/distribution/android/app/src/main"
TMP="$RACINE/distribution/android/build-cli"
CLE=${CLE:-$RACINE/distribution/cle/alea.jks}
VERSION=$(cat "$RACINE/VERSION")
CODE=$(echo "$VERSION" | awk -F. '{print $1*10000+$2*100+$3}')

rm -rf "$TMP"; mkdir -p "$TMP/res" "$TMP/classes" "$TMP/dex"

# 1. Ressources
"$OUTILS/aapt2" compile --dir "$SRC/res" -o "$TMP/res"
sed 's#<manifest xmlns:android="http://schemas.android.com/apk/res/android">#<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="io.github.thezuzul.alea">#' \
  "$SRC/AndroidManifest.xml" > "$TMP/AndroidManifest.xml"
"$OUTILS/aapt2" link -I "$OUTILS/android.jar" --manifest "$TMP/AndroidManifest.xml" \
  --min-sdk-version 26 --target-sdk-version 34 --version-code "$CODE" --version-name "$VERSION" \
  -A "$SRC/assets" -o "$TMP/base.apk" "$TMP"/res/*.flat

# 2. Code Java -> DEX
javac --release 11 -cp "$OUTILS/android.jar" -nowarn \
  -d "$TMP/classes" $(find "$SRC/java" -name '*.java')
(cd "$TMP/classes" && jar cf "$TMP/classes.jar" .)
java -cp "$OUTILS/d8.jar" com.android.tools.r8.D8 --release --min-api 26 \
  --lib "$OUTILS/android.jar" --output "$TMP/dex" "$TMP/classes.jar"

# 3. Assemblage + alignement (fichiers non compressés alignés sur 4 octets)
python3 - "$TMP/base.apk" "$TMP/dex/classes.dex" "$TMP/aligne.apk" <<'PY'
import sys, zipfile
base, dex, out = sys.argv[1:]
src = zipfile.ZipFile(base)
with open(out, 'wb') as f:
    z = zipfile.ZipFile(f, 'w')
    entrees = [(i, src.read(i.filename)) for i in src.infolist()] + [(zipfile.ZipInfo('classes.dex', (2008,1,1,0,0,0)), open(dex,'rb').read())]
    for info, data in entrees:
        ni = zipfile.ZipInfo(info.filename, info.date_time)
        ni.compress_type = zipfile.ZIP_STORED if info.filename in ('resources.arsc',) or info.compress_type == zipfile.ZIP_STORED else zipfile.ZIP_DEFLATED
        ni.external_attr = info.external_attr
        if ni.compress_type == zipfile.ZIP_STORED:
            debut = f.tell() + 30 + len(ni.filename.encode())
            ni.extra = b'\0' * ((4 - debut % 4) % 4)
        z.writestr(ni, data)
    z.close()
PY

# 4. Clé personnelle (créée une seule fois)
if [ ! -f "$CLE" ]; then
  mkdir -p "$(dirname "$CLE")"
  MDP=$(python3 -c "import secrets,string;print(''.join(secrets.choice(string.ascii_letters+string.digits) for _ in range(20)))")
  keytool -genkeypair -keystore "$CLE" -alias alea -keyalg RSA -keysize 2048 -validity 10000 \
    -storepass "$MDP" -keypass "$MDP" -dname "CN=Alea, O=Usage personnel, C=FR" 2>/dev/null
  printf '%s\n' "$MDP" > "$CLE.mdp"
fi

# 5. Signature (v1 + v2 + v3) et vérification
SORTIE="$RACINE/distribution/Alea v$VERSION.apk"
java -jar "$OUTILS/apksigner.jar" sign --ks "$CLE" --ks-key-alias alea \
  --ks-pass "file:$CLE.mdp" --out "$SORTIE" "$TMP/aligne.apk"
java -jar "$OUTILS/apksigner.jar" verify --verbose "$SORTIE" | head -5
echo "APK : $SORTIE"
