
"""
PANDAS - TITANIC MISSING VALUES AND FEATURE ENGINEERING
Date: 10th October 2026

Topics:
1. SibSp and Parch Inspection
2. Creating Family Feature
3. Removing Unnecessary Columns
4. Fare and Cabin Missing Values
5. Forward Fill (ffill)
6. Backward Fill (bfill)
7. Handling Missing Embarked Values
"""

import pandas as pd
import numpy as np


# 1. Loading Dataset
df = pd.read_csv("../Datasets/train.csv")

# Removing PassengerId
df.drop(columns=["PassengerId"], inplace=True)


# 2. SibSp Inspection
print("\nUnique SibSp Values:")
print(df["SibSp"].unique())

print("\nMissing SibSp Values:")
print(df["SibSp"].isnull().sum())


# 3. Parch Inspection
print("\nUnique Parch Values:")
print(df["Parch"].unique())

print("\nMissing Parch Values:")
print(df["Parch"].isnull().sum())


# 4. Creating Family Feature
df["family"] = df["SibSp"] + df["Parch"]

print("\nFamily Feature:")
print(df[["SibSp", "Parch", "family"]].head())


# Removing Original and Unnecessary Columns
df.drop(columns=["SibSp", "Parch", "Ticket"], inplace=True)


# 5. Fare Inspection
print("\nMissing Fare Values:")
print(df["Fare"].isnull().sum())

print("\nUpdated Dataset Columns:")
print(df.columns)


# 6. Cabin Inspection
print("\nMissing Cabin Values:")
print(df["Cabin"].isnull().sum())


# 7. Understanding Forward Fill and Backward Fill
data = {
    "name": ["abc", "pqr", "xyz", "mnp"],
    "salary": [10000, None, 20000, None],
    "city": [None, "mumbai", None, "pune"]
}

df2 = pd.DataFrame(data)

print("\nOriginal Sample DataFrame:")
print(df2)


# Forward Fill
df2["salary"] = df2["salary"].ffill()
df2["city"] = df2["city"].ffill()

print("\nAfter Forward Fill:")
print(df2)


# Backward Fill
df2["city"] = df2["city"].bfill()

print("\nAfter Backward Fill:")
print(df2)


# 8. Handling Missing Cabin Values
df["Cabin"] = df["Cabin"].ffill()
df["Cabin"] = df["Cabin"].bfill()

print("\nMissing Cabin Values After Filling:")
print(df["Cabin"].isnull().sum())


# 9. Embarked Inspection
print("\nUnique Embarked Values:")
print(df["Embarked"].unique())

print("\nMissing Embarked Values:")
print(df["Embarked"].isnull().sum())

print("\nEmbarked Value Counts:")
print(df["Embarked"].value_counts())


# 10. Handling Missing Embarked Values
df["Embarked"] = df["Embarked"].fillna("S")

print("\nEmbarked Values After Filling:")
print(df["Embarked"])

print("\nMissing Embarked Values After Filling:")
print(df["Embarked"].isnull().sum())


# Final Dataset
print("\nFinal Dataset Information:")
df.info()

print("\nFinal Dataset:")
print(df.head())
