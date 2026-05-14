# -*- coding: utf-8 -*-
"""
MeteoInfoLab Script: Plot USTC Weather Time Series
Run this script inside MeteoInfoLab
"""

import csv
from datetime import datetime

# ==================== Configuration ====================
DATA_FILE = 'F:/Meteoinfo/Output/ustc_forecast_downscaled.csv'
OUTPUT_DIR = 'F:/Meteoinfo/Output'
STATION_NAME = 'USTC'
STATION_LAT = 31.8226
STATION_LON = 117.2814

# ==================== Read CSV Data ====================
print("Reading data...")

# Read CSV file manually
times = []
temp = []
wind = []
rh = []
cloud = []
precip = []

f = open(DATA_FILE, 'r')
reader = csv.reader(f)
header = reader.next()  # Skip header

# Clean header (remove BOM and whitespace)
header = [h.strip().replace('\ufeff', '') for h in header]
print("Columns found: %s" % header)

# Use fixed column indices (avoid BOM issues)
# Column order: time, temp_farm, wind_farm, rh, precip, pressure, cloud
time_idx = 0
temp_idx = 1
wind_idx = 2
rh_idx = 3

# Optional columns
num_cols = len(header)
has_precip = num_cols > 4
has_pressure = num_cols > 5
has_cloud = num_cols > 6
has_wind_dir = num_cols > 7

precip_idx = 4 if has_precip else -1
cloud_idx = 6 if has_cloud else -1
wind_dir = []

for row in reader:
    times.append(row[time_idx])
    temp.append(float(row[temp_idx]))
    wind.append(float(row[wind_idx]))
    rh.append(float(row[rh_idx]))
    if has_cloud:
        cloud.append(float(row[cloud_idx]))
    if has_precip:
        precip.append(float(row[precip_idx]))
    if has_wind_dir:
        wind_dir.append(float(row[wind_dir_idx]))

f.close()

print("Loaded %d records" % len(times))

# Convert times to datetime objects (for x-axis)
# Keep as strings for simplicity in MeteoInfoLab
time_labels = times

# ==================== Figure 1: Temperature ====================
print("Plotting temperature...")
figure(figsize=(12, 6))

# Temperature curve
plot(range(len(temp)), temp, 'r-', linewidth=2, label='Temperature (C)')

# Find and annotate max/min
max_val = max(temp)
min_val = min(temp)
max_idx = temp.index(max_val)
min_idx = temp.index(min_val)

max_label = 'Max: %.1f C' % max_val
min_label = 'Min: %.1f C' % min_val

annotate(max_label, 
         xy=(max_idx, max_val), 
         xytext=(10, 10), textcoords='offset points',
         fontsize=10, color='red',
         arrowprops=dict(arrowstyle='->', color='red'))
         
annotate(min_label, 
         xy=(min_idx, min_val), 
         xytext=(10, -15), textcoords='offset points',
         fontsize=10, color='blue',
         arrowprops=dict(arrowstyle='->', color='blue'))

# Set x-axis labels (every 24 hours)
step = 24
xticks(range(0, len(times), step), [times[i][5:10] for i in range(0, len(times), step)], rotation=45)

xlabel('Time')
ylabel('Temperature (C)')
title('%s 7-Day Temperature Forecast\n(%.4f N, %.4f E)' % (STATION_NAME, STATION_LAT, STATION_LON), fontsize=14)
grid(True, alpha=0.3)

# Save
savefig('%s/ustc_temperature.png' % OUTPUT_DIR, 1200, 600, 150)
print("Saved: %s/ustc_temperature.png" % OUTPUT_DIR)

# ==================== Figure 2: Multi-element ====================
print("Plotting multi-element chart...")
figure(figsize=(14, 10))

# Subplot 1: Temperature
subplot(3, 1, 1)
plot(range(len(temp)), temp, 'r-', linewidth=2, label='Temperature')
scatter(range(0, len(temp), 6), [temp[i] for i in range(0, len(temp), 6)], color='red', s=30)
ylabel('Temperature (C)', color='red')
ylim(min(temp)-2, max(temp)+2)
grid(True, alpha=0.3)
title('%s Weather Forecast' % STATION_NAME, fontsize=14)

# Subplot 2: Relative Humidity
subplot(3, 1, 2)
plot(range(len(rh)), rh, 'b-', linewidth=1.5, label='Relative Humidity')
if has_cloud:
    plot(range(len(cloud)), cloud, 'g--', linewidth=1.5, label='Cloud Cover')
    legend()
ylabel('Percent (%)')
ylim(0, 100)
grid(True, alpha=0.3)

# Subplot 3: Wind Speed (bar chart)
subplot(3, 1, 3)
# Sample every 3 hours for bar chart
wind_sample = wind[::3]
bar_colors = []
for w in wind_sample:
    if w < 5:
        bar_colors.append('lightblue')
    elif w < 10:
        bar_colors.append('orange')
    else:
        bar_colors.append('red')

bar(range(len(wind_sample)), wind_sample, color=bar_colors, alpha=0.7, width=0.8)
xticks(range(0, len(wind_sample), 8), [times[i*3][5:10] for i in range(0, len(wind_sample), 8)], rotation=45)
ylabel('Wind Speed (m/s)')
xlabel('Time')
grid(True, alpha=0.3, axis='y')

savefig('%s/ustc_weather_multi.png' % OUTPUT_DIR, 1400, 1000, 150)
print("Saved: %s/ustc_weather_multi.png" % OUTPUT_DIR)

# ==================== Figure 3: Diurnal Cycle ====================
print("Plotting diurnal cycle...")

# Calculate hourly statistics
hourly_temp = [[] for _ in range(24)]
hourly_wind = [[] for _ in range(24)]
hourly_rh = [[] for _ in range(24)]

for i in range(len(times)):
    # Parse hour from time string (format: 2026-03-20T00:00)
    hour = int(times[i][11:13])
    hourly_temp[hour].append(temp[i])
    hourly_wind[hour].append(wind[i])
    hourly_rh[hour].append(rh[i])

# Calculate means
hours = range(24)
temp_mean = [sum(hourly_temp[h])/len(hourly_temp[h]) if hourly_temp[h] else 0 for h in hours]
temp_min = [min(hourly_temp[h]) if hourly_temp[h] else 0 for h in hours]
temp_max = [max(hourly_temp[h]) if hourly_temp[h] else 0 for h in hours]
wind_mean = [sum(hourly_wind[h])/len(hourly_wind[h]) if hourly_wind[h] else 0 for h in hours]
rh_mean = [sum(hourly_rh[h])/len(hourly_rh[h]) if hourly_rh[h] else 0 for h in hours]

figure(figsize=(12, 5))

# Left plot: Temperature
subplot(1, 2, 1)
plot(hours, temp_mean, 'r-', linewidth=2, label='Mean')
plot(hours, temp_min, 'b--', linewidth=1, alpha=0.7, label='Min')
plot(hours, temp_max, 'r--', linewidth=1, alpha=0.7, label='Max')
xlabel('Hour (Local Time)')
ylabel('Temperature (C)')
title('Diurnal Temperature Cycle')
legend()
grid(True, alpha=0.3)
xticks(range(0, 24, 3))

# Right plot: Wind and Humidity
subplot(1, 2, 2)
plot(hours, wind_mean, 'g-', linewidth=2, label='Wind Speed')
plot(hours, rh_mean, 'b-', linewidth=2, label='Humidity')
xlabel('Hour (Local Time)')
ylabel('Wind Speed(m/s) / Humidity(%)')
title('Diurnal Wind & Humidity Cycle')
legend()
grid(True, alpha=0.3)
xticks(range(0, 24, 3))

savefig('%s/ustc_diurnal_cycle.png' % OUTPUT_DIR, 1200, 500, 150)
print("Saved: %s/ustc_diurnal_cycle.png" % OUTPUT_DIR)

# ==================== Figure 4: Wind Rose ====================
if has_wind_dir:
    print("Plotting wind rose...")
    figure(figsize=(8, 8))
    
    # 16 wind directions
    dir_bins = [0, 22.5, 45, 67.5, 90, 112.5, 135, 157.5, 180, 202.5, 225, 247.5, 270, 292.5, 315, 337.5, 360]
    dir_counts = [0] * 16
    
    for wd in wind_dir:
        for i in range(16):
            if dir_bins[i] <= wd < dir_bins[i+1]:
                dir_counts[i] += 1
                break
    
    # Polar bar chart
    theta = [radians(i * 22.5) for i in range(16)]
    bar(theta, dir_counts, width=radians(20), bottom=0.0, alpha=0.7)
    
    title('%s Wind Direction Distribution' % STATION_NAME)
    savefig('%s/ustc_wind_rose.png' % OUTPUT_DIR, 800, 800, 150)
    print("Saved: %s/ustc_wind_rose.png" % OUTPUT_DIR)

print("\nAll plots completed!")
