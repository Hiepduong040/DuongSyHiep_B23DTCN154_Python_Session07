# Bài 1
import pandas as pd

s = pd.Series([1, 2, 3, 4, 5])

name = ['An', 'Bình', 'Châu', 'Dũng']
score = [8.5, 7.0, 6.5, 9.0]
df = pd.DataFrame({'name': name, 'score': score})

print("Series:")
print(s)

print("\nDataFrame info:")
df.info()

print("\nDataFrame describe:")
print(df.describe())