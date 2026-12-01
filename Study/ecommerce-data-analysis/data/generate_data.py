"""
generate_data.py
-----------------
Creates a synthetic but realistic e-commerce sales dataset.
The data is deliberately messy (missing values, duplicates, inconsistent
casing, a few bad rows) so the analysis has genuine cleaning work to show.
"""

import numpy as np
import pandas as pd

np.random.seed(42)

N = 2200

categories = {
    "Electronics": (1500, 45000, 0.18),
    "Clothing": (300, 4500, 0.35),
    "Home & Kitchen": (400, 12000, 0.22),
    "Books": (150, 1200, 0.12),
    "Sports": (250, 8000, 0.20),
}

products = {
    "Electronics": ["Wireless Earbuds", "Smartwatch", "Bluetooth Speaker", "Laptop Stand", "Power Bank"],
    "Clothing": ["Cotton T-Shirt", "Denim Jacket", "Running Shoes", "Formal Shirt", "Hoodie"],
    "Home & Kitchen": ["Mixer Grinder", "Non-stick Pan Set", "Air Fryer", "Bed Sheet Set", "Table Lamp"],
    "Books": ["Fiction Novel", "Self-Help Book", "Cookbook", "Biography", "Textbook"],
    "Sports": ["Yoga Mat", "Dumbbell Set", "Cricket Bat", "Football", "Cycling Helmet"],
}

regions = ["North", "South", "East", "West"]
segments = ["Consumer", "Corporate", "Home Office"]
payment_methods = ["UPI", "Credit Card", "Debit Card", "Net Banking", "Cash on Delivery"]
statuses = ["Delivered", "Delivered", "Delivered", "Delivered", "Returned", "Cancelled"]

rows = []
dates = pd.date_range("2024-01-01", "2024-12-31", freq="D")

for i in range(N):
    cat = np.random.choice(list(categories.keys()), p=[0.28, 0.24, 0.22, 0.12, 0.14])
    low, high, margin = categories[cat]
    product = np.random.choice(products[cat])
    unit_price = round(np.random.uniform(low, high), 2)
    qty = int(np.random.choice([1, 1, 1, 2, 2, 3, 4], p=[0.35, 0.2, 0.15, 0.15, 0.07, 0.05, 0.03]))
    discount = round(np.random.choice([0, 0, 0.05, 0.10, 0.15, 0.20], p=[0.4, 0.2, 0.15, 0.12, 0.08, 0.05]), 2)
    order_date = np.random.choice(dates)
    region = np.random.choice(regions, p=[0.3, 0.25, 0.2, 0.25])
    segment = np.random.choice(segments, p=[0.55, 0.3, 0.15])
    payment = np.random.choice(payment_methods)
    status = np.random.choice(statuses)

    row = {
        "order_id": f"ORD{10000+i}",
        "order_date": order_date,
        "customer_id": f"CUST{np.random.randint(1000, 1400)}",
        "customer_segment": segment,
        "product_category": cat,
        "product_name": product,
        "quantity": qty,
        "unit_price": unit_price,
        "discount": discount,
        "region": region,
        "payment_method": payment,
        "order_status": status,
        "profit_margin": margin,
    }
    rows.append(row)

df = pd.DataFrame(rows)

# ---- Deliberately introduce messiness (so cleaning is a real, visible step) ----

# 1. Inconsistent category casing/spacing in some rows
messy_idx = np.random.choice(df.index, 60, replace=False)
df.loc[messy_idx, "product_category"] = df.loc[messy_idx, "product_category"].apply(
    lambda x: x.lower() if np.random.rand() > 0.5 else f" {x} "
)

# 2. Missing values in a few columns
for col, frac in [("discount", 0.03), ("payment_method", 0.02), ("region", 0.015)]:
    idx = np.random.choice(df.index, int(len(df) * frac), replace=False)
    df.loc[idx, col] = np.nan

# 3. A handful of duplicate rows
dupes = df.sample(25, random_state=1)
df = pd.concat([df, dupes], ignore_index=True)

# 4. A few invalid values (negative quantity / zero price) to catch in cleaning
bad_idx = np.random.choice(df.index, 10, replace=False)
df.loc[bad_idx[:5], "quantity"] = -1
df.loc[bad_idx[5:], "unit_price"] = 0

df = df.sample(frac=1, random_state=7).reset_index(drop=True)

import os

# Get the project directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Create CSV file path
file_path = os.path.join(BASE_DIR, "data", "ecommerce_sales_raw.csv")

# Save CSV
df.to_csv(file_path, index=False)

print("Dataset generated successfully!")
print("File saved at:", file_path)
print(f"Generated {len(df)} rows -> ecommerce_sales_raw.csv")
print(df.head())
