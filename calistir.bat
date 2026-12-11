@echo off
chcp 65001 >nul
echo Arkadasli Flappy baslatiliyor...
where python >nul 2>&1 && (set PY=python) || (set PY=py)
%PY% -m pip install -r requirements.txt
%PY% main.py
pause
