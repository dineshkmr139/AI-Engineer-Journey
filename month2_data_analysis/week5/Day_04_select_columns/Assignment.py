import pandas as pd

data = {
    "Customer":["Rahul","Aman","Priya","Rohit"],
    "Bill":[499,999,799,299],
    "City":["Delhi","Mumbai","Pune","Delhi"]
}

df = pd.DataFrame(data)
#display only customer column
print(df)
print(df["Customer"])
print()
print(df[["Customer","Bill"]])
print()
print(df.iloc[1])
print()
print("Priya ka bill : ",df.iloc[2,1])
print(df.head(3))
