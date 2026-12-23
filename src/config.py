"""Central settings. Change values here instead of hunting through the code."""
from pathlib import Path

# Folders (built from this file's location, so they work on any computer)
ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"          # downloaded price data
MODELS_DIR = ROOT_DIR / "models"      # trained models
REPORTS_DIR = ROOT_DIR / "reports"    # saved charts and metrics
ASSETS_DIR = ROOT_DIR / "assets"      # CSS

APP_NAME = "StockVision"
APP_TAGLINE = "Explore price history and compare machine learning forecasts."

# Company name -> Yahoo Finance ticker (".NS" means India's NSE)
STOCKS = {
    "Apple": "AAPL",
    "Microsoft": "MSFT",
    "Alphabet (Google)": "GOOGL",
    "Amazon": "AMZN",
    "Tesla": "TSLA",
    "Reliance Industries": "RELIANCE.NS",
    "Tata Consultancy Services": "TCS.NS",
    "Infosys": "INFY.NS",
    "HDFC Bank": "HDFCBANK.NS",
}

DEFAULT_HISTORY_YEARS = 5
TEST_SIZE = 0.2      # the newest 20% of days are kept for testing
RANDOM_STATE = 42    # makes results repeatable

# Chart colours, matching the UI theme
COLORS = {
    "primary": "#7C5CFC",
    "dark": "#241B4B",
    "soft": "#C9BBFF",
    "background": "#F4F1FF",
    "accent": "#F2789F",
}