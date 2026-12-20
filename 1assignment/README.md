# Customer Churn Prediction App

A machine learning web application built with **Streamlit** and **scikit-learn** that predicts whether a customer is likely to **Churn** or **Not Churn** based on their subscription and usage details.

## Project Structure

Ensure the following files are in the same directory:

```text
├── app.py                
├── ASSESSMENT1.ipynb
├── churn_model.pkl
└── README.md            
```

## Input Features

The application accepts the following customer attributes:

* `plan_type` (`Basic`, `Standard`, or `Premium`)
* `monthly_fee` (\$)
* `avg_weekly_usage_hours`
* `support_tickets`
* `payment_failures`
* `tenure_months`
* `last_login_days_ago`

## Environment & Prerequisites

* **Python**: 3.8 or higher (tested with Python 3.11)
* **Package Manager**: `pip` (or `conda`)
* **Required Artifacts**: At minimum, `churn_model.pkl` must be placed in the same folder as `app.py`.

## Installation

1. **Clone or navigate to the project folder** in your terminal:

   ```bash
   cd path/to/your/project
   ```

2. **(Optional) Create and activate a virtual environment:**

   * **Windows:**

     ```bash
     python -m venv venv
     venv\Scripts\activate
     ```
   * **macOS / Linux:**

     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install the required dependencies:**

   ```bash
   pip install streamlit pandas scikit-learn joblib
   ```

   *(If your saved model uses XGBoost, also run `pip install xgboost`.)*

## Execution

Start the Streamlit application by running the following command in your terminal from the project directory:

```bash
streamlit run app.py
```

The app will automatically open in your default web browser at:

```text
http://localhost:8501
```

## Notes

* If you trained a **Logistic Regression** model with `StandardScaler`, keep `scaler.pkl` in the same folder as `app.py`.
* If you trained a **Random Forest** or **XGBoost** model *without* feature scaling, make sure an old `scaler.pkl` file is not left in the folder, as `app.py` will automatically apply it if detected.
* Enter the customer details in the form and click **Predict Churn** to view the prediction (`Churn` or `Not Churn`) along with its probability.