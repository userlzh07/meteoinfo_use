@echo off
chcp 65001 >nul
echo ==========================================
echo  USTC Weather Forecast - Complete System
echo ==========================================
echo.

set PYTHON=python
set OUTPUT_DIR=F:\Meteoinfo\Output
set METEOINFO_DIR=F:\Meteoinfo\Software
set SCRIPT_DIR=F:\Meteoinfo\Scripts

echo [Step 1/5] Downloading USTC point forecast...
%PYTHON% "%SCRIPT_DIR%\download_ustc_weather.py"
if errorlevel 1 (
    echo USTC download failed!
    pause
    exit /b 1
)
echo.

echo [Step 2/5] Downloading regional forecast...
%PYTHON% "%SCRIPT_DIR%\download_regional_forecast.py"
if errorlevel 1 (
    echo Regional download failed!
    pause
    exit /b 1
)
echo.

echo [Step 3/5] Starting MeteoInfoLab...
echo.
echo Available scripts to run:
echo  +----------------------------+----------------------------+
echo  ^| USTC (Single Point)        ^| Regional (Grid)            ^|
echo  +----------------------------+----------------------------+
echo  ^| plot_ustc_timeseries.py    ^| plot_regional_forecast.py  ^|
echo  ^| plot_ustc_map.py           ^| plot_hefei_forecast.py     ^|
echo  +----------------------------+----------------------------+
echo.
echo Run order suggestion:
echo   1. plot_hefei_forecast.py      (Hefei detail - USTC focus)
echo   2. plot_regional_forecast.py   (Anhui+Jiangsu region)
echo   3. plot_ustc_timeseries.py     (USTC 7-day forecast)
echo   4. plot_ustc_map.py            (USTC location maps)
echo.

start "MeteoInfoLab" "%METEOINFO_DIR%\MeteoInfoLab.exe"

echo [Step 4/5] Waiting...
timeout /t 3 >nul

echo [Step 5/5] Opening output folder...
start explorer "%OUTPUT_DIR%"

echo.
echo ==========================================
echo  All downloads complete!
echo  Output folder: %OUTPUT_DIR%
echo ==========================================
echo.
echo Generated files preview:
echo   - ustc_*.png       (USTC single point)
echo   - regional_*.png   (Anhui+Jiangsu region)
echo   - hefei_*.png      (Hefei city detail)
echo.
pause
