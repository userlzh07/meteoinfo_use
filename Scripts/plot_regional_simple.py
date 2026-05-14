# -*- coding: utf-8 -*-
"""
MeteoInfoLab Script: Regional Forecast - Simple Version
Uses imshow for grid display
"""

import csv
import os

# ==================== Configuration ====================
DATA_FILE = 'F:/Meteoinfo/Output/regional_forecast.csv'
OUTPUT_DIR = 'F:/Meteoinfo/Output'

# Region bounds
MIN_LON = 115.0
MAX_LON = 120.5
MIN_LAT = 29.0
MAX_LAT = 35.0

USTC_LAT = 31.8226
USTC_LON = 117.2814

# ==================== Read Data ====================
print("Reading data...")

f = open(DATA_FILE, 'r')
reader = csv.reader(f)
header = reader.next()

# Read data
all_data = []
for row in reader:
    all_data.append({
        'lat': float(row[0]),
        'lon': float(row[1]),
        'time': row[2],
        'temp': float(row[3]),
        'rh': float(row[4]),
        'wind': float(row[5]),
        'wind_dir': float(row[6]),
        'pressure': float(row[7])
    })

f.close()

# Get first time step
times = sorted(set([d['time'] for d in all_data]))
time0 = times[0]
data_t0 = [d for d in all_data if d['time'] == time0]

print("Time: %s, Points: %d" % (time0, len(data_t0)))

# Extract data
lons_data = [d['lon'] for d in data_t0]
lats_data = [d['lat'] for d in data_t0]
temps_data = [d['temp'] for d in data_t0]
rh_data = [d['rh'] for d in data_t0]
wind_data = [d['wind'] for d in data_t0]
pressure_data = [d['pressure'] for d in data_t0]

# Create grid coordinates
grid_res = 0.25
grid_lons = arange(MIN_LON, MAX_LON + grid_res/2, grid_res)
grid_lats = arange(MIN_LAT, MAX_LAT + grid_res/2, grid_res)

print("Grid: %d x %d" % (len(grid_lons), len(grid_lats)))

# ==================== Simple Interpolation Function ====================
def simple_grid(lons_in, lats_in, values_in, grid_x, grid_y):
    """Simple nearest neighbor interpolation"""
    result = []
    for y in grid_y:
        row = []
        for x in grid_x:
            # Find nearest point
            min_dist = 999999
            nearest_val = 0
            for i in range(len(lons_in)):
                dist = abs(lons_in[i] - x) + abs(lats_in[i] - y)
                if dist < min_dist:
                    min_dist = dist
                    nearest_val = values_in[i]
            row.append(nearest_val)
        result.append(row)
    return result

# ==================== Figure 1: Temperature ====================
print("Plotting temperature...")

temp_grid = simple_grid(lons_data, lats_data, temps_data, grid_lons, grid_lats)

figure(figsize=(12, 10))
axesm(bgcolor=(240, 255, 255))

geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.7)
geoshow('cn_border', edgecolor='black', linewidth=1.5)

# Use imshow for grid display
layer = imshow(grid_lons, grid_lats, temp_grid, cmap='jet')
colorbar(layer, label='Temperature (C)')

# Scatter original data points
scatter(lons_data, lats_data, c=temps_data, cmap='jet', s=20, edgecolors='none')

# Mark USTC
scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=400, zorder=5)
annotate('USTC', xy=(USTC_LON, USTC_LAT), 
         xytext=(USTC_LON+0.3, USTC_LAT+0.3),
         fontsize=12, fontweight='bold', color='red',
         arrowprops=dict(arrowstyle='->', color='red', lw=2))

xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
grid(True, alpha=0.3)
title('Regional Temperature Forecast\n%s' % time0, fontsize=14)

savefig('%s/regional_temperature.png' % OUTPUT_DIR, 1200, 1000, 150)
print("Saved: regional_temperature.png")

# ==================== Figure 2: Humidity ====================
print("Plotting humidity...")

rh_grid = simple_grid(lons_data, lats_data, rh_data, grid_lons, grid_lats)

figure(figsize=(12, 10))
axesm(bgcolor=(240, 255, 255))

geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.7)
geoshow('cn_border', edgecolor='black', linewidth=1.5)

layer = imshow(grid_lons, grid_lats, rh_grid, cmap='Blues')
colorbar(layer, label='Relative Humidity (%)')
scatter(lons_data, lats_data, c=rh_data, cmap='Blues', s=20, edgecolors='none')

scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=400, zorder=5)
annotate('USTC', xy=(USTC_LON, USTC_LAT), 
         xytext=(USTC_LON+0.3, USTC_LAT+0.3),
         fontsize=12, fontweight='bold', color='red',
         arrowprops=dict(arrowstyle='->', color='red', lw=2))

xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
grid(True, alpha=0.3)
title('Regional Humidity Forecast\n%s' % time0, fontsize=14)

savefig('%s/regional_humidity.png' % OUTPUT_DIR, 1200, 1000, 150)
print("Saved: regional_humidity.png")

# ==================== Figure 3: Wind Speed ====================
print("Plotting wind speed...")

wind_grid = simple_grid(lons_data, lats_data, wind_data, grid_lons, grid_lats)

figure(figsize=(12, 10))
axesm(bgcolor=(240, 255, 255))

geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.7)
geoshow('cn_border', edgecolor='black', linewidth=1.5)

layer = imshow(grid_lons, grid_lats, wind_grid, cmap='YlOrRd')
colorbar(layer, label='Wind Speed (m/s)')
scatter(lons_data, lats_data, c=wind_data, cmap='YlOrRd', s=20, edgecolors='none')

scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=400, zorder=5)
annotate('USTC', xy=(USTC_LON, USTC_LAT), 
         xytext=(USTC_LON+0.3, USTC_LAT+0.3),
         fontsize=12, fontweight='bold', color='red',
         arrowprops=dict(arrowstyle='->', color='red', lw=2))

xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
grid(True, alpha=0.3)
title('Regional Wind Speed Forecast\n%s' % time0, fontsize=14)

savefig('%s/regional_wind.png' % OUTPUT_DIR, 1200, 1000, 150)
print("Saved: regional_wind.png")

# ==================== Figure 4: Summary Panel ====================
print("Plotting summary...")
figure(figsize=(16, 12))

# Temperature
subplot(2, 2, 1)
axesm()
geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.7)
layer = imshow(grid_lons, grid_lats, temp_grid, cmap='jet')
colorbar(layer, label='C')
scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=200)
xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
title('Temperature')

# Humidity
subplot(2, 2, 2)
axesm()
geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.7)
layer = imshow(grid_lons, grid_lats, rh_grid, cmap='Blues')
colorbar(layer, label='%')
scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=200)
xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
title('Humidity')

# Wind
subplot(2, 2, 3)
axesm()
geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.7)
layer = imshow(grid_lons, grid_lats, wind_grid, cmap='YlOrRd')
colorbar(layer, label='m/s')
scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=200)
xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
title('Wind Speed')

# Pressure
subplot(2, 2, 4)
pressure_grid = simple_grid(lons_data, lats_data, pressure_data, grid_lons, grid_lats)
axesm()
geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.7)
layer = imshow(grid_lons, grid_lats, pressure_grid, cmap='RdYlBu_r')
colorbar(layer, label='hPa')
scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=200)
xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
title('Pressure')

savefig('%s/regional_summary.png' % OUTPUT_DIR, 1600, 1200, 150)
print("Saved: regional_summary.png")

print("\nAll plots completed!")
