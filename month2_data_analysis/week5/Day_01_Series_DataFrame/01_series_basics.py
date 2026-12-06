import pandas as pd

numbers = pd.Series([10,20,30,40,50])
print(numbers)
print(type(numbers))
employees = pd.Series(
    [50000, 60000, 70000],
    index=["Amit", "Raj", "Priya"]
)
print(employees)