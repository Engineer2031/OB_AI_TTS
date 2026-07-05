@echo off

echo ==============================
echo Building OB_AI_TTS...
echo ==============================

pyinstaller ^
--noconfirm ^
--windowed ^
--clean ^
--name OB_AI_TTS ^
--icon=icons\ob_ai_tts.ico ^
--add-data "piper;piper" ^
--hidden-import piper ^
app.py

echo.
echo ==============================
echo Build completed.
echo ==============================
pause