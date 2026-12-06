import pandas as pd

customers = pd.DataFrame({
    "CustomerID":[1,2,3,4,5],
    "CustomerName":["John","Sarah","Mike","Emma","David"],
    "Region":["North","South","North","East","South"]
})

orders = pd.DataFrame({
    "CustomerID":[1,2,3,1,2,5,4,3],
    "Product":["Laptop","Phone","Laptop","Tablet",
               "Laptop","Phone","Tablet","Phone"],
    "Amount":[5000,2000,4500,3000,
              5500,1800,2500,2200]
})

combine_table = pd.merge(
    customers,
    orders,
    on="CustomerID",
    how="inner"
)
print("\nCombine_table is :\n")
print(combine_table)

print(combine_table.sort_values("Amount",ascending=False))
print(combine_table[combine_table["Amount"] > 3000] )

print(combine_table.pivot_table(
    values="Amount",
    index="Region",
    aggfunc="sum"
))

print(combine_table.groupby("Region")["Amount"].sum())

print(combine_table.pivot_table(
    values="Amount",
    index="Product",
    aggfunc=["sum", "mean", "max"]
))

 