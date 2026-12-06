
"""
PANDAS - STROKE DATA BMI PROCESSING

Topics:
1. Loading Dataset
2. Age Inspection
3. Hypertension Inspection
4. Heart Disease Inspection
5. BMI Inspection
6. BMI Value Counts
7. Forward Fill
8. Backward Fill
9. Dataset Information
"""

import pandas as pd
import numpy as np


# 1. Loading Dataset
df = pd.read_csv("../Datasets/stroke-data.csv")

# Removing ID Column
df.drop(columns=["id"], inplace=True)


# 2. Age Inspection
print("\nUnique Age Values:")
print(df["age"].unique())


# 3. Hypertension Inspection
print("\nUnique Hypertension Values:")
print(df["hypertension"].unique())

print("\nHypertension Value Counts:")
print(df["hypertension"].value_counts())


# 4. Heart Disease Inspection
print("\nUnique Heart Disease Values:")
print(df["heart_disease"].unique())

print("\nHeart Disease Value Counts:")
print(df["heart_disease"].value_counts())


# 5. BMI Inspection
print("\nUnique BMI Values:")
print(df["bmi"].unique())

print("\nBMI Value Counts:")
print(df["bmi"].value_counts())

print("\nMissing BMI Values:")
print(df["bmi"].isnull().sum())


# 6. Forward Fill
df["bmi"] = df["bmi"].ffill()

print("\nBMI After Forward Fill:")
print(df["bmi"])

print("\nMissing BMI Values After Forward Fill:")
print(df["bmi"].isnull().sum())


# 7. Backward Fill
df["bmi"] = df["bmi"].bfill()

print("\nBMI After Backward Fill:")
print(df["bmi"])

print("\nMissing BMI Values After Backward Fill:")
print(df["bmi"].isnull().sum())


# 8. Dataset Information
print("\nFinal Dataset Columns:")
print(df.columns)

print("\nFinal Dataset Information:")
df.info()

print("\nFinal Dataset:")
print(df.head())
