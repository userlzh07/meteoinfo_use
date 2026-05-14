#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
提取中国典型区域月平均昼夜温差统计值
"""
import numpy as np
import os

OUTPUT_DIR = 'F:/Meteoinfo/hw1/output'

# 定义典型区域 (lat_min, lat_max, lon_min, lon_max)
REGIONS = {
    'Northwest (Tarim)': (38, 42, 75, 90),
    'Tibetan Plateau': (30, 35, 80, 95),
    'North China Plain': (36, 40, 114, 120),
    'Sichuan Basin': (28, 32, 103, 108),
    'Southeast Coast': (22, 28, 110, 120),
    'Northeast': (44, 50, 120, 130),
}


def region_stats(dtr, lats, lons, lat1, lat2, lon1, lon2):
    """计算指定矩形区域的统计值"""
    mask = ((lats >= lat1) & (lats <= lat2))[:, None] & ((lons >= lon1) & (lons <= lon2))[None, :]
    vals = dtr[mask]
    if len(vals) == 0:
        return None
    return {
        'mean': float(np.mean(vals)),
        'max': float(np.max(vals)),
        'min': float(np.min(vals)),
        'std': float(np.std(vals)),
        'count': int(len(vals)),
    }


print(f"{'Region':<22} {'Month':<10} {'Mean':>8} {'Max':>8} {'Min':>8} {'Std':>8} {'N':>4}")
print("-" * 70)

for month in ['2024-01', '2024-07']:
    npz = np.load(os.path.join(OUTPUT_DIR, f'dtr_grid_{month}.npz'))
    dtr = npz['dtr']
    lats = npz['lats']
    lons = npz['lons']

    for name, (lat1, lat2, lon1, lon2) in REGIONS.items():
        stats = region_stats(dtr, lats, lons, lat1, lat2, lon1, lon2)
        if stats:
            print(f"{name:<22} {month:<10} {stats['mean']:>8.2f} {stats['max']:>8.2f} "
                  f"{stats['min']:>8.2f} {stats['std']:>8.2f} {stats['count']:>4d}")
