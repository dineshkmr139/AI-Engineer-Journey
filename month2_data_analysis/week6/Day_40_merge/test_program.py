import pandas as pd
import csv

file_name = "customer.csv"
customer = pd.read_csv(file_name)
print(customer)
orders = pd.read_csv("orders.csv")
print(orders)

merge_data = pd.merge(
    customer,
    orders,
    on="CustomerID",
    how="inner"
)

print(merge_data)