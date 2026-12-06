
"""
PANDAS - FILTERING MERGED DATAFRAMES

Topics:
1. Extracting Deliveries From IPL 2016
2. Deliveries From Matches Played In Mumbai
3. Deliveries From Matches Won By Mumbai Indians
4. Total Runs Scored In IPL Finals
5. Deliveries From D/L Matches
6. Toss Winner Also Won The Match
7. Wickets At Eden Gardens
8. Super Over Matches
9. Toss Decision Was Field
10. Matches That Ended In A Tie
11. Bumrah Deliveries In Matches Lost By MI
"""

import pandas as pd


# ============================================================
# 1. LOADING DATASETS
# ============================================================

df = pd.read_csv("../Datasets/deliveries.csv")

df1 = pd.read_csv("../Datasets/matches.csv")


# ============================================================
# 2. DELIVERIES FROM IPL 2016
# ============================================================

# Select match ID and season from matches DataFrame.

new = df1[["id", "season"]]

# Merge with deliveries DataFrame.

ans = pd.merge(
    new,
    df,
    left_on="id",
    right_on="match_id",
    how="inner"
)

# Filter deliveries from the 2016 season.

del_2016 = ans[
    ans["season"].astype(str) == "2016"
]

print("\nDeliveries From IPL 2016:")
print(del_2016)


# ============================================================
# 3. DELIVERIES FROM MATCHES PLAYED IN MUMBAI
# ============================================================

# Select match ID and city.

new = df1[["id", "city"]]

ans = pd.merge(
    new,
    df,
    left_on="id",
    right_on="match_id",
    how="inner"
)

# Filter Mumbai matches.

mumbai_del = ans[
    ans["city"] == "Mumbai"
]

print("\nDeliveries From Matches Played In Mumbai:")
print(mumbai_del)


# ============================================================
# 4. DELIVERIES FROM MATCHES WON BY MUMBAI INDIANS
# ============================================================

# Select match ID and winner.

new = df1[["id", "winner"]]

ans = pd.merge(
    new,
    df,
    left_on="id",
    right_on="match_id",
    how="inner"
)

won_by_mi = ans[
    ans["winner"] == "Mumbai Indians"
]

print("\nDeliveries From Matches Won By Mumbai Indians:")
print(won_by_mi)


# ============================================================
# 5. TOTAL RUNS SCORED IN FINALS ACROSS ALL SEASONS
# ============================================================

# Select required columns from both DataFrames.

new1 = df1[["id", "match_type"]]

new2 = df[["match_id", "total_runs"]]

# Merge the DataFrames.

ans = pd.merge(
    new1,
    new2,
    left_on="id",
    right_on="match_id",
    how="inner"
)

# Filter final matches.

final_matches = ans[
    ans["match_type"] == "Final"
]

# Calculate total runs scored in all final matches.

final_matches_runs = final_matches["total_runs"].sum()

print("\nTotal Runs Scored In IPL Finals:")
print(final_matches_runs)


# ============================================================
# 6. DELIVERIES FROM MATCHES DECIDED BY D/L METHOD
# ============================================================

# D/L stands for Duckworth-Lewis method.
# It is used to calculate revised targets in certain
# rain-affected limited-overs matches.

new1 = df1[["id", "method"]]

ans = pd.merge(
    new1,
    df,
    left_on="id",
    right_on="match_id",
    how="inner"
)

DL_del = ans[
    ans["method"] == "D/L"
]

print("\nDeliveries From Matches Decided By D/L Method:")
print(DL_del)


# ============================================================
# 7. DELIVERIES WHERE TOSS WINNER ALSO WON THE MATCH
# ============================================================

print("\nUnique Toss Winners:")
print(df1["toss_winner"].unique())

new1 = df1[["id", "winner", "toss_winner"]]

ans = pd.merge(
    new1,
    df,
    left_on="id",
    right_on="match_id",
    how="inner"
)

res = ans[
    ans["toss_winner"] == ans["winner"]
]

print("\nDeliveries From Matches Where Toss Winner Won The Match:")
print(res)


# ============================================================
# 8. WICKETS TAKEN IN MATCHES PLAYED AT EDEN GARDENS
# ============================================================

new1 = df1[["id", "venue"]]

ans = pd.merge(
    new1,
    df,
    left_on="id",
    right_on="match_id",
    how="inner"
)

# Filter deliveries from Eden Gardens.

eden_deliveries = ans[
    ans["venue"] == "Eden Gardens"
]

# Select only deliveries where a wicket was taken.

wickets_eden = eden_deliveries[
    eden_deliveries["is_wicket"] == 1
]

print("\nWickets Taken At Eden Gardens:")
print(wickets_eden)


# ============================================================
# 9. DELIVERIES FROM SUPER OVER MATCHES
# ============================================================

print("\nUnique Super Over Values:")
print(df1["super_over"].unique())

new1 = df1[["id", "super_over"]]

ans = pd.merge(
    new1,
    df,
    left_on="id",
    right_on="match_id",
    how="inner"
)

res = ans[
    ans["super_over"] == "Y"
]

print("\nDeliveries From Super Over Matches:")
print(res)


# ============================================================
# 10. FIRST 10 DELIVERIES FROM MATCHES WHERE TOSS DECISION
# WAS FIELD
# ============================================================

print("\nUnique Toss Decisions:")
print(df1["toss_decision"].unique())

new1 = df1[["id", "toss_decision"]]

ans = pd.merge(
    new1,
    df,
    left_on="id",
    right_on="match_id",
    how="inner"
)

res = ans[
    ans["toss_decision"] == "field"
]

print("\nFirst 10 Deliveries From Matches Where Toss Decision Was Field:")
print(res.head(10))


# ============================================================
# 11. DELIVERIES FROM MATCHES THAT ENDED IN A TIE
# ============================================================

print("\nUnique Match Results:")
print(df1["result"].unique())

new1 = df1[["id", "result"]]

ans = pd.merge(
    new1,
    df,
    left_on="id",
    right_on="match_id",
    how="inner"
)

res = ans[
    ans["result"] == "tie"
]

print("\nDeliveries From Matches That Ended In A Tie:")
print(res)


# ============================================================
# 12. DELIVERIES BOWLED BY BUMRAH IN MATCHES LOST BY MI
# ============================================================

print("\nUnique Winners:")
print(df1["winner"].unique())

print("\nUnique Bowlers:")
print(df["bowler"].unique())

# First, select required match information.

new1 = df1[
    ["id", "team1", "team2", "winner"]
]

# Merge with deliveries.

ans = pd.merge(
    new1,
    df,
    left_on="id",
    right_on="match_id",
    how="inner"
)

# Select matches in which Mumbai Indians participated
# and lost the match.

matches_lost_mi = ans[
    (
        (ans["team1"] == "Mumbai Indians") |
        (ans["team2"] == "Mumbai Indians")
    ) &
    (ans["winner"] != "Mumbai Indians") &
    (ans["winner"].notna())
]

# Select deliveries bowled by Jasprit Bumrah.

bumrah_del = matches_lost_mi[
    matches_lost_mi["bowler"] == "JJ Bumrah"
]

print("\nBumrah Deliveries In Matches Lost By MI:")
print(bumrah_del)


