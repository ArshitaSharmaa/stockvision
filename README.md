# 📈 StockVision: Stock Market Prediction Dashboard

A Streamlit app that analyses real stock data from Yahoo Finance and compares
machine learning models that predict the next trading day's closing price.

## Features
- US and Indian (NSE) stocks with date range selection
- Price, volume, return and correlation charts
- Linear Regression, Random Forest and Gradient Boosting
- MAE, MSE, RMSE and R², compared with a no-change baseline
- Leakage checks and automated tests

## Tech stack
Python, Streamlit, Pandas, NumPy, Scikit-learn, Matplotlib, yfinance

## Run locally (Python 3.12 or newer)
```bash
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Tests
```bash
python -m tests.test_features
python -m unittest tests.test_app
```

## Method
Models use features from the current and earlier days to predict the next day's
return. Data is split by date: the oldest 80% for training, the newest 20% for
testing. The selected model is chosen on validation data taken from the training set.

## Sample results (TCS.NS, 5 years, December 2026)
| Model | MAE | RMSE | R² |
|---|---|---|---|
| Baseline (no change) | 35.72 | 49.17 | 0.9718 |
| Linear Regression | 35.97 | 49.71 | 0.9711 |
| Random Forest | 36.31 | 49.65 | 0.9712 |
| Gradient Boosting | 36.59 | 50.37 | 0.9704 |

No model beat the baseline. A high R² on prices does not mean the next move
can be predicted.

## Disclaimer
For education only. This is not financial advice.