@echo off
chcp 65001 >nul
cd /d "%~dp0"
title e-Tebligat Paneli
python app.py
pause
