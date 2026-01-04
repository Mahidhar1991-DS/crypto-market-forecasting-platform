# 📊 Crypto Market Forecasting Platform

A scalable cryptocurrency market forecasting platform built using** ****return-based machine learning models** and** ** **live market data ingestion** , delivered through an interactive** ** **Streamlit dashboard** .

---

## 🔍 Project Overview

This project focuses on** ****short- to medium-term price forecasting** for major cryptocurrencies by modeling** ** **daily returns instead of raw prices** , a design choice that improves stability and avoids common time-series pitfalls such as flat or explosive forecasts.

The application dynamically fetches live market data, applies trained ML models, and visualizes future price trajectories across configurable forecast horizons.

---

## 🚀 Key Features

* Multi-cryptocurrency support (Bitcoin, Ethereum, XRP)
* Return-based machine learning models (Random Forest)
* Recursive multi-day forecasting (1–365 days)
* Live market data ingestion via Yahoo Finance
* Interactive Streamlit dashboard
* Forecast summary metrics (latest price, horizon price, average forecast)
* CSV export of forecast results

---

## 🧠 Modeling Approach

### Why Predict Returns Instead of Prices?

Direct price prediction in recursive forecasting often leads to:

* Flat predictions
* Error accumulation
* Data leakage risks

To address this, the system predicts** ** **daily percentage returns** , then reconstructs prices iteratively:

Pt+1=Pt×(1+rt+1)**P**t**+**1****=**P**t****×**(**1**+**r**t**+**1****)**### Feature Engineering

* Lagged returns:
  * Return(t-1)
  * Return(t-2)
* Time-series-safe train/test split (no shuffling)
* Independent models per cryptocurrency

This design ensures** ****statistical correctness** and** ** **stable long-horizon forecasts** .

---

## 🧱 Project Structure

<pre class="overflow-visible! px-0!" data-start="1998" data-end="2337"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>crypto-market-forecasting-platform/
│
├── app1.py                  </span><span># Streamlit dashboard</span><span>
├── train_models.py          </span><span># Model training pipeline</span><span>
├── forecast.ipynb           </span><span># Exploratory analysis</span><span>
├── models/
│   ├── btc_return_model.pkl
│   ├── eth_return_model.pkl
│   └── xrp_return_model.pkl
│
├── requirements.txt
└── README.md
</span></span></code></div></div></pre>

---

## 🛠 Technology Stack

* Python
* scikit-learn
* pandas, numpy
* yfinance
* matplotlib
* Streamlit

---

## ▶️ Running the Application

### 1️⃣ Install dependencies

<pre class="overflow-visible! px-0!" data-start="2510" data-end="2553"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-bash"><span><span>pip install -r requirements.txt
</span></span></code></div></div></pre>

### 2️⃣ Train models

<pre class="overflow-visible! px-0!" data-start="2576" data-end="2610"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-bash"><span><span>python train_models.py
</span></span></code></div></div></pre>

### 3️⃣ Launch the dashboard

<pre class="overflow-visible! px-0!" data-start="2641" data-end="2674"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-bash"><span><span>streamlit run app1.py
</span></span></code></div></div></pre>

---

## 📌 Design Considerations

* No static CSV dependency — fully live data pipeline
* Model isolation per asset to avoid cross-asset bias
* Streamlit caching for performance optimization
* Absolute path handling for portability and deployment safety

---

## ⚠️ Disclaimer

This project is intended for** ** **educational and analytical purposes only** .
It does** ****not** constitute financial or investment advice.

---

## 📈 Future Enhancements

* Confidence intervals and uncertainty bands
* Volatility-aware forecasting
* Regime detection (bull / bear markets)
* Automated retraining pipeline
* Cloud deployment and monitoring

---
