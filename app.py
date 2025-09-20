import streamlit as st
import pandas as pd
import joblib

st.title("Asylum Applications Forecasting")

# Load model
model = joblib.load("models/forecast_model.pkl")

# User input
country = st.text_input("Enter country code (e.g., AT, BE, DE):", "AT")

# Demo: Just Austria for now
if country == "AT":
    st.write("Forecast for Austria next 5 years:")
    forecast = model.forecast(5)
    st.line_chart(forecast)
else:
    st.warning("Model currently supports only Austria. Extend in Colab for other countries.")
