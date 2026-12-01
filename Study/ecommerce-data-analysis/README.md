# E-Commerce Sales Data Analysis

Analysis of a year of e-commerce order data to uncover revenue trends, top-performing products/categories, regional sales patterns, and customer behavior — using Python for data cleaning/EDA and SQL for business-question queries.

## Problem statement
An e-commerce business wants to understand: Which products and categories drive the most revenue? Which regions and customer segments matter most? Is revenue trending up or down? Where are returns concentrated? This project answers those questions from raw order-level data.

## Tools & tech
- **Python**: Pandas, NumPy, Matplotlib
- **SQL**: SQLite (business-question queries)
- **Data**: 2,225 synthetic e-commerce order records (Jan–Dec 2024) — includes realistic messiness (missing values, duplicates, inconsistent formatting, invalid rows) to require genuine cleaning

## Project structure
```
ecommerce-data-analysis/
├── data/
│   ├── generate_data.py          # creates the raw dataset
│   ├── ecommerce_sales_raw.csv   # raw (messy) data
│   └── ecommerce_sales_clean.csv # cleaned data (output of analysis.py)
├── notebook/
│   └── ecommerce_analysis.ipynb  # full walkthrough notebook (cleaning → EDA → charts → insights)
├── images/                       # saved chart outputs
├── analysis.py                   # end-to-end script: clean, engineer features, compute KPIs, generate charts
├── sql_analysis.py               # loads clean data into SQLite, runs SQL business queries
└── README.md
```

## What the analysis does
1. **Data cleaning** — standardized inconsistent category text, removed 25 duplicate rows, removed 10 invalid rows (negative quantity / zero price), filled missing `discount`/`region`/`payment_method` values.
2. **Feature engineering** — computed `sales` (quantity × price × (1 − discount)) and `profit` (sales × category margin) per order line.
3. **KPIs** — total revenue, total profit, average order value, return rate, cancellation rate.
4. **Visual analysis** — monthly revenue trend, revenue by category, revenue by region, revenue share by customer segment, top 10 products.
5. **SQL analysis** — same questions answered directly in SQL against a SQLite database (`sql_analysis.py`), including top customers by spend and return rate by category.

## Key results
| KPI | Value |
|---|---|
| Total Revenue (Delivered) | ₹1,80,49,769 |
| Total Profit | ₹35,80,026 |
| Total Orders | 2,190 |
| Average Order Value | ₹12,397 |
| Return Rate | 16.5% |

**Key insights:**
- **Electronics dominates** — ~70% of total revenue, led by Wireless Earbuds.
- **September was the peak month** (~₹18.6L revenue) — worth investigating what drove it.
- **North region leads in total revenue**, but **East has the highest average order value** — different customer behavior, different targeting opportunity.
- **Consumer segment drives most revenue**; Corporate/Home Office are underdeveloped — a B2B growth opportunity.
- **Clothing has the highest return rate (~18%)** — likely a sizing/fit issue worth flagging to the product team.

## How to run it
```bash
pip install pandas numpy matplotlib
python3 data/generate_data.py   # generates the raw dataset
python3 analysis.py             # cleans data, computes KPIs, saves charts to /images
python3 sql_analysis.py         # runs SQL business queries against SQLite
```
Or open `notebook/ecommerce_analysis.ipynb` in Jupyter/VS Code to walk through it interactively.

## Sample chart
![Monthly Revenue Trend](images/monthly_revenue_trend.png)
