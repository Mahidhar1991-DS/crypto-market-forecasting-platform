import streamlit as st
import yfinance as yf
import pandas as pd
import pickle
import numpy as np
import matplotlib.pyplot as plt
import os


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# =============================
# PAGE CONFIG
# =============================
st.set_page_config(
    page_title="Crypto Forecast Dashboard",
    page_icon="📈",
    layout="wide"
)

# =============================
# CRYPTO CONFIG
# =============================
CRYPTO_CONFIG = {
    "XRP": {
        "ticker": "XRP-USD",
        "model": os.path.join(BASE_DIR, "models", "xrp_return_model.pkl")
    },
    "Bitcoin": {
        "ticker": "BTC-USD",
        "model": os.path.join(BASE_DIR, "models", "btc_return_model.pkl")
    },
    "Ethereum": {
        "ticker": "ETH-USD",
        "model": os.path.join(BASE_DIR, "models", "eth_return_model.pkl")
    }
}


# =============================
# SIDEBAR
# =============================
st.sidebar.title("⚙️ Settings")

crypto_name = st.sidebar.selectbox(
    "Select Cryptocurrency",
    list(CRYPTO_CONFIG.keys())
)

forecast_days = st.sidebar.slider(
    "Forecast Horizon (Days)",
    1, 365, 90
)

run = st.sidebar.button("🚀 Run Forecast")

# =============================
# LOAD MODEL (DYNAMIC)
# =============================
@st.cache_resource
def load_model(model_path):
    with open(model_path, "rb") as f:
        return pickle.load(f)

model = load_model(CRYPTO_CONFIG[crypto_name]["model"])

# =============================
# FETCH DATA
# =============================
@st.cache_data(ttl=3600)
def fetch_data(ticker):
    df = yf.download(ticker, period="15d", progress=False)
    return df

df = fetch_data(CRYPTO_CONFIG[crypto_name]["ticker"])

# =============================
# SAFE SCALAR EXTRACTION
# =============================
close_series = df["Close"]
if isinstance(close_series, pd.DataFrame):
    close_series = close_series.iloc[:, 0]

last_price = float(close_series.iloc[-1])

returns = close_series.pct_change()
ret_t1 = float(returns.iloc[-1])
ret_t2 = float(returns.iloc[-2])

# =============================
# TITLE
# =============================
st.title("📊 Crypto Price Forecast Dashboard")
st.caption("Multi-crypto forecasting using return-based ML models")

# =============================
# PREDICTION FUNCTION
# =============================
def predict_next_return(r1, r2):
    X = pd.DataFrame({
        "Return_t-1": [r1],
        "Return_t-2": [r2]
    })
    return model.predict(X)[0]

# =============================
# FORECAST
# =============================
if run:
    prices = []
    price = last_price
    r1, r2 = ret_t1, ret_t2

    for _ in range(forecast_days):
        next_return = predict_next_return(r1, r2)
        price = price * (1 + next_return)
        prices.append(price)
        r2, r1 = r1, next_return

    forecast_df = pd.DataFrame({
        "Day": range(1, forecast_days + 1),
        "Predicted Price ($)": prices
    })

    # =============================
    # METRICS
    # =============================
    c1, c2, c3 = st.columns(3)

    c1.metric(f"📌 Latest {crypto_name} Price", f"${last_price:.4f}")
    c2.metric(f"📆 Day {forecast_days} Price", f"${prices[-1]:.4f}")
    c3.metric("📊 Avg Forecast Price", f"${np.mean(prices):.4f}")

    # =============================
    # CHART
    # =============================
    st.subheader(f"📈 {crypto_name} Forecast Trend")

    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(forecast_df["Day"], forecast_df["Predicted Price ($)"], linewidth=2)
    ax.set_xlabel("Days Ahead")
    ax.set_ylabel("Price ($)")
    ax.grid(True)

    st.pyplot(fig)

    # =============================
    # TABLE + DOWNLOAD
    # =============================
    with st.expander("📄 Forecast Data"):
        st.dataframe(forecast_df, use_container_width=True)

    csv = forecast_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "⬇️ Download Forecast CSV",
        csv,
        f"{crypto_name.lower()}_forecast.csv",
        "text/csv"
    )

else:
    st.info("👈 Select crypto and click **Run Forecast**")
