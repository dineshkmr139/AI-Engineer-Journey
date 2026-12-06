import pandas as pd

data = {
    "Customer":["Rahul","Aman","Priya","Rohit"],
    "Plan":["Prepaid","Postpaid","Fiber","Prepaid"],
    "Bill":[499,999,799,299],
    "City":["Delhi","Mumbai","Pune","Delhi"]
}

df = pd.DataFrame(data)

print(df)
#print(df[["Customer","Bill"]])
print()

#selecting iloc
print(df.iloc[0])
print(df.iloc[0:3])
print("need Rahul's Bill : ",df.iloc[0,2])

print(df.loc[0,"Customer"])