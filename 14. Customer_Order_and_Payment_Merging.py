
"""
PANDAS - CUSTOMER, ORDER AND PAYMENT MERGING

Topics:
1. Merge Customers and Orders
2. Add Customer Names to Orders
3. Merge Orders and Payments
4. Merge Customers, Orders and Payments
"""

import numpy as np
import pandas as pd


# --------------------------------------------------
# 1. LOAD DATASETS
# --------------------------------------------------

customers = pd.read_csv("../Datasets/customers.csv")

orders = pd.read_csv("../Datasets/orders.csv")

payments = pd.read_csv("../Datasets/payments.csv")


# --------------------------------------------------
# 2. MERGE CUSTOMERS AND ORDERS
# --------------------------------------------------

# Merge customers and orders using customer_id.
# Display customer_id, customer name, order_id and order_date.

merge_res = pd.merge(
    customers,
    orders,
    on="customer_id",
    how="inner"
)

result = merge_res[
    ["customer_id", "name", "order_id", "order_date"]
]

print("\nCustomer Details with Orders:")
print(result)


# --------------------------------------------------
# 3. ADD CUSTOMER NAMES TO EVERY ORDER
# --------------------------------------------------

# Select customer_id and name from customers.

new1 = customers[["customer_id", "name"]]

# Merge customer names into the orders DataFrame.

res = pd.merge(
    orders,
    new1,
    on="customer_id",
    how="inner"
)

print("\nOrders with Customer Names:")
print(res)


# --------------------------------------------------
# 4. MERGE ORDERS AND PAYMENTS
# --------------------------------------------------

# Display order details along with payment method,
# payment amount and payment status.

merge_res = pd.merge(
    orders,
    payments,
    on="order_id",
    how="inner"
)

print("\nOrders with Payment Details:")
print(merge_res)


# --------------------------------------------------
# 5. MERGE CUSTOMERS, ORDERS AND PAYMENTS
# --------------------------------------------------

# Select required columns from each DataFrame.

new1 = customers[["customer_id", "name"]]

new2 = orders[["customer_id", "order_id"]]

new3 = payments[
    ["order_id", "payment_method", "amount"]
]

# First merge customers and orders.

res1 = pd.merge(
    new1,
    new2,
    on="customer_id",
    how="inner"
)

# Then merge the result with payments.

result = pd.merge(
    res1,
    new3,
    on="order_id",
    how="inner"
)

print("\nCustomer, Order and Payment Details:")
print(result)
