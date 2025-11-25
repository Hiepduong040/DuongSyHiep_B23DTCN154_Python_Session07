# Bài 3
import pandas as pd

name = ['An', 'Bình', 'Châu', 'Dũng']
age = [20, None, 22, 20]
score = [8.5, None, 6.5, 9.0]
df = pd.DataFrame({'name': name, 'age': age, 'score': score})

print("Dữ liệu thiếu kiểm tra bằng isna()")
print(df.isna())

mean_age = df['age'].mean()
print("\nDataFrame sau khi thay thế NaN bằng fillna():")
print(df.fillna(mean_age))

print("\nDataFrame sau khi loại bỏ NaN bằng dropna():")
print(df.dropna())