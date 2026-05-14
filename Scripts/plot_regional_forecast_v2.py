# -*- coding: utf-8 -*-
"""
MeteoInfoLab Script: Regional Forecast Visualization (v2)
Uses griddata for proper interpolation
"""

import csv
import os

# ==================== Configuration ====================
DATA_FILE = 'F:/Meteoinfo/Output/regional_forecast.csv'
OUTPUT_DIR = 'F:/Meteoinfo/Output'

# Region bounds (Anhui + Jiangsu)
MIN_LON = 115.0
MAX_LON = 120.5
MIN_LAT = 29.0
MAX_LAT = 35.0

# USTC location
USTC_LAT = 31.8226
USTC_LON = 117.2814

# ==================== Read Data ====================
print("Reading regional data...")

if not os.path.exists(DATA_FILE):
    print("Error: Data file not found!")
    exit()

# Read CSV
f = open(DATA_FILE, 'r')
reader = csv.reader(f)
header = reader.next()

# Column indices
col_lat = 0
col_lon = 1
col_time = 2
col_temp = 3
col_rh = 4
col_wind = 5
col_wind_dir = 6
col_pressure = 7

# Read all data
all_data = []
for row in reader:
    all_data.append({
        'lat': float(row[col_lat]),
        'lon': float(row[col_lon]),
        'time': row[col_time],
        'temp': float(row[col_temp]),
        'rh': float(row[col_rh]),
        'wind': float(row[col_wind]),
        'wind_dir': float(row[col_wind_dir]),
        'pressure': float(row[col_pressure])
    })

f.close()

print("Loaded %d records" % len(all_data))

# Get unique times
times = sorted(set([d['time'] for d in all_data]))
time0 = times[0]
data_t0 = [d for d in all_data if d['time'] == time0]

print("First time step: %s, %d points" % (time0, len(data_t0)))

# Extract coordinates and values
lons_scatter = [d['lon'] for d in data_t0]
lats_scatter = [d['lat'] for d in data_t0]
temps_scatter = [d['temp'] for d in data_t0]
rh_scatter = [d['rh'] for d in data_t0]
wind_scatter = [d['wind'] for d in data_t0]
pressure_scatter = [d['pressure'] for d in data_t0]

# Create regular grid
grid_lons = arange(MIN_LON, MAX_LON + 0.1, 0.25)
grid_lats = arange(MIN_LAT, MAX_LAT + 0.1, 0.25)

print("Grid: %d x %d" % (len(grid_lons), len(grid_lats)))

# ==================== Figure 1: Temperature ====================
print("Plotting temperature...")

# Use griddata to interpolate
temp_grid = griddata((lons_scatter, lats_scatter), temps_scatter, 
                     xi=(grid_lons, grid_lats), method='linear')[0]

figure(figsize=(12, 10))
axesm(bgcolor=(240, 255, 255))

geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.7)
geoshow('cn_border', edgecolor='black', linewidth=1.5)
geoshow('cn_cities', point=True, color='darkblue', size=4)

# Contourf with griddata result
levs = arange(-5, 36, 5)
layer = contourf(grid_lons, grid_lats, temp_grid, levs, cmap='jet')
clabel(layer, fontsize=8)
colorbar(layer, label='Temperature (C)')

# Mark USTC
scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=300)
annotate('USTC', xy=(USTC_LON, USTC_LAT), 
         xytext=(USTC_LON+0.3, USTC_LAT+0.3),
         fontsize=10, color='red')

xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
grid(True, alpha=0.3)
title('Regional Temperature Forecast\n%s' % time0, fontsize=14)

savefig('%s/regional_temperature.png' % OUTPUT_DIR, 1200, 1000, 150)
print("Saved: regional_temperature.png")

# ==================== Figure 2: Humidity ====================
print("Plotting humidity...")

rh_grid = griddata((lons_scatter, lats_scatter), rh_scatter,
                   xi=(grid_lons, grid_lats), method='linear')[0]

figure(figsize=(12, 10))
axesm(bgcolor=(240, 255, 255))

geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.7)
geoshow('cn_border', edgecolor='black', linewidth=1.5)
geoshow('cn_cities', point=True, color='darkblue', size=4)

levs = arange(0, 101, 20)
layer = contourf(grid_lons, grid_lats, rh_grid, levs, cmap='Blues')
colorbar(layer, label='Relative Humidity (%)')

scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=300)
annotate('USTC', xy=(USTC_LON, USTC_LAT), 
         xytext=(USTC_LON+0.3, USTC_LAT+0.3),
         fontsize=10, color='red')

xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
grid(True, alpha=0.3)
title('Regional Humidity Forecast\n%s' % time0, fontsize=14)

savefig('%s/regional_humidity.png' % OUTPUT_DIR, 1200, 1000, 150)
print("Saved: regional_humidity.png")

# ==================== Figure 3: Wind Speed ====================
print("Plotting wind speed...")

wind_grid = griddata((lons_scatter, lats_scatter), wind_scatter,
                     xi=(grid_lons, grid_lats), method='linear')[0]

figure(figsize=(12, 10))
axesm(bgcolor=(240, 255, 255))

geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.7)
geoshow('cn_border', edgecolor='black', linewidth=1.5)
geoshow('cn_cities', point=True, color='darkblue', size=4)

wind_max = max(wind_scatter)
levs = arange(0, wind_max+2, 2)
layer = contourf(grid_lons, grid_lats, wind_grid, levs, cmap='YlOrRd')
colorbar(layer, label='Wind Speed (m/s)')

scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=300)
annotate('USTC', xy=(USTC_LON, USTC_LAT), 
         xytext=(USTC_LON+0.3, USTC_LAT+0.3),
         fontsize=10, color='red')

xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
grid(True, alpha=0.3)
title('Regional Wind Speed Forecast\n%s' % time0, fontsize=14)

savefig('%s/regional_wind.png' % OUTPUT_DIR, 1200, 1000, 150)
print("Saved: regional_wind.png")

# ==================== Figure 4: Summary ====================
print("Plotting summary...")
figure(figsize=(16, 12))

# Temperature
subplot(2, 2, 1)
axesm()
geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.7)
levs = arange(-5, 36, 5)
layer = contourf(grid_lons, grid_lats, temp_grid, levs, cmap='jet')
colorbar(layer, label='C')
scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=200)
xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
title('Temperature')

# Humidity
subplot(2, 2, 2)
axesm()
geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.7)
levs = arange(0, 101, 20)
layer = contourf(grid_lons, grid_lats, rh_grid, levs, cmap='Blues')
colorbar(layer, label='%')
scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=200)
xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
title('Humidity')

# Wind
subplot(2, 2, 3)
axesm()
geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.7)
levs = arange(0, wind_max+2, 2)
layer = contourf(grid_lons, grid_lats, wind_grid, levs, cmap='YlOrRd')
colorbar(layer, label='m/s')
scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=200)
xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
title('Wind Speed')

# Pressure
subplot(2, 2, 4)
pressure_grid = griddata((lons_scatter, lats_scatter), pressure_scatter,
                         xi=(grid_lons, grid_lats), method='linear')[0]
axesm()
geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.7)
p_min = min(pressure_scatter)
p_max = max(pressure_scatter)
levs = arange(int(p_min), int(p_max)+1, 2)
layer = contourf(grid_lons, grid_lats, pressure_grid, levs, cmap='RdYlBu_r')
colorbar(layer, label='hPa')
scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=200)
xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
title('Pressure')

savefig('%s/regional_summary.png' % OUTPUT_DIR, 1600, 1200, 150)
print("Saved: regional_summary.png")

print("\nAll regional plots completed!")
