import pandas as pd

data = {
    "Employee_ID": [1, 2, 3, 3, 4, 5, 5],
    "Name": ["A", "B", "C", "C", "D", "E", "E"],
    "Salary": [50000, 60000, 70000, 70000, 80000, 90000, 90000]
}

df = pd.DataFrame(data)

print(df)

print(df[df.duplicated()])
print(df.duplicated().sum())

# ## remove duplicates 
# df = df.drop_duplicates()
# print(df)

# duplicate check on specific columns
print(df[df.duplicated(subset=["Name"])])




