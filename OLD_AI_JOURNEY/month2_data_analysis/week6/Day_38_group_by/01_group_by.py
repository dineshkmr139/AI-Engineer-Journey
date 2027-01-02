import pandas as pd

data = {
    "Customer":["Rahul","Aman","Priya","Rohit","Neha"],
    "City":["Delhi","Mumbai","Delhi","Mumbai","Delhi"],
    "Revenue":[500,1000,700,800,1200]
}

df = pd.DataFrame(data)

print(df)
## revenue by city
# select city,sum(revenue) form table group by city.
print("\n revenue group By city : \n")
print(df.groupby("City")["Revenue"].sum())
print("\n average revenue By city : \n")
print(df.groupby("City")["Revenue"].mean())
print("\n customer count By city : \n")
print(df.groupby("City")["Customer"].count())
print(df.groupby("City")["Revenue"].agg(
    ["sum","mean","max","min"]
))
