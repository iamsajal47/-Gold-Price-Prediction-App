import streamlit as st
import requests
import time

st.set_page_config(
    page_title="Gold Price Prediction",
    page_icon="💰",
    layout="centered"
)

# ---------- CUSTOM CSS ----------
st.markdown("""
<style>
.result-card {
    background: linear-gradient(135deg, #FFD700, #FFB703);
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    color: black;
    font-size: 28px;
    font-weight: bold;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.2);
}
.sub-text {
    font-size: 16px;
    color: #333;
}
</style>
""", unsafe_allow_html=True)

# ---------- TITLE ----------
st.title("💰 Gold Price Prediction App")
st.write("📊 Predict **Gold Price (GLD)** using market indicators")

st.divider()

# ---------- INPUT FIELDS ----------
SPX = st.number_input("📈 S&P 500 Index (SPX)", value=1500.0)
USO = st.number_input("🛢️ Crude Oil Price (USO)", value=70.0)
SLV = st.number_input("🥈 Silver Price (SLV)", value=18.0)
EUR_USD = st.number_input("💱 EUR/USD Exchange Rate", value=1.45)

col1, col2, col3 = st.columns(3)
with col1:
    Year = st.number_input("📅 Year", min_value=2000, max_value=2035, value=2024)
with col2:
    Month = st.number_input("📅 Month", min_value=1, max_value=12, value=7)
with col3:
    Day = st.number_input("📅 Day", min_value=1, max_value=31, value=15)

# ---------- API URL ----------
API_URL = "http://127.0.0.1:8000/predict"

st.divider()

# ---------- PREDICT BUTTON ----------
if st.button("🔮 Predict Gold Price", use_container_width=True):

    payload = {
        "SPX": SPX,
        "USO": USO,
        "SLV": SLV,
        "EUR_USD": EUR_USD,
        "Year": Year,
        "Month": Month,
        "Day": Day
    }

    try:
        with st.spinner("⏳ Predicting Gold Price..."):
            time.sleep(1.5)
            response = requests.post(API_URL, json=payload)

        if response.status_code == 200:
            result = response.json()
            price = result["Predicted_Gold_Price"]

            # 🎈 Celebration
            st.balloons()

            # 💰 Result Card
            st.markdown(
                f"""
                <div class="result-card">
                    💰 ₹ {price:.2f}
                    <div class="sub-text">
                        Predicted Gold Price
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            # 📊 Metric View
            st.metric(
                label="📈 Gold Price (GLD)",
                value=f"₹ {price:.2f}"
            )

        else:
            st.error("❌ API Error! Please check FastAPI server.")

    except Exception as e:
        st.error("❌ FastAPI server not running!")
