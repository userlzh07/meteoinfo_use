import pandas as pd

df = pd.read_csv('/mnt/f/Meteoinfo/Output/farm_forecast_20250320.csv')
df['time'] = pd.to_datetime(df['time'])

# 保存为MICAPS格式（MeteoInfo原生支持）
with open('/mnt/f/Meteoinfo/Output/farm_forecast.txt', 'w') as f:
    f.write('diamond 1 farm_forecast\n')
    f.write('2025 03 20 00 168 0 0 0 0\n')  # 年月日 时次 时效 站点数
    for _, row in df.iterrows():
        f.write(f"{row['time'].strftime('%Y%m%d%H')} {row['temp_farm']:.1f} {row['wind_farm']:.1f} {row['rh']:.0f}\n")

print("保存为: farm_forecast.txt")
