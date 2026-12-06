
"""
PANDAS - APPLY FUNCTION

Topics:
1. Understanding batsman_runs and total_runs
2. Creating a Custom Function
3. Using if-elif-else
4. Applying Functions Using apply()
5. Creating run_type Column
6. Finding Unique Run Types
"""

import pandas as pd


# ============================================================
# 1. LOADING DATASET
# ============================================================

df = pd.read_csv("../Datasets/deliveries.csv")


# ============================================================
# 2. UNDERSTANDING RUNS
# ============================================================

# batsman_runs:
# Runs scored by the batter from the delivery.
#
# total_runs:
# Total runs scored from the delivery, including extras.
#
# We use batsman_runs to identify boundaries.
# We use total_runs to identify dot deliveries.

print("\nUnique Total Runs:")
print(df["total_runs"].unique())


# ============================================================
# 3. CREATING A CUSTOM FUNCTION
# ============================================================

# Classify each delivery into:
# 1. Boundary
# 2. Dot
# 3. Other


def convert(row):

    if row["batsman_runs"] in [4, 6]:

        return "boundary"

    elif row["total_runs"] == 0:

        return "dot"

    else:

        return "other"


# ============================================================
# 4. APPLYING FUNCTION TO DATAFRAME
# ============================================================

# apply() with axis=1:
# Applies the function to each row of the DataFrame.

df["run_type"] = df.apply(convert, axis=1)


# ============================================================
# 5. DISPLAYING RUN TYPE COLUMN
# ============================================================

print("\nRun Type Column:")
print(df["run_type"])


# ============================================================
# 6. FINDING UNIQUE RUN TYPES
# ============================================================

print("\nUnique Run Types:")
print(df["run_type"].unique())


