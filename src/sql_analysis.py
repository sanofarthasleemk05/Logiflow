import sqlite3
import pandas as pd
from pathlib import Path

# 1. Define project paths
BASE_DIR = Path(__file__).resolve().parent.parent

CSV_FILE = BASE_DIR / "data" / "processed" / "logiflow_orders.csv"
DB_FILE = BASE_DIR / "data" / "processed" / "logiflow.db"

# 2. Load order-level dataset
df = pd.read_csv(CSV_FILE)

# 3. Create SQLite database
conn = sqlite3.connect(DB_FILE)

# 4. Store data inside a table named orders
df.to_sql(
    "orders",
    conn,
    if_exists="replace",
    index=False
)

print("LOGIFLOW SQL ANALYSIS STARTED")

# QUERY 1: Find total orders
query1 = """
SELECT COUNT(*) AS Total_Orders
FROM orders;
"""

result1 = pd.read_sql_query(query1, conn)

print("\n1. TOTAL ORDERS")
print(result1)

# QUERY 2: Find delayed and non-delayed orders
query2 = """
SELECT
    Delivery_Delay_Flag,
    COUNT(*) AS Total_Orders
FROM orders
GROUP BY Delivery_Delay_Flag;
"""

result2 = pd.read_sql_query(query2, conn)

print("\n2. DELAYED VS NON-DELAYED ORDERS")
print(result2)


# QUERY 3: Region-wise delivery performance

query3 = """
SELECT
    "Order Region",
    COUNT(*) AS Total_Orders,
    SUM(Delivery_Delay_Flag) AS Delayed_Orders,
    ROUND(
        100.0 * SUM(Delivery_Delay_Flag) / COUNT(*), 2
    ) AS Delay_Percentage
FROM orders
GROUP BY "Order Region"
ORDER BY Delay_Percentage DESC;
"""

result3 = pd.read_sql_query(query3, conn)

print("\n3. REGION-WISE DELIVERY PERFORMANCE")
print(result3.to_string(index=False))


# QUERY 4: Shipping mode performance

query4 = """
SELECT
    "Shipping Mode",
    COUNT(*) AS Total_Orders,
    SUM(Delivery_Delay_Flag) AS Delayed_Orders,
    ROUND(
        100.0 * SUM(Delivery_Delay_Flag) / COUNT(*), 2
    ) AS Delay_Percentage
FROM orders
GROUP BY "Shipping Mode"
ORDER BY Delay_Percentage DESC;
"""

result4 = pd.read_sql_query(query4, conn)

print("\n4. SHIPPING MODE PERFORMANCE")
print(result4.to_string(index=False))


# QUERY 5: Actual vs Scheduled Delivery Days

query5 = """
SELECT
    ROUND(AVG("Days for shipping (real)"), 2)
        AS Average_Actual_Days,

    ROUND(AVG("Days for shipment (scheduled)"), 2)
        AS Average_Scheduled_Days

FROM orders;
"""

result5 = pd.read_sql_query(query5, conn)

print("\n5. ACTUAL VS SCHEDULED DELIVERY DAYS")
print(result5.to_string(index=False))


conn.close()

print("\nSQL ANALYSIS COMPLETED")