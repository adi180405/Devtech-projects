import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Customer Churn Predictor", page_icon="📉", layout="centered")

@st.cache_resource
def load_model():
    return joblib.load("churn_model.pkl")

model = load_model()

st.title("Customer Churn Prediction App")
st.write("Enter the customer details below to predict whether they are likely to churn.")

with st.form("churn_form"):
    col1, col2 = st.columns(2)

    with col1:
        plan_type = st.selectbox("Plan Type", options=["Basic", "Standard", "Premium"])
        monthly_fee = st.number_input("Monthly Fee ($)", min_value=0.0, value=29.99, step=1.0)
        avg_weekly_usage_hours = st.number_input("Avg Weekly Usage (Hours)", min_value=0.0, value=10.0, step=0.5)
        support_tickets = st.number_input("Support Tickets", min_value=0, value=1, step=1)

    with col2:
        payment_failures = st.number_input("Payment Failures", min_value=0, value=0, step=1)
        tenure_months = st.number_input("Tenure (Months)", min_value=0, value=12, step=1)
        last_login_days_ago = st.number_input("Last Login (Days Ago)", min_value=0, value=3, step=1)

    submitted = st.form_submit_button("Predict Churn", type="primary", use_container_width=True)

if submitted:
    # Map plan_type to numbers (make sure this matches your training encoding)
    plan_map = {"Basic": 0, "Premium": 1, "Standard": 2}

    input_data = pd.DataFrame({
        "plan_type": [plan_map[plan_type]],
        "monthly_fee": [monthly_fee],
        "avg_weekly_usage_hours": [avg_weekly_usage_hours],
        "support_tickets": [support_tickets],
        "payment_failures": [payment_failures],
        "tenure_months": [tenure_months],
        "last_login_days_ago": [last_login_days_ago]
    })

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0]

    st.divider()
    if prediction == 1:
        st.error("Output: **Churn**")
        st.write(f"Probability of Churn: **{probability[1]:.1%}**")
    else:
        st.success("Output: **Not Churn**")
        st.write(f"Probability of Not Churn: **{probability[0]:.1%}**")
