
"""
PANDAS - STROKE DATA INSPECTION AND GENDER ANALYSIS

Topics:
1. Loading Dataset
2. Dataset Inspection
3. Removing ID Column
4. Gender Inspection
5. Gender Missing Value Handling
6. Stroke Inspection
7. Male and Female Stroke Percentage
8. Filtering Gender Values
"""

import pandas as pd
import numpy as np


# 1. Loading Dataset
df = pd.read_csv("../Datasets/stroke-data.csv")

print("\nOriginal Dataset:")
print(df.head())


# 2. Dataset Inspection
print("\nDataset Columns:")
print(df.columns)

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
df.info()


# 3. Removing ID Column
df.drop(columns=["id"], inplace=True)

print("\nUpdated Dataset Columns:")
print(df.columns)


# 4. Gender Inspection
print("\nUnique Gender Values:")
print(df["gender"].unique())

print("\nGender Value Counts:")
print(df["gender"].value_counts())


# 5. Handling Missing Gender Values
df["gender"] = df["gender"].fillna("Female")

print("\nGender Values After Filling:")
print(df["gender"].unique())


# 6. Stroke Inspection
print("\nUnique Stroke Values:")
print(df["stroke"].unique())

print("\nStroke Value Counts:")
print(df["stroke"].value_counts())


# 7. Male Stroke Percentage
male_stroke = df[
    (df["gender"] == "Male") & (df["stroke"] == 1)
]

total_males = (df["gender"] == "Male").sum()

if total_males > 0:
    male_percentage = (len(male_stroke) / total_males) * 100
else:
    male_percentage = 0

print("\nMale Stroke Percentage:")
print(male_percentage)


# 8. Female Stroke Percentage
female_stroke = df[
    (df["gender"] == "Female") & (df["stroke"] == 1)
]

total_females = (df["gender"] == "Female").sum()

if total_females > 0:
    female_percentage = (len(female_stroke) / total_females) * 100
else:
    female_percentage = 0

print("\nFemale Stroke Percentage:")
print(female_percentage)


# 9. Filtering Other Gender Values
ddf = df[df["gender"] != "Other"]

print("\nDataset Excluding Other Gender:")
print(ddf.head())

print("\nFiltered Dataset Shape:")
print(ddf.shape)
