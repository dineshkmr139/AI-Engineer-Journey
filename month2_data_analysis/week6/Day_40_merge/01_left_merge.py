import pandas as pd

employees = pd.DataFrame({
    "EmpID":[1,2,3,4],
    "Name":["Alice","Bob","Charlie","David"]
})

salaries = pd.DataFrame({
    "EmpID":[1,2,3],
    "Salary":[60000,70000,80000]
})

print("\nLeft merge :")
result = pd.merge(
    employees,
    salaries,
    on="EmpID",
    how="left"
)

print(result)

print("\nRight merge :")
right_merge = pd.merge(
    employees,
    salaries,
    on="EmpID",
    how = "right"
)
print(right_merge)

outer_merge = pd.merge(
    employees,
    salaries,
    on="EmpID",
    how="outer"
)
print(outer_merge)