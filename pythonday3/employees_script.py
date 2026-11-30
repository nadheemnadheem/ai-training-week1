import pandas as pd

df = pd.read_csv("employees.csv")

print(df)

print("First 5 rows:")
print(df.head())

print("Data Information:")
print(df.info())

print("Satistical Summary:")
print(df.describe())

print("Name column:")
print(df["name"])

print("Name and Salary columns:")
print(df[["name","salary"]])

print("chennai employees:")

print(df.loc[df["city"] == "chennai", "name"])

print("Employees with salary above 50000:")
salary_filter = df[df["salary"] > 50000]
print(salary_filter)
print("Salary above 50000:", len(salary_filter), "employees")

print("IT department employees:")
it_filter = df[df["department"] == "IT"]
print(it_filter["name"])
print("IT department:", len(it_filter), "employees")


import numpy as np
arr = np.arange(24)

reshaped = arr.reshape(2,3,4)

print("Reshaped array:")
print(reshaped)

print("Reshaped array:")
print(reshaped)

print("Shape of each slice along axis 0:")

for slice_array in  reshaped:
    print(slice_array.shape)