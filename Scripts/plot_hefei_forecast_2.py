# -*- coding: utf-8 -*-
"""
MeteoInfoLab Script: Hefei City Temperature Forecast Animation Frames
Generate a frame for each forecast time step (every 2 hours).
"""

import csv
import os
import gc
from mipylib.numeric import array

# ========== User Settings ==========
DATA_FILE = 'F:/Meteoinfo/Output/regional_forecast.csv'
OUTPUT_DIR = 'F:/Meteoinfo/Output'

# Hefei city area
MIN_LON = 116.8
MAX_LON = 117.8
MIN_LAT = 31.5
MAX_LAT = 32.2

# USTC location
USTC_EAST = (117.2814, 31.8226)

# Animation settings
FRAME_STEP = 1         # Save every 1 time steps (1 hours)
# ====================================

# Save built-in min/max
builtin_max = __builtins__.max
builtin_min = __builtins__.min

# ==================== Read Data ====================
print("Reading data...")
if not os.path.exists(DATA_FILE):
    print("Error: Data file not found!")
    print("Please run download_regional_forecast.py first.")
    exit()

with open(DATA_FILE, 'r') as f:
    reader = csv.reader(f)
    header = next(reader)
    col_lat = 0
    col_lon = 1
    col_time = 2
    col_temp = 3
    col_rh = 4
    col_wind = 5
    col_wind_dir = 6
    col_pressure = 7

    all_data = []
    for row in reader:
        lat = float(row[col_lat])
        lon = float(row[col_lon])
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

print("Loaded %d records for Hefei area." % len(all_data))
if not all_data:
    print("No data in selected area. Check bounds.")
    exit()

# Get unique times and grid coordinates
times = sorted(set(d['time'] for d in all_data))
lats = sorted(set(d['lat'] for d in all_data))
lons = sorted(set(d['lon'] for d in all_data))
print("Times: %d, Grid: %d x %d" % (len(times), len(lons), len(lats)))

# Convert coordinates to arrays
lons_arr = array(lons)
lats_arr = array(lats)

# ==================== Helper: Create 2D Grid ====================
def create_grid(data_list, value_key):
    grid = []
    for lat in lats:
        row = []
        for lon in lons:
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

# ==================== Generate Frames ====================
print("\nGenerating temperature animation frames...")

# Filter times according to step
frame_times = times[::FRAME_STEP]
print("Will generate %d frames (step=%d)" % (len(frame_times), FRAME_STEP))

for idx, t in enumerate(frame_times):
    print("Processing time %s (%d/%d)..." % (t, idx+1, len(frame_times)))

    # Data for current time
    data_t = [d for d in all_data if d['time'] == t]

    # Create grid for temperature
    temp_grid = create_grid(data_t, 'temp')
    temp_arr = array(temp_grid)

    # ========== Plot temperature map ==========
    figure(figsize=(10, 8))

    axesm(bgcolor=(240, 255, 255))

    # Map layers
    geoshow('cn_province', edgecolor='gray', facecolor=(255, 250, 220), alpha=0.5)
    geoshow('cn_border', edgecolor='black', linewidth=1)

    # Temperature contour
    t_min = builtin_min(d['temp'] for d in data_t)
    t_max = builtin_max(d['temp'] for d in data_t)
    levs = arange(int(t_min)-1, int(t_max)+2, 1)
    try:
        layer = contourf(lons_arr, lats_arr, temp_arr, levs, zorder=2,
                         vmin=t_min, vmax=t_max)
    except:
        layer = imshowm(lons_arr, lats_arr, temp_arr, zorder=2)
    clabel(layer, inline=True, fontsize=8, fmt='%d')
    colorbar(layer, label='Temperature (°C)')

    # Mark USTC location
    scatter([USTC_EAST[0]], [USTC_EAST[1]], color='red', marker='*', s=200, zorder=5)
    annotate('USTC', xy=(USTC_EAST[0], USTC_EAST[1]),
             xytext=(USTC_EAST[0]+0.03, USTC_EAST[1]+0.02),
             fontsize=9, color='darkred',
             arrowprops=dict(arrowstyle='->', color='red', lw=1.5))

    xlim(MIN_LON, MAX_LON)
    ylim(MIN_LAT, MAX_LAT)
    grid(True, alpha=0.3)
    title('Hefei Temperature Forecast\n%s' % t, fontsize=14)

    # Save frame
    safe_time = t.replace('-','').replace(':','').replace(' ','_')
    outfile = os.path.join(OUTPUT_DIR, 'hefei_temperature_%s.png' % safe_time)
    savefig(outfile, 1000, 800, 150)
    print("  Saved: %s" % outfile)

    clf()
    gc.collect()

print("\nAll temperature frames generated successfully!")
print("Combine into animation with:")
print("  magick convert -delay 20 -loop 0 %s/hefei_temperature_*.png hefei_temperature_animation.gif" % OUTPUT_DIR)
print("  ffmpeg -framerate 5 -i %s/hefei_temperature_%%*.png hefei_temperature_animation.mp4" % OUTPUT_DIR)