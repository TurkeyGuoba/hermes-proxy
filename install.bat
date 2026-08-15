@echo off
rem Hermes Proxy 一键安装脚本
chcp 65001 >nul
cd /d "%~dp0"
echo Installing Hermes Proxy plugin...
python install.py
if errorlevel 1 (
  echo Installation failed. Please check Python is available.
  pause
  exit /b 1
)
pause
