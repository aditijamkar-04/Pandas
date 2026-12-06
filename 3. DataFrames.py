
# ============================================================
# VIEWING DATAFRAME RECORDS
# ============================================================
import pandas as pd

data = {
    "Name": ["Aditi", "Rahul", "Priya"],
    "Age": [21, 22, 20],
    "City": ["Pune", "Mumbai", "Nagpur"]
}

df = pd.DataFrame(data)
# head():
# Returns the first 5 rows by default.

print("\nFirst 5 Rows:")
print(df.head())

# First 2 rows.

print("\nFirst 2 Rows:")
print(df.head(2))

# First 3 rows.

print("\nFirst 3 Rows:")
print(df.head(3))

# First row.

print("\nFirst Row:")
print(df.head(1))

# tail():
# Returns the last 5 rows by default.

print("\nLast 5 Rows:")
print(df.tail())

# Last 2 rows.

print("\nLast 2 Rows:")
print(df.tail(2))

# sample():
# Returns random rows from the DataFrame.

print("\nOne Random Row:")
print(df.sample())

print("\nTwo Random Rows:")
print(df.sample(2))

# To return n random rows, define n first.

n = 3

print("\nThree Random Rows:")
print(df.sample(n))


# ============================================================
# 6. DATAFRAME INFORMATION
# ============================================================

# info():
# Displays information about the DataFrame, including:
# 1. Number of rows.
# 2. Column names.
# 3. Non-null values.
# 4. Data types.
# 5. Memory usage.

print("\nDataFrame Information:")
df.info()


# ============================================================
# 7. FILTERING DATAFRAME RECORDS
# ============================================================

# Filtering:
# We can retrieve rows based on a condition.
#
# Syntax:
# df[condition]

print("\nComplete DataFrame:")
print(df)

