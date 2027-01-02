from pathlib import Path
import csv

file_path = Path("day2/customers.csv")

with open("day2/customers.csv","r") as file:
    data = csv.DictReader(file)
    #data = csv.DictReader(file)
    print(data)
    print(type(data))

for row in data:
    print(row)