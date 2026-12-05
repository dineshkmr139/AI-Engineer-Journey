import pandas as pd

data = {
    "Customer": ["Airtel", "Jio", "VI", "BSNL"],
    "Bill": [5000, 3500, 2000, 4500]
}

print(data["Customer"])
print(data["Bill"])
customers = data["Customer"]
bills = data["Bill"]

for cus in customers:
    print(cus)
for bill in bills:
    print(bill)

# dataframe
df = pd.DataFrame(data)
print(df)
print(type(df))
print(df.shape)
print(df.columns)
