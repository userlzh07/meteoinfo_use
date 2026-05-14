@echo off
chcp 65001 >nul
echo ==========================================
echo  Anhui + Jiangsu Regional Forecast System
echo ==========================================
echo.

set PYTHON=python
set OUTPUT_DIR=F:\Meteoinfo\Output
set METEOINFO_DIR=F:\Meteoinfo\Software

echo [1/3] Downloading regional forecast data...
%PYTHON% "F:\Meteoinfo\Scripts\download_regional_forecast.py"
if errorlevel 1 (
    echo Data download failed!
    pause
    exit /b 1
)
echo.

echo [2/3] Starting MeteoInfoLab for plotting...
echo Please run: plot_regional_forecast.py
echo.

start "MeteoInfoLab" "%METEOINFO_DIR%\MeteoInfoLab.exe"

echo [3/3] Opening output folder...
timeout /t 2 >nul
start explorer "%OUTPUT_DIR%"

echo.
echo ==========================================
echo  Done!
echo  Output folder: %OUTPUT_DIR%
echo ==========================================
pause
