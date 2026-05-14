@echo off
chcp 65001 >nul
echo ==========================================
echo  中国科学技术大学（USTC）天气预报系统
echo ==========================================
echo.

set PYTHON=python
set OUTPUT_DIR=F:\Meteoinfo\Output
set METEOINFO_DIR=F:\Meteoinfo\Software

echo [1/3] 正在下载USTC天气预报数据...
%PYTHON% "F:\Meteoinfo\Scripts\download_ustc_weather.py"
if errorlevel 1 (
    echo 数据下载失败！
    pause
    exit /b 1
)
echo.

echo [2/3] 正在启动MeteoInfoLab绘图...
echo 请依次运行以下脚本：
echo   1. plot_ustc_timeseries.py - 时间序列图
echo   2. plot_ustc_map.py - 地图位置图
echo.

start "MeteoInfoLab" "%METEOINFO_DIR%\MeteoInfoLab.exe"

echo [3/3] 正在打开输出文件夹...
timeout /t 2 >nul
start explorer "%OUTPUT_DIR%"

echo.
echo ==========================================
echo  运行完成！
echo  输出文件夹: %OUTPUT_DIR%
echo ==========================================
pause
