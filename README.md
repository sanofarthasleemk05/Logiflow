# 🚚 LogiFlow – Logistics Intelligence and Delivery Performance Analytics

**LogiFlow** is a data analytics and machine learning project designed to analyze logistics performance, identify delivery delay patterns, and predict potential delivery delays.

The project combines **Python, SQL, Power BI, and Machine Learning** to transform raw supply chain data into meaningful business insights.

## 🎯 Project Objectives

- Analyze historical delivery performance.
- Identify delivery delay patterns.
- Compare delivery performance across regions.
- Analyze delay rates across different shipping modes.
- Build an interactive Power BI dashboard.
- Develop a Machine Learning model to predict potential delivery delays.

## 📊 Dataset

**Dataset:** DataCo SMART Supply Chain Dataset

| Description | Details |
|---|---:|
| Original Rows | 180,519 |
| Original Columns | 53 |
| Cleaned Columns | 41 |
| Unique Orders | 65,752 |
| Final Order-Level Columns | 16 |

The dataset contains information about orders, shipping modes, regions, sales, quantities, and delivery durations.

## 🧹 Data Cleaning & Preparation

Using Python and Pandas, the following operations were performed:

- Removed 12 unnecessary columns.
- Retained relevant columns for analysis.
- Created `Delivery_Delay_Days`.
- Created `Delivery_Delay_Flag`.
- Aggregated product-level records into order-level records.
- Performed 9 consistency checks, all of which passed.

**Delivery Delay Calculation:**

`Delivery_Delay_Days = Actual Shipping Days - Scheduled Shipping Days`

**Delay Flag:**
- `1` – Delayed
- `0` – Not Delayed

## 🗄️ SQL Analysis

Stored the cleaned order-level dataset in SQLite and performed SQL queries to identify delivery performance patterns.

### Key Findings

| Metric | Result |
|---|---:|
| Total Orders | 65,752 |
| Delayed Orders | 37,698 |
| Non-Delayed Orders | 28,054 |
| Delay Percentage | 57.33% |
| Average Actual Delivery | 3.50 Days |
| Average Scheduled Delivery | 2.93 Days |

### Shipping Mode Analysis

| Shipping Mode | Delay Rate |
|---|---:|
| First Class | 100% |
| Second Class | 79.93% |
| Same Day | 48.36% |
| Standard Class | 39.87% |

### Region Analysis

- Central Africa had the highest delay rate at **60.61%**.
- Western Europe had the highest delayed order count: **5,842 orders**.

## 📈 Power BI Dashboard

Created an interactive Power BI dashboard to visualize delivery performance and support business decision-making.

**Dashboard Features:**
- Total Orders
- Delayed Orders
- Delay Percentage
- Average Actual Delivery Days
- Average Scheduled Delivery Days
- Region-wise delivery analysis
- Shipping mode comparison
- Interactive slicers for Order Region and Shipping Mode

![LogiFlow Dashboard](images/dashboard.png)

## 🤖 Machine Learning – Delivery Delay Prediction

Developed a Logistic Regression classification model using Scikit-learn to predict whether an order may be delayed.

### Input Features

- Shipping Mode
- Order Region
- Order Country
- Scheduled Shipping Days
- Sales
- Order Item Total
- Order Profit Per Order
- Order Item Quantity
- Order Month
- Order Day
- Order Weekday

**Target Variable:** `Delivery_Delay_Flag`

### Model Development

1. Split the dataset into 80% training and 20% testing data.
2. Applied OneHotEncoder for categorical features.
3. Applied StandardScaler for numerical features.
4. Trained a Logistic Regression model.
5. Evaluated model performance using classification metrics.

### Model Performance

<details>
<summary>Evaluation Results</summary>

| Metric | Not Delayed | Delayed |
|---|---:|---:|
| Precision | 60% | 87% |
| Recall | 89% | 55% |
| F1-Score | 72% | 68% |

**Accuracy: 69.69%**

</details>

The model achieved 69.69% accuracy. It serves as a baseline model with scope for further improvement, particularly in identifying delayed orders.

## 💾 Model Saving & Prediction Testing

- Saved the trained model as `logiflow_delay_model.pkl` using Joblib.
- Loaded the saved model for future predictions without retraining.
- Created `test_prediction.py` to test predictions using a sample order.

**Sample Prediction Result:**

`NOT DELAYED`

The prediction test successfully loaded the saved model and generated an output for the sample order.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and ML |
| Pandas | Data cleaning and manipulation |
| SQLite | Database storage |
| SQL | Data analysis |
| Power BI | Interactive visualization |
| Scikit-learn | Machine Learning |
| Logistic Regression | Delay prediction |
| Joblib | Model saving and loading |
| VS Code | Development environment |

## 🔄 Project Workflow

1. Data Collection – DataCo Supply Chain Dataset
2. Data Cleaning – Python and Pandas
3. Order-Level Aggregation – One record per order
4. SQL Analysis – Identify delivery trends
5. Power BI – Build interactive dashboard
6. Machine Learning – Train Logistic Regression model
7. Model Saving – Save trained model using Joblib
8. Prediction Testing – Test with a new sample order

## 🎯 Key Learnings

- Practical experience in data cleaning and preprocessing.
- Understanding order-level data aggregation.
- Writing SQL queries for business analysis.
- Creating interactive Power BI dashboards.
- Building and evaluating classification models.
- Understanding model deployment basics and prediction workflows.

## 👩‍💻 Author

**Sanofar Thasleem K.**

B.Tech – Artificial Intelligence and Data Science
