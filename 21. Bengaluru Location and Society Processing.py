
"""
PANDAS - BENGALURU LOCATION AND SOCIETY PROCESSING
Date: 9th October 2026

Topics:
1. Location Inspection
2. Location Value Counts
3. Extracting First Three Words
4. Creating New Location Column
5. Society Inspection
6. Handling Missing Society Values
"""

import pandas as pd
import numpy as np

# Loading Dataset
df = pd.read_csv("../Datasets/Bengaluru_House_Data.csv")


# 1. Location Inspection
print("\nUnique Location Values:")
print(df["location"].unique())

print("\nLocation Value Counts:")
print(df["location"].value_counts())


# 2. Extracting First Three Words from Location
def converting_3_words(x):
    x = str(x)
    lst = x.split()
    first_three = lst[:3]
    return " ".join(first_three)


# 3. Creating New Location Column
df["new_location"] = df["location"].apply(converting_3_words)

print("\nNew Location Values:")
print(df["new_location"].unique())

# Removing Original Location Column
df.drop(columns=["location"], inplace=True)


# 4. Society Inspection
print("\nUnique Society Values:")
print(df["society"].unique())

print("\nSociety Value Counts:")
print(df["society"].value_counts())

print("\nMissing Society Values:")
print(df["society"].isnull().sum())


# 5. Handling Missing Society Values
df["society"] = df["society"].fillna("unknown")

print("\nMissing Society Values After Filling:")
print(df["society"].isnull().sum())

print("\nFinal Dataset:")
print(df.head())
