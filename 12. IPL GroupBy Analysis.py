
"""
PANDAS - IPL GROUPBY ANALYSIS

Topics:
1. Total Runs by Season and Batting Team
2. Total Wickets by Season and Bowler
3. Number of Matches Played in Each City
"""

import pandas as pd
import numpy as np


# --------------------------------------------------
# 1. LOAD DATASETS
# --------------------------------------------------

df1 = pd.read_csv("../Datasets/matches.csv")
df2 = pd.read_csv("../Datasets/deliveries.csv")


# --------------------------------------------------
# 2. TOTAL RUNS BY SEASON AND BATTING TEAM
# --------------------------------------------------

# Select required columns from matches and deliveries.

new1 = df1[["id", "season"]]

new2 = df2[["match_id", "batting_team", "total_runs"]]

# Merge both DataFrames.

result = pd.merge(
    new1,
    new2,
    left_on="id",
    right_on="match_id",
    how="inner"
)

# Calculate total runs for each team in each season.

total_runs = result.groupby(
    ["season", "batting_team"]
)["total_runs"].sum()

print("\nTotal Runs by Season and Batting Team:")
print(total_runs)

# Convert the result into a DataFrame.

total_runs_df = total_runs.reset_index()

print("\nTotal Runs DataFrame:")
print(total_runs_df)


# --------------------------------------------------
# 3. TOTAL WICKETS BY SEASON AND BOWLER
# --------------------------------------------------

new1 = df1[["id", "season"]]

new2 = df2[["match_id", "is_wicket", "bowler"]]

# Merge both DataFrames.

res = pd.merge(
    new1,
    new2,
    left_on="id",
    right_on="match_id",
    how="inner"
)

# Calculate total recorded dismissals for each bowler
# in each season using the is_wicket column.

total_wickets = res.groupby(
    ["season", "bowler"]
)["is_wicket"].sum()

print("\nTotal Wickets by Season and Bowler:")
print(total_wickets)


# --------------------------------------------------
# 4. NUMBER OF MATCHES PLAYED IN EACH CITY
# --------------------------------------------------

city_matches = df1["city"].value_counts()

print("\nNumber of Matches Played in Each City:")
print(city_matches)
