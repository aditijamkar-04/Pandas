
"""
PANDAS - DATA CLEANING AND FEATURE ENGINEERING

Topics:
1. Creating a Powerplay Column
2. Cumulative Wickets
3. Handling Missing Values
4. Creating an Innings Type Column
5. Match Label (Practice Task)
"""

import pandas as pd
import numpy as np


# --------------------------------------------------
# 1. LOAD DATASETS
# --------------------------------------------------

df1 = pd.read_csv("../Datasets/matches.csv")
df2 = pd.read_csv("../Datasets/deliveries.csv")


# --------------------------------------------------
# 2. CREATING POWERPLAY BALL COLUMN
# --------------------------------------------------

# In the dataset, overs are numbered from 0.
# Overs 0 to 5 represent the first six overs.

df2["powerplay_ball"] = df2["over"].apply(
    lambda x: 1 if x <= 5 else 0
)

print("\nPowerplay Ball:")
print(df2[["over", "powerplay_ball"]].head(10))


# --------------------------------------------------
# 3. CALCULATING CUMULATIVE WICKETS
# --------------------------------------------------

# Calculate cumulative wickets for each match
# and batting team.

df2["cumulative_wickets"] = (
    df2.groupby(["match_id", "batting_team"])["is_wicket"]
    .cumsum()
)

print("\nCumulative Wickets:")
print(
    df2[
        [
            "match_id",
            "batting_team",
            "is_wicket",
            "cumulative_wickets"
        ]
    ].head(10)
)


# --------------------------------------------------
# 4. HANDLING MISSING VALUES
# --------------------------------------------------

# Replace missing dismissal_kind values with "not out".

df2["dismissal_kind"] = df2["dismissal_kind"].fillna("not out")

print("\nDismissal Kind:")
print(df2["dismissal_kind"].head(10))


# --------------------------------------------------
# 5. CREATING INNING TYPE COLUMN
# --------------------------------------------------

def inning_type(innings):

    if innings in [1, 2, 3]:
        return "first innings"

    else:
        return "second innings"


df2["inning_type"] = df2["inning"].apply(inning_type)

print("\nInning Type:")
print(df2[["inning", "inning_type"]].head(10))


# --------------------------------------------------
# 6. MATCH LABEL - PRACTICE TASK
# --------------------------------------------------

# Original class note:
# Add a column named match_label by combining
# season and city name.
#
# TODO: Complete this exercise.
