@echo off
chcp 65001 >nul
cd /d "%~dp0"
title e-Tebligat Paneli - DEMO (sahte veri)
python demo.py %*
pause
