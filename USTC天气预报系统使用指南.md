# 中国科学技术大学（USTC）天气预报可视化系统

## 📖 系统概述

本系统为**中国科学技术大学**提供多尺度天气预报可视化服务：
- **单点预报**：USTC 校园（31.8226°N, 117.2814°E）7天逐小时预报
- **合肥市区**：高分辨率显示 USTC 东/西校区及周边地标
- **区域预报**：安徽+江苏两省范围气象场分析

---

## 🗂️ 项目结构

```
F:\Meteoinfo\
├── Scripts\                      # Python 脚本
│   ├── download_ustc_weather.py      # 下载 USTC 单点数据
│   ├── download_regional_forecast.py # 下载区域网格数据
│   ├── plot_ustc_timeseries.py       # USTC 时间序列图
│   ├── plot_ustc_map.py              # USTC 位置地图
│   ├── plot_regional_forecast.py     # 安徽+江苏区域图
│   ├── plot_hefei_forecast.py        # 合肥市区放大图
│   ├── run_ustc_forecast.bat         # 一键运行 USTC 版
│   ├── run_regional_forecast.bat     # 一键运行区域版
│   ├── run_hefei_forecast.bat        # 一键运行合肥版
│   └── run_all_forecast.bat          # 一键运行完整系统
│
├── Output\                       # 输出文件夹
│   ├── ustc_*.png                    # USTC 相关图片
│   ├── regional_*.png                # 区域预报图片
│   ├── hefei_*.png                   # 合肥市区图片
│   └── *.csv / *.txt                 # 数据文件
│
├── Software\                     # MeteoInfo 软件
│   ├── MeteoInfoLab.exe              # 主程序
│   └── map\                          # 中国地图数据
│
└── Logs\                         # 运行日志
```

---

## 🚀 快速开始

### 方法一：完整系统（推荐）

双击运行：
```
F:\Meteoinfo\Scripts\run_all_forecast.bat
```

自动完成：
1. 下载 USTC 单点预报数据
2. 下载区域网格预报数据
3. 启动 MeteoInfoLab
4. 打开输出文件夹

然后在 MeteoInfoLab 中依次运行脚本（见下方详细步骤）。

---

## 📊 详细使用步骤

### Step 1: 准备数据

**方式 A - 一键下载（推荐）**：
```bash
# 完整系统
cd F:\Meteoinfo\Scripts
run_all_forecast.bat

# 或仅下载 USTC
cd F:\Meteoinfo\Scripts
run_ustc_forecast.bat

# 或仅下载区域数据
cd F:\Meteoinfo\Scripts
run_regional_forecast.bat
```

**方式 B - 手动下载**：
```bash
cd F:\Meteoinfo\Scripts
python download_ustc_weather.py
python download_regional_forecast.py
```

数据将保存在 `F:\Meteoinfo\Output\`。

---

### Step 2: 启动 MeteoInfoLab

双击：
```
F:\Meteoinfo\Software\MeteoInfoLab.exe
```

---

### Step 3: 运行绘图脚本

在 MeteoInfoLab 界面中：

1. 点击菜单栏 `File` → `Open Script`
2. 选择脚本文件（`.py`）
3. 按 `F5` 或点击绿色运行按钮（▶）

#### 脚本运行顺序建议

| 顺序 | 脚本 | 说明 | 输出文件 |
|:----:|------|------|---------|
| 1 | `plot_hefei_forecast.py` | **合肥市区详细图**（USTC 周边） | `hefei_*.png` |
| 2 | `plot_regional_forecast.py` | **安徽+江苏区域图** | `regional_*.png` |
| 3 | `plot_ustc_timeseries.py` | **USTC 7天时间序列** | `ustc_*.png` |
| 4 | `plot_ustc_map.py` | **USTC 位置地图** | `ustc_location_*.png` |

---

## 📈 输出图表说明

### 1. 合肥市区详细图（`hefei_*.png`）

| 文件名 | 内容描述 |
|--------|----------|
| `hefei_temperature.png` | 温度等值线 + USTC 东西校区标注 + 地标 |
| `hefei_windfield.png` | 风场风向标 + 风速背景 |
| `hefei_humidity.png` | 湿度等值线 |
| `hefei_comprehensive.png` | 四要素综合面板 |

**显示地标**：
- 🔴 **USTC 东校区**（主校区，31.8226°N, 117.2814°E）
- 🔴 **USTC 西校区**
- 🔵 合肥南站、合肥站
- 🔵 天鹅湖、大蜀山、包公园

---

### 2. 区域预报图（`regional_*.png`）

安徽 + 江苏两省范围（115-120°E, 29-35°N）

| 文件名 | 内容描述 |
|--------|----------|
| `regional_temperature.png` | 温度场（彩色等值线） |
| `regional_humidity.png` | 相对湿度场 |
| `regional_wind.png` | 风速分布 |
| `regional_windfield.png` | 风场（风向标） |
| `regional_pressure.png` | 海平面气压 |
| `regional_summary.png` | 四要素综合面板 |

---

### 3. USTC 单点预报图（`ustc_*.png`）

| 文件名 | 内容描述 |
|--------|----------|
| `ustc_temperature.png` | 7天温度曲线（标注最高/最低） |
| `ustc_weather_multi.png` | 多要素综合（温度/湿度/风速/降水） |
| `ustc_diurnal_cycle.png` | 日变化统计（温度/风速/湿度） |
| `ustc_wind_rose.png` | 风向频率玫瑰图 |

---

### 4. USTC 位置地图（`ustc_location_*.png`）

| 文件名 | 内容描述 |
|--------|----------|
| `ustc_location_china.png` | 全国地图标注 USTC 位置 |
| `ustc_location_anhui.png` | 安徽区域放大（含周边城市） |
| `ustc_location_campus.png` | 校园详细位置图 |
| `ustc_weather_map.png` | 天气预报地图 |

---

## ⚙️ 常见问题

### Q1: 提示 "No module named pandas"
**原因**：MeteoInfoLab 使用 Jython，没有 pandas。  
**解决**：脚本已改用标准库 `csv`，无需安装。

---

### Q2: 提示 "ImportError: No module named meteoinfo"
**原因**：脚本不应显式导入 `meteoinfo.lab`。  
**解决**：所有脚本已移除该导入，函数直接使用。

---

### Q3: 生成的图片是空白/几百字节
**原因**：`savefig` 参数格式错误。  
**解决**：已修复为 MeteoInfoLab 格式：
```python
# 错误（matplotlib 风格）
savefig('file.png', dpi=150)

# 正确（MeteoInfoLab 风格）
savefig('file.png', 宽度, 高度, dpi)
# 例如：savefig('file.png', 1200, 800, 150)
```

---

### Q4: 中文显示乱码
**原因**：MeteoInfoLab 的 Jython 对中文支持有限。  
**解决**：脚本已改用英文标签。

---

### Q5: 区域数据下载慢
**原因**：网格数据需要下载多个点。  
**解决**：
- 程序会显示下载进度
- 每个点约 0.5-1 秒
- 完整区域约 3-5 分钟
- 如只需合肥，可修改脚本中的 `REGION` 参数缩小范围

---

## 🔧 高级配置

### 修改 USTC 坐标
如需修改到其他校区，编辑 `download_ustc_weather.py`：

```python
# 文件: Scripts/download_ustc_weather.py
USTC_LAT = 31.8226   # 修改纬度
USTC_LON = 117.2814  # 修改经度
USTC_ELEV = 50       # 修改海拔(米)
```

---

### 修改预报时效
编辑下载脚本中的 `forecast_days`：

```python
# 默认 7 天
"forecast_days": 7

# 改为 3 天（更快）
"forecast_days": 3

# 或 14 天（长期预报）
"forecast_days": 14
```

---

### 修改合肥显示范围
编辑 `plot_hefei_forecast.py`：

```python
# 文件: Scripts/plot_hefei_forecast.py
MIN_LON = 116.8   # 西边界
MAX_LON = 117.8   # 东边界
MIN_LAT = 31.5    # 南边界
MAX_LAT = 32.2    # 北边界
```

---

## 📊 数据源

- **预报数据**: [Open-Meteo API](https://open-meteo.com/)
  - 免费、无需注册
  - 更新频率：每小时
  - 空间分辨率：0.25°
  - 预报时效：最多 16 天

- **地图数据**: MeteoInfo 自带中国地图
  - 省界、国界、城市
  - 位于 `Software/map/`

---

## 📝 技术说明

### 降尺度方法
1. **海拔修正**：每 100m 降温 0.6°C
2. **城市热岛**：夜间温度 +0.5°C
3. **风速修正**：城市建筑阻挡，减速 15%

### 文件格式
- **CSV**: 通用表格格式，可用 Excel 打开
- **MICAPS**: 气象行业标准格式，兼容 MICAPS 软件
- **PNG**: 图片格式，分辨率 150 DPI

---

## 🆘 技术支持

如有问题，请检查：

1. **日志文件**: `F:\Meteoinfo\Logs\`
2. **数据文件**: `F:\Meteoinfo\Output\` 是否生成
3. **MeteoInfoLab 控制台**: 查看详细错误信息
4. **网络连接**: 能否访问 `api.open-meteo.com`

---

## 📅 更新日志

| 日期 | 版本 | 更新内容 |
|------|------|---------|
| 2026-03-20 | v1.0 | USTC 单点预报系统 |
| 2026-03-20 | v1.1 | 增加区域预报（安徽+江苏） |
| 2026-03-20 | v1.2 | 增加合肥市区详细视图 |

---

**祝使用愉快！如有建议欢迎反馈。**

*文档版本: 2026-03-20*  
*作者: AI Assistant*  
*项目位置: F:\Meteoinfo*
