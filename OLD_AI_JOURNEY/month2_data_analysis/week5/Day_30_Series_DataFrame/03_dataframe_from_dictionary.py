import pandas as pd

customers = {
    "CustomerID": [101, 102, 103],
    "Plan": ["Prepaid", "Postpaid", "Postpaid"],
    "Revenue": [250, 900, 1200]
}

df = pd.DataFrame(customers)

print(df)
print(type(df))
