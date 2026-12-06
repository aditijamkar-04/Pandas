
"""
PANDAS - BENGALURU HOUSE DATA CLEANING BASICS

Date: 9th October 2026

Topics:
1. Loading Dataset
2. Dataset Inspection
3. Missing Values
4. Duplicate Records
5. Area Type Encoding
6. Availability Categorisation
7. Availability Numerical Encoding
"""

import pandas as pd
import numpy as np


# --------------------------------------------------
# 1. LOAD DATASET
# --------------------------------------------------

df = pd.read_csv("../Datasets/Bengaluru_House_Data.csv")


# --------------------------------------------------
# 2. DATASET INSPECTION
# --------------------------------------------------

print("\nDataset Columns:")
print(df.columns)


print("\nMissing Values:")
print(df.isnull().sum())


print("\nDuplicate Records:")
print(df.duplicated().sum())


print("\nDataset Information:")
df.info()


# --------------------------------------------------
# 3. AREA TYPE ENCODING
# --------------------------------------------------

print("\nUnique Area Types:")
print(df["area_type"].unique())


# Convert area_type into numerical categories.
#
# Super built-up Area -> 0
# Plot Area           -> 1
# Built-up Area       -> 2
# Others              -> 3

def convert(x):

    if "Super built-up  Area" in x:
        return 0

    elif "Plot  Area" in x:
        return 1

    elif "Built-up  Area" in x:
        return 2

    else:
        return 3


df["new_type"] = df["area_type"].apply(convert)


print("\nEncoded Area Types:")
print(df["new_type"].unique())


# Remove original area_type column.

df.drop(columns=["area_type"], inplace=True)


# --------------------------------------------------
# 4. AVAILABILITY CATEGORISATION
# --------------------------------------------------

print("\nUnique Availability Values:")
print(df["availability"].unique())


# Group availability into three categories.

def converting(x):

    if x == "Ready To Move":
        return "Ready To Move"

    elif x == "Immediate Possession":
        return "Immediate Possession"

    else:
        return "Available in future"


df["new_availability"] = df["availability"].apply(converting)


print("\nCategorised Availability:")
print(df["new_availability"].unique())


# --------------------------------------------------
# 5. AVAILABILITY NUMERICAL ENCODING
# --------------------------------------------------

# Available in future      -> 0
# Ready To Move             -> 1
# Immediate Possession      -> 2

def converted(x):

    if "Available in future" in x:
        return 0

    elif "Ready To Move" in x:
        return 1

    else:
        return 2


df["cat_availability"] = df["new_availability"].apply(converted)


print("\nEncoded Availability:")
print(df["cat_availability"].unique())


# Remove original and intermediate columns.

df.drop(
    columns=["new_availability", "availability"],
    inplace=True
)


# --------------------------------------------------
# 6. FINAL DATASET
# --------------------------------------------------

print("\nFinal Dataset Columns:")
print(df.columns)


print("\nFinal Dataset:")
print(df.head())
