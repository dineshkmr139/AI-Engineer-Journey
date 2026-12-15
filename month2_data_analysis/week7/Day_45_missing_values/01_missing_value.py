import numpy as np
import pandas as pd

arr = np.array([10, 20, np.nan, 40])

print(arr)

person_info = pd.DataFrame({
    "Name": ["Amit", "Rahul", "Neha"],
    "Age": [25, np.nan, 30]
})

print(person_info)

# to check is there  any null value
print("find null value \n")
print(person_info.isnull())
print("Count missing valus:\n")
print(person_info.isnull().sum())
print("Total missing valus:\n")
print(person_info.isnull().sum().sum())
## Drop missing values
print(">> Dropping a missing value : \n")
print(person_info.dropna())
#print(person_info)
print(">> Filling a missing value : \n")
print(person_info.fillna(0))
# fill the specific field
# print(">> Fill the specific field.\n")
# person_info["Age"] = person_info["Age"].fillna(0)
# print(person_info)
# mean of value
age_mean = person_info["Age"].mean()
print("Age mean is : ",age_mean)
person_info["Age"] = person_info["Age"].fillna(person_info["Age"].mean())
print(person_info)
print(person_info.notnull())

