import streamlit as st
import pickle
import numpy as np
import os

st.title("💰 Gold Price Prediction")

MODEL_PATH = os.path.join(os.path.dirname(__file__), "gld_model.pkl")

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

SPX = st.number_input("SPX", 1500.0)
USO = st.number_input("USO", 70.0)
SLV = st.number_input("SLV", 18.0)
EUR_USD = st.number_input("EUR/USD", 1.45)
Year = st.number_input("Year", 2024)
Month = st.number_input("Month", 7)
Day = st.number_input("Day", 15)

if st.button("Predict"):
    features = np.array([[SPX, USO, SLV, EUR_USD, Year, Month, Day]])
    prediction = model.predict(features)
    st.success(f"💰 Predicted Gold Price: ₹ {prediction[0]:.2f}")

