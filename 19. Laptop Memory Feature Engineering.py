
"""
PANDAS - LAPTOP MEMORY FEATURE ENGINEERING

Date: 9th October 2026

Topics:
1. Memory Column Cleaning
2. Converting TB into GB
3. Splitting Storage Devices
4. Identifying HDD, SSD, Hybrid and Flash
5. Handling Missing Values
6. Extracting Storage Capacity
7. Creating Final Storage Columns
8. Removing Temporary Columns
"""

import pandas as pd
import numpy as np


# --------------------------------------------------
# 1. LOAD DATASET
# --------------------------------------------------

df = pd.read_csv("../Datasets/laptop_data.csv")


# --------------------------------------------------
# 2. CLEANING MEMORY COLUMN
# --------------------------------------------------

print("\nMemory Values:")
print(df["Memory"].value_counts())


print("\nUnique Memory Values:")
print(df["Memory"].unique())


# Remove .0 from memory values.

df["Memory"] = df["Memory"].str.replace(".0", "", regex=False)


# Convert TB into GB.

df["Memory"] = df["Memory"].str.replace("TB", "000", regex=False)


# Remove GB from memory values.

df["Memory"] = df["Memory"].str.replace("GB", "", regex=False)


print("\nCleaned Memory Values:")
print(df["Memory"].unique())


# --------------------------------------------------
# 3. SPLITTING STORAGE DEVICES
# --------------------------------------------------

# Split memory values using +.

new = df["Memory"].str.split(
    "+",
    n=1,
    expand=True
)


print("\nFirst Storage Device:")
print(new[0].unique())


print("\nSecond Storage Device:")
print(new[1].unique())


# Store both storage devices in separate columns.

df["dc1"] = new[0]

df["dc2"] = new[1]


# --------------------------------------------------
# 4. IDENTIFYING FIRST STORAGE DEVICE
# --------------------------------------------------

# Identify HDD, SSD, Hybrid and Flash.

df["HDD1"] = df["dc1"].apply(
    lambda x: 1 if "HDD" in x else 0
)

df["SSD1"] = df["dc1"].apply(
    lambda x: 1 if "SSD" in x else 0
)

df["Hybrid1"] = df["dc1"].apply(
    lambda x: 1 if "Hybrid" in x else 0
)

df["Flash1"] = df["dc1"].apply(
    lambda x: 1 if "Flash" in x else 0
)


print("\nFirst Storage Device Categories:")

print("HDD1:", df["HDD1"].unique())

print("SSD1:", df["SSD1"].unique())

print("Hybrid1:", df["Hybrid1"].unique())

print("Flash1:", df["Flash1"].unique())


# --------------------------------------------------
# 5. HANDLING MISSING VALUES IN SECOND STORAGE
# --------------------------------------------------

# Replace missing second storage values with 0.

df["dc2"] = df["dc2"].fillna("0")


print("\nSecond Storage Values:")
print(df["dc2"].unique())


# --------------------------------------------------
# 6. IDENTIFYING SECOND STORAGE DEVICE
# --------------------------------------------------

df["HDD2"] = df["dc2"].apply(
    lambda x: 1 if "HDD" in x else 0
)

df["SSD2"] = df["dc2"].apply(
    lambda x: 1 if "SSD" in x else 0
)

df["Hybrid2"] = df["dc2"].apply(
    lambda x: 1 if "Hybrid" in x else 0
)

df["Flash2"] = df["dc2"].apply(
    lambda x: 1 if "Flash" in x else 0
)


print("\nSecond Storage Device Categories:")

print("HDD2:", df["HDD2"].unique())

print("SSD2:", df["SSD2"].unique())

print("Hybrid2:", df["Hybrid2"].unique())

print("Flash2:", df["Flash2"].unique())


# --------------------------------------------------
# 7. EXTRACTING STORAGE CAPACITY
# --------------------------------------------------

# Remove all non-numeric characters.

df["dc1"] = df["dc1"].str.replace(
    r"\D",
    "",
    regex=True
)

df["dc2"] = df["dc2"].str.replace(
    r"\D",
    "",
    regex=True
)


print("\nFirst Storage Capacity:")
print(df["dc1"].unique())


print("\nSecond Storage Capacity:")
print(df["dc2"].unique())


# Convert storage capacity into integers.

df["dc1"] = df["dc1"].astype(int)

df["dc2"] = df["dc2"].astype(int)


print("\nDataset Information:")
df.info()


# --------------------------------------------------
# 8. CREATING FINAL STORAGE COLUMNS
# --------------------------------------------------

# Calculate total HDD capacity.

df["HDD"] = (
    (df["HDD1"] * df["dc1"]) +
    (df["HDD2"] * df["dc2"])
)


# Calculate total SSD capacity.

df["SSD"] = (
    (df["SSD1"] * df["dc1"]) +
    (df["SSD2"] * df["dc2"])
)


# Calculate total Flash capacity.

df["Flash"] = (
    (df["Flash1"] * df["dc1"]) +
    (df["Flash2"] * df["dc2"])
)


# Calculate total Hybrid capacity.

df["Hybrid"] = (
    (df["Hybrid1"] * df["dc1"]) +
    (df["Hybrid2"] * df["dc2"])
)


print("\nFinal HDD Capacity:")
print(df["HDD"].unique())


print("\nFinal SSD Capacity:")
print(df["SSD"].unique())


print("\nFinal Flash Capacity:")
print(df["Flash"].unique())


print("\nFinal Hybrid Capacity:")
print(df["Hybrid"].unique())


# --------------------------------------------------
# 9. REMOVING TEMPORARY COLUMNS
# --------------------------------------------------

temporary_columns = [
    "HDD1", "SSD1", "Hybrid1", "Flash1",
    "HDD2", "SSD2", "Hybrid2", "Flash2",
    "dc1", "dc2"
]

df.drop(columns=temporary_columns, inplace=True)


# --------------------------------------------------
# 10. FINAL DATASET
# --------------------------------------------------

print("\nFinal Dataset:")
print(df)


print("\nFinal Dataset Columns:")
print(df.columns)


print("\nFinal Dataset Information:")
df.info()
