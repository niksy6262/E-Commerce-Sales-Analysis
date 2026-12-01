"""
sql_analysis.py
-----------------
Loads the cleaned e-commerce data into a local SQLite database and
answers business questions using plain SQL. This mirrors what you'd
do against a real database (PostgreSQL/MySQL) - SQLite is just used
here so the project runs anywhere with zero setup.

Run: python3 sql_analysis.py
"""

import sqlite3
import pandas as pd

df = pd.read_csv("data/ecommerce_sales_clean.csv")

conn = sqlite3.connect("data/ecommerce.db")
df.to_sql("orders", conn, if_exists="replace", index=False)

queries = {
    "Total revenue & profit by category": """
        SELECT product_category,
               ROUND(SUM(sales), 2)  AS total_revenue,
               ROUND(SUM(profit), 2) AS total_profit,
               COUNT(*)              AS num_orders
        FROM orders
        WHERE order_status = 'Delivered'
        GROUP BY product_category
        ORDER BY total_revenue DESC;
    """,

    "Top 5 customers by total spend": """
        SELECT customer_id,
               ROUND(SUM(sales), 2) AS total_spend,
               COUNT(*)             AS orders_placed
        FROM orders
        WHERE order_status = 'Delivered'
        GROUP BY customer_id
        ORDER BY total_spend DESC
        LIMIT 5;
    """,

    "Monthly revenue trend": """
        SELECT order_month,
               ROUND(SUM(sales), 2) AS revenue
        FROM orders
        WHERE order_status = 'Delivered'
        GROUP BY order_month
        ORDER BY order_month;
    """,

    "Return rate by product category": """
        SELECT product_category,
               ROUND(100.0 * SUM(CASE WHEN order_status = 'Returned' THEN 1 ELSE 0 END) / COUNT(*), 2)
                   AS return_rate_pct
        FROM orders
        GROUP BY product_category
        ORDER BY return_rate_pct DESC;
    """,

    "Average order value by region": """
        SELECT region,
               ROUND(AVG(sales), 2) AS avg_order_value,
               COUNT(*) AS num_orders
        FROM orders
        WHERE order_status = 'Delivered'
        GROUP BY region
        ORDER BY avg_order_value DESC;
    """,
}

for title, q in queries.items():
    print("=" * 65)
    print(title)
    print("=" * 65)
    result = pd.read_sql_query(q, conn)
    print(result.to_string(index=False))
    print()

conn.close()
print("Database saved -> data/ecommerce.db")
