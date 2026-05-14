# -*- coding: utf-8 -*-
"""
MeteoInfoLab Script: Regional Forecast - Scatter Plot Version
Uses scatter plot to avoid grid data type issues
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

# Read all data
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

# Get value ranges for color scaling
temp_min = min(temps_data)
temp_max = max(temps_data)
rh_min = min(rh_data)
rh_max = max(rh_data)
wind_min = min(wind_data)
wind_max = max(wind_data)
press_min = min(pressure_data)
press_max = max(pressure_data)

print("Temp: %.1f - %.1f C" % (temp_min, temp_max))
print("RH: %.0f - %.0f %%" % (rh_min, rh_max))
print("Wind: %.1f - %.1f m/s" % (wind_min, wind_max))

# ==================== Figure 1: Temperature ====================
print("Plotting temperature...")

figure(figsize=(12, 10))
axesm(bgcolor=(240, 255, 255))

geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.5)
geoshow('cn_border', edgecolor='black', linewidth=1.5)

# Scatter plot with color
cs = scatter(lons_data, lats_data, temps_data, cmap='BlueRed', s=80, marker='s', edgecolors='none')
colorbar(cs, label='Temperature (C)')

# Mark USTC
scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=500, zorder=10)
annotate('USTC', xy=(USTC_LON, USTC_LAT), 
         xytext=(USTC_LON+0.3, USTC_LAT+0.3),
         fontsize=12, fontweight='bold', color='red',
         arrowprops=dict(arrowstyle='->', color='red', lw=2))

xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
grid(True, alpha=0.3)
title('Regional Temperature Forecast (Grid Points)\n%s' % time0, fontsize=14)

savefig('%s/regional_temperature.png' % OUTPUT_DIR, 1200, 1000, 150)
print("Saved: regional_temperature.png")

# ==================== Figure 2: Humidity ====================
print("Plotting humidity...")

figure(figsize=(12, 10))
axesm(bgcolor=(240, 255, 255))

geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.5)
geoshow('cn_border', edgecolor='black', linewidth=1.5)

cs = scatter(lons_data, lats_data, rh_data, cmap='BlueYellowRed', s=80, marker='s', edgecolors='none')
colorbar(cs, label='Relative Humidity (%)')

scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=500, zorder=10)
annotate('USTC', xy=(USTC_LON, USTC_LAT), 
         xytext=(USTC_LON+0.3, USTC_LAT+0.3),
         fontsize=12, fontweight='bold', color='red',
         arrowprops=dict(arrowstyle='->', color='red', lw=2))

xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
grid(True, alpha=0.3)
title('Regional Humidity Forecast (Grid Points)\n%s' % time0, fontsize=14)

savefig('%s/regional_humidity.png' % OUTPUT_DIR, 1200, 1000, 150)
print("Saved: regional_humidity.png")

# ==================== Figure 3: Wind Speed ====================
print("Plotting wind speed...")

figure(figsize=(12, 10))
axesm(bgcolor=(240, 255, 255))

geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.5)
geoshow('cn_border', edgecolor='black', linewidth=1.5)

cs = scatter(lons_data, lats_data, wind_data, cmap='BlAqGrYeOrRe', s=80, marker='s', edgecolors='none')
colorbar(cs, label='Wind Speed (m/s)')

scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=500, zorder=10)
annotate('USTC', xy=(USTC_LON, USTC_LAT), 
         xytext=(USTC_LON+0.3, USTC_LAT+0.3),
         fontsize=12, fontweight='bold', color='red',
         arrowprops=dict(arrowstyle='->', color='red', lw=2))

xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
grid(True, alpha=0.3)
title('Regional Wind Speed Forecast (Grid Points)\n%s' % time0, fontsize=14)

savefig('%s/regional_wind.png' % OUTPUT_DIR, 1200, 1000, 150)
print("Saved: regional_wind.png")

# ==================== Figure 4: Wind Field with Barbs ====================
print("Plotting wind field...")

# Calculate U and V components
u_data = []
v_data = []
for d in data_t0:
    rad = radians(d['wind_dir'])
    u = -d['wind'] * sin(rad)
    v = -d['wind'] * cos(rad)
    u_data.append(u)
    v_data.append(v)

figure(figsize=(12, 10))
axesm(bgcolor=(240, 255, 255))

geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.3)
geoshow('cn_border', edgecolor='black', linewidth=1)

# Wind speed background
speed_data = [d['wind'] for d in data_t0]
cs = scatter(lons_data, lats_data, speed_data, cmap='BlAqGrYeOrRe', s=100, marker='o', alpha=0.5)
colorbar(cs, label='Wind Speed (m/s)')

# Wind arrows using quiver
step = 3
lons_sub = lons_data[::step]
lats_sub = lats_data[::step]
u_sub = u_data[::step]
v_sub = v_data[::step]
speed_sub = speed_data[::step]

# Simple arrows using annotate
for i in range(len(lons_sub)):
    dx = u_sub[i] * 0.05  # Scale for visibility
    dy = v_sub[i] * 0.05
    color = 'blue' if speed_sub[i] < 5 else 'orange' if speed_sub[i] < 10 else 'red'
    arrow(lons_sub[i], lats_sub[i], dx, dy, color=color, width=1.5, headwidth=8)

scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=500, zorder=10)
annotate('USTC', xy=(USTC_LON, USTC_LAT), 
         xytext=(USTC_LON+0.3, USTC_LAT+0.3),
         fontsize=12, fontweight='bold', color='red',
         arrowprops=dict(arrowstyle='->', color='red', lw=2))

xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
grid(True, alpha=0.3)
title('Regional Wind Field\n%s' % time0, fontsize=14)

savefig('%s/regional_windfield.png' % OUTPUT_DIR, 1200, 1000, 150)
print("Saved: regional_windfield.png")

# ==================== Figure 5: Summary Panel ====================
print("Plotting summary...")
figure(figsize=(16, 12))

# Temperature
subplot(2, 2, 1)
axesm()
geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.5)
cs = scatter(lons_data, lats_data, temps_data, cmap='BlueRed', s=50, marker='s', edgecolors='none')
colorbar(cs, label='C')
scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=300)
xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
title('Temperature')

# Humidity
subplot(2, 2, 2)
axesm()
geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.5)
cs = scatter(lons_data, lats_data, rh_data, cmap='BlueYellowRed', s=50, marker='s', edgecolors='none')
colorbar(cs, label='%')
scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=300)
xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
title('Humidity')

# Wind
subplot(2, 2, 3)
axesm()
geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.5)
cs = scatter(lons_data, lats_data, wind_data, cmap='BlAqGrYeOrRe', s=50, marker='s', edgecolors='none')
colorbar(cs, label='m/s')
scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=300)
xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
title('Wind Speed')

# Pressure
subplot(2, 2, 4)
axesm()
geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.5)
cs = scatter(lons_data, lats_data, pressure_data, cmap='BlueRed', s=50, marker='s', edgecolors='none')
colorbar(cs, label='hPa')
scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=300)
xlim(MIN_LON, MAX_LON)
ylim(MIN_LAT, MAX_LAT)
title('Pressure')

savefig('%s/regional_summary.png' % OUTPUT_DIR, 1600, 1200, 150)
print("Saved: regional_summary.png")

print("\nAll plots completed!")
