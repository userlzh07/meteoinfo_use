#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
绘制中国地区月平均昼夜温差 (DTR) 空间分布图
冬季(2024-01) vs 夏季(2024-07) 对比
使用 pcolormesh 避免 contourf 在低分辨率网格产生空洞
"""
import numpy as np
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
from cartopy.io.shapereader import Reader
import os

OUTPUT_DIR = 'F:/Meteoinfo/hw1/output'
MAP_DIR = 'F:/Meteoinfo/Software/map'


def load_grid(month):
    npz = np.load(os.path.join(OUTPUT_DIR, f'dtr_grid_{month}.npz'))
    return npz['dtr'], npz['lats'], npz['lons']


# ========== 主图：冬夏对比 ==========
fig = plt.figure(figsize=(16, 7))

months = [
    ('2024-01', 'a) January 2024 (Winter)'),
    ('2024-07', 'b) July 2024 (Summer)'),
]

for idx, (month, title) in enumerate(months, 1):
    ax = fig.add_subplot(1, 2, idx, projection=ccrs.LambertConformal(
        central_latitude=35, central_longitude=105,
        standard_parallels=(30, 60)))

    dtr, lats, lons = load_grid(month)
    ny, nx = dtr.shape

    # pcolormesh 需要边缘坐标
    lon_edges = np.zeros(nx + 1)
    lat_edges = np.zeros(ny + 1)
    dlon = lons[1] - lons[0] if nx > 1 else 1.0
    dlat = lats[1] - lats[0] if ny > 1 else 1.0
    lon_edges[:-1] = lons - dlon / 2
    lon_edges[-1] = lons[-1] + dlon / 2
    lat_edges[:-1] = lats - dlat / 2
    lat_edges[-1] = lats[-1] + dlat / 2

    lon2d, lat2d = np.meshgrid(lon_edges, lat_edges)

    im = ax.pcolormesh(lon2d, lat2d, dtr, transform=ccrs.PlateCarree(),
                       cmap='YlOrRd', vmin=0, vmax=24, shading='flat')

    # 中国边界
    china_border = os.path.join(MAP_DIR, 'cn_border.shp')
    if os.path.exists(china_border):
        ax.add_geometries(Reader(china_border).geometries(),
                          ccrs.PlateCarree(), facecolor='none',
                          edgecolor='black', linewidth=0.8, zorder=5)

    china_prov = os.path.join(MAP_DIR, 'cn_province.shp')
    if os.path.exists(china_prov):
        ax.add_geometries(Reader(china_prov).geometries(),
                          ccrs.PlateCarree(), facecolor='none',
                          edgecolor='gray', linewidth=0.3, alpha=0.6, zorder=4)

    ax.set_extent([73, 135, 18, 54], crs=ccrs.PlateCarree())
    ax.set_title(title, fontsize=14, fontweight='bold', pad=10)

    gl = ax.gridlines(draw_labels=True, linewidth=0.3, color='gray', alpha=0.5, linestyle='--')
    gl.top_labels = False
    gl.right_labels = False
    if idx == 1:
        gl.left_labels = True
        gl.bottom_labels = True
    else:
        gl.left_labels = False
        gl.bottom_labels = True

    cbar = plt.colorbar(im, ax=ax, orientation='horizontal', pad=0.05, shrink=0.8,
                        label='Diurnal Temperature Range (degC)')
    cbar.set_ticks(np.arange(0, 25, 2))

plt.tight_layout()
outfile = os.path.join(OUTPUT_DIR, 'china_dtr_distribution.png')
plt.savefig(outfile, dpi=200, bbox_inches='tight')
print(f"Saved: {outfile}")

# ========== 差值图 ==========
fig2 = plt.figure(figsize=(10, 8))
ax2 = fig2.add_subplot(1, 1, 1, projection=ccrs.LambertConformal(
    central_latitude=35, central_longitude=105,
    standard_parallels=(30, 60)))

dtr_winter, lats, lons = load_grid('2024-01')
dtr_summer, _, _ = load_grid('2024-07')
dtr_diff = dtr_winter - dtr_summer

ny, nx = dtr_diff.shape
lon_edges = np.zeros(nx + 1)
lat_edges = np.zeros(ny + 1)
dlon = lons[1] - lons[0] if nx > 1 else 1.0
dlat = lats[1] - lats[0] if ny > 1 else 1.0
lon_edges[:-1] = lons - dlon / 2
lon_edges[-1] = lons[-1] + dlon / 2
lat_edges[:-1] = lats - dlat / 2
lat_edges[-1] = lats[-1] + dlat / 2

lon2d, lat2d = np.meshgrid(lon_edges, lat_edges)

im2 = ax2.pcolormesh(lon2d, lat2d, dtr_diff, transform=ccrs.PlateCarree(),
                     cmap='RdBu_r', vmin=-4, vmax=12, shading='flat')

if os.path.exists(china_border):
    ax2.add_geometries(Reader(china_border).geometries(),
                       ccrs.PlateCarree(), facecolor='none',
                       edgecolor='black', linewidth=0.8, zorder=5)
if os.path.exists(china_prov):
    ax2.add_geometries(Reader(china_prov).geometries(),
                       ccrs.PlateCarree(), facecolor='none',
                       edgecolor='gray', linewidth=0.3, alpha=0.6, zorder=4)

ax2.set_extent([73, 135, 18, 54], crs=ccrs.PlateCarree())
ax2.set_title('c) Winter - Summer DTR Difference (Jan - Jul)', fontsize=14, fontweight='bold', pad=10)

gl2 = ax2.gridlines(draw_labels=True, linewidth=0.3, color='gray', alpha=0.5, linestyle='--')
gl2.top_labels = False
gl2.right_labels = False

cbar2 = plt.colorbar(im2, ax=ax2, orientation='horizontal', pad=0.05, shrink=0.7,
                     label='DTR Difference (degC)')
cbar2.set_ticks(np.arange(-4, 13, 1))

outfile2 = os.path.join(OUTPUT_DIR, 'china_dtr_seasonal_diff.png')
plt.savefig(outfile2, dpi=200, bbox_inches='tight')
print(f"Saved: {outfile2}")

plt.close('all')
print("\nPlotting done!")
