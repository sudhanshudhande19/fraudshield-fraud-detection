import requests
import joblib
import streamlit as st

categories = joblib.load("models/fraud_model.pkl")["categories"]

st.title("FraudShield: Fraud Detection")

data = {
    "amt": st.number_input("Amount", 0.0, value=100.0),
    "hour": st.slider("Hour", 0, 23, 12),
    "day": st.slider("Day (0 = Monday)", 0, 6, 2),
    "age": st.number_input("Customer age", 18, 100, 35),
    "distance_km": st.number_input("Distance to merchant (km)", 0.0, value=10.0),
    "category": st.selectbox("Category", categories),
    "txns_24h": st.number_input("Transactions in last 24 hours", 1, value=2),
    "amt_vs_avg": st.number_input("Amount / past average", 0.0, value=1.0),
}

if st.button("Check"):
    result = requests.post("http://127.0.0.1:8000/predict", json=data, timeout=10).json()
    st.metric("Fraud probability", f"{result['fraud_probability']:.1%}")
    if result["is_fraud"]:
        st.error("Suspicious transaction")
    else:
        st.success("Looks normal")
