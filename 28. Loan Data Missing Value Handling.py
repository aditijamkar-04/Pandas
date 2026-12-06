
"""
PANDAS - LOAN DATA MISSING VALUE HANDLING
Date: 12th October 2026

Topics:
1. Education Missing Value Handling
2. Education Encoding
3. Self_Employed Missing Value Handling
4. Self_Employed Encoding
5. LoanAmount Mean Imputation
6. Loan_Amount_Term Forward Fill
7. Loan_Amount_Term Backward Fill
8. Credit_History Missing Value Handling
"""

import pandas as pd
import numpy as np


# 1. Loading Dataset
df = pd.read_csv("../Datasets/loan.csv")

# Removing Loan_ID
df.drop(columns=["Loan_ID"], inplace=True)


# 2. Education Inspection
print("\nUnique Education Values:")
print(df["Education"].unique())

print("\nEducation Value Counts:")
print(df["Education"].value_counts())


# 3. Handling Missing Education Values
df["Education"] = df["Education"].fillna("Graduate")

print("\nEducation After Filling:")
print(df["Education"].unique())


# 4. Education Encoding
df["Education"] = df["Education"].apply(
    lambda x: 1 if x == "Graduate" else 0
)

print("\nEncoded Education Values:")
print(df["Education"].unique())


# 5. Self Employed Inspection
print("\nUnique Self Employed Values:")
print(df["Self_Employed"].unique())

print("\nSelf Employed Value Counts:")
print(df["Self_Employed"].value_counts())


# 6. Handling Missing Self Employed Values
df["Self_Employed"] = df["Self_Employed"].fillna("No")

print("\nSelf Employed After Filling:")
print(df["Self_Employed"].unique())


# 7. Self Employed Encoding
df["Self_Employed"] = df["Self_Employed"].apply(
    lambda x: 1 if x == "No" else 0
)

print("\nEncoded Self Employed Values:")
print(df["Self_Employed"].unique())


# 8. Loan Amount Inspection
print("\nUnique Loan Amount Values:")
print(df["LoanAmount"].unique())

print("\nLoan Amount Value Counts:")
print(df["LoanAmount"].value_counts())

print("\nMissing Loan Amount Values:")
print(df["LoanAmount"].isnull().sum())


# 9. Filling Missing Loan Amount Values Using Mean
df["LoanAmount"] = df["LoanAmount"].fillna(
    np.mean(df["LoanAmount"])
)

print("\nMissing Loan Amount Values After Filling:")
print(df["LoanAmount"].isnull().sum())


# 10. Loan Amount Term Inspection
print("\nUnique Loan Amount Term Values:")
print(df["Loan_Amount_Term"].unique())

print("\nDataset Shape:")
print(df.shape)

print("\nLoan Amount Term:")
print(df["Loan_Amount_Term"])


# 11. Forward Fill
df["Loan_Amount_Term"] = df["Loan_Amount_Term"].ffill()

print("\nAfter Forward Fill:")
print(df["Loan_Amount_Term"])


# 12. Backward Fill
df["Loan_Amount_Term"] = df["Loan_Amount_Term"].bfill()

print("\nAfter Backward Fill:")
print(df["Loan_Amount_Term"].unique())


# 13. Credit History Inspection
print("\nUnique Credit History Values:")
print(df["Credit_History"].unique())

print("\nCredit History Value Counts:")
print(df["Credit_History"].value_counts())


# 14. Handling Missing Credit History Values
df["Credit_History"] = df["Credit_History"].fillna("1.0")

print("\nCredit History After Filling:")
print(df["Credit_History"].unique())


# Final Dataset
print("\nFinal Dataset Information:")
df.info()

print("\nFinal Dataset:")
print(df.head())
