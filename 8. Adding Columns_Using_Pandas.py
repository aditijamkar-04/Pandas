
"""
PANDAS - ADDING NEW COLUMNS

Topics:
1. Adding is_final Column
2. Using lambda Function
3. Using apply()
4. Using value_counts()
5. Adding matchup Column
6. Combining Two Columns
"""

import pandas as pd


# ============================================================
# 1. LOADING DATASETS
# ============================================================

df = pd.read_csv("../Datasets/deliveries.csv")

df1 = pd.read_csv("../Datasets/matches.csv")


# ============================================================
# 2. ADDING A NEW COLUMN: IS_FINAL
# ============================================================

# Create a new column named is_final.
#
# If match_type is "Final", assign 1.
# Otherwise, assign 0.
#
# apply():
# Applies a function to each value in a Series.

df1["is_final"] = df1["match_type"].apply(
    lambda x: 1 if x == "Final" else 0
)

print("\nIs Final Column:")
print(df1["is_final"])


# ============================================================
# 3. COUNTING FINAL AND NON-FINAL MATCHES
# ============================================================

# value_counts():
# Counts the number of occurrences of each unique value.

print("\nFinal And Non-Final Match Counts:")
print(df1["is_final"].value_counts())


# ============================================================
# 4. ADDING A MATCHUP COLUMN
# ============================================================

# Combine batter and bowler names into one column.
#
# Example:
# Batter: V Kohli
# Bowler: JJ Bumrah
#
# Matchup: V Kohli vs JJ Bumrah

df["matchup"] = (
    df["batter"].astype(str) +
    " vs " +
    df["bowler"].astype(str)
)

print("\nBatter And Bowler Matchup:")
print(df["matchup"])

