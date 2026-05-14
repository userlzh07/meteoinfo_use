#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
低并发补漏脚本，处理 429 Too Many Requests
"""
import requests
import csv
import os
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

OUTPUT_DIR = 'F:/Meteoinfo/hw1/data'
API_URL = "https://archive-api.open-meteo.com/v1/archive"
MAX_WORKERS = 3

LATS = list(range(18, 55))
LONS = list(range(73, 136))

MONTHS = [
    {'name': '2024-01', 'start': '2024-01-01', 'end': '2024-01-31'},
    {'name': '2024-07', 'start': '2024-07-01', 'end': '2024-07-31'},
]


def load_existing_points(csv_path):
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
    for attempt in range(5):
        try:
            resp = requests.get(API_URL, params=params, timeout=30)
            if resp.status_code == 429:
                time.sleep(5 + attempt * 3)
                continue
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
            time.sleep(2 + attempt)
    return {'ok': False, 'lat': lat, 'lon': lon, 'msg': 'max retries exceeded'}


for m in MONTHS:
    name = m['name']
    out_file = os.path.join(OUTPUT_DIR, f"china_hourly_temp_{name}.csv")
    existing = load_existing_points(out_file)
    missing = [(lat, lon, m['start'], m['end'], name)
               for lat in LATS for lon in LONS if (lat, lon) not in existing]
    if not missing:
        print(f"{name} 已完整，跳过")
        continue

    print(f"\n{name}: 补漏 {len(missing)} 个点")
    file_exists = os.path.exists(out_file)
    with open(out_file, 'a', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['lat', 'lon', 'time', 'temp', 'month'])
        if not file_exists:
            writer.writeheader()

        done = 0
        errors = []
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
            futures = {executor.submit(fetch_point, *task): task for task in missing}
            for future in as_completed(futures):
                res = future.result()
                done += 1
                if res['ok']:
                    writer.writerows(res['records'])
                else:
                    errors.append(res)
                if done % 50 == 0 or done == len(missing):
                    print(f"  {done}/{len(missing)} done, errors: {len(errors)}")
    print(f"{name} 补漏完成，剩余错误: {len(errors)}")
    if errors:
        err_file = os.path.join(OUTPUT_DIR, f"errors_{name}_final.csv")
        with open(err_file, 'w', newline='', encoding='utf-8') as f:
            w = csv.DictWriter(f, fieldnames=['lat', 'lon', 'msg'])
            w.writeheader()
            for e in errors:
                w.writerow({'lat': e['lat'], 'lon': e['lon'], 'msg': e['msg']})

print("\n全部补漏完成")
