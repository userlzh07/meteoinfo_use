#!/usr/bin/env python3
import xarray as xr
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import glob
import os

# 路径配置
DATA_DIR = '/mnt/f/Meteoinfo/CMA_GD_Data'
OUTPUT_DIR = '/mnt/f/Meteoinfo/Output'
LOG_FILE = '/mnt/f/Meteoinfo/Logs/run.log'

# 农场坐标（修改为您的）
FARM_LAT, FARM_LON = 40.2, 116.5  # 示例：北京郊区
FARM_ELEV = 50  # 海拔(m)

def log(msg):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    line = f"[{timestamp}] {msg}"
    print(line)
    with open(LOG_FILE, 'a') as f:
        f.write(line + '\n')

def downscale(cma_file):
    """简单统计降尺度"""
    try:
        ds = xr.open_dataset(cma_file)
        
        # 提取最近格点
        t = ds['t2m'].sel(latitude=FARM_LAT, longitude=FARM_LON, method='nearest')
        
        # 地形修正（海拔每100m降0.6℃）
        farm_t = t.values - (FARM_ELEV * 0.006) - 273.15
        
        # 保存结果
        df = pd.DataFrame({
            'time': pd.to_datetime(t.time.values),
            'temp_c': farm_t,
            'temp_original': t.values - 273.15
        })
        
        today = datetime.now().strftime('%Y%m%d')
        output = f'{OUTPUT_DIR}/forecast_{today}.csv'
        df.to_csv(output, index=False, encoding='utf-8-sig')
        
        log(f"预报完成: {output}")
        log(f"温度范围: {df['temp_c'].min():.1f} ~ {df['temp_c'].max():.1f}℃")
        
        return output
        
    except Exception as e:
        log(f"错误: {str(e)}")
        return None

def run():
    """主流程"""
    log("="*50)
    log("启动B1降尺度预报")
    
    # 查找最新CMA文件
    files = sorted(glob.glob(f'{DATA_DIR}/*.nc'))
    if not files:
        log("错误: 无CMA数据文件")
        return
    
    latest = files[-1]
    log(f"处理: {os.path.basename(latest)}")
    
    # 执行降尺度
    downscale(latest)
    log("完成")

if __name__ == '__main__':
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    run()
