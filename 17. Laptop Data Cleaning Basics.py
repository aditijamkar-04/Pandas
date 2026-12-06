
"""
PANDAS - LAPTOP DATA CLEANING BASICS

Date: 8th October 2026

Topics:
1. Loading Dataset
2. Understanding Dataset Structure
3. Checking Missing Values
4. Checking Duplicate Records
5. Dataset Information
6. Removing Unnecessary Columns
7. Converting RAM and Weight into Numeric Types
"""

import pandas as pd
import numpy as np


# --------------------------------------------------
# 1. LOAD DATASET
# --------------------------------------------------

df = pd.read_csv("../Datasets/laptop_data.csv")


# --------------------------------------------------
# 2. UNDERSTANDING DATASET STRUCTURE
# --------------------------------------------------

# Display all column names.

print("\nDataset Columns:")
print(df.columns)


# Check the number of dimensions.

print("\nNumber of Dimensions:")
print(df.ndim)


# Check the number of rows and columns.

print("\nDataset Shape:")
print(df.shape)


# Number of rows.

print("\nNumber of Rows:")
print(df.shape[0])


# Number of columns.

print("\nNumber of Columns:")
print(df.shape[1])


# --------------------------------------------------
# 3. VIEWING DATA
# --------------------------------------------------

# Display first five records.

print("\nFirst Five Records:")
print(df.head(5))


# Display last five records.

print("\nLast Five Records:")
print(df.tail())


# Display a random record.

print("\nRandom Record:")
print(df.sample())


# --------------------------------------------------
# 4. CHECKING MISSING VALUES
# --------------------------------------------------

# Check missing values in every cell.

print("\nMissing Values:")
print(df.isnull())


# Count missing values in each column.

print("\nMissing Values Count:")
print(df.isnull().sum())


# --------------------------------------------------
# 5. CHECKING DUPLICATE RECORDS
# --------------------------------------------------

# Check duplicate records.

print("\nDuplicate Records:")
print(df.duplicated())


# Count duplicate records.

print("\nTotal Duplicate Records:")
print(df.duplicated().sum())


# --------------------------------------------------
# 6. DATASET INFORMATION
# --------------------------------------------------

# Display column names, data types and non-null counts.

print("\nDataset Information:")
df.info()


# --------------------------------------------------
# 7. REMOVING UNNECESSARY COLUMN
# --------------------------------------------------

# Remove the unnecessary Unnamed: 0 column.

if "Unnamed: 0" in df.columns:
    df.drop(columns=["Unnamed: 0"], inplace=True)


print("\nColumns After Removing Unnecessary Column:")
print(df.columns)


# --------------------------------------------------
# 8. CHECKING UNIQUE VALUES
# --------------------------------------------------

print("\nUnique RAM Values:")
print(df["Ram"].unique())


print("\nUnique Weight Values:")
print(df["Weight"].unique())


# --------------------------------------------------
# 9. REMOVING UNITS FROM RAM AND WEIGHT
# --------------------------------------------------

# Remove GB from RAM.

df["Ram"] = df["Ram"].str.replace("GB", "", regex=False)


# Remove kg from Weight.

df["Weight"] = df["Weight"].str.replace("kg", "", regex=False)


print("\nRAM Values After Removing GB:")
print(df["Ram"])


print("\nWeight Values After Removing kg:")
print(df["Weight"])


# --------------------------------------------------
# 10. CONVERTING DATA TYPES
# --------------------------------------------------

# Convert RAM into integer.

df["Ram"] = df["Ram"].astype(int)


# Convert Weight into float.

df["Weight"] = df["Weight"].astype(float)


# Display updated dataset information.

print("\nUpdated Dataset Information:")
df.info()
