import pandas as pd
from pathlib import Path

df = pd.read_csv("temp_csv.csv")

print(df)
print(f"Shape :\n{df.shape}")
print(df.columns)
print(type(df.columns))
print(df["Bill"])
