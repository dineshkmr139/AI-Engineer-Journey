import pandas as pd

data = {
    "Name":["A","B","C","D"],
    "Revenue":[500,700,600,1000],
    "City":["Delhi","Mumbai","Pune","Delhi"]
}

df = pd.DataFrame(data)

print(df["Revenue"])
print(df[["Name","Revenue"]])
print(df.iloc[1])