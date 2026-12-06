
"""
PANDAS - LOAN DATA PROPERTY AREA ENCODING


Topics:
1. Loading Dataset
2. Property Area Inspection
3. Unique Values
4. Value Counts
5. Property Area Numerical Encoding
"""

import pandas as pd
import numpy as np


# 1. Loading Dataset
df = pd.read_csv("../Datasets/loan.csv")

print("\nOriginal Dataset:")
print(df.head())


# 2. Property Area Inspection
print("\nUnique Property Area Values:")
print(df["Property_Area"].unique())

print("\nProperty Area Value Counts:")
print(df["Property_Area"].value_counts())


# 3. Property Area Encoding
def convert(x):
    if "Semiurban" in x:
        return 0
    elif "Urban" in x:
        return 1
    else:
        return 2


df["Property_Area"] = df["Property_Area"].apply(convert)

print("\nEncoded Property Area Values:")
print(df["Property_Area"].unique())


# Final Dataset
print("\nFinal Dataset Columns:")
print(df.columns)

print("\nFinal Dataset:")
print(df.head())
