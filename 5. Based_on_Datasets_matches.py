
# ============================================================
# 9. READING CSV FILES
# ============================================================
import pandas as pd
# Dataset path:
# ../Datasets/iris.csv
#
# CSV:
# CSV stands for Comma-Separated Values.
#
# It is a file format used to store tabular data.
#
# read_csv():
# Reads a CSV file and converts it into a DataFrame.

df1 = pd.read_csv("../Datasets/iris.csv")

print("\nIris Dataset:")
print(df1)


# ============================================================
# 10. IPL DATASET ANALYSIS
# ============================================================

# Loading the IPL matches dataset.
#
# Dataset path:
# ../Datasets/matches.csv

df = pd.read_csv("../Datasets/matches.csv")

print("\nIPL Dataset:")
print(df)


# ============================================================
# 11. BASIC DATASET INFORMATION
# ============================================================

# Number of rows and columns.

print("\nIPL Dataset Shape:")
print(df.shape)

# Column names.

print("\nIPL Dataset Columns:")
print(df.columns)


# ============================================================
# 12. IPL MATCH ANALYSIS
# ============================================================

# ------------------------------------------------------------
# 12.1 UNIQUE CITIES
# ------------------------------------------------------------

# unique():
# Returns the unique values present in a column.

print("\nUnique Cities:")
print(df["city"].unique())


# ------------------------------------------------------------
# 12.2 ALL MATCHES PLAYED IN MUMBAI
# ------------------------------------------------------------

print("\nMatches Played In Mumbai:")

print(
    df[df["city"] == "Mumbai"]
)


# ------------------------------------------------------------
# 12.3 TOTAL MATCHES PLAYED IN MUMBAI
# ------------------------------------------------------------

print("\nTotal Matches Played In Mumbai:")

print(
    df[df["city"] == "Mumbai"].shape[0]
)


# ------------------------------------------------------------
# 12.4 FUNCTION TO COUNT MATCHES PER CITY
# ------------------------------------------------------------

def total_matches_per_city(city):

    return df[df["city"] == city].shape[0]


print("\nTotal Matches Played In Kolkata:")

print(total_matches_per_city("Kolkata"))


# ------------------------------------------------------------
# 12.5 MATCHES WON BY MUMBAI INDIANS
# ------------------------------------------------------------

def matches_won_by_MI(winner):

    return df[df["winner"] == winner].shape[0]


print("\nMatches Won By Mumbai Indians:")

print(matches_won_by_MI("Mumbai Indians"))


# ============================================================
# 13. WINNING PERCENTAGE OF MUMBAI INDIANS
# ============================================================

# Winning Percentage:
#
# Winning Percentage =
# (Matches Won / Total Matches Played) * 100
#
# Total matches played by MI:
# MI should be present in either team1 or team2.

mi_matches = df[
    (df["team1"] == "Mumbai Indians") |
    (df["team2"] == "Mumbai Indians")
]

total_matches_MI = mi_matches.shape[0]

matches_won_by_MI_count = mi_matches[
    mi_matches["winner"] == "Mumbai Indians"
].shape[0]

if total_matches_MI > 0:

    winning_percentage = (
        matches_won_by_MI_count / total_matches_MI
    ) * 100

else:

    winning_percentage = 0


print("\nWinning Percentage Of Mumbai Indians:")

print(winning_percentage)


# ============================================================
# 14. MATCHES WHERE MI WON THE TOSS AND THE MATCH
# ============================================================

print("\nMatches Where MI Won The Toss And The Match:")

print(
    df[
        (df["toss_winner"] == "Mumbai Indians") &
        (df["winner"] == "Mumbai Indians")
    ].shape[0]
)


# ============================================================
# 15. MATCHES PLAYED IN MUMBAI AND WON BY MI
# ============================================================

print("\nMatches Played In Mumbai And Won By MI:")

print(
    df[
        (df["city"] == "Mumbai") &
        (df["winner"] == "Mumbai Indians")
    ].shape[0]
)


# ============================================================
# 16. MATCH TYPES
# ============================================================

print("\nUnique Match Types:")

print(df["match_type"].unique())


# ------------------------------------------------------------
# 16.1 FINALS WON BY MI
# ------------------------------------------------------------

finals_won_by_MI = df[
    (df["match_type"] == "Final") &
    (df["winner"] == "Mumbai Indians")
]

print("\nFinals Won By MI:")

print(finals_won_by_MI)

print("\nTotal Finals Won By MI:")

print(finals_won_by_MI.shape[0])


# ============================================================
# 17. MI WON THE TOSS BUT LOST THE MATCH
# ============================================================

print("\nMatches Where MI Won The Toss But Lost The Match:")

print(
    df[
        (df["toss_winner"] == "Mumbai Indians") &
        (df["winner"] != "Mumbai Indians")
    ].shape[0]
)


# ============================================================
# 18. MATCHES DECIDED BY D/L METHOD
# ============================================================

# D/L stands for Duckworth-Lewis method.
# It is used to calculate revised targets in certain
# rain-affected limited-overs matches.

print("\nMatches Decided By D/L Method:")

print(
    df[df["method"] == "D/L"].shape[0]
)


# ============================================================
# 19. PLAYER OF THE MATCH ANALYSIS
# ============================================================

# value_counts():
# Returns the frequency of each unique value.

print("\nPlayer Of The Match Counts:")

print(df["player_of_match"].value_counts())


# idxmax():
# Returns the index label of the maximum value.
#
# For value_counts(), it returns the player with
# the highest number of awards.

player_counts = df["player_of_match"].value_counts()

if not player_counts.empty:

    print("\nPlayer With Maximum Player Of The Match Awards:")

    print(player_counts.idxmax())

else:

    print("\nNo Player Of The Match Data Available.")


# ============================================================
# 20. RESULT MARGIN ANALYSIS
# ============================================================

print("\nUnique Result Margins:")

print(df["result_margin"].unique())


# ------------------------------------------------------------
# 20.1 MATCHES WHERE RESULT MARGIN IS GREATER THAN 100
# ------------------------------------------------------------

# Convert the column to numeric values.
# Invalid or missing values become NaN.

result_margin = pd.to_numeric(
    df["result_margin"],
    errors="coerce"
)

print("\nMatches Where Result Margin Is Greater Than 100:")

print(
    (result_margin > 100).sum()
)


# ============================================================
# 21. MATCHES WHERE TARGET RUNS ARE GREATER THAN 200
# ============================================================

target_runs = pd.to_numeric(
    df["target_runs"],
    errors="coerce"
)

print("\nMatches Where Target Runs Are Greater Than 200:")

print(
    (target_runs > 200).sum()
)


# ============================================================
# 22. WINNING PERCENTAGE OF MI IN SEASON 2016
# ============================================================

# First, filter the matches played in season 2016.
#
# Then, select only the matches in which MI participated.
#
# Finally, calculate the winning percentage.

season_2016 = df[
    df["season"].astype(str) == "2016"
]

matches_MI_2016 = season_2016[
    (season_2016["team1"] == "Mumbai Indians") |
    (season_2016["team2"] == "Mumbai Indians")
]

total_matches_MI_2016 = matches_MI_2016.shape[0]

matches_won_by_MI_2016 = matches_MI_2016[
    matches_MI_2016["winner"] == "Mumbai Indians"
].shape[0]

if total_matches_MI_2016 > 0:

    winning_percentage_2016 = (
        matches_won_by_MI_2016 / total_matches_MI_2016
    ) * 100

else:

    winning_percentage_2016 = 0


print("\nMI Winning Percentage In Season 2016:")

print(winning_percentage_2016)


# ============================================================
# 23. SUPER OVER ANALYSIS
# ============================================================

print("\nUnique Super Over Values:")

print(df["super_over"].unique())


# ------------------------------------------------------------
# 23.1 MATCHES WITHOUT A SUPER OVER
# ------------------------------------------------------------

print("\nMatches Without A Super Over:")

print(
    df[df["super_over"] == "N"].shape[0]
)


# ------------------------------------------------------------
# 23.2 MATCHES WITH A SUPER OVER
# ------------------------------------------------------------

print("\nMatches With A Super Over:")

print(
    df[df["super_over"] == "Y"].shape[0]
)


# ============================================================
# 24. MI WINNING PERCENTAGE AT HOME
# ============================================================

# Home matches:
# Matches played in Mumbai.
#
# We select only those home matches in which MI participated.

home_matches = df[
    df["city"] == "Mumbai"
]

mi_home_matches = home_matches[
    (home_matches["team1"] == "Mumbai Indians") |
    (home_matches["team2"] == "Mumbai Indians")
]

mi_home_wins = mi_home_matches[
    mi_home_matches["winner"] == "Mumbai Indians"
].shape[0]

total_mi_home_matches = mi_home_matches.shape[0]

if total_mi_home_matches > 0:

    home_winning_percentage = (
        mi_home_wins / total_mi_home_matches
    ) * 100

else:

    home_winning_percentage = 0


print("\nMI Winning Percentage At Home:")

print(home_winning_percentage)


# ============================================================
# 25. MI WINNING PERCENTAGE IN LEAGUE MATCHES
# ============================================================

# First, filter league matches.
# Then, select matches in which MI participated.

league_matches = df[
    df["match_type"] == "League"
]

mi_league_matches = league_matches[
    (league_matches["team1"] == "Mumbai Indians") |
    (league_matches["team2"] == "Mumbai Indians")
]

mi_league_wins = mi_league_matches[
    mi_league_matches["winner"] == "Mumbai Indians"
].shape[0]

total_mi_league_matches = mi_league_matches.shape[0]

if total_mi_league_matches > 0:

    league_winning_percentage = (
        mi_league_wins / total_mi_league_matches
    ) * 100

else:

    league_winning_percentage = 0


print("\nMI Winning Percentage In League Matches:")

print(league_winning_percentage)


# ============================================================
# 26. TOTAL LEAGUE MATCHES IN SEASON 2016
# ============================================================

print("\nTotal League Matches In Season 2016:")

print(
    df[
        (df["match_type"] == "League") &
        (df["season"].astype(str) == "2016")
    ].shape[0]
)


# ============================================================
# 27. MI LOST THE TOSS BUT WON THE MATCH
# ============================================================

# Select matches where MI participated.
# Then select matches where the toss was won by another team.
# Finally, count the matches won by MI.

mi_matches_lost_toss = mi_matches[
    mi_matches["toss_winner"] != "Mumbai Indians"
]

mi_wins_after_losing_toss = mi_matches_lost_toss[
    mi_matches_lost_toss["winner"] == "Mumbai Indians"
].shape[0]

total_mi_matches_lost_toss = mi_matches_lost_toss.shape[0]

if total_mi_matches_lost_toss > 0:

    percentage = (
        mi_wins_after_losing_toss /
        total_mi_matches_lost_toss
    ) * 100

else:

    percentage = 0


print("\nMI Winning Percentage After Losing The Toss:")

print(percentage)

