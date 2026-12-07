
import pandas as pd
from pathlib import Path

# 1. Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "logiflow_cleaned.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "logiflow_orders.csv"

# 2. Load cleaned dataset
df = pd.read_csv(INPUT_FILE)

print("LOGIFLOW ORDER PREPARATION STARTED")
print("Original rows:", len(df))
print("Unique orders:", df["Order Id"].nunique())

# 3. Check whether important order-level columns
# have consistent values within each Order ID
check_columns = [
    "Days for shipping (real)",
    "Days for shipment (scheduled)",
    "Delivery_Delay_Days",
    "Delivery_Delay_Flag",
    "Late_delivery_risk",
    "Shipping Mode",
    "Order Region",
    "Order Country",
    "Order Status"
]

for col in check_columns:
    inconsistent = df.groupby("Order Id")[col].nunique().gt(1).sum()
    print(f"{col} - Orders with inconsistent values: {inconsistent}")

# 4. Aggregate product rows into one order-level row
orders = df.groupby("Order Id", as_index=False).agg({
    "order date (DateOrders)": "first",
    "shipping date (DateOrders)": "first",
    "Days for shipping (real)": "first",
    "Days for shipment (scheduled)": "first",
    "Delivery_Delay_Days": "first",
    "Delivery_Delay_Flag": "first",
    "Late_delivery_risk": "first",
    "Shipping Mode": "first",
    "Order Region": "first",
    "Order Country": "first",
    "Order Status": "first",
    "Sales": "sum",
    "Order Item Total": "sum",
    "Order Profit Per Order": "sum",
    "Order Item Quantity": "sum"
})

# 5. Save order-level dataset
orders.to_csv(OUTPUT_FILE, index=False)

# 6. Display results
print("\nORDER-LEVEL DATASET CREATED")
print("Total orders:", len(orders))
print("Columns:", len(orders.columns))
print("Duplicate Order IDs:", orders["Order Id"].duplicated().sum())

print("\nFirst 5 orders:")
print(orders.head())

print("\nSaved to:", OUTPUT_FILE)
print("\nLOGIFLOW ORDER PREPARATION COMPLETED")
