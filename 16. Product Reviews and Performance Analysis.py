
"""
PANDAS - PRODUCT REVIEWS AND PERFORMANCE ANALYSIS

Topics:
1. Average Rating for Every Product
2. Merge Products, Order Items and Reviews
3. Total Quantity Sold by Product
4. Total Revenue by Product
5. Average Rating by Product
6. Final Product Performance DataFrame
"""

import numpy as np
import pandas as pd


# --------------------------------------------------
# 1. LOAD DATASETS
# --------------------------------------------------

products = pd.read_csv("../Datasets/products.csv")

order_items = pd.read_csv("../Datasets/order_items.csv")

reviews = pd.read_csv("../Datasets/reviews.csv")


# --------------------------------------------------
# 2. AVERAGE RATING FOR EVERY PRODUCT
# --------------------------------------------------

# Merge reviews with products.

res = pd.merge(
    reviews,
    products[["product_id", "product_name"]],
    on="product_id",
    how="inner"
)

# Calculate average rating for every product.

average_rating = (
    res.groupby(["product_id", "product_name"])["rating"]
    .mean()
    .reset_index()
)

print("\nAverage Rating for Every Product:")
print(average_rating)


# --------------------------------------------------
# 3. MERGE PRODUCTS, ORDER ITEMS AND REVIEWS
# --------------------------------------------------

# Select required columns.

new1 = products[
    ["product_id", "product_name", "category"]
]

new2 = order_items[
    ["product_id", "quantity", "total_price"]
]

new3 = reviews[
    ["product_id", "rating"]
]

# Merge products and order_items.

res1 = pd.merge(
    new1,
    new2,
    on="product_id",
    how="inner"
)

# Merge the result with reviews.

res2 = pd.merge(
    res1,
    new3,
    on="product_id",
    how="inner"
)

print("\nMerged Product, Order and Review Data:")
print(res2)


# --------------------------------------------------
# 4. TOTAL QUANTITY SOLD BY PRODUCT
# --------------------------------------------------

quantity_sold = (
    order_items.groupby("product_id")["quantity"]
    .sum()
    .reset_index()
)

print("\nTotal Quantity Sold:")
print(quantity_sold)


# --------------------------------------------------
# 5. TOTAL REVENUE BY PRODUCT
# --------------------------------------------------

total_revenue = (
    order_items.groupby("product_id")["total_price"]
    .sum()
    .reset_index()
)

print("\nTotal Revenue:")
print(total_revenue)


# --------------------------------------------------
# 6. AVERAGE RATING BY PRODUCT
# --------------------------------------------------

product_rating = (
    reviews.groupby("product_id")["rating"]
    .mean()
    .reset_index()
)

print("\nAverage Product Rating:")
print(product_rating)


# --------------------------------------------------
# 7. FINAL PRODUCT PERFORMANCE DATAFRAME
# --------------------------------------------------

# Merge quantity sold and total revenue.

ans = pd.merge(
    quantity_sold,
    total_revenue,
    on="product_id",
    how="inner"
)

# Merge the result with average ratings.

ans2 = pd.merge(
    ans,
    product_rating,
    on="product_id",
    how="left"
)

# Add product name and category.

ans3 = pd.merge(
    products[["product_id", "product_name", "category"]],
    ans2,
    on="product_id",
    how="left"
)

# Select and arrange the required columns.

final_result = ans3[
    [
        "product_name",
        "category",
        "quantity",
        "total_price",
        "rating"
    ]
]

# Rename columns for better readability.

final_result = final_result.rename(
    columns={
        "quantity": "total_quantity_sold",
        "total_price": "total_revenue",
        "rating": "average_rating"
    }
)

print("\nFinal Product Performance DataFrame:")
print(final_result)
