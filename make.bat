@echo off
set VOUCHERS_PAUSE=1
cd /d "%~dp0"
echo.
echo ======================================
echo   Skycomm Vouchers
echo   by Blessed Tanaka Saunyama
echo   dedicated to Vincent Kurauvoune
echo   saunyamabt.dev ^| 0787869769
echo ======================================
echo.
where python >nul 2>nul
if %errorlevel%==0 (
    python tokens.py %*
    goto end
)
where py >nul 2>nul
if %errorlevel%==0 (
    py tokens.py %*
    goto end
)
echo [!] Python is NOT installed on this computer.
echo.
echo Install Python first:
echo   1. Go to https://www.python.org/downloads/
echo   2. Download and install Python
echo   3. IMPORTANT: tick "Add Python to PATH" during install
echo   4. Run make.bat again
echo.
echo The PDF library installs itself the first time (internet needed).
echo.
:end
pause

