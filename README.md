# 📈 StockVision

**Where market data meets machine learning.**

StockVision is an interactive dashboard that turns real Yahoo Finance data into
clear charts and next-day price forecasts, tested honestly against a simple baseline.

🔗 **Live demo:** https://stockvision-predictor.streamlit.app

## ✨ Highlights
- 📊 US and Indian (NSE) stocks with custom date ranges
- 🔍 Price trends, trading volume, returns and correlation analysis
- 🤖 Linear Regression, Random Forest and Gradient Boosting
- 📏 Evaluation using MAE, MSE, RMSE and R²
- 🎨 Purple dashboard design with light and dark modes

## 🛠️ Built With
Python · Streamlit · Pandas · NumPy · Scikit-learn · Matplotlib · yfinance

## 🧠 How It Works
1. Downloads daily stock data from Yahoo Finance.
2. Builds features using only current and past data.
3. Trains on older days and tests on newer days.
4. Compares every model with a "price stays the same" baseline.

## 📋 Sample Results (TCS.NS, December 2026)
| Model | MAE | RMSE | R² |
|---|---|---|---|
| Baseline (no change) | 35.72 | 49.17 | 0.9718 |
| Linear Regression | 35.97 | 49.71 | 0.9711 |
| Random Forest | 36.31 | 49.65 | 0.9712 |
| Gradient Boosting | 36.59 | 50.37 | 0.9704 |

**Key insight:** no model beat the baseline. A high R² on stock prices does not
mean the next price move can be predicted.

## 🚀 Run Locally
Requires Python 3.12 or newer.

```bash
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## ✅ Tests
```bash
python -m tests.test_features
python -m unittest tests.test_app
```

## ⚠️ Disclaimer
For education only. This is not financial advice.

## 👩‍💻 Author
**Arshita Sharma** · [GitHub](https://github.com/ArshitaSharmaa)
