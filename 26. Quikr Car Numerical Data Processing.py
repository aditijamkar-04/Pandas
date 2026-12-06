
"""
PANDAS - QUIKR CAR NUMERICAL DATA PROCESSING

Topics:
1. Year Inspection
2. Filtering Numeric Year Values
3. Price Inspection
4. Removing Commas from Price
5. Checking Numeric Price Values
6. Kms Driven Inspection
7. Removing Commas from Kms Driven
8. Checking Numeric Kms Driven Values
"""

import pandas as pd
import numpy as np


# 1. Loading Dataset
df = pd.read_csv("../Datasets/quikr_car.csv")


# 2. Year Inspection
print("\nUnique Year Values:")
print(df["year"].unique())


# Filtering Rows with Numeric Year Values
df2 = df[df["year"].str.isdigit()]

print("\nDataset with Numeric Year Values:")
print(df2.head())

print("\nUnique Year Values After Filtering:")
print(df2["year"].unique())


# 3. Price Inspection
print("\nUnique Price Values:")
print(df["Price"].unique())

print("\nMissing Price Values:")
print(df["Price"].isnull().sum())


# 4. Removing Commas from Price
df1 = df["Price"].str.replace(",", "", regex=False)

print("\nPrice Values After Removing Commas:")
print(df1)


# 5. Checking Numeric Price Values
df1 = df1.str.isdigit()

print("\nChecking Numeric Price Values:")
print(df1)


# 6. Kms Driven Inspection
print("\nUnique Kms Driven Values:")
print(df["kms_driven"].unique())


# 7. Removing Commas from Kms Driven
df3 = df["kms_driven"].str.replace(",", "", regex=False)

print("\nKms Driven After Removing Commas:")
print(df3)


# 8. Checking Numeric Kms Driven Values
df3 = df3.str.isdigit()

print("\nChecking Numeric Kms Driven Values:")
print(df3)
