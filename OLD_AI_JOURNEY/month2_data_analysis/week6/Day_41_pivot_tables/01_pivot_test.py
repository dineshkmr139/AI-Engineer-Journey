import pandas as pd

sales = pd.DataFrame({
    "Region": ["North", "North", "South", "South", "East"],
    "Product": ["Laptop", "Phone", "Laptop", "Phone", "Laptop"],
    "Revenue": [5000, 2000, 4000, 3000, 3500]
})

print(sales)
print(sales.shape)

result = sales.pivot_table(
    values="Revenue",
    index="Region",
    aggfunc="sum"
)

print(result)

result1 = sales.pivot_table(
    values="Revenue",
    index="Region",
    columns="Product",
    aggfunc="sum",
    fill_value=0
)

print(result1)

pivot = sales.pivot_table(
    values="Revenue",
    index="Region",
    columns="Product",
    aggfunc="sum",
    fill_value=0,
    margins=True
)

print(pivot)