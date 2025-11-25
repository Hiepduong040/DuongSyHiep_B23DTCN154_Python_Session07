# Bài 2
import pandas as pd

name = ['An', 'Bình', 'Châu', 'Dũng']
age = [20, 21, 22, 20]
score = [8.5, 7.0, 6.5, 9.0]

df = pd.DataFrame({'name': name, 'age': age, 'score': score})

high_score = df.loc[df["score"] >= 8]
age_column = df.iloc[:, 1]
filtered = df.query("score > 7 and age < 23")

print("DataFrame filtered by loc[]:")
print(high_score)

print("DataFrame filtered by iloc[]:")
print(age_column)

print("DataFrame filtered by query():")
print(filtered)

print("\nDataFrame describe:")
print(df.describe())