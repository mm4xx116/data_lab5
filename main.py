import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Генерація часового ряду з аномаліями
np.random.seed(42)
dates = pd.date_range(start='2026-01-01', periods=100, freq='D')
data = np.random.normal(loc=50, scale=5, size=100) # Основні дані

# Додаємо штучні аномалії
data[15] = 90  # Високий викид
data[40] = 10  # Низький викид
data[75] = 85  # Ще один викид

df = pd.DataFrame({'Date': dates, 'Value': data})
df.set_index('Date', inplace=True)

# 2. Алгоритм виявлення аномалій через IQR
Q1 = df['Value'].quantile(0.25)
Q3 = df['Value'].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

# Визначаємо аномалії
df['is_anomaly'] = (df['Value'] < lower_bound) | (df['Value'] > upper_bound)
anomalies = df[df['is_anomaly']]

# 3. Візуалізація результатів
plt.figure(figsize=(12, 6))
plt.plot(df.index, df['Value'], label='Дані', color='blue', alpha=0.6)
plt.scatter(anomalies.index, anomalies['Value'], color='red', label='Аномалії', zorder=5)

# Додаємо межі IQR на графік
plt.axhline(y=upper_bound, color='green', linestyle='--', alpha=0.5, label='Верхня межа (Q3 + 1.5*IQR)')
plt.axhline(y=lower_bound, color='green', linestyle='--', alpha=0.5, label='Нижня межа (Q1 - 1.5*IQR)')

plt.title('Виявлення аномалій у часовому ряді методом IQR')
plt.xlabel('Дата')
plt.ylabel('Значення')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()

# 4. Звіт
print(f"--- ЗВІТ ПРО АНОМАЛІЇ ---")
print(f"Нижня межа: {lower_bound:.2f}")
print(f"Верхня межа: {upper_bound:.2f}")
print(f"Знайдено аномалій: {len(anomalies)}")
print("\nСписок аномальних значень:")
print(anomalies[['Value']])