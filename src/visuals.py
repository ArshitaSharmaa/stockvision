"""Matplotlib charts for exploratory data analysis (EDA)."""
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.figure import Figure

from src.config import COLORS


def _new_chart(title: str, height: float = 4):
    """Create an empty chart in the app's style."""
    fig = Figure(figsize=(10, height), layout="constrained")
    ax = fig.subplots()
    ax.set_title(title, color=COLORS["dark"], fontweight="bold", loc="left")
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(colors=COLORS["dark"])
    return fig, ax


def price_chart(df: pd.DataFrame) -> Figure:
    """Closing price with 50-day and 200-day moving averages."""
    fig, ax = _new_chart("Price and moving averages")
    close = df["Close"]
    ax.plot(close, color=COLORS["primary"], label="Close")
    ax.plot(close.rolling(50).mean(), color=COLORS["accent"], label="50-day average")
    ax.plot(close.rolling(200).mean(), color=COLORS["dark"], label="200-day average")
    ax.grid(alpha=0.2)
    ax.legend(frameon=False)
    return fig


def volume_chart(df: pd.DataFrame) -> Figure:
    """Number of shares traded each day."""
    fig, ax = _new_chart("Trading volume", height=3)
    ax.fill_between(df.index, df["Volume"], color=COLORS["soft"])
    ax.set_ylim(bottom=0)
    return fig


def returns_chart(df: pd.DataFrame) -> Figure:
    """How often each size of daily price change happened."""
    fig, ax = _new_chart("Distribution of daily returns")
    returns = df["Close"].pct_change().dropna() * 100
    ax.hist(returns, bins=50, color=COLORS["primary"], edgecolor="white")
    ax.axvline(returns.mean(), color=COLORS["accent"], label="Average")
    ax.set_xlabel("Daily change (%)")
    ax.set_ylabel("Number of days")
    ax.legend(frameon=False)
    return fig


def correlation_chart(data: pd.DataFrame) -> Figure:
    """How strongly the features move with each other and with the target."""
    fig, ax = _new_chart("Feature correlation (training data)", height=8)
    corr = data.corr()
    cmap = LinearSegmentedColormap.from_list(
        "theme", [COLORS["accent"], "#FFFFFF", COLORS["primary"]])
    image = ax.imshow(corr, cmap=cmap, vmin=-1, vmax=1)
    ax.set_xticks(range(len(corr)), corr.columns, rotation=90)
    ax.set_yticks(range(len(corr)), corr.columns)
    fig.colorbar(image, ax=ax, shrink=0.7)
    return fig



def prediction_chart(predictions: pd.DataFrame, model_name: str) -> Figure:
    """Actual prices against one model's predictions on the test period."""
    fig, ax = _new_chart(f"Actual vs predicted: {model_name}")
    ax.plot(predictions["Actual"], color=COLORS["dark"], label="Actual")
    ax.plot(predictions[model_name], color=COLORS["accent"],
            linestyle="--", label="Predicted")
    ax.grid(alpha=0.2)
    ax.legend(frameon=False)
    return fig