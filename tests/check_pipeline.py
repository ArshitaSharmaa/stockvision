"""Runs the whole pipeline on real data. Run:  python -m tests.check_pipeline"""
from datetime import date, timedelta

from src.data_loader import load_stock_data
from src.features import prepare_data
from src.models import train_models

end = date.today() - timedelta(days=1)
start = end - timedelta(days=365 * 5)

# One US stock and one Indian stock
for ticker in ("AAPL", "TCS.NS"):
    df = load_stock_data(ticker, start, end)
    print(f"\n{ticker}: {len(df)} days, latest {df.index[-1]:%d %b %Y}")

    model_data, latest_row = prepare_data(df)
    metrics, predictions, forecasts, best = train_models(model_data, latest_row, ticker)

    print(metrics.round(4))
    print("Selected model:", best)
    print("Forecast:", {name: round(float(v), 2) for name, v in forecasts.items()})

print("\nPipeline finished successfully.")