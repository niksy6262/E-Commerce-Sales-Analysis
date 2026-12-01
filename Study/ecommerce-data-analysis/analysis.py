"""
E-Commerce Sales Data Analysis
================================
Author: Nikhil Dhananjay Yewale

Goal: Clean a raw e-commerce orders dataset, analyze revenue trends,
product performance, and regional sales patterns, and produce KPIs +
visualizations that would support business decisions.

Run: python3 analysis.py
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

pd.set_option("display.width", 120)
IMG_DIR = "images"

# ---------------------------------------------------------------
# 1. LOAD DATA
# ---------------------------------------------------------------
df = pd.read_csv("data/ecommerce_sales_raw.csv", parse_dates=["order_date"])
print("=" * 60)
print("STEP 1: RAW DATA OVERVIEW")
print("=" * 60)
print(f"Rows: {len(df)}, Columns: {len(df.columns)}")
print(df.info())
print("\nMissing values per column:\n", df.isna().sum()[df.isna().sum() > 0])
print(f"\nDuplicate rows: {df.duplicated().sum()}")

# ---------------------------------------------------------------
# 2. DATA CLEANING
# ---------------------------------------------------------------
print("\n" + "=" * 60)
print("STEP 2: DATA CLEANING")
print("=" * 60)

# 2a. Standardize text columns (strip whitespace, fix casing)
df["product_category"] = df["product_category"].str.strip().str.title()

# 2b. Drop exact duplicate rows
before = len(df)
df = df.drop_duplicates()
print(f"Removed {before - len(df)} duplicate rows")

# 2c. Fix invalid values: negative quantity, zero price
before = len(df)
df = df[(df["quantity"] > 0) & (df["unit_price"] > 0)]
print(f"Removed {before - len(df)} rows with invalid quantity/price")

# 2d. Handle missing values
df["discount"] = df["discount"].fillna(0)
df["region"] = df["region"].fillna("Unknown")
df["payment_method"] = df["payment_method"].fillna("Unknown")

print(f"\nRemaining missing values: {df.isna().sum().sum()}")
print(f"Clean dataset shape: {df.shape}")

# ---------------------------------------------------------------
# 3. FEATURE ENGINEERING
# ---------------------------------------------------------------
print("\n" + "=" * 60)
print("STEP 3: FEATURE ENGINEERING")
print("=" * 60)

df["sales"] = df["quantity"] * df["unit_price"] * (1 - df["discount"])
df["profit"] = df["sales"] * df["profit_margin"]
df["order_month"] = df["order_date"].dt.to_period("M").astype(str)

print("Added columns: sales, profit, order_month")
print(df[["sales", "profit"]].describe())

df.to_csv("data/ecommerce_sales_clean.csv", index=False)
print("\nSaved cleaned data -> data/ecommerce_sales_clean.csv")

# Only completed (Delivered) orders count toward revenue KPIs
delivered = df[df["order_status"] == "Delivered"]

# ---------------------------------------------------------------
# 4. KEY PERFORMANCE INDICATORS (KPIs)
# ---------------------------------------------------------------
print("\n" + "=" * 60)
print("STEP 4: KEY PERFORMANCE INDICATORS")
print("=" * 60)

total_revenue = delivered["sales"].sum()
total_profit = delivered["profit"].sum()
total_orders = df["order_id"].nunique()
avg_order_value = delivered["sales"].mean()
return_rate = (df["order_status"] == "Returned").mean() * 100
cancel_rate = (df["order_status"] == "Cancelled").mean() * 100

print(f"Total Revenue (Delivered):  ₹{total_revenue:,.2f}")
print(f"Total Profit (Delivered):   ₹{total_profit:,.2f}")
print(f"Total Orders:                {total_orders:,}")
print(f"Average Order Value:         ₹{avg_order_value:,.2f}")
print(f"Return Rate:                  {return_rate:.2f}%")
print(f"Cancellation Rate:            {cancel_rate:.2f}%")

# ---------------------------------------------------------------
# 5. ANALYSIS + VISUALIZATIONS
# ---------------------------------------------------------------
plt.style.use("seaborn-v0_8-whitegrid")

# 5a. Monthly revenue trend
monthly = delivered.groupby("order_month")["sales"].sum().sort_index()
plt.figure(figsize=(9, 5))
plt.plot(monthly.index, monthly.values, marker="o", color="#2563eb", linewidth=2)
plt.title("Monthly Revenue Trend (2024)", fontsize=13, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Revenue (Rs)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(f"{IMG_DIR}/monthly_revenue_trend.png", dpi=120)
plt.close()

# 5b. Revenue by category
cat_rev = delivered.groupby("product_category")["sales"].sum().sort_values(ascending=False)
plt.figure(figsize=(8, 5))
cat_rev.plot(kind="bar", color="#059669")
plt.title("Revenue by Product Category", fontsize=13, fontweight="bold")
plt.ylabel("Revenue (Rs)")
plt.xlabel("")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig(f"{IMG_DIR}/revenue_by_category.png", dpi=120)
plt.close()

# 5c. Revenue by region
region_rev = delivered.groupby("region")["sales"].sum().sort_values(ascending=False)
plt.figure(figsize=(7, 5))
region_rev.plot(kind="bar", color="#d97706")
plt.title("Revenue by Region", fontsize=13, fontweight="bold")
plt.ylabel("Revenue (Rs)")
plt.xlabel("")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(f"{IMG_DIR}/revenue_by_region.png", dpi=120)
plt.close()

# 5d. Customer segment share of revenue
seg_rev = delivered.groupby("customer_segment")["sales"].sum()
plt.figure(figsize=(6, 6))
plt.pie(seg_rev.values, labels=seg_rev.index, autopct="%1.1f%%",
        colors=["#2563eb", "#059669", "#d97706"], startangle=90)
plt.title("Revenue Share by Customer Segment", fontsize=13, fontweight="bold")
plt.tight_layout()
plt.savefig(f"{IMG_DIR}/segment_share.png", dpi=120)
plt.close()

# 5e. Top 10 products by revenue
top_products = delivered.groupby("product_name")["sales"].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(9, 5))
top_products.sort_values().plot(kind="barh", color="#7c3aed")
plt.title("Top 10 Products by Revenue", fontsize=13, fontweight="bold")
plt.xlabel("Revenue (Rs)")
plt.tight_layout()
plt.savefig(f"{IMG_DIR}/top_products.png", dpi=120)
plt.close()

print("\nSaved 5 charts to /images")

# ---------------------------------------------------------------
# 6. TEXT SUMMARY OF KEY INSIGHTS
# ---------------------------------------------------------------
print("\n" + "=" * 60)
print("STEP 6: KEY INSIGHTS")
print("=" * 60)
best_month = monthly.idxmax()
best_cat = cat_rev.idxmax()
best_region = region_rev.idxmax()
print(f"- Best performing month: {best_month} (₹{monthly.max():,.0f} revenue)")
print(f"- Top category: {best_cat} (₹{cat_rev.max():,.0f}, {cat_rev.max()/total_revenue*100:.1f}% of total)")
print(f"- Top region: {best_region} (₹{region_rev.max():,.0f})")
print(f"- Top product: {top_products.idxmax()} (₹{top_products.max():,.0f})")
print(f"- Return rate of {return_rate:.1f}% flagged for follow-up on quality/fit issues")
