import pandas as pd

data = {
    "Customer":["Rahul","Aman","Priya","Rohit","Neha"],
    "Plan":["Prepaid","Postpaid","Fiber","Prepaid","Fiber"],
    "Bill":[499,999,799,299,1200],
    "City":["Delhi","Mumbai","Pune","Delhi","Mumbai"]
}

df = pd.DataFrame(data)

print(df)
print("Filter single Condition Bill > 500 : \n")
print( df[df["Bill"] > 500][["Customer","Bill"]] )
df1 = df[df["Bill"] > 500]
print(df1[["Customer","Bill"]])
print("\n City Equal Condition with Delhi \n")
print(df[df["City"] == "Delhi"])
print("\n City Not Equal Condition with Delhi \n")
print(df[df["City"] != "Delhi"])
print("\n multiple condition \n")

print(df[ (df["City"] == "Mumbai") | (df["Bill"] > 1000) ][["Customer","Bill"]])
