@echo off
chcp 65001 >nul
echo ==========================================
echo  MeteoInfoLab 自动化绘图脚本
echo ==========================================
echo.

set METEOINFO_JAR=F:\Meteoinfo\Software\meteoinfo-lab.jar
set SCRIPT_DIR=F:\Meteoinfo\Scripts
set OUTPUT_DIR=F:\Meteoinfo\Output
set JAVA_HOME=F:\Java\jdk-17

echo 正在检查Java环境...
if not exist "%JAVA_HOME%\bin\java.exe" (
    echo 错误: 找不到Java，请检查JAVA_HOME设置
    pause
    exit /b 1
)

echo 正在运行时间序列绘图脚本...
"%JAVA_HOME%\bin\java.exe" -jar "%METEOINFO_JAR%" "%SCRIPT_DIR%\plot_ustc_timeseries.py"
if errorlevel 1 (
    echo 时间序列绘图失败
    pause
    exit /b 1
)

echo 正在运行地图绘图脚本...
"%JAVA_HOME%\bin\java.exe" -jar "%METEOINFO_JAR%" "%SCRIPT_DIR%\plot_ustc_map.py"
if errorlevel 1 (
    echo 地图绘图失败
    pause
    exit /b 1
)

echo.
echo ==========================================
echo  所有图表绘制完成！
echo  输出文件夹: %OUTPUT_DIR%
echo ==========================================
start explorer "%OUTPUT_DIR%"
pause
