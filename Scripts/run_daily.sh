#!/bin/bash
# 每日自动预报

cd /mnt/f/Meteoinfo
source venv/bin/activate

echo ">>> $(date) 开始预报"

# 1. 下载Open-Meteo数据
python Scripts/download_openmeteo.py

# 2. 降尺度处理
python Scripts/b1_forecast_v2.py

echo ">>> $(date) 预报完成"
