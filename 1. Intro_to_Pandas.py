
"""
PANDAS - 1

Topics:
1. Introduction to Pandas
2. Series and DataFrame
3. Creating a DataFrame Using a Dictionary
4. Accessing Rows and Columns
5. DataFrame Properties
6. Filtering Records
7. Statistical Operations
8. Reading CSV Files
9. IPL Dataset Analysis
"""

import pandas as pd


# ============================================================
# INTRODUCTION TO PANDAS
# ============================================================

# Pandas is a core Python library used for:
# 1. Data manipulation.
# 2. Data cleaning.
# 3. Data preprocessing.
# 4. Exploratory Data Analysis (EDA).
#
# Data manipulation:
# Performing operations on the data present in datasets.
#
# Examples:
# Filtering, aggregation, removing records, adding columns, etc.
#
# Data cleaning:
# Identifying and correcting problems in data.
#
# Data can be collected from:
# 1. Repositories such as Kaggle.
# 2. Experiments.
# 3. Databases.
# 4. Data warehouses.
# 5. Cloud storage.
# 6. Distributed storage.
# 7. Websites.
#
# Common data problems:
# 1. Data is not in a proper structure.
# 2. Duplicate records.
# 3. Outliers.
# 4. Missing values.
# 5. Incorrect data types.
#
# Data preprocessing:
# Preparing and transforming data before using it
# for analysis or machine learning.
#
# Pandas provides two main data structures:
# 1. Series.
# 2. DataFrame.
#
# Dataset:
# A tabular structure containing rows and columns.
#
# Row    -> Record / Observation.
# Column -> Attribute / Feature.
#
# Series:
# A one-dimensional labelled data structure.
#
# DataFrame:
# A two-dimensional labelled data structure
# containing rows and columns.
#
# Syntax:
#
# import pandas as pd
#
# import -> Python keyword.
# pandas -> Library name.
# pd     -> Alias used for Pandas.

