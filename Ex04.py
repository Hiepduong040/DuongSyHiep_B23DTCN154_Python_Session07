# Bài 4
import pandas as pd

name = ['An', 'Bình', 'Châu', 'Dũng']
age = [20, 21, 22, 20]
score = [8.5, 7.0, 6.5, 9.0]
df = pd.DataFrame({'name': name, 'age': age, 'score': score})

df['age'] = df['age'].apply(lambda x: 'Young' if x <= 20 else "Adult")
print('DataFrame sau khi áp dụng apply():')
print(df)

score_map = {8.5: "Excellent", 7.0: "Good", 6.5: "Average", 9.0: "Excellent"}
df['score_level'] = df['score'].map(score_map)
print("\nDataFrame sau khi map():")
print(df, "\n")

df['score'] = df['score'].astype(int)
print("DataFrame sau khi astype():")
print(df[['name', 'age', 'score']], "\n")

df['name'] = df['name'].replace("Bình", "Bình (Updated)")
print("DataFrame sau khi replace():")
print(df)