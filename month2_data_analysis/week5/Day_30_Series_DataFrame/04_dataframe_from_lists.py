import pandas as pd

data = [
    [1, "Amit", "IT"],
    [2, "Raj", "HR"],
    [3, "Priya", "Finance"]
]

df = pd.DataFrame(data)
print(df)
print(type(df))

df1 = pd.DataFrame(data, columns=["emp_id","Name","Department"])
print(df1)