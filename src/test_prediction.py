import pandas as pd
import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_FILE = BASE_DIR / "data" / "processed" / "logiflow_delay_model.pkl"

# Load the saved model
model = joblib.load(MODEL_FILE)

# Create one sample order
sample = pd.DataFrame([{
    "Shipping Mode": "Standard Class",
    "Order Region": "Western Europe",
    "Order Country": "France",
    "Days for shipment (scheduled)": 4,
    "Sales": 100,
    "Order Item Total": 100,
    "Order Profit Per Order": 20,
    "Order Item Quantity": 1,
    "Order_Month": 6,
    "Order_Day": 15,
    "Order_Weekday": 2
}])

# Predict delivery delay
prediction = model.predict(sample)

if prediction[0] == 1:
    print("Prediction: Delivery may be DELAYED")
else:
    print("Prediction: Delivery may NOT be delayed")