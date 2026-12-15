import pandas as pd
from scipy import stats
import seaborn as sns
import matplotlib.pyplot as plt

data = [25, 30, 28, 32, 29, 500]

df = pd.DataFrame({'salary': data})

Q1 = df['salary'].quantile(0.25)
Q3 = df['salary'].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df[(df['salary'] < lower) | (df['salary'] > upper)]

print(outliers)

z_scores = stats.zscore(df['salary'])

print(z_scores)

sns.boxplot(x=df['salary'])
plt.show()