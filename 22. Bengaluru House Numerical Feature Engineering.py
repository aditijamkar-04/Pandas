
"""
PANDAS - BENGALURU HOUSE NUMERICAL FEATURE ENGINEERING
Date: 10th October 2026

Topics:
1. Total Square Feet Inspection
2. Converting Square Feet Values
3. Handling Missing Values
4. Mean Imputation
5. Bath Column Processing
6. Balcony Column Processing
7. Price Inspection
"""

import pandas as pd
import numpy as np

# Loading Dataset
df = pd.read_csv("../Datasets/Bengaluru_House_Data.csv")


# 1. Total Square Feet Inspection
print("\nUnique Total Square Feet Values:")
print(df["total_sqft"].unique())

print("\nTotal Square Feet Value Counts:")
print(df["total_sqft"].value_counts())

print("\nMissing Total Square Feet Values:")
print(df["total_sqft"].isnull().sum())


# 2. Converting Total Square Feet Values
def convert(x):
    try:
        if "-" in x:
            var = x.split("-")
            return (float(var[0]) + float(var[1])) / 2

        return float(x)

    except:
        return np.nan


df["new_sq_feet"] = df["total_sqft"].apply(convert)

print("\nMissing Values in New Square Feet:")
print(df["new_sq_feet"].isnull().sum())


# 3. Filling Missing Values with Mean
df["new_sq_feet"] = df["new_sq_feet"].fillna(
    np.mean(df["new_sq_feet"])
)

# Removing Original Column
df.drop(columns=["total_sqft"], inplace=True)

print("\nNew Square Feet Column:")
print(df["new_sq_feet"].head())


# 4. Bath Column Processing
print("\nUnique Bath Values:")
print(df["bath"].unique())

print("\nBath Value Counts:")
print(df["bath"].value_counts())

print("\nMissing Bath Values:")
print(df["bath"].isnull().sum())

df["bath"] = df["bath"].fillna("2")
df["bath"] = df["bath"].astype("int")

print("\nBath Values After Processing:")
print(df["bath"].unique())


# 5. Balcony Column Processing
print("\nUnique Balcony Values:")
print(df["balcony"].unique())

print("\nBalcony Value Counts:")
print(df["balcony"].value_counts())

print("\nMissing Balcony Values:")
print(df["balcony"].isnull().sum())

df["balcony"] = df["balcony"].fillna("2")
df["balcony"] = df["balcony"].astype("int")

print("\nBalcony Values After Processing:")
print(df["balcony"].unique())


# 6. Price Inspection
print("\nUnique Price Values:")
print(df["price"].unique())


# Final Dataset
print("\nFinal Dataset Information:")
df.info()

print("\nFinal Dataset:")
print(df.head())
