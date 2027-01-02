import pandas as pd

employees = pd.DataFrame({
    "EmpID": [1, 2, 3],
    "Name": ["Alice", "Bob", "Charlie"]
})

print("\n Employee Table:")
print(employees)

salaries = pd.DataFrame({
    "EmpID": [1, 2, 3],
    "Salary": [60000, 70000, 80000]
})

print("\n Salaries Table:")
print(salaries)

merged = pd.merge(
    employees,
    salaries,
    on="EmpID",
    how="inner"
)

print("\n Inner merged:")
print(merged)