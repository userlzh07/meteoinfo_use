# -*- coding: utf-8 -*-
"""
MeteoInfoLab Script: Hefei City Detailed Forecast
High-resolution forecast for USTC surrounding area
"""

import csv
import os
from mipylib.numeric import array

# 保存内置 min 和 max，避免被覆盖
builtin_max = __builtins__.max
builtin_min = __builtins__.min

# ==================== Configuration ====================
DATA_FILE = 'F:/Meteoinfo/Output/regional_forecast.csv'
OUTPUT_DIR = 'F:/Meteoinfo/Output'

# Hefei city area (smaller region for detail)
MIN_LON = 116.8
MAX_LON = 117.8
MIN_LAT = 31.5
MAX_LAT = 32.2

# USTC locations
USTC_EAST = (117.2814, 31.8226)   # East campus (main)
USTC_WEST = (117.2550, 31.8350)   # West campus

# Landmarks in Hefei
LANDMARKS = {
    'USTC East': USTC_EAST,
    'USTC West': USTC_WEST,
    'Hefei South Station': (117.315, 31.797),
    'Hefei Station': (117.315, 31.875),
    'Swan Lake': (117.225, 31.815),
    'Dashu Mountain': (117.195, 31.855),
    'Baohe Park': (117.305, 31.865),
    'Xiaoyaojin': (117.295, 31.865),
    'Innovation Zone': (117.150, 31.730)
}

# ==================== Read and Filter Data ====================
print("Reading data for Hefei area...")

if not os.path.exists(DATA_FILE):
    print("Error: Regional data not found!")
    print("Please run download_regional_forecast.py first")
    exit()

# Read CSV and filter for Hefei area
f = open(DATA_FILE, 'r')
reader = csv.reader(f)
header = next(reader)  # 改用 next 函数，兼容性更好

# Column indices
col_lat = 0
col_lon = 1
col_time = 2
col_temp = 3
col_rh = 4
col_wind = 5
col_wind_dir = 6
col_pressure = 7

# Filter data for Hefei region
all_data = []
for row in reader:
    lat = float(row[col_lat])
    lon = float(row[col_lon])
    
    # Only keep points within Hefei area
    if MIN_LON <= lon <= MAX_LON and MIN_LAT <= lat <= MAX_LAT:
        all_data.append({
            'lat': lat,
            'lon': lon,
            'time': row[col_time],
            'temp': float(row[col_temp]),
            'rh': float(row[col_rh]),
            'wind': float(row[col_wind]),
            'wind_dir': float(row[col_wind_dir]),
            'pressure': float(row[col_pressure])
        })

f.close()

print("Loaded %d records for Hefei area" % len(all_data))

if len(all_data) == 0:
    print("No data found in Hefei area!")
    print("Check if regional data covers the area: %.1f-%.1fE, %.1f-%.1fN" % 
          (MIN_LON, MAX_LON, MIN_LAT, MAX_LAT))
    exit()

# Get unique times and coordinates
times = sorted(set([d['time'] for d in all_data]))
lats = sorted(set([d['lat'] for d in all_data]))
lons = sorted(set([d['lon'] for d in all_data]))

print("Times: %d, Grid: %d x %d" % (len(times), len(lons), len(lats)))

# Get first time step
time0 = times[0]
data_t0 = [d for d in all_data if d['time'] == time0]

# Create 2D grid function (no min(key) dependency)
def create_grid(data_list, value_key):
    """Create 2D grid from scattered data"""
    grid = []
    for lat in lats:
        row = []
        for lon in lons:
            # Find nearest point (Jython compatible)
            min_dist = float('inf')
            nearest_val = None
            for d in data_list:
                dist = abs(d['lat'] - lat) + abs(d['lon'] - lon)
                if dist < min_dist:
                    min_dist = dist
                    nearest_val = d[value_key]
            row.append(nearest_val)
        grid.append(row)
    return grid

print("Creating grids...")
temp_grid = create_grid(data_t0, 'temp')
rh_grid = create_grid(data_t0, 'rh')
wind_grid = create_grid(data_t0, 'wind')
pressure_grid = create_grid(data_t0, 'pressure')

# 转换为 MeteoInfoLab 数组，避免 .min() 错误
temp_grid = array(temp_grid)
rh_grid = array(rh_grid)
wind_grid = array(wind_grid)
pressure_grid = array(pressure_grid)

# 坐标也转换为数组
lons = array(lons)
lats = array(lats)

# Get USTC current weather (手动循环替代 min(key))
min_dist = float('inf')
ustc_data = None
for d in data_t0:
    dist = abs(d['lat'] - USTC_EAST[1]) + abs(d['lon'] - USTC_EAST[0])
    if dist < min_dist:
        min_dist = dist
        ustc_data = d

if ustc_data is None:
    print("Warning: Could not find data near USTC")
    ustc_temp = ustc_rh = ustc_wind = 0
else:
    ustc_temp = ustc_data['temp']
    ustc_rh = ustc_data['rh']
    ustc_wind = ustc_data['wind']

# ==================== Figure 1: Temperature Detail ====================
print("Plotting temperature detail...")
figure(figsize=(14, 11))

axesm(bgcolor=(240, 255, 255))

# Map layers
geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.5)
geoshow('cn_border', edgecolor='black', linewidth=1)

# Temperature contour with fine levels
temp_min = builtin_min([d['temp'] for d in data_t0])
temp_max = builtin_max([d['temp'] for d in data_t0])
levs = arange(int(temp_min)-1, int(temp_max)+2, 1)
layer = contourf(lons, lats, temp_grid, levs, zorder=2,
                 vmin=temp_min, vmax=temp_max)   # 不指定 cmap，使用默认
clabel(layer, inline=True, fontsize=8, fmt='%d')
cb = colorbar(layer, label='Temperature (C)')

# Mark all landmarks
for name, (lon, lat) in LANDMARKS.items():
    if 'USTC' in name:
        # USTC markers - red stars
        scatter([lon], [lat], color='red', marker='*', s=400, zorder=5)
        annotate(name, xy=(lon, lat), 
                xytext=(lon+0.03, lat+0.02),
                fontsize=9, fontweight='bold', color='darkred',
                arrowprops=dict(arrowstyle='->', color='red', lw=1.5))
    else:
        # Other landmarks - blue triangles
        scatter([lon], [lat], color='blue', marker='^', s=80, zorder=4)
        annotate(name, xy=(lon, lat), 
                xytext=(lon+0.02, lat+0.02),
                fontsize=8, color='darkblue')

# USTC info box
info_text = 'USTC Current:\n%.1f C, %.0f%%, %.1fm/s' % (ustc_temp, ustc_rh, ustc_wind)
text(116.85, 31.55, info_text, fontsize=11, 
     bbox=dict(boxstyle='round', facecolor='yellow', 
               edgecolor='red', linewidth=2, alpha=0.9))

xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
grid(True, alpha=0.3)
title('Hefei City Temperature Forecast (Detail)\n%s' % time0, fontsize=14)

savefig('%s/hefei_temperature.png' % OUTPUT_DIR, 1400, 1100, 150)
print("Saved: hefei_temperature.png")

# ==================== Figure 2: Wind Field Detail ====================
print("Plotting wind field detail...")

# Create U/V components
data_t0_uv = []
for d in data_t0:
    rad = radians(d['wind_dir'])
    u = -d['wind'] * sin(rad)
    v = -d['wind'] * cos(rad)
    data_t0_uv.append({'lat': d['lat'], 'lon': d['lon'], 'u': u, 'v': v, 'speed': d['wind']})

u_grid = create_grid(data_t0_uv, 'u')
v_grid = create_grid(data_t0_uv, 'v')
speed_grid = create_grid(data_t0_uv, 'speed')

# 转换为数组
u_grid = array(u_grid)
v_grid = array(v_grid)
speed_grid = array(speed_grid)

figure(figsize=(14, 11))

axesm(bgcolor=(240, 255, 255))

geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.3)
geoshow('cn_border', edgecolor='black', linewidth=1)

# Wind speed background
wind_min = 0
wind_max = builtin_max([d['wind'] for d in data_t0]) + 1
wind_levs = arange(0, int(wind_max)+1, 2)
layer_bg = contourf(lons, lats, speed_grid, wind_levs, alpha=0.6, zorder=1,
                    vmin=wind_min, vmax=wind_max)   # 不指定 cmap
colorbar(layer_bg, label='Wind Speed (m/s)', location='bottom')

# Wind barbs - show more detail for smaller area
skip = builtin_max(1, len(lons) // 12)
lons_sub = array(lons[::skip])        # 转为数组
lats_sub = array(lats[::skip])
u_sub = array([row[::skip] for row in u_grid[::skip]])
v_sub = array([row[::skip] for row in v_grid[::skip]])
speed_sub = array([row[::skip] for row in speed_grid[::skip]])

layer = barbs(lons_sub, lats_sub, u_sub, v_sub, speed_sub, 5, size=10, edgesize=1.5, zorder=3)

# Mark landmarks
for name, (lon, lat) in LANDMARKS.items():
    if 'USTC' in name:
        scatter([lon], [lat], color='red', marker='*', s=400, zorder=5)
        annotate(name, xy=(lon, lat), 
                xytext=(lon+0.03, lat+0.02),
                fontsize=9, fontweight='bold', color='darkred',
                arrowprops=dict(arrowstyle='->', color='red', lw=1.5))
    else:
        scatter([lon], [lat], color='green', marker='o', s=60, zorder=4)

xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
grid(True, alpha=0.3)
title('Hefei City Wind Field (Detail)\n%s' % time0, fontsize=14)

savefig('%s/hefei_windfield.png' % OUTPUT_DIR, 1400, 1100, 150)
print("Saved: hefei_windfield.png")

# ==================== Figure 3: Humidity Detail ====================
print("Plotting humidity detail...")
figure(figsize=(14, 11))

axesm(bgcolor=(240, 255, 255))

geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.5)
geoshow('cn_border', edgecolor='black', linewidth=1)

# Humidity contour
rh_levs = arange(0, 101, 10)
layer = contourf(lons, lats, rh_grid, rh_levs, zorder=2,
                 vmin=0, vmax=100)   # 不指定 cmap
colorbar(layer, label='Relative Humidity (%)')

# Contour lines
clabel(layer, inline=True, fontsize=8, fmt='%d')

# Mark landmarks
for name, (lon, lat) in LANDMARKS.items():
    if 'USTC' in name:
        scatter([lon], [lat], color='red', marker='*', s=400, zorder=5)
        annotate(name, xy=(lon, lat), 
                xytext=(lon+0.03, lat+0.02),
                fontsize=9, fontweight='bold', color='darkred',
                arrowprops=dict(arrowstyle='->', color='red', lw=1.5))

xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
grid(True, alpha=0.3)
title('Hefei City Humidity Forecast (Detail)\n%s' % time0, fontsize=14)

savefig('%s/hefei_humidity.png' % OUTPUT_DIR, 1400, 1100, 150)
print("Saved: hefei_humidity.png")

# ==================== Figure 4: Comprehensive Campus View ====================
print("Plotting campus comprehensive view...")
figure(figsize=(16, 12))

# Temperature + landmarks
subplot(2, 2, 1)
axesm()
geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.3)
temp_levs = arange(int(temp_min)-1, int(temp_max)+2, 1)
layer = contourf(lons, lats, temp_grid, temp_levs, zorder=2)   # 不指定 cmap
colorbar(layer, label='C')
for name, (lon, lat) in LANDMARKS.items():
    if 'USTC' in name:
        scatter([lon], [lat], color='red', marker='*', s=300, zorder=5)
        annotate(name[:8], xy=(lon, lat), xytext=(lon+0.02, lat+0.02), fontsize=8, color='red')
xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
title('Temperature')

# Wind
subplot(2, 2, 2)
axesm()
geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.3)
skip = builtin_max(1, len(lons) // 10)
lons_sub = array(lons[::skip])
lats_sub = array(lats[::skip])
u_sub = array([row[::skip] for row in u_grid[::skip]])
v_sub = array([row[::skip] for row in v_grid[::skip]])
speed_sub = array([row[::skip] for row in speed_grid[::skip]])
layer = barbs(lons_sub, lats_sub, u_sub, v_sub, speed_sub, 5, size=8, zorder=3)
colorbar(layer, label='m/s')
scatter([USTC_EAST[0]], [USTC_EAST[1]], color='red', marker='*', s=200, zorder=5)
xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
title('Wind Field')

# Humidity
subplot(2, 2, 3)
axesm()
geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.3)
layer = contourf(lons, lats, rh_grid, arange(0, 101, 10), zorder=2)   # 不指定 cmap
colorbar(layer, label='%')
scatter([USTC_EAST[0]], [USTC_EAST[1]], color='red', marker='*', s=200, zorder=5)
xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
title('Humidity')

# Pressure (with fallback to imshowm if contourf fails)
subplot(2, 2, 4)
axesm()
geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.3)
p_min = builtin_min([d['pressure'] for d in data_t0])
p_max = builtin_max([d['pressure'] for d in data_t0])
try:
    levs = arange(int(p_min)-1, int(p_max)+2, 1)
    if len(levs) < 2:
        levs = [p_min, p_max]
    layer = contourf(lons, lats, pressure_grid, levs, zorder=2)
except:
    # If contourf fails (e.g., all data constant or invalid), use imshowm
    layer = imshowm(lons, lats, pressure_grid, zorder=2)
colorbar(layer, label='hPa')
scatter([USTC_EAST[0]], [USTC_EAST[1]], color='red', marker='*', s=200, zorder=5)
xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
title('Pressure')

savefig('%s/hefei_comprehensive.png' % OUTPUT_DIR, 1600, 1200, 150)
print("Saved: hefei_comprehensive.png")

print("\nAll Hefei detailed plots completed!")
print("USTC location: East Campus (%.4f, %.4f)" % USTC_EAST)