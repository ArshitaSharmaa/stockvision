"""The four dashboard tabs."""
import altair as alt
import pandas as pd
import streamlit as st

from src.config import COLORS
from src.features import FEATURES, split_by_date
from src.models import train_models
from src.ui.theme import card
from src.visuals import (correlation_chart, prediction_chart, price_chart,
                         returns_chart, volume_chart)

PERIODS = {"1 month": 21, "6 months": 126, "1 year": 252, "All": None}

def purple_chart(close: pd.Series) -> None:
    """Smooth purple area chart with hover values."""
    data = close.rename("Close").reset_index()
    domain = [float(close.min()) * 0.97, float(close.max()) * 1.03]
    fade = alt.Gradient(gradient="linear", x1=1, x2=1, y1=1, y2=0, stops=[
        alt.GradientStop(color="rgba(139,92,246,0.02)", offset=0),
        alt.GradientStop(color="rgba(139,92,246,0.55)", offset=1)])
    chart = alt.Chart(data).mark_area(
        interpolate="monotone", clip=True, color=fade,
        line={"color": "#7C4DFF", "strokeWidth": 2.5},
    ).encode(
        x=alt.X("Date:T", title=None),
        y=alt.Y("Close:Q", title=None, scale=alt.Scale(domain=domain)),
        tooltip=[alt.Tooltip("Date:T"), alt.Tooltip("Close:Q", format=",.2f")],
    ).properties(height=380)
    st.altair_chart(chart, width="stretch")

def overview_tab(df: pd.DataFrame, currency: str) -> None:
    """Headline numbers and an interactive price chart."""
    close = df["Close"]
    change = (close.iloc[-1] / close.iloc[-2] - 1) * 100 if len(df) > 1 else 0
    year = close.tail(252)

    cards = [
        ("Last close", f"{currency}{close.iloc[-1]:,.2f}", f"{df.index[-1]:%d %b %Y}"),
        ("Daily change", f"{change:+.2f}%", "Since the previous close"),
        ("High", f"{currency}{year.max():,.2f}", "Highest close, up to 1 year"),
        ("Low", f"{currency}{year.min():,.2f}", "Lowest close, up to 1 year"),
    ]
    for column, content in zip(st.columns(4), cards):
        with column:
            card(*content)

    period = st.radio("Show", list(PERIODS), index=2, horizontal=True)
    shown = close if PERIODS[period] is None else close.tail(PERIODS[period])
    purple_chart(shown)


def analysis_tab(df: pd.DataFrame, model_data: pd.DataFrame) -> None:
    """Exploratory data analysis."""
    st.pyplot(price_chart(df))
    st.pyplot(volume_chart(df))
    st.pyplot(returns_chart(df))
    if len(model_data) >= 100:
        with st.expander("Feature correlation"):
            training_data = split_by_date(model_data)[0]
            st.pyplot(correlation_chart(training_data[FEATURES + ["target"]]))


def predictions_tab(model_data, latest_row, ticker: str, currency: str) -> None:
    """Forecasts and model comparison."""
    if len(model_data) < 100:
        st.info("Choose a longer date range (at least 7 months) to train the models.")
        return

    metrics, predictions, next_predictions, best_name = train_models(
        model_data, latest_row, ticker)

    st.subheader("Next trading day forecast")
    st.caption(f"Based on data up to {latest_row.index[0]:%d %b %Y}")
    for column, (name, price) in zip(st.columns(3), next_predictions.items()):
        with column:
            move = (price / latest_row["Close"].iloc[0] - 1) * 100
            note = f"{move:+.2f}%" + (" (selected model)" if name == best_name else "")
            card(name, f"{currency}{price:,.2f}", note)
            typical_error = metrics.loc[best_name, "MAE"]
            st.caption(f"The selected model was off by {currency}{typical_error:,.2f} "
               "on average during testing.")

    st.subheader("Model comparison")
    st.dataframe(metrics.style.format("{:.4f}"), width="stretch")
    st.caption("RMSE (lower is better)")
    st.bar_chart(metrics["RMSE"], color=COLORS["primary"], horizontal=True)

    if metrics.loc[best_name, "RMSE"] >= metrics.iloc[0]["RMSE"]:
        st.warning("The selected model did not beat the no-change baseline here.")

    names = list(next_predictions)
    chosen = st.selectbox("Model to plot", names, index=names.index(best_name))
    st.pyplot(prediction_chart(predictions, chosen))


def data_tab(df: pd.DataFrame, ticker: str) -> None:
    """Raw prices, statistics and download."""
    st.dataframe(df.sort_index(ascending=False), width="stretch")
    st.download_button("Download CSV", df.to_csv(), f"{ticker}.csv", "text/csv")
    st.subheader("Summary statistics")
    st.dataframe(df.describe().round(2), width="stretch")