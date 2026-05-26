# 🛡️ Fraud Detection Web App

A Flask web application powered by an XGBoost binary classifier that predicts whether a credit card transaction is fraudulent.

---

## 📁 Project Structure

```
fraud_app/
├── app.py               # Flask backend
├── xgb_model.pkl        # Trained XGBoost model
├── requirements.txt     # Python dependencies
├── templates/
│   └── index.html       # Frontend UI
└── README.md
```

---

## 🚀 How to Run Locally

### Step 1 — Prerequisites

Make sure you have **Python 3.8+** installed:
```bash
python --version
```

### Step 2 — Create a Virtual Environment (recommended)

```bash
# Navigate into the project folder
cd fraud_app

# Create virtual environment
python -m venv venv

# Activate it
# On macOS / Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Run the App

```bash
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### Step 5 — Open in Browser

Visit: **http://localhost:5000**

---

## 🧠 Model Details

| Property       | Value                    |
|----------------|--------------------------|
| Algorithm      | XGBoost                  |
| Task           | Binary Classification    |
| Objective      | `binary:logistic`        |
| Eval Metric    | AUC                      |
| Trees          | 100                      |
| Random State   | 42                       |

### Input Features (19 total)

| Feature            | Type    | Description                          |
|--------------------|---------|--------------------------------------|
| `category`         | int     | Merchant category (label-encoded)    |
| `amt`              | float   | Transaction amount in USD            |
| `gender`           | int     | 0 = Female, 1 = Male                 |
| `city`             | int     | City (label-encoded)                 |
| `state`            | int     | State (label-encoded, 0–50)          |
| `zip`              | int     | ZIP code                             |
| `lat`              | float   | Cardholder latitude                  |
| `long`             | float   | Cardholder longitude                 |
| `city_pop`         | int     | City population                      |
| `job`              | int     | Occupation (label-encoded)           |
| `merch_lat`        | float   | Merchant latitude                    |
| `merch_long`       | float   | Merchant longitude                   |
| `trans_hour`       | int     | Hour of transaction (0–23)           |
| `age`              | int     | Cardholder age                       |
| `trans_year`       | int     | Year of transaction                  |
| `trans_month`      | int     | Month of transaction (1–12)          |
| `trans_day`        | int     | Day of month (1–31)                  |
| `trans_minute`     | int     | Minute of transaction (0–59)         |
| `trans_day_of_week`| int     | Day of week (0=Mon, 6=Sun)           |

### Output

- **Fraud**: `true` / `false`
- **Probability**: 0–100% fraud likelihood
- **Risk Level**: Low / Medium / High

---

## 🌐 API Endpoint

**POST** `/predict`

```json
{
  "category": 0,
  "amt": 85.50,
  "gender": 1,
  "city": 100,
  "state": 10,
  "zip": 30301,
  "lat": 33.749,
  "long": -84.388,
  "city_pop": 498715,
  "job": 42,
  "merch_lat": 33.8,
  "merch_long": -84.4,
  "trans_hour": 14,
  "age": 35,
  "trans_year": 2024,
  "trans_month": 6,
  "trans_day": 15,
  "trans_minute": 30,
  "trans_day_of_week": 2
}
```

**Response:**
```json
{
  "fraud": false,
  "probability": 3.21,
  "risk_level": "Low"
}
```
