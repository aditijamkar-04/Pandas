
"""
PANDAS - QUIKR CAR DATA CLEANING BASICS

Topics:
1. Loading Dataset
2. Dataset Inspection
3. Car Name Analysis
4. Removing First Word from Car Name
5. Creating New Name Column
6. Company Inspection
"""

import pandas as pd
import numpy as np


# 1. Loading Dataset
df = pd.read_csv("../Datasets/quikr_car.csv")

print("\nOriginal Dataset:")
print(df.head())


# 2. Dataset Columns
print("\nDataset Columns:")
print(df.columns)


# 3. Car Name Inspection
print("\nUnique Car Names:")
print(df["name"].unique())

print("\nCar Name Value Counts:")
print(df["name"].value_counts())


# 4. Removing First Word from Car Name
def removing_first_word(x):
    x = str(x)
    lst = x.split(" ")
    exclude_first = lst[1:]
    return " ".join(exclude_first)


# 5. Creating New Name Column
df["new_name"] = df["name"].apply(removing_first_word)

print("\nUpdated Car Names:")
print(df[["name", "new_name"]].head())


# Removing Original Name Column
df.drop(columns=["name"], inplace=True)

print("\nUpdated Dataset:")
print(df.head())


# 6. Company Inspection
print("\nUnique Companies:")
print(df["company"].unique())

print("\nCompany Value Counts:")
print(df["company"].value_counts())
