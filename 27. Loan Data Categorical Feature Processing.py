
"""
PANDAS - LOAN DATA CATEGORICAL FEATURE PROCESSING
Date: 12th October 2026

Topics:
1. Loading Dataset
2. Dataset Inspection
3. Removing Loan_ID
4. Gender Missing Value Handling
5. Gender Encoding
6. Married Missing Value Handling
7. Married Encoding
8. Dependents Cleaning
9. Dependents Type Conversion
"""

import pandas as pd
import numpy as np


# 1. Loading Dataset
df = pd.read_csv("../Datasets/loan.csv")

print("\nOriginal Dataset:")
print(df.head())


# 2. Dataset Inspection
print("\nDataset Columns:")
print(df.columns)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated())

print("\nDataset Information:")
df.info()

print("\nDataset Shape:")
print(df.shape)


# 3. Removing Loan_ID
df.drop(columns=["Loan_ID"], inplace=True)


# 4. Gender Inspection
print("\nUnique Gender Values:")
print(df["Gender"].unique())

print("\nGender Value Counts:")
print(df["Gender"].value_counts())


# 5. Handling Missing Gender Values
df["Gender"] = df["Gender"].fillna("Male")

print("\nGender Values After Filling:")
print(df["Gender"].unique())


# 6. Gender Encoding
df["Gender"] = df["Gender"].apply(
    lambda x: 1 if x == "Male" else 0
)

print("\nEncoded Gender Values:")
print(df["Gender"].unique())


# 7. Married Inspection
print("\nUnique Married Values:")
print(df["Married"].unique())

print("\nMarried Value Counts:")
print(df["Married"].value_counts())


# 8. Handling Missing Married Values
df["Married"] = df["Married"].fillna("Yes")


# 9. Married Encoding
df["Married"] = df["Married"].apply(
    lambda x: 1 if x == "Yes" else 0
)

print("\nEncoded Married Values:")
print(df["Married"].unique())


# 10. Dependents Inspection
print("\nUnique Dependents Values:")
print(df["Dependents"].unique())

print("\nDependents Value Counts:")
print(df["Dependents"].value_counts())


# 11. Cleaning Dependents Column
df["Dependents"] = df["Dependents"].str.replace(
    "3+", "3", regex=False
)

df["Dependents"] = df["Dependents"].fillna("0")

print("\nDependents After Cleaning:")
print(df["Dependents"].unique())


# 12. Converting Dependents into Integer
df["Dependents"] = df["Dependents"].astype("int")

print("\nFinal Dataset Information:")
df.info()

print("\nFinal Dataset:")
print(df.head())
