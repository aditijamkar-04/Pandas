
"""
PANDAS - MERGING DATAFRAMES

Topics:
1. Merging DataFrames
2. Inner Join
3. Checking Matching Records
"""

import pandas as pd


# ============================================================
# 1. MERGING DATAFRAMES
# ============================================================

# Merging combines two DataFrames using a common column.
#
# Join:
# A join combines records from two or more tables.
#
# Common types of joins:
# 1. Inner Join
# 2. Left Join
# 3. Right Join
# 4. Outer Join
#
# Syntax:
#
# pd.merge(
#     dataframe1,
#     dataframe2,
#     left_on="column1",
#     right_on="column2",
#     how="inner"
# )


# ============================================================
# 2. LOADING DATASETS
# ============================================================

# Loading deliveries dataset.

df = pd.read_csv("../Datasets/deliveries.csv")

print("\nDeliveries Dataset:")
print(df.head())


# Loading matches dataset.

df1 = pd.read_csv("../Datasets/matches.csv")

print("\nMatches Dataset:")
print(df1.head())


# ============================================================
# 3. DATASET INFORMATION
# ============================================================

print("\nDeliveries Dataset Columns:")
print(df.columns)

print("\nMatches Dataset Columns:")
print(df1.columns)


# ============================================================
# 4. MERGING MATCHES AND DELIVERIES DATA
# ============================================================

# matches.csv contains the match ID in the "id" column.
#
# deliveries.csv contains the match ID in the "match_id" column.
#
# We use these two columns to merge the DataFrames.
#
# Inner Join:
# Returns only records that have matching values
# in both DataFrames.

df_merged = pd.merge(
    df1,
    df,
    left_on="id",
    right_on="match_id",
    how="inner"
)

print("\nMerged DataFrame:")
print(df_merged.head())

print("\nDeliveries DataFrame Shape:")
print(df.shape)

print("\nMatches DataFrame Shape:")
print(df1.shape)

print("\nMerged DataFrame Shape:")
print(df_merged.shape)


# ============================================================
# 5. VERIFYING MATCHING RECORDS
# ============================================================

# Check whether every match ID in deliveries.csv
# has a corresponding ID in matches.csv.

print("\nMatch IDs Present In Matches But Missing In Deliveries:")

print(
    set(df1["id"]) - set(df["match_id"])
)


# Check whether every match ID in matches.csv
# has a corresponding ID in deliveries.csv.

print("\nMatch IDs Present In Deliveries But Missing In Matches:")

print(
    set(df["match_id"]) - set(df1["id"])
)


# Note:
# An empty set means no unmatched IDs were found
# in that direction.


