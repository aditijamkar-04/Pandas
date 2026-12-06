
"""
PANDAS - BREAST CANCER DATA CLEANING BASICS

Topics:
1. Loading Dataset
2. Dataset Columns Inspection
3. Diagnosis Inspection
4. Diagnosis Missing Value Handling
5. Diagnosis Numerical Encoding
6. Radius Mean Inspection
7. Missing Values and Value Counts
"""

import pandas as pd
import numpy as np


# 1. Loading Dataset
df = pd.read_csv("../Datasets/breast-cancer.csv")

print("\nOriginal Dataset:")
print(df.head())


# 2. Dataset Columns
print("\nDataset Columns:")
print(df.columns)


# 3. Diagnosis Inspection
print("\nUnique Diagnosis Values:")
print(df["diagnosis"].unique())

print("\nDiagnosis Value Counts:")
print(df["diagnosis"].value_counts())


# 4. Handling Missing Diagnosis Values
df["diagnosis"] = df["diagnosis"].fillna("B")

print("\nDiagnosis Values After Filling:")
print(df["diagnosis"].unique())


# 5. Diagnosis Numerical Encoding
df["diagnosis"] = df["diagnosis"].apply(
    lambda x: 1 if x == "B" else 0
)

print("\nEncoded Diagnosis Values:")
print(df["diagnosis"].unique())


# 6. Radius Mean Inspection
print("\nUnique Radius Mean Values:")
print(df["radius_mean"].unique())

print("\nMissing Radius Mean Values:")
print(df["radius_mean"].isnull().sum())

print("\nRadius Mean Value Counts:")
print(df["radius_mean"].value_counts())


# Final Dataset
print("\nFinal Dataset Columns:")
print(df.columns)

print("\nFinal Dataset:")
print(df.head())
