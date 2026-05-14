#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
下载中国区域 ERA5 再分析逐小时 2m 温度数据 (Open-Meteo Archive API)
支持断点续传和错误重试
"""
import requests
import csv
import os
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

OUTPUT_DIR = 'F:/Meteoinfo/hw1/data'
os.makedirs(OUTPUT_DIR, exist_ok=True)

LATS = list(range(18, 55))
LONS = list(range(73, 136))

MONTHS = [
    {'name': '2024-01', 'start': '2024-01-01', 'end': '2024-01-31'},
    {'name': '2024-07', 'start': '2024-07-01', 'end': '2024-07-31'},
]

API_URL = "https://archive-api.open-meteo.com/v1/archive"
MAX_WORKERS = 20


def load_existing_points(csv_path):
    """读取已下载的格点，返回 (lat, lon) 集合"""
    points = set()
    if not os.path.exists(csv_path):
        return points
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                points.add((float(row['lat']), float(row['lon'])))
            except:
                pass
    return points


def fetch_point(lat, lon, start, end, month_name):
    params = {
        "latitude": lat,
        "longitude": lon,
        "start_date": start,
        "end_date": end,
        "hourly": ["temperature_2m"],
        "timezone": "UTC",
    }
    for attempt in range(3):
        try:
            resp = requests.get(API_URL, params=params, timeout=20)
            resp.raise_for_status()
            data = resp.json()
            times = data['hourly']['time']
            temps = data['hourly']['temperature_2m']
            records = []
            for t, temp in zip(times, temps):
                records.append({
                    'lat': lat, 'lon': lon, 'time': t,
                    'temp': temp, 'month': month_name,
                })
            return {'ok': True, 'records': records}
        except Exception as e:
            if attempt < 2:
                time.sleep(1)
            else:
                return {'ok': False, 'lat': lat, 'lon': lon, 'msg': str(e)}


def download_month(month_info):
    name = month_info['name']
    start = month_info['start']
    end = month_info['end']
    out_file = os.path.join(OUTPUT_DIR, f"china_hourly_temp_{name}.csv")

    existing = load_existing_points(out_file)
    print(f"\n===== {name} =====")
    print(f"已有格点: {len(existing)}")

    # 构建待下载列表
    tasks = []
    for lat in LATS:
        for lon in LONS:
            if (lat, lon) not in existing:
                tasks.append((lat, lon, start, end, name))

    if not tasks:
        print(f"{name} 已全部下载，跳过。")
        return out_file

    print(f"待下载格点: {len(tasks)}")

    # 追加模式写 CSV
    file_exists = os.path.exists(out_file)
    with open(out_file, 'a', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['lat', 'lon', 'time', 'temp', 'month'])
        if not file_exists:
            writer.writeheader()

        done = 0
        errors = []
        t0 = time.time()

        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
            future_to_task = {
                executor.submit(fetch_point, *task): task
                for task in tasks
            }
            for future in as_completed(future_to_task):
                result = future.result()
                done += 1
                if result['ok']:
                    writer.writerows(result['records'])
                else:
                    errors.append(result)

                if done % 200 == 0 or done == len(tasks):
                    elapsed = time.time() - t0
                    rate = done / elapsed if elapsed > 0 else 0
                    eta = (len(tasks) - done) / rate if rate > 0 else 0
                    print(f"  {done}/{len(tasks)} ({100*done/len(tasks):.1f}%) | "
                          f"错误: {len(errors)} | 速率: {rate:.1f}pts/s | ETA: {eta/60:.1f}min")

    print(f"{name} 完成。总错误: {len(errors)}")
    if errors:
        err_file = os.path.join(OUTPUT_DIR, f"errors_{name}_retry.csv")
        with open(err_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=['lat', 'lon', 'msg'])
            writer.writeheader()
            for e in errors:
                writer.writerow({'lat': e['lat'], 'lon': e['lon'], 'msg': e['msg']})
    return out_file


if __name__ == '__main__':
    for m in MONTHS:
        download_month(m)
    print("\n全部完成！")
