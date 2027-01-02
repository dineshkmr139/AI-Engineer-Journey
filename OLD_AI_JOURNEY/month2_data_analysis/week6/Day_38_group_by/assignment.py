import pandas as pd

data = {
    "Customer":["Rahul","Aman","Priya","Rohit","Neha"],
    "City":["Delhi","Mumbai","Delhi","Mumbai","Delhi"],
    "Revenue":[500,1000,700,800,1200]
}

df = pd.DataFrame(data)

print(df.groupby("City")["Revenue"].sum())
print("\n sorty city by total revenue \n")
print(df.groupby("City")["Revenue"].sum().sort_values(ascending=False))