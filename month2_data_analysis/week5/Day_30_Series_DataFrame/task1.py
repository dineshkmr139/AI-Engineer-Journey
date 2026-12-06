# ==========================================
# Day 01 Practice
# Week 05 - Pandas Basics
# ==========================================

import pandas as pd

print("=" * 50)
print("1. STUDENT DATAFRAME")
print("=" * 50)

student_data = {
    "Student_ID": [101, 102, 103],
    "Name": ["Rahul", "Priya", "Neha"],
    "Age": [21, 22, 20],
    "Course": ["Python", "Data Science", "AI"]
}

student_df = pd.DataFrame(student_data)

print(student_df)


print("\n" + "=" * 50)
print("2. EMPLOYEE DATAFRAME")
print("=" * 50)

employee_data = {
    "Employee_ID": [1, 2, 3],
    "Name": ["Amit", "Raj", "Priya"],
    "Department": ["IT", "HR", "Finance"],
    "Salary": [50000, 60000, 70000]
}

employee_df = pd.DataFrame(employee_data)

print(employee_df)


print("\n" + "=" * 50)
print("3. TELECOM CUSTOMER DATAFRAME")
print("=" * 50)

customer_data = {
    "Customer_ID": [1001, 1002, 1003],
    "Plan": ["Prepaid", "Postpaid", "Prepaid"],
    "Revenue": [250, 850, 300]
}

customer_df = pd.DataFrame(customer_data)

print(customer_df)


print("\n" + "=" * 50)
print("4. BASIC INFORMATION")
print("=" * 50)

print("\nTotal Students:", len(student_df))
print("Total Employees:", len(employee_df))
print("Total Customers:", len(customer_df))


print("\n" + "=" * 50)
print("5. SERIES EXAMPLE")
print("=" * 50)

salary_series = pd.Series(
    [50000, 60000, 70000],
    index=["Amit", "Raj", "Priya"]
)

print(salary_series)


print("\n" + "=" * 50)
print("DAY 01 PRACTICE COMPLETED")
print("=" * 50)