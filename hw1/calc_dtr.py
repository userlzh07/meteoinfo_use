#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
计算月平均昼夜温差 (Diurnal Temperature Range, DTR)
并对缺失格点进行空间插值补全
"""
import csv
import os
import json
import numpy as np
from datetime import datetime
from collections import defaultdict

DATA_DIR = 'F:/Meteoinfo/hw1/data'
OUT_DIR = 'F:/Meteoinfo/hw1/output'
os.makedirs(OUT_DIR, exist_ok=True)

LATS = np.array(list(range(18, 55)), dtype=float)
LONS = np.array(list(range(73, 136)), dtype=float)


def idw_interpolate_grid(grid, mask_valid, lats, lons, power=2):
    """
    对缺失格点做反距离权重插值 (IDW)
    grid: 2D array, 缺失处为 np.nan
    mask_valid: bool 2D array
    """
    ny, nx = grid.shape
    filled = grid.copy()
    # 构建有效点坐标和值
    valid_y, valid_x = np.where(mask_valid)
    valid_values = grid[mask_valid]
    valid_lats = lats[valid_y]
    valid_lons = lons[valid_x]

    # 对缺失点插值
    missing_y, missing_x = np.where(~mask_valid)
    for iy, ix in zip(missing_y, missing_x):
        lat0 = lats[iy]
        lon0 = lons[ix]
        # 计算距离（简化为经纬度欧氏距离，单位度）
        dists = np.sqrt((valid_lats - lat0)**2 + (valid_lons - lon0)**2)
        # 避免除以0
        dists = np.where(dists < 1e-6, 1e-6, dists)
        weights = 1.0 / (dists ** power)
        filled[iy, ix] = np.sum(weights * valid_values) / np.sum(weights)
    return filled


def process_month(month_name):
    csv_path = os.path.join(DATA_DIR, f'china_hourly_temp_{month_name}.csv')
    print(f"\n===== 处理 {month_name} =====")

    # 读取数据
    data_by_point = defaultdict(list)
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            lat = float(row['lat'])
            lon = float(row['lon'])
            temp = float(row['temp'])
            time_str = row['time']
            data_by_point[(lat, lon)].append((time_str, temp))

    print(f"读取到 {len(data_by_point)} 个格点")

    # 计算每个格点的月平均 DTR
    dtr_dict = {}
    for (lat, lon), records in data_by_point.items():
        # 按日期分组
        daily_temps = defaultdict(list)
        for t_str, temp in records:
            date = t_str[:10]  # YYYY-MM-DD
            daily_temps[date].append(temp)

        # 计算每天的 DTR
        daily_dtr = []
        for date, temps in daily_temps.items():
            if len(temps) >= 20:  # 至少20小时有效数据
                tmax = max(temps)
                tmin = min(temps)
                daily_dtr.append(tmax - tmin)

        if daily_dtr:
            dtr_dict[(lat, lon)] = np.mean(daily_dtr)

    print(f"有效 DTR 格点: {len(dtr_dict)}")

    # 构建规则网格
    ny = len(LATS)
    nx = len(LONS)
    dtr_grid = np.full((ny, nx), np.nan, dtype=float)
    mask_valid = np.zeros((ny, nx), dtype=bool)

    lat_idx = {lat: i for i, lat in enumerate(LATS)}
    lon_idx = {lon: i for i, lon in enumerate(LONS)}

    for (lat, lon), dtr in dtr_dict.items():
        iy = lat_idx.get(lat)
        ix = lon_idx.get(lon)
        if iy is not None and ix is not None:
            dtr_grid[iy, ix] = dtr
            mask_valid[iy, ix] = True

    missing_count = np.sum(~mask_valid)
    print(f"网格缺失格点: {missing_count}")

    # IDW 插值补全
    if missing_count > 0:
        print("进行 IDW 空间插值...")
        dtr_grid = idw_interpolate_grid(dtr_grid, mask_valid, LATS, LONS)
        print("插值完成")

    # 保存为 numpy npz 和 CSV
    npz_path = os.path.join(OUT_DIR, f'dtr_grid_{month_name}.npz')
    np.savez(npz_path, dtr=dtr_grid, lats=LATS, lons=LONS)
    print(f"保存: {npz_path}")

    csv_path = os.path.join(OUT_DIR, f'dtr_grid_{month_name}.csv')
    with open(csv_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['lat', 'lon', 'dtr_c'])
        for iy in range(ny):
            for ix in range(nx):
                writer.writerow([LATS[iy], LONS[ix], f"{dtr_grid[iy, ix]:.2f}"])
    print(f"保存: {csv_path}")

    # 统计
    print(f"{month_name} DTR 统计:")
    print(f"  平均: {np.nanmean(dtr_grid):.2f} °C")
    print(f"  最大: {np.nanmax(dtr_grid):.2f} °C")
    print(f"  最小: {np.nanmin(dtr_grid):.2f} °C")
    print(f"  标准差: {np.nanstd(dtr_grid):.2f} °C")

    return dtr_grid


if __name__ == '__main__':
    for m in ['2024-01', '2024-07']:
        process_month(m)
    print("\n全部处理完成!")
