"""Trains, evaluates and saves the regression models."""
import joblib
import numpy as np
import pandas as pd
import streamlit as st
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from src.config import MODELS_DIR, RANDOM_STATE, REPORTS_DIR
from src.features import FEATURES, split_by_date

BASELINE = "Baseline (no change)"


def build_models() -> dict:
    """Fresh, untrained models. Simple settings reduce overfitting."""
    return {
        "Linear Regression": make_pipeline(StandardScaler(), LinearRegression()),
        "Random Forest": RandomForestRegressor(
            n_estimators=200, max_depth=5, min_samples_leaf=10,
            random_state=RANDOM_STATE),
        "Gradient Boosting": GradientBoostingRegressor(
            n_estimators=100, learning_rate=0.03, max_depth=2,
            random_state=RANDOM_STATE),
    }


def score(actual, predicted) -> dict:
    """The four evaluation metrics, measured on prices."""
    mse = mean_squared_error(actual, predicted)
    return {
        "MAE": mean_absolute_error(actual, predicted),
        "MSE": mse,
        "RMSE": np.sqrt(mse),
        "R²": r2_score(actual, predicted),
    }


@st.cache_data(show_spinner="Training models...")
def train_models(model_data: pd.DataFrame, latest_row: pd.DataFrame, ticker: str):
    """Return (metrics, test_predictions, next_predictions, best_model_name)."""
    train, test = split_by_date(model_data)

    # Choose the best model using a slice of TRAINING data, never the test data
    fit_part, validation = split_by_date(train)
    validation_errors = {}
    for name, model in build_models().items():
        model.fit(fit_part[FEATURES], fit_part["target"])
        predicted = validation["Close"] * (1 + model.predict(validation[FEATURES]))
        actual = validation["Close"] * (1 + validation["target"])
        validation_errors[name] = score(actual, predicted)["RMSE"]
    best_name = min(validation_errors, key=validation_errors.get)

    # Each row predicts the following trading day, so label it with that date
    next_dates = model_data.index[1:].append(latest_row.index)
    actual = test["Close"] * (1 + test["target"])
    predictions = pd.DataFrame({"Actual": actual, BASELINE: test["Close"]})
    metrics = {BASELINE: score(actual, test["Close"])}
    next_predictions = {}

    for name, model in build_models().items():
        model.fit(train[FEATURES], train["target"])
        predictions[name] = test["Close"] * (1 + model.predict(test[FEATURES]))
        metrics[name] = score(actual, predictions[name])

        # For the future forecast, learn from every day with a known result
        model.fit(model_data[FEATURES], model_data["target"])
        change = model.predict(latest_row[FEATURES])[0]
        next_predictions[name] = latest_row["Close"].iloc[0] * (1 + change)

        MODELS_DIR.mkdir(exist_ok=True)
        filename = f"{ticker}_{name.lower().replace(' ', '_')}.joblib"
        joblib.dump(model, MODELS_DIR / filename)

    predictions.index = next_dates[len(train):]
    metrics = pd.DataFrame(metrics).T
    REPORTS_DIR.mkdir(exist_ok=True)
    metrics.to_csv(REPORTS_DIR / f"{ticker}_metrics.csv")
    return metrics, predictions, next_predictions, best_name