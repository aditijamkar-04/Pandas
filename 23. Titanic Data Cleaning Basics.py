
"""
PANDAS - TITANIC DATA CLEANING BASICS
Date: 10th October 2026

Topics:
1. Loading Titanic Dataset
2. Dataset Inspection
3. Removing PassengerId
4. Survival and Passenger Class Analysis
5. Name Processing
6. Handling Missing Age Values
"""

import pandas as pd
import numpy as np


# 1. Loading Dataset
df = pd.read_csv("../Datasets/train.csv")

print("\nOriginal Dataset:")
print(df.head())


# 2. Dataset Inspection
print("\nDataset Columns:")
print(df.columns)

# Parch ---> Parent or Child
# SibSp ---> Sibling or Spouse


# 3. Removing PassengerId
df.drop(columns=["PassengerId"], inplace=True)


# 4. Survival Analysis
print("\nUnique Survival Values:")
print(df["Survived"].unique())

print("\nSurvival Value Counts:")
print(df["Survived"].value_counts())


# 5. Passenger Class Analysis
print("\nPassenger Class Value Counts:")
print(df["Pclass"].value_counts())


# 6. Name Inspection
print("\nName Value Counts:")
print(df["Name"].value_counts())


# 7. Extracting First Part of Name
def convert(x):
    x = str(x)
    lst = x.split(",")
    first_word = lst[0]
    return str(first_word)


df["new_name"] = df["Name"].apply(convert)

print("\nProcessed Names:")
print(df[["Name", "new_name"]].head())


# Removing Original Name Column
df.drop(columns=["Name"], inplace=True)

print("\nUpdated Dataset Columns:")
print(df.columns)


# 8. Sex Inspection
print("\nUnique Sex Values:")
print(df["Sex"].unique())

print("\nSex Value Counts:")
print(df["Sex"].value_counts())


# 9. Age Inspection
print("\nUnique Age Values:")
print(df["Age"].unique())

print("\nMissing Age Values:")
print(df["Age"].isnull().sum())


# 10. Handling Missing Age Values Using Mean
df["Age"] = df["Age"].fillna(np.mean(df["Age"]))

print("\nMissing Age Values After Filling:")
print(df["Age"].isnull().sum())


# Final Dataset Information
print("\nDataset Information:")
df.info()

print("\nFinal Dataset:")
print(df.head())
