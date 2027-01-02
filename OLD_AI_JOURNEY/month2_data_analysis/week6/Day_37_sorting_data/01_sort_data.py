import pandas as pd

data = {
    "Customer":["Rahul","Aman","Priya","Rohit","Neha"],
    "Plan":["Prepaid","Postpaid","Fiber","Prepaid","Fiber"],
    "Bill":[499,999,799,299,1200],
    "Revenue":[500,700,600,1000,2500],
    "City":["Delhi","Mumbai","Pune","Delhi","Mumbai"]
}

df = pd.DataFrame(data)
print(df)
print(df.sort_values("Bill"))
print(df.sort_values("Bill", ascending=False).tail(2))
print("\n Sort by multiple columns \n")
print(df.sort_values(["Customer","Bill"]))
print("\n Highest revenue customer name \n")
print(df.sort_values("Revenue",ascending=False).head(1)["Customer"])