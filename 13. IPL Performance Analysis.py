
"""
PANDAS - IPL PERFORMANCE ANALYSIS

Topics:
1. Over-Wise Average Runs by Each Team in 2017
2. Top 5 Batsmen in IPL Finals
3. Best Bowler Economy Rate in Each Season
"""

import pandas as pd
import numpy as np


# --------------------------------------------------
# 1. LOAD DATASETS
# --------------------------------------------------

df1 = pd.read_csv("../Datasets/matches.csv")
df2 = pd.read_csv("../Datasets/deliveries.csv")


# --------------------------------------------------
# 2. OVER-WISE AVERAGE RUNS BY EACH TEAM IN 2017
# --------------------------------------------------

new1 = df1[["id", "season"]]

new2 = df2[
    ["match_id", "over", "batting_team", "total_runs"]
]

# Merge both DataFrames.

res = pd.merge(
    new1,
    new2,
    left_on="id",
    right_on="match_id",
    how="inner"
)

# Filter records for the 2017 season.

season_2017 = res[res["season"].astype(str) == "2017"]

# Calculate average runs for each team in each over.

average_runs = season_2017.groupby(
    ["batting_team", "over"]
)["total_runs"].mean().reset_index()

print("\nOver-Wise Average Runs by Each Team in 2017:")
print(average_runs)


# --------------------------------------------------
# 3. TOP 5 BATSMEN IN IPL FINALS
# --------------------------------------------------

new1 = df1[["id", "match_type"]]

new2 = df2[["match_id", "batter", "batsman_runs"]]

# Merge both DataFrames.

res = pd.merge(
    new1,
    new2,
    left_on="id",
    right_on="match_id",
    how="inner"
)

# Select only final matches.

final_matches = res[res["match_type"] == "Final"]

# Calculate total runs scored by each batsman.

top_batsmen = (
    final_matches.groupby("batter")["batsman_runs"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print("\nTop 5 Batsmen in IPL Finals:")
print(top_batsmen)


# --------------------------------------------------
# 4. BEST BOWLER ECONOMY RATE IN EACH SEASON
# --------------------------------------------------

new1 = df1[["id", "season"]]

new2 = df2[
    ["match_id", "bowler", "over", "total_runs"]
]

# Merge both DataFrames.

res = pd.merge(
    new1,
    new2,
    left_on="id",
    right_on="match_id",
    how="inner"
)

# Demonstrate average runs conceded per delivery.

average_runs = res.groupby(
    ["season", "bowler"]
)["total_runs"].mean().sort_values(ascending=False)

print("\nAverage Runs by Season and Bowler:")
print(average_runs)

# Calculate simplified economy rate.
# Formula used in the original class exercise:
# Economy Rate = Total Runs * 6 / Number of Deliveries

economy = (
    res.groupby(["season", "bowler"])["total_runs"]
    .agg(["sum", "count"])
    .reset_index()
)

economy["economy_rate"] = (
    economy["sum"] * 6 / economy["count"]
)

# Find the bowler with the lowest economy rate in each season.

best_economy = economy.loc[
    economy.groupby("season")["economy_rate"].idxmin()
]

print("\nBest Bowler Economy Rate in Each Season:")

print(
    best_economy[
        ["season", "bowler", "economy_rate"]
    ]
)
