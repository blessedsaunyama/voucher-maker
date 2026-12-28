@echo off
cd /d "%~dp0"
echo Building Windows exe...
echo.
python -m PyInstaller --onefile --console --name "Voucher Maker" --add-data "settings.txt;." tokens.py
echo.
echo Done. Look in the dist folder for "Voucher Maker.exe".
echo Put settings.txt beside the exe so you can edit it.
pause
