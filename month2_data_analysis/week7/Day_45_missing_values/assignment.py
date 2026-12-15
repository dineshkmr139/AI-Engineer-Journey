import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Name":["A","B","C","D"],
    "Salary":[50000,np.nan,70000,np.nan]
})

print(df.isnull().sum().sum())

salary_mean = df["Salary"].mean()
df1 = df.fillna(salary_mean)
print(df1)