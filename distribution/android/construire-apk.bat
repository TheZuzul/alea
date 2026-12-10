@echo off
rem Construit l'APK signé, entièrement sur cet ordinateur.
cd /d "%~dp0"
if not exist signature.properties call creer-cle.bat
call gradlew.bat --no-daemon assembleRelease
if errorlevel 1 ( echo La construction a echoue. & pause & exit /b )
if not exist sortie mkdir sortie
copy /y app\build\outputs\apk\release\app-release.apk "sortie\Alea.apk" >nul
echo APK pret : sortie\Alea.apk
pause
