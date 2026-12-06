# Aggregation means combining multiple values into a summary statistic.
import pandas as pd

df = pd.DataFrame({
    'Department': ['IT', 'IT', 'HR', 'HR', 'Sales'],
    'Salary': [60000, 70000, 50000, 55000, 65000]
})

print(df)
print("\n sum of salary . \n")
print("total Salary is : ",df["Salary"].sum())
print("Max salary is : ",df["Salary"].max())
print("\n group by department, mean of Salary . \n")
print(df.groupby("Department")["Salary"].mean())
print("\n Multiple Aggergator . \n")
print(df.groupby("Department")["Salary"].agg(["count","sum","mean","min","max"]))

print(df.groupby('Department').agg(
    Total_Salary=('Salary', 'sum'),
    Avg_Salary=('Salary', 'mean'),
    Employee_Count=('Salary', 'count')
))
print("\n again.... . \n")
print(df.groupby("Department")["Salary"].agg(
    Employee_count = "count",
    Total_Salary = "sum",
    Average_Salary = "mean"
))


