@echo off
rem Crée une clé de signature personnelle, sur cet ordinateur uniquement.
rem Nécessite Java (fourni avec Android Studio, dossier jbr\bin).
cd /d "%~dp0"
if exist signature.properties ( echo Une cle existe deja ^(signature.properties^). & pause & exit /b )
set /p MDP=Choisissez un mot de passe (6 caracteres minimum) : 
if not exist cle mkdir cle
keytool -genkeypair -v -keystore cle\alea.jks -alias alea -keyalg RSA -keysize 2048 -validity 10000 -storepass "%MDP%" -keypass "%MDP%" -dname "CN=Alea, O=Usage personnel, C=FR"
if errorlevel 1 ( echo Echec : keytool introuvable ? Lancez ce fichier depuis le terminal d'Android Studio. & pause & exit /b )
(echo fichier=cle/alea.jks& echo alias=alea& echo motDePasse=%MDP%)> signature.properties
echo Cle creee. Gardez une copie du dossier "cle" et de signature.properties.
pause
