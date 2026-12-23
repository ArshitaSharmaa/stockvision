"""Downloads daily stock prices from Yahoo Finance."""
from datetime import date, timedelta

import pandas as pd
import streamlit as st
import yfinance as yf

from src.config import DATA_DIR

COLUMNS = ["Open", "High", "Low", "Close", "Volume"]


class DataError(Exception):
    """Raised when price data cannot be loaded."""


@st.cache_data(ttl=3600, show_spinner="Downloading prices...")
def load_stock_data(ticker: str, start: date, end: date) -> pd.DataFrame:
    """Return daily prices from start to end, including both dates."""
    if start >= end:
        raise DataError("The start date must be before the end date.")

    try:
        df = yf.download(
            ticker,
            start=start,
            end=end + timedelta(days=1),  # Yahoo leaves out the end date itself
            auto_adjust=True,             # adjust for splits and dividends
            progress=False,
            multi_level_index=False,      # simple column names
        )
    except Exception as error:
        raise DataError(f"Download failed: {error}") from error

    if df is None or df.empty:
        raise DataError(
            "No data received. Check your internet connection and dates, "
            "or try again in a few minutes."
        )

    df = df[COLUMNS].dropna(subset=["Close"]).sort_index()
    if df.empty:
        raise DataError("Yahoo Finance returned no closing prices for these dates.")
    df.index.name = "Date"

    # Keep a copy on disk so you can open and inspect it
    DATA_DIR.mkdir(exist_ok=True)
    df.to_csv(DATA_DIR / f"{ticker}.csv")
    return df
    