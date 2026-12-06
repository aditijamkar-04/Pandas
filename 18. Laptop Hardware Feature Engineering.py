
"""
PANDAS - LAPTOP HARDWARE FEATURE ENGINEERING

Date: 8th October 2026

Topics:
1. IPS Display
2. Touchscreen
3. Screen Resolution Extraction
4. CPU Brand Encoding
5. GPU Brand Encoding
6. Operating System Categorisation
"""

import pandas as pd
import numpy as np


# --------------------------------------------------
# 1. LOAD AND PREPROCESS DATASET
# --------------------------------------------------

df = pd.read_csv("../Datasets/laptop_data.csv")

# Remove unnecessary column if it exists.

if "Unnamed: 0" in df.columns:
    df.drop(columns=["Unnamed: 0"], inplace=True)

# Convert RAM and Weight into numeric values.

df["Ram"] = df["Ram"].str.replace("GB", "", regex=False).astype(int)

df["Weight"] = df["Weight"].str.replace("kg", "", regex=False).astype(float)


# --------------------------------------------------
# 2. IPS DISPLAY FEATURE
# --------------------------------------------------

# If ScreenResolution contains IPS, assign 1.
# Otherwise, assign 0.

df["IPS"] = df["ScreenResolution"].apply(
    lambda x: 1 if "IPS" in x else 0
)

print("\nIPS Values:")
print(df["IPS"].unique())


# --------------------------------------------------
# 3. TOUCHSCREEN FEATURE
# --------------------------------------------------

# If ScreenResolution contains Touchscreen, assign 1.
# Otherwise, assign 0.

df["Touchscreen"] = df["ScreenResolution"].apply(
    lambda x: 1 if "Touchscreen" in x else 0
)

print("\nTouchscreen Values:")
print(df["Touchscreen"].unique())


# --------------------------------------------------
# 4. SCREEN RESOLUTION EXTRACTION
# --------------------------------------------------

print("\nScreen Resolution Value Counts:")
print(df["ScreenResolution"].value_counts())


# Split resolution using x.

new = df["ScreenResolution"].str.split(
    "x",
    n=1,
    expand=True
)

# Extract X and Y resolution.

df["x_res"] = new[0]

df["y_res"] = new[1]


# Example of splitting resolution.

s = "2400x1600"

print("\nExample Resolution Split:")
print(s.split("x"))


# --------------------------------------------------
# 5. CLEANING X RESOLUTION
# --------------------------------------------------

# Remove all non-numeric characters.

def convert(x):

    res = ""

    for i in x:

        if i.isdigit():
            res += i

    return res


# Example.

x = "IPS Panel Touchscreen 2560"

print("\nConverted Resolution Example:")
print(convert(x))


df["x_res"] = df["x_res"].apply(convert)


# Convert X and Y resolution into integers.

df["x_res"] = df["x_res"].astype(int)

df["y_res"] = df["y_res"].astype(int)


print("\nExtracted Screen Resolution:")
print(df[["x_res", "y_res"]])


# Remove original ScreenResolution column.

df.drop(columns=["ScreenResolution"], inplace=True)


# --------------------------------------------------
# 6. CPU BRAND EXTRACTION
# --------------------------------------------------

print("\nCPU Values:")
print(df["Cpu"].value_counts())


print("\nUnique CPU Values:")
print(df["Cpu"].unique())


# Identify CPU brand.

def convert_processor(x):

    if "Intel" in x:
        return "Intel"

    elif "Samsung" in x:
        return "Samsung"

    else:
        return "AMD"


df["cpu_new"] = df["Cpu"].apply(convert_processor)


print("\nCPU Brands:")
print(df["cpu_new"].unique())


# --------------------------------------------------
# 7. CPU BRAND ENCODING
# --------------------------------------------------

# Intel   -> 0
# AMD     -> 1
# Samsung -> 2

def cpu_cat(x):

    if x == "Intel":
        return 0

    elif x == "Samsung":
        return 2

    else:
        return 1


df["cat_cpu"] = df["cpu_new"].apply(cpu_cat)


print("\nEncoded CPU Values:")
print(df["cat_cpu"].unique())


# Remove original CPU columns.

df.drop(columns=["Cpu", "cpu_new"], inplace=True)


# --------------------------------------------------
# 8. GPU BRAND ENCODING
# --------------------------------------------------

print("\nGPU Values:")
print(df["Gpu"].value_counts())


print("\nUnique GPU Values:")
print(df["Gpu"].unique())


# Intel   -> 0
# Nvidia  -> 1
# AMD     -> 2
# Others  -> 3

def gpu_new(x):

    if "Intel" in x:
        return 0

    elif "Nvidia" in x:
        return 1

    elif "AMD" in x:
        return 2

    else:
        return 3


df["cat_gpu"] = df["Gpu"].apply(gpu_new)


print("\nEncoded GPU Values:")
print(df["cat_gpu"].unique())


# Remove original GPU column.

df.drop(columns=["Gpu"], inplace=True)


# --------------------------------------------------
# 9. OPERATING SYSTEM CATEGORISATION
# --------------------------------------------------

print("\nOperating System Values:")
print(df["OpSys"].unique())


def Op(x):

    if "macOS" in x:
        return "mac"

    elif "Windows" in x:
        return "windows"

    else:
        return "others"


df["cat_op"] = df["OpSys"].apply(Op)


print("\nCategorised Operating Systems:")
print(df["cat_op"].unique())


# Display final columns.

print("\nFinal Dataset Columns:")
print(df.columns)
