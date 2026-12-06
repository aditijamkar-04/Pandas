import pandas as pd

data = {
    "Name": ["Aditi", "Rahul", "Priya"],
    "Age": [21, 22, 20],
    "City": ["Pune", "Mumbai", "Nagpur"]
}

df = pd.DataFrame(data)
# ------------------------------------------------------------
# RECORD WITH MAXIMUM TEMPERATURE
# ------------------------------------------------------------

print("\nRecord With Maximum Temperature:")

print(
    df[df["temp"] == df["temp"].max()]
)

# Maximum temperature.

print("\nMaximum Temperature:")
print(df["temp"].max())


# ------------------------------------------------------------
# 7.2 RECORD WITH MINIMUM TEMPERATURE
# ------------------------------------------------------------

print("\nRecord With Minimum Temperature:")

print(
    df[df["temp"] == df["temp"].min()]
)


# ------------------------------------------------------------
# 7.3 TEMPERATURE GREATER THAN 30
# ------------------------------------------------------------

print("\nRecords Where Temperature Is Greater Than 30:")

print(df[df["temp"] > 30])


# ------------------------------------------------------------
# 7.4 TEMPERATURE GREATER THAN 30 AND WINDSPEED GREATER THAN 10
# ------------------------------------------------------------

print("\nTemperature > 30 And Windspeed > 10:")

print(
    df[
        (df["temp"] > 30) &
        (df["windspeed"] > 10)
    ]
)


# ============================================================
# 8. STATISTICAL OPERATIONS
# ============================================================

# mean():
# Calculates the average value.

print("\nAverage Temperature:")
print(df["temp"].mean())


# ------------------------------------------------------------
# 8.1 TEMPERATURE GREATER THAN AVERAGE TEMPERATURE
# ------------------------------------------------------------

print("\nRecords Where Temperature Is Greater Than Average:")

print(
    df[df["temp"] > df["temp"].mean()]
)


# ------------------------------------------------------------
# 8.2 TEMPERATURE AND WINDSPEED GREATER THAN THEIR AVERAGES
# ------------------------------------------------------------

print("\nTemperature And Windspeed Greater Than Their Averages:")

print(
    df[
        (df["temp"] > df["temp"].mean()) &
        (df["windspeed"] > df["windspeed"].mean())
    ]
)

