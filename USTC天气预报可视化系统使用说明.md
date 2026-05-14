# 中国科学技术大学（USTC）天气预报可视化系统

## 📋 项目概述

本项目使用 **MeteoInfo** 软件为**中国科学技术大学（USTC）**提供降尺度天气预报可视化服务。

### USTC位置信息
- **坐标**: 31.8226°N, 117.2814°E
- **所在地**: 安徽省合肥市
- **海拔**: 约50米

## 📁 项目结构

```
Meteoinfo/
├── Scripts/                          # 脚本文件夹
│   ├── download_ustc_weather.py      # 下载USTC天气预报数据
│   ├── plot_ustc_timeseries.py       # 时间序列图（MeteoInfoLab脚本）
│   ├── plot_ustc_map.py              # 地图位置图（MeteoInfoLab脚本）
│   ├── run_ustc_forecast.bat         # 一键运行批处理
│   └── run_all_meteoinfo.bat         # 自动化批处理
├── Software/                         # MeteoInfo软件
│   ├── MeteoInfoLab.exe              # MeteoInfoLab主程序
│   ├── MeteoInfoMap.exe              # MeteoInfoMap主程序
│   └── map/                          # 地图数据（中国省界等）
├── Output/                           # 输出文件夹
│   ├── ustc_forecast_raw.csv         # 原始预报数据
│   ├── ustc_forecast_downscaled.csv  # 降尺度后数据
│   ├── ustc_forecast_micaps.txt      # MICAPS格式数据
│   ├── ustc_temperature.png          # 温度预报图
│   ├── ustc_weather_multi.png        # 多要素综合图
│   ├── ustc_diurnal_cycle.png        # 日变化统计图
│   ├── ustc_wind_rose.png            # 风玫瑰图
│   ├── ustc_location_china.png       # 中国地图位置
│   ├── ustc_location_anhui.png       # 安徽区域位置
│   ├── ustc_location_campus.png      # 校园详细位置
│   └── ustc_weather_map.png          # 天气预报地图
└── Logs/                             # 日志文件夹
```

## 🚀 快速开始

### 方法一：一键运行（推荐）

双击运行 `Scripts\run_ustc_forecast.bat`，自动完成：
1. 下载USTC天气预报数据
2. 启动MeteoInfoLab
3. 打开输出文件夹

### 方法二：分步运行

#### 步骤1：下载数据
```bash
cd Scripts
python download_ustc_weather.py
```

#### 步骤2：启动MeteoInfoLab绘图
1. 双击 `Software\MeteoInfoLab.exe`
2. 在MeteoInfoLab中，点击 **File → Open Script**
3. 选择 `Scripts\plot_ustc_timeseries.py`，点击运行
4. 选择 `Scripts\plot_ustc_map.py`，点击运行

## 📊 输出图表说明

### 1. 时间序列图 (`ustc_temperature.png`)
- **内容**: 未来7天温度变化曲线
- **特色**: 标注最高/最低温度，零度线区分

### 2. 多要素综合图 (`ustc_weather_multi.png`)
- **内容**: 温度、湿度、云量、风速、降水
- **布局**: 三子图垂直排列

### 3. 日变化统计图 (`ustc_diurnal_cycle.png`)
- **内容**: 平均日变化规律
- **左图**: 温度日变化（最高/最低/平均）
- **右图**: 风速和湿度日变化

### 4. 风玫瑰图 (`ustc_wind_rose.png`)
- **内容**: 风向频率分布
- **用途**: 了解主导风向

### 5. 位置地图系列
| 文件名 | 描述 |
|--------|------|
| `ustc_location_china.png` | 中国地图，标注USTC全国位置 |
| `ustc_location_anhui.png` | 安徽区域放大图，含周边城市 |
| `ustc_location_campus.png` | USTC东/西校区详细位置 |
| `ustc_weather_map.png` | 天气预报地图，含当前天气 |

## 🔧 技术说明

### 降尺度方法
本项目采用以下降尺度技术：

1. **海拔修正**
   - 公式: `T_corrected = T_original - (elevation × 0.006)`
   - USTC海拔约50米，降温约0.3℃

2. **城市热岛效应**
   - 夜间（20:00-06:00）温度修正 +0.5℃

3. **风速修正**
   - 城市建筑阻挡效应，风速减少15%
   - `wind_corrected = wind_original × 0.85`

### 数据源
- **预报数据**: [Open-Meteo API](https://open-meteo.com/)
- **更新频率**: 每小时
- **预报时效**: 7天（168小时）

### 数据格式

#### CSV格式 (`ustc_forecast_downscaled.csv`)
```
time,temp_farm,wind_farm,rh,precip,pressure,cloud
2026-03-20T00:00,4.8,5.8,35,0.0,1024,20
```

#### MICAPS格式 (`ustc_forecast_micaps.txt`)
```
diamond 1 USTC_Forecast
2026 03 20 00 168 1 0 0 0
20260320 00 4.8 5.8 35
```

## 🛠️ 自定义配置

### 修改坐标
如需修改到其他校区或位置，编辑 `download_ustc_weather.py`：

```python
# USTC坐标配置
USTC_LAT = 31.8226   # 修改纬度
USTC_LON = 117.2814  # 修改经度
USTC_ELEV = 50       # 修改海拔(米)
```

### 添加要素
在 `download_ustc_weather.py` 中的 `params["hourly"]` 列表中添加需要的要素：

```python
"hourly": [
    "temperature_2m",
    "relative_humidity_2m",
    "wind_speed_10m",
    "your_new_variable"  # 添加新变量
]
```

可用要素列表参考: https://open-meteo.com/en/docs

## 📝 注意事项

1. **网络连接**: 运行前确保能访问 `api.open-meteo.com`
2. **Java环境**: MeteoInfo需要Java 17，已配置在 `Scripts\MeteoInfo.bat`
3. **编码问题**: 如遇中文乱码，确保使用UTF-8编码
4. **地图数据**: 中国地图shapefile位于 `Software\map\` 目录

## 🔗 相关链接

- **MeteoInfo官网**: http://www.meteothink.org/
- **Open-Meteo API**: https://open-meteo.com/
- **USTC官网**: https://www.ustc.edu.cn/

## 📧 技术支持

如有问题，请检查：
1. `Logs/` 目录下的日志文件
2. `Output/` 目录是否正确生成文件
3. MeteoInfoLab控制台错误信息

---

*最后更新: 2026年3月20日*
