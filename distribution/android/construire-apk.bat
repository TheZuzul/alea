@echo off
rem Construit l'APK signé, entièrement sur cet ordinateur.
cd /d "%~dp0"
rem 1. Page de l'appli (langues, documentation, exemples inclus) a partir de app\
set PY=
where py >nul 2>nul && set PY=py -3
if not defined PY ( where python >nul 2>nul && set PY=python )
if defined PY ( %PY% ..\..\outils\build_local.py ) else ( if not exist app\src\main\assets\index.html ( echo Python 3 est necessaire ^(python.org^) pour generer la page de l'appli. & pause & exit /b ) )
if errorlevel 1 ( echo La generation de la page a echoue. & pause & exit /b )
rem 2. Cle personnelle, puis APK
if not exist signature.properties call creer-cle.bat
call gradlew.bat --no-daemon assembleRelease
if errorlevel 1 ( echo La construction a echoue. & pause & exit /b )
if not exist sortie mkdir sortie
copy /y app\build\outputs\apk\release\app-release.apk "sortie\Alea.apk" >nul
echo APK pret : sortie\Alea.apk
pause
