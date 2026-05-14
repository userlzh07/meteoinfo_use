#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
下载中国区域 ERA5 再分析逐小时 2m 温度数据 (Open-Meteo Archive API)
空间范围: 18-54°N, 73-135°E, 分辨率 1°
时间: 2024年1月(冬季) 和 2024年7月(夏季)
"""
import requests
import csv
import os
import time
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

# ========== 配置 ==========
OUTPUT_DIR = 'F:/Meteoinfo/hw1/data'
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 中国区域网格 (1°分辨率)
LATS = list(range(18, 55))   # 18~54°N
LONS = list(range(73, 136))  # 73~135°E

MONTHS = [
    {'name': '2024-01', 'start': '2024-01-01', 'end': '2024-01-31'},
    {'name': '2024-07', 'start': '2024-07-01', 'end': '2024-07-31'},
]

API_URL = "https://archive-api.open-meteo.com/v1/archive"
MAX_WORKERS = 16  # 并发数
# ==========================


def fetch_point(lat, lon, start, end, month_name):
    """下载单点数据，返回记录列表"""
    params = {
        "latitude": lat,
        "longitude": lon,
        "start_date": start,
        "end_date": end,
        "hourly": ["temperature_2m"],
        "timezone": "UTC",
    }
    try:
        resp = requests.get(API_URL, params=params, timeout=15)
        resp.raise_for_status()
        data = resp.json()
        times = data['hourly']['time']
        temps = data['hourly']['temperature_2m']
        records = []
        for t, temp in zip(times, temps):
            records.append({
                'lat': lat,
                'lon': lon,
                'time': t,
                'temp': temp,
                'month': month_name,
            })
        return records
    except Exception as e:
        # 返回错误标记
        return {'error': True, 'lat': lat, 'lon': lon, 'msg': str(e)}


def download_month(month_info):
    """下载整月全部格点数据"""
    name = month_info['name']
    start = month_info['start']
    end = month_info['end']
    out_file = os.path.join(OUTPUT_DIR, f"china_hourly_temp_{name}.csv")

    print(f"\n===== 开始下载 {name} =====")
    print(f"格点数: {len(LATS)} x {len(LONS)} = {len(LATS)*len(LONS)}")
    print(f"时间范围: {start} ~ {end}")

    # 生成任务列表
    tasks = [(lat, lon, start, end, name)
             for lat in LATS for lon in LONS]

    all_records = []
    errors = []
    done = 0
    total = len(tasks)
    t0 = time.time()

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        future_to_task = {
            executor.submit(fetch_point, *task): task
            for task in tasks
        }
        for future in as_completed(future_to_task):
            result = future.result()
            done += 1
            if isinstance(result, list):
                all_records.extend(result)
            else:
                errors.append(result)
                # 打印部分错误
                if len(errors) <= 5 or len(errors) % 50 == 0:
                    print(f"  错误 {len(errors)}: {result['lat']},{result['lon']} -> {result['msg']}")

            if done % 200 == 0 or done == total:
                elapsed = time.time() - t0
                rate = done / elapsed if elapsed > 0 else 0
                eta = (total - done) / rate if rate > 0 else 0
                print(f"  进度: {done}/{total} ({100*done/total:.1f}%) | "
                      f"成功记录: {len(all_records)} | 错误: {len(errors)} | "
                      f"速率: {rate:.1f}pts/s | ETA: {eta/60:.1f}min")

    print(f"\n{name} 下载完成: 成功记录={len(all_records)}, 错误格点={len(errors)}")

    # 保存 CSV
    with open(out_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['lat', 'lon', 'time', 'temp', 'month'])
        writer.writeheader()
        writer.writerows(all_records)
    print(f"已保存: {out_file} ({os.path.getsize(out_file)/1024/1024:.2f} MB)")

    # 保存错误日志
    if errors:
        err_file = os.path.join(OUTPUT_DIR, f"errors_{name}.csv")
        with open(err_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=['lat', 'lon', 'msg'])
            writer.writeheader()
            for e in errors:
                writer.writerow({'lat': e['lat'], 'lon': e['lon'], 'msg': e['msg']})
        print(f"错误日志: {err_file}")

    return out_file


if __name__ == '__main__':
    for m in MONTHS:
        download_month(m)
    print("\n===== 全部下载完成 =====")
