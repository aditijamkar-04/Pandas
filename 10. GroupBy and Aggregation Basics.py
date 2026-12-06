
"""
PANDAS - GROUPBY AND AGGREGATION BASICS

Topics:
1. GroupBy
2. Aggregation Functions
3. Grouping By One Column
4. Grouping By Multiple Columns
"""

import pandas as pd
import numpy as np


# ============================================================
# 1. UNDERSTANDING GROUPBY
# ============================================================

# GroupBy:
# It groups records based on similar values.
#
# Aggregation:
# We provide multiple rows as input
# and get a single summary value as output.
#
# GroupBy applies aggregation functions to each group.


# ============================================================
# 2. CREATING A DATAFRAME
# ============================================================

data = {
    "dept": ["IT", "CS", "IT", "CS", "ECE", "ECE"],
    "ename": ["abc", "pqr", "xyz", "uvw", "mnp", "mpk"],
    "salary": [10000, 10000, 20000, 15000, 20000, 10000],
    "gender": ["male", "female", "female", "male", "male", "female"]
}

df = pd.DataFrame(data)

print("\nEmployee DataFrame:")
print(df)


# ============================================================
# 3. DEPARTMENT-WISE AVERAGE SALARY
# ============================================================

# Get the average salary of each department.

dept_avg_salary = df.groupby("dept")["salary"].mean()

print("\nDepartment-Wise Average Salary:")
print(dept_avg_salary)

# SQL Equivalent:
# SELECT dept, AVG(salary)
# FROM employee
# GROUP BY dept;


# ============================================================
# 4. AVERAGE SALARY BASED ON DEPARTMENT AND GENDER
# ============================================================

# Group records using multiple columns:
# 1. Department
# 2. Gender

dept_gender_avg = df.groupby(
    ["dept", "gender"]
)["salary"].mean()

print("\nDepartment And Gender-Wise Average Salary:")
print(dept_gender_avg)


