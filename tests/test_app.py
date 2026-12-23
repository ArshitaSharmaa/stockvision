"""Tests the whole app without internet. Run:  python -m unittest tests.test_app"""
import unittest
from unittest.mock import patch

import numpy as np
import pandas as pd
import streamlit as st
from streamlit.testing.v1 import AppTest

from src.config import ROOT_DIR


def sample_prices(days: int) -> pd.DataFrame:
    """Made-up prices, used only by these tests."""
    rng = np.random.default_rng(0)
    close = 100 + rng.normal(0, 1, days).cumsum()
    return pd.DataFrame(
        {"Open": close, "High": close + 1, "Low": close - 1, "Close": close,
         "Volume": rng.integers(1000, 5000, days)},
        index=pd.bdate_range("2024-01-01", periods=days))


class AppTests(unittest.TestCase):
    def run_app(self, data: pd.DataFrame) -> AppTest:
        st.cache_data.clear()
        # Fake the download, and do not write any files during tests
        with patch("yfinance.download", return_value=data), \
             patch("pandas.DataFrame.to_csv", return_value=""), \
             patch("joblib.dump"):
            app = AppTest.from_file(str(ROOT_DIR / "app.py"), default_timeout=120)
            app.run()
            app.button(key="menu_Predictions").click().run()
            return app

    def test_normal_data(self):
        app = self.run_app(sample_prices(500))
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(len(app.error), 0)

    def test_short_range(self):
        app = self.run_app(sample_prices(30))
        self.assertEqual(len(app.exception), 0)
        self.assertGreater(len(app.info), 0)

    def test_no_data(self):
        app = self.run_app(pd.DataFrame())
        self.assertEqual(len(app.exception), 0)
        self.assertGreater(len(app.error), 0)


if __name__ == "__main__":
    unittest.main()
    