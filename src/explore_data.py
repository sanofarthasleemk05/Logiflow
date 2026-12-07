import pandas as pd
from pathlib import Path

# Find the project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset location
DATASET_PATH = (
    BASE_DIR / "data" / "raw" /
    "DataCoSupplyChainDataset.csv"
)

# Load dataset
df = pd.read_csv(
    DATASET_PATH,
    encoding="ISO-8859-1",
    low_memory=False
)

# Display basic information
print("\n========== LOGIFLOW DATA EXPLORATION ==========")

print("\n1. First 5 Records:")
print(df.head())

print("\n2. Dataset Shape:")
print(df.shape)

print("\n3. Column Names:")
print(df.columns.tolist())

print("\n4. Dataset Information:")
df.info()

print("\n5. Missing Values:")
print(df.isnull().sum())

print("\n6. Duplicate Records:")
print(df.duplicated().sum())

print("\n========== EXPLORATION COMPLETED ==========")
