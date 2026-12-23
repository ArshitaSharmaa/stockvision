"""Checks for data leakage. Run:  python -m tests.test_features"""
import numpy as np
import pandas as pd

from src.features import FEATURES, add_features, prepare_data, split_by_date

# Made-up prices, used ONLY for testing the code (never shown in the app)
rng = np.random.default_rng(0)
dates = pd.bdate_range("2024-01-01", periods=200)
close = 100 + rng.normal(0, 1, 200).cumsum()
df = pd.DataFrame({"Open": close, "High": close + 1, "Low": close - 1,
                   "Close": close, "Volume": rng.integers(1000, 5000, 200)},
                  index=dates)

# 1. Deleting the future must not change any past feature
full = add_features(df)[FEATURES].iloc[:150]
past_only = add_features(df.iloc[:150])[FEATURES]
pd.testing.assert_frame_equal(full, past_only)

# 2. The target is the next day's return
model_data, latest_row = prepare_data(df)
first = model_data.index[0]
position = df.index.get_loc(first)
expected = df["Close"].iloc[position + 1] / df["Close"].iloc[position] - 1
assert np.isclose(model_data["target"].iloc[0], expected)

# 3. The newest day has no answer yet, and training comes before testing
assert latest_row.index[0] == df.index[-1]
assert latest_row["target"].isna().all()
train, test = split_by_date(model_data)
assert train.index.max() < test.index.min()

print("All feature checks passed. No leakage found.")