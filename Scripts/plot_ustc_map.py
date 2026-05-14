# -*- coding: utf-8 -*-
"""
MeteoInfoLab Script: Plot USTC Location Map
Run this script inside MeteoInfoLab
"""

import csv

# ==================== Configuration ====================
DATA_FILE = 'F:/Meteoinfo/Output/ustc_forecast_downscaled.csv'
OUTPUT_DIR = 'F:/Meteoinfo/Output'

# USTC Coordinates
USTC_LAT = 31.8226
USTC_LON = 117.2814
USTC_NAME = 'USTC'

# ==================== Read CSV Data ====================
print("Reading weather data...")

f = open(DATA_FILE, 'r')
reader = csv.reader(f)
header = reader.next()

# Clean header (remove BOM and whitespace)
header = [h.strip().replace('\ufeff', '') for h in header]
print("Columns found: %s" % header)

# Use fixed column indices (avoid BOM issues)
# Column order: time, temp_farm, wind_farm, rh, precip, pressure, cloud
temp_idx = 1
wind_idx = 2
rh_idx = 3

# Read first row for current weather
first_row = reader.next()
current_temp = float(first_row[temp_idx])
current_wind = float(first_row[wind_idx])
current_rh = float(first_row[rh_idx])

# Read all data for 24h stats
temp_all = [float(first_row[temp_idx])]
for row in reader:
    temp_all.append(float(row[temp_idx]))

f.close()

print("Current: Temp=%.1f C, Wind=%.1f m/s, RH=%.0f %%" % (current_temp, current_wind, current_rh))

# Calculate 24h stats
temp_24h = temp_all[:24]
max_24h = max(temp_24h)
min_24h = min(temp_24h)

# ==================== Figure 1: China Map ====================
print("Plotting China map...")
figure(figsize=(12, 9))

axesm(bgcolor=(240, 255, 255))

# Show China provinces
geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220))
geoshow('cn_border', edgecolor='black', linewidth=1.5)
geoshow('cn_cities', point=True, color='darkblue', size=4)

# Mark USTC location
scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=300, zorder=5)

# Annotation
annotate(USTC_NAME, xy=(USTC_LON, USTC_LAT), 
         xytext=(USTC_LON+3, USTC_LAT+2),
         fontsize=12, fontweight='bold', color='darkred',
         arrowprops=dict(arrowstyle='->', color='red'))

# Info box with current weather
info_text = 'Current Weather:\nTemp: %.1f C\nWind: %.1f m/s\nRH: %.0f %%' % (current_temp, current_wind, current_rh)
text(80, 18, info_text, fontsize=11, bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))

xlim(75, 135)
ylim(18, 54)
grid(True, alpha=0.3)
title('%s Location\n(%.4f N, %.4f E)' % (USTC_NAME, USTC_LAT, USTC_LON), fontsize=14)

savefig('%s/ustc_location_china.png' % OUTPUT_DIR, 1200, 900, 150)
print("Saved: %s/ustc_location_china.png" % OUTPUT_DIR)

# ==================== Figure 2: Anhui Regional Map ====================
print("Plotting Anhui regional map...")
figure(figsize=(10, 8))

axesm(bgcolor=(240, 255, 255))

geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220))
geoshow('cn_border', edgecolor='black', linewidth=1)

# Mark USTC
scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=400, zorder=5, label='USTC')

# Nearby cities
cities = {
    'Hefei': (117.27, 31.87),
    'Nanjing': (118.78, 32.07),
    'Wuhu': (118.37, 31.33),
    'Bengbu': (117.38, 32.92),
    'Anqing': (117.05, 30.53)
}

for name, (lon, lat) in cities.items():
    if name == 'Hefei':
        scatter([lon], [lat], color='red', marker='o', s=100, zorder=4)
        annotate(name, xy=(lon, lat), xytext=(lon-0.8, lat+0.3),
                fontsize=11, fontweight='bold', color='red')
    else:
        scatter([lon], [lat], color='blue', marker='o', s=50, zorder=3)
        annotate(name, xy=(lon, lat), xytext=(lon+0.3, lat+0.2),
                fontsize=9, color='darkblue')

# Info box
info_text = '%s\n----------------\nLat: %.4f N\nLon: %.4f E\n\nCurrent:\nTemp: %.1f C\nWind: %.1f m/s\nRH: %.0f %%' % (
    USTC_NAME, USTC_LAT, USTC_LON, current_temp, current_wind, current_rh)
text(115.5, 30.0, info_text, fontsize=10, 
     bbox=dict(boxstyle='round', facecolor='lightyellow', 
               edgecolor='red', linewidth=2, alpha=0.9))

xlim(115, 120.5)
ylim(29.5, 33.5)
grid(True, alpha=0.3)
title('%s Regional Map' % USTC_NAME, fontsize=14)

savefig('%s/ustc_location_anhui.png' % OUTPUT_DIR, 1000, 800, 150)
print("Saved: %s/ustc_location_anhui.png" % OUTPUT_DIR)

# ==================== Figure 3: Campus Detail ====================
print("Plotting campus detail...")
figure(figsize=(10, 10))

axesm(bgcolor=(240, 255, 255))

geoshow('cn_province', edgecolor='lightgray', facecolor=(255, 250, 220), alpha=0.5)

# USTC East and West Campus
ustc_east = (117.2814, 31.8226)
ustc_west = (117.2550, 31.8350)

scatter([ustc_east[0]], [ustc_east[1]], color='red', marker='*', s=500, zorder=5)
annotate('USTC East Campus\n(Main)', xy=ustc_east, xytext=(ustc_east[0]+0.02, ustc_east[1]+0.015),
         fontsize=11, fontweight='bold', color='darkred',
         arrowprops=dict(arrowstyle='->', color='red'))

scatter([ustc_west[0]], [ustc_west[1]], color='orange', marker='*', s=400, zorder=5)
annotate('USTC West Campus', xy=ustc_west, xytext=(ustc_west[0]-0.05, ustc_west[1]+0.01),
         fontsize=10, color='darkorange',
         arrowprops=dict(arrowstyle='->', color='orange'))

# Landmarks
landmarks = {
    'Hefei South Station': (117.315, 31.797),
    'Swan Lake': (117.225, 31.815),
    'Dashu Mountain': (117.195, 31.855),
    'Bao Park': (117.305, 31.865)
}

for name, (lon, lat) in landmarks.items():
    scatter([lon], [lat], color='green', marker='^', s=80, zorder=3)
    annotate(name, xy=(lon, lat), xytext=(lon+0.008, lat+0.008),
            fontsize=9, color='darkgreen')

xlim(117.1, 117.45)
ylim(31.7, 31.95)
grid(True, alpha=0.3)
title('USTC Campus Location', fontsize=14)

savefig('%s/ustc_location_campus.png' % OUTPUT_DIR, 1000, 1000, 150)
print("Saved: %s/ustc_location_campus.png" % OUTPUT_DIR)

# ==================== Figure 4: Weather Map ====================
print("Plotting weather map...")
figure(figsize=(12, 8))

axesm(bgcolor=(240, 255, 255))

geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220))
geoshow('cn_border', edgecolor='black', linewidth=1.5)

scatter([USTC_LON], [USTC_LAT], color='red', marker='*', s=500, zorder=5)

# Temperature color
temp_color = 'red' if current_temp > 20 else 'orange' if current_temp > 10 else 'blue'

# Info box
info = '%s\n----------------\nCurrent: %.1f C\n24h Max: %.1f C\n24h Min: %.1f C' % (
    USTC_NAME, current_temp, max_24h, min_24h)
text(105, 22, info, fontsize=11, 
     bbox=dict(boxstyle='round', facecolor='white', 
               edgecolor=temp_color, linewidth=2, alpha=0.9))

xlim(98, 125)
ylim(20, 40)
grid(True, alpha=0.3)
title('%s Weather Map' % USTC_NAME, fontsize=14)

savefig('%s/ustc_weather_map.png' % OUTPUT_DIR, 1200, 800, 150)
print("Saved: %s/ustc_weather_map.png" % OUTPUT_DIR)

print("\nAll maps completed!")
