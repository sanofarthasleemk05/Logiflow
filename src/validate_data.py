import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

FILE_PATH = BASE_DIR / "data" / "processed" / "logiflow_cleaned.csv"

df = pd.read_csv(FILE_PATH)

print("========== LOGIFLOW DATA VALIDATION ==========")

print("\n1. Delay Flag Distribution:")
print(df["Delivery_Delay_Flag"].value_counts())

print("\n2. Existing Late Delivery Risk:")
print(df["Late_delivery_risk"].value_counts())

print("\n3. Comparison:")
print(pd.crosstab(
    df["Delivery_Delay_Flag"],
    df["Late_delivery_risk"]
))

print("\n4. Unique Order IDs:")
print(df["Order Id"].nunique())

print("\n5. Total Dataset Rows:")
print(len(df))

print("\n========== VALIDATION COMPLETED ==========")