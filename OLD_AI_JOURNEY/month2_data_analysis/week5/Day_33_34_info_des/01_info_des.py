import pandas as pd

data = {
    "Customer":["A","B","C","D"],
    "Revenue":[500,800,600,1000],
    "Age":[25,35,30,40]
}

df = pd.DataFrame(data)

print(df.info())
print(df.describe())