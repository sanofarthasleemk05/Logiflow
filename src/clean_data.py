
import pandas as pd
from pathlib import Path

# 1. Define project paths
BASE_DIR = Path(__file__).resolve().parent.parent

RAW_FILE = BASE_DIR / "data" / "raw" / "DataCoSupplyChainDataset.csv"

OUTPUT_FILE = BASE_DIR / "data" / "processed" / "logiflow_cleaned.csv"

REPORT_FILE = BASE_DIR / "reports" / "data_quality_report.txt"


# 2. Load original dataset
df = pd.read_csv(
    RAW_FILE,
    encoding="ISO-8859-1",
    low_memory=False
)

original_rows = len(df)
original_columns = len(df.columns)

print("LOGIFLOW DATA CLEANING STARTED")
print("Original shape:", df.shape)


# 3. Remove duplicate records
duplicates = df.duplicated().sum()
df = df.drop_duplicates()


# 4. Remove unnecessary and personal columns
columns_to_remove = [
    "Customer Email",
    "Customer Password",
    "Customer Fname",
    "Customer Lname",
    "Customer Street",
    "Customer Zipcode",
    "Customer City",
    "Customer State",
    "Customer Country",
    "Order Zipcode",
    "Product Description",
    "Product Image",
    "Latitude",
    "Longitude"
]

existing_columns = [
    col for col in columns_to_remove
    if col in df.columns
]

df = df.drop(columns=existing_columns)


# 5. Convert date columns
date_columns = [
    "order date (DateOrders)",
    "shipping date (DateOrders)"
]

for col in date_columns:
    df[col] = pd.to_datetime(
        df[col],
        errors="coerce"
    )


# 6. Create delivery delay column
df["Delivery_Delay_Days"] = (
    df["Days for shipping (real)"]
    - df["Days for shipment (scheduled)"]
)

df["Delivery_Delay_Flag"] = (
    df["Delivery_Delay_Days"] > 0
).astype(int)


# 7. Check remaining missing values
missing_values = df.isnull().sum()

# 8. Save cleaned dataset
df.to_csv(OUTPUT_FILE, index=False)


# 9. Generate quality report
with open(REPORT_FILE, "w", encoding="utf-8") as file:

    file.write("LOGIFLOW DATA QUALITY REPORT\n")
    file.write("=" * 40 + "\n")

    file.write(f"Original rows: {original_rows}\n")
    file.write(f"Original columns: {original_columns}\n")

    file.write(f"Cleaned rows: {len(df)}\n")
    file.write(f"Cleaned columns: {len(df.columns)}\n")

    file.write(f"Duplicates removed: {duplicates}\n")

    file.write(
        f"Columns removed: {existing_columns}\n"
    )

    file.write("\nRemaining missing values:\n")
    file.write(missing_values[missing_values > 0].to_string())


# 10. Display final results
print("\nCLEANING COMPLETED")

print("Final shape:", df.shape)

print("\nRemoved columns:")
print(existing_columns)

print("\nRemaining missing values:")
print(missing_values[missing_values > 0])

print("\nCleaned file saved:", OUTPUT_FILE)
print("Quality report saved:", REPORT_FILE)

print("\nLOGIFLOW DAY 1 CLEANING COMPLETED")
