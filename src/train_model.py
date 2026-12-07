import joblib
import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# Project folder location
BASE_DIR = Path(__file__).resolve().parent.parent

# Load order-level dataset
DATA_FILE = BASE_DIR / "data" / "processed" / "logiflow_orders.csv"

df = pd.read_csv(DATA_FILE)

# Display dataset information
print("Dataset Shape:", df.shape)

print("\nAvailable Columns:")
print(df.columns.tolist())

print("\nTarget Column Distribution:")
print(df["Delivery_Delay_Flag"].value_counts())
print("\nFirst 5 Rows:")
print(df.head())


# Select input features
features = [
    "Shipping Mode",
    "Order Region",
    "Order Country",
    "Days for shipment (scheduled)",
    "Sales",
    "Order Item Total",
    "Order Profit Per Order",
    "Order Item Quantity"
]

# Extract order date information
df["order date (DateOrders)"] = pd.to_datetime(
    df["order date (DateOrders)"],
    errors="coerce"
)

df["Order_Month"] = df["order date (DateOrders)"].dt.month
df["Order_Day"] = df["order date (DateOrders)"].dt.day
df["Order_Weekday"] = df["order date (DateOrders)"].dt.dayofweek

features.extend(["Order_Month", "Order_Day", "Order_Weekday"])

# Create input and target datasets
X = df[features]
y = df["Delivery_Delay_Flag"]

print("\nInput Features:")
print(X.head())

print("\nTarget:")
print(y.head())

print("\nInput Shape:", X.shape)
print("Target Shape:", y.shape)

# Identify categorical columns
categorical_features = [
    "Shipping Mode",
    "Order Region",
    "Order Country"
]

# Identify numerical columns
numerical_features = [
    "Days for shipment (scheduled)",
    "Sales",
    "Order Item Total",
    "Order Profit Per Order",
    "Order Item Quantity",
    "Order_Month",
    "Order_Day",
    "Order_Weekday"
]

print("\nCategorical Features:", categorical_features)
print("\nNumerical Features:", numerical_features)


# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining Data Shape:", X_train.shape)
print("Testing Data Shape:", X_test.shape)

print("\nTraining Target Shape:", y_train.shape)
print("Testing Target Shape:", y_test.shape)


# Preprocess categorical and numerical features
preprocessor = ColumnTransformer(
    transformers=[
        ("categorical", OneHotEncoder(handle_unknown="ignore"),
         categorical_features),
        ("numerical", StandardScaler(), numerical_features)
    ]
)

# Create machine learning pipeline
model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("classifier", LogisticRegression(max_iter=1000))
        
    ]
)

print("\nMachine Learning Pipeline Created Successfully!")


# Train the machine learning model
print("\nTraining the model...")

model.fit(X_train, y_train)

print("Model Training Completed Successfully!")


# Make predictions on testing data
y_pred = model.predict(X_test)

# Calculate model accuracy
accuracy = accuracy_score(y_test, y_pred)

print("\nModel Evaluation Results")
print("------------------------")
print("Accuracy:", round(accuracy * 100, 2), "%")

# Detailed performance report
print("\nClassification Report:")
print(classification_report(
    y_test,
    y_pred,
    target_names=["Not Delayed", "Delayed"]
))

MODEL_FILE = BASE_DIR / "data" / "processed" / "logiflow_delay_model.pkl"

joblib.dump(model, MODEL_FILE)

print("\nModel saved successfully!")