
# ============================================================
# 2. CREATING A DATAFRAME USING A DICTIONARY
# ============================================================
import pandas as pd
# One way to create a DataFrame manually is by using
# a dictionary of lists.

data = {
    "date": [
        "1/1/2025",
        "1/2/2025",
        "1/3/2026",
        "1/4/2026",
        "1/5/2026"
    ],

    "city": [
        "pune",
        "nagpur",
        "mumbai",
        "bangalore",
        "chennai"
    ],

    "temp": [30, 32, 37, 40, 45],

    "windspeed": [10, 11, 12, 13, 14]
}

df = pd.DataFrame(data)

print("\nOriginal DataFrame:")
print(df)


# ============================================================
# 3. ACCESSING DATAFRAME COLUMNS
# ============================================================

# Accessing a single column.

print("\nDate Column:")
print(df["date"])

# Another way to access a single column.
# This works when the column name is a valid attribute name.

print("\nCity Column:")
print(df.city)

# Accessing multiple columns.

print("\nDate and City Columns:")
print(df[["date", "city"]])

print("\nDate, City and Temperature Columns:")
print(df[["date", "city", "temp"]])


# ============================================================
# 4. DATAFRAME PROPERTIES
# ============================================================

# ndim:
# Returns the number of dimensions.

print("\nNumber of Dimensions:")
print(df.ndim)

# shape:
# Returns the number of rows and columns.

print("\nDataFrame Shape:")
print(df.shape)

# Number of rows.

print("\nNumber of Rows:")
print(df.shape[0])

# Number of columns.

print("\nNumber of Columns:")
print(df.shape[1])

# columns:
# Returns all column names.

print("\nColumn Names:")
print(df.columns)

