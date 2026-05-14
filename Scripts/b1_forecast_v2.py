#!/usr/bin/env python3
import pandas as pd
import numpy as np
from datetime import datetime
import os

# 路径配置
OUTPUT_DIR = '/mnt/f/Meteoinfo/Output'
LOG_FILE = '/mnt/f/Meteoinfo/Logs/run.log'

# 农场参数（修改为您的）
FARM_LAT, FARM_LON = 31.8226, 117.2814
FARM_ELEV = 50  # 海拔(m)

def log(msg):
    t = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    line = f"[{t}] {msg}"
    print(line)
    with open(LOG_FILE, 'a') as f:
        f.write(line + '\n')

def downscale_openmeteo(input_file):
    """Open-Meteo数据降尺度"""
    df = pd.read_csv(input_file)
    
    # 地形修正（海拔每100m降0.6℃）
    elevation_corr = FARM_ELEV * 0.006
    
    # 应用修正
    df['temp_farm'] = df['temp_c'] - elevation_corr
    
    # 风速地形阻挡（减速20%）
    df['wind_farm'] = df['wind'] * 0.8
    
    # 保存
    today = datetime.now().strftime('%Y%m%d')
    output = f'{OUTPUT_DIR}/farm_forecast_{today}.csv'
    df.to_csv(output, index=False)
    
    log(f"降尺度完成: {output}")
    log(f"温度范围: {df['temp_farm'].min():.1f} ~ {df['temp_farm'].max():.1f}℃")
    log(f"平均风速: {df['wind_farm'].mean():.1f} m/s")
    
    return output

def run():
    log("="*50)
    log("启动B1降尺度预报（Open-Meteo数据源）")
    
    input_file = f'{OUTPUT_DIR}/openmeteo_forecast.csv'
    if not os.path.exists(input_file):
        log(f"错误: 找不到 {input_file}")
        return
    
    downscale_openmeteo(input_file)
    log("完成")

if __name__ == '__main__':
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    run()
