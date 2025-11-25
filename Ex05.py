# Bài 5
import pandas as pd

name = ['An', 'Bình', 'Châu', 'Dũng']
age = [20, 21, 22, 20]
score = [8.5, 7.0, 6.5, 9.0]
df = pd.DataFrame({'name': name, 'age': age, 'score': score})

grouped = (
    df.groupby('age')['score']
      .agg(mean_score='mean', min_score='min', max_score='max')
      .reset_index()
)

print("Groupby age:")
print(grouped)

print('\n', df)