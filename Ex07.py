# Bài 7
import pandas as pd

date = ['2023-01-01', '2023-02-01', '2023-03-01']
name = ['An', 'Bình', 'Châu']

df = pd.DataFrame({'date': date, 'name': name})
df['date'] = pd.to_datetime(df['date'])

year_extracted = df['date'].dt.year
month_extracted = df['date'].dt.month
day_extracted = df['date'].dt.day

df['name'] = df['name'].astype('category')

print(df)
print("\nExtracted Year:")
print(year_extracted)
print("\nExtracted Month:")
print(month_extracted)
print("\nExtracted Day:")
print(day_extracted)
print("\nCategory Type for name:")
print(df['name'])