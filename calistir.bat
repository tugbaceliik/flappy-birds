@echo off
chcp 65001 >nul
cd /d "%~dp0"
set PY=python
where python >nul 2>&1 || set PY=py
%PY% --version >nul 2>&1
if errorlevel 1 goto yok
echo Arkadasli Flappy baslatiliyor...
%PY% -m pip install -r requirements.txt
%PY% main.py
pause
exit /b
:yok
echo Python bulunamadi. python.org adresinden Python kurun.
echo Kurulumda "Add Python to PATH" kutusunu isaretleyin.
pause
