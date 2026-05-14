@echo off
chcp 65001 >nul
echo ==========================================
echo  Hefei City + USTC Detailed Forecast
echo ==========================================
echo.

set PYTHON=python
set OUTPUT_DIR=F:\Meteoinfo\Output
set METEOINFO_DIR=F:\Meteoinfo\Software
set SCRIPT_DIR=F:\Meteoinfo\Scripts

echo [1/4] Checking regional data...
if not exist "%OUTPUT_DIR%\regional_forecast.csv" (
    echo Regional data not found. Downloading now...
    %PYTHON% "%SCRIPT_DIR%\download_regional_forecast.py"
    if errorlevel 1 (
        echo Download failed!
        pause
        exit /b 1
    )
) else (
    echo Regional data found. Skipping download.
)
echo.

echo [2/4] Starting MeteoInfoLab...
echo.
echo Please run these scripts in order:
echo   1. plot_hefei_forecast.py      - Hefei detailed view
echo   2. plot_regional_forecast.py   - Anhui+Jiangsu region
echo   3. plot_ustc_timeseries.py     - USTC time series
echo   4. plot_ustc_map.py            - USTC location maps
echo.
echo Tip: Press F5 to run each script
echo.

start "MeteoInfoLab" "%METEOINFO_DIR%\MeteoInfoLab.exe"

echo [3/4] Waiting for MeteoInfoLab to start...
timeout /t 3 >nul

echo [4/4] Opening output folder...
start explorer "%OUTPUT_DIR%"

echo.
echo ==========================================
echo  Ready!
echo  Output: %OUTPUT_DIR%
echo ==========================================
pause
