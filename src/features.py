"""Cleans price data and builds the inputs (features) for the models."""
import numpy as np
import pandas as pd

from src.config import TEST_SIZE

FEATURES = [
    "return_1d", "return_lag_1", "return_lag_2", "return_lag_5",
    "sma_5_ratio", "sma_10_ratio", "sma_20_ratio",
    "volatility_10", "volatility_20", "momentum_10",
    "volume_ratio", "daily_range",
]


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Sort by date, remove duplicate days and remove invalid rows."""
    df = df.sort_index()
    df = df[~df.index.duplicated(keep="last")]
    df = df.dropna()
    prices = df[["Open", "High", "Low", "Close"]]
    return df[(prices > 0).all(axis=1)].copy()


def add_features(df: pd.DataFrame) -> pd.DataFrame:
    """Add features that use only the current day and earlier days."""
    data = df.copy()
    close = data["Close"]

    data["return_1d"] = close.pct_change()
    for lag in (1, 2, 5):
        data[f"return_lag_{lag}"] = data["return_1d"].shift(lag)

    # How far is today's price from its recent average?
    for window in (5, 10, 20):
        data[f"sma_{window}_ratio"] = close / close.rolling(window).mean() - 1

    # How much has the price been jumping around?
    for window in (10, 20):
        data[f"volatility_{window}"] = data["return_1d"].rolling(window).std()

    data["momentum_10"] = close.pct_change(10)
    data["volume_ratio"] = data["Volume"] / data["Volume"].rolling(20).mean()
    data["daily_range"] = (data["High"] - data["Low"]) / close
    return data.replace([np.inf, -np.inf], np.nan)


def prepare_data(df: pd.DataFrame):
    """Return (model_data, latest_row).

    model_data: days whose next-day result is already known.
    latest_row: the newest day, used to predict the next trading day.
    """
    data = add_features(clean_data(df))

    # Target = the NEXT day's return. This is the only place we look ahead.
    data["target"] = data["Close"].shift(-1) / data["Close"] - 1

    data = data.dropna(subset=FEATURES)
    latest_row = data.tail(1)
    model_data = data.dropna(subset=["target"])
    return model_data, latest_row


def split_by_date(data: pd.DataFrame, test_size: float = TEST_SIZE):
    """Older days train the model, newer days test it. No shuffling."""
    cut = int(len(data) * (1 - test_size))
    return data.iloc[:cut], data.iloc[cut:]